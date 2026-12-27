"""K2 veri indirme -- konu 2b.2 (TTA adil karsilastirma).

Programatik indirme (V1). Her hedef icin sure, boyut, md5 ve sha256 olculur ve
WS/data/indirme_log.json dosyasina eklenir (silinmez, her deneme yeni kayit).

Hedefler
  cifar10c   Zenodo 2535967 / CIFAR-10-C.tar  -> WS/data/CIFAR-10-C/
  cifar100c  Zenodo 3555552 / CIFAR-100-C.tar -> WS/data/CIFAR-100-C/
  cifar10    torchvision CIFAR10 (train+test, etiket eslesmesi ve sizinti denetimi icin) -> WS/data/cifar-10-batches-py/
  cifar100   torchvision CIFAR100 -> WS/data/cifar-100-python/
  model      RobustBench 'Standard' (WRN-28-10, cifar10, corruptions) -> WS/data/ckpt/cifar10/corruptions/Standard.pt

Kullanim (PowerShell, WS kokunden):
  $py = "env\\.venv\\Scripts\\python.exe"
  & $py -I scripts\\veri_indir.py --hedef cifar10c
  # uzun indirmeyi arka planda baslatip ilerlemeyi dosyadan izlemek icin:
  Start-Process -NoNewWindow -FilePath $py -ArgumentList "-I","scripts\\veri_indir.py","--hedef","cifar10c" `
      -RedirectStandardOutput data\\indir_cifar10c.out -RedirectStandardError data\\indir_cifar10c.err
  Get-Content data\\CIFAR-10-C.tar.progress.json      # ilerleme (bayt, %)

Notlar
- robustbench.zenodo_download Windows'ta kullanilmaz: dosya adini url.split(os.sep) ile turetir
  (Windows'ta os.sep='\\\\' oldugu icin tum URL dosya adi olur) ve devam ettirme (Range) yoktur.
  Bu betik ayni Zenodo API'sini ve ayni md5 dogrulamasini kullanir, Range ile kaldigi yerden devam eder.
- Arsiv acma tarfile filter='data' ile yapilir (yol kacisi / mutlak yol engellenir).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import shutil
import sys
import tarfile
import time
from pathlib import Path

import requests

WS = Path(__file__).resolve().parents[1]
DATA = WS / "data"
LOG = DATA / "indirme_log.json"
CKPT = DATA / "ckpt"

ZENODO_API = "https://zenodo.org/api/records/"
# Resmi degerler: Zenodo API (2026-12-17'de okundu). Calisma aninda API'den tekrar okunur ve karsilastirilir.
ZENODO = {
    "cifar10c": dict(record="2535967", key="CIFAR-10-C.tar", dizin="CIFAR-10-C",
                     boyut=2918471680, md5="56bf5dcef84df0e2308c6dcbcbbd8499"),
    "cifar100c": dict(record="3555552", key="CIFAR-100-C.tar", dizin="CIFAR-100-C",
                      boyut=2918473216, md5="11f0ed0f1191edbf9fa23466ae6021d3"),
}
STANDARD_GDRIVE_ID_RAKIP = "1t98aEuzeTL8P7Kpd5DIrCoCL21BNZUhC"  # rakip/tta/classification/robustbench/model_zoo/cifar10.py


def simdi() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def log_ekle(kayit: dict) -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    mevcut = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []
    mevcut.append(kayit)
    LOG.write_text(json.dumps(mevcut, indent=2, ensure_ascii=False), encoding="utf-8")


def hashler(yol: Path) -> tuple[str, str]:
    md5, sha = hashlib.md5(), hashlib.sha256()
    with open(yol, "rb") as f:
        for blok in iter(lambda: f.read(1 << 22), b""):
            md5.update(blok)
            sha.update(blok)
    return md5.hexdigest(), sha.hexdigest()


def indir_devam(url: str, hedef: Path, toplam: int, deneme: int = 30) -> dict:
    """Range ile devam ettirilebilir indirme. Ilerleme <hedef>.progress.json dosyasina yazilir."""
    part = hedef.with_name(hedef.name + ".part")
    prog = hedef.with_name(hedef.name + ".progress.json")
    t0 = time.perf_counter()
    hatalar = []
    for k in range(1, deneme + 1):
        mevcut = part.stat().st_size if part.exists() else 0
        if mevcut == toplam:
            break
        if mevcut > toplam:
            part.unlink()
            mevcut = 0
        basliklar = {"Range": f"bytes={mevcut}-"} if mevcut else {}
        try:
            with requests.get(url, headers=basliklar, stream=True, timeout=(30, 120)) as r:
                if r.status_code == 206:
                    kip = "ab"
                elif r.status_code == 200:
                    kip, mevcut = "wb", 0  # sunucu Range'i yok saydi: bastan
                else:
                    r.raise_for_status()
                    raise RuntimeError(f"beklenmeyen HTTP {r.status_code}")
                yazilan, son = mevcut, 0.0
                with open(part, kip) as f:
                    for parca in r.iter_content(1 << 20):
                        if not parca:
                            continue
                        f.write(parca)
                        yazilan += len(parca)
                        if time.perf_counter() - son > 10:
                            son = time.perf_counter()
                            prog.write_text(json.dumps({
                                "bayt": yazilan, "toplam": toplam,
                                "yuzde": round(100 * yazilan / toplam, 2),
                                "gecen_s": round(son - t0, 1), "deneme": k, "zaman": simdi()}))
        except (requests.RequestException, OSError, RuntimeError) as e:
            hatalar.append(f"deneme {k}: {type(e).__name__}: {e}")
            print(hatalar[-1], file=sys.stderr, flush=True)
            time.sleep(min(60, 5 * k))
    son_boyut = part.stat().st_size if part.exists() else 0
    if son_boyut != toplam:
        raise RuntimeError(f"indirme tamamlanamadi: {son_boyut}/{toplam} bayt; hatalar={hatalar[-3:]}")
    part.replace(hedef)
    prog.unlink(missing_ok=True)
    return {"indirme_s": round(time.perf_counter() - t0, 1), "deneme_sayisi": len(hatalar) + 1,
            "hatalar": hatalar}


def zenodo_hedef(ad: str, tar_sakla: bool) -> None:
    z = ZENODO[ad]
    DATA.mkdir(parents=True, exist_ok=True)
    kayit = {"hedef": ad, "baslangic": simdi(), "kaynak": f"zenodo:{z['record']}/{z['key']}"}
    if "OneDrive" in str(DATA):
        print("UYARI: WS/data OneDrive altinda; ~6 GB senkronize edilir. Klasoru 'Bu cihazda her zaman tut' "
              "olarak isaretleyin veya senkronu duraklatin (dosya cevrim-ici-yalniz olursa np.load yavaslar/basarisiz).",
              file=sys.stderr)
    hedef_dizin = DATA / z["dizin"]
    if hedef_dizin.exists() and (hedef_dizin / "labels.npy").exists():
        print(f"{hedef_dizin} zaten var; indirme atlandi (veri_denetle.py ile dogrulayin).")
        kayit.update(durum="ATLANDI_MEVCUT", bitis=simdi())
        log_ekle(kayit)
        return

    meta = requests.get(ZENODO_API + z["record"], timeout=60).json()
    dosya = next(f for f in meta["files"] if f["key"] == z["key"])
    api_md5 = dosya["checksum"].split(":")[-1]
    api_boyut = int(dosya["size"])
    kayit.update(api_md5=api_md5, api_boyut=api_boyut,
                 api_lisans=(meta.get("metadata", {}).get("license", {}) or {}).get("id"),
                 sabit_ile_uyum=(api_md5 == z["md5"] and api_boyut == z["boyut"]))
    if not kayit["sabit_ile_uyum"]:
        print(f"UYARI: Zenodo API degerleri betikteki sabitlerden farkli: {api_md5} {api_boyut}", file=sys.stderr)

    serbest = shutil.disk_usage(DATA).free
    kayit["disk_serbest_bayt_once"] = serbest
    if serbest < 2.2 * api_boyut:
        raise SystemExit(f"Disk yetersiz: serbest {serbest} < gerekli ~{int(2.2 * api_boyut)} (tar + acilmis).")

    tar = DATA / z["key"]
    if not tar.exists():
        kayit.update(indir_devam(dosya["links"]["self"], tar, api_boyut))
    t = time.perf_counter()
    md5, sha = hashler(tar)
    kayit.update(tar_md5=md5, tar_sha256=sha, tar_boyut=tar.stat().st_size,
                 md5_eslesme=(md5 == api_md5), hash_s=round(time.perf_counter() - t, 1))
    if md5 != api_md5:
        log_ekle({**kayit, "durum": "MD5_UYUSMAZ", "bitis": simdi()})
        raise SystemExit(f"MD5 uyusmaz: olculen {md5} != resmi {api_md5}. {tar} silinip yeniden indirilmeli.")

    t = time.perf_counter()
    with tarfile.open(tar) as tf:
        uyeler = tf.getmembers()
        disari = [m.name for m in uyeler if not m.name.replace("\\", "/").startswith(z["dizin"])]
        if disari:
            raise SystemExit(f"Arsivde beklenmeyen ust dizin: {disari[:5]}")
        tf.extractall(DATA, filter="data")
    kayit.update(arsiv_uye_sayisi=len(uyeler), acma_s=round(time.perf_counter() - t, 1))
    if not tar_sakla:
        tar.unlink()
        kayit["tar_silindi"] = True
    kayit.update(durum="TAMAM", bitis=simdi())
    log_ekle(kayit)
    print(json.dumps(kayit, indent=2, ensure_ascii=False))


def torchvision_hedef(ad: str) -> None:
    import torchvision
    t = time.perf_counter()
    sinif = torchvision.datasets.CIFAR10 if ad == "cifar10" else torchvision.datasets.CIFAR100
    test = sinif(root=str(DATA), train=False, download=True)   # torchvision kendi md5'ini dogrular
    train = sinif(root=str(DATA), train=True, download=True)
    kayit = {"hedef": ad, "kaynak": f"torchvision.datasets.{sinif.__name__}(download=True)",
             "url": sinif.url, "resmi_tgz_md5": sinif.tgz_md5,
             "n_test": len(test), "n_train": len(train),
             "sure_s": round(time.perf_counter() - t, 1), "durum": "TAMAM", "bitis": simdi()}
    tgz = DATA / sinif.filename
    if tgz.exists():
        kayit["tgz_md5"], kayit["tgz_sha256"] = hashler(tgz)
        kayit["md5_eslesme"] = kayit["tgz_md5"] == sinif.tgz_md5
    log_ekle(kayit)
    print(json.dumps(kayit, indent=2, ensure_ascii=False))


def model_hedef() -> None:
    import torch
    from robustbench.model_zoo import model_dicts
    from robustbench.model_zoo.enums import BenchmarkDataset, ThreatModel
    from robustbench.utils import download_gdrive, download_gdrive_new, load_model

    gid = model_dicts[BenchmarkDataset.cifar_10][ThreatModel.corruptions]["Standard"]["gdrive_id"]
    kayit = {"hedef": "model", "model": "Standard (WRN-28-10)", "gdrive_id": gid,
             "rakip_kopyasi_ile_ayni_id": gid == STANDARD_GDRIVE_ID_RAKIP, "baslangic": simdi()}
    yol = CKPT / "cifar10" / "corruptions" / "Standard.pt"   # robustbench load_model yol semasi
    yol.parent.mkdir(parents=True, exist_ok=True)

    def html_mi(p: Path) -> bool:
        with open(p, "rb") as f:
            bas = f.read(512).lower()
        return b"<html" in bas or b"<!doctype" in bas

    t = time.perf_counter()
    yontem = "mevcut"
    if not yol.exists():
        # robustbench 1.1 (venv) load_model -> download_gdrive_new (gdown); yedek: eski requests yolu
        # (rakip deposundaki gomulu robustbench kopyasi bu eski yolu kullanir)
        yontem = "robustbench.utils.download_gdrive_new (gdown)"
        try:
            download_gdrive_new(gid, yol)
        except Exception as e:  # noqa: BLE001
            kayit["gdown_hata"] = repr(e)
        if not yol.exists() or html_mi(yol) or yol.stat().st_size < 10_000_000:
            yol.unlink(missing_ok=True)
            yontem = "robustbench.utils.download_gdrive (requests, yedek)"
            try:
                download_gdrive(gid, yol)
            except Exception as e:  # noqa: BLE001
                kayit["requests_hata"] = repr(e)
    kayit.update(indirme_yontemi=yontem, indirme_s=round(time.perf_counter() - t, 1))
    if not yol.exists() or html_mi(yol):
        kayit.update(durum="BASARISIZ_HTML_VEYA_YOK", bitis=simdi())
        log_ekle(kayit)
        raise SystemExit("Model indirilemedi (Google Drive kota/onay sayfasi). Bkz. manifest 'Model' bolumu.")

    kayit["boyut_bayt"] = yol.stat().st_size
    kayit["md5"], kayit["sha256"] = hashler(yol)
    # once yalniz tensor yukle (guvenli), sonra robustbench'in kendi yukleme yolu (strict state_dict)
    ck = torch.load(yol, map_location="cpu", weights_only=True)
    sd = ck.get("state_dict", ck) if isinstance(ck, dict) else ck
    kayit["tensor_sayisi"] = len(sd)
    model = load_model("Standard", model_dir=str(CKPT), dataset="cifar10", threat_model="corruptions")
    kayit["parametre_sayisi"] = int(sum(p.numel() for p in model.parameters()))
    kayit["bn_katman_sayisi"] = int(sum(isinstance(m, torch.nn.BatchNorm2d) for m in model.modules()))
    kayit.update(durum="TAMAM", bitis=simdi())
    log_ekle(kayit)
    print(json.dumps(kayit, indent=2, ensure_ascii=False))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hedef", required=True, choices=["cifar10c", "cifar100c", "cifar10", "cifar100", "model"])
    ap.add_argument("--tar-sakla", action="store_true", help="dogrulama sonrasi .tar dosyasini silme")
    a = ap.parse_args()
    if a.hedef in ZENODO:
        zenodo_hedef(a.hedef, a.tar_sakla)
    elif a.hedef == "model":
        model_hedef()
    else:
        torchvision_hedef(a.hedef)


if __name__ == "__main__":
    main()
