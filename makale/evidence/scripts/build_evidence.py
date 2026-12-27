"""Kanıt defteri + tablolar + figür verisi — doğrudan deney_workspace/runs/*/{config,metrics}.json ve .done damgalarından.
Çalıştırma: python build_evidence.py   (proje kökünden veya herhangi bir yerden; yollar sabit)"""
import json, math, statistics as st
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]            # .../yzmakaleuretimskill
DWS = ROOT / "deney_workspace" / "2b-2-a-unified-fair-comparison-of-test-time-adaptatio"
MW = ROOT / "makale_workspace" / "tta-protokol-duyarliligi"
EV, TAB, FIGD = MW / "evidence", MW / "evidence" / "tables", MW / "figures" / "data"
for d in (TAB, FIGD):
    d.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- koşumları oku
R = {}      # (varyant, seed) -> son geçerli (asama 3, rc=0, .done) koşum
ALL = []    # bütçe için tüm damgalı koşumlar
for d in sorted((DWS / "runs").iterdir()):
    if not (d.is_dir() and (d / "config.json").exists()):
        continue
    c = json.loads((d / "config.json").read_text(encoding="utf-8"))
    done = d / ".done"
    if not done.exists():
        continue
    dn = done.read_text(encoding="utf-8", errors="ignore")
    m = d / "metrics.json"
    j = json.loads(m.read_text(encoding="utf-8")) if m.exists() else None
    ALL.append((c, j, d.name))
    if j is not None and c.get("asama") in (3, None):
        R[(c["varyant"], int(c["seed"]))] = (c, j, d.name)

def runs(v):
    return {s: R[(v, s)] for (vv, s) in R if vv == v}

def err(v):
    return {s: x[1]["ortalama_hata_yuzde"] for s, x in runs(v).items()}

def sure(v):
    return {s: x[1]["sure_sn"] for s, x in runs(v).items()}

def ms(vals):
    vals = list(vals)
    return st.mean(vals), (st.stdev(vals) if len(vals) > 1 else float("nan"))

def pdf2(t):                       # df=2 iki yönlü p (kapalı form)
    return 1 - abs(t) / math.sqrt(2 + t * t)

def paired(ref, y):
    a, b = err(ref), err(y)
    seeds = sorted(set(a) & set(b))
    g = [a[s] - b[s] for s in seeds]
    mu, sd = ms(g)
    n = len(g)
    t = mu / (sd / math.sqrt(n)) if sd > 0 else float("inf")
    p = pdf2(t) if n == 3 else float("nan")
    return seeds, g, mu, sd, p

# ---------------------------------------------------------------- yapılandırma
VAL = {   # (n) -> {yontem: varyant}
    1000: {"BN-1": "h00_bn1", "TENT": "h00_tent", "EATA": "h00_eata", "ETA": "h01_eta", "EMA-BN": "h02_bnema",
           "Source": "h00_source", "SAR": "h05_sar", "TENT-2adım": "h06_tent2"},
    3000: {"BN-1": "h02c_bn1", "TENT": "h04_tent3k", "ETA": "h04_eta3k", "EMA-BN": "h02c_bnema"},
    6000: {"BN-1": "h07_bn1", "TENT": "h07_tent", "ETA": "h07_eta"},
}
TEST = {"BN-1": "h08_bn1", "TENT": "h08_tent", "ETA": "h08_eta", "EMA-BN": "h08_ema"}
K3 = {"Source": "baseline_source", "BN-1": "baseline_bn1", "TENT": "baseline_tent", "EATA": "baseline_eata"}

cols_n_ev = [1000, 3000, 6000]
kay = []
def add(id_, metrik, yontem, veri, deger, birim, ayrim="—", n_seed=None, kaynak="yazilim", kd="", kk="", atif=None):
    kay.append({"id": id_, "metrik": metrik, "yontem": yontem, "veri_seti": veri, "deger": deger, "birim": birim,
                "ayrim": ayrim, "n_seed": n_seed, "kaynak": kaynak, "kaynak_dosya": kd, "kaynak_konum": kk,
                "atif": atif, "durum": "gecerli"})

def r(x, k=2):
    return round(float(x), k)

# ---------------------------------------------------------------- doğrulama / test hata kayıtları
for n, mp in VAL.items():
    for y, v in mp.items():
        e = err(v)
        mu, sd = ms(e.values())
        add(f"VAL-{y}-n{n}", "ortalama hata", y, f"CIFAR-10-C doğrulama (4 bozulma), n={n}/bozulma", r(mu, 3), "%",
            f"seed ort. (std {sd:.3f})" if len(e) > 1 else "tek seed", len(e), "yazilim",
            f"DWS/runs/*_{v}_s*/metrics.json", "ortalama_hata_yuzde")
        for s, x in sorted(e.items()):
            add(f"VAL-{y}-n{n}-s{s}", "ortalama hata", y, f"doğrulama n={n}", r(x, 3), "%", f"seed {s}", 1, "yazilim",
                f"DWS/runs/{R[(v, s)][2]}/metrics.json", "ortalama_hata_yuzde")
