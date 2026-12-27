# Beklenti Kapısı — kuyruk `k4-r2a` aşama 2 → **GEÇTİ**
*2026-12-22 13:58* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k4-r2a.beklenti.json` · 4 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h02c_bn1 | 2 | 20.63 | 22.42, 18.84 | 86.9 |
| h02c_bnema | 2 | 61.54 | 61.34, 61.75 | 137.2 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | h02c_bn1: seed'ler farklı |
| 🟢 OK | farkli_seedler_farkli | h02c_bnema: seed'ler farklı |
| 🟢 OK | aralik | h02c_bn1: ort 20.63 ∈ [8, 35] (TAHMİN: H00 ön-uçuşu (k4-r1-v2 a2) ile aynı kod yolu) |
| 🟢 OK | tavan | h02c_bnema vs h02c_bn1: kazanç -40.92 ≤ tavan 3  |
