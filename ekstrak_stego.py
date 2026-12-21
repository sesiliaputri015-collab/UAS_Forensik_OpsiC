from PIL import Image

img = Image.open("02_Salinan_Kerja/invoice_revisi.png")
pixels = img.load()

bits = ""
for y in range(img.height):
    for x in range(img.width):
        r, g, b = pixels[x, y]
        bits += str(r & 1)

chars = [chr(int(bits[i:i+8], 2)) for i in range(0, len(bits), 8)]
decoded = "".join(chars)
secret = decoded.split("###")[0]

print("=== HASIL EKSTRAKSI STEGANOGRAFI ===")
print(secret)

with open("02_Salinan_Kerja/hasil_stego.txt", "w", encoding="utf-8") as f:
    f.write(secret + "\n")
