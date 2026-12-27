# Beklenti Kapısı — kuyruk `k3-baseline` aşama 2 → **GEÇTİ**
*2026-12-17 21:22* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k3-baseline.beklenti.json` · 8 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| baseline_source | 2 | 44.7 | 45.63, 43.77 | 222.7 |
| baseline_bn1 | 2 | 20.85 | 22.6, 19.1 | 218.4 |
| baseline_tent | 2 | 20.63 | 22.4, 18.87 | 358.1 |
| baseline_eata | 2 | 20.38 | 22.07, 18.7 | 559.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | baseline_source: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_bn1: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_tent: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | baseline_eata: seed'ler farklı |
| 🟢 OK | kollar_farkli | kollar birbirinden farklı |
| 🟢 OK | aralik | baseline_source: ort 44.7 ∈ [35.0, 55.0] (CoTTA T2: Source 15-bozulma ort. 43.5; grup ort. gürültü 70.3 / bulanıklık 44.5 / hava 25.4 / dijital 40.5 (literatur-cipa.md §c); 5 bozulmalı alt-küme ve n=600 örneklem hatası (SE≈1 puan) için geniş) |
| 🟢 OK | aralik | baseline_bn1: ort 20.85 ∈ [12.0, 30.0] (CoTTA T2/ROID: BN-1 15-bozulma ort. 20.4; grup ort. gürültü 30.2 / bulanıklık 18.6 / hava 14.6 / dijital 20.9 (literatur-cipa.md §c); alt-küme + örneklem hatası için geniş) |
| 🟢 OK | yon_vs | baseline_bn1 vs baseline_source: yönlü fark +23.85, beklenen + (en az 10.0) |
| 🟢 OK | tavan | baseline_tent vs baseline_bn1: kazanç +0.217 ≤ tavan 8.0  |
| 🟢 OK | tavan | baseline_eata vs baseline_bn1: kazanç +0.466 ≤ tavan 8.0  |
| 🟢 OK | sure_orani | baseline_bn1/baseline_source süre oranı 0.98 ≤ 6.0 |
| 🟢 OK | sure_orani | baseline_tent/baseline_source süre oranı 1.61 ≤ 6.0 |
| 🟢 OK | sure_orani | baseline_eata/baseline_source süre oranı 2.51 ≤ 6.0 |
| 🟢 OK | ikincil_aralik | baseline_source/s1 sure_sn=237.2 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | baseline_bn1/s1 sure_sn=223.1 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | baseline_tent/s1 sure_sn=358 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | baseline_eata/s1 sure_sn=569.3 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | baseline_source/s2 sure_sn=208 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | baseline_bn1/s2 sure_sn=213.6 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | baseline_tent/s2 sure_sn=357.9 ∈ [1,14400] |
| 🟢 OK | ikincil_aralik | baseline_eata/s2 sure_sn=550.2 ∈ [1,14400] |
