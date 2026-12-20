# 3D AI STUDIO

Blender 5.3 için geliştirilen, Google Gemini destekli doğal dil komut eklentisi.

## 1.32.0 – Test ve Doğrulama Raporu

- **Blender:** 5.3
- **İşletim sistemi:** Windows 11
- **Yapay zekâ:** Google Gemini
- **Test yöntemi:** Interpret with Gemini ve Execute AI Interpretation.
- **Rapor durumu:** 10/10 AI komut testi başarılı; 1/2 panel arayüz kontrolü başarılı.

### A. Nesne hiyerarşisi ve modifier işlemleri

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 1 | **Set Parent** | Bir nesneyi başka bir nesneye parent olarak bağlama; dünya konumunu koruma | Başarılı |
| 2 | **Clear Parent** | Nesnenin parent bağlantısını kaldırma; dünya konumunu koruma | Başarılı |
| 3 | **Add Modifier** | Seçili nesneye desteklenen modifier türlerinden birini ekleme | Başarılı |
| 4 | **Apply Modifier** | Adı belirtilen veya son eklenen modifier'ı uygulama | Başarılı |
| 5 | **Remove Modifier** | Adı belirtilen veya son eklenen modifier'ı kaldırma | Başarılı |
| 6 | **Set Modifier Property** | Desteklenen modifier ayarlarından birinin değerini değiştirme | Başarılı |

### B. Görünürlük ve koleksiyon işlemleri

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 7 | **Set Viewport Visibility** | Nesnenin viewport görünürlüğünü true/false ile değiştirme | Başarılı |
| 8 | **Set Render Visibility** | Nesnenin render görünürlüğünü true/false ile değiştirme | Başarılı |
| 9 | **Rename Collection** | Var olan koleksiyonun adını değiştirme | Başarılı |
| 10 | **Delete Collection** | Yalnızca boş koleksiyonu silme; dolu koleksiyonun korunmasını doğrulama | Başarılı |

### C. Panel arayüzü

| No. | Test başlığı | Uygulama / kontrol | Sonuç |
|---:|---|---|---|
| 11 | **Panel Header Removal** | Üstteki “3D AI STUDIO” ve “Modeling Engine: Ready” satırlarının görünmediğini kontrol etme | Başarılı |
| 12 | **Developer Information** | Bölümde yalnızca “Developer: Yusuf KALDIR” satırının bulunduğunu kontrol etme | Test bekliyor |

## Test özeti

- 1.32.0 sürümünde 10 yeni AI komut işlemi ve 2 panel arayüz düzenlemesi bulunmaktadır.
- 10/10 AI komut testi kullanıcı tarafından başarılı olarak doğrulandı: Set Parent, Clear Parent, Add Modifier, Apply Modifier, Remove Modifier, Set Modifier Property, Set Viewport Visibility, Set Render Visibility, Rename Collection ve Delete Collection.
- Panel arayüz kontrollerinden 1/2'si başarılı olarak doğrulandı; Developer Information kontrolü bekliyor.
- Önceki sürümlerin testleri bu rapora tekrar eklenmemiştir.

---
