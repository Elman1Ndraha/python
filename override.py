#Override Ketika kita membuat metode baru di kelas turunan (kelas baru) dengan nama yang sama seperti metode di kelas induk, itu akan menyebabkan metode baru menimpa (override) metode pada kelas induk.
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
        self.kecepatan += 20    
        
        
#Lanjut ke super.py
        