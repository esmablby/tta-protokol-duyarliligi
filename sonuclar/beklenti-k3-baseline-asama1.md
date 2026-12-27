# Beklenti Kapısı — kuyruk `k3-baseline` aşama 1 → **GEÇTİ**
*2026-12-17 20:37* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k3-baseline.beklenti.json` · 4 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline_source | 1 | 70.5 | 70.5 | 33.1 |
| baseline_bn1 | 1 | 30 | 30 | 31.8 |
| baseline_tent | 1 | 30 | 30 | 52.0 |
| baseline_eata | 1 | 30 | 30 | 274.7 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | baseline_source: ort 70.5 ∈ [0.0, 100.0] (hata yüzdesi tanımı gereği [0,100]) |
| 🟢 OK | aralik | baseline_bn1: ort 30 ∈ [0.0, 100.0] (hata yüzdesi tanımı gereği [0,100]) |
| 🟢 OK | aralik | baseline_tent: ort 30 ∈ [0.0, 100.0] (hata yüzdesi tanımı gereği [0,100]) |
| 🟢 OK | aralik | baseline_eata: ort 30 ∈ [0.0, 100.0] (hata yüzdesi tanımı gereği [0,100]) |
| 🟢 OK | min_kosum | 4 başarılı koşum (en az 4) |
