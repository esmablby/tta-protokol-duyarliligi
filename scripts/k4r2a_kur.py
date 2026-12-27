import json,sys
from pathlib import Path
ws=Path(sys.argv[1]); q=ws/"kuyruk"
py=str(ws/"env"/".venv"/"Scripts"/"python.exe"); kos=str(ws/"scripts"/"rakip_kos.py")
V=[("h02c_bn1","norm_test"),("h02c_bnema","norm_ema")]
VAL="speckle_noise,gaussian_blur,spatter,saturate"
def s(v,y,seed,a,n,boz,dk):
    return {"varyant":v,"seed":str(seed),"etiket":f"{y} n={n} a{a}","hipotez":"H02c","ebeveyn":None,"gpu_zorunlu":False,"asama":a,"zaman_siniri_dk":dk,"kural":None,
     "komut":[py,"-X","utf8",kos,"--kok",str(ws),"--yontem",y,"--seed",str(seed),"--n",str(n),"--bozulmalar",boz,"--out","{RUN_DIR}/metrics.json"]}
r=[]
for v,y in V: r.append(s(v,y,1,1,200,"speckle_noise",30))
for sd in (1,2):
    for v,y in V: r.append(s(v,y,sd,2,600,"speckle_noise,gaussian_blur",60))
for sd in (1,2,3):
    for v,y in V: r.append(s(v,y,sd,3,3000,VAL,180))
(q/"k4-r2a.jsonl").write_text("\n".join(json.dumps(x,ensure_ascii=False) for x in r)+"\n",encoding="utf-8")
print(len(r))