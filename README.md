# 📦 PDF Compressor (Ghostscript Version)

Program Python untuk mengkompress file PDF secara efektif menggunakan Ghostscript.

Berbeda dengan metode kompress biasa, program ini benar-benar mengecilkan ukuran PDF dengan menurunkan resolusi gambar di dalam file (sangat efektif untuk PDF hasil scan).

---

## ✨ Fitur Utama

- ✅ Input persentase kompress (0–100%)
- ✅ Penjelasan arti persentase langsung di terminal
- ✅ Otomatis membaca file dari folder `pdf_mentah`
- ✅ Pilih file berdasarkan nomor (bisa lebih dari satu)
- ✅ Progress bar 0–100% saat proses kompress
- ✅ Hasil disimpan di folder `pdf_kompress`
- ✅ Nama otomatis ditambahkan `_kompress`
- ✅ Jika nama sudah ada → otomatis jadi `_kompress_1`, `_kompress_2`, dst
- ✅ Folder otomatis dibuat jika belum ada

---

## 📂 Struktur Folder Project

Pastikan struktur folder seperti berikut:

```
projek_pdf/
│
├── kompress_pdf.py
├── pdf_mentah/
└── pdf_kompress/
```

Letakkan file PDF yang ingin dikompress di dalam folder:

```
pdf_mentah/
```

Hasil kompress akan otomatis tersimpan di:

```
pdf_kompress/
```

---

## 🛠 Requirements

### 1️⃣ Python

Gunakan Python 3.8 atau lebih baru.

Cek versi Python:

```
python --version
```

---

### 2️⃣ Ghostscript (WAJIB)

Program ini menggunakan Ghostscript untuk kompress PDF secara optimal.

Download dari website resmi:

👉 https://ghostscript.com/releases/gsdnld.html

Setelah install, pastikan Ghostscript sudah terdeteksi di sistem:

```
gswin64c -version
```

Jika muncul versi Ghostscript → berarti instalasi berhasil.

Jika tidak terdeteksi:
- Pastikan Ghostscript sudah ditambahkan ke PATH
- Restart CMD / Terminal

---

## 🚀 Cara Menjalankan Program

Masuk ke folder project, lalu jalankan:

```
python kompress_pdf.py
```

Program akan:

1. Menampilkan penjelasan arti persentase kompress
2. Meminta input persentase (0–100)
3. Menampilkan daftar file PDF dalam folder `pdf_mentah`
4. Meminta kamu memilih file berdasarkan nomor
5. Memproses kompress dengan progress bar
6. Menyimpan hasil di folder `pdf_kompress`

---

## 🎯 Arti Persentase Kompress

| Persentase | Hasil |
|------------|--------|
| 0%         | Kompress maksimal (ukuran sangat kecil, kualitas rendah) |
| 20%        | Sangat kecil (cocok untuk kirim WhatsApp) |
| 50%        | Kompress sedang |
| 70–80%     | Kualitas bagus untuk arsip / cetak |
| 100%       | Hampir tanpa kompress |

---

## 📊 Contoh Perbandingan Ukuran

Misalnya file scan berukuran 20MB:

| Persentase | Perkiraan Hasil |
|------------|------------------|
| 20%        | 2–4MB |
| 50%        | 5–8MB |
| 80%        | 12–15MB |

Catatan: hasil tergantung isi PDF dan resolusi gambar di dalamnya.

---

## ⚠ Catatan Penting

- Program ini sangat efektif untuk PDF hasil scan (berbasis gambar).
- Untuk PDF berbasis teks (misalnya export dari Word), pengurangan ukuran mungkin tidak terlalu signifikan.
- Jangan gunakan 0% jika ingin kualitas tetap tajam untuk dicetak.
- Pastikan Ghostscript sudah benar-benar terinstall dan terdeteksi.

---

## 📌 Troubleshooting

### ❌ Ghostscript tidak terdeteksi

Solusi:
- Install ulang Ghostscript
- Tambahkan folder `bin` Ghostscript ke PATH
- Restart terminal

---

## 📜 License

Free to use and modify.  
Silakan gunakan, kembangkan, dan bagikan kembali.

---

## 👨‍💻 Author

**Jean Riko Kurniawan Putra, S.Kom., M.Kom., C.Pro**  
Lecturer | Information Systems | Software Developer  
Made with ❤️ using Python & Ghostscript  
Open source for everyone 🚀