for y, v in TEST.items():
    e = err(v)
    mu, sd = ms(e.values())
    add(f"TEST-{y}", "ortalama hata", y, "CIFAR-10-C test (15 bozulma), n=3000/bozulma", r(mu, 3), "%",
        f"seed ort. (std {sd:.3f})", len(e), "yazilim", f"DWS/runs/*_{v}_s*/metrics.json", "ortalama_hata_yuzde")
    for s, x in sorted(e.items()):
        add(f"TEST-{y}-s{s}", "ortalama hata", y, "test n=3000", r(x, 3), "%", f"seed {s}", 1, "yazilim",
            f"DWS/runs/{R[(v, s)][2]}/metrics.json", "ortalama_hata_yuzde")
for y, v in K3.items():
    e = err(v)
    mu, sd = ms(e.values())
    add(f"K3-{y}", "ortalama hata (test, K3 replikasyon)", y, "CIFAR-10-C test (15 bozulma)", r(mu, 3), "%",
        "tam akış (n=10000), tek seed" if y in ("Source", "BN-1") else f"n=1000/bozulma, seed ort.; std {sd:.2f}", len(e), "yazilim",
        f"DWS/runs/*_{v}_s*/metrics.json", "ortalama_hata_yuzde")

# ---------------------------------------------------------------- eşleştirilmiş kazançlar
G = {}      # (bölge, n, yontem) -> (seeds, g, mu, sd, p)
for n, mp in VAL.items():
    for y in ("TENT", "ETA", "EMA-BN", "EATA", "SAR", "TENT-2adım"):
        if y in mp and "BN-1" in mp:
            G[("val", n, y)] = paired(mp["BN-1"], mp[y])
for y in ("TENT", "ETA", "EMA-BN"):
    G[("test", 3000, y)] = paired(TEST["BN-1"], TEST[y])
G[("test", 3000, "ETA-TENT")] = paired(TEST["TENT"], TEST["ETA"])
G[("val", 3000, "ETA-TENT")] = paired(VAL[3000]["TENT"], VAL[3000]["ETA"])
G[("val", 6000, "ETA-TENT")] = paired(VAL[6000]["TENT"], VAL[6000]["ETA"])
G[("val", 1000, "ETA-EATA")] = paired(VAL[1000]["EATA"], VAL[1000]["ETA"])
G[("val", 1000, "ETA-TENT")] = paired(VAL[1000]["TENT"], VAL[1000]["ETA"])
T2, T7 = 4.302653, 2.364624            # t_{0.975}, df=2 ve df=7
for (bol, n, y), (seeds, g, mu, sd, p) in G.items():
    h = T2 * sd / math.sqrt(len(g)) if len(g) == 3 else float("nan")
    add(f"G-{bol}-{y}-n{n}", "eşleştirilmiş fark (seed bazlı)", y,
        "doğrulama (4 bozulma)" if bol == "val" else "test (15 bozulma)", r(mu, 3), "puan",
        f"ref=BN-1 (ETA-TENT: ref=TENT; ETA-EATA: ref=EATA); std {sd:.3f}; p={p:.4f}; %95 GA [{mu-h:+.2f}, {mu+h:+.2f}] (t df=2); seed farkları {[r(x,3) for x in g]}",
        len(g), "yazilim", "türetilmiş: runs/*/metrics.json", "ortalama_hata_yuzde farkı, seed eşleşmeli")
# Holm (test ailesi: TENT, ETA, EMA-BN, ETA-TENT)
fam = sorted((G[("test", 3000, y)][4], y) for y in ("TENT", "ETA", "EMA-BN", "ETA-TENT"))
run_max = 0.0
for i, (p, y) in enumerate(fam):
    run_max = max(run_max, min(1.0, (len(fam) - i) * p))
    add(f"HOLM-test-{y}-n3000", "Holm-düzeltilmiş p (4 karşılaştırmalı aile)", y, "test (15 bozulma)", r(run_max, 3), "p",
        f"ham p={p:.4f}; aile: TENT, ETA, EMA-BN, ETA-TENT", 3, "yazilim", "türetilmiş: G-test-*", "Holm step-down")
