class Mobil:
    pass
#pass digunakan untuk membuat kelas yang belum memiliki isi (supaya tidak error). Kita bisa menambahkan atribut dan metode pada kelas tersebut nanti.

class Mobil:
    #Atribut kelas
    warna = "Merah"
#kalau dipanggil, belum bisa karena belum memanggil class Mobil terlebih dahulu.

class Mobil:
    #Atribut kelas
    warna = "Merah"
mobil_1 = Mobil()


"""Contoh setelah dipanggil:"""    
class Mobil:
    #Atribut kelas
    warna = "Merah\n"
    
mobil_1 = Mobil()
print(mobil_1.warna)

"""Output:  
Merah
"""    
    
#Contoh lain
class Mobil:
    # Atribut
    warna = 'Merah'

mobil_1 = Mobil()
mobil_1.warna = "Biru"
print(mobil_1.warna)

"""
Output:
Biru
"""

#contoh atribut kelas dan atribut instance
class Mobil:
    # Atribut kelas
    warna = 'Merah\n'
    
mobil1 = Mobil()
print(mobil1.warna)

mobil2 = Mobil()
print(mobil2.warna)

#Mengubah atribut kelas
Mobil.warna = "Hitam\n"

print(mobil1.warna)
print(mobil2.warna)

"""Output: 
Merah
Merah                 
Hitam
Hitam
"""    
    