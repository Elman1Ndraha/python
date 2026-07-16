"""ARGUMENT DAN PARAMETER"""

#Positional-or-Keyword Argument adalah cara untuk memberikan nilai pada parameter fungsi dengan menyebutkan nilai secara langsung tanpa menyebutkan nama parameter. Dengan menggunakan Positional-or-Keyword Argument, kita dapat memberikan nilai pada parameter dalam urutan yang berbeda dari definisi fungsi, tetapi kita harus memastikan bahwa nilai yang diberikan sesuai dengan tipe data yang diharapkan oleh parameter tersebut.

def greeting(nama, pesan):
    return "Halo, " + nama + "! " + pesan

print(greeting("Dicoding", "Selamat pagi!\n"))
print(greeting(pesan="Selamat sore!", nama="Dicoding"))

"""
Output:
Halo, Dicoding! Selamat pagi!
Halo, Dicoding! Selamat sore!
"""

#Positional-Only Argument adalah cara untuk memberikan nilai pada parameter fungsi dengan menyebutkan nilai secara langsung tanpa menyebutkan nama parameter. Dengan menggunakan Positional-Only Argument, kita harus memberikan nilai pada parameter sesuai dengan urutan yang telah definisikan dalam fungsi, dan kita tidak dapat memberikan nilai pada parameter dengan menyebutkan nama parameter saat memanggil fungsi.

def penjumlahan(a, b, /):
    return a + b

print(penjumlahan(8, 50))

"""
Output:
58
"""

#Keyword-Only Argument adalah cara untuk memberikan nilai pada parameter fungsi dengan menyebutkan nama parameter saat memanggil fungsi. Dengan menggunakan Keyword-Only Argument, kita harus memberikan nilai pada parameter dengan menyebutkan nama parameter saat memanggil fungsi, dan kita tidak dapat memberikan nilai pada parameter dengan menyebutkan nilai secara langsung tanpa menyebutkan nama parameter.
def greeting(*, nama, pesan):
    return "Halo, " + nama + "! " + pesan

print(greeting(pesan="Selamat sore!",nama="Dicoding"))

"""
Output:
Halo, Dicoding! Selamat sore!
"""

#Var-positional Argument adalah cara untuk memberikan nilai pada parameter fungsi dengan menyebutkan nilai secara langsung tanpa menyebutkan nama parameter. Dengan menggunakan Var-positional Argument, kita dapat memberikan nilai pada parameter dalam jumlah yang tidak terbatas, dan nilai tersebut akan disimpan dalam bentuk tuple.
def hitung_total(*args):
    print(type(args))
    total = sum(args)
    return total

print(hitung_total(1, 2, 3))

"""
Output:
<class 'tuple'>
6
"""

#var-keyword Argument adalah cara untuk memberikan nilai pada parameter fungsi dengan menyebutkan nama parameter saat memanggil fungsi. Dengan menggunakan var-keyword Argument, kita dapat memberikan nilai pada parameter dalam jumlah yang tidak terbatas, dan nilai tersebut akan disimpan dalam bentuk dictionary.
def cetak_info(**kwargs):
    info = ""
    for key, value in kwargs.items():
        info += key + ': ' + value + ", "
    return info

print(cetak_info(nama="Dicoding", usia="17", pekerjaan="Python Programmer"))
"""
Output:
nama: Dicoding, usia: 17, pekerjaan: Python Programmer,
"""