# eğim: G ~ ln n, doğrulama, 9 seed-düzeyi nokta (n=1000/3000/6000)
for y in ("TENT", "ETA"):
    xs, ys = [], []
    for n in cols_n_ev:
        for gv in G[("val", n, y)][1]:
            xs.append(math.log(n)); ys.append(gv)
    mx, my = st.mean(xs), st.mean(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (z - my) for x, z in zip(xs, ys)) / sxx
    a = my - b * mx
    sse = sum((z - (a + b * x)) ** 2 for x, z in zip(xs, ys))
    se = math.sqrt(sse / (len(xs) - 2) / sxx)
    add(f"TREND-val-{y}", "G ~ ln(n) eğimi (9 seed düzeyi nokta)", y, "doğrulama (4 bozulma)", r(b, 3), "puan / ln n",
        f"%95 GA [{b-T7*se:+.2f}, {b+T7*se:+.2f}] (t df=7); seed noktaları iç içe değil, bağımsız tekrar sayılır", 9, "yazilim",
        "türetilmiş: G-val-*", "OLS")
# sabit geçiş payı modeli G(n)=Ginf-a/n, n=1000 ve 3000 noktalarına uydurulup n=6000 için öngörü
for y in ("TENT", "ETA"):
    g1, g3, g6 = (G[("val", n, y)][2] for n in (1000, 3000, 6000))
    a_ = (g3 - g1) / (1 / 1000 - 1 / 3000)
    ginf = g1 + a_ / 1000
    add(f"MODEL-sabit-gecis-{y}-n6000", "sabit geçiş modeli G(n)=Ginf-a/n ile n=6000 öngörüsü", y, "doğrulama (4 bozulma)", r(ginf - a_ / 6000, 2), "puan",
        f"Ginf={ginf:.2f}, a={a_:.0f}; gözlenen {g6:.2f}; üç noktalı gösterge, kanıt değil", 3, "yazilim", "türetilmiş: G-val-*-n1000/n3000", "iki nokta uydurması")
# K3 test, n=1000 (eşleşmemiş: BN-1 tam akış tek seed)
k3b = err(K3["BN-1"])[1]
for y in ("TENT", "EATA"):
    mu, _ = ms(err(K3[y]).values())
    add(f"G-k3test-{y}-n1000", "fark (EŞLEŞMEMİŞ: BN-1 tam akış tek seed)", y, "test (15 bozulma)", r(k3b - mu, 3), "puan",
        "BN-1 n=10000/bozulma, tek seed; yöntem n=1000/bozulma 3 seed ort.", 3, "yazilim", "DWS/runs/*baseline_*", "fark")

# ---------------------------------------------------------------- süre
def per1k(v, imgs):
    s = sure(v)
    return st.median(s.values()) / imgs * 1000      # medyan: bazı koşumlar makine yavaşlamasıyla ≈2x uzadı
cost = {}
for y, v in TEST.items():
    cost[y] = per1k(v, 45000)
for y, v in TEST.items():
    add(f"SURE-test-{y}", "süre / 1000 görüntü", y, "test n=3000", r(cost[y], 1), "sn", f"BN-1'e oran {cost[y]/cost['BN-1']:.2f}",
        len(sure(v)), "yazilim", f"DWS/runs/*_{v}_s*/metrics.json", "sure_sn")
costv = {y: per1k(v, 12000) for y, v in {"BN-1": "h02c_bn1", "TENT": "h04_tent3k", "ETA": "h04_eta3k", "EMA-BN": "h02c_bnema"}.items()}
add("SURE-ETA-vs-EATA-val1000", "ETA süresi / EATA süresi", "ETA", "doğrulama n=1000",
    r(ms(sure("h01_eta").values())[0] / ms(sure("h00_eata").values())[0], 3), "oran", "—", 3, "yazilim",
    "DWS/runs/*_h01_eta_s*, *_h00_eata_s*", "sure_sn")
add("SURE-SAR-vs-BN1-val1000", "SAR süresi / BN-1 süresi", "SAR", "doğrulama n=1000",
    r(ms(sure("h05_sar").values())[0] / ms(sure("h00_bn1").values())[0], 2), "oran", "—", 3, "yazilim",
    "DWS/runs/*_h05_sar_s*, *_h00_bn1_s*", "sure_sn")
add("SURE-TENT2-vs-TENT-val1000", "TENT 2-adım süresi / TENT süresi", "TENT-2adım", "doğrulama n=1000",
    r(ms(sure("h06_tent2").values())[0] / ms(sure("h00_tent").values())[0], 2), "oran", "—", 3, "yazilim",
    "DWS/runs/*_h06_tent2_s*, *_h00_tent_s*", "sure_sn")

# ---------------------------------------------------------------- SAR sıfırlama sayısı (rakip log'undan)
for s, (c, j, name) in sorted(runs("h05_sar").items()):
    lg = DWS / "runs" / name / "depo_stdout.log"
    nres = sum(1 for ln_ in lg.read_text(encoding="utf-8", errors="ignore").splitlines() if "now reset the model" in ln_)
    nb = j["n_ornek_toplam"] // 200
    add(f"SAR-reset-s{s}", "SAR sıfırlama sayısı (log 'now reset the model')", "SAR", "doğrulama n=1000 (20 batch)", nres, "adet",
        f"toplam batch {nb}; RESET_CONSTANT_EM=0.2", 1, "yazilim", f"DWS/runs/{name}/depo_stdout.log", "sar.py satırı sayımı")
    add(f"SAR-batch-s{s}", "adaptasyon batch sayısı (n_ornek_toplam/200)", "SAR", "doğrulama n=1000", nb, "adet", "—", 1, "yazilim",
        f"DWS/runs/{name}/metrics.json", "n_ornek_toplam")

