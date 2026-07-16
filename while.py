"""While termasuk sintaks dalam Python yang bersifat indefinite iteration. Indefinite iteration adalah sebuah proses iterasi yang akan berhenti ketika memenuhi kondisi tertentu."""

counter = 1
while counter <= 5:
    print(counter)
    counter += 1    # Increment
    
#contoh lain 

    """ counter = 1
        while counter <= 5:
        print(counter) #jangan jalankan kode ini, karena akan menghasilkan infinite loop
    """
    
#contoh lain FOR BERSARANG
for i in range(1, 3):
    for j in range(1, 3):
        print(i,j)
        
        
 #BREAK
for i in range(2):  # Perulangan tingkat pertama
    print("Perulangan luar:", i)
    for j in range(10):  # Perulangan tingkat kedua
        print("Perulangan dalam:", j)
        if j == 1:
            break  # Menghentikan perulangan dalam jika j = 1  
        
           
"""contoh lain"""           
for huruf in 'Dico ding':
    if huruf == ' ':
        break
    print('Huruf saat ini: {}'.format(huruf))
 
"""
Output:
Huruf saat ini: D
Huruf saat ini: i
Huruf saat ini: c
Huruf saat ini: o
"""         

#CONTINUE 
# Continue statement adalah pernyataan untuk membuat iterasi berhenti, kemudian melanjutkan ke iterasi berikutnya. Continue seolah mengabaikan pernyataan (statement) yang berada antara continue hingga akhir blok.
for huruf in 'Dico ding':
    if huruf == ' ':
        continue
    print('Huruf saat ini: {}'.format(huruf))

"""
Output:
Huruf saat ini: D
Huruf saat ini: i
Huruf saat ini: c
Huruf saat ini: o
Huruf saat ini: d   # Perhatikan bahwa harusnya sebelum ini ada spasi, namun dilewati.
Huruf saat ini: i
"""

#ELSE AFFTER FOR
# Pernyataan else setelah for akan dieksekusi ketika perulangan for selesai tanpa adanya break. Namun, jika perulangan for dihentikan dengan break, maka pernyataan else tidak akan dieksekusi.
numbers = [1, 2, 3, 4, 5]

for num in numbers:
    if num == 6:
        print("Angka ditemukan! Program berhenti!")
        break
else:
    print("Angka tidak ditemukan.")
    
    
#ELSE AFTER WHILE
# Pernyataan else setelah while akan dieksekusi ketika perulangan while selesai tanpa adanya break. Namun, jika perulangan while dihentikan dengan break, maka pernyataan else tidak akan dieksekusi.    
count = 0

while count < 3:
    print("Dicoding Indonesia")
    count += 1
else:
    print("Blok else dieksekusi karena kondisi pada while salah (3<3 == False).")


"""
Output:
Dicoding Indonesia
Dicoding Indonesia
Dicoding Indonesia
Blok else dieksekusi karena kondisi pada while salah (3<3 == False).
"""