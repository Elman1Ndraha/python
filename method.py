#Method fungsi yang didefinisikan di dalam kelas dan digunakan untuk melakukan operasi tertentu pada objek atau instance dari kelas tersebut.

"""Method sendiri terbagi menjadi tiga jenis, yaitu:"""
# 1. Object methods: Method yang terkait dengan objek atau instance dari kelas. Ciri dari jenis metode ini adalah adanya parameter self yang merujuk pada objek saat ini yang dibuat.
class Mobil:
    def __init__(self, warna, merek, kecepatan):
        self.warna = warna
        self.merek = merek
        self.kecepatan = kecepatan
        
    def tambah_kecepatan(self, kecepatan_tambah):
        self.kecepatan += 10
        
        
# 2. Static methods adalah fungsi atau method pada sebuah kelas yang bersifat statis. Artinya metode atau fungsi ini bersifat independen dan tidak terikat pada instance kelas. Metode ini dapat dianggap seperti kita membuat fungsi seperti biasa, tetapi didefinisikan dalam kelas. Jadi, ini menjadi perilaku untuk kelas tersebut. Untuk membuat static method, Anda bisa menambahkan dekorator @staticmethod tepat sebelum mendefinisikan fungsi atau metode.
class Mobil:
    def __init__(self, merek,):
        self.merek = merek
        
    @staticmethod
    def intro_mobil():
        print("Ini adalah metode dari kelas mobil")
        
        
Mobil.intro_mobil()
mobil_1 = Mobil("DicodingCar")
mobil_1.intro_mobil()

# 3. Class methods yang termasuk jenis metode cukup spesial dalam Python. Jika object method identik dengan parameter self yang merujuk pada objek, class methodjuga memerlukan sebuah parameter yang merujuk pada kelas.
class Mobil:
    def __init__(self, merek):
        self.merek = merek
        
        
    @classmethod
    def intro_mobil(cls):
            print("Ini adalah metode dari kelas mobil")

Mobil.intro_mobil()
mobil_1 = Mobil("DicodingCar")
mobil_1.intro_mobil()
        
        
#Lanjut inheritance.py        
        
    