# ---------------------------------------------------------------- bozulma kırılımı (test)
boz = sorted(k[5:] for k in next(iter(R.values()))[1] if k.startswith("hata_"))
bz = {y: {b: ms(x[1][f"hata_{b}"] for x in runs(v).values())[0] for b in boz} for y, v in TEST.items()}
for y in TEST:
    for b in boz:
        add(f"BOZ-test-{y}-{b}", "ortalama hata", y, f"test: {b}", r(bz[y][b], 2), "%", "seed ort.", 3, "yazilim",
            f"DWS/runs/*_{TEST[y]}_s*/metrics.json", f"hata_{b}")

# ---------------------------------------------------------------- bütçe
bud = defaultdict(lambda: [0, 0.0])
for c, j, name in ALL:
    h = c.get("hipotez") or ("H09" if str(c.get("varyant", "")).startswith("h09") else "K3")
    s = j["sure_sn"] if j and "sure_sn" in j else 0.0
    bud[h][0] += 1
    bud[h][1] += s
tot_runs = sum(v[0] for v in bud.values())
tot_h = sum(v[1] for v in bud.values()) / 3600
add("META-kosum-damga", "`.done` damgalı koşum sayısı", "tüm koşumlar", "—", tot_runs, "adet", "—", None, "yazilim",
    "DWS/runs/*/.done", "sayım")
add("META-cpu-saat", "toplam koşum süresi (damgalı, sure_sn toplamı)", "tüm koşumlar", "—", r(tot_h, 1), "saat", "—", None,
    "yazilim", "DWS/runs/*/metrics.json", "sure_sn toplamı")

nstop = sum(1 for c, j, name in ALL if j is None)
add("META-yetim-kosum", "durdurma sonucu yetim kalan (metrics.json yok, rc=96) koşum sayısı", "tüm koşumlar", "—", nstop, "adet",
    "kullanıcı isteğiyle 4 kez durdurma; yetim koşumlar makale sayılarına girmedi", None, "yazilim", "DWS/runs/*/.done", "metrics.json'sız damgalı koşum sayımı")
add("META-model-parametre", "WRN-28-10 Standard parametre sayısı", "model", "RobustBench Standard.pt", 36479194, "adet",
    "≈36.48 M; 25 BN katmanı", None, "yazilim", "DWS/data/data_manifest.md", "Standard.pt satırı")
for h in sorted(bud):
    add(f"BUTCE-{h}", "damgalı koşum sayısı ve süre", h, "—", r(bud[h][1] / 3600, 2), "saat", f"{bud[h][0]} koşum", None, "yazilim",
        "DWS/runs/*/metrics.json", "sure_sn toplamı (hipotez alanına göre)")
ONK = [("H07-ETA-G6000", "[+1.0, +1.8]"), ("H07-TENT-G6000", "[+0.7, +1.4]"), ("H08-BN1-hata", "[19.5, 21.5]"),
       ("H08-TENT-G3000", "[+0.8, +2.0]"), ("H08-ETA-G3000", "[+1.2, +2.5]"), ("H08-EMA-fark", "BN-1'den +8..+20 kötü"),
       ("H08-kirmizi-bayrak", "G > +3.5")]
ONK += [("H01-ETA-EATA-fark", "[0, 0.4] puan (ETA'nın EATA'ya göre hata farkı)"), ("H01-sure", "ETA süresi EATA'dan %10-15 kısa"),
        ("H02-EMA-G1000", "[0, 0.6] puan (G)"), ("H02b-EMA-G1000", "[1, 6] puan kötü"),
        ("H02c-EMA-G3000", "[-16, -8] puan; H02'ye göre en az %30 küçülme"),
        ("H03-TENT-G", "[0.2, 0.6] puan"), ("H05-SAR-G", "±0.3 puan"), ("H05-sure", "TENT süresinin 2.0-2.4 katı"),
        ("H06-TENT2-G", "[-0.3, +0.5] puan"), ("H04-TENT-G3000-aralik", "[-0.5, +0.3]"), ("H04-ETA-G3000-aralik", "[-0.1, +0.6]"),
        ("H04-esik", "G(3000)-G(1000) en az 0.1 puan")]
for k, v in ONK:
    add(f"ONKAYIT-{k}", "ön-kayıtlı beklenti aralığı", k.split("-")[1], "hipotez kartı", v, "aralık", "koşumdan önce yazıldı", None,
        "yazilim", f"DWS/hipotezler/{k.split('-')[0]}.md", "üst tablo 'Beklenen etki' satırı")

