"""Hakem turu 1 düzeltmeleri (notes/review.md B2,B3,B6,B7,Ö1-Ö14,K*). Tek seferlik; her değişiklik tam eşleşme ister."""
from pathlib import Path
S = Path(__file__).resolve().parents[2] / "sections"
bad = []

def sub(f, a, b):
    p = S / f
    t = p.read_text(encoding="utf-8")
    n = t.count(a)
    if n != 1:
        bad.append((f, n, a[:70]))
        return
    p.write_text(t.replace(a, b), encoding="utf-8")

def subs(f, a, b):          # tüm geçişler
    p = S / f
    t = p.read_text(encoding="utf-8")
    if a not in t:
        bad.append((f, 0, a[:70]))
        return
    p.write_text(t.replace(a, b), encoding="utf-8")

def line(f, prefix, new):    # prefix ile başlayan tek satırı değiştirir; new=None satırı siler
    p = S / f
    L = p.read_text(encoding="utf-8").split("\n")
    idx = [i for i, x in enumerate(L) if x.startswith(prefix)]
    if len(idx) != 1:
        bad.append((f, len(idx), prefix[:70]))
        return
    if new is None:
        del L[idx[0]]
    else:
        L[idx[0]] = new
    p.write_text("\n".join(L), encoding="utf-8")

# ============================================================ giris.tex
sub("giris.tex", r"toplu normalleştirme (batch normalization, BN)", r"batch normalizasyonu (batch normalization, BN)")
sub("giris.tex", r"Test-zamanı uyarlama (test-time adaptation, TTA)", r"Test anında uyarlama (test-time adaptation, TTA)")
sub("giris.tex",
    r"Akış uzunluğu ekseninde bilinen bulgu ise ters yöndedir: çok uzun akışlarda yöntemlerin çoğu çöker ve uyarlanmamış modelin de gerisine düşer \cite{press_2023_rdumb,hoang_2024_petta}.",
    r"Akış uzunluğuna en yakın bulgular iki yönden gelir: EATA'nın kendi deneylerinde, tek bir ImageNet-C bozulmasında test örneği sayısı azaldıkça kazanç küçülür \cite{niu_2022_eata}; çok uzun akışlarda ise yöntemlerin çoğu çöker ve uyarlanmamış modelin de gerisine düşer \cite{press_2023_rdumb,hoang_2024_petta}.")
sub("giris.tex",
    r"Bulabildiğimiz kadarıyla, aynı veri ve modelde bozulma başına akış uzunluğunu ön-kayıtlı biçimde süpürerek BN-1'e göre kazancın nasıl değiştiğini ölçen, dolayısıyla alt-örneklemeli değerlendirmenin kazancı hafife alıp almadığını sınayan bir çalışma yoktur.",
    r"Bulabildiğimiz kadarıyla, sürekli protokolde bozulma başına akış uzunluğunu ön-kayıtlı biçimde süpürerek BN-1'e göre eşleştirilmiş kazancın eğrisini veren bir çalışma yoktur.")
line("giris.tex", "Uzun akıştaki çökme bulgusu",
     r"Uzun akıştaki çökme bulgusu bizimkiyle çelişmek zorunda değildir: RDumb ve PeTTA'nın akışları, incelediğimiz bozulma başına 1000--6000 görüntülük aralıktan çok daha uzundur. Öte yandan aynı benchmark'ın tam akışında sürekli TENT'in sonraki bozulmalarda BN-1'in gerisine düştüğü de bildirilmiştir \cite{wang_2022_cotta}. Biz bu aralıkta kazancın arttığını görüyoruz; tam akışı ve çökme rejimini sınamadık, ilişkinin tekdüze olmayabileceği Bölüm~\ref{sec:tartisma}'da tartışılır. % ev: LIT-TENT, TEST-TENT")
sub("giris.tex", r"15 bozulmalık test akışı ise ayarlar dondurulduktan sonra bir kez açılır.",
    r"15 bozulmalık test akışı ise, replikasyon dışında, yalnız ayarlar dondurulduktan sonra açılır.")
