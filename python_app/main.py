import face_recognition
import cv2
import serial
import time
import sys



print("--- System startup ---")

# 1. Проверка камеры
video_capture = cv2.VideoCapture(0)
if not video_capture.isOpened():
    print("ERROR: Failed to open camera!")
    sys.exit()
print("Camera found.")

# 2. Проверка порта
try:
    # Замени COM3 на свой из Диспетчера устройств!
    ser = serial.Serial('COM3', 115200, timeout=1)
    print("Connection with STM32 established.")
except Exception as e:
    print(f"WARNING: STM32 is not connected ({e}). Working without the hardware.")
    ser = None

# 3. Загрузка фото
try:
    owner_image = face_recognition.load_image_file("owner.jpg")
    owner_encoding = face_recognition.face_encodings(owner_image)[0]
    print("Reference photo loaded.")
except Exception as e:
    print(f"ERROR: Failed to read owner.jpg ({e})")
    sys.exit()

print("Starting scan... Press 'q' to exit.")

while True:
    ret, frame = video_capture.read()
    if not ret:
        print("Signal lost from camera.")
        break

    # Обработка кадра
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame, face_locations)

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces([owner_encoding], face_encoding)
        if True in matches:
            print("Face recognized! Opening...")
            if ser:
                ser.write(b'1')
            time.sleep(2)

    cv2.imshow('Video', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()