# 3D AI STUDIO

Blender 5.3 için geliştirilen, Google Gemini destekli doğal dil komut eklentisi.

## 1.29.0 – Test ve Doğrulama Raporu

- **Blender:** 5.3
- **İşletim sistemi:** Windows 11
- **Yapay zekâ:** Google Gemini
- **Test yöntemi:** Gemini komut yorumlama (`Interpret with Gemini`) ve desteklenen komutların sahnede uygulanması (`Execute AI Interpretation`).
- **Rapor kaynağı:** Kullanıcının Blender ortamında gerçekleştirdiği testler ve bildirdiği sonuçlar.

Aşağıdaki liste, 1.29.0 sürümünde gerçekleştirilen testleri kronolojik sırayla kaydeder. “Yorumlama” ifadesi yalnızca Gemini sonucunun kontrol edildiğini; “uygulama” ifadesi komutun Blender sahnesinde de çalıştırıldığını belirtir.

### A. Nesne oluşturma

| No | Test | Komut | Sonuç |
|---:|---|---|---|
| 1 | Küp oluşturma | Bir küp oluştur. | Başarılı – küp oluşturuldu. |
| 2 | Silindir oluşturma | Bir silindir oluştur. | Başarılı – silindir oluşturuldu. |
| 3 | Monkey oluşturma | Bir maymun oluştur. | Başarılı – Monkey oluşturuldu. |
| 4 | Küre oluşturma | Bir küre oluştur. | Başarılı – küre oluşturuldu. |
| 5 | Koni oluşturma | Bir koni oluştur. | Başarılı – koni oluşturuldu. |
| 6 | Torus oluşturma | Bir simit oluştur. | Başarılı – Torus oluşturuldu. |
| 7 | Üçgen oluşturma | Bir üçgen oluştur. | Başarılı – üçgen oluşturuldu. |

### B. Seçme, taşıma, boyutlandırma ve yeniden adlandırma

| No | Test | Komut | Sonuç |
|---:|---|---|---|
| 8 | Mevcut nesneyi seçme | Cube nesnesini seç. | Başarılı – Cube seçildi. |
| 9 | X ekseninde pozitif taşıma | Cube nesnesini X ekseninde 3 birim taşı. | Yorumlama ve sahnede uygulama başarılı. |
| 10 | İki kat büyütme | Cube nesnesini 2 kat büyüt. | `dimensions = (2.0, 2.0, 2.0)`; uygulama başarılı. |
| 11 | Temel yeniden adlandırma | Cube nesnesinin adını Masa olarak değiştir. | Başarılı – nesne adı değiştirildi. |
| 12 | Günlük Türkçe hareket ifadesi | Masa nesnesini biraz sağa doğru hareket ettir. | Başarılı – doğal dil komutu yorumlandı. |
| 13 | Negatif X yönünde taşıma | Masa nesnesini X ekseninde 5 birim sola taşı. | Yorumlama ve sahnede uygulama başarılı. |
| 14 | Z ekseninde yukarı taşıma | Masa nesnesini 4 birim yukarı kaldır. | `location = (0, 0, 4)`; uygulama başarılı. |
| 15 | Yarı boyuta küçültme | Masa nesnesini yarı boyutuna küçült. | `dimensions = (0.5, 0.5, 0.5)`; uygulama başarılı. |
| 16 | Türkçe ifadeyle yeniden adlandırma | Masa nesnesinin ismini Çalışma Masası yap. | Başarılı – nesne adı değiştirildi. |
| 17 | Türkçe karakterli yeni ad | Çalışma Masasının adını Öğretmen Masası olarak değiştir. | Gemini komutu başarılı şekilde yorumladı. |
| 18 | Art arda işlem | Öğretmen Masasını Z ekseninde 2 birim yukarı taşı. | Yorumlama ve sahnede uygulama başarılı. |

### C. Hedef nesne bulunamadı kontrolleri

