# ==============================================
# APLIKASI MANAJEMEN DATA MAHASISWA
# ==============================================

# IMPORT FUNGSI DARI MODUL LAIN

from manajemen_data import tambah_data, hapus_data, edit_data

from pencarian_data import menu_cari_data, tampil_semua_data

from gol_darah import rekomendasi_donor_darah

from ulangtahun import menu_ulang_tahun

# ==================================
# DATA MAHASISWA
# ==================================

mahasiswa = [
    {
     
        "NIM": "M001",
        "Nama": "Andi",
        "Alamat": "Solo",
        "Tanggal Lahir": "20-12-2006",
        "Gender": "L",
        "Nomor HP": "081234560001",
        "Golongan Darah": "A",
        "Tinggi Badan": 170,
        "Berat Badan": 63
    },
    {
        "NIM": "M002",
        "Nama": "Budi",
        "Alamat": "Klaten",
        "Tanggal Lahir": "25-12-2006",
        "Gender": "L",
        "Nomor HP": "081234560002",
        "Golongan Darah": "O",
        "Tinggi Badan": 175,
        "Berat Badan": 68
    },
    {
        "NIM": "M003",
        "Nama": "Citra",
        "Alamat": "Sukoharjo",
        "Tanggal Lahir": "03-01-2007",
        "Gender": "P",
        "Nomor HP": "081234560003",
        "Golongan Darah": "A",
        "Tinggi Badan": 160,
        "Berat Badan": 51
    },
    {
        "NIM": "M004",
        "Nama": "Dina",
        "Alamat": "Karanganyar",
        "Tanggal Lahir": "18-12-2006",
        "Gender": "P",
        "Nomor HP": "081234560004",
        "Golongan Darah": "B",
        "Tinggi Badan": 155,
        "Berat Badan": 65
    },
    {
        "NIM": "M005",
        "Nama": "Eko",
        "Alamat": "Boyolali",
        "Tanggal Lahir": "28-12-2006",
        "Gender": "L",
        "Nomor HP": "081234560005",
        "Golongan Darah": "A",
        "Tinggi Badan": 170,
        "Berat Badan": 90
    }
]
# ==================================
# MENU UTAMA
# ==================================

def menu_utama():
    print("=" * 45)
    print("     APLIKASI MANAJEMEN DATA MAHASISWA")
    print("=" * 45)

    print("1. Tambah Data")
    print("2. Hapus Data")
    print("3. Edit Data")
    print("4. Cari Data")
    print("5. Tampil Semua Data")
    print("6. Rekomendasi Donor Darah")
    print("7. Siapa Akan Ulang Tahun?")
    print("8. Exit")

    print("=" * 45)
# ==================================
# PROGRAM UTAMA
# ==================================

def main():

    while True:

        menu_utama()

        pilihan = input("Pilihan menu: ").strip()

        if pilihan == "1":
            tambah_data(mahasiswa)

        elif pilihan == "2":
            hapus_data(mahasiswa)

        elif pilihan == "3":
            edit_data(mahasiswa)

        elif pilihan == "4":
            menu_cari_data(mahasiswa)

        elif pilihan == "5":
            tampil_semua_data(mahasiswa)

        elif pilihan == "6":
            rekomendasi_donor_darah(mahasiswa)

        elif pilihan == "7":
            menu_ulang_tahun(mahasiswa)

        elif pilihan == "8":
            print("\nTerima kasih telah menggunakan aplikasi")
            print("manajemen data mahasiswa.")
            print("\nProgram selesai.")
            break

        else:
            print("\nPilihan tidak valid! Silakan pilih menu 1-8.")

        if pilihan != "8":
            input("\nTekan Enter untuk kembali ke menu...")


# MENJALANKAN PROGRAM

if __name__ == "__main__":
    main()