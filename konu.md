# Konu Kartı — 2b.2 · Eşit Bütçede Adil Karşılaştırma: Modern TTA Yöntemlerinin Birleşik Değerlendirmesi

*Kaynak: konu-katalogu.json (yz5), oluşturulma: 2026-12-17*

| Alan | Değer |
|---|---|
| Kategori | 02b — Görü Robustluğu: Test-Zamanı Adaptasyon |
| Konu kodu / id | 2b.2 / tta-2 |
| İngilizce başlık | A Unified Fair Comparison of Test-Time Adaptation Methods under Matched Budgets |
| Zorluk | 2 · orkestra uyumu: Çok yüksek |
| Süre tahmini | 2–3 hafta (yöntem başına dakikalar; matris birkaç saat) |
| Yayın hedefi | Bildiri |

## Veri seti
- **Ad:** CIFAR-10-C / CIFAR-100-C
- **Detay:** Aynı robustness ailesi · otomatik indirme
- **URL:** https://github.com/mariodoebler/test-time-adaptation

## Rakip (otoriter yöntem / baseline)
- **Ad:** Çok yöntemli TTA kütüphanesi
- **Kod / protokol:** mariodoebler/test-time-adaptation (birden çok TTA yöntemi tek çatıda)
- **Literatürdeki sonuç (replikasyon çıpası):** Literatürdeki karşılaştırmalar çoğunlukla eşitsiz bütçeyle yapılıyor — düzeltilecek açık

## Hedef ve metrik
- **Hedef:** Aynı adaptasyon bütçesinde (aynı güncelleme sayısı, aynı batch) adil sıralama + küçük hibrit
- **Ana metrik:** Ortalama hata oranı

## Katalogdaki iyileştirme stratejisi (manipülasyon adayları — ön-kayıt için ham liste)
1. Ajan kütüphanedeki tüm yöntemleri aynı bütçeyle koşar
2. Güncelleme sayısı ve batch boyutunu sabitleyerek adil protokol kurar
3. Norm + seçici entropi hibrit varyantı önerir
4. Yöntem × bozulma grubu etkileşim analizi
5. Katkı: adil protokol tablosu + hibrit yöntem

## Donanım / sistem
- **GPU:** 8GB · Colab uygun
- **Sistem:** Ubuntu 22.04 · repo requirements.txt pinlenmeli

## Kullanıcı notları / kısıtlar (elle doldur)
- Hesaplama hedefi (yerel / ssh / colab): **B — bu makine, CPU** (i7-1165G7, 4 çekirdek/8 iş parçacığı, 31.7 GB RAM, GPU yok). Kullanıcı seçimi 2026-12-17: "Bu makine, CPU, küçültülmüş protokol". Süre ölçümü (duman/ön-uçuş) çıkarsa yöntem başına saatler imkânsızsa Colab geçişi kullanıcıya SORULUR (hedef değişirse baseline yeniden koşulur).
- Zaman bütçesi (saat) ve tur sayısı üst sınırı: **6 tur (orta zorluk) / 40 CPU-saat**; seed/örneklem sayısı **≥3 (hedef 5: farklı alt-örneklem tohumu + akış sırası)**; durma kuralı: ardışık 2 tur ΔHata < 0.5 puan → K5.
- Kapsam dışı bırakılanlar: ImageNet-C, büyük model (WRN-28-10 tam şiddet matrisi CPU için ölçüm sonrası daraltılır), eğitim/ince ayar (TTA yalnız çıkarımda); ticari API yok. Protokol küçültmeleri (şiddet 5, alt-küme) makalede açıkça beyan edilir.

