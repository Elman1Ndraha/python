#Atribut kelas adalah jenis atribut yang melekat pada kelas sehingga menjadi bawaan ketika membuat sebuah instance.

class Mobil:
    #Atribut kelas
    warna = "Merah"
    
    
mobil1 = Mobil()
print(mobil1.warna)


#Atribut instance atau atribut objek adalah atribut yang terkait dengan instance atau objek itu sendiri, bukan kelas.
class Mobil:
    #Atribut instance
    def __init__(self, warna):
        self.warna = 'warna'
        
mobil1 = Mobil("Merah")
print(mobil1.warna)

"""Untuk membuat atribut instance, kita perlu membuat atribut tersebut melalui class constructor."""
#Note : lanjut belajar di constructor.py