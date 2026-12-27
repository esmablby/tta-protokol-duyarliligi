"""Sabit tohumlu, tabakali alt-orneklem indeksleri -- konu 2b.2 (CPU kucultulmus protokol).

Model / TTA yontemi CALISTIRMAZ. Yalniz labels.npy okunur ve indeks dosyalari yazilir.

Ne uretir
  Her (veri, n, tohum) icin WS/data/altkume/<veri>_n<n>_seed<tohum>.json
    indeksler : siddet blogu icindeki 0..9999 konumlari (artan sirada; akis sirasi ayri bir tohumla
                belirlenir, bu dosya sirayi SABITLEMEZ)
    sinif basina tam n/C ornek (CIFAR-10, n=1000 -> 100/sinif; CIFAR-100, n=1000 -> 10/sinif)
  Ayni indeks kumesi 15 bozulmanin ve 5 siddetin hepsine uygulanir (eslestirilmis tasarim: bozulmalar
  arasi fark goruntu seciminden degil bozulmadan gelir). Bu gecerlidir cunku CIFAR-C'de her bozulma ve
  her siddet blogu ayni 10 000 test goruntusunun ayni siradaki bozulmus halidir
  (veri_denetle.py K2/K2b ile dogrulanir). --bozulma-basina verilirse her bozulma icin ayri dosya ve
  tohum = tohum*100 + bozulma_sirasi ile bagimsiz indeksler uretilir.

Kullanim (WS kokunden):
  & env\\.venv\\Scripts\\python.exe -I scripts\\altkume_indeks.py --veri cifar10c
  & env\\.venv\\Scripts\\python.exe -I scripts\\altkume_indeks.py --veri cifar10c --tohumlar 1234 1235 1236 1237 1238

Uygulama notu: rakip depodaki CORRUPTION.NUM_EX tabakasiz random.sample kullanir ve akisi karistirir;
bu indeksleri kullanmak icin rakip koda dokunmadan WS tarafinda bir sarmalayici (Subset) gerekir (K3).
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

WS = Path(__file__).resolve().parents[1]
DATA = WS / "data"
CIKTI = DATA / "altkume"
CORRUPTIONS = ("gaussian_noise", "shot_noise", "impulse_noise", "defocus_blur", "glass_blur",
               "motion_blur", "zoom_blur", "snow", "frost", "fog", "brightness", "contrast",
               "elastic_transform", "pixelate", "jpeg_compression")
AYAR = {"cifar10c": ("CIFAR-10-C", 10), "cifar100c": ("CIFAR-100-C", 100)}
N_BLOK = 10_000


def tabakali(y: np.ndarray, n: int, C: int, tohum: int) -> np.ndarray:
    if n % C:
        raise ValueError(f"n={n} sinif sayisi C={C} ile tam bolunmuyor; tabakali esit pay mumkun degil")
    k = n // C
    rng = np.random.default_rng(tohum)
    sec = []
    for c in range(C):
        havuz = np.flatnonzero(y == c)
        if len(havuz) < k:
            raise ValueError(f"sinif {c}: {len(havuz)} < {k}")
        sec.append(rng.choice(havuz, size=k, replace=False))
    return np.sort(np.concatenate(sec))


def yaz(veri: str, n: int, tohum: int, idx: np.ndarray, y: np.ndarray, C: int, lab_sha: str,
        bozulma: str | None) -> Path:
    CIKTI.mkdir(parents=True, exist_ok=True)
    ek = f"_{bozulma}" if bozulma else ""
    p = CIKTI / f"{veri}_n{n}_seed{tohum}{ek}.json"
    idx_l = [int(i) for i in idx]
    kayit = {
        "veri": veri, "n": n, "tohum": tohum,
        "rng_tohumu": tohum * 100 + CORRUPTIONS.index(bozulma) if bozulma else tohum,
        "yontem": "tabakali, sinif basina n/C, numpy default_rng.choice(replace=False), artan sirali",
        "uygulama": bozulma or "15 bozulma x 5 siddet (ortak indeks)",
        "indeks_uzayi": "siddet blogu ici 0..9999 (global = (siddet-1)*10000 + indeks)",
        "labels_npy_sha256": lab_sha,
        "sinif_sayilari": np.bincount(y[idx], minlength=C).tolist(),
        "indeks_sha256": hashlib.sha256(json.dumps(idx_l).encode()).hexdigest(),
        "indeksler": idx_l,
    }
    p.write_text(json.dumps(kayit, ensure_ascii=False), encoding="utf-8")
    return p


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--veri", required=True, choices=list(AYAR))
    ap.add_argument("--boyutlar", type=int, nargs="+", default=[1000, 2000, 5000])
    ap.add_argument("--tohumlar", type=int, nargs="+", default=[1234])
    ap.add_argument("--bozulma-basina", action="store_true")
    a = ap.parse_args()

    dizin, C = AYAR[a.veri]
    lab_yol = DATA / dizin / "labels.npy"
    lab = np.load(lab_yol)
    lab_sha = hashlib.sha256(lab_yol.read_bytes()).hexdigest()
    y = lab[:N_BLOK].astype(np.int64)
    for k in range(1, 5):  # varsayim denetimi: tum siddet bloklari ayni etiket dizisi
        assert np.array_equal(y, lab[k * N_BLOK:(k + 1) * N_BLOK]), f"siddet blogu {k + 1} etiketleri farkli"

    for tohum in a.tohumlar:
        for n in a.boyutlar:
            if a.bozulma_basina:
                for j, c in enumerate(CORRUPTIONS):
                    idx = tabakali(y, n, C, tohum * 100 + j)
                    print(yaz(a.veri, n, tohum, idx, y, C, lab_sha, c))
            else:
                idx = tabakali(y, n, C, tohum)
                print(yaz(a.veri, n, tohum, idx, y, C, lab_sha, None),
                      "sinif min/max:", np.bincount(y[idx], minlength=C).min(), np.bincount(y[idx], minlength=C).max())


if __name__ == "__main__":
    main()
