# K5 — Test akışı sonucu (H08, n=3000/bozulma, 15 bozulma)

Kaynak: `runs/*_h08_*` (yalnız 45 000 görüntülü, `.done` damgalı koşumlar). Üretici: `scripts/k5_analiz.py`.

## Ortalama hata % (test, seed bazlı)

| Yöntem | s1 | s2 | s3 | Ort ± std | n |
|---|---|---|---|---|---|
| BN-1 | 21.11 | 19.87 | 20.65 | 20.55 ± 0.63 | 3 |
| TENT | 20.01 | 17.67 | 18.33 | 18.67 ± 1.20 | 3 |
| ETA | 18.77 | 17.01 | 18.03 | 17.94 ± 0.89 | 3 |
| EMA-BN | 29.48 | 28.43 | 29.11 | 29.01 ± 0.53 | 3 |

## Eşleştirilmiş kazanç G = BN-1 − yöntem (puan; + = yöntem daha iyi)

| Yöntem | Seed bazlı G | Ort ± std | p (eşleşt. t) | n |
|---|---|---|---|---|
| TENT | +1.10 / +2.20 / +2.33 | +1.88 ± 0.67 | 0.040 | 3 |
| ETA | +2.34 / +2.86 / +2.62 | +2.61 ± 0.26 | 0.003 | 3 |
| EMA-BN | -8.37 / -8.56 / -8.46 | -8.46 ± 0.10 | 0.000 | 3 |
| ETA − TENT | +1.23 / +0.67 / +0.30 | +0.73 ± 0.47 | 0.115 | 3 |

## Bozulma bazında ortalama hata % (seed ortalaması)

| Bozulma | BN-1 | TENT | ETA | EMA-BN |
|---|---|---|---|---|
| brightness | 8.2 | 8.6 | 7.9 | 8.8 |
| contrast | 13.0 | 12.4 | 11.8 | 20.2 |
| defocus_blur | 12.4 | 12.1 | 11.8 | 56.2 |
| elastic_transform | 23.0 | 21.0 | 20.2 | 31.2 |
| fog | 15.4 | 14.9 | 14.2 | 23.3 |
| frost | 17.7 | 15.7 | 15.1 | 17.9 |
| gaussian_noise | 28.5 | 27.4 | 27.2 | 40.0 |
| glass_blur | 35.8 | 32.4 | 31.1 | 42.4 |
| impulse_noise | 36.6 | 31.9 | 30.6 | 39.9 |
| jpeg_compression | 27.3 | 22.4 | 21.1 | 31.9 |
| motion_blur | 14.2 | 13.5 | 13.0 | 22.7 |
| pixelate | 20.3 | 16.4 | 15.6 | 36.0 |
| shot_noise | 26.6 | 23.6 | 22.9 | 25.9 |
| snow | 17.3 | 16.4 | 15.5 | 23.1 |
| zoom_blur | 11.9 | 11.4 | 11.1 | 15.7 |

## K3 (n=1000/bozulma, test) ile karşılaştırma — UYARI: K3 BN-1 tam akış (n=10000, tek seed), TENT/EATA alt-örnekli

| | BN-1 | TENT | EATA/ETA | G_TENT | G_EATA |
|---|---|---|---|---|---|
| K3 (n=1000; BN-1 tam akış) | 20.35 | 19.66 | 19.18 | +0.69 | +1.17 |
| H08 (n=3000) | 20.55 | 18.67 | 17.94 | +1.88 | +2.61 |
