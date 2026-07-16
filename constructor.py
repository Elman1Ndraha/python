#Pembangun kelas atau class constructor adalah sebuah fungsi khusus dalam Python yang digunakan untuk menentukan nilai atau kondisi awal dari suatu kelas.

class Mobil:
    def __init__(self, warna, merek, kecepatan):
        self.warna = warna
        self.merek = "Toyota"
        self.kecepatan = kecepatan
        
mobil1 = Mobil('Merah', 'Toyota', 160)

print(mobil1.warna)
print(mobil1.merek)
print(mobil1.kecepatan)

#note : lanjut belajar di method.py
