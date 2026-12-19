# =====================================
# MODUL PENCARIAN DAN TAMPIL DATA
# Anggota 2
# =====================================


def cari_by_nim(data, nim):
    """Mencari mahasiswa berdasarkan NIM.
    Mengembalikan dictionary mahasiswa, atau None jika tidak ditemukan."""
    for mhs in data:
        if mhs["nim"].upper() == nim.strip().upper():
            return mhs
    return None


def tampil_satu(mhs):
    """Menampilkan seluruh atribut satu mahasiswa."""
    gender = "Laki-laki" if mhs["gender"] == "L" else "Perempuan"
    print(f"NIM            : {mhs['nim']}")
    print(f"Nama           : {mhs['nama']}")
    print(f"Alamat         : {mhs['alamat']}")
    print(f"Tanggal lahir  : {mhs['tanggal_lahir']}")
    print(f"Gender         : {gender}")
    print(f"Nomor HP       : {mhs['no_hp']}")
    print(f"Golongan darah : {mhs['gol_darah']}")
    print(f"Tinggi badan   : {mhs['tinggi']} cm")
    print(f"Berat badan    : {mhs['berat']} kg")


def menu_cari_data(data):
    """Menu 4 - Cari Data."""
    print("\n=== CARI DATA MAHASISWA ===")
    nim = input("Masukkan NIM: ")
    mhs = cari_by_nim(data, nim)
    if mhs is not None:
        print("Data mahasiswa ditemukan.")
        tampil_satu(mhs)
    else:
        print("Data mahasiswa tidak tersedia.")


def tampil_semua_data(data):
    """Menu 5 - Tampil Semua Data."""
    print("\n=== DAFTAR MAHASISWA ===")
    if len(data) == 0:
        print("Data mahasiswa masih kosong.")
        return
    for i, mhs in enumerate(data, start=1):
        print(f"Data Mahasiswa ke-{i}")
        print("-" * 40)
        tampil_satu(mhs)
        print()
    print("-" * 40)
    print(f"Jumlah mahasiswa: {len(data)}")