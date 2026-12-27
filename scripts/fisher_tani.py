"""H09 tani: EATA'daki Fisher (EWC) cezasi egitimi etkiliyor mu? ETA = EATA bire bir cikmasinin nedeni.

tta_baslat.py ile ayni calisma-zamani uyarlamasini yapar (rakip kod DOKUNULMAZ), ek olarak
methods.eata.EATA.__init__ ve .loss_calculation'i SARAR: orijinali aynen cagirir, donus degerlerine
dokunmaz; ek olarak Fisher cezasinin degerini ve gradyanini (entropi gradyanina oranla) olcer.
Olcum yorungeyi degistirmez (autograd.grad cagrilari .grad alanina yazmaz; yalniz retain_graph kullanir).

Kullanim (cwd = rakip/tta/classification): env FISHER_TANI_JSON=<cikti.json> python fisher_tani.py <test_time.py argumanlari>
"""
import functools
import json
import os
import runpy
import sys

import torch

sys.path.insert(0, os.getcwd())

import datasets.data_loading as dl

_orijinal = dl.get_source_loader


@functools.wraps(_orijinal)
def _sarmal(*args, **kwargs):
    if "use_clip" not in kwargs and len(args) < 6:
        kwargs["use_clip"] = False
    return _orijinal(*args, **kwargs)


dl.get_source_loader = _sarmal

import methods.eata as E  # noqa: E402

CIKTI = os.environ["FISHER_TANI_JSON"]
kayit = {"fisher": None, "batch": []}


def yaz():
    with open(CIKTI, "w", encoding="utf-8") as f:
        json.dump(kayit, f, indent=1)


_init = E.EATA.__init__


def init(self, cfg, model, num_classes):
    _init(self, cfg, model, num_classes)
    if self.fishers:
        v = torch.cat([f[0].flatten() for f in self.fishers.values()]).float()
        kayit["fisher"] = {
            "alpha": self.fisher_alpha, "n_param": v.numel(), "toplam": v.sum().item(),
            "maks": v.max().item(), "ortalama": v.mean().item(), "medyan": v.median().item(),
            "sifir_orani": (v == 0).float().mean().item(),
        }
    else:
        kayit["fisher"] = "fishers=None (ETA yolu)"
    yaz()


E.EATA.__init__ = init

_lc = E.EATA.loss_calculation


def loss_calculation(self, x):
    outputs, loss, perform_update = _lc(self, x)
    if self.fishers is not None:
        ad_param = [(n, p) for n, p in self.model.named_parameters() if n in self.fishers]
        plist = [p for _, p in ad_param]
        ewc = sum(self.fisher_alpha * (self.fishers[n][0] * (p - self.fishers[n][1]) ** 2).sum() for n, p in ad_param)
        satir = {"i": len(kayit["batch"]), "guncelle": bool(perform_update),
                 "filtre2_kum": int(self.num_samples_update_2), "ewc": float(ewc.detach()),
                 "toplam_loss": float(loss.detach())}
        satir["entropi_loss"] = satir["toplam_loss"] - satir["ewc"]
        drift = torch.sqrt(sum(((p.detach() - self.fishers[n][1]) ** 2).sum() for n, p in ad_param))
        satir["parametre_kaymasi_l2"] = float(drift)
        if perform_update and ewc.requires_grad:
            g_ewc = torch.autograd.grad(ewc, plist, retain_graph=True, allow_unused=True)
            g_tot = torch.autograd.grad(loss, plist, retain_graph=True, allow_unused=True)
            z = lambda g, p: torch.zeros_like(p) if g is None else g.detach()
            ge = torch.cat([z(g, p).flatten() for g, p in zip(g_ewc, plist)])
            gt = torch.cat([z(g, p).flatten() for g, p in zip(g_tot, plist)])
            gh = gt - ge  # entropi payi
            satir["grad_ewc_l2"] = float(ge.norm())
            satir["grad_entropi_l2"] = float(gh.norm())
            satir["oran_l2"] = float(ge.norm() / (gh.norm() + 1e-30))
            satir["oran_elemanbazli_maks"] = float((ge.abs() / (gh.abs() + 1e-12)).max())
        kayit["batch"].append(satir)
        yaz()
    return outputs, loss, perform_update


E.EATA.loss_calculation = loss_calculation

sys.argv = ["test_time.py"] + sys.argv[1:]
runpy.run_path("test_time.py", run_name="__main__")
