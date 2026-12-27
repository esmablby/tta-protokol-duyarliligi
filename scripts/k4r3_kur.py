import json,sys
from pathlib import Path
ws=Path(sys.argv[1]); q=ws/"kuyruk"
py=str(ws/"env"/".venv"/"Scripts"/"python.exe"); kos=str(ws/"scripts"/"rakip_kos.py")
VAL="speckle_noise,gaussian_blur,spatter,saturate"
V=[("h07_bn1","norm_test"),("h07_tent","tent"),("h07_eta","eta")]
def s(v,y,seed,a,n,boz,dk):
    return {"varyant":v,"seed":str(seed),"etiket":f"{y} n={n} a{a}","hipotez":"H07","ebeveyn":None,"gpu_zorunlu":False,"asama":a,"zaman_siniri_dk":dk,
     "kural":None,"komut":[py,"-X","utf8",kos,"--kok",str(ws),"--yontem",y,"--seed",str(seed),"--n",str(n),"--bozulmalar",boz,"--out","{RUN_DIR}/metrics.json"]}
r=[]
for v,y in V: r.append(s(v,y,1,1,200,"speckle_noise",30))
for sd in (1,2):
    for v,y in V: r.append(s(v,y,sd,2,600,"speckle_noise,gaussian_blur",60))
for sd in (1,2,3):
    for v,y in V: r.append(s(v,y,sd,3,6000,VAL,300))
(q/"k4-r3.jsonl").write_text("\n".join(json.dumps(x,ensure_ascii=False) for x in r)+"\n",encoding="utf-8")
print(len(r))