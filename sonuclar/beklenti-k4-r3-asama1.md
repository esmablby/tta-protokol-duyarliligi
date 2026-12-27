# Beklenti Kapısı — kuyruk `k4-r3` aşama 1 → **GEÇTİ**
*2026-12-23 16:09* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r3.beklenti.json` · 3 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h07_bn1 | 1 | 27.5 | 27.5 | 31.8 |
| h07_tent | 1 | 27.5 | 27.5 | 40.5 |
| h07_eta | 1 | 27.5 | 27.5 | 64.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | aralik | h07_bn1: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | aralik | h07_tent: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | aralik | h07_eta: ort 27.5 ∈ [0, 100] (tanım) |
| 🟢 OK | min_kosum | 3 başarılı koşum (en az 3) |
