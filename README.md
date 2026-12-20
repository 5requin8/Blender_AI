# 3D AI STUDIO

Blender 5.3 için geliştirilen, Google Gemini destekli doğal dil komut eklentisi.

## 1.33.0 – Test ve Doğrulama Raporu

- **Blender:** 5.3
- **İşletim sistemi:** Windows 11
- **Yapay zekâ:** Google Gemini
- **Test yöntemi:** Interpret with Gemini ve Execute AI Interpretation.
- **Rapor durumu:** 5/20 test kullanıcı tarafından başarılı olarak doğrulandı; kalan 15 test bekliyor.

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
| 9 | **Set Emission Strength** | Emisyon gücünü sıfır veya pozitif değerle ayarlama | Bekliyor |
| 10 | **List Materials** | Blender veri tabanındaki malzemeleri listeleme | Bekliyor |

### B. Gelişmiş malzeme yönetimi ve yüzey ayarları

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 11 | **Duplicate Material** | Kaynak malzemeyi yeni adla çoğaltma | Bekliyor |
| 12 | **Delete Material** | Belirtilen malzemeyi veri tabanından ve bağlı yuvalardan kaldırma | Bekliyor |
| 13 | **Copy Material to Selected Objects** | Hedef nesnenin aktif malzemesini diğer seçili Mesh nesnelerine ekleme | Bekliyor |
| 14 | **Set Subsurface Weight** | Yüzey altı saçılma ağırlığını 0–1 aralığında ayarlama | Bekliyor |
| 15 | **Set Subsurface Radius** | Yüzey altı saçılma RGB yarıçapını ayarlama | Bekliyor |
| 16 | **Set Transmission Weight** | Işık geçirgenliğini 0–1 aralığında ayarlama | Bekliyor |
| 17 | **Set Coat Weight** | Üst kaplama ağırlığını 0–1 aralığında ayarlama | Bekliyor |
| 18 | **Set Coat Roughness** | Üst kaplama pürüzlülüğünü 0–1 aralığında ayarlama | Bekliyor |
| 19 | **Set IOR** | Kırılma indisini sıfırdan büyük değerle ayarlama | Bekliyor |
| 20 | **Set Viewport Display Color** | Malzemenin viewport görüntüleme rengini RGBA ile ayarlama | Bekliyor |

## Test özeti

- 1.33.0 sürümüne 20 yeni AI malzeme işlemi eklendi.
- 5 test kullanıcı tarafından Blender 5.3 üzerinde başarılı olarak doğrulandı; kalan 15 test bekliyor.
- Test sonuçları geldikçe yalnızca doğrulanan sonuçlar güncellenecektir.
- Önceki sürümlerin testleri bu rapora tekrar eklenmemiştir.
