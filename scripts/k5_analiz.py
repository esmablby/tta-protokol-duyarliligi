"""K5 test-akışı analizi (H08): runs/*_h08_* -> sonuclar/k5-test-sonuc.md + leaderboard-test.csv.
Eşleştirilmiş (seed bazlı) kazanç G = BN-1 - yöntem; df=n-1 t-testi (n=3 için df=2 kapalı form, n>3 için scipy)."""
import json, math, sys, statistics as st
from pathlib import Path

ws = Path(sys.argv[1]); runs = ws / "runs"; out = ws / "sonuclar"
MAP = {"norm_test": "BN-1", "tent": "TENT", "eta": "ETA", "norm_ema": "EMA-BN"}
res = {}   # (yontem, seed) -> metrics
for d in sorted(runs.glob("*_h08_*")):
    m, done = d / "metrics.json", d / ".done"
    if not (m.exists() and done.exists()):
        continue
    j = json.loads(m.read_text(encoding="utf-8"))
    if j.get("n_ornek_toplam") != 45000:
        continue                       # duman/ön-uçuş (doğrulama) koşumlarını ele
    res[(j["yontem"], int(j["seed"]))] = j  # sonraki (daha yeni) koşum öncekini ezer

def pval(t, df):
    if df == 2:
        return 1 - abs(t) / math.sqrt(2 + t * t)
    try:
        from scipy import stats
        return 2 * (1 - stats.t.cdf(abs(t), df))
    except Exception:
        return float("nan")

def paired(ref, y):
    seeds = sorted(s for (m, s) in res if m == y and (ref, s) in res)
    g = [res[(ref, s)]["ortalama_hata_yuzde"] - res[(y, s)]["ortalama_hata_yuzde"] for s in seeds]
    n = len(g)
    if n < 2:
        return seeds, g, None, None, None
    mu, sd = st.mean(g), st.stdev(g)
    t = mu / (sd / math.sqrt(n)) if sd > 0 else float("inf")
    return seeds, g, mu, sd, pval(t, n - 1)

L = ["# K5 — Test akışı sonucu (H08, n=3000/bozulma, 15 bozulma)", "",
     "Kaynak: `runs/*_h08_*` (yalnız 45 000 görüntülü, `.done` damgalı koşumlar). Üretici: `scripts/k5_analiz.py`.", ""]
rows = ["yontem,n_seed,ort_hata,std,seedler"]
L += ["## Ortalama hata % (test, seed bazlı)", "", "| Yöntem | s1 | s2 | s3 | Ort ± std | n |", "|---|---|---|---|---|---|"]
for y in MAP:
    v = {s: res[(y, s)]["ortalama_hata_yuzde"] for (m, s) in res if m == y}
    if not v:
        continue
    vals = [v[s] for s in sorted(v)]
    sd = st.stdev(vals) if len(vals) > 1 else float("nan")
    cells = [f"{v[s]:.2f}" if s in v else "–" for s in (1, 2, 3)]
    L.append(f"| {MAP[y]} | {' | '.join(cells)} | {st.mean(vals):.2f} ± {sd:.2f} | {len(vals)} |")
    rows.append(f"{MAP[y]},{len(vals)},{st.mean(vals):.4f},{sd:.4f},{'/'.join(f'{x:.3f}' for x in vals)}")
(out / "leaderboard-test.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")

L += ["", "## Eşleştirilmiş kazanç G = BN-1 − yöntem (puan; + = yöntem daha iyi)", "",
      "| Yöntem | Seed bazlı G | Ort ± std | p (eşleşt. t) | n |", "|---|---|---|---|---|"]
for y in ("tent", "eta", "norm_ema"):
    seeds, g, mu, sd, p = paired("norm_test", y)
    if mu is None:
        continue
    L.append(f"| {MAP[y]} | {' / '.join(f'{x:+.2f}' for x in g)} | {mu:+.2f} ± {sd:.2f} | {p:.3f} | {len(g)} |")
seeds, g, mu, sd, p = paired("tent", "eta")
if mu is not None:
    L.append(f"| ETA − TENT | {' / '.join(f'{x:+.2f}' for x in g)} | {mu:+.2f} ± {sd:.2f} | {p:.3f} | {len(g)} |")

L += ["", "## Bozulma bazında ortalama hata % (seed ortalaması)", ""]
boz = sorted(k[5:] for k in next(iter(res.values())) if k.startswith("hata_"))
head = [MAP[y] for y in MAP if any(m == y for (m, _) in res)]
ys = [y for y in MAP if any(m == y for (m, _) in res)]
L += ["| Bozulma | " + " | ".join(head) + " |", "|---|" + "---|" * len(head)]
for b in boz:
    cells = []
    for y in ys:
        v = [res[(m, s)][f"hata_{b}"] for (m, s) in res if m == y]
        cells.append(f"{st.mean(v):.1f}")
    L.append(f"| {b} | " + " | ".join(cells) + " |")

L += ["", "## K3 (n=1000/bozulma, test) ile karşılaştırma — UYARI: K3 BN-1 tam akış (n=10000, tek seed), TENT/EATA alt-örnekli",
      "", "| | BN-1 | TENT | EATA/ETA | G_TENT | G_EATA |", "|---|---|---|---|---|---|",
      "| K3 (n=1000; BN-1 tam akış) | 20.35 | 19.66 | 19.18 | +0.69 | +1.17 |"]
def mean_of(y):
    v = [res[(m, s)]["ortalama_hata_yuzde"] for (m, s) in res if m == y]
    return st.mean(v) if v else float("nan")
b, t, e = mean_of("norm_test"), mean_of("tent"), mean_of("eta")
L.append(f"| H08 (n=3000) | {b:.2f} | {t:.2f} | {e:.2f} | {b-t:+.2f} | {b-e:+.2f} |")
(out / "k5-test-sonuc.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
