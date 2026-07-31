import qrcode
import os

url = "http://127.0.0.1:8000/contact/"  # En développement

img = qrcode.QRCode(
    version=4,
    box_size=10,
    border=4
)

img.add_data(url)
img.make(fit=True)

image = img.make_image(fill_color="black", back_color="white")

os.makedirs("media", exist_ok=True)

image.save("media/qrcode_eliteburo.png")

print("QR Code généré avec succès !")