sub("giris.tex", r"seed seed eşleştirilerek", r"seed bazında eşleştirilerek")
sub("giris.tex",
    r"Replikasyon aşamasında (Bölüm~\ref{sec:kurulum}) $n{=}1000$ ile alınan test noktaları (TENT $+0.69$, EATA $+1.17$) bu noktaların altında kalır ve aynı yönü işaret eder; ancak BN-1 referansı tam akışta tek seed'le ölçüldüğünden eşleşmemiştir.",
    r"Replikasyon aşamasındaki (Bölüm~\ref{sec:kurulum}) $n{=}1000$ test noktaları (TENT $+0.69$, EATA $+1.17$) yalnız bağlam sağlar: BN-1 referansları tam akışta tek seed'le ölçüldüğünden eşleşmemiştir ve eğrinin kanıtı olarak kullanılmaz.")
sub("giris.tex",
    r"TENT için $+1.88$ puan ($p{=}0.040$), ETA için $+2.61$ puandır ($p{=}0.003$); bu değerler üç seed'li eşleştirilmiş $t$-testinden gelir, çoklu karşılaştırma düzeltmesi içermez ve keşifsel okunmalıdır.",
    r"TENT için $+1.88$ puan (\%95 GA $+0.21$ ile $+3.54$), ETA için $+2.61$ puandır ($+1.96$ ile $+3.26$); bu aralıklar üç seed'li eşleştirilmiş $t$-testinden gelir ve keşifsel okunmalıdır. Dört karşılaştırmalı Holm düzeltmesi TENT'in $p$ değerini $0.040$'tan yaklaşık $0.08$'e çıkarır.")
sub("giris.tex", r"ve bir kez açılan bir test akışıyla çalışan, CPU'da yinelenebilir bir değerlendirme protokolü uyguluyoruz",
    r"ve ayarlar dondurulduktan sonra açılan bir test akışıyla çalışan, yinelenebilir olacak biçimde belgelenmiş bir CPU değerlendirme protokolü uyguluyoruz")
line("giris.tex", r"  \item Bu duyarlılığın", None)
line("giris.tex", r"  \item Üç sınırlı bulguyu",
     r"  \item Yöntem düzeyinde üç gözlem bildiriyoruz: SAR varsayılan eşikte her batch'te sıfırlandığı için BN-1'in sonucunu yineler; EMA-BN testte BN-1'den 8.46 puan kötüdür; ETA ile EATA doğrulamada aynı hatayı verir, ancak bu eşitliğin nedeni ölçülmemiştir. % ev: G-val-SAR-n1000, SAR-reset-s1, G-test-EMA-BN-n3000, G-val-ETA-EATA-n1000")

# ============================================================ sonuc.tex
sub("sonuc.tex",
    r"Aynı yön, bir kez açılan test akışında da görüldü: $n{=}3000$'de ETA'nın hatası \%17.94'e indi ve literatürdeki EATA aralığına girdi. Bu sonuç, $n{=}1000$ ile yapılan replikasyondaki EATA sapmasının kısa akıştan kaynaklanmış olabileceğini düşündürür; ancak bu bağlantı ayrıca sınanmadı.",
    r"Test akışında $n{=}3000$ kazancı (TENT $+1.88$, ETA $+2.61$) replikasyondaki eşleşmemiş $n{=}1000$ değerlerinin ($+0.69$, $+1.17$) üstündedir; ETA'nın \%17.94'lük hatası literatürdeki EATA aralığına girer. Replikasyondaki EATA sapmasının kısa akıştan kaynaklanmış olabileceği düşünülebilir; bu bağlantı sınanmadı.")
sub("sonuc.tex", r"ETA ile EATA doğrulamada aynı hatayı verdi,", r"ETA ile EATA doğrulamada aynı hatayı verdi (nedeni ölçülmedi),")
line("sonuc.tex", r"İlk adım, TENT ve ETA'yı tam akışta",
     r"İlk adım, TENT ve ETA'yı doğrulama bölgesinde tam akışta ($n{=}10000$) koşmaktır; bu, kazancın $n$ ile tekdüze artıp artmadığını ve literatürdeki tam akış TENT değerleriyle gerilimin (Bölüm~\ref{sec:tartisma}) kaynağını doğrudan sınar. Sonra toplam akış uzunluğunu bozulma başına uzunluktan ayıran tasarımlar (bozulma sırası permütasyonu, tekrarlı akış), bozulma değişiminden sonra batch başına hata profili ve çökme rejimiyle \cite{press_2023_rdumb} aynı eksende ölçüm gelir. ETA ile EATA eşitliğinin nedenini Fisher cezasının gradyan katkısını ölçerek açıklamak, analizi başka veri setlerine ve mimarilere taşımak ve SAR'ın sıfırlama eşiğini doğrulama bölgesinde ayarlamak da açık işlerdir.")

