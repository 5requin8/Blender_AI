# 3D AI STUDIO

Blender 5.3 için geliştirilen, Google Gemini destekli doğal dil komut eklentisi.

## 1.33.0 – Test ve Doğrulama Raporu

- **Blender:** 5.3
- **İşletim sistemi:** Windows 11
- **Yapay zekâ:** Google Gemini
- **Test yöntemi:** Interpret with Gemini ve Execute AI Interpretation.
- **Rapor durumu:** 20/20 test kullanıcı tarafından başarılı olarak doğrulandı.

### A. Malzeme oluşturma ve atama işlemleri

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 1 | **Create Material** | Yeni isimle node tabanlı malzeme oluşturma | Başarılı |
| 2 | **Assign Material** | Belirtilen malzemeyi hedef Mesh nesnesine atama | Başarılı |
| 3 | **Remove Material Slot** | Belirtilen veya son malzeme yuvasını kaldırma | Başarılı |
| 4 | **Rename Material** | Var olan malzemenin adını değiştirme | Başarılı |
| 5 | **Set Base Color** | Principled BSDF ana rengini RGBA değerleriyle değiştirme | Başarılı |
| 6 | **Set Metallic** | Metalik değerini 0–1 aralığında ayarlama | Başarılı |
| 7 | **Set Roughness** | Pürüzlülük değerini 0–1 aralığında ayarlama | Başarılı |
| 8 | **Set Emission Color** | Principled BSDF emisyon rengini ayarlama | Başarılı |
| 9 | **Set Emission Strength** | Emisyon gücünü sıfır veya pozitif değerle ayarlama | Başarılı |
| 10 | **List Materials** | Blender veri tabanındaki malzemeleri listeleme | Başarılı |

### B. Gelişmiş malzeme yönetimi ve yüzey ayarları

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 11 | **Duplicate Material** | Kaynak malzemeyi yeni adla çoğaltma | Başarılı |
| 12 | **Delete Material** | Belirtilen malzemeyi veri tabanından ve bağlı yuvalardan kaldırma | Başarılı |
| 13 | **Copy Material to Selected Objects** | Hedef nesnenin aktif malzemesini diğer seçili Mesh nesnelerine ekleme | Başarılı |
| 14 | **Set Subsurface Weight** | Yüzey altı saçılma ağırlığını 0–1 aralığında ayarlama | Başarılı |
| 15 | **Set Subsurface Radius** | Yüzey altı saçılma RGB yarıçapını ayarlama | Başarılı |
| 16 | **Set Transmission Weight** | Işık geçirgenliğini 0–1 aralığında ayarlama | Başarılı |
| 17 | **Set Coat Weight** | Üst kaplama ağırlığını 0–1 aralığında ayarlama | Başarılı |
| 18 | **Set Coat Roughness** | Üst kaplama pürüzlülüğünü 0–1 aralığında ayarlama | Başarılı |
| 19 | **Set IOR** | Kırılma indisini sıfırdan büyük değerle ayarlama | Başarılı |
| 20 | **Set Viewport Display Color** | Malzemenin viewport görüntüleme rengini RGBA ile ayarlama | Başarılı |

## Test özeti

- 1.33.0 sürümüne 20 yeni AI malzeme işlemi eklendi.
- 20 testin tamamı kullanıcı tarafından Blender 5.3 üzerinde başarılı olarak doğrulandı.
- Test sonuçları geldikçe yalnızca doğrulanan sonuçlar güncellenecektir.
- Önceki sürümlerin testleri bu rapora tekrar eklenmemiştir.


## 1.34.0 – Arayüz Düzenleme Testleri

- **Blender:** 5.3
- **Sürüm kapsamı:** Panel arayüzü ve komut giriş alanı
- **Test yöntemi:** Blender eklenti panelinde görsel kontrol
- **Rapor durumu:** 0/3 test başarılı olarak doğrulandı; testler bekliyor.

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 1 | Son sürüm bilgisi alanını kaldırma | LATEST VERSION UPDATE / SON SÜRÜM BİLGİSİ açılır alanının panelde bulunmadığını doğrulama | Bekliyor |
| 2 | Saat bilgisinden TRT ibaresini kaldırma | Son güncelleme saatinin yanında TRT yazmadığını doğrulama | Bekliyor |
| 3 | Komut giriş alanını genişletme | COMMAND INPUT alanının önceki hâline göre yaklaşık iki satır daha yüksek olduğunu doğrulama | Bekliyor |

## 1.34.0 test özeti

- Üç arayüz düzenlemesi eklendi.
- Test sonuçları kullanıcı doğrulaması geldikçe güncellenecektir.
