# Beklenti Kapısı — kuyruk `k4-r1-v2` aşama 3 → **GEÇTİ**
*2026-12-22 13:17* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r1-v2.beklenti.json` · 18 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h00_source | 3 | 42.56 | 43.8, 42.27, 41.6 | 258.9 |
| h00_bn1 | 3 | 16.08 | 16.52, 15.72, 16 | 268.7 |
| h00_tent | 3 | 15.8 | 16.2, 15.53, 15.68 | 488.3 |
| h00_eata | 3 | 15.83 | 16.18, 15.55, 15.75 | 718.6 |
| h01_eta | 3 | 15.83 | 16.18, 15.55, 15.75 | 488.8 |
| h02_bnema | 3 | 38.49 | 38.8, 38.58, 38.1 | 459.1 |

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
| 🟢 OK | min_kosum | 18 başarılı koşum (en az 18) |
| 🟢 OK | aralik | h00_bn1: ort 16.08 ∈ [8, 35] (TAHMİN, aşama 2 ile aynı) |
| 🟢 OK | tavan | h01_eta vs h00_eata: kazanç -0 ≤ tavan 1.5  |
