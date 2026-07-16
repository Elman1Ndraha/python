#Docstring adalah akronim dari documentation string, bertujuan untuk membuat dokumentasi terhadap fungsi yang dibuat. Docstring biasanya digunakan untuk menjelaskan fungsi, parameter, dan nilai kembali dari sebuah fungsi. Docstring ditulis di dalam tanda kutip tiga (""") dan ditempatkan tepat setelah definisi fungsi.

#Contoh penggunaan docstring pada fungsi mencari_luas_persegi_panjang
def mencari_luas_persegi_panjang(panjang,lebar):
        """
    Fungsi ini digunakan untuk menghitung luas persegi panjang.

    Args:
        panjang (int): Panjang persegi panjang.
        lebar (int): Lebar persegi panjang.

    Returns:
        int: Luas persegi panjang hasil perhitungan.
    """
        luas_persegi_panjang = panjang*lebar
        return luas_persegi_panjang

persegi_panjang_pertama = mencari_luas_persegi_panjang(5,10)
print(persegi_panjang_pertama)

"""
Output:
50
"""

