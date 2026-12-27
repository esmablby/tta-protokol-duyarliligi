# Beklenti Kapısı — kuyruk `k4-r2a` aşama 3 → **GEÇTİ**
*2026-12-22 15:26* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r2a.beklenti.json` · 6 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h02c_bn1 | 3 | 16.1 | 16.49, 15.48, 16.32 | 600.7 |
| h02c_bnema | 3 | 32.21 | 32.44, 32.06, 32.12 | 1160.3 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | h02c_bn1: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h02c_bnema: seed'ler farklı |
| 🟢 OK | min_kosum | 6 başarılı koşum (en az 6) |
| 🟢 OK | aralik | h02c_bn1: ort 16.1 ∈ [8, 35] (TAHMİN) |
| 🟢 OK | tavan | h02c_bnema vs h02c_bn1: kazanç -16.11 ≤ tavan 3  |
