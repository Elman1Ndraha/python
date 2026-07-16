#prosedur didefinisikan dengan return tanpa ekspresi atau nilai yang dihasilkan di akhir fungsi.

"""Secara konsep, gambar di atas merupakan kerangka dasar prosedur pada Python. Sekilas memang sangat mirip dengan fungsi, hanya saja kita tidak mendefinisikan return dan bahkan return value. 
"""

#contoh prosedur untuk mencetak nama
def greet(name):
    print("Halo " + name + ", selamat datang di Dicoding Indonesia!")
    
#Exp : Konsep ini disebut sebagai prosedur, yakni fungsi Python yang kita buat tidak mengeluarkan nilai dari fungsi tersebut.


#Contoh prosedur untuk mencetak nama
def greeting(name):
    print("Halo " + name + ", Selamat Datang!")
    return

#Exp : Pada kode di atas, kita membuat prosedur dengan kode yang sama seperti sebelumnya, hanya saja kita mendefinisikan return dan tidak memberikan return value setelahnya.


"""Untuk memanggil prosedur, caranya serupa seperti Anda memanggil fungsi. Cukup mendefinisikan satu baris instruksi, seperti "greeting()"."""

def greeting(name):
    print("Halo " + name + ", Selamat Datang!")
    
greeting("Dicoding Indonesia")
