import cv2
import sys
import os
import datetime

def initialize_app():
    """Uygulamayı başlat ve gerekli nesneleri döndür"""
    # Haar Cascade yüz tespit modelini yükle
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)
    
    # Model yüklenip yüklenmediğini kontrol et
    if face_cascade.empty():
        print("Hata: Yüz tespit modeli yüklenemedi!")
        sys.exit(1)
    
    # Kamerayı başlat
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Hata: Kamera açılamadı!")
        sys.exit(1)
    
    print("Uygulama başlatıldı.")
    
    return face_cascade, cap

def detect_and_blur_faces(frame, face_cascade):
    """Karede yüzleri tespit eder ve bulanıklaştırır"""
    # Gri tonlamaya çevir (yüz tespiti için)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Yüzleri tespit et
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,      # Görüntü ölçekleme faktörü
        minNeighbors=5,       # Minimum komşu sayısı
        minSize=(30, 30),     # Minimum yüz boyutu
        flags=cv2.CASCADE_SCALE_IMAGE
    )
    
    # Tespit edilen her yüzü bulanıklaştır
    for (x, y, w, h) in faces:
        # Yüz bölgesini seç
        face_region = frame[y:y+h, x:x+w]
        
        # Gaussian blur uygula
        blurred_face = cv2.GaussianBlur(face_region, (99, 99), 30)
        
        # Bulanıklaştırılmış yüzü orijinal görüntüye yerleştir
        frame[y:y+h, x:x+w] = blurred_face
        
        # Yüz çevresine dikdörtgen çiz (isteğe bağlı)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    
    # Tespit edilen yüz sayısını göster
    cv2.putText(frame, f'Tespit edilen yuz: {len(faces)}', 
               (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    return frame

def run_app():
    """Ana uygulama döngüsü"""
    face_cascade, cap = initialize_app()
    
    try:
        while True:
            # Kameradan kare oku
            ret, frame = cap.read()
            if not ret:
                print("Hata: Kameradan görüntü alınamadı!")
                break
            
            # Yüzleri tespit et ve bulanıklaştır
            processed_frame = detect_and_blur_faces(frame, face_cascade)
            
            # Sonucu göster
            cv2.imshow('Yuz Bulaniklastirma', processed_frame)
            
            # Pencere kapatılırsa çık (waitKey kısa tutulmalı)
            key = cv2.waitKey(30) & 0xFF
            if cv2.getWindowProperty('Yuz Bulaniklastirma', cv2.WND_PROP_VISIBLE) < 1:
                break
    
    except KeyboardInterrupt:
        print("\nUygulama kullanıcı tarafından durduruldu.")
    
    finally:
        # Kaynakları temizle
        cap.release()
        cv2.destroyAllWindows()
        print("Uygulama kapatıldı.")

def main():
    """Ana fonksiyon"""
    print("=" * 50)
    print("Gerçek Zamanlı Yüz Bulanıklaştırma Uygulaması")
    print("=" * 50)
    
    # Uygulamayı başlat
    run_app()

main()