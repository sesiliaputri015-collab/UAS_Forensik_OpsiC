from PIL import Image, ImageDraw

# Buat gambar berlatar putih dengan desain kotak & teks invoice yang tampak wajar
img = Image.new("RGB", (480, 260), color=(250, 252, 255))
draw = ImageDraw.Draw(img)

# Header biru tua & garis pembatas
draw.rectangle([0, 0, 480, 52], fill=(24, 58, 105))
draw.text((18, 18), "INVOICE REVISI - DIVISI KEUANGAN", fill=(255, 255, 255))
draw.rectangle([16, 68, 464, 240], outline=(180, 195, 215), width=2)
draw.text((28, 84), "Kepada : Sesilia Putri Maryanto", fill=(30, 40, 55))
draw.text((28, 108), "No. Dok: INV-REV-2026/1109", fill=(30, 40, 55))
draw.text((28, 132), "Status : Menunggu Validasi Lampiran", fill=(180, 45, 45))
draw.line([(28, 160), (450, 160)], fill=(200, 210, 225), width=1)
draw.text((28, 176), "Total Rekonsiliasi : Rp 14.850.000,-", fill=(20, 30, 45))
draw.text((28, 204), "Catatan: Gunakan portal verifikasi resmi.", fill=(90, 105, 125))

# Sisipkan pesan rahasia LSB yang sama pada kanal Merah (R)
pixels = img.load()
secret = "C2_SERVER=185.220.101.44:8443 | KEY=STG-2026-X99 | TARGET=rekap_gaji_2026.txt###"
bits = "".join(format(ord(c), "08b") for c in secret)

idx = 0
for y in range(img.height):
    for x in range(img.width):
        if idx < len(bits):
            r, g, b = pixels[x, y]
            r = (r & ~1) | int(bits[idx])
            pixels[x, y] = (r, g, b)
            idx += 1

img.save("01_Bukti_Asli/invoice_revisi.png")
img.save("02_Salinan_Kerja/invoice_revisi.png")
print("Berhasil! invoice_revisi.png sekarang bergambar dokumen invoice & tetap menyimpan payload LSB.")
