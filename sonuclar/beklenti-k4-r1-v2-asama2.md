# Beklenti Kapısı — kuyruk `k4-r1-v2` aşama 2 → **GEÇTİ**
*2026-12-22 11:02* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r1-v2.beklenti.json` · 12 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h00_source | 2 | 66.75 | 67.42, 66.08 | 121.1 |
| h00_bn1 | 2 | 20.63 | 22.42, 18.84 | 108.9 |
| h00_tent | 2 | 20.54 | 22.09, 19 | 168.9 |
| h00_eata | 2 | 20.5 | 22.09, 18.92 | 397.2 |
| h01_eta | 2 | 20.5 | 22.09, 18.92 | 168.4 |
| h02_bnema | 2 | 61.54 | 61.34, 61.75 | 159.3 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | h00_source: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h00_bn1: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h00_tent: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h00_eata: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h01_eta: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h02_bnema: seed'ler farklı |
| 🟢 OK | aralik | h00_source: ort 66.75 ∈ [25, 70] (TAHMİN: gürültü grubu K3'te 66-73 %, bulanıklık 35-54 %; iki bozulmalı alt-küme, n=600) |
| 🟢 OK | aralik | h00_bn1: ort 20.63 ∈ [8, 35] (TAHMİN: K3 BN-1 gürültü 26-36 %, bulanıklık 12-35 %) |
| 🟢 OK | yon_vs | h00_bn1 vs h00_source: yönlü fark +46.12, beklenen + (en az 8) |
| 🟢 OK | tavan | h00_tent vs h00_bn1: kazanç +0.085 ≤ tavan 8  |
| 🟢 OK | tavan | h00_eata vs h00_bn1: kazanç +0.125 ≤ tavan 8  |
| 🟢 OK | tavan | h01_eta vs h00_bn1: kazanç +0.125 ≤ tavan 8  |
| 🟢 OK | tavan | h02_bnema vs h00_bn1: kazanç -40.92 ≤ tavan 3  |
| 🟢 OK | sure_orani | h00_bn1/h00_source süre oranı 0.90 ≤ 8 |
| 🟢 OK | sure_orani | h00_tent/h00_source süre oranı 1.40 ≤ 8 |
| 🟢 OK | sure_orani | h00_eata/h00_source süre oranı 3.28 ≤ 8 |
| 🟢 OK | sure_orani | h01_eta/h00_source süre oranı 1.39 ≤ 8 |
| 🟢 OK | sure_orani | h02_bnema/h00_source süre oranı 1.32 ≤ 8 |
| 🟢 OK | ikincil_aralik | h00_source/s1 sure_sn=142 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h00_bn1/s1 sure_sn=119.5 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h00_tent/s1 sure_sn=170.8 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h00_eata/s1 sure_sn=397.6 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h01_eta/s1 sure_sn=172.1 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h02_bnema/s1 sure_sn=164.3 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h00_source/s2 sure_sn=98.2 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h00_bn1/s2 sure_sn=98.2 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h00_tent/s2 sure_sn=166.9 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h00_eata/s2 sure_sn=396.7 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h01_eta/s2 sure_sn=164.5 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | h02_bnema/s2 sure_sn=154 ∈ [1,14400] |
