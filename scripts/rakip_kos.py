"""Metrik koprusu: rakip TTA deposunu (rakip/tta, DOKUNULMAZ) calistirir, gunlugunden
hata oranlarini okuyup {RUN_DIR}/metrics.json yazar.

Kullanim (kosum.py/kuyruk.py icinden):
  python rakip_kos.py --kok WS --yontem tent --seed 1 --n 1000 --out {RUN_DIR}/metrics.json
    [--bozulmalar gaussian_noise,shot_noise]   # varsayilan: yontemin 15 bozulmasi
    [--ek "OPTIM.LR 0.001"]                    # ek yacs secenekleri (bosluk ayrik anahtar deger)

--n: CORRUPTION.NUM_EX (rastgele alt-ornek; deponun kendi RNG_SEED'ine bagli secimi). -1 = 10 000/bozulma (tam).
--seed: RNG_SEED. Depoda akis sirasini ve alt-ornek secimini belirler.
metrics.json (duz sozluk): ortalama_hata_yuzde, hata_<bozulma>, n_ornek_toplam, sure_sn, yontem, seed, n
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

SATIR = re.compile(r"cifar10_c error % \[(\w+?)(\d)\]\[#samples=(\d+)\]: ([\d.]+)%")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kok", required=True)
    ap.add_argument("--yontem", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--n", type=int, default=-1)
    ap.add_argument("--out", required=True)
    ap.add_argument("--bozulmalar", default="")
    ap.add_argument("--ek", default="")
    a = ap.parse_args()

    ws = Path(a.kok).resolve()
    out = Path(a.out).resolve()
    run = out.parent
    clf = ws / "rakip" / "tta" / "classification"
    py = ws / "env" / ".venv" / "Scripts" / "python.exe"
    cfg_src = clf / "cfgs" / "cifar10_c" / f"{a.yontem}.yaml"
    if not cfg_src.exists():
        print(f"yapilandirma yok: {cfg_src}", file=sys.stderr)
        return 2
    cfg_txt = cfg_src.read_text(encoding="utf-8")
    if a.bozulmalar:
        liste = "".join(f"    - {b}\n" for b in a.bozulmalar.split(","))
        cfg_txt = re.sub(r"(  TYPE:\n)(    - \w+\n)+", lambda m: m.group(1) + liste, cfg_txt)
    cfg_yol = run / f"cfg_{a.yontem}.yaml"
    cfg_yol.write_text(cfg_txt, encoding="utf-8")

    komut = [str(py), "-X", "utf8", "-W", "ignore", str(ws / "scripts" / "tta_baslat.py"), "--cfg", str(cfg_yol),
             "DATA_DIR", str(ws / "data"), "CKPT_DIR", str(ws / "data" / "ckpt"),
             "SAVE_DIR", str(run / "depo_cikti"), "RNG_SEED", str(a.seed),
             "CORRUPTION.NUM_EX", str(a.n)]
    if a.ek.strip():
        komut += a.ek.split()
    t0 = time.perf_counter()
    p = subprocess.run(komut, cwd=clf, capture_output=True, text=True, encoding="utf-8", errors="replace")
    sure = time.perf_counter() - t0
    (run / "depo_stdout.log").write_text(p.stdout + "\n--- STDERR ---\n" + p.stderr, encoding="utf-8")
    if p.returncode != 0:
        print(p.stderr[-2000:], file=sys.stderr)
        return p.returncode

    hatalar, ornek = {}, 0
    for m in SATIR.finditer(p.stdout + p.stderr):
        ad, siddet, n_, h = m.group(1), m.group(2), int(m.group(3)), float(m.group(4))
        hatalar[ad] = h
        ornek += n_
    if not hatalar:
        print("hata orani satiri bulunamadi (log: depo_stdout.log)", file=sys.stderr)
        return 3
    metrics = {"ortalama_hata_yuzde": round(sum(hatalar.values()) / len(hatalar), 4),
               "n_bozulma": len(hatalar), "n_ornek_toplam": ornek, "sure_sn": round(sure, 1),
               "yontem": a.yontem, "seed": a.seed, "n": a.n}
    metrics.update({f"hata_{k}": v for k, v in hatalar.items()})
    out.write_text(json.dumps(metrics, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: metrics[k] for k in ("ortalama_hata_yuzde", "n_bozulma", "n_ornek_toplam", "sure_sn")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())