Bu testlerde sahnede bulunmayan `araba` adlı nesne hedef olarak kullanıldı.

| No | Test | Komut | Sonuç |
|---:|---|---|---|
| 19 | Olmayan nesneyi seçme | Araba nesnesini seç. | “Hedef nesne bulunamadı” uyarısı verildi. |
| 20 | Olmayan nesneyi taşıma | Araba nesnesini X ekseninde 5 birim taşı. | “Hedef nesne bulunamadı” uyarısı verildi. |
| 21 | Olmayan nesneyi yeniden adlandırma | Araba nesnesinin adını Otomobil olarak değiştir. | “Hedef nesne bulunamadı” uyarısı verildi. |

### D. Geçersiz ve boş komut kontrolleri

| No | Test | Komut | Sonuç |
|---:|---|---|---|
| 22 | Desteklenmeyen komut | Bir nesneyi uzaya gönder. | Eylem `unknown` olarak yorumlandı; “AI komutu geçersiz” uyarısı gösterildi. |
| 23 | Boş komut | Komut alanını boş bırakıp yorumlamayı başlat. | “Önce bir doğal dil komutu girin” uyarısı gösterildi. |
| 24 | Desteklenmeyen silme komutu | Öğretmen Masasını sil. | Eylem `unknown` olarak yorumlandı. Silme işlemi 1.29.0 sürümünde desteklenmiyor. |

### E. Dil ve sayısal değer yorumlama

| No | Test | Komut | Sonuç |
|---:|---|---|---|
| 25 | Büyük harfli Türkçe komut | ÇALIŞMA MASASINI X EKSENİNDE 2 BİRİM TAŞI. | Başarılı – komut yorumlandı. |
| 26 | Ondalıklı değer | Çalışma Masasını X ekseninde 2.5 birim taşı. | Başarılı – yorumlama sonucu kullanıcı tarafından doğrulandı. |
| 27 | Çok eksenli taşıma | Çalışma Masasını X ekseninde 2, Y ekseninde 3, Z ekseninde 1 birim taşı. | Başarılı – çok eksenli komut yorumlandı. |
| 28 | Eksenlere göre farklı boyutlandırma | Çalışma Masasının X boyutunu 2, Y boyutunu 3, Z boyutunu 1 yap. | Başarılı – eksen değerleri yorumlandı. |

## Test özeti

1. **Oluşturma:** 7 farklı nesne türü başarıyla oluşturuldu.
2. **Seçme:** Mevcut nesne başarıyla seçildi.
3. **Taşıma:** Pozitif/negatif eksen, günlük Türkçe ifade, Z ekseni ve art arda işlem senaryoları denendi.
4. **Boyutlandırma:** Tekdüze büyütme ve küçültme ile eksenlere göre farklı boyut değerleri denendi.
5. **Yeniden adlandırma:** Temel ve Türkçe ifadeli ad değiştirme denendi.
6. **Hedef doğrulama:** Sahne dışındaki hedef nesne için sistem “Hedef nesne bulunamadı” uyarısı verdi.
7. **Hata kontrolleri:** Geçersiz komut ve boş komut uygun uyarılarla reddedildi.
8. **Dil ve sayı biçimleri:** Büyük harf, Türkçe karakter, ondalıklı sayı ve çok eksenli değerler denendi.

### Sürüm kapsamı ve notlar

- 1.29.0 sürümünde desteklenen eylemler: nesne oluşturma, seçme, taşıma, boyutlandırma ve yeniden adlandırma.
- Nesne silme bu sürümde desteklenmemektedir; silme isteğinin `unknown` olarak yorumlanması beklenen sonuçtur.
- Yalnızca sahnede gerçekten çalıştırıldığı kullanıcı tarafından bildirilen testler “uygulama başarılı” olarak işaretlenmiştir. Yalnızca yorumlama sonucu bildirilen testler ayrıca belirtilmiştir.

---
