# K3 Replikasyon Kapısı — birleşik özet (2026-12-18 16:40)
Metrik: ortalama hata % (düşük iyi). CIFAR-10-C, WRN-28-10 Standard, sürekli, şiddet 5, batch 200, CPU.
Kapı betiği her çağrıda dosyayı ezdiği için dört çağrının sonucu burada elle birleştirilmiştir (betik çıktılarından).

| Yöntem | Bizim | Veri | Seed | Literatür | Tolerans | Karar |
|---|---|---|---|---|---|---|
| Source | 43.51 | tam (150k) | 1 (deterministik) | 43.5–43.51 | ±0.10 | YEŞİL |
| BN-1 | 20.35 | tam (150k) | 1 (deterministik) | 20.4–20.44 | ±0.10 | YEŞİL |
| TENT | 19.66 ± 0.79 (20.57, 19.17, 19.23) | n=1000/bozulma (15k) | 3 | 20.0–20.7 | ±1.2 | YEŞİL |
| EATA | 19.18 ± 0.44 (19.63, 18.75, 19.15) | n=1000/bozulma (15k) | 3 | 17.9–18.5 | ±0.5 | SARI |

Not: EATA alt-örneklemeli (15k) koşuldu; EATA literatürde tam veriyle ölçülmüş olabilir. Alt örnekleme erken batch'lerin (henüz uyum sağlamamış) payını artırır; bu EATA'yı BN-1'e yaklaştırıp hatayı yükseltebilir. Bu yorum henüz doğrulanmadı.
Belgelenecek sapmalar: CPU, alt örnekleme (TENT/EATA), get_source_loader use_clip shim'i, Source/BN-1 tek seed.