# ============================================================ tartisma.tex
sub("tartisma.tex", r"çıkarım açıktır", r"çıkarım şudur")
sub("tartisma.tex",
    r"Küçük farklara dayanan tek-$n$ sıralamaları kırılgandır. ETA$-$TENT farkı doğrulamada $n{=}3000$'de +0.16 puan ($p=0.040$) iken $n{=}6000$'de seed'ler arasında işaret değiştirdi ($p=0.43$) ve testte anlamlı değildi ($p=0.115$; Tablo~\ref{tab:egri}).",
    r"Küçük farklara dayanan tek-$n$ sıralamaları kırılgandır: ETA$-$TENT farkı doğrulamada $n{=}1000$'de $-0.03$, $n{=}3000$'de $+0.16$ ($p=0.040$) ve $n{=}6000$'de $+0.18$ puandır ($p=0.43$; bir seed'de negatif), yani küçük $n$'de sıra tersine döner; testte fark anlamlı değildir ($p=0.115$; Tablo~\ref{tab:egri}).")
sub("tartisma.tex", r"bu profil kaydedilmedi.",
    r"bu profil kaydedilmedi. Sabit uzunlukta bir geçiş payı $G(n)=G_\infty-a/n$ biçiminde bir eğri verir; $n{=}1000$ ve $3000$ noktalarına uydurulan bu model $n{=}6000$ için TENT'te yaklaşık $+0.88$, ETA'da $+1.09$ öngörür, gözlenenler ise $+1.25$ ve $+1.43$'tür. Üç noktaya dayanan bu hesap kanıt değil göstergedir; geçiş payı tek başına yeterli olmayabilir. % ev: MODEL-sabit-gecis-TENT-n6000, MODEL-sabit-gecis-ETA-n6000")
sub("tartisma.tex", r"Bizim testimizde ise $n{=}3000$'de TENT 18.67\% hata verdi.",
    r"Bizim testimizde ise $n{=}3000$'de TENT 18.67\% hata verdi; bu, sıfırlamalı protokolün değerine (18.6) neredeyse eşittir ve $n{=}3000$'de birikimin henüz baskın olmadığını düşündürür. Aynı kıyasın tam akışında sürekli TENT'in sonraki bozulmalarda BN-1'in gerisine düştüğü de bildirilmiştir \cite{wang_2022_cotta}; bizde TENT'in BN-1'den kötü olduğu tek bozulma \texttt{brightness}'tır (Tablo~\ref{tab:bozulma}). Ayrıca $n$, bozulma başına uzunluğu (geçiş payının amortismanı, kazancı artırır) ve toplam akış uzunluğunu (birikim, kazancı azaltabilir) birlikte değiştirir; dört bozulmalık doğrulama bölgesi ikinci etkiyi sınayamaz.")
sub("tartisma.tex", r"Bu, K3'te $n{=}1000$ ile ölçülen", r"Bu, replikasyonda $n{=}1000$ ile ölçülen")
line("tartisma.tex", r"İki eşitlik bulgusu bu protokole özgüdür.",
     r"İki eşitlik gözlemi bu protokole özgüdür. ETA ile EATA doğrulamada ($n{=}1000$) her seed ve bozulmada aynı hatayı verdi; ETA bunu EATA'nın süresinin yaklaşık 0.68 katında yapıyor. Kodda Fisher cezası kayba eklenir (\texttt{FISHER\_ALPHA}$=1.0$), ancak cezanın gradyana katkısını ölçmedik; bu yüzden eşitlik Fisher teriminin etkisiz olduğunu değil, bu kısa akışta hata üzerindeki etkisinin ölçüm çözünürlüğünün altında kaldığını gösterir. EATA'nın kendi CIFAR-10-C tablosunda (ResNet-26, batch 64) iki sürüm 0.3 puan ayrışır \cite{niu_2022_eata}. Ceza parametrelerin kaynaktan uzaklaşmasıyla büyüdüğünden eşitlik uzun akışta bozulabilir. SAR ise varsayılan 0.2 eşiğinde her batch'ten sonra sıfırlanıyor; geriye BN-1'in davranışı kalıyor ve aynı hata BN-1'in yaklaşık 3 katı sürede elde ediliyor. Kütüphanenin kıyas tablosunda ve ROID Tablo 1'de de SAR ile BN-1 aynı değeri alır \cite{dobler_2025_repo,marsden_2024_roid}. Bu sonuç SAR'ın bu protokoldeki varsayılan yapılandırmasına aittir; ayarlanmış bir eşikle davranışı sınanmadı.")
