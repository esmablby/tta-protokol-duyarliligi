# Beklenti Kapısı — kuyruk `k5-test-v3` aşama 3 → **GEÇTİ (uyarılı)**
*2026-12-27 03:56* · metrik `ortalama_hata_yuzde` (min) · beklenti: `k5-test-v3.beklenti.json` · 5 koşum

| varyant | n | ort | seed değerleri | ort süre (s) |
|---|---|---|---|---|
| h08_tent | 1 | 18.33 | 18.33 | 4333.6 |
| h08_eta | 1 | 18.03 | 18.03 | 4108.6 |
| h08_ema | 3 | 29.01 | 29.48, 28.43, 29.11 | 3810.8 |

## Kurallar
| seviye | kural | bulgu |
|---|---|---|
| 🟢 OK | sonlu | tüm değerler sonlu |
| 🟢 OK | farkli_seedler_farkli | h08_ema: seed'ler farklı |
| 🟢 OK | aralik | h08_tent: ort 18.33 ∈ [16, 23] (K3 TENT n=1000 19.66; H08 beklentisi BN-1−[0.8,2.0]) |
| 🟢 OK | aralik | h08_eta: ort 18.03 ∈ [15.5, 23] (K3 EATA n=1000 19.18; H08 beklentisi BN-1−[1.2,2.5]) |
| 🟢 OK | aralik | h08_ema: ort 29.01 ∈ [20, 60] (H08: BN-1+[8,20]; doğrulama H02c +16) |
| 🟡 UYARI | tavan | h08_tent veya h08_bn1 için veri yok |
| 🟡 UYARI | tavan | h08_eta veya h08_bn1 için veri yok |
| 🟢 OK | ikincil_aralik | h08_tent/s3 sure_sn=4333 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_eta/s3 sure_sn=4108 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_ema/s1 sure_sn=3813 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_ema/s2 sure_sn=3812 ∈ [1,18000] |
| 🟢 OK | ikincil_aralik | h08_ema/s3 sure_sn=3807 ∈ [1,18000] |
| 🟡 UYARI | min_kosum | 5 başarılı koşum (en az 12) |
