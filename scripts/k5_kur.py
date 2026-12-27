import json,sys
from pathlib import Path
ws=Path(sys.argv[1]); q=ws/"kuyruk"
py=str(ws/"env"/".venv"/"Scripts"/"python.exe"); kos=str(ws/"scripts"/"rakip_kos.py")
V=[("h08_bn1","norm_test"),("h08_tent","tent"),("h08_eta","eta"),("h08_ema","norm_ema")]
def s(v,y,seed,a,n,boz,dk):
    c=[py,"-X","utf8",kos,"--kok",str(ws),"--yontem",y,"--seed",str(seed),"--n",str(n)]
    if boz: c+=["--bozulmalar",boz]
    c+=["--out","{RUN_DIR}/metrics.json"]
    return {"varyant":v,"seed":str(seed),"etiket":f"{y} n={n} a{a}","hipotez":"H08","ebeveyn":None,"gpu_zorunlu":False,"asama":a,"zaman_siniri_dk":dk,"kural":None,"komut":c}
r=[]
for v,y in V: r.append(s(v,y,1,1,200,"speckle_noise",30))
for sd in (1,2):
    for v,y in V: r.append(s(v,y,sd,2,600,"speckle_noise,gaussian_blur",60))
for sd in (1,2,3):
    for v,y in V[:3]: r.append(s(v,y,sd,3,3000,"",240))
for sd in (1,2,3): r.append(s(*V[3],sd,3,3000,"",240))
(q/"k5-test.jsonl").write_text("\n".join(json.dumps(x,ensure_ascii=False) for x in r)+"\n",encoding="utf-8")
SRC="H08 ön-kaydı (2026-12-24)"
def ar(v,a,b,k): return {"tur":"aralik","varyant":v,"alt":a,"ust":b,"kaynak":k}
def tv(v): return {"tur":"tavan","varyant":v,"referans":"h08_bn1","en_cok":3.5,"kaynak":"H08 kırmızı bayrak G>3.5"}
sure={"tur":"ikincil_aralik","metrik":"sure_sn","alt":1,"ust":18000}
val="doğrulama bozulmaları, H07/H00 değerleri etrafında geniş"
def vr(): return [ar("h08_bn1",8,35,val),ar("h08_tent",8,35,val),ar("h08_eta",8,35,val),ar("h08_ema",8,80,"H02c: EMA doğrulamada BN-1+16..22")]
b={"metrik":"ortalama_hata_yuzde","yon":"min","_aciklama":"ÖN-KAYIT 2026-12-24: k5-test = H08 (test akışı, tek açılış)",
 "asama":{
  "1":{"aciklama":"DUMAN (doğrulama bozulması)","kurallar":[{"tur":"sonlu"},{"tur":"aralik","alt":0,"ust":100,"kaynak":"tanım"},{"tur":"min_kosum","n":4}]},
  "2":{"aciklama":"ÖN-UÇUŞ n=600 (doğrulama)","kurallar":[{"tur":"sonlu"},{"tur":"farkli_seedler_farkli"}]+vr()+[tv("h08_tent"),tv("h08_eta"),sure]},
  "3":{"aciklama":"TAM TEST n=3000 × 15 bozulma × 3 seed","kurallar":[{"tur":"sonlu"},{"tur":"farkli_seedler_farkli"},
    ar("h08_bn1",18,23,"K3: BN-1 tam akış 20.35; lit 20.4-20.44; H08 [19.5,21.5] + pay"),
    ar("h08_tent",16,23,"K3 TENT n=1000 19.66; H08 beklentisi BN-1−[0.8,2.0]"),
    ar("h08_eta",15.5,23,"K3 EATA n=1000 19.18; H08 beklentisi BN-1−[1.2,2.5]"),
    ar("h08_ema",20,60,"H08: BN-1+[8,20]; doğrulama H02c +16"),tv("h08_tent"),tv("h08_eta"),sure,{"tur":"min_kosum","n":12}]}}}
(q/"k5-test.beklenti.json").write_text(json.dumps(b,ensure_ascii=False,indent=2),encoding="utf-8")
print(len(r))