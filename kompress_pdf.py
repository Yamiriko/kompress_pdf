import os
import subprocess
import re
import sys

# ===============================
# CEK GHOSTSCRIPT
# ===============================
def check_ghostscript():
    try:
        subprocess.run(["gswin64c", "-version"], 
                       stdout=subprocess.PIPE, 
                       stderr=subprocess.PIPE,
                       check=True)
    except:
        print("Ghostscript tidak terdeteksi!")
        print("Pastikan sudah terinstall dan PATH sudah benar.")
        sys.exit()


# ===============================
# PROGRESS BAR TERMINAL
# ===============================
def show_progress(percent):
    bar_length = 40
    filled = int(bar_length * percent // 100)
    bar = "█" * filled + "-" * (bar_length - filled)
    print(f"\rProgress: |{bar}| {percent}%", end="", flush=True)


# ===============================
# KOMPRESS PDF DENGAN GHOSTSCRIPT
# ===============================
def compress_pdf(input_path, output_path, level):

    # Mapping berdasarkan persentase
    if level <= 20:
        quality = "/screen"     # sangat kecil (72 DPI)
    elif level <= 50:
        quality = "/ebook"      # sedang (150 DPI)
    elif level <= 80:
        quality = "/printer"    # bagus (300 DPI)
    else:
        quality = "/default"    # hampir asli

    command = [
        "gswin64c",
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        f"-dPDFSETTINGS={quality}",
        "-dNOPAUSE",
        "-dBATCH",
        "-dQUIET",
        "-dProgress",
        f"-sOutputFile={output_path}",
        input_path
    ]

    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True
    )

    for line in process.stdout:
        match = re.search(r"Page\s+(\d+)", line)
        if match:
            page = int(match.group(1))
            percent = min(page * 5, 100)  # estimasi kasar
            show_progress(percent)

    process.wait()
    show_progress(100)
    print()


# ===============================
# PROGRAM UTAMA
# ===============================
def main():

    check_ghostscript()

    print("=" * 60)
    print("PROGRAM KOMPRESS PDF - GHOSTSCRIPT VERSION")
    print("=" * 60)
    print("Penjelasan Persentase:")
    print("0%   = Kompress maksimal (kualitas rendah, ukuran sangat kecil)")
    print("50%  = Kompress sedang (cukup jelas untuk dibaca)")
    print("100% = Hampir tanpa kompress")
    print("=" * 60)

    # Input persen
    while True:
        try:
            persen = int(input("Masukkan persentase kompress (0-100): "))
            if 0 <= persen <= 100:
                break
            else:
                print("Masukkan angka antara 0 - 100!")
        except:
            print("Harus berupa angka!")

    # Setup folder
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_folder = os.path.join(base_dir, "pdf_mentah")
    output_folder = os.path.join(base_dir, "pdf_kompress")

    os.makedirs(input_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)

    files = [f for f in os.listdir(input_folder) if f.lower().endswith(".pdf")]

    if not files:
        print("\nTidak ada file PDF di folder pdf_mentah.")
        return

    print("\nDaftar File PDF:")
    for i, file in enumerate(files, start=1):
        print(f"{i}. {file}")

    # Pilih file
    while True:
        pilihan = input("\nMasukkan nomor file (contoh: 1,3): ")
        try:
            nomor_list = [int(x.strip()) for x in pilihan.split(",")]
            if all(1 <= n <= len(files) for n in nomor_list):
                break
            else:
                print("Nomor tidak valid!")
        except:
            print("Format salah! Gunakan contoh: 1,3")

    print("\nMemulai proses kompress...\n")

    for nomor in nomor_list:
        file = files[nomor - 1]
        input_path = os.path.join(input_folder, file)
        nama_file = os.path.splitext(file)[0]

        output_name = f"{nama_file}_kompress.pdf"
        output_path = os.path.join(output_folder, output_name)

        counter = 1
        while os.path.exists(output_path):
            output_name = f"{nama_file}_kompress_{counter}.pdf"
            output_path = os.path.join(output_folder, output_name)
            counter += 1

        print(f"Mengkompress: {file}")
        try:
            compress_pdf(input_path, output_path, persen)
            print(f"✔ Berhasil -> {output_name}\n")
        except Exception as e:
            print(f"✘ Gagal: {e}")

    print("Semua proses selesai.")


if __name__ == "__main__":
    main()