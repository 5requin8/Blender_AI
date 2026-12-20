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


## 1.34.0 – Büyük Güncelleme Test Planı

### Kurulum ön kontrolü

| Kontrol | Uygulama / kontrol | Sonuç |
|---|---|---|
| Eklentinin açılması | Blender 5.3 üzerinde 3D AI STUDIO panelinin açılması ve sürümün 1.34.0 görünmesi | Başarılı |

- **Blender:** 5.3
- **Kapsam:** 40 yeni AI modelleme/UV/modifier işlemi ve 5 arayüz düzenlemesi
- **Test yöntemi:** Gemini ile yorumlama, Execute AI Interpretation ve Blender arayüzünde görsel kontrol
- **Rapor durumu:** 9 / 43 test kullanıcı tarafından başarılı olarak doğrulandı.

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 1 | **Extrude Mesh** | AI'nın Object Mode'dan Edit Mode'a geçerek üst yüzeyi otomatik seçmesi ve Z yönünde uzatması | Başarılı |
| 2 | **Inset Faces** | AI'nın Object Mode'dan Edit Mode'a geçerek üst yüzeyi otomatik seçmesi ve 0.3 birim inset uygulaması | Başarılı |
| 3 | **Bevel Geometry** | AI'nın Object Mode'dan Edit Mode'a geçerek üst yüzey kenarlarını otomatik seçmesi ve 0.2 genişlikte 3 segmentli bevel uygulaması | Başarılı |
| 4 | **Subdivide Mesh** | AI'nın Object Mode'dan Edit Mode'a geçerek üst yüzeyi otomatik seçmesi ve 3 kesimle bölmesi | Başarılı |
| 5 | **Loop Cut** | AI'nın Object Mode'dan Edit Mode'a geçerek yatay kesim için uygun kenarı otomatik belirlemesi ve 2 loop cut oluşturması | Başarılı |
| 6 | **Knife Cut** | Belirtilen düzlemle mesh kesme | Başarılı |
| 7 | **Bisect Mesh** | Kesme düzlemiyle mesh bisect işlemi | Başarılı |
| 8 | **Merge by Distance** | Belirtilen mesafe eşiğinde vertex birleştirme | Başarılı |
| 9 | **Merge at Center** | Seçili vertexleri merkezde birleştirme | Başarılı |
| 10 | **Dissolve Vertices** | Seçili vertexleri dissolve etme | Bekliyor |
| 11 | **Dissolve Edges** | Seçili kenarları dissolve etme | Bekliyor |
| 12 | **Dissolve Faces** | Seçili yüzleri dissolve etme | Bekliyor |
| 13 | **Fill Holes** | Açık mesh sınırlarını kapatma | Bekliyor |
| 14 | **Grid Fill** | Seçili sınır alanını grid ile doldurma | Bekliyor |
| 15 | **Bridge Edge Loops** | İki edge loop arasında yüzey oluşturma | Bekliyor |
| 16 | **Poke Faces** | Yüz merkezlerine vertex ekleme | Bekliyor |
| 17 | **Triangulate Faces** | Seçili yüzleri üçgenlere ayırma | Bekliyor |
| 18 | **Recalculate Normals** | Normalleri dışa doğru yeniden hesaplama | Bekliyor |
| 19 | **Flip Normals** | Seçili yüz normallerini ters çevirme | Bekliyor |
| 20 | **Smooth Vertices** | Seçili vertexleri yumuşatma | Bekliyor |
| 21 | **Smart UV Project** | Smart UV Project ile UV adaları oluşturma | Bekliyor |
| 22 | **Cube Projection** | Cube Projection ile UV eşleme | Bekliyor |
| 23 | **Cylinder Projection** | Cylinder Projection ile UV eşleme | Bekliyor |
| 24 | **Sphere Projection** | Sphere Projection ile UV eşleme | Bekliyor |
| 25 | **Unwrap UV** | Angle Based Unwrap uygulama | Bekliyor |
| 26 | **Pack UV Islands** | UV adalarını paketleme | Bekliyor |
| 27 | **Average Islands Scale** | UV adalarının ölçeklerini eşitleme | Bekliyor |
| 28 | **Minimize UV Stretch** | UV gerilimini azaltma | Bekliyor |
| 29 | **Mark Seams** | Seçili kenarları seam olarak işaretleme | Bekliyor |
| 30 | **Clear Seams** | Seçili kenarların seam işaretini kaldırma | Bekliyor |
| 31 | **Mark Sharp Edges** | Seçili kenarları sharp olarak işaretleme | Bekliyor |
| 32 | **Clear Sharp Edges** | Seçili kenarların sharp işaretini kaldırma | Bekliyor |
| 33 | **Set Edge Crease** | Seçili kenarların crease değerini ayarlama | Bekliyor |
| 34 | **Set Vertex Crease** | Seçili vertexlerin crease değerini ayarlama | Bekliyor |
| 35 | **Set Bevel Weight** | Seçili kenarların bevel weight değerini ayarlama | Bekliyor |
| 36 | **Edge Split Modifier** | EDGE_SPLIT modifier ekleme | Bekliyor |
| 37 | **Weld Modifier** | WELD modifier ekleme | Bekliyor |
| 38 | **Weighted Normal Modifier** | WEIGHTED_NORMAL modifier ekleme | Bekliyor |
| 39 | **Corrective Smooth Modifier** | CORRECTIVE_SMOOTH modifier ekleme | Bekliyor |
| 40 | **Laplacian Smooth Modifier** | LAPLACIANSMOOTH modifier ekleme | Bekliyor |
| 41 | **Son sürüm bilgisi alanını kaldırma** | LATEST VERSION UPDATE / SON SÜRÜM BİLGİSİ alanının panelde bulunmadığını doğrulama | Bekliyor |
| 42 | **Saat bilgisinden TRT ibaresini kaldırma** | Son güncelleme saatinin yanında TRT yazmadığını doğrulama | Bekliyor |
| 43 | **Komut giriş alanını genişletme** | COMMAND INPUT alanının yaklaşık iki satır daha yüksek olduğunu doğrulama | Bekliyor |
| 44 | **Gemini yorumlama ve çalıştırma butonlarını birleştirme** | Tek butona basıldığında komutun Gemini ile yorumlanıp otomatik çalıştırılması | Bekliyor |
| 45 | **Execute Command butonunu kaldırma** | COMMAND INPUT alanında ayrı Execute Command butonunun bulunmadığını doğrulama | Bekliyor |

## 1.34.0 test özeti

- 40 yeni AI işlem kapsamı ve beş arayüz düzenlemesi geliştirme dalına eklendi.
- Hiçbir test sonucu önceden başarılı olarak işaretlenmedi.
- Yalnızca kullanıcı tarafından Blender 5.3 üzerinde doğrulanan testler **Başarılı** olarak güncellenecektir.
- Güncelleme, 43 testin tamamı doğrulanmadan kararlı sürüme yayınlanmayacaktır.
