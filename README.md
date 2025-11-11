# Gerçek Zamanlı Yüz Bulanıklaştırma Uygulaması

## Proje Açıklaması

Bu uygulama, bilgisayar kamerasından gelen canlı görüntüde yüzleri otomatik olarak tespit eder ve bulanıklaştırır. Gizlilik koruma ve sansür amaçlı kullanılabilir.

## Özellikler

- ✅ Gerçek zamanlı yüz tespiti
- ✅ Otomatik yüz bulanıklaştırma
- ✅ Ekran görüntüsü alma
- ✅ Tespit edilen yüz sayısını gösterme

## Gereksinimler

- Python 3.7 veya üzeri
- Webcam (bilgisayar kamerası)
- OpenCV kütüphanesi

## Kurulum

### 1. Python Kütüphanelerini Yükleyin

```bash
pip install -r requirements.txt
```

### 2. Uygulamayı Çalıştırın

```bash
python face_blur.py
```

## Kullanım

- **Çarpı (X) butonu**: Uygulamadan çıkış
- Kamera önünde durun ve yüzünüzün otomatik olarak bulanıklaştırıldığını görün

## Teknik Detaylar

- **Yüz Tespiti**: Haar Cascade Classifier
- **Bulanıklaştırma**: Gaussian Blur (99x99 kernel, sigma=30)
- **Görüntü İşleme**: OpenCV kütüphanesi

## .exe Dosyası Oluşturma (İsteğe Bağlı)

### PyInstaller ile .exe oluşturma:

```bash
# PyInstaller'ı yükleyin
pip install pyinstaller

# .exe dosyası oluşturun
pyinstaller --onefile --noconsole face_blur.py
```

Oluşturulan .exe dosyası `dist` klasöründe bulunacaktır.

## Sorun Giderme

- **Kamera açılmıyor**: Başka uygulamaların kamerayı kullanmadığından emin olun
- **Yüz tespit edilmiyor**: Yeterli ışığın olduğundan ve yüzün kameraya dönük olduğundan emin olun
- **Performans sorunları**: Görüntü çözünürlüğünü düşürmeyi deneyin
- **Performans sorunları**: Görüntü çözünürlüğünü düşürmeyi deneyin
