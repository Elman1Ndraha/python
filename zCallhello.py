#contoh penggunaan fungsi untuk mencari luas persegi panjang
def mencari_luas_persegi_panjang(panjang, lebar):
    luas_persegi_panjang = panjang*lebar
    return luas_persegi_panjang

nama = "Dicoding Indonesia"


#Bisa juga seperti ini, mengimpor variabel atau fungsi secara spesifik dari suatu modul.
from zCallhello import mencari_luas_persegi_panjang, nama
 
persegi_panjang_pertama = mencari_luas_persegi_panjang(5,10)
print(persegi_panjang_pertama)
 
print(nama)