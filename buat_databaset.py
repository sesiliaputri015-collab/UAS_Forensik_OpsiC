import os
import sqlite3
import time
from PIL import Image

os.makedirs("01_Bukti_Asli", exist_ok=True)
os.makedirs("02_Salinan_Kerja", exist_ok=True)
os.makedirs("03_Screenshot", exist_ok=True)

# 1. File Email (.eml) - Target: Sesilia Putri Maryanto
eml_content = """Return-Path: <billing-alert@payrol-verify-id.example>
Received: from mail-out.attacker-relay.net (mail-out.attacker-relay.net [185.220.101.44])
        by mx.perusahaan-target.co.id with ESMTPS id 94827104
        for <sesilia.maryanto@perusahaan-target.co.id>; Tue, 10 Nov 2026 09:14:22 +0700 (WIB)
Authentication-Results: mx.perusahaan-target.co.id;
        spf=fail (sender IP is 185.220.101.44) smtp.mailfrom=payrol-verify-id.example;
        dkim=fail reason="signature verification failed";
        dmarc=fail (p=REJECT) header.from=perusahaan-target.co.id
From: "HR & Payroll System" <payroll@perusahaan-target.co.id>
To: "Sesilia Putri Maryanto" <sesilia.maryanto@perusahaan-target.co.id>
Subject: URGENT: Verifikasi Rekap Slip Gaji & Lampiran Revisi November 2026
Date: Tue, 10 Nov 2026 09:14:15 +0700
Message-ID: <20261110021415.8821@payrol-verify-id.example>
MIME-Version: 1.0
Content-Type: text/plain; charset="UTF-8"

Yth. Ibu Sesilia Putri Maryanto,

Terdapat pembaruan data tunjangan November 2026. Mohon segera verifikasi akun Anda melalui portal resmi di bawah ini sebelum pukul 12.00 WIB:
https://login-portal-keuangan.example/auth/verify

Silakan periksa juga rincian kode otorisasi pada gambar lampiran: invoice_revisi.png

Hormat kami,
Divisi Keuangan & SDM
"""
with open("01_Bukti_Asli/phishing_tagihan.eml", "w", encoding="utf-8") as f:
    f.write(eml_content)

# 2. Database SQLite Browser (History)
db_path = "01_Bukti_Asli/History"
if os.path.exists(db_path):
    os.remove(db_path)

conn = sqlite3.connect(db_path)
cur = conn.cursor()
cur.execute("""
CREATE TABLE urls (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    url TEXT NOT NULL,
    title TEXT,
    visit_count INTEGER DEFAULT 0,
    last_visit_time INTEGER NOT NULL
)
""")
cur.executemany(
    "INSERT INTO urls (url, title, visit_count, last_visit_time) VALUES (?, ?, ?, ?)",
    [
        ("https://perusahaan-target.co.id/dashboard", "Portal Internal Perusahaan", 12, 13407214200000000),
        ("https://login-portal-keuangan.example/auth/verify", "Verifikasi Portal Keuangan", 1, 13407214725000000),
        ("https://login-portal-keuangan.example/auth/submit", "Login Berhasil - Redirect", 1, 13407214755000000),
    ]
)
conn.commit()
conn.close()

# 3. Gambar dengan LSB Steganography (invoice_revisi.png)
img = Image.new("RGB", (300, 150), color=(240, 244, 248))
pixels = img.load()
secret_msg = "C2_SERVER=185.220.101.44:8443 | KEY=STG-2026-X99 | TARGET=rekap_gaji_2026.txt###"
binary_msg = "".join(format(ord(c), "08b") for c in secret_msg)

idx = 0
for y in range(img.height):
    for x in range(img.width):
        if idx < len(binary_msg):
            r, g, b = pixels[x, y]
            r = (r & ~1) | int(binary_msg[idx])
            pixels[x, y] = (r, g, b)
            idx += 1

img.save("01_Bukti_Asli/invoice_revisi.png")

# 4. File Beranomali Timestamp / Timestomping (rekap_gaji_2026.txt)
doc_path = "01_Bukti_Asli/rekap_gaji_2026.txt"
with open(doc_path, "w", encoding="utf-8") as f:
    f.write("LOG EKSPOR DATA KEUANGAN\nGenerated_Timestamp: 2026-11-10 09:22:10 WIB\nStatus: EXFILTRATED\n")

fake_epoch = time.mktime((2024, 1, 15, 8, 0, 0, 0, 0, 0))
os.utime(doc_path, (fake_epoch, fake_epoch))

print("Selesai! Dataset atas nama Sesilia Putri Maryanto sudah dibuat di 01_Bukti_Asli.")