# ---------------------------------------------------------------- literatür değerleri (kaynaklı)
LIT = [("Source", "43.5–43.51", "±0.10"), ("BN-1", "20.4–20.44", "±0.10"), ("TENT", "20.0–20.7", "±1.2"), ("EATA", "17.9–18.5", "±0.5")]
for y, l, t in LIT:
    add(f"LIT-{y}", "literatür ortalama hata (tam akış, CIFAR-10-C sev.5 sürekli)", y, "CIFAR-10-C test", l, "%", f"tolerans {t}", None,
        "literatur", "deney_workspace/.../notlar/literatur-cipa.md", "replikasyon tablosu", "marsden_2024_roid; wang_2022_cotta; majumdar_2026_condition; yu_2023_ttabench (aralık kaynakları literature.md)")

add("LIT-TENT-episodik-CoTTA", "TENT-online* (bozulma başına sıfırlamalı) ortalama hata, CIFAR-10-C", "TENT", "CIFAR-10-C test", 18.6, "%",
    "bozulma başına model sıfırlanır (CoTTA Tablo 2)", None, "literatur", "makale_workspace/.../notes/citation-audit.md", "CoTTA T2", "wang_2022_cotta")
add("LIT-TENT-episodik-Majumdar", "TENT, koşul başına taze model, ortalama hata, CIFAR-10-C", "TENT", "CIFAR-10-C test", 18.58, "%",
    "ön-baskı; her koşul taze modelle", None, "literatur", "makale_workspace/.../notes/citation-audit.md", "Majumdar ve Saha", "majumdar_2026_condition")
add("META-durma-kurali", "döngü durma kuralı: iki ardışık tur kazancı", "protokol", "—", 0.5, "puan", "ön-kayıtlı durma kuralı", None, "yazilim",
    "DWS/konu.md", "durma kuralı")
add("META-butce-siniri", "CPU-saat bütçe sınırı", "protokol", "—", 40, "CPU-saat", "K1'de yazılmış üst sınır", None, "yazilim",
    "DWS/konu.md", "bütçe")
_cf = "DWS/rakip/tta/classification/cfgs/cifar10_c/"
for nm_, val_, yp_, kk_ in [("CFG-lr", "1e-3 (Adam)", "TENT/EATA/ETA/SAR", "OPTIM.LR"), ("CFG-adim", 1, "TENT/EATA/ETA/SAR", "OPTIM.STEPS"),
                            ("CFG-fisher-alpha-EATA", 1.0, "EATA", "EATA.FISHER_ALPHA"), ("CFG-fisher-alpha-ETA", 0.0, "ETA", "EATA.FISHER_ALPHA"),
                            ("CFG-fisher-ornek", 2000, "EATA", "EATA.NUM_SAMPLES"), ("CFG-d-margin", 0.4, "EATA/ETA", "EATA.D_MARGIN"),
                            ("CFG-sar-reset", 0.2, "SAR", "SAR.RESET_CONSTANT_EM (conf.py)"), ("CFG-ema-alpha", 0.1, "EMA-BN", "BN.ALPHA (conf.py)"),
                            ("CFG-batch", 200, "tümü", "TEST.BATCH_SIZE")]:
    add(nm_, "kütüphane varsayılan yapılandırması", yp_, "—", val_, "—", "değiştirilmedi", None, "yazilim", _cf + "*.yaml", kk_)
add("LIT-SAR-kutuphane", "rakip kütüphanenin kendi tablosunda SAR ve BN-1 (CIFAR-10-C sürekli)", "SAR/BN-1", "CIFAR-10-C test", "20.4 / 20.4", "%",
    "SAR = BN-1 (kütüphane tablosu)", None, "literatur", "deney_workspace/.../notlar/literatur-cipa.md", "SAR satırı", "marsden_2024_roid")
