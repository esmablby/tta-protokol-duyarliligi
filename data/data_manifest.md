# Veri Manifesti — CIFAR-10-C (zorunlu) / CIFAR-100-C (isteğe bağlı) (2b.2)

> **DURUM: YÜRÜTÜLDÜ — K2 KAPISI GEÇTİ (2026-12-17, şef).** Betikler (`scripts\veri_indir.py`, `veri_denetle.py`, `altkume_indeks.py`)
> K2 ajanı tarafından yazıldı (ajanın oturumunda kabuk yoktu); şef betikleri okuyup çalıştırdı. Ölçümler `data\indirme_log.json` ve
> `data\data_manifest.json`'dadır (`kapi_gecti: true`). Aşağıdaki "—" hücreleri JSON'dan okunur; özet:
>
> | Ölçüm | Sonuç |
> |---|---|
> | CIFAR-10-C.tar (Zenodo 2535967) | 2 918 471 680 B, md5 resmî ile **eşleşti** (56bf5dce…), indirme 1072 sn (~2.7 MB/s), CC BY 4.0 |
> | Açılmış veri | 20 dosya (15 bozulma + 4 ek [gaussian_blur, saturate, spatter, speckle_noise] + labels.npy), 2 918 452 560 B |
> | Sınıf dağılımı | 10 sınıf × 1000 / şiddet (min=max=1000); etiket eşleşmesi (CIFAR-10-C ↔ CIFAR-10 test) 5 × 10 000 = **tam** |
> | Sızıntı | temiz test∩train tam-hash = 0; bozulmuş∩train = 0 |
> | Kapı maddeleri | K1_15_bozulma_var, K1_sekil_dtype, K1_labels_50000, K1b_sinif_basina_10000, K2_etiket_eslesme_10000, K2b_hizalama, K4_bozulmus_kesisim_train_0: **hepsi GEÇTİ** |
> | CIFAR-10 (torchvision tgz) | md5 c58f30108f718f92721af3b95e74349a **eşleşti** (resmî değer) |
> | Model `Standard.pt` (RobustBench WRN-28-10, Google Drive 1t98aEuz…) | 291 987 963 B, md5 f1cfa8ace77463b294fafcec6c9933bb, sha256 6ed1c75d…, **155 tensör, 36 479 194 parametre, 25 BN katmanı** (WRN-28-10 ≈ 36.5 M ile uyumlu), indirme 44 sn |
> | Alt-küme indeksleri | `data\altkume\cifar10c_n{1000,2000,5000}_seed1234.json`; tabakalı (sınıf başı 100/200/500) |
> | CIFAR-100-C | **İNDİRİLMEDİ** (isteğe bağlı; birincil protokol CIFAR-10-C). Gerekirse sonra `--hedef cifar100c` |
> | Ortam notları | robustbench Zenodo indiricisi Windows'ta bozuk → `veri_indir.py` kullanıldı; `setuptools<81` eklendi (pkg_resources); betikler `-X utf8 -I` ile koşar. Veri OneDrive altında (≈3 GB). |
>
> **Bilinen tuzaklar (K3'e):** depodaki `NUM_EX` alt-örneklemi tabakasız ve akış sırasını karıştırıyor → bizim tabakalı indekslerimiz için K3'te sarmalayıcı gerekir; depo `DATA_DIR`/`CKPT_DIR` opts ile `<WS>\data` ve `<WS>\data\ckpt` gösterilir; rakip koda dokunulmaz.
İndirme komutları (WS kökünden, PowerShell; `$py = "env\.venv\Scripts\python.exe"`, indirilen veriyi okuyan her çağrı `-I` ile):
```powershell
& $py -I scripts\veri_indir.py --hedef cifar10c    # Zenodo 2535967, Range ile devam, md5 doğrulama, tarfile filter='data'
& $py -I scripts\veri_indir.py --hedef cifar10     # torchvision CIFAR10 train+test (etiket eşleşmesi + sızıntı için)
& $py -I scripts\veri_indir.py --hedef model       # RobustBench Standard WRN-28-10 -> data\ckpt\cifar10\corruptions\Standard.pt
& $py -I scripts\veri_denetle.py --veri cifar10c   # kapı denetimi -> data\data_manifest.json
& $py -I scripts\altkume_indeks.py --veri cifar10c --tohumlar 1234   # 1000/2000/5000 tabakalı indeks -> data\altkume\
# CIFAR-10-C bittikten sonra (isteğe bağlı): --hedef cifar100c ; --hedef cifar100 ; veri_denetle --veri cifar100c
# Uzun indirme (>5 dk) arka planda koşulur, ilerleme dosyadan izlenir:
Start-Process -NoNewWindow -FilePath $py -ArgumentList "-I","scripts\veri_indir.py","--hedef","cifar10c" `
  -RedirectStandardOutput data\indir_cifar10c.out -RedirectStandardError data\indir_cifar10c.err
Get-Content data\CIFAR-10-C.tar.progress.json
```
Tarih: 2026-12-17 (hazırlık) · Hedef makine: yerel, CPU (i7-1165G7, 31.7 GB RAM) · Ortam: `env\.venv` (Python 3.12, torch 2.2.1+cpu, robustbench 1.1 @78fcc9e, timm 0.9.16)

## Depoya bağlama (rakip koduna dokunulmadan)
- `conf.py:427 complete_data_dir_path` eşlemesinde `cifar10_c`, `cifar100_c`, `cifar10` ve `cifar100` değerlerinin hepsi `""`. Yani veri kökü doğrudan `DATA_DIR` oluyor. Ardından depodaki gömülü `robustbench/data.py` `DATA_DIR\CIFAR-10-C\` ve `DATA_DIR\CIFAR-100-C\` dizinlerini okuyor (`CORRUPTIONS_DIR_NAMES`). Tar arşivi bu adlarla açılıyor. Eşleşme **statik olarak** doğrulandı, dosya düzeyinde doğrulanmadı.
- Bağlama yöntemi komut satırı opts'u. Junction gerekmiyor. `classification\` dizininden:
  `python test_time.py --cfg cfgs\cifar10_c\source.yaml DATA_DIR <WS>\data CKPT_DIR <WS>\data\ckpt`
  (`source.yaml`: `MODEL.ARCH: Standard`, `CORRUPTION.DATASET: cifar10_c`).
- Kaynak verisi gereken yöntemler (EATA, RMT, SANTA, GTTA) `DATA_DIR` altında torchvision `cifar-10-batches-py` dizinini kullanıyor. Bu dizini `--hedef cifar10` sağlıyor.
- Model yolu: `CKPT_DIR\cifar10\corruptions\Standard.pt` (robustbench `load_model` şeması: `model_dir/dataset/threat/name.pt`).

## Bütünlük
| öğe | resmî (kaynak) | ölçülen |
|---|---|---|
| CIFAR-10-C.tar boyut | 2 918 471 680 B (Zenodo API) | — |
| CIFAR-10-C.tar md5 | 56bf5dcef84df0e2308c6dcbcbbd8499 (Zenodo API) | — |
| CIFAR-10-C.tar sha256 | yok (resmî değil) | — |
| CIFAR-100-C.tar boyut | 2 918 473 216 B (Zenodo API) | — |
| CIFAR-100-C.tar md5 | 11f0ed0f1191edbf9fa23466ae6021d3 (Zenodo API) | — |
| CIFAR-10 python tgz md5 | torchvision `CIFAR10.tgz_md5` (indirmede kendi doğrular) | — |
| açılmış dosya sayısı / toplam bayt / dosya başına sha256 | — | — (`data_manifest.json:dosyalar`) |
| 15 bozulma şekli | beklenen (50000, 32, 32, 3) uint8 (5 şiddet × 10 000) | — |
| labels.npy | beklenen (50000,), şiddet bloğu başına 10 000 | — |
| indirme / hash / açma süresi | — | — (`indirme_log.json`) |
| Standard.pt boyut / sha256 / parametre sayısı | resmî hash yok (Google Drive, id 1t98aEuzeTL8P7Kpd5DIrCoCL21BNZUhC; venv robustbench 1.1 ve depo kopyası aynı id) | — |

Not: CIFAR-10-C arşivinde 15 standart bozulmanın dışında ek bozulma dosyaları da olabilir. Denetim betiği bunları `ek_bozulmalar_kullanilmaz` alanında listeler ve deneylerde kullanmaz.

## Split
| bölüm | örnek | kaynak |
|---|---|---|
| eğitim (kaynak modelin) | 50 000 (CIFAR-10 train) | resmî. Biz eğitim yapmıyoruz, model RobustBench 'Standard' WRN-28-10 hazır ağırlık (Croce vd., RobustBench) |
| validation | yok | TTA'da seçim kümesi yok. Hiperparametreler depo `cfgs\cifar10_c\*.yaml` varsayılanlarında sabit, test üzerinde ayar yapılmaz (V4 kararı: seçim yapılmaz, sapma olursa K3'te yazılır) |
| test akışı | 15 bozulma × 10 000 / şiddet (standart: şiddet 5) — ölçülen: — | resmî CIFAR-10-C (CIFAR-10 test'inin bozulmuş hâli) |
| CPU alt-örneklemi | 1000 / 2000 / 5000 tabakalı, tohum=1234 (ek tohumlar 1235–1238 hedef) | `scripts\altkume_indeks.py` -> `data\altkume\cifar10c_n{n}_seed{t}.json` — **henüz üretilmedi** |

## Dağılım
- Sınıf sayısı: CIFAR-10-C 10, CIFAR-100-C 100. Beklenen: şiddet bloğu başına sınıf başına 1000 (C10) / 100 (C100), dengesizlik oranı 1.0. Ölçülen: —
- Bozulma sırası (continual, rakip `conf.py` varsayılanı): gaussian_noise, shot_noise, impulse_noise, defocus_blur, glass_blur, motion_blur, zoom_blur, snow, frost, fog, brightness, contrast, elastic_transform, pixelate, jpeg_compression.

## Sızıntı denetimi
| denetim | yöntem | sonuç |
|---|---|---|
| CIFAR-10-C etiketleri = CIFAR-10 test etiketleri (aynı sıra) | `veri_denetle.py` K2: şiddet başına eşleşen etiket sayısı (beklenen 10 000 × 5) | — |
| hizalama (görüntü i ↔ temiz test i) | K2b: şiddet-1 MAD(hizalı) < MAD(1 kaydırılmış) | — |
| bozulmuş görüntü ∩ CIFAR-10 train (tam SHA-1) | K4, beklenen 0 | çakışan örnek: — |
| temiz CIFAR-10 test ∩ train (tam SHA-1) | bilgi amaçlı | — |
| TTA'nın test erişimi | yalnız etiketsiz akış. Etiketler yalnız hata hesabında kullanılır (depo `test_time.py`) | tasarım gereği, kod denetimi K3'te |

Bilinen not: literatürde (ciFAIR, Barz & Denzler 2020) CIFAR test görüntülerinin bir kısmının train'de **yakın** kopyası olduğu bildirildi. Bizim denetimimiz yalnız tam eşleşme sayar, yakın kopyalar kapsam dışında. Bu durum kaynak modeli ve tüm TTA yöntemlerini aynı ölçüde etkiler, sıralama karşılaştırmasını bozmaz. Makalede sınırlılık olarak yazılmalı.

## Lisans ve etik
- CIFAR-10-C ve CIFAR-100-C: **CC BY 4.0**. Zenodo kayıtları 10.5281/zenodo.2535967 ve 10.5281/zenodo.3555552, `license.id = cc-by-4.0` (API'den okundu). Yazar: Dan Hendrycks. Atıf: Hendrycks & Dietterich, ICLR 2019. Ticari kullanım CC BY 4.0'da serbest, atıf zorunlu.
- Temel veri CIFAR-10/100 (Krizhevsky, 2009): resmî bir lisans metni yok, teknik rapora atıf isteniyor. Makalede bu "lisans belirtilmemiş" diye yazılmalı.
- RobustBench 'Standard' ağırlığı: RobustBench kodu MIT lisanslı. Ağırlık dosyasının ayrıca beyan edilmiş bir lisansı bulunamadı (belirsiz). Yalnız araştırma amaçlı kullanılıyor, yeniden dağıtılmıyor.
- Kişisel veri yok, tıbbi veri yok.

## Literatürle uyum
- Hendrycks & Dietterich (2019) ve RobustBench yapısı: 15 bozulma × 5 şiddet × 10 000 görüntü. Resmî tar boyutu Zenodo ile tutarlı. Ölçümle karşılaştırma: —.
- Hata çıpaları (Source / BN / Tent, WRN-28-10) K3'te `replikasyon.md` içinde ele alınacak. Bu manifest yalnız veri sayılarını taşıyor.

## Bilinen tuzaklar
1. **robustbench `zenodo_download` Windows'ta bozuk.** `download_file`, dosya adını `url.split(os.sep)[-1]` ile türetiyor. Windows'ta `os.sep='\\'`, bu yüzden tüm URL dosya adı oluyor. Ayrıca kaldığı yerden devam (Range) desteği yok. Depoyu `CIFAR-10-C\` dizini yokken çalıştırmak bu yola düşüyor. Bu nedenle veri depodan önce `veri_indir.py` ile indirilmeli.
2. **OneDrive.** WS OneDrive altında. ~3 GB (tar silinirse) ile ~6 GB (`--tar-sakla`) arası veri senkronlanır. "Yalnız çevrimiçi" (dehydrate) olan dosyada `np.load` yavaşlar ya da başarısız olur. `data\` klasörü "Bu cihazda her zaman tut" yapılmalı ya da senkron duraklatılmalı. Disk gereksinimi: indirme sırasında ≈2.2 × tar boyutu (betik bunu denetliyor).
3. **Rakip `CORRUPTION.NUM_EX`** (`datasets\data_loading.py:213`) `random.sample` kullanıyor: alt-örneklem tabakasız ve akış sırası karışıyor. Bizim tabakalı indekslerimiz için WS tarafında bir Subset sarmalayıcısı gerekiyor (K3). Rakip kod değiştirilmeyecek.
4. **Google Drive (model).** Kota ya da virüs-tarama onay sayfası yüzünden indirilen dosya HTML olabilir. Betik HTML imzasını ve <10 MB boyutu yakalıyor, gdown → requests yedeğine geçiyor ve `torch.load(weights_only=True)` ile doğruluyor. İkisi de başarısız olursa çözüm yolları: (a) tarayıcıyla `https://drive.google.com/uc?id=1t98aEuzeTL8P7Kpd5DIrCoCL21BNZUhC` adresinden elle indirmek. Bu bir V1 istisnası olur ve manifestte "elle" diye işaretlenir. (b) Birkaç saat sonra tekrar denemek (kota sıfırlanır). (c) Alternatif olarak bir RobustBench cifar10/corruptions modeli kullanılabilir, ama bu protokol değişikliği sayılır ve kullanıcı onayı gerekir.
5. Depodaki gömülü `robustbench` kopyası (classification\robustbench) `classification\` dizininden koşulduğunda venv'deki robustbench 1.1'in önüne geçiyor. Model kimliği ve yol şeması ikisinde de aynı (doğrulandı).
6. Şiddet sırası varsayılanı `[5,4,3,2,1]`. Konu kartına göre standart şiddet 5. Config'te açıkça `CORRUPTION.SEVERITY [5]` verilmeli.

## Kapı sonucu
**KALDI — yürütülmedi.** (1) bütünlük, (2) etiket eşleşmesi, (3) model indirme ve hash, (4) sızıntı sayıları ölçülmedi. (5) lisans doğrulandı (CC BY 4.0, Zenodo API). (6) alt-küme betiği yazıldı ama koşulmadı. Kapının geçmesi için yukarıdaki beş komut sırayla koşulmalı ve `data_manifest.json` içindeki `kapi_gecti: true` görülmeli.

## Belirsizlikler
- İndirme süreleri, sha256 değerleri, CIFAR-10-C arşivindeki toplam dosya sayısı ve Standard.pt boyutu ile parametre sayısı ölçülmedi.
- CIFAR-100-C ve CIFAR-100 kaynak modeli için RobustBench cifar100/corruptions modeli bu manifestin kapsamında değil. Gerekirse ayrıca ele alınmalı.