sub("tartisma.tex", r"Özgünlük riski açıktır:",
    r"EATA'nın kendi deneyleri de test örneği sayısını tek bir ImageNet-C bozulmasında değiştirip aynı yönde bir etki bildirir \cite{niu_2022_eata}. Özgünlük riski açıktır:")
sub("tartisma.tex", r"tam akışa ekstrapolasyon yapmıyoruz.",
    r"tam akışa ekstrapolasyon yapmıyoruz. Tam akış doğrulama bölgesinde bile koşulmadı. Kazanç eğrisi kütüphane varsayılanlarına (öğrenme oranı $10^{-3}$, $B{=}200$) koşulludur; öğrenme oranı ve batch boyutunun $n$ ile etkileşimi ve bozulma sırası sınanmadı.")
sub("tartisma.tex",
    r"Test akışı H08'de bir kez açıldı; ondan önce yalnız K3 replikasyonu bu akışta, seçim öncesinde koştu (Bölüm~\ref{sec:dogrulama}). K3'te EATA literatür bandının dışında, sarı bölgede kaldı ve bu bilinerek ilerlendi. Source ile BN-1 orada tek deterministik seed'le koşulduğundan K3 noktası ile H08 arasındaki karşılaştırma eşleşmemiştir.",
    r"Test akışı iki kez kullanıldı: seçimlerden önce replikasyon için ($n{=}1000$) ve ayarlar dondurulduktan sonra H08'de ($n{=}3000$; Bölüm~\ref{sec:dogrulama}). Hiçbir ayar bu kullanımlardan seçilmedi, ancak replikasyondaki EATA sapması akış uzunluğu sorusunu (H04) doğurdu ve replikasyon kazançları H08'in ön-kayıtlı karşılaştırma noktası oldu. H00 kartında planlanan, test akışında $n{=}1000$ ile eşleştirilmiş Source/BN-1 kontrolü koşulmadı. Replikasyonda EATA literatür bandının dışında, sarı bölgede kaldı ve bu bilinerek ilerlendi. Source ve BN-1 orada tek seed'le koşuldu; seed tam akışta da sırayı ve batch bileşimini değiştirdiğinden bu değerler tek ölçümdür ve replikasyon kazançları eşleşmemiş bağlam olarak okunmalıdır.")
sub("tartisma.tex", r"$p$-değerleri keşifseldir.",
    r"$p$-değerleri keşifseldir; Holm düzeltmesi sonrası TENT'in test $p$ değeri yaklaşık $0.08$, ETA'nınki yaklaşık $0.01$ olur ve güven aralıkları $p$ değerlerinden daha bilgilendiricidir.")
sub("tartisma.tex", r"TENT'i tam akışta koşmadığımız için bu iki okumayı ayıramıyoruz.", r"TENT'i tam akışta koşmadığımız için bu okumaları ayıramıyoruz.")

# ============================================================ bulgular.tex
sub("bulgular.tex", r"bu iki özdeşliğin nedeni Bölüm~\ref{sec:basarisiz} içinde açıklanmıştır.", r"bu iki özdeşlik Bölüm~\ref{sec:basarisiz} içinde ele alınır.")
sub("bulgular.tex", r"Artış ortalamaya özgü değildir: iki yöntemde de her seed'in kazancı her $n$ adımında büyür.",
    r"Üç seed farklı $n$'lerde farklı alt-örnekler çektiğinden bunlar eşleştirilmiş yörüngeler değil, bağımsız tekrarlardır; ortalama yine de $n$ ile artar. Dokuz seed düzeyi noktaya uydurulan $G\sim\ln n$ eğimi TENT'te $0.53$ (\%95 GA $0.44$--$0.62$), ETA'da $0.65$ puandır ($0.50$--$0.80$). % ev: TREND-val-TENT, TREND-val-ETA")
