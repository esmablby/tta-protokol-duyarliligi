# Literatür Çıpası — Konu 2b.2 (Eşit Bütçede Adil TTA Karşılaştırması)

Mod: çıpa (K1.5). Erişim/doğrulama tarihi: **2026-12-17**. BibTeX anahtarları `references-cekirdek.bib` içindedir.
Etiketler: **[rapor]** = kaynakta yazılı sayı; **[türev]** = bu notta kaynak sayılarından hesaplandı; **[kod]** = yerel depo dosyasından okundu; **[DOĞRULANAMADI]**.

Terimler: test-zamanı adaptasyon (test-time adaptation, TTA); sürekli/continual; alan başına sıfırlama (reset-each-shift); karışık alanlar (mixed domains); adaptasyon bütçesi (adaptation budget); toplu iş boyutu (batch size); güncelleme adımı (update step); seçici entropi (selective/reliable entropy); BN istatistik adaptasyonu (BN-1 / prediction-time BN).

---

## 1. Rakip kütüphane ve orijinal makaleleri

**Rakip:** `mariodoebler/test-time-adaptation` (`dobler_2025_repo`). GitHub API ile doğrulandı: commit `8b2ed63255d906b6b0afaefc6ae630b9ec4bdaa1` mevcut; mesaj "Merge branch 'main' of ..."; committer tarihi **2025-05-29T06:40:10Z**; ebeveynler dc5ddf5, 46d34a9; lisans **MIT**; varsayılan dal `main`. Commit yalnız `segmentation/test_time.py` içinde `setup_gtta` argümanlarını değiştirir; sınıflandırma kodunu etkilemez. Kaynak: https://github.com/mariodoebler/test-time-adaptation/commit/8b2ed63255d906b6b0afaefc6ae630b9ec4bdaa1 ve https://api.github.com/repos/mariodoebler/test-time-adaptation (erişim 2026-12-17).

