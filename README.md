# 3D AI STUDIO

Blender 5.3 için geliştirilen, Google Gemini destekli doğal dil komut eklentisi.

## 1.30.0 – Test ve Doğrulama Raporu

- **Blender:** 5.3
- **İşletim sistemi:** Windows 11
- **Yapay zekâ:** Google Gemini
- **Test yöntemi:** Interpret with Gemini ve Execute AI Interpretation.
- **Rapor kaynağı:** Blender ortamında gerçekleştirilen testler ve kullanıcı tarafından bildirilen sonuçlar.

### A. Nesne işlemleri

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 1 | **Hedef nesneyi silme** | Hedef olarak belirtilen Mesh nesnesini silme | Başarılı sonuç alınmıştır. |
| 2 | **Hedef nesneyi kopyalama** | Hedef nesnenin bağımsız kopyasını oluşturma | Başarılı sonuç alınmıştır. |
| 3 | **Kopyayı taşıma** | Nesneyi kopyalayıp belirtilen konum farkını uygulama | Başarılı sonuç alınmıştır. |
| 4 | **Hedef nesneyi döndürme** | Nesneyi belirtilen eksen açısıyla döndürme | Başarılı sonuç alınmıştır. |
| 5 | **Hedef nesneyi gizleme** | Hedef nesneyi görünümde gizleme | Başarılı sonuç alınmıştır. |
| 6 | **Gizli nesneyi gösterme** | Gizlenmiş Mesh nesnesini yeniden görünür yapma | Başarılı sonuç alınmıştır. |
| 7 | **Görünümü hedef nesneye odaklama** | 3D View görünümünü hedef nesneye odaklama | Başarılı sonuç alınmıştır. |
| 8 | **Hedef nesne bilgilerini alma** | Ad, tür, konum, boyut ve dönüş bilgilerini görüntüleme | Başarılı sonuç alınmıştır. |
| 9 | **Nesneleri türlerine göre sayma** | Toplam, Mesh, Camera ve Light sayılarını raporlama | Başarılı sonuç alınmıştır. |
| 10 | **Sahnedeki nesneleri listeleme** | Sahnedeki nesne adlarını listeleme | Başarılı sonuç alınmıştır. |

### B. Arayüz düzenlemeleri

| No. | Düzenleme | Uygulama | Durum |
|---:|---|---|---|
| 1 | **Execute AI Interpretation konumu** | Interpret with Gemini düğmesinin yanına taşındı. | Kaynak koduna eklendi; yayın sonrası Blender arayüzünde kontrol edilecek. |
| 2 | **Modeling Engine paneli** | Açılır-kapanır yapıldı ve varsayılan kapalı ayarlandı. | Kaynak koduna eklendi; yayın sonrası Blender arayüzünde kontrol edilecek. |
| 3 | **Sürüm tarih/saat bilgisi** | Sürüm bilgisinin yanına son güncelleme zaman damgası eklendi. | Kaynak koduna eklendi; yayın sonrası Blender arayüzünde kontrol edilecek. |

## Test özeti

- Gemini komut motorunun 10 nesne/sahne işlemi Blender'da test edilmiştir.
- 10 testin tamamı başarılı olarak bildirilmiştir.
- Arayüz düzenlemeleri 1.30.0 kaynak koduna eklenmiştir; bu üç yeni arayüz değişikliğinin çalışma zamanı kontrolü yayın sonrasında yapılacaktır.

### Sürüm kapsamı ve notlar

- Bu rapor yalnızca 1.30.0 sürümünde eklenen komutları ve düzenlemeleri kapsar.
- Hedef nesne işlemleri bu sürümde Mesh nesneleri üzerinde uygulanır.
- Birden fazla gizli Mesh nesnesi bulunduğunda, gösterilecek nesnenin adının belirtilmesi gerekir.

---