sub("bulgular.tex", r"Şekil~\ref{fig:hero} bu yüzden onları boş simgeyle gösterir.",
    r"Şekil~\ref{fig:hero} bu yüzden onları boş simgeyle gösterir; bu noktalar eğrinin kanıtı değil bağlamdır. Tam akış literatürüyle gerilim Bölüm~\ref{sec:tartisma}'da ele alınır.")
sub("bulgular.tex", r"ETA$-$TENT farkı doğrulamada $n{=}3000$'de $+0.16$", r"ETA$-$TENT farkı doğrulamada $n{=}1000$'de $-0.03$, $n{=}3000$'de $+0.16$")
sub("bulgular.tex", r"Tablo~\ref{tab:test} test akışının tek açılışını özetler.", r"Tablo~\ref{tab:test} test akışının, ayarlar dondurulduktan sonraki açılışını özetler.")
sub("bulgular.tex", r"Bu protokolde en büyük test kazancı (ETA), BN-1'in 1.84 katı süreyle elde edilir.",
    r"Ortalama test kazancı en yüksek olan ETA (TENT'ten farkı anlamlı değil), BN-1'in yaklaşık 1.8 katı süreyle elde edilir.")
sub("bulgular.tex", r"Oranlar CPU'da ölçülmüştür ve GPU'da farklı olabilir.",
    r"Oranlar, zaman zaman yavaşlayan bir dizüstü CPU'sunda seed medyanı olarak ölçüldü ve GPU'da farklı olabilir; asıl maliyet karşılaştırması Tablo~\ref{tab:yontemler}'deki geçiş sayılarıdır.")
sub("bulgular.tex", r"SAR BN-1'in 3.01 katı, TENT-2adım TENT'in 1.63 katı sürer.", r"SAR BN-1'in yaklaşık 3.0 katı, TENT-2adım TENT'in yaklaşık 1.6 katı sürer.")
line("bulgular.tex", r"\subsection{Literatürle gerilim}", None)
line("bulgular.tex", r"TENT'in sürekli tam akış hatası literatürde", None)

# ============================================================ ilgili-calismalar.tex
sub("ilgili-calismalar.tex", r"\subsection{Test-zamanı uyarlama yöntemleri}", r"\subsection{Test anında uyarlama yöntemleri}")
sub("ilgili-calismalar.tex", r"Tam test-zamanı uyarlamanın temel örneği TENT", r"Test anında uyarlamanın temel örneği TENT")
sub("ilgili-calismalar.tex",
    r"Fisher teriminin hedefi kayma altındaki doğruluk değil unutma olduğundan, ETA ile EATA'nın kayma altında aynı hatayı vermesi bu tanımla uyumlu bir ölçümdür. ",
    r"EATA'nın kendi CIFAR-10-C tablosunda (ResNet-26, batch 64) iki sürüm 0.3 puan ayrışır \cite{niu_2022_eata}. ")
sub("ilgili-calismalar.tex", r"yukarıdaki EMA tabanlı yöntemlerin ölçmediği bir özelliği", r"yukarıdaki EMA tabanlı yöntemlerin, bulabildiğimiz kadarıyla, ölçmediği bir özelliği")
line("ilgili-calismalar.tex", r"Protokolün TTA sonuçlarını değiştirdiği mesajı",
     r"Protokolün TTA sonuçlarını değiştirdiği mesajı tek başına yeni değildir; TTAB, Alfarra vd., Tempora ve Cygert vd. bunu ayar, hesap süresi ve hiperparametre seçimi eksenlerinde göstermiştir, EATA'nın kendi deneyleri ise test örneği sayısını tek bir ImageNet-C bozulmasında değiştirir \cite{niu_2022_eata}. Katkımız başka bir eksendedir: sürekli protokolde aynı veri ve modelde bozulma başına akış uzunluğunu ön-kayıtlı biçimde süpürüp BN-1'e göre eşleştirilmiş kazancın eğrisini çıkarıyoruz. İncelenen aralıkta (bozulma başına 1000--6000 görüntü) kazanç $n$ ile artar; bu, kısa alt-örneklemle ölçülen kazancın daha uzun bir alt-örneklemle ölçülenden küçük kalacağı anlamına gelir, tam akış kazancı hakkında ise yön belirtmez. Özgünlük açısından en büyük risk Majumdar ve Saha'nın çalışmasıdır: kurulum aynıdır, fark akış uzunluğu süpürmesinde ve SAR, ETA ile EMA-BN'i kapsamamızdadır. SAR indirgemesinde katkımız gözlemin kendisi değil nedeninin ölçülmesidir. ETA ile EATA eşitliği ise gözlemdir; nedeni, yani Fisher düzenleyicisinin gradyana katkısı, ölçülmemiştir. Uzun akıştaki çökme rejimiyle ilişkimiz Bölüm~\ref{sec:tartisma}'da tartışılır.")

