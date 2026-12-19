berat_badan = 0
tinggi_badan = 0
bmi = 0

def hitung_bmi(berat_badan, tinggi_badan):
    bmi = berat_badan / ((tinggi_badan / 100) ** 2)

    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 22.9:
        return "Ideal"
    elif 23 <= bmi < 24.9:
        return "Overweight"
    else:
        return "Obesitas"

def rekomendasi_donor_darah(mahasiswa):
    if not mahasiswa:
        print("Data mahasiswa kosong. Silakan tambahkan data terlebih dahulu.")
        return

    golongan_dicari = input("Masukkan golongan darah yang dicari (A, B, AB, O): ").upper().strip()
    if golongan_dicari not in ["A", "B", "AB", "O"]:
        print("golongan darah tidak valid")
        return

    calon = []

    for mhs in mahasiswa:
        status_bb = hitung_bmi(mhs["Berat Badan"], mhs["Tinggi Badan"])
        if mhs["Golongan Darah"].upper() == golongan_dicari and status_bb == "Ideal":
            calon.append((mhs, status_bb))

    if not calon:
        print(f"Tidak ada mahasiswa dengan golongan darah {golongan_dicari} dan BMI Ideal.")
    else:
        for i, (mhs, status_bb) in enumerate(calon, start=1):
            print(f"{i}. Nama: {mhs['Nama']}")
            print(f" NIM: {mhs['NIM']}")
            print(f" Gender: {mhs['Gender']}")
            print(f" Golongan Darah: {mhs['Golongan Darah']}")       
            print(f" Berat Badan: {mhs['Berat Badan']} kg")
            print(f" Tinggi Badan: {mhs['Tinggi Badan']} cm")
            print(f" Status BB: {status_bb}")
            print(f" Nomor HP: {mhs['Nomor HP']}\n")

        print("-" * 45)
        print(f"Jumlah mahasiswa dengan golongan darah {golongan_dicari} dan BMI Ideal: {len(calon)}")

    print("Kelayakan donor darah harus dikonfirmasi oleh tenaga medis terlebih dahulu")

