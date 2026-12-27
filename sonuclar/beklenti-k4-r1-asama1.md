# Beklenti Kapısı — kuyruk `k4-r1` aşama 1 → **GEÇTİ**
*2026-12-18 17:48* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r1.beklenti.json` · 6 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h00_source | 1 | 59 | 59 | 30.3 |
| h00_bn1 | 1 | 27.5 | 27.5 | 28.6 |
| h00_tent | 1 | 27.5 | 27.5 | 40.5 |
| h00_eata | 1 | 27.5 | 27.5 | 234.7 |
| h01_eta | 1 | 27.5 | 27.5 | 38.7 |
| h02_bnema | 1 | 54 | 54 | 37.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | h00_source: ort 59 ∈ [0, 100] (hata yüzdesi tanımı) |
| 🟢 OK | aralik | h00_bn1: ort 27.5 ∈ [0, 100] (hata yüzdesi tanımı) |
| 🟢 OK | aralik | h00_tent: ort 27.5 ∈ [0, 100] (hata yüzdesi tanımı) |
| 🟢 OK | aralik | h00_eata: ort 27.5 ∈ [0, 100] (hata yüzdesi tanımı) |
| 🟢 OK | aralik | h01_eta: ort 27.5 ∈ [0, 100] (hata yüzdesi tanımı) |
| 🟢 OK | aralik | h02_bnema: ort 54 ∈ [0, 100] (hata yüzdesi tanımı) |
| 🟢 OK | min_kosum | 6 başarılı koşum (en az 6) |