# ============================================================ yontem.tex
sub("yontem.tex", r"Tohum $s$, rakip deponun", r"Seed $s$, rakip deponun")
sub("yontem.tex", r"üssel hareketli ortalamasını (exponential moving average, EMA)", r"üstel hareketli ortalamasını (EMA)")
sub("yontem.tex", r"İlki, hipotez kartlarından önceki replikasyon aşamasıdır (bundan sonra K3):", r"İlki, hipotez kartlarından önceki replikasyon aşamasıdır:")
sub("yontem.tex",
    r"Source ve BN-1 tam akışta tek deterministik seed ile, TENT ve EATA ise $n{=}1000$ ile koşularak kurulumun literatürle uyumu sınandı (Tablo~\ref{tab:replikasyon}); bu koşumlardan hiçbir seçim yapılmadı.",
    r"Source ve BN-1 tam akışta tek seed ile (seed tam akışta da sırayı ve batch bileşimini değiştirir; BN-1 için etkisinin küçük olması beklenir, ölçülmedi), TENT ve EATA ise $n{=}1000$ ile koşularak kurulumun literatürle uyumu sınandı (Tablo~\ref{tab:replikasyon}); bu koşumlardan hiçbir ayar seçilmedi. Ancak EATA'nın bu aşamadaki sarı sonucu akış uzunluğu sorusunu (H04) doğurdu ve replikasyon kazançları H08'in ön-kayıtlı karşılaştırma noktası oldu. H00 kartında planlanan, test akışında $n{=}1000$ ile eşleştirilmiş Source/BN-1 kontrolü koşulmadı.")
sub("yontem.tex", r"İkincisi H08 kartıyla yapılan tek açılıştır:", r"İkincisi, ayarlar dondurulduktan sonra H08 kartıyla yapılan açılıştır:")
sub("yontem.tex", r"bit düzeyinde aynı hatayı vermesi, eşleşen koşumların aynı görüntüleri aynı sırayla gördüğünü de doğrular.",
    r"her bozulmada aynı hata yüzdesini vermesi, eşleşen koşumların aynı görüntüleri aynı sırayla gördüğüyle de uyumludur.")
sub("yontem.tex", r"serbestlik derecesi $S-1=2$.", r"serbestlik derecesi $S-1=2$; tablolarda $t_{0.975,2}=4.30$ ile \%95 güven aralığı da verilir.")
sub("yontem.tex", r"Çoklu karşılaştırma düzeltmesi yapılmadı; $p$-değerleri keşifseldir,",
    r"Çoklu karşılaştırma düzeltmesi birincil analize konmadı; raporlanan $p$-değerleri düzeltmesizdir ve keşifseldir (Holm düzeltmesi Bölüm~\ref{sec:sinirlilik}'te verilir),")
sub("yontem.tex", r"kazancının K3'teki eşleşmemiş $n{=}1000$ kazancını aşıp aşmadığıdır.",
    r"kazancının replikasyondaki eşleşmemiş $n{=}1000$ kazancını aşıp aşmadığıdır; ikincisi zayıf bir çıpadır, çünkü o BN-1 tek seed'dir.")

