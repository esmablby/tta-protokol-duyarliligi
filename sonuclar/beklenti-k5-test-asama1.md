# Beklenti Kapısı — kuyruk `k5-test` aşama 1 → **GEÇTİ**
*2026-12-24 16:19* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k5-test.beklenti.json` · 4 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h08_bn1 | 1 | 27.5 | 27.5 | 27.4 |
| h08_tent | 1 | 27.5 | 27.5 | 41.9 |
| h08_eta | 1 | 27.5 | 27.5 | 38.2 |
| h08_ema | 1 | 54 | 54 | 37.0 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | h08_bn1: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | aralik | h08_tent: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | aralik | h08_eta: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | aralik | h08_ema: ort 54 ∈ [0, 100] (tanım) |
| 🟢 OK | min_kosum | 4 başarılı koşum (en az 4) |
