# KURULUM — 2b.2 (Windows 11, CPU hedefi B)

Donanım: i7-1165G7 (4 çekirdek / 8 iş parçacığı), 31.7 GB RAM, GPU yok (`env/ortam-yerel.md`, rc=10).
Hedef: bu makine, CPU (kullanıcı seçimi 2026-12-17).

```powershell
# git: GitHub Desktop'ın paketli git'i (sistem PATH'inde yok)
$gitdir = Split-Path (Get-ChildItem "$env:LOCALAPPDATA\GitHubDesktop\app-*\resources\app\git\cmd\git.exe" | Select-Object -Last 1).FullName
$env:Path = "$gitdir;$env:Path"
python -m pip install uv
python -m uv venv env\.venv -p 3.12
$py = "env\.venv\Scripts\python.exe"
python -m uv pip install --python $py torch==2.2.1 torchvision==0.17.1 --index-url https://download.pytorch.org/whl/cpu
python -m uv pip install --python $py numpy==1.26.4
# depo environment.yml pip bölümü (sürümler pinli) + robustbench (git), sonra timm geri pinlenir:
python -m uv pip install --python $py beautifulsoup4==4.12.3 braceexpand==0.1.7 einops==0.7.0 ftfy==6.2.0 gdown==5.1.0 geotorch==0.3.0 huggingface-hub==0.21.4 iopath==0.1.10 matplotlib==3.8.3 open-clip-torch==2.24.0 pandas==2.2.1 safetensors==0.4.2 scipy==1.12.0 seaborn==0.13.2 sentencepiece==0.2.0 timm==0.9.16 torchdiffeq==0.2.3 tqdm==4.66.2 webdataset==0.2.86 yacs==0.1.8 requests pyyaml
python -m uv pip install --python $py "git+https://github.com/RobustBench/robustbench.git"   # timm'i 1.0.32'ye çıkarır
python -m uv pip install --python $py timm==0.9.16                                              # geri pinle
python -m uv pip freeze --python $py > env\requirements.lock
```

Doğrulama çıktısı: `torch 2.2.1+cpu`, `torch.cuda.is_available() == False`, `numpy 1.26.4`, `timm 0.9.16`,
`robustbench 1.1 @78fcc9e`, `autoattack 0.1`, `python test_time.py --help` çalışıyor.

Rakip: `rakip/tta` = https://github.com/mariodoebler/test-time-adaptation @ `8b2ed63255d906b6b0afaefc6ae630b9ec4bdaa1` (2025-05-29).
Python 3.13 (sistem) kullanılmaz; deneyler yalnız `env\.venv` (Python 3.12.15, depo yml'ine uygun).

## Bilinen sapmalar (belgelenecek)
- Depo conda + CUDA 12.1 ile pinli; biz CPU tekerleği (torch 2.2.1+cpu). Sayısal sonuçlar GPU ile bit-bit aynı olmayabilir (kayan nokta).
- Depo benchmark'ı 5 seed, 10 000 görüntü/bozulma, şiddet 5; CPU bütçesi nedeniyle alt-örneklem protokolü K3'te duman-süre ölçümüyle belirlenecek.

## Rakip koduna yapılan çalışma-zamanı müdahalesi (sapma #2) — `scripts/tta_baslat.py`
Sabit commit 8b2ed63'te `datasets/data_loading.get_source_loader` imzası zorunlu `use_clip` alıyor, ama
`methods/{eata,rmt,gtta,santa}.py` çağrıları eski imzayla (use_clip yok) → `TypeError`. Rakip dosyaları DEĞİŞTİRİLMEDİ;
`scripts/tta_baslat.py`, `methods` ice aktarılmadan önce `get_source_loader`'ı, `use_clip` verilmemişse `use_clip=False`
(CLIP olmayan varsayılan; CIFAR-10-C/WRN-28 için zaten False) ekleyen bir sarmalayıcıyla değiştirir. Protokol-nötr (veri, model,
hiperparametre değişmez). Makalede sınırlılıklar/yeniden-üretim bölümünde beyan edilecek.

## Metrik köprüsü — `scripts/rakip_kos.py`
`test_time.py` günlüğünden `cifar10_c error % [<bozulma>5][#samples=N]: X%` satırlarını okuyup `{RUN_DIR}/metrics.json` yazar.
Alt-örneklem: deponun `CORRUPTION.NUM_EX` (rastgele) ve `RNG_SEED` (akış sırası + alt-örnek seçimi) mekanizması kullanılır.