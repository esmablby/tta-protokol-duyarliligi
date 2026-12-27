# Test-Time Adaptation Kazancı Akış Uzunluğuna Bağlıdır

CIFAR-10-C üzerinde, değiştirilmemiş bir TTA kütüphanesiyle (TENT, EATA/ETA, SAR, EMA-BN ve BN-1 referansı) yürütülen, ön-kayıtlı bir duyarlılık analizinin kod, koşum kayıtları ve makale kaynakları.

**Yazarlar:** Esmanur Balıbey, İlker Yoncacı (Ostim Teknik Üniversitesi)

## Ne yapıldı

Model WRN-28-10 (RobustBench `Standard`), veri CIFAR-10-C (şiddet 5, sürekli akış, batch 200), tüm koşumlar **yalnız CPU** üzerindedir. Sorulan soru: bir TTA yönteminin BN-1'e (yalnız test batch istatistikleriyle normalleştirme) göre kazancı, bozulma başına görüntü sayısı $n$ ile değişir mi?

Ana bulgular (ayrıntı ve sınırlılıklar makalede):

- Doğrulama bölgesinde (test akışında olmayan 4 bozulma, 3 seed) kazanç $n$ ile artar: TENT $+0.28 \to +0.76 \to +1.25$, ETA $+0.26 \to +0.93 \to +1.43$ ($n = 1000, 3000, 6000$).
- Test akışında ($n = 3000$, 15 bozulma, 3 seed) hata: BN-1 20.55, TENT 18.67, ETA 17.94, EMA-BN 29.01 (`sonuclar/leaderboard-test.csv`).
- ETA ile EATA aynı hatayı verir; tanı koşumu (H09) Fisher cezası gradyanının entropi gradyanının $\le 5.5\times10^{-7}$ katı olduğunu gösterir (tek seed, $n=1000$).
- SAR, varsayılan sıfırlama eşiğinde BN-1'e indirgenir; EMA-BN denenen her akış uzunluğunda BN-1'in gerisindedir.

Sınırlılıklar: yalnız CPU olduğundan TENT/ETA/EMA-BN tam akışta ($n=10000$) koşulmadı; tek veri seti, tek mimari, tek şiddet; 3 seed. Bu depo bir yöntem iddiası taşımaz.

## İçerik

| Klasör | İçerik |
|---|---|
| `scripts/` | Veri indirme/denetim, rakip köprüsü (`rakip_kos.py`), çalışma-zamanı uyarlaması (`tta_baslat.py`), Fisher tanı kancası (`fisher_tani*.py`), analiz betikleri |
| `scripts/arac/` | Koşum sarmalayıcısı (`kosum.py`) ve kuyruk yöneticisi (`kuyruk.py`) |
| `hipotezler/` | Koşumdan önce yazılmış ön-kayıt kartları (H00–H09) |
| `kuyruk/` | Koşum kuyrukları ve beklenti dosyaları |
| `runs/` | Her koşumun yapılandırması, `metrics.json` ve damgası (`.done`); yetim koşumlar `rc=96` ile işaretlidir ve kullanılmamıştır |
| `sonuclar/` | Leaderboard, ablasyon, K5 kararı ve beklenti kapısı raporları |
| `gunluk/`, `notlar/`, `orkestrasyon_durumu.md` | Deney günlüğü, literatür çıpası, durum kaydı |
| `data/` | Veri bildirimi, indirme günlüğü, alt-örnek indisleri (veri kendisi yok) |
| `env/` | Kurulum notları ve sabitlenmiş paket sürümleri |
| `makale/` | Makale kaynağı (LaTeX), kanıt defteri (`evidence/evidence.json`) ve tabloları/figürleri üreten betik |

Yollar kayıtlarda `<WS>`, `<MAKALE>`, `<KOK>`, `<HOME>` yer tutucularıyla değiştirilmiştir.

## Kurulum

Python 3.12, CPU. Ayrıntı ve sapmalar: `env/KURULUM.md`.

```powershell
python -m pip install uv
python -m uv venv env\.venv -p 3.12
python -m uv pip install --python env\.venv\Scripts\python.exe torch==2.2.1 torchvision==0.17.1 --index-url https://download.pytorch.org/whl/cpu
python -m uv pip install --python env\.venv\Scripts\python.exe -r env\requirements.lock
```

**Rakip kütüphane depoda yoktur** (MIT lisanslı, ayrı bir depo). Sabit commit'te, **değiştirmeden** alın:

```powershell
git clone https://github.com/mariodoebler/test-time-adaptation.git rakip\tta
git -C rakip\tta checkout 8b2ed63255d906b6b0afaefc6ae630b9ec4bdaa1
```

`scripts/tta_baslat.py` kütüphanedeki bir imza uyumsuzluğunu (`use_clip`) çalışma zamanında giderir; kütüphane dosyaları değiştirilmez.

## Veri

Veri ve model ağırlıkları depoda yoktur. Betik Zenodo ve RobustBench'ten indirir, md5 doğrular:

```powershell
$py = "env\.venv\Scripts\python.exe"
& $py -I scripts\veri_indir.py --hedef cifar10c
& $py -I scripts\veri_indir.py --hedef cifar10
& $py -I scripts\veri_indir.py --hedef model
```

CIFAR-10-C: Hendrycks ve Dietterich (2019), Zenodo 2535967. Model: RobustBench `Standard` (WRN-28-10).

## Bir koşumu yeniden üretme

`--kok` bu deponun kökünü gösterir. Örnek (ETA, seed 1, doğrulama bozulmaları, $n=1000$):

```powershell
& $py -X utf8 scripts\rakip_kos.py --kok . --yontem eta --seed 1 --n 1000 `
  --bozulmalar speckle_noise,gaussian_blur,spatter,saturate --out runs\ornek\metrics.json
```

Damgalı ve izlenebilir koşum için `scripts/arac/kosum.py` ve `scripts/arac/kuyruk.py` kullanıldı; kuyruk satırları `kuyruk/*.jsonl` içindedir. Fisher tanısı: `scripts/fisher_tani_kos.py` (kart: `hipotezler/H09.md`). Makaledeki tablo ve kanıt defteri `makale/evidence/scripts/build_evidence.py` ile koşum kayıtlarından üretilir.

Sayısal sonuçlar GPU ile bit düzeyinde aynı olmayabilir; bu çalışma CPU tekerleğiyle (torch 2.2.1+cpu) yürütülmüştür.

## Lisans ve atıf

Bu depo MIT lisansı altındadır (`LICENSE` dosyası). Rakip kütüphane: Döbler ve Marsden, MIT lisansı. Makale kabul edildiğinde bu bölüme atıf bilgisi eklenecektir.
