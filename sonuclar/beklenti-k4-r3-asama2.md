# Beklenti Kapısı — kuyruk `k4-r3` aşama 2 → **GEÇTİ**
*2026-12-23 16:36* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r3.beklenti.json` · 6 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h07_bn1 | 2 | 20.63 | 22.42, 18.84 | 160.8 |
| h07_tent | 2 | 20.54 | 22.09, 19 | 299.2 |
| h07_eta | 2 | 20.5 | 22.09, 18.92 | 357.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | h07_bn1: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h07_tent: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h07_eta: seed'ler farklı |
| 🟢 OK | aralik | h07_bn1: ort 20.63 ∈ [8, 35] (TAHMİN: H00/H02c/H04 val sonuçları (BN-1 ≈16, TENT ≈15.3-15.8) etrafında geniş) |
| 🟢 OK | aralik | h07_tent: ort 20.54 ∈ [8, 35] (TAHMİN: H00/H02c/H04 val sonuçları (BN-1 ≈16, TENT ≈15.3-15.8) etrafında geniş) |
| 🟢 OK | aralik | h07_eta: ort 20.5 ∈ [8, 35] (TAHMİN: H00/H02c/H04 val sonuçları (BN-1 ≈16, TENT ≈15.3-15.8) etrafında geniş) |
| 🟢 OK | tavan | h07_tent vs h07_bn1: kazanç +0.085 ≤ tavan 3  |
| 🟢 OK | tavan | h07_eta vs h07_bn1: kazanç +0.125 ≤ tavan 3  |
| 🟢 OK | ikincil_aralik | h07_bn1/s1 sure_sn=197.6 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_tent/s1 sure_sn=405.2 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_eta/s1 sure_sn=400.5 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_bn1/s2 sure_sn=123.3 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_tent/s2 sure_sn=192.7 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h07_eta/s2 sure_sn=314.6 ∈ [1,18000] |
