# Beklenti Kapısı — kuyruk `k4-r2b` aşama 1 → **GEÇTİ**
*2026-12-23 10:29* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r2b.beklenti.json` · 4 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h05_sar | 1 | 27.5 | 27.5 | 66.0 |
| h06_tent2 | 1 | 27.5 | 27.5 | 100.4 |
| h04_tent3k | 1 | 27.5 | 27.5 | 103.8 |
| h04_eta3k | 1 | 27.5 | 27.5 | 109.2 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | h05_sar: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | aralik | h06_tent2: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | aralik | h04_tent3k: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | aralik | h04_eta3k: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | min_kosum | 4 başarılı koşum (en az 4) |
