import json, sys
from pathlib import Path
ws = Path(sys.argv[1]); q = ws/"kuyruk"
py = str(ws/"env"/".venv"/"Scripts"/"python.exe"); kos = str(ws/"scripts"/"rakip_kos.py")
V = [("h00_source","source"),("h00_bn1","norm_test"),("h00_tent","tent"),("h00_eata","eata"),("h01_eta","eta"),("h02_bnema","norm_ema")]
VAL = "speckle_noise,gaussian_blur,spatter,saturate"
def satir(v, y, seed, asama, n, boz, dk, hip):
    return {"varyant":v,"seed":str(seed),"etiket":f"{y} n={n} a{asama}","hipotez":hip,"ebeveyn":None,"gpu_zorunlu":False,
            "asama":asama,"zaman_siniri_dk":dk,"kural":None,
            "komut":[py,"-X","utf8",kos,"--kok",str(ws),"--yontem",y,"--seed",str(seed),"--n",str(n),"--bozulmalar",boz,"--out","{RUN_DIR}/metrics.json"]}
HIP = {"h00_":"H00","h01_":"H01","h02_":"H02b"}
def hip(v): return HIP[v[:4]]
rows=[]
for v,y in V: rows.append(satir(v,y,1,1,200,"speckle_noise",30,hip(v)))
for s in (1,2):
    for v,y in V: rows.append(satir(v,y,s,2,600,"speckle_noise,gaussian_blur",60,hip(v)))
for s in (1,2,3):
    for v,y in V: rows.append(satir(v,y,s,3,1000,VAL,120,hip(v)))
(q/"k4-r1.jsonl").write_text("\n".join(json.dumps(r,ensure_ascii=False) for r in rows)+"\n",encoding="utf-8")
print(len(rows),"satir")