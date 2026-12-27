"""K2 veri denetimi (kapi) -- konu 2b.2. Model/yontem CALISTIRMAZ; yalniz dosya/dizi istatistigi.

Kullanim (WS kokunden; once veri_indir.py ile cifar10c + cifar10 indirilmis olmali):
  & env\\.venv\\Scripts\\python.exe -I scripts\\veri_denetle.py --veri cifar10c
  & env\\.venv\\Scripts\\python.exe -I scripts\\veri_denetle.py --veri cifar100c

Ciktilar: WS/data/data_manifest.json icine <veri> anahtariyla yazilir (diger anahtarlar korunur);
ekrana manifest icin kisa ozet basar. Kapi kosullari:
  K1 butunluk  : 15 bozulma dosyasi var; her biri (50000,32,32,3) uint8; labels.npy (50000,)
  K1b dagilim  : her siddet blogunda sinif basina 10000/C ornek (CIFAR-10: 1000, CIFAR-100: 100)
  K2 eslesme   : her siddet blogunun etiketleri == orijinal test etiketleri (10 000, ayni sira)
  K2b hizalama : siddet-1 goruntuleri hizali temiz test goruntusune, 1 kaydirilmis olandan daha yakin (MAD)
  K4 sizinti   : bozulmus goruntu hash'i ∩ egitim kumesi hash'i = 0 (tam eslesme); temiz test ∩ egitim sayisi raporlanir
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import pickle
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[1]
DATA = WS / "data"
MANIFEST = DATA / "data_manifest.json"

CORRUPTIONS = ("gaussian_noise", "shot_noise", "impulse_noise", "defocus_blur", "glass_blur",
               "motion_blur", "zoom_blur", "snow", "frost", "fog", "brightness", "contrast",
               "elastic_transform", "pixelate", "jpeg_compression")  # rakip conf.py varsayilan sirasi
AYAR = {
    "cifar10c": dict(dizin="CIFAR-10-C", temiz="cifar-10-batches-py", C=10),
    "cifar100c": dict(dizin="CIFAR-100-C", temiz="cifar-100-python", C=100),
}
N = 10_000


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def temiz_yukle(ad: str, dizin: Path):
    """torchvision'in indirdigi python pickle'larini okur (torchvision ile ayni bicim)."""
    def oku(p):
        with open(p, "rb") as f:
            return pickle.load(f, encoding="latin1")
    if ad == "cifar10c":
        te = oku(dizin / "test_batch")
        xte, yte = te["data"], np.asarray(te["labels"])
        tr = [oku(dizin / f"data_batch_{i}") for i in range(1, 6)]
        xtr = np.concatenate([t["data"] for t in tr])
        ytr = np.concatenate([np.asarray(t["labels"]) for t in tr])
    else:
        te, tr = oku(dizin / "test"), oku(dizin / "train")
        xte, yte = te["data"], np.asarray(te["fine_labels"])
        xtr, ytr = tr["data"], np.asarray(tr["fine_labels"])
    hwc = lambda x: x.reshape(-1, 3, 32, 32).transpose(0, 2, 3, 1).copy()
    return hwc(xte), yte, hwc(xtr), ytr


def satir_hash(x: np.ndarray) -> list[bytes]:
    x = np.ascontiguousarray(x)
    return [hashlib.sha1(x[i].tobytes()).digest() for i in range(len(x))]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--veri", required=True, choices=list(AYAR))
    a = ap.parse_args()
    s = AYAR[a.veri]
    kok = DATA / s["dizin"]
    R: dict = {"veri": a.veri, "dizin": str(kok), "zaman": dt.datetime.now().astimezone().isoformat(timespec="seconds")}

    # --- butunluk: dosyalar, boyut, sha256
    dosyalar = sorted(p for p in kok.iterdir() if p.is_file())
    R["dosya_sayisi"] = len(dosyalar)
    R["toplam_bayt"] = int(sum(p.stat().st_size for p in dosyalar))
    R["dosyalar"] = {p.name: {"bayt": p.stat().st_size, "sha256": sha256(p)} for p in dosyalar}
    R["ek_bozulmalar_kullanilmaz"] = sorted(p.stem for p in dosyalar
                                            if p.suffix == ".npy" and p.stem not in CORRUPTIONS and p.stem != "labels")
    eksik = [c for c in CORRUPTIONS if not (kok / f"{c}.npy").exists()]
    R["eksik_bozulma"] = eksik

    # --- etiketler ve dagilim
    lab = np.load(kok / "labels.npy")
    R["labels_shape"], R["labels_dtype"] = list(lab.shape), str(lab.dtype)
    bloklar = [lab[k * N:(k + 1) * N] for k in range(5)]
    R["siddet_bloklari_ozdes"] = bool(all(np.array_equal(bloklar[0], b) for b in bloklar))
    say = [np.bincount(b.astype(np.int64), minlength=s["C"]).tolist() for b in bloklar]
    R["sinif_sayilari_siddet1"] = say[0]
    R["sinif_min_max_tum_siddetler"] = [int(min(map(min, say))), int(max(map(max, say)))]
    R["dengesizlik_orani"] = round(max(map(max, say)) / max(1, min(map(min, say))), 4)

    # --- orijinal test ile etiket eslesmesi + sizinti
    xte, yte, xtr, ytr = temiz_yukle(a.veri, DATA / s["temiz"])
    R["temiz_test_n"], R["temiz_train_n"] = int(len(yte)), int(len(ytr))
    R["etiket_eslesme_siddet_basina"] = [int((b == yte).sum()) for b in bloklar]
    h_tr = set(satir_hash(xtr))
    h_te = satir_hash(xte)
    h_te_set = set(h_te)
    R["temiz_test_kesisim_train_tam_hash"] = int(sum(h in h_tr for h in h_te))
    R["temiz_test_ici_tekrar"] = int(len(h_te) - len(set(h_te)))

    bozulma = {}
    for c in CORRUPTIONS:
        if c in eksik:
            continue
        x = np.load(kok / f"{c}.npy")
        d = {"shape": list(x.shape), "dtype": str(x.dtype)}
        hs = satir_hash(x)
        d["kesisim_train_tam_hash"] = int(sum(h in h_tr for h in hs))
        d["temiz_test_ile_ozdes_siddet_basina"] = [int(sum(h in h_te_set for h in hs[k * N:(k + 1) * N])) for k in range(5)]
        x1 = x[:N].astype(np.int16)
        d["mad_hizali_s1"] = round(float(np.abs(x1 - xte).mean()), 3)
        d["mad_kaydirilmis_s1"] = round(float(np.abs(x1 - np.roll(xte, 1, axis=0)).mean()), 3)
        bozulma[c] = d
        del x, x1
    R["bozulma"] = bozulma

    # --- kapi
    C = s["C"]
    kapi = {
        "K1_15_bozulma_var": not eksik,
        "K1_sekil_dtype": all(v["shape"] == [50000, 32, 32, 3] and v["dtype"] == "uint8" for v in bozulma.values()),
        "K1_labels_50000": R["labels_shape"] == [50000],
        "K1b_sinif_basina_10000_bolu_C": R["sinif_min_max_tum_siddetler"] == [N // C, N // C],
        "K2_etiket_eslesme_10000": R["etiket_eslesme_siddet_basina"] == [N] * 5 and R["siddet_bloklari_ozdes"],
        "K2b_hizalama": all(v["mad_hizali_s1"] < v["mad_kaydirilmis_s1"] for v in bozulma.values()),
        "K4_bozulmus_kesisim_train_0": all(v["kesisim_train_tam_hash"] == 0 for v in bozulma.values()),
    }
    R["kapi"] = kapi
    R["kapi_gecti"] = all(kapi.values())

    tum = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    tum[a.veri] = R
    MANIFEST.write_text(json.dumps(tum, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"{a.veri}: dosya={R['dosya_sayisi']} bayt={R['toplam_bayt']} ek={R['ek_bozulmalar_kullanilmaz']}")
    print(f"sinif min/max={R['sinif_min_max_tum_siddetler']} etiket eslesme={R['etiket_eslesme_siddet_basina']}")
    print(f"temiz test∩train tam-hash={R['temiz_test_kesisim_train_tam_hash']} "
          f"bozulmus∩train={sum(v['kesisim_train_tam_hash'] for v in bozulma.values())}")
    for k, v in kapi.items():
        print(f"  {k}: {'GECTI' if v else 'KALDI'}")
    print("KAPI:", "GECTI" if R["kapi_gecti"] else "KALDI", "->", MANIFEST)


if __name__ == "__main__":
    main()
