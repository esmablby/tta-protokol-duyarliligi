# K5 Karar — Konu 2b.2 (2026-12-27)

**Seçilen çıkış: B — GEÇEMEDİ, ANLAŞILDI (analiz makalesi).** Kullanıcı onayı: 2026-12-26 ("tamam B ile devam et"). Karar yetkisi kullanıcıda; B tahlil önerimdi ve kullanıcı onayladı.

## Tez
"Test-time adaptation kazancı değerlendirme protokolüne bağlıdır: bozulma başına örnek sayısı (akış uzunluğu) arttıkça entropi-tabanlı yöntemlerin BN-1'e göre kazancı artar; alt-örneklenmiş değerlendirmenin kazancı n ile değişir; yöntem sıralaması/literatür tekrarı yanlış okunabilir (tam akışla ilişki ölçülmedi)."

## Kanıt (CIFAR-10-C, WRN-28-10, sürekli akış, şiddet 5, batch 200)
| Bölge | n/bozulma | TENT G | ETA G |
|---|---|---|---|
| Doğrulama (4 ek bozulma, 3 seed, eşleşt.) | 1000 | +0.28 | +0.26 |
| | 3000 | +0.76 | +0.92 |
| | 6000 | +1.25 | +1.43 |
| Test (15 bozulma) | 1000 (K3, eşleşmemiş) | +0.69 | +1.17 |
| | 3000 (3 seed, eşleşt.) | +1.88 (p=0.040) | +2.61 (p=0.003) |
Diğer bulgular: ETA = EATA bire bir (H01; aynı hata; nedeni H09 ile ölçüldü: Fisher cezası gradyanı/entropi gradyanı L2 oranı ≤5.5e-7, tek seed tanı, n=1000; süre −%32); SAR repo varsayılan reset 0.2'de BN-1'e indirgenir (H05; her batch reset); EMA-BN akış uzunluğuna çok duyarlı ve test'te BN-1'den −8.46 kötü (H02/H02c/H08); TENT'e 2 adım koymak kazandırmaz (H06); ETA−TENT farkı test'te anlamlı değil (p=0.115). Kazancın çoğu BN istatistiklerinden gelir (Source→BN-1 −23.2; BN-1→ETA −2.6). K3 EATA sarısı alt-örneklemeyle uyumlu (ETA@n=3000 17.94, lit. 17.9–18.5).

## Neden "A" değil
Hiçbir manipülasyon BN-1 ebeveynine karşı >0.5 puan kazandırıp rakibi (EATA/SAR) geçmedi; hibrit ≈ EATA/SAR çıktı. Durma kuralı (2 ardışık tur ΔError<0.5) sağlandı. Yöntem iddiası yok.

## Beyan edilecek sınırlılıklar (makalede zorunlu)
1. CPU-only; TENT/ETA/EMA alt-örnekli (n=1000/3000/6000), tam akış (n=10000) yalnız Source/BN-1 (K3). Tam akışa ekstrapolasyon YOK; "doyma" gözlenmedi ama test edilmedi.
2. Test akışı bir kez açıldı (K3 baseline replikasyonu hariç); arama yapılmadı. H08 koşumlarında ayar değişmedi.
3. SAR ve EATA test akışında yeniden koşulmadı (SAR=BN-1 H05, EATA=ETA H01 doğrulama kanıtı).
4. SAR'ın varsayılan reset eşiği ayarlanmadı (rakip ayarı / "rival tuning" açık).
5. K3 EATA SARI replikasyon; K3'te Source/BN-1 tek seed (deterministik çıpa).
6. Seçim bölgesi: doğrulama = 4 ek CIFAR-10-C bozulması (test akışında olmayan); test = 15 bozulma. Seed=3.
7. `use_clip` çalışma-zamanı kaydırması (`tta_baslat.py`), rakip koduna dokunulmadı; OneDrive konumu; bazı koşumlar ≈2x yavaşladı (sonuçlar etkilenmedi).
8. Tek veri seti, tek mimari (WRN-28-10), tek şiddet.

## Başarısız / öldürülen kartlar (makalede "Başarısız denemelerin analizi")
H03 (premise yanlış: EATA her batch güncelliyor, çalıştırılmadı), H05 (SAR=BN-1), H06 (TENT 2 adım, kazanç yok), H02 (EMA beklentisi yanlış → H02b/H02c düzeltmesi).

## Sonraki adım
K6: makale workspace açıldı → `/makale-uret` Faz 1. Yazar bloğu yer tutucu (ikinci yazar/danışman bilgisi kullanıcıdan sonra). Dergi seçimi makale bittikten sonra (kullanıcı kararı 2026-12-23).