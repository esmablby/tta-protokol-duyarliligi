# Beklenti Kapısı — kuyruk `k5-test` aşama 2 → **GEÇTİ**
*2026-12-24 16:37* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k5-test.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h08_bn1 | 2 | 20.63 | 22.42, 18.84 | 93.8 |
| h08_tent | 2 | 20.54 | 22.09, 19 | 152.6 |
| h08_eta | 2 | 20.5 | 22.09, 18.92 | 147.2 |
| h08_ema | 2 | 61.54 | 61.34, 61.75 | 144.3 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | h08_bn1: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h08_tent: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h08_eta: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h08_ema: seed'ler farklı |
| 🟢 OK | aralik | h08_bn1: ort 20.63 ∈ [8, 35] (doğrulama bozulmaları, H07/H00 değerleri etrafında geniş) |
| 🟢 OK | aralik | h08_tent: ort 20.54 ∈ [8, 35] (doğrulama bozulmaları, H07/H00 değerleri etrafında geniş) |
| 🟢 OK | aralik | h08_eta: ort 20.5 ∈ [8, 35] (doğrulama bozulmaları, H07/H00 değerleri etrafında geniş) |
| 🟢 OK | aralik | h08_ema: ort 61.54 ∈ [8, 80] (H02c: EMA doğrulamada BN-1+16..22) |
| 🟢 OK | tavan | h08_tent vs h08_bn1: kazanç +0.085 ≤ tavan 3.5  |
| 🟢 OK | tavan | h08_eta vs h08_bn1: kazanç +0.125 ≤ tavan 3.5  |
| 🟢 OK | ikincil_aralik | h08_bn1/s1 sure_sn=88.4 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_tent/s1 sure_sn=148 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_eta/s1 sure_sn=145.9 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_ema/s1 sure_sn=149.1 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_bn1/s2 sure_sn=98.9 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_tent/s2 sure_sn=157 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_eta/s2 sure_sn=148.3 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_ema/s2 sure_sn=139.4 ∈ [1,18000] |
