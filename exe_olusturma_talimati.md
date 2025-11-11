# .EXE Dosyası Oluşturma (Çok Basit!)

## 1. PyInstaller Kur

```bash
pip install pyinstaller
```

## 2. .exe Oluştur

```bash
pyinstaller --onefile face_blur.py
```

## 3. Bitti!

- `dist` klasöründe `face_blur.exe` dosyası oluştu
- Bu dosyayı istediğin bilgisayarda çalıştırabilirsin
- Python kurulu olmasına gerek yok

## Bonus: Konsol penceresi istemiyorsan

```bash
pyinstaller --onefile --noconsole face_blur.py
```
