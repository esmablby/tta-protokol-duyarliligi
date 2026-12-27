"""Atıf denetimi düzeltmeleri (citation-audit.md B1, B2 ve öneriler). Tek seferlik; her değişiklik tam eşleşme ister."""
from pathlib import Path
S = Path(__file__).resolve().parents[2] / "sections"
P = [
 ("ilgili-calismalar.tex", "TTAB on algoritmayı farklı kayma türlerinde inceler", "TTAB dokuz algoritmayı farklı kayma türlerinde inceler"),
 ("ilgili-calismalar.tex", "Yu vd. on üç yöntemi tek bir çatıda, tam test kümesiyle karşılaştırır", "Yu vd. on üç yöntemi tek bir çatıda karşılaştırır"),
 ("ilgili-calismalar.tex", "ETA ile EATA'nın eşitliğinde ise EATA'nın kendi tanımının bu kurulumda doğrulanması.",
  "ETA ile EATA'nın eşitliğinde ise ETA'nın EATA'dan Fisher düzenleyicisi çıkarılmış hâli olduğu bilgisinin bu kurulumda iki yöntemin birebir aynı hata değerini vermesiyle ölçülmesidir; bu eşitliğin nedeni (düzenleyicinin gradyana katkısı) ölçülmemiştir."),
 ("tartisma.tex", "BN-1'inki 20.4--20.44\\% aralığındadır \\cite{wang_2022_cotta,marsden_2024_roid,majumdar_2026_condition}; tam akışta TENT kazancı sıfıra yakındır.",
  "BN-1'inki 20.4--20.44\\% aralığındadır \\cite{wang_2022_cotta,marsden_2024_roid}; BN-1 için 20.44 değeri Majumdar vd.'ne dayanır \\cite{majumdar_2026_condition}. Tam akışta TENT kazancı sıfıra yakındır. Koşulları her seferinde taze modelle başlatan protokollerde ise TENT hatası daha düşüktür (CoTTA'da 18.6, Majumdar vd.'nde 18.58 \\cite{wang_2022_cotta,majumdar_2026_condition}); bu, aradaki farkın protokol ayrıntısından gelebileceği okumasıyla uyumludur."),
 ("tartisma.tex", "farklı batch boyutlu bir ölçümü de içeren literatür EATA aralığına (17.9--18.5\\%) düşüyor",
  "literatür EATA aralığına (17.9--18.5\\%; üst uç, sürekli olmayan ayarda ve batch 64 ile alınmış bir değerdir) düşüyor"),
 ("tartisma.tex", "TTAB tutarsız ayarların ve hiperparametrelerin yöntem sıralamasını belirlediğini", "TTAB ayarların ve hiperparametre seçiminin yöntem sıralamasını değiştirebildiğini"),
 ("deneysel-kurulum.tex", "EATA aralığının üst ucu batch 64 ile raporlanmıştır \\cite{yu_2023_ttabench}.",
  "EATA aralığının üst ucu sürekli olmayan bir ayarda ve batch 64 ile raporlanmıştır \\cite{yu_2023_ttabench}."),
 ("giris.tex", "(\\%19.18 hata; literatürde \\%17.9--18.5 \\cite{marsden_2024_roid,yu_2023_ttabench})",
  "(\\%19.18 hata; literatürde \\%17.9--18.5, üst uç sürekli olmayan ayarda ve batch 64 ile \\cite{marsden_2024_roid,yu_2023_ttabench})"),
]
for f, a, b in P:
    t = (S / f).read_text(encoding="utf-8")
    n = t.count(a)
    if n != 1:
        print("EŞLEŞME", n, f, a[:60]); continue
    (S / f).write_text(t.replace(a, b), encoding="utf-8")
    print("tamam", f)
