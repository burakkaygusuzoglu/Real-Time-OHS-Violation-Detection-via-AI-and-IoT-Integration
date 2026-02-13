import cv2
from ultralytics import YOLO
import serial
import time
import os
import requests
from datetime import datetime
import threading

TELEGRAM_TOKEN = "KENDİ TOKEN NUMARANIZ"
CHAT_ID = "TELEGRAM CHAT ID"

MODEL_PATH = 'ESP32.pt'
SERIAL_PORT = '/dev/ttyUSB0' 
BAUD_RATE = 115200

GUVEN_ESIGI = 0.45 
GEREKLI_SABIR_LIMITI = 10 

if not os.path.exists('ihlal_fotograflari'):
    os.makedirs('ihlal_fotograflari')

def telegram_gonder_arkaplan(mesaj, resim_yolu):
    try:
        url_mesaj = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
        requests.post(url_mesaj, data={"chat_id": CHAT_ID, "text": mesaj})
        if resim_yolu:
            url_foto = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendPhoto"
            with open(resim_yolu, 'rb') as f:
                requests.post(url_foto, data={"chat_id": CHAT_ID}, files={"photo": f})
        print(f"Telegram Gönderildi: {mesaj}")
    except Exception as e:
        print(f"Telegram Hatası: {e}")

def telegram_tetikle(mesaj, resim_yolu):
    t = threading.Thread(target=telegram_gonder_arkaplan, args=(mesaj, resim_yolu))
    t.start()

print("ESP32 Bağlanıyor...")
arduino = None
try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.1)
    time.sleep(2)
    print("ESP32 Bağlandı!")
except:
    print("ESP32 Yok (Kamera Modu)")

model = YOLO(MODEL_PATH)
cap = cv2.VideoCapture(0)

PENCERE_ADI = "Kutay ISG - Akilli Filtre Modu"
cv2.namedWindow(PENCERE_ADI, cv2.WINDOW_NORMAL)
cv2.resizeWindow(PENCERE_ADI, 800, 600)

alarm_caliyor_mu = False 
son_mesaj_zamani = 0 
MESAJ_ARALIGI = 15 

ihlal_sayaci = 0 
son_ihlal_ismi = ""

print("SİSTEM BAŞLADI")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_small = cv2.resize(frame, (640, 480))
    results = model(frame_small, verbose=False, conf=GUVEN_ESIGI)
    
    anlik_karede_ihlal_var = False
    anlik_isim = ""

    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            ham_isim = model.names[cls_id]
            isim = ham_isim.lower().strip()
            conf = float(box.conf[0])
            
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            if isim == "baretsiz" or isim == "yeleksiz" or "no-helmet" in isim or "no-vest" in isim:
                anlik_karede_ihlal_var = True
                anlik_isim = f"{ham_isim} (%{int(conf*100)})"
                renk = (0, 0, 255)
            else:
                renk = (0, 255, 0)

            cv2.rectangle(frame_small, (x1, y1), (x2, y2), renk, 2)
            cv2.putText(frame_small, ham_isim, (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, renk, 2)

    if anlik_karede_ihlal_var:
        ihlal_sayaci += 1
        son_ihlal_ismi = anlik_isim
    else:
        ihlal_sayaci = 0
        if alarm_caliyor_mu and arduino:
            arduino.write(b'0')
            alarm_caliyor_mu = False

    cv2.putText(frame_small, f"Dogrulama: {ihlal_sayaci}/{GEREKLI_SABIR_LIMITI}", 
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    if ihlal_sayaci >= GEREKLI_SABIR_LIMITI:
        
        if arduino and not alarm_caliyor_mu:
            arduino.write(b'1')
            alarm_caliyor_mu = True

        su_an = time.time()
        if su_an - son_mesaj_zamani > MESAJ_ARALIGI:
            tarih = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            dosya_adi = f"ihlal_fotograflari/{tarih}.jpg"
            
            cv2.imwrite(dosya_adi, frame_small)
            mesaj = f"ONAYLI IHLAL: {son_ihlal_ismi}"
            telegram_tetikle(mesaj, dosya_adi)
            
            son_mesaj_zamani = su_an

    cv2.imshow(PENCERE_ADI, frame_small)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

if arduino:
    arduino.write(b'0')
    arduino.close()

cap.release()
cv2.destroyAllWindows()