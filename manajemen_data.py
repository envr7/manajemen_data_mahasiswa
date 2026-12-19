from datetime import datetime

def cari_nim(mahasiswa, nim):
    for mhs in mahasiswa:
        if mhs["NIM"].lower() == nim.lower():
            return mhs
    return None               

def input_teks(label):
    while True:
        nilai = input(label + " : ").strip()
        if nilai != "":
            return nilai
        print(label, "tidak boleh kosong.")


def input_tanggal(label):
    while True:
        nilai = input(label + " (DD-MM-YYYY) : ").strip()
        try:
            datetime.strptime(nilai, "%d-%m-%Y")
            return nilai
        except ValueError:
            print("Format tanggal salah. Contoh: 20-12-2006")


def input_gender():
    while True:
        nilai = input("Gender (L/P) : ").strip().upper()
        if nilai == "L" or nilai == "P":
            return nilai
        print("Gender hanya boleh L atau P.")


def input_nomor_hp():
    while True:
        nilai = input("Nomor HP : ").strip()
        if nilai.isdigit() and len(nilai) >= 10:
            return nilai
        print("Nomor HP harus berupa angka minimal 10 digit.")

def input_golongan_darah():
    while True:
        nilai = input("Golongan darah : ").strip().upper()
        if nilai in ["A", "B", "AB", "O"]:
            return nilai
        print("Golongan darah hanya boleh A, B, AB, atau O.")

def input_angka_positif(label):
    while True:
        try:
            nilai = int(input(label + " : "))
            if nilai > 0:
                return nilai
            print(label, "harus lebih dari 0.")
        except ValueError:
            print(label, "harus berupa angka.")

def tambah_data(mahasiswa):
    print("\n=== TAMBAH DATA MAHASISWA ===")

    while True:                                  
        nim = input_teks("NIM")
        if cari_nim(mahasiswa, nim) is None:
            break
        print("NIM sudah terdaftar, gunakan NIM lain.")

    mhs = {}
    mhs["NIM"] = nim
    mhs["Nama"] = input_teks("Nama")
    mhs["Alamat"] = input_teks("Alamat")
    mhs["Tanggal Lahir"] = input_tanggal("Tanggal lahir")
    mhs["Gender"] = input_gender()
    mhs["Nomor HP"] = input_nomor_hp()
    mhs["Golongan Darah"] = input_golongan_darah()
    mhs["Tinggi Badan"] = input_angka_positif("Tinggi badan (cm)")
    mhs["Berat Badan"] = input_angka_positif("Berat badan (kg)")

    mahasiswa.append(mhs)             
    print("Data mahasiswa berhasil ditambahkan.")

def hapus_data(mahasiswa):
    print("\n=== HAPUS DATA MAHASISWA ===")
    nim = input("Masukkan NIM: ").strip()
    mhs = cari_nim(mahasiswa, nim)

    if mhs is None:
        print("Data dengan NIM", nim, "tidak ditemukan.")
        return

    print("Data ditemukan.")
    print("NIM  :", mhs["NIM"])
    print("Nama :", mhs["Nama"])

    while True:
        yakin = input("Yakin ingin menghapus data? (y/n): ").strip().lower()
        if yakin == "y" or yakin == "n":
            break
        print("Jawab dengan y atau n.")

    if yakin == "y":
        mahasiswa.remove(mhs)
        print("Data mahasiswa berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")

def edit_data(mahasiswa):
    print("\n=== EDIT DATA MAHASISWA ===")
    nim = input("Masukkan NIM: ").strip()
    mhs = cari_nim(mahasiswa, nim)

    if mhs is None:
        print("Data dengan NIM", nim, "tidak ditemukan.")
        return

    print("Data ditemukan.")
    print("Nama lama      :", mhs["Nama"])
    print("Alamat lama    :", mhs["Alamat"])
    print("Tanggal lahir  :", mhs["Tanggal Lahir"])
    print("Gender         :", mhs["Gender"])
    print("Nomor HP lama  :", mhs["Nomor HP"])
    print("Golongan darah :", mhs["Golongan Darah"])
    print("Tinggi badan   :", mhs["Tinggi Badan"], "cm")
    print("Berat badan    :", mhs["Berat Badan"], "kg")

    print("\nMasukkan data baru (NIM tidak bisa diubah):")
    mhs["Nama"] = input_teks("Nama")
    mhs["Alamat"] = input_teks("Alamat")
    mhs["Tanggal Lahir"] = input_tanggal("Tanggal lahir")
    mhs["Gender"] = input_gender()
    mhs["Nomor HP"] = input_nomor_hp()
    mhs["Golongan Darah"] = input_golongan_darah()
    mhs["Tinggi Badan"] = input_angka_positif("Tinggi badan (cm)")
    mhs["Berat Badan"] = input_angka_positif("Berat badan (kg)")
    print("Data mahasiswa berhasil diperbarui.")