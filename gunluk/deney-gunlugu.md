# Deney Günlüğü — 2b.2 TTA (2026-12-17 → 2026-12-27)

Makalenin "Deney kaydı" ve "Başarısız denemelerin analizi" bölümlerini besler. Ayrıntı: `hipotezler/H00–H08.md`, `sonuclar/karar.md`, `sonuclar/k5-test-sonuc.md`.

## Tur tablosu
| Tur | Hipotez | Ebeveyn → Varyant | Kuyruk / koşum | Ana sonuç (doğrulama; ort., 3 seed) | Δ vs ebeveyn | Karar | Öğrenilen |
|---|---|---|---|---|---|---|---|
| 0 | K3 replikasyon | — → Source/BN-1/TENT/EATA (test, n=1000 TENT/EATA) | k3-baseline-v2 | 43.51 / 20.35 / 19.66 / 19.18 | — | 3 YEŞİL + EATA SARI (kullanıcı onaylı) | EATA literatürden +0.7 yüksek; alt-örnekleme şüphesi |
| 1 | H00 | referans, n=1000 | k4-r1-v2 | BN-1 16.08, TENT 15.80, EATA 15.83, Source 42.56 | — | referans | doğrulama bölgesinde kazanç ≈0.25–0.3 |
| 1 | H01 | EATA → ETA (Fisher kapalı) | k4-r1-v2 | ETA = EATA 15.83 | 0.00 | TUT (bulgu) | bit-bit aynı; süre −%32 |
| 1 | H02/H02b/H02c | BN-1 → EMA-BN | k4-r1-v2, k4-r2a | n=1000 38.49; n=3000 32.21 | +22.4 / +16.1 (kötü) | İNCELE→TUT (bulgu) | akış uzunluğuna çok duyarlı; ilk beklenti yanlıştı |
| 1 | H03 | TENT eşit güncelleme oranı | — | koşulmadı | — | ÖLDÜR | ön-koşul yanlış: EATA da her batch güncelliyor |
| 2 | H04 | akış uzunluğu n=1000→3000 | k4-r2b | TENT G +0.28→+0.76; ETA +0.26→+0.92 | — | TUT (bulgu) | tahmin (küçülme) kaçtı, kazanç büyüdü |
| 2 | H05 | BN-1 → SAR | k4-r2b | SAR 16.08 = BN-1 | 0.00 | ÖLDÜR | her batch sıfırlama (eşik 0.2) |
| 2 | H06 | TENT → TENT 2 adım (SAR kontrolü) | k4-r2b | 15.84 vs 15.80 | −0.04 | ÖLDÜR | eşit geri-geçiş sayısı kazandırmaz |
| 3 | H07 | eğri n=6000 | k4-r3, k4-r3-v2 | TENT +1.25, ETA +1.43 | — | TUT (bulgu) | eğri artıyor, doyma yok |
| K5 | H08 | test akışı, n=3000, 15 bozulma | k5-test, -v2, -v3 | BN-1 20.55, TENT 18.67, ETA 17.94, EMA 29.01 | G +1.88 / +2.61 | karar B | bulgu test'te yinelendi |

## Arıza / beklenti ihlali kayıtları
| Tarih | Belirti | Hipotez | Teşhis | Kök neden | Düzeltme | Geçersiz koşum |
|---|---|---|---|---|---|---|
| 12-17 | eata/rmt/gtta TypeError | K3 | imza karşılaştırması | `get_source_loader` imza uyumsuzluğu | `scripts/tta_baslat.py` (rakip dosyası değişmedi) | — |
| 12-18 | EMA-BN +22 puan (beklenen +1..+6) | H02 | `bn.py` okundu | EMA-BN 2 ileri geçiş, zaman sabiti ≈10 batch | H02b düzeltme kartı | — |
| 12-23 | SAR = BN-1 bit-bit | H05 | reset sayacı (20 = 4×5) | her batch sıfırlama, eşik 0.2 | bulgu olarak raporlandı | — |
| 12-22/12-23/12-24/12-25 | kullanıcı durdurdu (4 kez) | k4-r1, k4-r3, k5-test, k5-test-v2 | yetim damgalama | TaskStop | yetim koşumlar rc=96, devam kuyruğu | 4 yetim koşum (kullanılmadı) |
| 12-24/12-25 | koşum ≈2× yavaş (6007 s, 6515 s, 4633 s) | H07/H08 | metrik denetimi | makine yavaşlaması varsayımı (kanıtsız) | süre için medyan | metrikler geçerli |

## Bütçe sayacı
Toplam ≈37.0 CPU-sa (142 damgalı koşum, `.done` süre toplamı) / sınır 40; tur 3 + K5 / sınır 6; durma kuralı (2 ardışık tur ΔError<0.5) tur 2'de sağlandı; H07 ve H08 durma kuralından sonra, kullanıcı yetkisiyle karakterizasyon/karar kartı olarak açıldı.