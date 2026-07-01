import qrcode

url = "https://www.codiacademy.com.br/cantina/"

img = qrcode.make(url)

img.save("qrcode_cantina.png")

print("QR Code criado!")