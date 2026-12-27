# Orkestrasyon Durumu — 2b.2 · Eşit Bütçede Adil Karşılaştırma: Modern TTA Yöntemlerinin Birleşik Değerlendirmesi

*Şef günlüğü. Bu workspace'e dönüldüğünde ÖNCE bu dosya okunur.*
Workspace: `deney_workspace/2b-2-a-unified-fair-comparison-of-test-time-adaptatio/`
Açılış: 2026-12-17 · Şef modeli: Sonnet 5.5 (Opus önerilir; uyarı verildi)

## Bağlam
2. makale. Birinci makale (1.9, SetFit vs LLM) hocadan dönüş beklerken paralel yürür; 1.9 için bir gelişme olursa kullanıcı haber verir.
Kullanıcı talimatı: 1.9'da yapılan tüm aşamalar (K0–K6, makale-uret, JISTA gibi dergi biçimi) burada da yapılacak.

## Fazlar
- [x] K0 Konu seçimi (2b.2, kullanıcı teyidi 2026-12-17)
- [x] K1 Ortam + bütçe (2026-12-17)
- [x] K1.5 Literatür çıpası (2026-12-17)
- [x] K2 Veri (2026-12-17)
- [ ] K3 Rakip replikasyonu ← ŞU AN BURADA (**DURAKLATILDI 2026-12-17 21:40, kullanıcı isteğiyle**; aşama 1–2 geçti, aşama 3 başlamadan kesildi)
- [ ] K3.5 Hata analizi
- [ ] K4 Manipülasyon döngüsü
- [ ] K5 Başarım kararı
- [ ] K6 Devir (/makale-uret)

