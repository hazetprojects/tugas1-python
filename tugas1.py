print("===========Program Perhitungan Gaji Karyawan PT Dingin Damai============")

#input data

nama = input("Masukkan Nama Karyawan : ")
golongan = int(input("Golongan jabatan (1 / 2 / 3) : "))
pendidikan = input("Pendidikan (SMA / D1 / D3 / S1) : ")
jam_kerja = int(input("masukkan jam kerja : "))

#gaji pokok

gaji_pokok = 300000

#tunjangan jabatan

if golongan == 1:
    tunjangan_jabatan = 0.05 * gaji_pokok

elif golongan == 2:
    tunjangan_jabatan = 0.10 * gaji_pokok

elif golongan == 3: 
    tunjangan_jabatan = 0.15 * gaji_pokok

else:
    tunjangan_jabatan = 0

#tunjangan pendidikan 

if pendidikan == "SMA":
    tunjangan_pendidikan = 0.025 * gaji_pokok

elif pendidikan == "D1":
    tunjangan_pendidikan = 0.05 * gaji_pokok

elif pendidikan == "D3":
    tunjangan_pendidikan = 0.20 * gaji_pokok

elif pendidikan == "S1":
    tunjangan_pendidikan = 0.30 * gaji_pokok

else:
    tunjangan_pendidikan = 0


#honor lembur
if jam_kerja > 8:
    lembur = (jam_kerja - 8) * 3500

else:
    lembur = 0

#total gaji

total_gaji = gaji_pokok + tunjangan_jabatan + tunjangan_pendidikan + lembur

#output

print("\n===Hasil Perhitungan===")
print("Karyawan Yang bernama : ", nama)
print("Honor yang diterima")
print("Tunjangan Jabatan : Rp ", tunjangan_jabatan)
print("Tunjangan pendidikan : Rp ", tunjangan_pendidikan)
print("Tunjangan Lembur : Rp ", lembur)
print("==========================")
print("Total gaji : Rp ", total_gaji)