# ---------------------------------------------------------------- H09 Fisher tanı koşumu (tek seed, tanı niteliğinde)
_h9 = R.get(("h09_fisher_tani", 1))
if _h9 is not None:
    _m = _h9[1]
    _kd = f"DWS/runs/{_h9[2]}/metrics.json"
    _ayr = "tanı koşumu, seed 1, n=1000, 4 doğrulama bozulması"
    _vs = "doğrulama n=1000, 20 batch"
    add("FISHER-hata", "EATA ölçüm kancalı koşum ortalama hata (H01 EATA seed 1 ile aynı olmalı)", "EATA", _vs, r(_m["ortalama_hata_yuzde"], 3), "%", _ayr, 1, "yazilim", _kd, "ortalama_hata_yuzde")
    add("FISHER-oran-l2-maks", "Fisher cezası gradyanı / entropi gradyanı, L2 oranı, 20 batch'in en büyüğü", "EATA", _vs, _m["oran_l2_maks"], "oran", _ayr, 1, "yazilim", _kd, "oran_l2_maks")
    add("FISHER-oran-l2-medyan", "Fisher cezası gradyanı / entropi gradyanı, L2 oranı, medyan", "EATA", _vs, _m["oran_l2_medyan"], "oran", _ayr, 1, "yazilim", _kd, "oran_l2_medyan")
    add("FISHER-oran-eleman-maks", "Fisher/entropi gradyanı eleman bazlı oranın en büyüğü (tüm parametre ve batch'ler)", "EATA", _vs, _m["oran_elemanbazli_maks"], "oran", _ayr, 1, "yazilim", _kd, "oran_elemanbazli_maks")
    add("FISHER-ceza-maks", "Fisher cezasının değeri, en büyük (son batch)", "EATA", _vs, _m["ewc_loss_maks"], "kayıp", _ayr, 1, "yazilim", _kd, "ewc_loss_maks")
    add("FISHER-entropi-ort", "entropi kaybı, batch ortalaması", "EATA", _vs, _m["entropi_loss_ort"], "kayıp", _ayr, 1, "yazilim", _kd, "entropi_loss_ort")
    add("FISHER-kayma-son", "parametre kayması ‖θ−θ0‖₂, son batch", "EATA", _vs, r(_m["parametre_kaymasi_son"], 3), "L2", _ayr, 1, "yazilim", _kd, "parametre_kaymasi_son")
    add("FISHER-matris-maks", "Fisher köşegeninin en büyük girdisi", "EATA", "2000 kaynak görüntü", _m["fisher_maks"], "—", _ayr, 1, "yazilim", _kd, "fisher_maks")
    add("FISHER-matris-ort", "Fisher köşegeninin ortalaması", "EATA", "2000 kaynak görüntü", _m["fisher_ortalama"], "—", _ayr, 1, "yazilim", _kd, "fisher_ortalama")
    add("FISHER-n-param", "cezaya giren parametre sayısı (BN ölçek ve kayma)", "EATA", "WRN-28-10", _m["fisher_n_param"], "adet", _ayr, 1, "yazilim", _kd, "fisher_n_param")
    add("FISHER-n-batch", "ölçülen batch sayısı (hepsinde güncelleme yapıldı)", "EATA", _vs, _m["n_batch"], "adet", _ayr, 1, "yazilim", _kd, "n_batch")
meta = {"donanim": "4 çekirdekli dizüstü CPU (i7-1165G7 sınıfı), GPU yok; Windows 11", "tarih": "2026-12-27", "tekrar_sayisi": 3,
        "kosul": "Tüm TENT/ETA/EMA/SAR karşılaştırmaları seed 1–3, seed başına BN-1 ile eşleştirilmiş fark; K3 Source/BN-1 tam akışta tek deterministik seed. Test akışı H08'de bir kez açıldı (K3 replikasyonu ayrıca test akışında koştu).",
        "DWS": "deney_workspace/2b-2-a-unified-fair-comparison-of-test-time-adaptatio",
        "uretici": "makale_workspace/tta-protokol-duyarliligi/evidence/scripts/build_evidence.py",
        "birim_notu": "hata = yüzde; fark = BN-1 − yöntem (+ yöntem daha iyi); p: eşleştirilmiş t, df=n−1 (n=3 için kapalı form)",
        "kullanilmayan": "aşama 1–2 duman/ön-uçuş koşumları (n≤600) makale sayısı değildir; yetim koşumlar (rc=96) kullanılmadı."}
(EV / "evidence.json").write_text(json.dumps({"deney_meta": meta, "kayitlar": kay}, ensure_ascii=False, indent=1), encoding="utf-8")

# ================================================================= TABLOLAR
def f(x, k=2):
    return f"{x:.{k}f}"
def pm(vals, k=2):
    mu, sd = ms(vals)
    return f"{mu:.{k}f}" + (f" $\\pm$ {sd:.{k}f}" if len(list(vals)) > 1 else "")
def ptxt(p):
    return "$<0.001$" if p < 0.001 else f"${p:.3f}$"
def wrap(cols, head, rows, cap, lab, small=True):
    s = ["\\begin{table}[!htbp]", "\\caption{" + cap + "}\\label{" + lab + "}", "\\footnotesize" if small else "",
         "\\begin{tabularx}{\\textwidth}{" + cols + "}", "\\toprule", head + " \\\\", "\\midrule"]
    s += [(x if x.strip() == "\\midrule" else x + " \\\\") for x in rows]
    s += ["\\bottomrule", "\\end{tabularx}", "\\end{table}"]
    return "\n".join(s) + "\n"
def save(name, text):
    (TAB / name).write_text(text, encoding="utf-8")

