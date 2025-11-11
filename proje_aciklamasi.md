# Python Görüntü İşleme Bitirme Projesi

## Gerçek Zamanlı Yüz Bulanıklaştırma Uygulaması

### Proje Amacı

Kameradan gelen görüntüde yüzleri tespit ederek otomatik bulanıklaştırma. Gizlilik koruma amaçlı kullanılır.

### Kullanılan Teknolojiler

- **Python**: Ana programlama dili
- **OpenCV**: Görüntü işleme ve kamera erişimi
- **Haar Cascade**: Yüz tespiti için hazır model

### Ana Fonksiyonlar

```
initialize_app()         -> Kamera ve model başlatma
detect_and_blur_faces()  -> Yüz tespit ve bulanıklaştırma
run_app()               -> Ana döngü
```

### Teknik Parametreler

- **Yüz Tespiti**: scaleFactor=1.1, minNeighbors=5, minSize=(30,30)
- **Bulanıklaştırma**: Gaussian Blur 99x99, sigma=30

### Nasıl Çalıştırılır

```bash
pip install opencv-python numpy
python face_blur.py
```

### Kontroller

- **Çarpı (X) butonu**: Çıkış

### Öğrenilen Konular

- Gerçek zamanlı video işleme
- Nesne tespiti (Object Detection)
- Gaussian blur filtreleme
- Fonksiyonel programlama

Bu proje OpenCV ile pratik görüntü işleme uygulaması geliştirme becerisi kazandırır.
