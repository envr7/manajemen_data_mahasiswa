def cari_by_nim(mahasiswa, nim):
    """Mencari mahasiswa berdasarkan NIM.
    Mengembalikan dictionary mahasiswa, atau None jika tidak ditemukan."""
    for mhs in mahasiswa:
        if mhs["NIM"].upper() == nim.strip().upper():
            return mhs
    return None

def tampil_satu(mhs):
    """Menampilkan seluruh atribut satu mahasiswa."""
    gender = "Laki-laki" if mhs["Gender"] == "L" else "Perempuan"
    print(f"NIM            : {mhs['NIM']}")
    print(f"Nama           : {mhs['Nama']}")
    print(f"Alamat         : {mhs['Alamat']}")
    print(f"Tanggal lahir  : {mhs['Tanggal Lahir']}")
    print(f"Gender         : {gender}")
    print(f"Nomor HP       : {mhs['Nomor HP']}")
    print(f"Golongan darah : {mhs['Golongan Darah']}")
    print(f"Tinggi badan   : {mhs['Tinggi Badan']} cm")
    print(f"Berat badan    : {mhs['Berat Badan']} kg")

def menu_cari_data(mahasiswa):
    """Menu 4 - Cari Data."""
    print("\n=== CARI DATA MAHASISWA ===")
    nim = input("Masukkan NIM: ")
    mhs = cari_by_nim(mahasiswa, nim)
    if mhs is not None:
        print("Data mahasiswa ditemukan.")
        tampil_satu(mhs)
    else:
        print("Data mahasiswa tidak tersedia.")

def tampil_semua_data(mahasiswa):
    """Menu 5 - Tampil Semua Data."""
    print("\n=== DAFTAR MAHASISWA ===")
    if len(mahasiswa) == 0:
        print("Data mahasiswa masih kosong.")
        return
    for i, mhs in enumerate(mahasiswa, start=1):
        print(f"Data Mahasiswa ke-{i}")
        print("-" * 40)
        tampil_satu(mhs)
        print()
    print("-" * 40)
    print(f"Jumlah mahasiswa: {len(mahasiswa)}")