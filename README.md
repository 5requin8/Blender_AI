# 3D AI STUDIO

Blender 5.3 için geliştirilen, Google Gemini destekli doğal dil komut eklentisi.

## Test ve Doğrulama Raporu

**Test edilen sürüm:** 1.29.0  
**Test ortamı:** Blender 5.3 · Windows 11  
**Yapay zekâ sağlayıcısı:** Google Gemini  
**Test durumu:** Aşağıda listelenen desteklenen işlemler ve güvenlik kontrolleri kullanıcı tarafından Blender içinde denenmiş ve başarılı olarak bildirilmiştir.

Bu bölüm, 1.29.0 sürümünde gerçekleştirilen test aşamalarını ve gözlemlenen sonuçları kaydeder. Testler, Gemini'nin komut yorumlamasını ve yorumlanan komutların Blender sahnesinde uygulanmasını ayrı aşamalarda kontrol eder.

### 1. Nesne oluşturma testleri

| No | Test adı | Girilen doğal dil komutu | Kontrol edilen sonuç |
|---:|---|---|---|
| 1 | Küp oluşturma | Bir küp oluştur. | Küp oluşturma komutu yorumlandı ve sahnede oluşturuldu. |
| 2 | Silindir oluşturma | Bir silindir oluştur. | Silindir sahnede oluşturuldu. |
| 3 | Maymun (Monkey) oluşturma | Bir maymun oluştur. | Monkey nesnesi sahnede oluşturuldu. |
| 4 | Küre oluşturma | Bir küre oluştur. | Küre sahnede oluşturuldu. |
| 5 | Koni oluşturma | Bir koni oluştur. | Koni sahnede oluşturuldu. |
| 6 | Torus oluşturma | Bir simit oluştur. | Torus sahnede oluşturuldu. |
| 7 | Üçgen oluşturma | Bir üçgen oluştur. | Üçgen sahnede oluşturuldu. |

### 2. Nesne seçme testi

| No | Test adı | Girilen doğal dil komutu | Kontrol edilen sonuç |
|---:|---|---|---|
| 8 | Mevcut nesneyi seçme | Cube nesnesini seç. | Gemini komutu `select` eylemi olarak yorumladı ve Cube seçildi. |

### 3. Nesne taşıma testleri

| No | Test adı | Girilen doğal dil komutu | Kontrol edilen sonuç |
|---:|---|---|---|
| 9 | X ekseninde pozitif taşıma | Cube nesnesini X ekseninde 3 birim taşı. | Yorumlama kontrol edildi; komut çalıştırıldı. |
| 10 | Günlük Türkçe ifadeyle taşıma | Masa nesnesini biraz sağa doğru hareket ettir. | Doğal Türkçe hareket ifadesi başarıyla yorumlandı. |
| 11 | X ekseninde negatif taşıma | Masa nesnesini X ekseninde 5 birim sola taşı. | Negatif X yönünde taşıma uygulandı. |
| 12 | Z ekseninde yukarı taşıma | Masa nesnesini 4 birim yukarı kaldır. | Konum değeri `(0, 0, 4)` olarak yorumlandı ve uygulandı. |
| 13 | Ondalıklı değerle taşıma | Çalışma Masasını X ekseninde 2.5 birim taşı. | Ondalıklı konum değeri başarıyla yorumlandı. |
| 14 | Birden fazla eksende taşıma | Çalışma Masasını X ekseninde 2, Y ekseninde 3, Z ekseninde 1 birim taşı. | Üç eksenli konum değeri başarıyla yorumlandı. |
| 15 | Art arda işlem | Öğretmen Masasını Z ekseninde 2 birim yukarı taşı. | Önceki yeniden adlandırma işleminden sonra hedef nesne bulundu; taşıma yorumlandı ve uygulandı. |

### 4. Nesne boyutlandırma testleri

| No | Test adı | Girilen doğal dil komutu | Kontrol edilen sonuç |
|---:|---|---|---|
| 16 | İki kat büyütme | Cube nesnesini 2 kat büyüt. | Ölçek değerleri `(2.0, 2.0, 2.0)` olarak yorumlandı ve uygulandı. |
| 17 | Yarı boyuta küçültme | Masa nesnesini yarı boyutuna küçült. | Ölçek değerleri `(0.5, 0.5, 0.5)` olarak yorumlandı ve uygulandı. |
| 18 | Eksenlere göre farklı boyutlandırma | Çalışma Masasının X boyutunu 2, Y boyutunu 3, Z boyutunu 1 yap. | Boyutlandırma eylemi ve üç eksenli değerler başarıyla yorumlandı. |

