# Beklenti Kapısı — kuyruk `k4-r2b` aşama 2 → **GEÇTİ**
*2026-12-23 11:45* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r2b.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h05_sar | 2 | 20.63 | 22.42, 18.84 | 700.6 |
| h06_tent2 | 2 | 20.62 | 22.25, 19 | 749.9 |
| h04_tent3k | 2 | 20.54 | 22.09, 19 | 463.0 |
| h04_eta3k | 2 | 20.5 | 22.09, 18.92 | 381.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | h05_sar: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h06_tent2: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h04_tent3k: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h04_eta3k: seed'ler farklı |
| 🟢 OK | aralik | h05_sar: ort 20.63 ∈ [8, 35] (TAHMİN: H00/H02c val sonuçları (BN-1 16.1, TENT 15.8) etrafında geniş) |
| 🟢 OK | aralik | h06_tent2: ort 20.62 ∈ [8, 35] (TAHMİN: H00/H02c val sonuçları (BN-1 16.1, TENT 15.8) etrafında geniş) |
| 🟢 OK | aralik | h04_tent3k: ort 20.54 ∈ [8, 35] (TAHMİN: H00/H02c val sonuçları (BN-1 16.1, TENT 15.8) etrafında geniş) |
| 🟢 OK | aralik | h04_eta3k: ort 20.5 ∈ [8, 35] (TAHMİN: H00/H02c val sonuçları (BN-1 16.1, TENT 15.8) etrafında geniş) |
| 🟢 OK | ikincil_aralik | h05_sar/s1 sure_sn=699.5 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h06_tent2/s1 sure_sn=694.6 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_tent3k/s1 sure_sn=395.8 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_eta3k/s1 sure_sn=401.1 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h05_sar/s2 sure_sn=700.9 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h06_tent2/s2 sure_sn=804.2 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_tent3k/s2 sure_sn=529.3 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h04_eta3k/s2 sure_sn=361.2 ∈ [1,14400] |
