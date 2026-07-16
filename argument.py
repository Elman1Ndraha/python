#Keyword argument adalah cara untuk memberikan nilai pada parameter fungsi dengan menyebutkan nama parameter saat memanggil fungsi. Dengan menggunakan keyword argument, kita dapat memberikan nilai pada parameter dalam urutan yang berbeda dari definisi fungsi.
def mencari_luas_persegi_panjang(panjang,lebar):
    luas_persegi_panjang = panjang*lebar
    return luas_persegi_panjang

persegi_panjang_pertama = mencari_luas_persegi_panjang(panjang=5, lebar=10)
print(persegi_panjang_pertama)

"""Output:
50
"""

#positional argument adalah cara untuk memberikan nilai pada parameter fungsi dengan menyebutkan nilai secara langsung tanpa menyebutkan nama parameter. Dengan menggunakan positional argument, kita harus memberikan nilai pada parameter sesuai dengan urutan yang telah definisikan dalam fungsi.
def mencari_luas_persegi_panjang(panjang,lebar):
    luas_persegi_panjang = panjang*lebar
    return luas_persegi_panjang

persegi_panjang_pertama = mencari_luas_persegi_panjang(5, 10)
print(persegi_panjang_pertama)

"""Output:
50
"""