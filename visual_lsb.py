from PIL import Image

img = Image.open("02_Salinan_Kerja/invoice_revisi.png").convert("RGB")
px = img.load()
vis = Image.new("RGB", (img.width, img.height))
vpx = vis.load()

for y in range(img.height):
    for x in range(img.width):
        r, g, b = px[x, y]
        vpx[x, y] = (255 if (r & 1) else 0, 255 if (g & 1) else 0, 255 if (b & 1) else 0)

vis.save("03_Screenshot/05a_visualisasi_lsb_baru.png")
print("Berhasil membuat 05a_visualisasi_lsb_baru.png:", vis.size)
