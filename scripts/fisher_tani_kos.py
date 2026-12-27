"""H09 metrik koprusu: EATA'yi olcum kancali baslaticiyla (fisher_tani.py) kosturur, hata oranlarini ve
Fisher tani ozetini {RUN_DIR}/metrics.json'a yazar. rakip_kos.py ile ayni cfg uretimi (rakip kodu dokunulmaz).

python fisher_tani_kos.py --kok WS --seed 1 --n 1000 --bozulmalar a,b,c,d --out {RUN_DIR}/metrics.json
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import subprocess
import sys
import time
from pathlib import Path

SATIR = re.compile(r"cifar10_c error % \[(\w+?)(\d)\]\[#samples=(\d+)\]: ([\d.]+)%")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kok", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--bozulmalar", required=True)
    a = ap.parse_args()

    ws = Path(a.kok).resolve()
    out = Path(a.out).resolve()
    run = out.parent
    clf = ws / "rakip" / "tta" / "classification"
    py = ws / "env" / ".venv" / "Scripts" / "python.exe"
    cfg_txt = (clf / "cfgs" / "cifar10_c" / "eata.yaml").read_text(encoding="utf-8")
    liste = "".join(f"    - {b}\n" for b in a.bozulmalar.split(","))
    cfg_txt = re.sub(r"(  TYPE:\n)(    - \w+\n)+", lambda m: m.group(1) + liste, cfg_txt)
    cfg_yol = run / "cfg_eata.yaml"
    cfg_yol.write_text(cfg_txt, encoding="utf-8")
    tani_yol = run / "fisher_tani.json"

    komut = [str(py), "-X", "utf8", "-W", "ignore", str(ws / "scripts" / "fisher_tani.py"), "--cfg", str(cfg_yol),
             "DATA_DIR", str(ws / "data"), "CKPT_DIR", str(ws / "data" / "ckpt"),
             "SAVE_DIR", str(run / "depo_cikti"), "RNG_SEED", str(a.seed), "CORRUPTION.NUM_EX", str(a.n)]
    import os
    env = dict(os.environ, FISHER_TANI_JSON=str(tani_yol))
    t0 = time.perf_counter()
    p = subprocess.run(komut, cwd=clf, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    sure = time.perf_counter() - t0
    (run / "depo_stdout.log").write_text(p.stdout + "\n--- STDERR ---\n" + p.stderr, encoding="utf-8")
    if p.returncode != 0:
        print(p.stderr[-2000:], file=sys.stderr)
        return p.returncode

    hatalar, ornek = {}, 0
    for m in SATIR.finditer(p.stdout + p.stderr):
        hatalar[m.group(1)] = float(m.group(4))
        ornek += int(m.group(3))
    if not hatalar or not tani_yol.exists():
        print("hata orani satiri ya da tani json yok", file=sys.stderr)
        return 3
    tani = json.loads(tani_yol.read_text(encoding="utf-8"))
    b = tani["batch"]
    oranlar = [x["oran_l2"] for x in b if "oran_l2" in x]
    metrics = {"ortalama_hata_yuzde": round(sum(hatalar.values()) / len(hatalar), 4), "n_bozulma": len(hatalar),
               "n_ornek_toplam": ornek, "sure_sn": round(sure, 1), "yontem": "eata_fisher_tani", "seed": a.seed, "n": a.n,
               "n_batch": len(b), "n_guncelleme": sum(1 for x in b if x["guncelle"]),
               "ewc_loss_maks": max(x["ewc"] for x in b), "ewc_loss_son": b[-1]["ewc"],
               "entropi_loss_ort": round(statistics.mean(x["entropi_loss"] for x in b), 6),
               "oran_l2_medyan": statistics.median(oranlar) if oranlar else None,
               "oran_l2_maks": max(oranlar) if oranlar else None,
               "oran_elemanbazli_maks": max((x["oran_elemanbazli_maks"] for x in b if "oran_elemanbazli_maks" in x), default=None),
               "parametre_kaymasi_son": b[-1]["parametre_kaymasi_l2"]}
    if isinstance(tani["fisher"], dict):
        metrics.update({f"fisher_{k}": v for k, v in tani["fisher"].items()})
    metrics.update({f"hata_{k}": v for k, v in hatalar.items()})
    out.write_text(json.dumps(metrics, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: metrics[k] for k in ("ortalama_hata_yuzde", "n_batch", "oran_l2_maks", "ewc_loss_maks")}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