**Kütüphanenin kendi makaleleri** (README'deki "official repository" listesi; arXiv sayfalarıyla doğrulandı):

| Makale | Künye | Rol |
|---|---|---|
| RMT | `dobler_2023_rmt` — arXiv 2211.13081, CVPR 2023 | CIFAR10-C WRN-28 sürekli kıyası; RMT çıpası |
| ROID | `marsden_2024_roid` — arXiv 2306.00650, WACV 2024 | Benchmark tablosunun kaynağı (5 çalışma ort.) |
| GTTA | `marsden_2024_gtta` — arXiv 2208.07736, IJCNN 2024 (venue yalnız README'de) | Kütüphanedeki GTTA |
| VLM çalışması | `dobler_2024_lost` — arXiv 2405.14977, ECCV 2024 OOD-CV Workshop | CLIP kapsamı dışı (konu.md) |

**Kütüphanedeki yöntemlerin orijinal makaleleri:** Tent `wang_2021_tent` (2006.10726, ICLR 2021); EATA/ETA `niu_2022_eata` (PMLR 162:16888–16905); SAR `niu_2023_sar` (2302.12400, ICLR 2023); CoTTA `wang_2022_cotta` (2203.13591, CVPR 2022); RoTTA `yuan_2023_rotta` (2303.13899, CVPR 2023); AdaContrast `chen_2022_adacontrast` (2204.10377, CVPR 2022); LAME `boudiaf_2022_lame` (2201.05718, CVPR 2022); DeYO `lee_2024_deyo` (2403.07366, ICLR 2024); RDumb `press_2023_rdumb` (2306.05401, NeurIPS 2023). BN-0 = kaynak model (eval-modu çalışan istatistik); BN-1 = yalnız mevcut batch istatistiği: `schneider_2020_adabn` (2006.16971) ve `nado_2020_predbn` (2006.10963).

**Veri/model:** CIFAR-10-C `hendrycks_2019_corruptions` (15 bozulma × 5 şiddet; şiddet 5 × 10 000 görüntü × 15 = 150 000 tahmin). Model: RobustBench `Standard` = WideResNet-28-10 (`zagoruyko_2016_wrn`), temiz doğruluk **94.78**, `corruptions_acc` **73.46** (75 koşul ortalaması, şiddet 5 DEĞİL); kaynak: `robustbench_standard_json`, `croce_2021_robustbench`. Checkpoint Google Drive kimliği `1t98aEuzeTL8P7Kpd5DIrCoCL21BNZUhC` (robustbench/model_zoo/cifar10.py), aynı ağırlıklar linf/l2 sözlüklerinde de kullanılıyor.

**Yerel yapılandırma [kod]** (`classification/cfgs/cifar10_c/*.yaml`): hepsi `ARCH: Standard`, `BATCH_SIZE: 200`, `SEVERITY: [5]`, 15 bozulma sırası **gaussian→shot→impulse→defocus→glass→motion→zoom→snow→frost→fog→brightness→contrast→elastic→pixelate→jpeg**; optimizer Adam, LR 1e-3, `STEPS: 1`, WD 0 (SAR hariç: SGD+SAM, `sar.py`). EATA yaml: `FISHER_ALPHA: 1.0`, `D_MARGIN: 0.4`, `SOURCE.NUM_SAMPLES: 2000` (conf.py varsayılanı 2000.0 / 0.05 — yaml bunu geçersiz kılıyor). RMT: `NUM_SAMPLES_WARM_UP = 50000` (kaynak veriyle ısınma; "source-free" etiketi test anı içindir). CIFAR-C veri yükleyicisinde karıştırma yok (`shuffle=False`); bozulma içi görüntü sırası sabit, tohum yalnız artırma/dropout/model rastgeleliğini etkiler (kod okumasından **çıkarım**, çalıştırılarak doğrulanmadı). Karışık/korelasyonlu kurulumlarda karıştırma `data_loading.py`'da yapılıyor.

---

## 2. Replikasyon çıpası — CIFAR10-C, WRN-28-10 (RobustBench Standard), şiddet 5, sürekli, batch 200

### 2.1 Kaynaklar arası karşılaştırma (hata oranı, %)

| Yöntem | benchmark.md / ROID Tab.1 [rapor] | Orijinal/ilk makale | Bağımsız kaynak | Notlar |
|---|---|---|---|---|
| Source (BN-0) | 43.5 | CoTTA T2: 43.5 | Yu vd. (TTA-Bench) T3: acc 56.49 → **43.51** [türev]; Majumdar vd. T1 şiddet-5: acc 56.49 → **43.51** [türev] | Kesin çıpa; 3 kaynak aynı |
| BN-1 | 20.4 | CoTTA T2 "BN Adapt": 20.4; RMT T1: 20.4 | Majumdar vd. (batch 200): acc 79.56 → **20.44** [türev]; Yu vd. (**batch 64**): 79.04 → 20.96 [türev] | Batch 200'de kesin; batch 64'te +0.5 |
| TENT (sürekli) | 20.0 (±1.19, ROID T12) | CoTTA T2 "TENT-continual": 20.7 | Yu vd. (batch 64, online): 79.78 → 20.22 [türev]; Majumdar vd. (alan başına sıfırlama): 81.42 → **18.58** [türev] | Yüksek varyans; protokol farkı |
| EATA | 17.9 (±0.15) | EATA makalesi WRN-28 sürekli vermiyor (ResNet-26, 75 koşul ort.) | Yu vd. (batch 64): 81.51 → 18.49 [türev]; Majumdar vd. "scoped re-impl.": 79.69 → 20.31 [türev] | Kütüphane–Yu farkı ≈0.6; Majumdar uygulaması BN'e yakın (farklı uygulama) |
| SAR | 20.4 | SAR makalesi CIFAR-10-C vermiyor (ImageNet-C) | Yu vd. (batch 64): 81.99 → 18.01 [türev] | **Anomali:** kütüphanede SAR = BN-1 tam eşit (continual 20.4=20.4; mixed 33.8=33.8). Nedeni doğrulanamadı |
| CoTTA | 16.5 (±0.16) | CoTTA T2: **16.2 (±0.1, 5 tohum)** | Yu vd. (batch 64): 80.67 → 19.33 [türev] | Kütüphane–orijinal farkı 0.3 |
| RoTTA | 19.3 (±0.07) | — | ViDA T13: 17.5 (kaynağı belirtilmemiş) | 1.8 fark; **zayıf çıpa** |
| AdaContrast | 18.5 (±0.04) | RMT T1: 18.5 | — | RMT makalesiyle aynı sayı |
| RMT | 17.0 (±0.34) | RMT T1: **14.5 ±0.09** (kaynaksız-test, 1 güncelleme); 13.9 ±0.07 (kaynak yeniden oynatmalı); 12.5 ±0.07 (4 güncelleme) | — | **Kütüphane 17.0 vs makale 14.5: 2.5 puan fark.** Nedeni doğrulanamadı (ROID makalesi RMT için ısınma tanımlamıyor; kütüphane varsayılanı 50 000 örnekle ısınma) |
| ROID | 16.2 (±0.05) | ROID T1 | — | Tek kaynak |

Kaynaklar (erişim 2026-12-17): CoTTA T2 https://ar5iv.labs.arxiv.org/html/2203.13591 ; RMT T1 https://ar5iv.labs.arxiv.org/html/2211.13081 ; ROID T1/T2/T12 https://ar5iv.labs.arxiv.org/html/2306.00650 ; Yu vd. T3 https://arxiv.org/html/2307.03133v1 ; Majumdar vd. https://arxiv.org/html/2608.22233 ; ViDA T13 https://arxiv.org/html/2306.04344 ; RobustBench JSON (bkz. bib).

**Protokol ayrıntıları (kaynak başına):**
- **CoTTA** (`wang_2022_cotta`): şiddet 5, bozulma başına 10 000 görüntü; her bozulmaya sırayla sürekli adaptasyon, tahmin batch görülür görülmez puanlanır (çevrimiçi); ± değer **5 tohum** std; CIFAR için batch boyutu makalede **belirtilmiyor** (resmî kod/yerel yaml: 200); "1 adım/test noktası" ifadesi. Ortalama = 15 bozulma ortalaması.
- **RMT** (`dobler_2023_rmt`): WideResNet-28 (RobustBench), şiddet 5, RMT 5 çalışma ortalaması, baz çizgi hiperparametreleri CoTTA'dan; batch boyutu CIFAR için belirtilmemiş.
- **ROID** (`marsden_2024_roid`): "5 çalışma üzerinden ortalama çevrimiçi hata"; ± yalnız ROID için ana tabloda, diğer std'ler Tab.12'de: TENT ±1.19, EATA ±0.15, CoTTA ±0.16, RoTTA ±0.07, AdaContrast ±0.04, RMT ±0.34, LAME ±0.18, ROID ±0.05. Seed'in neyi değiştirdiği makalede yazmıyor.
- **Yu vd.** (`yu_2023_ttabench`): batch **64**, şiddet 5, RobustBench WRN; ortalama **doğruluk** raporlanıyor (hata = 100 − acc, [türev]); çok epoch (E10) varyantları ayrı.
- **Majumdar vd.** (`majumdar_2026_condition`, ön-baskı): WRN-28-10 Standard, batch **200**, Adam 1e-3, 1 adım/batch, her koşul için taze model kopyası (alan başına sıfırlama), 75 koşul; **seed bildirilmemiş**; EATA "kapsamlı yeniden uygulama" (λ=2000, Fisher 4 000 temiz görüntü). Hakem değerlendirmesi belirtilmemiş ön-baskı — destekleyici kanıt olarak kullan, tek başına çıpa yapma.
- **Tent makalesi uyarısı:** Tent CIFAR-10-C tablosu (Source 40.8 / BN 17.3 / Tent 14.3) **ResNet-26**, batch 128, Adam 1e-3, çevrimdışı; WRN-28-10 çıpası DEĞİLDİR. `alan-protokolleri.md` §02b "Çıpa: Tent (ICLR 2021) tablosu" ifadesi bu depo için **CoTTA T2 / ROID T1** ile değiştirilmeli (aynı checkpoint, aynı sayılar kütüphanede).

### 2.2 En sıkı çıpalar: Source (BN-0) ve BN-1

İkisi de **deterministik** (güncelleme yok; sıra sabit; yalnız kayan nokta/donanım farkı). Bağımsız 2–3 kaynak batch 200'de (BN-1) ve her batch'te (Source) aynı sayıyı veriyor → bunlar kurulum doğrulaması için **birincil kapı**dır. Tüm adaptasyonlu yöntemler (TENT'ten ROID'e) tohum/uygulama/hiperparametre varyansı taşır ve ancak "ikincil/zayıf çıpa"dır.
Önemli: BN-1 sonucu batch boyutuna bağlıdır (batch 200: 20.4; batch 64: 20.96 [türev]); küçültülmüş protokolde batch'i değiştirirsek çıpa ancak batch 200 için geçerlidir.

### 2.3 `replikasyon_kapisi.py` argümanları (hata = küçük iyi → `--yon min`)

Kapı mantığı (betikten): YEŞİL = baseline ortalaması [lit−tol, lit_ust+tol] içinde; SARI = dışında ama 2×tol içinde; KIRMIZI = daha kötü veya **daha iyi** (sızıntı/protokol şüphesi). `--kok`, `--baseline` iş akışına göre doldurulur.

Tolerans gerekçesi: (i) deterministik yöntemler → literatür 1 ondalığa yuvarlı (±0.05) + CPU/GPU kayan nokta farkı (150 000 tahmin; 1 tahmin = 0.00067 puan) → **0.10**; (ii) stokastik/uygulamaya duyarlı yöntemler → tolerans ≈ bildirilen std'nin 1–2 katı veya kaynaklar arası aralık genişliğinin yarısı, en az 0.3 (CoTTA: 2×0.16≈0.3→0.4; TENT: std 1.19 olduğu için 1.2; 3×std almak kapıyı anlamsızlaştırırdı); kütüphane–bağımsız (Yu/Majumdar) fark büyükse bu değerler kapıya girmez, SARI bandında raporlanır. Tolerans tamamen yazarın gerekçeli seçimidir, literatürden türetilmiş tek bir kural yoktur.

```
# Source (BN-0) — KESİN çıpa
--yon min --metrik ortalama_hata_yuzde --lit 43.5 --lit-ust 43.51 --tolerans 0.10 \
  --kaynak "Wang vd. CoTTA CVPR 2022 T2 (arXiv 2203.13591); Marsden vd. WACV 2024 T1; Yu vd. arXiv 2307.03133 T3 (acc 56.49); WRN-28-10 RobustBench Standard, sev 5, 10000x15"

# BN-1 (batch 200) — KESİN çıpa (batch 64 için 20.96 farklı protokol, kapıya GİRMEZ)
--yon min --metrik ortalama_hata_yuzde --lit 20.4 --lit-ust 20.44 --tolerans 0.10 \
  --kaynak "Wang vd. CoTTA T2 (BN Adapt 20.4); Marsden vd. ROID T1 (20.4); Majumdar vd. arXiv 2608.22233 (79.56 acc -> 20.44, batch 200)"

# TENT (sürekli, bs200, Adam 1e-3, 1 adım) — zayıf çıpa
--yon min --metrik ortalama_hata_yuzde --lit 20.0 --lit-ust 20.7 --tolerans 1.2 \
  --kaynak "ROID T1 (20.0, std 1.19, T12); CoTTA T2 TENT-continual 20.7"
#   gerekçe: bildirilen std 1.19 ≈ tolerans; aralık genişliği 0.7. Alan-başına-sıfırlama (18.58) ve batch 64 (20.22) farklı protokol → kapıya girmez.

# EATA — zayıf (tek kütüphane kaynağı; bağımsız Yu 18.49 batch 64)
--yon min --metrik ortalama_hata_yuzde --lit 17.9 --lit-ust 18.5 --tolerans 0.5 \
  --kaynak "ROID T1 (17.9, std 0.15); Yu vd. T3 EATA (81.51 acc -> 18.49, batch 64)"

# SAR — zayıf; kütüphanede BN-1'e eşit (anomali). Yu 18.01 batch 64, farklı HP
--yon min --metrik ortalama_hata_yuzde --lit 20.4 --lit-ust 20.4 --tolerans 0.5 \
  --kaynak "ROID T1 (SAR 20.4 = BN-1 20.4); NOT: Yu vd. T3 SAR 18.01 (batch 64) farklı protokol"

# CoTTA — orta
--yon min --metrik ortalama_hata_yuzde --lit 16.2 --lit-ust 16.5 --tolerans 0.4 \
  --kaynak "CoTTA T2 (16.2, std 0.1, 5 tohum); ROID T1 (16.5, std 0.16)"

# RoTTA — zayıf
--yon min --metrik ortalama_hata_yuzde --lit 17.5 --lit-ust 19.3 --tolerans 0.5 \
  --kaynak "ROID T1 (19.3, std 0.07); ViDA arXiv 2306.04344 T13 (17.5, kaynak belirtilmemiş)"

# RMT — kütüphane/makale çelişkisi; kapı yalnız aralık içinde "SARI" kabul eder, karar kullanıcıya
--yon min --metrik ortalama_hata_yuzde --lit 14.5 --lit-ust 17.0 --tolerans 0.5 \
  --kaynak "RMT CVPR 2023 T1 (14.5±0.09, kaynaksız-test); ROID T1 (17.0±0.34)"

# ROID — tek kaynak
--yon min --metrik ortalama_hata_yuzde --lit 16.2 --lit-ust 16.2 --tolerans 0.4 \
  --kaynak "Marsden vd. ROID WACV 2024 T1 (16.2±0.05, 5 çalışma)"

# AdaContrast — RMT ve ROID aynı sayı (ortak kaynak olası)
--yon min --metrik ortalama_hata_yuzde --lit 18.5 --lit-ust 18.5 --tolerans 0.3 \
  --kaynak "RMT T1 (18.5); ROID T1 (18.5±0.04)"
```
**Küçültülmüş protokol uyarısı:** Bu bantlar tam 10 000×15'e göredir. Alt-örneklemde (n görüntü/bozulma, aynı 15 bozulma) sonlu-popülasyon düzeltmeli binom SE [türev, bağımsızlık varsayımıyla — aynı temel görüntüler 15 bozulmada tekrar ettiği için gerçek SE'nin **alt sınırıdır**]: BN-1 (p≈0.204): n=1000 → ≈0.31 puan, n=2000 → ≈0.21, n=5000 → ≈0.10; Source (p≈0.435): n=1000 → ≈0.38, n=2000 → ≈0.26, n=5000 → ≈0.13. Öneri: Source ve BN-1 yalnız ileri geçiş olduğundan **tam veri (150 000)** üzerinde bir kez koşturulup kapıdan geçirilmeli; alt-örneklem sonuçları ancak bu tam-veri değerine bağlanarak raporlanmalı.

---

## 3. "Eşit olmayan bütçe / adil karşılaştırma" literatürü ve özgünlük

**Doğrulanan ilgili çalışmalar:**

1. **Zhao vd., "On Pitfalls of TTA" (ICML 2023, TTAB)** `zhao_2023_pitfalls`. Varlığı doğrulandı (PMLR 202:42058–42080). On algoritma, farklı kayma türleri, iki protokol; "tutarlı ayar eksikliği" eleştirisi; Ek A'da önceki çalışmaların öğrenme oranı, **test mini-batch başına adaptasyon adımı**, mini-batch boyutu, optimizer, çevrimiçi/episodik gibi ayarlarda farklı olduğu belirtiliyor; "modeli sıfırlayıp sıfırlamama konusunda bile fikir birliği yok". Batch-boyutu adaletsizliğini tek-örnek yöntemler için gradyan biriktirerek gideriyorlar. Adım sayısı için en çok 25–50 adım tarıyorlar; TENT/SHOT'ta yanlış hiperparametre kaybı en çok **59.2 / 64.4 puan**; SHOT'ta adım artışıyla önce artıp (69.2→70.9) sonra düşme (68.4) [rapor]. **Hesaplama maliyeti/ileri-geri geçiş sayısı normalizasyonu yok.**
2. **Yu vd. (2023)** `yu_2023_ttabench`: 13 yöntem + çok-epoch varyantları, tek PyTorch çatısı, batch 64 sabit. Sayfa içeriğinde açık bir çalışma zamanı/hesaplama analizi **bulunamadı** (HTML'in okunan bölümüne dayanır; tam metin taranmadı). Çok-epoch (E10) kazançları var (§4a).
3. **Alfarra vd., ICML 2024** `alfarra_2024_timeconstraints` (PMLR 235:976–991): akışın sabit hızda geldiği, yavaş yöntemin batch atladığı **gerçek-zamanlı protokol**. Göreli hız C(g): AdaBN 1, TENT 3, EATA 3, SAR 8, CoTTA 103, MEMO 54, DDA 810 (ImageNet-C, ResNet-50, **GPU duvar saati**, temel modele normalize); çevrimiçi protokolde ImageNet-C hata: TENT 57.3→61.6, EATA 52.0→55.6, SAR 56.2→63.4, CoTTA 61.5→68.0 (çevrimdışı→çevrimiçi). Sonuç: "basit ve hızlı yöntemler yavaş yöntemlerden iyi olabilir; SHOT, SAR'ı geçiyor". CIFAR-10-C'de yalnız tek RoTTA deneyi (ResNet-18). → **Bütçeyi "zaman akışı" olarak tanımlıyor, "eşit güncelleme sayısı" olarak değil.**
4. **Sreeram vd., Tempora, ICML 2026** `sreeram_2026_tempora` (kabul; arXiv 2602.06136): zamansal kısıt altında 11 yöntem, 750+ değerlendirme, sıralamaların kararsız olduğu; ayrık/sürekli/amorti fayda ölçütleri. Alfarra çizgisinin devamı; **eşit güncelleme bütçesi değil, gecikme faydası**.
5. **EATA / SAR makalelerinin kendi maliyet sütunları:** EATA T'de #forward/#backward (CIFAR-10-C ResNet-26: Tent 10 000 geri geçiş, ETA 8 192, EATA 8 153; hata 20.2/19.4/19.7 — taban ResNet-26 28.4); SAR T6'da 50 000 görüntü için geri geçiş: Tent 50 000, EATA 26 196, SAR 12 710×2; GPU süresi 110/114/115 s (ImageNet-C). Yani **geri geçiş sayısı sayma uygulaması vardır**, fakat yöntemler tek tek, kendi makalesinde ve yalnız kendi baz çizgisine karşı sayılıyor.
6. **Majumdar vd. (Ağustos 2026 ön-baskı)** `majumdar_2026_condition`: aynı WRN-28-10 Standard, batch 200, BN-Adapt/TENT/EATA (CoTTA/SAR değerlendirilmemiş), 75 koşul; "yardım/zarar/etkisizlik" analizi. İleri/geri geçiş sayısı veya bütçe eşleştirmesi **raporlanmıyor**. En yakın doğrudan çakışma (aynı veri seti/model/üç yöntem), ancak amaç farklı.
7. **Diğerleri:** RDumb `press_2023_rdumb` (uzun akışta çöküş; periyodik sıfırlama baz çizgisi); EcoTTA `song_2023_ecotta` (bellek verimliliği), FOA `niu_2024_foa` (yalnız ileri geçiş; ileri-geçiş sayısı eşlenmiş karşılaştırmalar), TTA-VLM `sheng_2025_ttavlm` (VLM; çalışma zamanı + bellek ölçümü; CIFAR-C değil), anket `liang_2024_survey`. Bir 2026 sürekli-TTA anketi (arXiv 2607.08164) "karşılaştırmalı benchmark" iddiasında; yazarları/protokolü doğrulanamadı, bib'e eklenmedi.

**Arama sonucu (olumsuz bulgu, kanıt değil):** "eşit güncelleme sayısı + eşit batch + ileri/geri geçiş maliyeti normalizasyonu" ile Döbler kütüphanesindeki tüm yöntemleri CIFAR10-C'de koşturan bir çalışma bulunamadı (çok sayıda arama; ancak tam kapsama garantisi yok).

**Özgün katkı açısı (önerilen konumlandırma):**
- Çerçeve "adil karşılaştırma" tek başına **yeni değil** (TTAB, Yu vd., Alfarra, Tempora). Özgün kısım: bütçeyi **sayılabilir, donanımdan bağımsız birim** olarak tanımlamak — (F) toplam ileri geçiş (artırma/çift-ileri dahil, ör. CoTTA artırma-ortalaması, SAR'ın 2 ileri+2 geri, EATA/RMT için kaynak-veri maliyeti), (B) geri geçiş/parametre güncelleme sayısı, ve CPU duvar-saati — ve kütüphanedeki yöntemleri bu eşit-bütçe altında yeniden sıralamak.
- Alfarra/Tempora "zamana eşit" sorar; bu konu "güncelleme sayısına eşit" sorar → tamamlayıcı. Alfarra'nın "basit/hızlı kazanır" bulgusunun **CIFAR-10-C/küçük model/CPU** ve eşit-güncelleme altında tekrarlanıp tekrarlanmadığı sorusu açık bir boşluk.
- Konumlandırma cümlesi önerisi: "Mevcut benchmark'lar yöntemleri kendi önerilen adım/batch/hiperparametreleriyle koşturur; biz adaptasyon bütçesini (F,B) sabitleyip sıralamanın nasıl değiştiğini ölçeriz."

**Çakışma/yenilik riskleri (açık):**
- **R1 (YÜKSEK) — hibrit:** "norm istatistiği + seçici entropi" zaten **EATA/ETA ve SAR'ın özü** (BN test-batch istatistiği + güvenilir-örnek entropi filtresi + BN afin parametre güncellemesi). Özgün yöntem iddiası zayıf; hibrit yeni yöntem değil, bütçe-normalize edilmiş **minimal baz çizgisi/ablasyon** olarak sunulmalı. Yenilik ancak "aynı bütçede EATA/SAR'a eşit veya daha ucuz" ampirik iddiasında olabilir.
- **R2 (ORTA):** Majumdar vd. 2026 aynı CIFAR-10-C/WRN-28-10/batch 200 üzerinde BN-Adapt, TENT, EATA'yı karşılaştırıyor; makalenin ilgili çalışmalar bölümünde anılmalı; farkımız bütçe eşleştirme + CoTTA/SAR/RoTTA/RMT/ROID kapsamı.
- **R3 (ORTA):** Alfarra/Tempora hesaplama-farkında değerlendirmeyi zaten kurdu; bütçeyi "eşit güncelleme" olarak tanımlama farkını açıkça yazmak gerekir.
- **R4 (DÜŞÜK-ORTA):** "Kütüphane kendi benchmark'ını yayımlıyor" — onların tablosu eşit bütçeli değil (her yöntem kendi yaml'ında: SAR 2×geri geçiş SGD+SAM, EATA Fisher için 2000 kaynak örnek, RMT 50 000 örnek ısınma, CoTTA artırma-ortalaması); bu eşitsizlikler katkının dayanağı, ama kütüphane yazarlarının bunu zaten kabul ettiğine dair doğrudan bir ifade bulunmadı.

---

## 4. Manipülasyon başına literatürde bildirilen etki büyüklükleri

Tüm hata değerleri CIFAR10-C WRN-28, şiddet 5, aksi belirtilmedikçe.

### (a) Batch boyutu ve güncelleme sayısı etkisi
| Etki | Değer | Kaynak |
|---|---|---|
| BN-1: batch 200 → 64 | 20.4 → 20.96 (**+0.5/0.6**) [türev] | CoTTA T2 / Majumdar (200) ve Yu T3 (64) |
| BN-adapt: batch 512→128→32 (6 bozulma, şiddet 3+5, doğruluk) | 83.62 → 83.35 → 82.27 (**512→32: −1.35 puan doğruluk**) | Majumdar T7 |
| TENT batch duyarlılığı | 84.77 (512), **85.06 (128)**, 83.82 (32): tepe 128'de, tekdüze değil; TENT−BN farkı +1.15…+1.71 puan doğruluk | Majumdar T7 [türev fark] |
| EATA ≈ BN | batch 32/128/512'de BN'den +0.01/+0.04/+0.18 puan | Majumdar T7 [türev] |
| Batch 1'de BN'li TENT | ≈%0.1 doğruluk (çöküş), ImageNet-C ResNet-50-BN | SAR makalesi T4 [rapor] |
| Çok-epoch (E10, tek geçişe karşı), doğruluk | Tent 79.78→81.70 (**+1.92**), EATA 81.51→82.85 (**+1.34**), SAR 81.99→82.60 (**+0.61**), CoTTA 80.67→84.08 (**+3.41**) | Yu vd. T3 [türev fark] |
| Güncelleme sayısı (RMT) | 1 güncelleme 13.9 → 4 güncelleme 12.5 (**−1.4**, kaynak yeniden oynatmalı); GTTA-MIX (4 güncelleme) 15.6 | RMT T1 |
| Aşırı adaptasyon | SHOT Gauss gürültüsü: 69.2→70.9 sonra 68.4 (doğruluk; adım artınca düşüş) | TTAB §4.1 |
| Geri geçiş sayıları (maliyet) | Tent 10 000 / ETA 8 192 / EATA 8 153 (CIFAR-10-C, ResNet-26); SAR 12 710×2 vs Tent 50 000 (ImageNet-C) | EATA T, SAR T6 |
| Gerçek-zaman maliyet oranı C(g) | TENT 3, EATA 3, SAR 8, CoTTA 103 (ImageNet-C GPU) | Alfarra T1 + ek |

→ **Beklenen etki (hipotez kartı):** güncelleme sayısını 1→~4 katına çıkarmak sürekli kurulumda hatayı yaklaşık **0.6–3.4 puan** (yöntem bağımlı; CoTTA en büyük, SAR en küçük) düşürür; batch 200→64 BN-1'i **+0.5 puan** (tam veri), batch 512→32 ~**+1.35 puan** (altküme: 6 bozulma, şiddet 3+5) kötüleştirir. Eşit güncelleme bütçesi altında yöntemler arası **sıra** değişimi literatürde CIFAR-10-C için bildirilmedi (açık soru).

### (b) Norm istatistiği + seçici entropi hibritleri
Hata farkları (BN-1'e göre, **negatif = iyileşme**):
- TENT: −0.4 (kütüphane, 20.0) … +0.3 (CoTTA T2, 20.7) [continual, bs200]; bağımsız Yu: −0.74 (bs64); Majumdar (alan başına sıfırlama): −1.86.
- EATA (BN-stat + güvenilirlik + çeşitlilik filtresi + Fisher): kütüphane **−2.5** (17.9); Yu **−2.47** (bs64, 18.49 vs 20.96); Majumdar kapsamlı olmayan yeniden uygulama **−0.13** (BN'e çökmüş). → Aynı hibrit yapının kazancı **0…−2.5 puan** ve uygulamaya aşırı duyarlı.
- SAR: kütüphane **0.0** (BN-1'e eşit); Yu **−2.95** (bs64).
- CoTTA −4.2, RMT −5.9 (14.5), RMT 4 güncelleme −7.9 (12.5): BN afin güncellemesi dışındaki yöntemler.
- Tüm-ağ düzeyi tavan: ROID 16.2, CoTTA 16.2.
- **Seçici entropinin maliyet etkisi:** EATA'da geri geçiş **−18.5%** (8 153/10 000) [türev]; hata Tent'ten 0.5 puan **düşük**.

→ **Beklenen etki (hibrit, yalnız BN afin parametre + güvenilir-örnek entropi):** BN-1'e göre **−0.5…−2.5 puan** (hedef bölge ≈ 17.9–19.9); TENT'e göre −0.4…−2 ; EATA'ya göre ±0.5.
→ **"Görülmemiş kadar iyi" eşiği (şüphe/KIRMIZI eşikleri):** hibrit hata **< 16.2** (ROID/CoTTA'yı geçer) → protokol/sızıntı şüphesi; **< 14.5** (kaynaksız-test RMT'nin bildirilen en iyisi) → kesinlikle şüpheli; BN-1'e göre kazanç **> 6 puan** (RMT'nin 5.9'u) şüpheli. Hibrit hatası **> 20.4** (BN-1'den kötü) → zarar bulgusu olarak raporlanabilir (TENT-continual 20.7 örneği var). Geri geçiş **tasarrufu** literatürde %18 (EATA, CIFAR-10-C ResNet-26: 8 153/10 000) ile %48 (EATA, ImageNet-C: 26 196/50 000) arasında [türev]; CIFAR-10-C'de > %50 tasarruf + eşit hata olağan dışıdır (kaynak: EATA/SAR makaleleri).

### (c) Yöntem × bozulma grubu etkileşimi
**Grup ortalamaları** (CoTTA Tablosu 2, sürekli, her bozulma için bildirilen değerlerden **benim hesabım [türev]**; gürültü = gaussian/shot/impulse; bulanıklık = defocus/glass/motion/zoom; hava = snow/frost/fog/brightness; dijital = contrast/elastic/pixelate/jpeg; genel ortalamalar 43.5/20.45/20.69/16.15 ile tutarlı):

| Grup | Source | BN-1 | PL | TENT-cont. | CoTTA |
|---|---|---|---|---|---|
| Gürültü | 70.3 | 30.2 | 26.9 | 24.7 | 24.1 |
| Bulanıklık | 44.5 | 18.6 | 18.5 | 19.0 | 15.4 |
| Hava | 25.4 | 14.6 | 15.3 | 17.1 | 12.2 |
| Dijital | 40.5 | 20.9 | 20.2 | 22.9 | 14.9 |

Yorum [türev]: TENT-continual BN-1'e göre **gürültüde −5.5**, bulanıklıkta +0.4, havada **+2.5**, dijitalde **+2.1** (kötü) → entropi minimizasyonu gürültüde kazanır, sonraki bozulma gruplarında birikimli hata verir (tek koşu; bu tablonun TENT/BN-1 sütunları için std bildirilmemiş). Tekil örnekler: brightness Source 9.3, BN 8.4, TENT 12.2; contrast BN 12.6, TENT 20.3 (CoTTA T2). Bağımsız (alan başına sıfırlama, 5 şiddet ortalaması, doğruluk puanı kazancı, Majumdar T3): gürültü BN +25.9 / TENT +28.0 / EATA +26.1; bulanıklık +14.4/+15.4/+14.5; dijital +7.3/+8.4/+7.3; hava +4.6/+5.1/+4.6 → **sıralama gürültü > bulanıklık > dijital > hava**, kazanç büyüklüğü şiddetle artar (şiddet 1: +3.5…+4.0; şiddet 5: +23.1…+24.9). Düşük şiddette brightness/fog/contrast/defocus koşullarının %8.0–9.3'ünde her üç yöntem Source'un altında [rapor].
→ **Beklenen etki:** en büyük yöntem farkı **gürültü grubunda** (≈ 5–6 puan TENT–BN), en küçük hava/dijital; sürekli kurulumda seçici entropi hava+dijital gruplarında TENT'in BN-1'e göre **+2 puanlık** zararını azaltmalı (hipotez: hibrit ≤ BN-1 + 0.3).

---

## 5. Değerlendirme protokolü ayrıntıları ve bilinen tuzaklar

1. **BN istatistik modu:** Source/BN-0 = eval çalışan istatistik; BN-1 = yalnız mevcut batch istatistiği (alpha=1; kütüphanede `norm_test`, `BN.ALPHA` varsayılan 0.1 `norm_alpha` için). TENT/EATA/SAR/CoTTA hep batch istatistiği kullanır; SAR kodunda `track_running_stats=False`, `running_mean=None` [kod]. Karıştırma = en sık replikasyon hatası. Son batch kısa kalırsa (n bs'e bölünmezse, `drop_last=False`) BN gürültülü olur → alt-örnekleme boyutu 200'ün katı olmalı.
2. **Batch boyutu:** çıpalar batch 200 (CoTTA kodu/yerel yaml). Tent makalesi 128, EATA 64, SAR 64, Yu 64, TTAB (SGD ve gradyan biriktirme ile) ayrı. Batch'i bütçe eşitlemesi için sabitlerken çıpa karşılaştırması yalnız 200'de yapılır.
3. **Sıra ve sınıf dengesi:** Sürekli kurulumda bozulma sırası sonucu değiştirir (sabit sıra §1'de). CIFAR-10-C dosyalarında bozulma içi örnek sırası sabit (karıştırma yok [kod]); alt-örneklemde **sınıfa göre sıralama yapılmamalı** — korelasyonlu (sınıf sıralı) akışta kütüphane tablosu: RN-26 GN CIFAR10-C'de Source 32.7, TENT **87.6**, EATA 40.8, SAR 37.1, CoTTA 44.5, RoTTA 33.7, AdaContrast 30.5, RMT 57.5, ROID 15.9, LAME 11.3 (benchmark.md "Correlated"; WRN-28 DEĞİL). Karışık alanlar (WRN-28): Source 43.5, BN-1 33.8, TENT **44.1** (Source'tan kötü), EATA 28.6, SAR 33.8, CoTTA 32.5, RoTTA 33.4, AdaContrast 26.2, RMT 31.0, ROID 28.0.
4. **Sıfırlama ≠ aynı şey:** Döbler `reset_each_shift` = alan (bozulma) başına sıfırlama; TTAB "episodic" = sıfırlama **her batch** sonrası (örn. TTAB T2: TENT episodik 26.9, online 21.7; CoTTA episodik 25.3, online 42.5 — TTAB'ın modeli/başlangıcı farklı, baz çizgi 44.3); Majumdar = koşul başına taze kopya. "Continual vs reset" sütunu mutlaka adlandırılmalı; TENT'te fark ≈ 1.4–2.1 puan (18.58 vs 20.0–20.7, farklı uygulamalar → kaba).
5. **Checkpoint kaynağı:** RobustBench `Standard` (Google Drive kimliği yukarıda); Tent makalesi kendi ResNet-26'sını eğitti (Source 40.8); EATA ResNet-26 (taban 28.4, 75 koşul ortalaması); karıştırmak çıpa kaymasına yol açar. RobustBench JSON'daki `corruptions_acc = 73.46` 75 koşul ortalamasıdır (şiddet 5 için 56.49 doğruluk / 43.51 hata). RobustBench PyPI örneğinde fog için Standard doğruluğu 74.4 (n_examples bilinmiyor) — CoTTA Source fog hatası 26.0 ile tutarlı sayılabilir ama kıyas doğrulanmadı.
6. **Hata oranı tanımı:** çevrimiçi hata — tahmin, o batch üzerinde güncellemeden **önce/aynı ileri geçişte** alınır (kütüphane `forward_and_adapt` ilk çıktıyı döner [kod: sar.py]); ortalama 15 bozulmanın eşit ağırlıklı ortalaması (her biri 10 000 → havuzlama ile aynı). Bazı makaleler ortalama **doğruluk** raporlar (Yu, Majumdar); hata = 100 − doğruluk. Çevrimdışı çok-epoch değerlendirmeyle (Yu E10, Tent CIFAR) karıştırılmamalı.
7. **Tohum:** Kütüphane CIFAR-C'de görüntü sırası sabit olduğundan benchmark std'leri küçük (ROID 0.05); bizim küçültülmüş protokolde tohum = alt-örneklem + akış sırası (konu.md) → std'ler literatürden **büyük** olacak; çıpa bantları bu yüzden tam veride Source/BN-1 ile sınırlı tutulmalı.
8. **Eşitsiz yan maliyetler:** EATA Fisher için 2000 kaynak örnek (yaml `NUM_SAMPLES 2000`), RMT 50 000 örneklik ısınma (`NUM_SAMPLES_WARM_UP`), CoTTA artırma-ortalaması + her batch'te öğretmen ileri geçişi, SAR = 2 ileri + 2 geri (SAM) — bütçe tanımına dahil edilmeli; "kaynaksız" etiketi ayrı sütun olmalı.
9. **SAR=BN-1 anomalisi:** kütüphanede iki kurulumda aynı ondalığa eşit (20.4/20.4; 33.8/33.8). Küçültülmüş koşuda SAR'ın gerçekten güncellenip güncellenmediği (filtre eşiği `margin_e0=0.4 ln C`, sıfırlama eşiği `RESET_CONSTANT_EM=0.2`, SGD lr 1e-3 [kod]) günlükle doğrulanmalı.
10. **Donanım:** CPU koşuları GPU'ya göre kayan nokta farkı üretir (≤ birkaç tahmin); Alfarra'nın duvar-saati C(g) değerleri GPU'dandır → CPU için yeniden ölçülmeli (ön-uçuş).

---

## 6. Başlangıç BibTeX
`<WS>\notlar\references-cekirdek.bib` (29 kayıt). Doğrulanamayan alanlar bib içinde `DOĞRULANAMADI` notu taşır: CoTTA/RMT/ROID/FOA sayfa aralıkları, GTTA IJCNN venue'sünün yayıncı sayfası, survey cilt/sayfa. Hiçbir künye/sayı uydurulmadı; CVF (403) ve OpenReview (doğrulama ekranı) doğrudan açılamadı, arXiv/PMLR/ar5iv ile çapraz doğrulandı.

---

## Kaynak listesi (URL + erişim 2026-12-17)
- Depo/commit: https://github.com/mariodoebler/test-time-adaptation/commit/8b2ed63255d906b6b0afaefc6ae630b9ec4bdaa1 ; https://api.github.com/repos/mariodoebler/test-time-adaptation
- RMT https://arxiv.org/abs/2211.13081 ; ROID https://arxiv.org/abs/2306.00650 ; CoTTA https://arxiv.org/abs/2203.13591 (+ ar5iv) ; Tent https://arxiv.org/abs/2006.10726 ; EATA https://proceedings.mlr.press/v162/niu22a.html , https://ar5iv.labs.arxiv.org/html/2204.02610 ; SAR https://arxiv.org/abs/2302.12400 ; RoTTA https://arxiv.org/abs/2303.13899 ; AdaContrast https://arxiv.org/abs/2204.10377 ; LAME https://arxiv.org/abs/2201.05718 ; DeYO https://arxiv.org/abs/2403.07366
- TTAB https://proceedings.mlr.press/v202/zhao23d.html , https://ar5iv.labs.arxiv.org/html/2306.03536 ; Yu vd. https://arxiv.org/abs/2307.03133 ; Alfarra https://proceedings.mlr.press/v235/alfarra24a.html , https://arxiv.org/html/2304.04795v2 ; Tempora https://arxiv.org/abs/2602.06136 ; Majumdar https://arxiv.org/abs/2608.22233 ; RDumb https://arxiv.org/abs/2306.05401 ; FOA https://arxiv.org/abs/2404.01650 ; EcoTTA https://arxiv.org/abs/2303.01904 ; TTA-VLM https://arxiv.org/abs/2506.24000 ; Anket https://arxiv.org/abs/2303.15361
- RobustBench https://arxiv.org/abs/2010.09670 ; https://raw.githubusercontent.com/RobustBench/robustbench/master/model_info/cifar10/corruptions/Standard.json ; https://raw.githubusercontent.com/RobustBench/robustbench/master/robustbench/model_zoo/cifar10.py
- ViDA tablosu (RoTTA 17.5) https://arxiv.org/html/2306.04344 ; CIFAR-10-C https://arxiv.org/abs/1903.12261 ; WRN https://arxiv.org/abs/1605.07146 ; AdaBN/BN https://arxiv.org/abs/2006.16971 , https://arxiv.org/abs/2006.10963
- Yerel dosyalar: `rakip\tta\README.md`, `rakip\tta\classification\benchmark.md`, `cfgs\cifar10_c\*.yaml`, `conf.py`, `methods\sar.py`.
