"""Rakip TTA deposunu (DOKUNULMAZ) calistirmadan once tek bir calisma-zamani uyarlamasi yapar.

Sorun (sabit commit 8b2ed63): datasets.data_loading.get_source_loader imzasina zorunlu `use_clip` eklenmis,
ama methods/{eata,rmt,gtta,santa}.py cagrilari eski imzayla (use_clip yok) -> TypeError.
Cozum (protokol-notr, deponun dosyalarini degistirmez): get_source_loader'i, `use_clip` verilmediyse
use_clip=False (CLIP olmayan varsayilan; cifar10_c/WRN-28 icin zaten False) ekleyen bir sarmalayiciyla
`methods` ice aktarilmadan ONCE degistirir. Sonra test_time.py'yi ayni argumanlarla calistirir.
Kullanim: python tta_baslat.py <test_time.py argumanlari...>   (cwd = rakip/tta/classification)
"""
import functools
import os
import runpy
import sys

sys.path.insert(0, os.getcwd())  # depo koku (cwd) ice aktarma yoluna: scripts/ klasorunden calisiyoruz

import datasets.data_loading as dl

_orijinal = dl.get_source_loader


@functools.wraps(_orijinal)
def _sarmal(*args, **kwargs):
    if "use_clip" not in kwargs and len(args) < 6:
        kwargs["use_clip"] = False
    return _orijinal(*args, **kwargs)


dl.get_source_loader = _sarmal
sys.argv = ["test_time.py"] + sys.argv[1:]
runpy.run_path("test_time.py", run_name="__main__")