## Kapı kararları
| Tarih | Faz | Karar | Kanıt |
|---|---|---|---|
| 2026-12-17 | K0 | Konu 2b.2 seçildi (2.4 yerine: GPU'suz bilgisayara uygunluk, katkı netliği) | konu.md |
| 2026-12-17 | K1 | Hesaplama hedefi B (bu makine CPU) — kullanıcı seçti; riski beyan edildi (konu GPU-önerili, 8GB/Colab); duman-süre ölçümü sonrası uygulanabilirlik doğrulanır, değilse Colab sorusu | env/ortam-yerel.md rc=10 |
| 2026-12-17 | K1 | Bütçe 6 tur / 40 CPU-sa, ≥3 (hedef 5) örneklem, durma: ardışık 2 tur Δ<0.5 | konu.md |

| 2026-12-17 | K1 | **K1 KAPANDI.** env/.venv Python 3.12.15, torch 2.2.1+cpu, timm 0.9.16, robustbench 1.1; rakip tta@8b2ed63 klonlandı, `test_time.py --help` çalışıyor. Yazım araçları denetimi K6'ya ertelendi (1.9 gibi) | env/KURULUM.md, env/requirements.lock |

| 2026-12-17 | K1.5 | **K1.5 KAPANDI.** Çıpalar (WRN-28-10 Standard, şiddet 5, batch 200, continual): Source 43.5 (lit-üst 43.51, tol 0.10) ve BN-1 20.4 (20.44, tol 0.10) deterministik = en sıkı çıpalar; TENT 20.0–20.7 (tol 1.2), EATA 17.9–18.5, SAR 20.4, CoTTA 16.2–16.5, RoTTA 17.5–19.3 (kaynak çelişkisi), RMT 14.5–17.0 (kütüphane 17.0 vs makale 14.5, neden belirsiz), ROID 16.2. **Yenilik riski:** 'norm+seçici entropi' hibriti pratikte EATA/SAR → yeni yöntem değil, ablasyon/minimal baz çizgisi olarak sunulacak; 'adil karşılaştırma' çerçevesi TTAB/Yu/Alfarra'da var → özgün açı: bütçeyi (ileri/geri geçiş, güncelleme sayısı) eşit tanımlayıp tüm yöntemleri yeniden sıralamak (olumsuz arama sonucu, kanıt değil). Görülmemiş-iyi eşiği: hata <16.2 şüpheli, <14.5 kesin şüpheli | notlar/literatur-cipa.md, references-cekirdek.bib (29 kayıt) |

| 2026-12-17 | K2 | **K2 KAPANDI — kapı GEÇTİ.** CIFAR-10-C md5 eşleşti, 15 bozulma × 10 000/şiddet, etiketler CIFAR-10 test ile tam eşleşti, sızıntı 0; model WRN-28-10 36.48 M param. Ajan kabuksuz kaldı → şef betikleri okuyup çalıştırdı; 2 küçük düzeltme (setuptools<81, -X utf8). CIFAR-100-C indirilmedi (isteğe bağlı) | data/data_manifest.md, data_manifest.json |

| 2026-12-17 | K3 | **K3 başladı.** (1) CPU süre ölçümü (n=1000, tek bozulma): Source 70 sn, BN-1 72 sn, TENT 115 sn; EATA +≈235 sn sabit (Fisher) → tam 150 000 görüntü: Source/BN-1 ≈2.8 sa, TENT ≈4.6 sa; **CPU yolu uygulanabilir yalnız alt-örneklemle** (n=1000/bozulma = %10). (2) **Rakip hata bulgusu (8b2ed63):** get_source_loader imzasına use_clip eklenmiş ama eata/rmt/gtta/santa eski çağrı → TypeError. Çözüm: rakip dosyalara dokunmadan çalışma-zamanı sarmalayıcı scripts/tta_baslat.py (use_clip=False enjekte; CLIP olmayan varsayılan). Sapma KURULUM'a yazılacak. (3) Metrik köprüsü scripts/rakip_kos.py; depo kendi RNG_SEED ile akışı karıştırıp NUM_EX ile rastgele alt-örnekler (ek sarmalayıcı gerekmedi). (4) Beklenti (ön-kayıt, koşumdan önce) kuyruk/k3-baseline.beklenti.json kaynaklı. (5) Kapı planı: Source/BN-1 tam veri seed 1 (deterministik çıpalar; tolerans 0.10), TENT/EATA n=1000×3 seed (tol 1.2/0.5); --min-seed 1 Source/BN-1 için belgeli istisna | scripts/, kuyruk/k3-baseline.* |
| 2026-12-17 21:40 | K3 | **DURAKLATMA (kullanıcı isteği: 'şimdilik duralım, ben devam diyince kaldığın yerden devam et').** k3-baseline TaskStop ile durduruldu; süreç ağacı kapandı (yetim yok). Aşama 1 GEÇTİ (20:37), **aşama 2 GEÇTİ (21:22)**: Source 44.7 (45.63/43.77), BN-1 20.85, TENT 20.63, EATA 20.38 (5 bozulma, n=600, 2 seed); BN-1−Source +23.85, TENT/EATA kazanç ≤0.5 (tavan 8). Aşama 3'ün ilk koşumu (baseline_source_s1 tam veri, 21:22'de başlamış, ≈15 dk) yarım kaldı → ÖLDÜ damgasız (rc=96 damgası); test/etiket okuması olmamıştı, koşum tekrar edilir, kayıp ≈15 dk. **DEVAMI:** kuyruk/k3-baseline-v2 (yalnız aşama-3, 8 koşum; beklenti k3-baseline.beklenti.json ile aynı kurallar) hazır, BAŞLATILMADI. Devam komutu: python .claude/skills/konudan-makale/scripts/kuyruk.py --kok <WS> kos k3-baseline-v2 --kademeli (bg), sonra replikasyon_kapisi (Source: --baseline baseline_source --lit 43.5 --lit-ust 43.51 --tolerans 0.10 --min-seed 1; BN-1: 20.4/20.44/0.10/min-seed 1; TENT 20.0/20.7/1.2; EATA 17.9/18.5/0.5) → K3.5 | sonuclar/beklenti-k3-baseline-asama1.md, asama2.md, kuyruk/k3-baseline-v2.* |
| 2026-12-18 10:13 | K3 | **DEVAM (kullanıcı: 'devam').** k3-baseline-v2 (aşama 3, 8 koşum, tahmin ≈8.5 sa) kademeli başlatıldı, task b8vtg2i5l. Güç: prizde (%86), AC uyku kapalı. Bütçe sayacı ≈1.6/40 CPU-sa (aşama 1-2 + ölçümler) | kuyruk/k3-baseline-v2.* |

## Açık koşumlar
| Kuyruk | Task id (bg) | Task id (izle) | Başlangıç | Durum |
|---|---|---|---|---|
| k3-baseline (kademeli; 20 koşum: aşama1 4 · aşama2 8 · aşama3 8; tahmin ≈ 9–10 sa) | b451f400n | — (Monitor aracı yok; bildirim kanalı 1 + liste/durum) | 2026-12-17 20:31 | ÇALIŞIYOR |
| K2 veri indirme zinciri | b9ru5sl00 | — | 2026-12-17 | BİTTİ (model+denetle düzeltmeyle elle yeniden koşuldu) |

## Sıradaki adım
1. env: uv + Python 3.11 venv, torch-cpu; git (GitHub Desktop'ın git'i); repo pinleme.
2. K1.5 ∥ K2.






- 2026-12-18 ~17:00 K3 kapandı (3 yeşil, EATA sarı; kullanıcı onayladı: alt örnekleme sapması belgelenecek). K3.5 sonuclar/hata-analizi.md yazıldı. Sıra: K4 (hipotez kartları, 1. tur kullanıcı onayı).