# ============================================================ deneysel-kurulum.tex
sub("deneysel-kurulum.tex", r"tek deterministik seed'le kullanıldı.", r"tek seed'le kullanıldı (seed tam akışta da sırayı ve batch bileşimini değiştirir).")
sub("deneysel-kurulum.tex",
    r"Tablo~\ref{tab:replikasyon}, deterministik çıpaların tuttuğunu gösterir: tam akışta Source 43.51 ve BN-1 20.35, literatür aralıklarının $\pm0.10$ toleransı içindedir \cite{wang_2022_cotta,marsden_2024_roid}.",
    r"Tablo~\ref{tab:replikasyon}'e göre tam akışta Source 43.51 ve BN-1 20.35, literatür değerlerinin (Source 43.5, BN-1 20.4--20.44) $\pm0.10$ toleransı içindedir \cite{wang_2022_cotta,marsden_2024_roid,yu_2023_ttabench,majumdar_2026_condition}.")
sub("deneysel-kurulum.tex", r"SARI işaretlenmiş ve kullanıcı onayıyla kabul edilmiştir.", r"sarı olarak işaretlenmiş ve bilinerek kabul edilmiştir.")

# ============================================================ basarisiz-denemeler.tex
subs("basarisiz-denemeler.tex", r"üssel", r"üstel")
sub("basarisiz-denemeler.tex", r"Mekanizmanın ölçülmediği yerlerde açıklama olası olarak işaretlenmiştir.",
    r"""Mekanizmanın ölçülmediği yerlerde açıklama olası olarak işaretlenmiştir. Tablo~\ref{tab:basarisiz} kartları ön-kayıtlı beklenti ve ölçümle özetler.

\begin{table}[!htbp]
\caption{Tahmini tutmayan ya da kapatılan kartlar: ön-kayıtlı beklenti, doğrulamadaki ölçüm $\Delta$ (puan) ve karar.}\label{tab:basarisiz}
\footnotesize
\begin{tabularx}{\textwidth}{llXXX}
\toprule
Kart & Değişen tek şey & Ön-kayıtlı beklenti & Ölçülen & Karar \\
\midrule
H01 & EATA$\to$ETA (Fisher ağırlığı 0) & ETA, EATA'dan 0--0.4 kötü; süre \%10--15 kısa & $\Delta{=}0.00$; süre \%32 kısa & tutuldu; neden ölçülmedi \\
H02/H02b & BN-1$\to$EMA-BN, $n{=}1000$ & $0$ ile $+0.6$ iyi (H02); 1--6 kötü (H02b) & $-22.41$ & yön doğru, büyüklük yanlış \\
H02c & EMA-BN, $n{=}3000$ & $-16$ ile $-8$; en az \%30 küçülme & $-16.11$ (\%28 küçülme) & kısmen kaçırıldı \\
H03 & güncelleme sayısını eşleme & TENT'ten 0.2--0.6 iyi & koşulmadı & ön-koşul yanlış; kapatıldı \\
H04 & $n$: 1000$\to$3000 & TENT $[-0.5,+0.3]$, ETA $[-0.1,+0.6]$ & TENT $+0.76$, ETA $+0.93$ & iki tahmin tutmadı \\
H05 & TENT$\to$SAR & BN-1'e $\pm0.3$; süre TENT'in 2.0--2.4 katı & $0.00$; süre 1.7 kat & BN-1'e indirgendi; öldürüldü \\
H06 & TENT, batch başına 2 adım & $[-0.3,+0.5]$; süre 1.7--2.1 kat & $-0.04$; süre 1.6 kat & kazanç yok; öldürüldü \\
\bottomrule
\end{tabularx}
\end{table}
% ev: ONKAYIT-H01-ETA-EATA-fark, G-val-ETA-EATA-n1000, G-val-EMA-BN-n1000, G-val-EMA-BN-n3000, ONKAYIT-H04-TENT-G3000-aralik, G-val-TENT-n3000, G-val-ETA-n3000, G-val-SAR-n1000""")
sub("basarisiz-denemeler.tex", r"Süresi ise BN-1'in 3.01 katıdır.", r"Süresi BN-1'in yaklaşık 3.0, TENT'in yaklaşık 1.7 katıdır (ön-kayıtlı tahmin 2.0--2.4 katıydı; süre tahmini tutmadı).")
sub("basarisiz-denemeler.tex",
    r"Kütüphanenin kendi kıyas tablosunda da SAR ile BN-1 aynı hatayı (20.4) verir \cite{dobler_2025_repo}. Bu, aynı mekanizmanın orada da işlediğiyle uyumludur.",
    r"Kütüphanenin kıyas tablosunda da SAR ile BN-1 aynı hatayı (20.4) verir \cite{dobler_2025_repo}; bu, aynı mekanizmanın orada da işlediğiyle uyumludur. Varsayılan 0.2 eşiği ImageNet ölçeğindedir (en büyük entropi $\ln 1000\approx6.91$); CIFAR-10'da üst sınır $\ln 10\approx2.30$ olduğundan ölçeklenmemiş bir eşiğin altında kalınması olasıdır, ancak bu ölçülmedi.")
