# 3D AI STUDIO

Blender 5.3 için geliştirilen, Google Gemini destekli doğal dil komut eklentisi.

## 1.31.0 – Test ve Doğrulama Raporu

- **Blender:** 5.3
- **İşletim sistemi:** Windows 11
- **Yapay zekâ:** Google Gemini
- **Test yöntemi:** Interpret with Gemini ve Execute AI Interpretation.
- **Rapor kaynağı:** Blender ortamında gerçekleştirilen testler ve kullanıcı tarafından bildirilen sonuçlar.

### A. Nesne işlemleri

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 1 | **Join Objects** | İki Mesh nesnesini birleştirme ve Küp_A nesnesini aktif tutma | Başarılı sonuç alınmıştır. |
| 2 | **Separate Objects** | Birleşik Mesh nesnesini bağlantısız parçalara ayırma | Başarılı sonuç alınmıştır. |
| 3 | **Shade Smooth** | Seçili nesnenin yüzeylerine yumuşak gölgelendirme uygulama | Başarılı sonuç alınmıştır. |
| 4 | **Apply Transform** | Konum, döndürme ve ölçek dönüşümlerini geometriye uygulama | Başarılı sonuç alınmıştır. |
| 5 | **Reset Transform** | Konum ve döndürmeyi sıfırlama, ölçeği 1 değerine döndürme | Başarılı sonuç alınmıştır. |
| 6 | **Set Origin** | Nesnenin origin noktasını geometrinin merkezine taşıma | Başarılı sonuç alınmıştır. |
| 7 | **Mirror Object** | Nesneyi X ekseninde aynalama | Başarılı sonuç alınmıştır. |
| 8 | **Set Dimensions** | Nesne boyutlarını X=3, Y=2, Z=1 olarak ayarlama | Başarılı sonuç alınmıştır. |

### B. Koleksiyon işlemleri

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 9 | **Move to Active Collection** | Seçili nesneyi aktif koleksiyona taşıma ve Outliner'da doğrulama | Başarılı sonuç alınmıştır. |
| 10 | **Create Collection** | Yeni_Koleksiyon adlı koleksiyon oluşturma ve sahneye bağlama | Başarılı sonuç alınmıştır. |

## Test özeti

- 1.31.0 sürümüne eklenen 10 komut işleminin tamamı Blender 5.3 ortamında kullanıcı tarafından test edilmiştir.
- **10/10 test başarılı** olarak bildirilmiştir.

### Sürüm kapsamı ve notlar

- Bu rapor yalnızca 1.31.0 sürümünde eklenen on nesne ve koleksiyon işlemini kapsar.
- Önceki sürümlerin testleri bu rapora tekrar eklenmemiştir.

---
