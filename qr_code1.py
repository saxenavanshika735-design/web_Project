import qrcode as qr

qrcode = qr.QRCode(
    version=1,
    error_correction=qr.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

qrcode.add_data("https://www.youtube.com/")
qrcode.make(fit=True)

img = qrcode.make_image(fill_color="red", back_color="white")
img.save("wscube_web.png")

print("QR Code created successfully!")