sub("basarisiz-denemeler.tex", r"Makalede ``bu protokolde ve varsayılan 0.2 eşiğinde BN-1'e indirgenir'' biçiminde raporlanır.",
    r"Makalede ``bu protokolde ve varsayılan 0.2 eşiğinde BN-1'e indirgenir'' biçiminde raporlanır; sonuç SAR'ın varsayılan yapılandırmasına aittir.")
sub("basarisiz-denemeler.tex", r"Süre ise TENT'in 1.63 katına çıkmıştır.", r"Süre ise TENT'in yaklaşık 1.6 katına çıkmıştır (ön-kayıtlı tahmin 1.7--2.1 katıydı).")
sub("basarisiz-denemeler.tex", r"Süre farkı, Fisher kurulumunun EATA'da çalıştığını, ETA'da atlandığını gösterir; yani ayar koda ulaşmaktadır.",
    r"Süre farkı, Fisher kurulumunun EATA'da çalıştığını, ETA'da atlandığını gösterir. Kodda ceza kayba eklenir ve CIFAR-10-C yapılandırmasında ağırlığı 1.0'dır; ilk adımda $\theta=\theta_0$ olduğundan cezanın gradyanı sıfırdır.")

# ============================================================ deney-kaydi.tex
sub("deney-kaydi.tex", r"test akışının tek açılışı, $n{=}3000$", r"ayarlar dondurulduktan sonra test akışının açılışı, $n{=}3000$")
sub("deney-kaydi.tex", r"kullanıcı isteğiyle durdurulmuştur", r"yazarların isteğiyle durdurulmuştur")
sub("deney-kaydi.tex", r"her biri 1.1 CPU-saati aşmaz", r"her biri yaklaşık 1.1 CPU-saat ya da daha azdır")
sub("deney-kaydi.tex", r"Yetim koşumlar süre kaydı taşımadığı için tabloda yer almaz.",
    r"""Yetim koşumlar süre kaydı taşımadığı için tabloda yer almaz.

\subsection{Tahmin karnesi}
Ön-kayıtlı beklentilerin sonuçları şöyledir. H07'de TENT ($+1.25$; beklenti $[+0.7,+1.4]$) ve ETA ($+1.43$; $[+1.0,+1.8]$) aralıkların içinde kaldı. H08'de BN-1 hatası (20.55; $[19.5,21.5]$), TENT kazancı ($+1.88$; $[+0.8,+2.0]$) ve EMA-BN'nin BN-1'den 8.46 puan kötü olması (beklenti: 8--20 puan) tuttu; ETA kazancı ($+2.61$) beklenen üst sınırı ($+2.5$) küçük bir farkla aştı ve $+3.5$'lik şüphe eşiğinin altında kaldı. H04'te iki kazanç tahmini de ıskalandı, yalnız ETA'nın TENT'ten en az 0.1 puan iyi olacağı öngörüsü tuttu. H02, H02c, H05 ve H06'da yön ya da büyüklük kısmen tutmadı, H05 ve H06'da süre tahminleri de tutmadı; ayrıntıları Tablo~\ref{tab:basarisiz} içindedir. Kartlar sonuçtan sonra düzeltilmedi, kaçırılan tahminler olduğu gibi raporlandı. % ev: ONKAYIT-H07-ETA-G6000, ONKAYIT-H07-TENT-G6000, ONKAYIT-H08-BN1-hata, ONKAYIT-H08-TENT-G3000, ONKAYIT-H08-ETA-G3000, ONKAYIT-H08-EMA-fark, ONKAYIT-H08-kirmizi-bayrak""")

print("EŞLEŞMEYEN:", len(bad))
for b in bad:
    print(b)
