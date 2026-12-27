import json, shutil, sys
from pathlib import Path
ws = Path(sys.argv[1])
q = ws/"kuyruk"
satirlar = [json.loads(l) for l in (q/"k3-baseline.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
st3 = [s for s in satirlar if int(s.get("asama", 3)) == 3]
(q/"k3-baseline-v2.jsonl").write_text("\n".join(json.dumps(s, ensure_ascii=False) for s in st3) + "\n", encoding="utf-8")
b = json.loads((q/"k3-baseline.beklenti.json").read_text(encoding="utf-8"))
b["_aciklama_v2"] = ("2026-12-17 21:40 kullanıcı isteğiyle duraklatma: k3-baseline aşama 1-2 GEÇTİ (sonuclar/beklenti-k3-baseline-asama1/2.md); "
                     "aşama-3 satırları k3-baseline-v2 olarak yeniden kuruldu. Kurallar DEĞİŞMEDİ (yalnız aşama 3 kullanılır; aşama 1-2 kayıtları arşivde).")
(q/"k3-baseline-v2.beklenti.json").write_text(json.dumps(b, indent=2, ensure_ascii=False), encoding="utf-8")
print("v2 satir:", len(st3), [(s["varyant"], s["seed"]) for s in st3])
