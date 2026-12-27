# Beklenti Kapısı — kuyruk `k4-r2b` aşama 3 → **GEÇTİ**
*2026-12-23 15:02* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r2b.beklenti.json` · 12 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h05_sar | 3 | 16.08 | 16.52, 15.72, 16 | 809.8 |
| h06_tent2 | 3 | 15.84 | 16.18, 15.45, 15.9 | 798.0 |
| h04_tent3k | 3 | 15.33 | 15.77, 14.71, 15.53 | 1156.9 |
| h04_eta3k | 3 | 15.17 | 15.66, 14.48, 15.38 | 1170.5 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | h05_sar: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h06_tent2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h04_tent3k: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h04_eta3k: seed'ler farklı |
| 🟢 OK | aralik | h05_sar: ort 16.08 ∈ [8, 35] (TAHMİN: H00/H02c val sonuçları (BN-1 16.1, TENT 15.8) etrafında geniş) |
| 🟢 OK | aralik | h06_tent2: ort 15.84 ∈ [8, 35] (TAHMİN: H00/H02c val sonuçları (BN-1 16.1, TENT 15.8) etrafında geniş) |
| 🟢 OK | aralik | h04_tent3k: ort 15.33 ∈ [8, 35] (TAHMİN: H00/H02c val sonuçları (BN-1 16.1, TENT 15.8) etrafında geniş) |
| 🟢 OK | aralik | h04_eta3k: ort 15.17 ∈ [8, 35] (TAHMİN: H00/H02c val sonuçları (BN-1 16.1, TENT 15.8) etrafında geniş) |
| 🟢 OK | ikincil_aralik | h05_sar/s1 sure_sn=825.5 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h06_tent2/s1 sure_sn=784.2 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_tent3k/s1 sure_sn=1142 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_eta3k/s1 sure_sn=1161 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h05_sar/s2 sure_sn=809.3 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h06_tent2/s2 sure_sn=809.6 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_tent3k/s2 sure_sn=1168 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_eta3k/s2 sure_sn=1165 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h05_sar/s3 sure_sn=794.2 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h06_tent2/s3 sure_sn=800 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_tent3k/s3 sure_sn=1160 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_eta3k/s3 sure_sn=1184 ∈ [1,14400] |
| 🟢 OK | min_kosum | 12 başarılı koşum (en az 12) |
