#Super  yakni fungsi yang digunakan untuk menggunakan metode atau atribut dari kelas induk, tetapi tidak ingin menuliskan ulang semua kode. Nama super sebenarnya merujuk pada kelas induk yang disebut juga sebagai super class. Kita bisa memanfaatkan konsep ini untuk menghindari kode berulang dan memanfaatkan fungsi yang sudah ada pada kelas induk (super class).
class Mobil:
    def __init__(self, warna, merek, kecepatan):
        self.warna = warna
        self.merek = merek 
        self.kecepatan = kecepatan
        
    def tambah_kecepatan(self):
        self.kecepatan += 10
        
class MobilSport(Mobil):
    def turbo(self):
        self.kecepatan += 50            
        
    def tambah_kecepatan(self):
        super().tambah_kecepatan()  # Memanggil metode tambah_kecepatan() dari kelas induk (Mobil)
        print("Kecepatan anda meningkat! Hati-hati")