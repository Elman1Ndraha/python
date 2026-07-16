#variabel global adalah variabel yang dideklarasikan di luar fungsi dan dapat diakses dari dalam fungsi. Variabel global dapat digunakan untuk menyimpan data yang dibutuhkan oleh beberapa fungsi dalam program.
a = 10

def add(b):
    result = a+b
    return result

bilanganPertama = add(20)
print(bilanganPertama)

"""
Output:
30
"""
    