# 1 replikasyon
rows = []
lit = {y: (l, t) for y, l, t in LIT}
kar = {"Source": "yeşil", "BN-1": "yeşil", "TENT": "yeşil", "EATA": "sarı"}
for y, v in K3.items():
    e = err(v)
    veri = "tam akış (150k)" if y in ("Source", "BN-1") else "$n{=}1000$ (15k)"
    rows.append(f"{y} & {pm(e.values()) if len(e)>1 else f(list(e.values())[0])} & {veri} & {len(e)} & {lit[y][0].replace('–','--')} & {lit[y][1].replace('±','$\\pm$')} & {kar[y]}")
save("tab_replikasyon.tex", wrap("lXlrrrl", "Yöntem & Bizim [\\%] & Veri & Seed & Literatür [\\%] & Tolerans & Karar", rows,
     "Test akışında replikasyon: bizim hata değerleri ve literatür aralıkları [\\%]. Source ve BN-1 tam akış (tek seed); TENT ve EATA bozulma başına 1000 görüntü.", "tab:replikasyon"))

# 2 doğrulama referansları
cols_n = [1000, 3000, 6000]
order = ["Source", "BN-1", "TENT", "TENT-2adım", "EATA", "ETA", "SAR", "EMA-BN"]
rows = []
for y in order:
    cells = []
    for n in cols_n:
        v = VAL[n].get(y)
        cells.append(pm(err(v).values()) if v else "--")
    rows.append(f"{y} & " + " & ".join(cells))
save("tab_dogrulama.tex", wrap("lXXX", "Yöntem & $n{=}1000$ & $n{=}3000$ & $n{=}6000$", rows,
     "Doğrulama bölgesinde ortalama hata [\\%] (3 seed ortalaması $\\pm$ std); $n$ bozulma başına görüntü sayısıdır, ``--'' koşulmadı.", "tab:dogrulama"))

# 3 kazanç eğrisi
rows = []
def grow(lbl, key):
    if key not in G:
        return
    seeds, g, mu, sd, p = G[key]
    h = T2 * sd / math.sqrt(len(g))
    rows.append(f"{lbl} & " + " / ".join(f"{x:+.3f}" for x in g) + f" & {mu:+.2f} $\\pm$ {sd:.2f} & [{mu-h:+.2f}, {mu+h:+.2f}] & {ptxt(p)}")
for n in cols_n:
    for y in ("TENT", "ETA"):
        grow(f"Doğrulama, {y}, $n{{=}}{n}$", ("val", n, y))
for y in ("TENT", "ETA"):
    grow(f"Test, {y}, $n{{=}}3000$", ("test", 3000, y))
for key, lbl in ((("val", 1000, "ETA-TENT"), "Doğrulama, ETA$-$TENT, $n{=}1000$"), (("val", 3000, "ETA-TENT"), "Doğrulama, ETA$-$TENT, $n{=}3000$"),
                 (("val", 6000, "ETA-TENT"), "Doğrulama, ETA$-$TENT, $n{=}6000$"), (("test", 3000, "ETA-TENT"), "Test, ETA$-$TENT, $n{=}3000$")):
    grow(lbl, key)
save("tab_egri.tex", wrap("lXXXl", "Karşılaştırma & Seed farkları & Ort. $\\pm$ std & 95\\% GA & $p$", rows,
     "Eşleştirilmiş kazanç $G=\\text{BN-1}-\\text{yöntem}$ [puan]: seed 1/2/3 farkları, 95\\% GA ve $p$ (eşleşt. $t$, df$=2$, düzeltmesiz, keşifsel). ETA$-$TENT satırlarında referans TENT.", "tab:egri"))

# 4 test ana tablo
rows = []
for y in TEST:
    e = err(TEST[y])
    cells = " & ".join(f(e[s]) for s in (1, 2, 3))
    mtxt = pm(e.values())
    if y == "BN-1":
        gtxt, ptx = "--", "--"
    else:
        seeds, g, mu, sd, p = G[("test", 3000, y)]
        gtxt, ptx = f"{mu:+.2f} $\\pm$ {sd:.2f}", ptxt(p)
        if p < 0.05 and mu > 0:
            gtxt = "\\iyi{" + gtxt + "}"
        elif p < 0.05 and mu < 0:
            gtxt = "\\kotu{" + gtxt + "}"
    rows.append(f"{y} & {cells} & \\mbox{{{mtxt}}} & \\mbox{{{gtxt}}} & {ptx} & {cost[y]/cost['BN-1']:.2f}")
save("tab_test.tex", wrap("lrrrXXrr", "Yöntem & s1 & s2 & s3 & Ort. $\\pm$ std & $G$ [puan] & $p$ & Süre oranı", rows,
     "Test akışında hata [\\%] ($n{=}3000$), BN-1'e göre kazanç $G$ ve süre oranı (seed medyanı). Renk: BN-1'e göre $p{<}0.05$ iyi (mavi) ya da kötü (kırmızı); ETA ile TENT ayrışmaz.", "tab:test"))

