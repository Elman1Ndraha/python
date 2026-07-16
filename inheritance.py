#Inheritance adalah mekanise pewarisan, di mana satu kelas bisa mewakili metode dan properti dari kelas lain. Kelas yang mewarisi disebut subclass atau child class, sedangkan kelas yang diwarisi disebut superclass atau parent class. Dengan inheritance, kita bisa membuat kelas baru yang memiliki semua fitur dari kelas yang sudah ada, dan kita juga bisa menambahkan fitur baru pada kelas tersebut.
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
        
#MobilSport adalah subclass atau child class yang mewarisi semua atribut dan metode dari kelas Mobil. Kita juga menambahkan metode baru bernama turbo() pada kelas MobilSport yang meningkatkan kecepatan mobil sebesar 50.

#lanjut belajar overide.

"""mobil_sport = MobilSport("Merah", "Ferrari", 200)
print(mobil_sport.warna)  # Output: Merah   """