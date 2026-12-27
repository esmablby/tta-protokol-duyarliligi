# K3.5 Hata analizi (baseline'lar nerede yanılıyor) — 2026-12-18
Kaynak: runs/*baseline_* metrics.json (Source/BN-1 tam 150k tek seed; TENT/EATA n=1000/bozulma, 3 seed ortalaması). Test etiketleriyle yeni bir şey yapılmadı; yalnız K3 çıktıları okundu.

## Bozulma bazında hata % (düşük iyi)
| bozulma | Source | BN-1 | TENT | EATA |
|---|---|---|---|---|
| gaussian_noise | 72.33 | 28.30 | 29.00 | 28.93 |
| shot_noise | 65.71 | 25.96 | 25.57 | 25.00 |
| impulse_noise | 72.92 | 36.21 | 34.20 | 33.53 |
| defocus_blur | 46.94 | 12.63 | 12.77 | 12.60 |
| glass_blur | 54.32 | 34.91 | 33.70 | 33.43 |
| motion_blur | 34.75 | 13.87 | 14.03 | 13.80 |
| zoom_blur | 42.02 | 11.98 | 11.20 | 11.67 |
| snow | 25.07 | 17.48 | 16.70 | 16.40 |
| frost | 41.30 | 17.59 | 16.70 | 15.90 |
| fog | 26.01 | 14.85 | 15.10 | 14.90 |
| brightness | 9.30 | 8.15 | 8.90 | 8.57 |
| contrast | 46.69 | 12.98 | 13.20 | 12.57 |
| elastic_transform | 26.59 | 23.53 | 21.47 | 20.50 |
| pixelate | 58.45 | 19.52 | 18.47 | 16.93 |
| jpeg_compression | 30.30 | 27.23 | 23.90 | 22.90 |
| ORTALAMA | 43.51 | 20.35 | 19.66 | 19.18 |

## Gözlemler
1. Kazancın büyük kısmı BN istatistiği güncellemesinden gelir: Source→BN-1 = −23.2 puan. BN-1→EATA yalnız −1.2, BN-1→TENT −0.7 puan.
2. Kalan hata gürültü ve cam bulanıklığında yoğun: gaussian/shot/impulse noise ve glass_blur 25–36 %; diğerleri çoğunlukla <20 %. Tüm yöntemlerde bu dört bozulma ortalamanın üstünde kalır.
3. Entropi tabanlı yöntemlerin kazancı özel: pixelate (BN-1 19.5 → EATA 16.9), jpeg (27.2 → 22.9), elastic (23.5 → 20.5), frost, impulse. Düz bulanıklık/parlaklık/sis/kontrast/zoom'da kazanç yok ya da negatif (TENT brightness +0.75, fog +0.25, gaussian +0.7 daha kötü).
4. TENT, BN-1'e göre bazı bozulmalarda kötüleşiyor (gaussian, brightness, fog, contrast, motion, defocus): sürekli ortamda hata birikimi/aşırı güven belirtisi. EATA'nın örnek süzmesi bu kötüleşmeleri yumuşatıyor ama ortadan kaldırmıyor.

## Uyarılar (dürüstlük)
- BN-1 ve Source tam veri, TENT/EATA alt örneklem. Bu satırlar birebir karşılaştırılabilir değil: BN-1→TENT/EATA farkının bir kısmı örneklem farkı olabilir (BN-1'i aynı n=1000 alt kümede de koşmak gerek; K4'ün ilk işi).
- EATA kapısı SARI; mutlak değer literatürden ~0.7 yüksek (alt örnekleme şüphesi, doğrulanmadı).
- Tek bozulma-sırası (varsayılan sıra) kullanıldı; sıra etkisi ölçülmedi.

## K4 için hammadde (hipotez değil, ön-kayıt değil)
- Eşit bütçe tanımı: ileri geçiş sayısı, geri geçiş sayısı, güncellenen parametre sayısı, örnek başına süre. TENT=1 ileri+1 geri/batch; EATA süzme nedeniyle <1 geri; BN-1=1 ileri, 0 geri; Source=1 ileri.
- İlk iş: BN-1/Source'u TENT/EATA ile aynı n=1000 alt kümede koşmak (örneklem yanlılığı kontrolü).
- Yeniden sıralama sorusu: 0.5–1.2 puanlık TENT/EATA kazancı, maliyeti (CPU süresi Source'a göre 1.6–2.5×) göz önüne alınınca değerli mi?