- 2026-12-18 ~18:00 K3.5 bitti; K4 tur 1 kartları H00,H01,H02(+H02b),H03 hazır, kullanıcı onayladı (H00(b) test-akışı kontrolü ÇIKARILDI). Kuyruk k4-r1 başlatıldı (aşama 1 GEÇTİ), kullanıcı kapatınca duraklatıldı (aşama 2: 9/12; eata_s1 yarıda rc=96). DEVAM = kuyruk k4-r1-v2 (aşama 2 baştan + aşama 3, 30 satır). H03 henüz kurulmadı: önce H01 koşumundan EATA güncelleme oranı + sarmalayıcı.

- 2026-12-22 13:17 K4 tur 1 (H00/H01/H02b) BİTTİ: k4-r1-v2 30/30, aşama 2 ve 3 kapısı GEÇTİ. BN-1 16.08, TENT 15.80, EATA 15.83, ETA 15.83 (=EATA bire bir), EMA-BN 38.49 (H02b yön doğru büyüklük yanlış). Bütçe ≈11.3/40 CPU-sa, tur 1/6. Sıra: H03 (EATA güncelleme oranı için sayaç loglayan sarmalayıcı gerekli — repo sayaçları tutuyor ama loglamıyor).

- 2026-12-22 ~13:50 H03 koşulmadan ÖLDÜRÜLDÜ (önkoşul çürüdü: EATA da her batch'te geri geçiş yapıyor; süzme örnek düzeyinde maskeleme). H02c (k4-r2a, bg task bvtcazsbo, 12 koşum, ≈2 sa) 13:30'da başladı.

- 2026-12-22 15:26 H02c BİTTİ (k4-r2a 12/12): Δ(EMA-BN1) n=3000 = +16.11 (n=1000'de +22.4). Bütçe ≈12.9/40 CPU-sa. Tur 1 sonu: hiçbir kart BN-1/EATA'ya >0.5 puan kazandırmadı (durma kuralı 1/2). Sıra: tur 2 kararı kullanıcıda (öneri H04 akış uzunluğu TENT/ETA n=3000, H05 SAR).

- 2026-12-23 15:03 K4 tur 2 BİTTİ (k4-r2b 24/24, kapılar GEÇTİ). H04: kazanç akışla ARTIYOR (TENT +0.28→+0.76, ETA +0.26→+0.92; beklenen küçülme IŞKALANDI). H05: SAR her batch'te sıfırlanıyor = BN-1 bire bir, 3× maliyet. H06: TENT 2 adım = 1 adım. Tur 2 en iyi kazanç ebeveyne göre 0.16 (<0.5) → durma kuralı 2/2 sağlandı. Bütçe ≈16.7/40. Karar bekleyen: K5 mi, H07 (n=6000 akış eğrisi) mi.

- 2026-12-23 16:40 Kullanıcı kararı: JISTA'ya çevirme otomatik değil. Sıra: K5 → K6/makale-uret (hero chart dahil, Springer LaTeX) → dergi araştırması (konu/içerik uygunluğu) → kullanıcıyla dergi seçimi → o dergiye atıf + biçim.

- 2026-12-23 17:45 Kullanici gece devam icin durdurdu. k4-r3 TaskStop ile durduruldu; asama 3'te 1/9 bitti (h07_bn1_s1 16.43, 2849 s - tahminden 2.4x uzun), h07_tent_s1 yetim rc=96. Devam kuyrugu: k4-r3-v2 (8 satir, asama 3). Not: beklenti min_kosum/tavan bn1 referansi v2'de eksik; son kapi elle, bn1_s1'i k4-r3'ten alarak okunacak. Kalan sure ~8 koşum x ~1.3-1.5 sa.

- 2026-12-24 gece koşumu: k4-r3-v2 başlatıldı (bg task bz73eklvk), 8 satır aşama 3, batarya şarjda %53.

- 2026-12-24 15:10 H07 bitti (k4-r3-v2 8/8). Eşleştirilmiş G(6000): TENT +1.25, ETA +1.43; eğri 1000→3000→6000 artıyor. Tahminler isabet. Bütçe ≈ 16.7+~7 = ~24/40 CPU-sa. Sıra: K5 kapsamı kullanıcıya.

- 2026-12-24 K5: kullanıcı kapsamı bana bıraktı. H08 ön-kaydı yazıldı (test akışı tek açılış, n=3000, 15 bozulma, BN-1/TENT/ETA/EMA × 3 seed, ≈12 CPU-sa, toplam ≈36/40). Kuyruk k5-test başlatıldı (bg task brbs1ocuj, 24 satır; aşama 1-2 doğrulama bozulmalarında). Aşama 3 sonrası kapı elle okunacak.

- 2026-12-24 17:30 Kullanıcı gece devam için durdurdu. k5-test TaskStop ile durduruldu; aşama 3'te 1/12 bitti (h08_bn1_s1 test hatası 21.112, 2281 sn), h08_tent_s1 yetim rc=96 (baştan koşulacak). Devam kuyruğu: k5-test-v2 (11 satır). Kapıda bn1_s1 referansı eksik ve min_kosum 12>11 → son kapı elle okunacak. Test kilidi açıldı (bn1_s1 sonucu görüldü); ayar değişikliği YOK.

- 2026-12-25 10:18 k5-test-v2 başlatıldı (bg task bbhh17b66, 11 satır aşama 3), batarya %75 şarjda. Tahmini bitiş ≈22:00-23:00.

- 2026-12-25 16:15 Kullanıcı durdurdu. k5-test-v2 TaskStop; biten aşama-3: bn1_s1 21.112, tent_s1 20.009, eta_s1 18.774, bn1_s2 19.871, tent_s2 17.674 (5/12). h08_eta_s2 yetim rc=96, baştan koşulacak. Devam: k5-test-v3 (7 satır: eta_s2, bn1_s3, tent_s3, eta_s3, ema s1-3). Son kapı elle.

- 2026-12-25 17:52 DÜZELTME (önceki satır eski sayımla yazıldı): durdurma anında aşama 3'te 7/12 bitmişti: bn1 21.112/19.871/20.652, tent s1 20.009 s2 17.674, eta s1 18.774 s2 17.009. h08_tent_s3 yetim rc=96. Devam kuyruğu k5-test-v3 = 5 satır: tent_s3, eta_s3, ema s1-3. Not: bn1_s3 4633 sn ve eta_s2 6515 sn (≈2x yavaş; metrikler normal, makine yavaşlaması varsayımı).

- 2026-12-26 22:25 k5-test-v3 başlatıldı (bg task bole2g147, 5 satır: tent_s3, eta_s3, ema s1-3), batarya %23 şarjda.

- 2026-12-26 gece: kullanıcı 'proje bitince kalan yazar bilgilerini sonra vereceğim, olabildiğince hızlı bitir' dedi → yazar bloğu yer tutucu. Hazırlık: scripts/k5_analiz.py yazıldı ve kısmi veride test edildi (çıktı sonuclar/k5-test-sonuc.md, leaderboard-test.csv). Koşumlar bitince: beklenti_kontrol --asama 3 elle, k5_analiz.py, H08.md sonuç, karar.md (B önerisi), K6 devri.

- 2026-12-26 23:20 KULLANICI KARARI: K5 çıkış B ('geçemedi ama anlaşıldı', protokol duyarlılığı analiz makalesi) onaylandı ('tamam B ile devam et'). karar.md test sonuçları tamamlanınca yazılacak.

- 2026-12-27 04:05 K5 BİTTİ: 12/12 test koşumu; H08 sonuç + sonuclar/karar.md yazıldı (çıkış B). Test: BN-1 20.55, TENT 18.67 (G +1.88 p=.040), ETA 17.94 (G +2.61 p=.003), EMA-BN 29.01 (−8.46). Bütçe ≈38/40. Sıradaki: K6 devri (makale_workspace + brief.md + taslak.md) → /makale-uret.

- 2026-12-27 K6 DEVİR: makale_workspace/tta-protokol-duyarliligi/ açıldı; brief.md + taslak.md yazıldı; kanıt defteri (173 kayıt, 142 damgalı koşum, ≈37 CPU-sa) evidence/scripts/build_evidence.py ile üretildi; tablolar + hero figür hazır. Yazım ajanları: literatür (aee8870f25d263e75), kurulum/bulgular (af788c7268e9ddb7c), yöntem/tartışma (af822eca254486350). main.tex iskeleti yazıldı; yazar bloğu yer tutucu.

- 2026-12-27 K6/Faz5: atıf denetimi (31 künye gerçek) uygulandı; hakem turu 1 (7 bloklayıcı, hepsi işlendi; B3 için tanı koşumu yerine iddia yumuşatıldı), uzunluk editörü, derleme 26 sayfa, undefined 0, overfull 0, pdf_denetim rc=0. Açık: ikinci yazar bilgileri, AI beyanı, dergi seçimi, Fisher tanı koşumu (onay bekliyor).

- 2026-12-27 10:25 H09 (Fisher tanı koşumu) BİTTİ (kosum.py ile tek koşum, kuyruksuz; 836 sn, rc=0). Doğrulama kapısı geçti (16.175 = H01). Ceza gradyanı/entropi gradyanı L2 oranı maks 5.5e-7 → Fisher cezası bu protokolde ihmal edilebilir. Makale (basarisiz-denemeler H01, giris, sonuc, ilgili-calismalar, deney-kaydi) ve kanıt defteri güncellendi; PDF 26 sayfa, hata 0. Bütçe ≈37.3/40 CPU-sa. Açık: 2. yazar bilgisi, AI beyanı, dergi seçimi.
