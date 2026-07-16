"""ernary operators dibangun dengan menempatkan "blok kode jika benar" pada posisi awal, lalu diikuti oleh "if statement" serta "kondisi"-nya. Kemudian "else statement" ditempatkan di akhir beserta dengan "blok kode jika salah"."""

lulus = True
print("Selamat! Anda lulus.\n") if lulus else print("Maaf, Anda tidak lulus.")

#contoh lain
lulus = True
if lulus:
    print("Selamat\n") 
else:
    print("Perbaiki")
    
#contoh lain

lulus = True
kelulusan = ("Perbaiki, Anda belum lulus.","Selamat, Anda lulus!")[lulus]
print(kelulusan)