import cv2
import numpy as np
import os

# Kullanıcıya işlem sor
mode = input("İşlem seçin (encode/decode): ").strip().lower()

if mode == "encode":
    # Orijinal görseli seç
    filename = input("Encode edilecek görüntünün adını girin (örn: ornek.png): ").strip()

    if not os.path.exists(filename):
        print("❌ Dosya bulunamadı!")
        exit()

    # Şifre belirle
    try:
        SECRET_KEY = int(input("Bir şifre belirleyin (sayı): ").strip())
    except ValueError:
        print("❌ Hatalı giriş! Şifre sadece sayı olmalıdır.")
        exit()

    # Görüntüyü oku
    img = cv2.imread(filename)

    # XOR ile şifrele
    encoded_img = cv2.bitwise_xor(img, SECRET_KEY)

    # Encode edilmiş görseli kaydet
    cv2.imwrite("encoded.png", encoded_img)

    # Şifreyi dosyaya kaydet
    with open("encoded.key", "w") as f:
        f.write(str(SECRET_KEY))

    print("✅ Encode işlemi tamamlandı. 'encoded.png' ve 'encoded.key' oluşturuldu.")

elif mode == "decode":
    # Encode edilmiş görseli seç
    filename = input("Decode edilecek görüntünün adını girin (örn: encoded.png): ").strip()

    if not os.path.exists(filename):
        print("❌ Dosya bulunamadı!")
        exit()

    # Encode sırasında kaydedilmiş şifreyi oku
    if not os.path.exists("encoded.key"):
        print("❌ Şifre dosyası (encoded.key) bulunamadı!")
        exit()

    with open("encoded.key", "r") as f:
        saved_key = int(f.read().strip())

    # Kullanıcıdan şifreyi al
    try:
        SECRET_KEY = int(input("Şifreyi girin: ").strip())
    except ValueError:
        print("❌ Hatalı giriş! Şifre sadece sayı olmalıdır.")
        exit()

    # Şifre doğru mu kontrol et
    if SECRET_KEY != saved_key:
        print("❌ Yanlış şifre! Görüntü decode edilemez.")
        exit()

    # Görüntüyü oku
    enc = cv2.imread(filename)

    # XOR ile çözümle
    decoded_img = cv2.bitwise_xor(enc, SECRET_KEY)

    # Kaydet
    cv2.imwrite("decoded.png", decoded_img)
    print("✅ Decode işlemi tamamlandı. 'decoded.png' kaydedildi.")

    # Görüntüyü göster
    cv2.imshow("Decoded Image", decoded_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

else:
    print("❌ Geçersiz seçim. 'encode' veya 'decode' yazmalısınız.")