# 5 bozulma kırılımı
rows = []
FLOW = ["gaussian_noise", "shot_noise", "impulse_noise", "defocus_blur", "glass_blur", "motion_blur", "zoom_blur", "snow", "frost", "fog",
        "brightness", "contrast", "elastic_transform", "pixelate", "jpeg_compression"]
for b in [x for x in FLOW if x in boz] + [x for x in boz if x not in FLOW]:
    rows.append(b.replace("_", "\\_") + " & " + " & ".join(f(bz[y][b], 2) for y in TEST))
rows.append("\\midrule")
rows.append("Ortalama & " + " & ".join(f(ms(err(TEST[y]).values())[0], 2) for y in TEST))
save("tab_bozulma.tex", wrap("lXXXX", "Bozulma & " + " & ".join(TEST), rows,
     "Test akışında bozulma bazında hata [\\%] (bozulma başına $n{=}3000$, 3 seed ortalaması).", "tab:bozulma"))

# 6 bütçe
rows = []
nm = {"K3": "K3 replikasyon", "H00": "H00 referans", "H01": "H01 ETA", "H02": "H02 EMA-BN", "H02b": "H02/H02b EMA-BN $n{=}1000$", "H02c": "H02c EMA $n{=}3000$",
      "H04": "H04 akış uzunluğu", "H05": "H05 SAR", "H06": "H06 TENT 2-adım", "H07": "H07 eğri $n{=}6000$", "H08": "H08 test akışı", "H09": "H09 Fisher tanısı"}
for h in sorted(bud):
    rows.append(f"{nm.get(h, h)} & {bud[h][0]} & {bud[h][1]/3600:.1f}")
rows.append("\\midrule")
rows.append(f"Toplam & {tot_runs} & {tot_h:.1f}")
save("tab_butce.tex", wrap("lXX", "Aşama & Damgalı koşum & CPU-saat", rows,
     "Deney bütçesi: damgalı koşum sayısı ve CPU-saat (duman ve ön-uçuş dahil; yetim koşumlar süre kaydı olmadığından hariç).", "tab:butce"))

# ================================================================= FİGÜR VERİSİ
def ln(*xs):
    return " ".join(str(x) for x in xs)
hdr = "n gmu gmin gmax\n"
for y in ("TENT", "ETA"):
    lines = [hdr.strip()]
    for n in cols_n:
        seeds, g, mu, sd, p = G[("val", n, y)]
        lines.append(ln(n, f"{mu:.4f}", f"{min(g):.4f}", f"{max(g):.4f}"))
    (FIGD / f"fig1_val_{y.lower()}.dat").write_text("\n".join(lines) + "\n", encoding="utf-8")
    seeds, g, mu, sd, p = G[("test", 3000, y)]
    (FIGD / f"fig1_test_{y.lower()}.dat").write_text(hdr + ln(3000, f"{mu:.4f}", f"{min(g):.4f}", f"{max(g):.4f}") + "\n", encoding="utf-8")
    k3 = k3b - ms(err(K3['TENT' if y == 'TENT' else 'EATA']).values())[0]
    (FIGD / f"fig1_k3_{y.lower()}.dat").write_text("n g\n" + ln(1000, f"{k3:.4f}") + "\n", encoding="utf-8")
# bozulma kırılımı: BN-1 - TENT, BN-1 - ETA, BN-1 - EMA (test)
lines = ["i boz tent eta ema"]
for i, b in enumerate(boz, 1):
    lines.append(ln(i, b.replace("_", "-"), f"{bz['BN-1'][b]-bz['TENT'][b]:.3f}", f"{bz['BN-1'][b]-bz['ETA'][b]:.3f}", f"{bz['BN-1'][b]-bz['EMA-BN'][b]:.3f}"))
(FIGD / "fig2_bozulma.dat").write_text("\n".join(lines) + "\n", encoding="utf-8")
# makrolar (metin için)
mac = []
def mc(n, v):
    mac.append(f"\\newcommand{{\\{n}}}{{{v}}}")
mc("GtentTest", f"{G[('test',3000,'TENT')][2]:+.2f}"); mc("GetaTest", f"{G[('test',3000,'ETA')][2]:+.2f}")
(FIGD / "makrolar.tex").write_text("\n".join(mac) + "\n", encoding="utf-8")
print("kayit:", len(kay), "| damgali kosum:", tot_runs, "| CPU-saat:", round(tot_h, 1))
for k, v in sorted(G.items()):
    print(k, [round(x, 2) for x in v[1]], round(v[2], 3), round(v[3], 3), None if math.isnan(v[4]) else round(v[4], 4))
print({y: round(c, 1) for y, c in cost.items()})
print("val sure/1k:", {y: round(c, 1) for y, c in costv.items()})
print(dict((k, (v[0], round(v[1] / 3600, 2))) for k, v in sorted(bud.items())))
