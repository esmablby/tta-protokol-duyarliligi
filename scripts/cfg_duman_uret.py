import re, sys
from pathlib import Path
WS = Path(sys.argv[1]); src = WS/"rakip/tta/classification/cfgs/cifar10_c"; dst = WS/"scripts/cfg_duman"
for ad in ("source","norm_test","tent"):
    t = (src/f"{ad}.yaml").read_text(encoding="utf-8")
    t = re.sub(r"(  TYPE:\n)(    - \w+\n)+", r"\1    - gaussian_noise\n", t)
    (dst/f"{ad}.yaml").write_text(t, encoding="utf-8")
print("ok")
