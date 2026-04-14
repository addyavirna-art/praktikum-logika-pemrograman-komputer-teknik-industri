print("===================================")
print("     APLIKASI PEMESANAN TIKET      ")
print("          PESAWAT SEDERHANA        ")
print("===================================\n")

##Input Data Pemesan
nama = input("Masukkan Nama Pemesan         : ")
nik = input("Masukkan NIK                  : ")
alamat = input("Masukkan Alamat              : ")
no_hp = input("Masukkan No HP               : ")

##Pilihan Maskapai
print("\nPilih Maskapai:")
print("1. Garuda Indonesia")
print("2. Lion Air")
print("3. Citilink")
maskapai_pilihan = input("Masukkan Pilihan (1/2/3): ")

##Pilihan Tujuan
print("\nPilih Tujuan:")
print("1. Jakarta - Surabaya")
print("2. Jakarta - Medan")
print("3. Jakarta - Bali")
tujuan_pilihan = input("Masukkan Pilihan (1/2/3): ")

##Pilihan Kelas
print("\nPilih Kelas:")
print("1. Ekonomi")
print("2. Bisnis")
kelas_pilihan = input("Masukkan Pilihan (1/2): ")

##Harga Dasar Berdasarkan Tujuan
harga_tujuan = 0
if tujuan_pilihan == '1':
    tujuan = "Jakarta - Surabaya"
    harga_tujuan = 700000
elif tujuan_pilihan == '2':
    tujuan = "Jakarta - Medan"
    harga_tujuan = 900000
elif tujuan_pilihan == '3':
    tujuan = "Jakarta - Bali"
    harga_tujuan = 850000
else:
    tujuan = "Tidak valid"
    harga_tujuan = 0

##Maskapai
maskapai = ""
if maskapai_pilihan == '1':
    maskapai = "Garuda Indonesia"
elif maskapai_pilihan == '2':
    maskapai = "Lion Air"
elif maskapai_pilihan == '3':
    maskapai = "Citilink"
else:
    maskapai = "Tidak valid"

##Harga Kelas
kelas = ""
if kelas_pilihan == '1':
    kelas = "Ekonomi"
    harga_kelas = 1.0
elif kelas_pilihan == '2':
    kelas = "Bisnis"
    harga_kelas = 1.5
else:
    kelas = "Tidak valid"
    harga_kelas = 0

##Total Harga
total_harga = harga_tujuan * harga_kelas

##Output Struk
print("\n========== STRUK PEMESANAN ==========")
print("Nama Pemesan      :", nama)
print("NIK               :", nik)
print("Alamat            :", alamat)
print("No HP             :", no_hp)
print("Maskapai          :", maskapai)
print("Tujuan            :", tujuan)
print("Kelas             :", kelas)
print("Total Harga       : Rp", int(total_harga))
print("=====================================")
