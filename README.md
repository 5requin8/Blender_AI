# 3D AI STUDIO

Blender 5.3 için geliştirilen, Google Gemini destekli doğal dil komut eklentisi.

## 1.29.0 – Test ve Doğrulama Raporu

- **Blender:** 5.3
- **İşletim sistemi:** Windows 11
- **Yapay zekâ:** Google Gemini
- **Test yöntemi:** Gemini komut yorumlama (Interpret with Gemini) ve desteklenen komutların sahnede uygulanması (Execute AI Interpretation).
- **Rapor kaynağı:** Blender ortamında gerçekleştirilen testler ve bildirilen sonuçlar.

### A. Nesne oluşturma

- **Küp oluşturma:** “Bir küp oluştur.” — Başarılı sonuç alınmıştır.
- **Silindir oluşturma:** “Bir silindir oluştur.” — Başarılı sonuç alınmıştır.
- **Monkey oluşturma:** “Bir maymun oluştur.” — Başarılı sonuç alınmıştır.
- **Küre oluşturma:** “Bir küre oluştur.” — Başarılı sonuç alınmıştır.
- **Koni oluşturma:** “Bir koni oluştur.” — Başarılı sonuç alınmıştır.
- **Torus oluşturma:** “Bir simit oluştur.” — Başarılı sonuç alınmıştır.
- **Üçgen oluşturma:** “Bir üçgen oluştur.” — Başarılı sonuç alınmıştır.

### B. Seçme, taşıma, boyutlandırma ve yeniden adlandırma

- **Mevcut nesneyi seçme:** Cube nesnesini seçme — Başarılı sonuç alınmıştır.
- **X ekseninde pozitif taşıma:** Cube nesnesini X ekseninde 3 birim taşıma — Başarılı sonuç alınmıştır.
- **İki kat büyütme:** Cube nesnesini 2 kat büyütme — Boyut değerleri (2.0, 2.0, 2.0) olarak uygulanmıştır. Başarılı sonuç alınmıştır.
- **Temel yeniden adlandırma:** Cube nesnesinin adını Masa olarak değiştirme — Başarılı sonuç alınmıştır.
- **Günlük Türkçe hareket ifadesi:** Masa nesnesini sağa doğru hareket ettirme — Komut başarıyla yorumlanmıştır. Başarılı sonuç alınmıştır.
- **Negatif X yönünde taşıma:** Masa nesnesini X ekseninde 5 birim sola taşıma — Başarılı sonuç alınmıştır.
- **Z ekseninde yukarı taşıma:** Masa nesnesini 4 birim yukarı kaldırma — Konum (0, 0, 4) olarak uygulanmıştır. Başarılı sonuç alınmıştır.
- **Yarı boyuta küçültme:** Masa nesnesini yarı boyutuna küçültme — Boyut değerleri (0.5, 0.5, 0.5) olarak uygulanmıştır. Başarılı sonuç alınmıştır.
- **Türkçe ifadeyle yeniden adlandırma:** Masa nesnesinin ismini Çalışma Masası yapma — Başarılı sonuç alınmıştır.
- **Türkçe karakterli yeni ad:** Çalışma Masasının adını Öğretmen Masası olarak değiştirme — Komut başarıyla yorumlanmıştır. Başarılı sonuç alınmıştır.
- **Art arda işlem:** Öğretmen Masasını Z ekseninde 2 birim yukarı taşıma — Yorumlama ve sahnede uygulama başarılıdır.

### C. Hedef nesne bulunamadı kontrolleri

Bu testlerde sahnede bulunmayan “araba” adlı nesne hedef olarak kullanılmıştır.

- **Olmayan nesneyi seçme:** Araba nesnesini seçme — “Hedef nesne bulunamadı” uyarısı doğru şekilde verilmiştir. Başarılı sonuç alınmıştır.
- **Olmayan nesneyi taşıma:** Araba nesnesini X ekseninde 5 birim taşıma — “Hedef nesne bulunamadı” uyarısı doğru şekilde verilmiştir. Başarılı sonuç alınmıştır.
- **Olmayan nesneyi yeniden adlandırma:** Araba nesnesinin adını Otomobil olarak değiştirme — “Hedef nesne bulunamadı” uyarısı doğru şekilde verilmiştir. Başarılı sonuç alınmıştır.

### D. Geçersiz ve boş komut kontrolleri

- **Desteklenmeyen komut:** “Bir nesneyi uzaya gönder.” — Eylem `unknown` olarak yorumlanmış ve “AI komutu geçersiz” uyarısı gösterilmiştir. Başarılı sonuç alınmıştır.
- **Boş komut:** Komut alanı boş bırakılarak yorumlama başlatılmıştır — “Önce bir doğal dil komutu girin” uyarısı gösterilmiştir. Başarılı sonuç alınmıştır.
- **Desteklenmeyen silme komutu:** “Öğretmen Masasını sil.” — Eylem `unknown` olarak yorumlanmıştır. Silme işlemi 1.29.0 sürümünde desteklenmediği için beklenen sonuç alınmıştır.

### E. Dil ve sayısal değer yorumlama

- **Büyük harfli Türkçe komut:** “ÇALIŞMA MASASINI X EKSENİNDE 2 BİRİM TAŞI.” — Komut başarıyla yorumlanmış ve uygulanmıştır. Başarılı sonuç alınmıştır.
- **Ondalıklı değer:** “Çalışma Masasını X ekseninde 2.5 birim taşı.” — Komut başarıyla yorumlanmış ve sonuç kullanıcı tarafından doğrulanmıştır. Başarılı sonuç alınmıştır.
- **Çok eksenli taşıma:** Çalışma Masasını X ekseninde 2, Y ekseninde 3, Z ekseninde 1 birim taşıma — Komut başarıyla yorumlanmıştır. Başarılı sonuç alınmıştır.
- **Eksenlere göre farklı boyutlandırma:** Çalışma Masasının X boyutunu 2, Y boyutunu 3, Z boyutunu 1 yapma — Eksen değerleri başarıyla yorumlanmıştır. Başarılı sonuç alınmıştır.

## Test özeti

- 7 farklı nesne türü oluşturma testi tamamlanmıştır.
- Seçme, taşıma, boyutlandırma ve yeniden adlandırma senaryoları kontrol edilmiştir.
- Sahne içinde bulunmayan hedef nesneler için hata kontrolü yapılmıştır.
- Geçersiz ve boş komutların uygun şekilde reddedildiği doğrulanmıştır.
- Büyük harf, Türkçe karakter, ondalıklı sayı ve çok eksenli değer yorumlama kontrolleri gerçekleştirilmiştir.

### Sürüm kapsamı ve notlar

- 1.29.0 sürümünde desteklenen eylemler: nesne oluşturma, seçme, taşıma, boyutlandırma ve yeniden adlandırma.
- Nesne silme bu sürümde desteklenmemektedir; silme isteğinin `unknown` olarak yorumlanması beklenen sonuçtur.
- Yalnızca sahnede çalıştırıldığı doğrulanan işlemler uygulama testi olarak değerlendirilmiştir. Diğer maddelerde komut yorumlama veya beklenen hata davranışı kontrol edilmiştir.

---