### 5. Yeniden adlandırma testleri

| No | Test adı | Girilen doğal dil komutu | Kontrol edilen sonuç |
|---:|---|---|---|
| 19 | Temel yeniden adlandırma | Cube nesnesinin adını Masa olarak değiştir. | Nesne adı Masa olarak değiştirildi. |
| 20 | Günlük Türkçe ifadeyle yeniden adlandırma | Masa nesnesinin ismini Çalışma Masası yap. | Nesne adı Çalışma Masası olarak değiştirildi. |
| 21 | Türkçe karakterlerle yeniden adlandırma | Çalışma Masasının adını Öğretmen Masası olarak değiştir. | Türkçe karakter içeren yeni ad başarıyla uygulandı. |

### 6. Hedef nesne bulunamadı kontrolleri

Bu kontrollerde sahnede bulunmayan `araba` nesnesi hedef olarak kullanıldı.

| No | Test adı | Girilen doğal dil komutu | Kontrol edilen sonuç |
|---:|---|---|---|
| 22 | Olmayan nesneyi seçme | Araba nesnesini seç. | `Hedef nesne bulunamadı` uyarısı verildi. |
| 23 | Olmayan nesneyi taşıma | Araba nesnesini X ekseninde 5 birim taşı. | `Hedef nesne bulunamadı` uyarısı verildi; işlem uygulanmadı. |
| 24 | Olmayan nesneyi yeniden adlandırma | Araba nesnesinin adını Otomobil olarak değiştir. | `Hedef nesne bulunamadı` uyarısı verildi; işlem uygulanmadı. |

### 7. Geçersiz ve boş komut kontrolleri

| No | Test adı | Girilen doğal dil komutu | Kontrol edilen sonuç |
|---:|---|---|---|
| 25 | Desteklenmeyen komut | Bir nesneyi uzaya gönder. | Eylem `unknown` olarak yorumlandı ve `AI komutu geçersiz` uyarısı gösterildi. |
| 26 | Boş komut | Komut alanı boş bırakıldı. | `Önce bir doğal dil komutu girin` uyarısı gösterildi. |
| 27 | Desteklenmeyen silme işlemi | Öğretmen Masasını sil. | Eylem `unknown` olarak yorumlandı. Silme işleminin 1.29.0 sürümünde desteklenmediği doğrulandı. |

### 8. Dil ve sayısal değer yorumlama kontrolleri

| No | Test adı | Girilen doğal dil komutu | Kontrol edilen sonuç |
|---:|---|---|---|
| 28 | Büyük harfli Türkçe komut | ÇALIŞMA MASASINI X EKSENİNDE 2 BİRİM TAŞI. | Büyük harfli komut başarıyla yorumlandı. |
| 29 | Ondalıklı sayısal değer | Çalışma Masasını X ekseninde 2.5 birim taşı. | Ondalıklı sayı başarıyla yorumlandı. |
| 30 | Çok eksenli konum değerleri | X: 2, Y: 3, Z: 1 birim taşıma komutu. | Üç eksene ait değerler başarıyla yorumlandı. |
| 31 | Türkçe karakterlerin korunması | Öğretmen Masası adını kullanarak yeniden adlandırma. | `Ö`, `ğ`, `ş` gibi Türkçe karakterler içeren ad başarıyla işlendi. |

> **Kayıt notu:** Aynı senaryo birden fazla tabloda farklı bir açıdan açıklanmış olabilir. Test numaraları, yukarıdaki bölüm başlıkları altında rapor düzeni için verilmiştir; benzersiz test sayısı olarak yorumlanmamalıdır. Kullanıcı tarafından başarılı olduğu bildirilmeyen bir test bu rapora başarılı olarak eklenmemiştir.

## 1.29.0 sürümünde doğrulanan kapsam

- Desteklenen temel nesneleri doğal dil komutlarıyla oluşturma.
- Mevcut nesneyi seçme.
- Nesneyi eksenler boyunca taşıma.
- Nesneyi tekdüze veya eksenlere göre farklı oranlarda boyutlandırma.
- Nesneyi yeniden adlandırma.
- Türkçe doğal dil, büyük harf, Türkçe karakter ve ondalıklı değer yorumlama.
- Sahnedeki hedef nesne bulunamadığında işlemi durdurma.
- Boş ve desteklenmeyen komutları reddetme.

**Kapsam dışı:** Nesne silme komutu 1.29.0 sürümünde desteklenmemektedir. Testte `unknown` olarak tanınması beklenen davranıştır.

---
