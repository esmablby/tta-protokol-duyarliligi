import json,sys
from pathlib import Path
ws=Path(sys.argv[1]); q=ws/"kuyruk"
py=str(ws/"env"/".venv"/"Scripts"/"python.exe"); kos=str(ws/"scripts"/"rakip_kos.py")
VAL="speckle_noise,gaussian_blur,spatter,saturate"
# (varyant, yontem, ek, n_tam, hipotez)
V=[("h05_sar","sar",None,1000,"H05"),("h06_tent2","tent","OPTIM.STEPS 2",1000,"H06"),("h04_tent3k","tent",None,3000,"H04"),("h04_eta3k","eta",None,3000,"H04")]
def s(v,y,ek,seed,a,n,boz,dk,h):
    c=[py,"-X","utf8",kos,"--kok",str(ws),"--yontem",y,"--seed",str(seed),"--n",str(n),"--bozulmalar",boz]
    if ek: c+=["--ek",ek]
    c+=["--out","{RUN_DIR}/metrics.json"]
    return {"varyant":v,"seed":str(seed),"etiket":f"{y} n={n} a{a}","hipotez":h,"ebeveyn":None,"gpu_zorunlu":False,"asama":a,"zaman_siniri_dk":dk,"kural":None,"komut":c}
r=[]
for v,y,ek,n,h in V: r.append(s(v,y,ek,1,1,200,"speckle_noise",30,h))
for sd in (1,2):
    for v,y,ek,n,h in V: r.append(s(v,y,ek,sd,2,600,"speckle_noise,gaussian_blur",60,h))
for sd in (1,2,3):
    for v,y,ek,n,h in V: r.append(s(v,y,ek,sd,3,n,VAL,180,h))
(q/"k4-r2b.jsonl").write_text("\n".join(json.dumps(x,ensure_ascii=False) for x in r)+"\n",encoding="utf-8")
print(len(r))