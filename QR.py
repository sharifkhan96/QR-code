import qrcode

# teext or URL you want to encode
data = "https://example.com"

# create QR code instance
qr = qrcode.QRCode(
    version=1,  # size (1 smallest, up to 40 larger)
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

# here, add data
qr.add_data(data)
qr.make(fit=True)

# create image
img = qr.make_image(fill_color="black", back_color="white")

# save the file
img.save("qrcode_basic.png")

print("QR code saved as qrcode_basic.png")
