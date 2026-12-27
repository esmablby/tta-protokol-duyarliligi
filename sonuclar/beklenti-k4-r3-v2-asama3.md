# Beklenti Kapısı — kuyruk `k4-r3-v2` aşama 3 → **GEÇTİ (uyarılı)**
*2026-12-24 16:14* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r3-v2.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h07_tent | 3 | 14.76 | 15.09, 14.4, 14.78 | 2223.1 |
| h07_eta | 3 | 14.58 | 15.18, 13.87, 14.69 | 3498.5 |
| h07_bn1 | 2 | 15.8 | 15.56, 16.04 | 1079.6 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | h07_tent: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h07_eta: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h07_bn1: seed'ler farklı |
| 🟢 OK | aralik | h07_bn1: ort 15.8 ∈ [8, 35] (TAHMİN: H00/H02c/H04 val sonuçları (BN-1 ≈16, TENT ≈15.3-15.8) etrafında geniş) |
| 🟢 OK | aralik | h07_tent: ort 14.76 ∈ [8, 35] (TAHMİN: H00/H02c/H04 val sonuçları (BN-1 ≈16, TENT ≈15.3-15.8) etrafında geniş) |
| 🟢 OK | aralik | h07_eta: ort 14.58 ∈ [8, 35] (TAHMİN: H00/H02c/H04 val sonuçları (BN-1 ≈16, TENT ≈15.3-15.8) etrafında geniş) |
| 🟢 OK | tavan | h07_tent vs h07_bn1: kazanç +1.04 ≤ tavan 3  |
| 🟢 OK | tavan | h07_eta vs h07_bn1: kazanç +1.22 ≤ tavan 3  |
| 🟢 OK | ikincil_aralik | h07_tent/s1 sure_sn=2268 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_eta/s1 sure_sn=2286 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_bn1/s2 sure_sn=1078 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_tent/s2 sure_sn=2168 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_eta/s2 sure_sn=2203 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_bn1/s3 sure_sn=1081 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_tent/s3 sure_sn=2233 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_eta/s3 sure_sn=6007 ∈ [1,18000] |
| 🟡 UYARI | min_kosum | 8 başarılı koşum (en az 9) |
