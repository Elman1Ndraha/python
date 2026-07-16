# One-liner merupakan gaya penulisan pada Python yang memungkinkan Anda untuk membuat sebuah kode hanya dalam satu baris. One-liner adalah salah satu keunggulan dalam Python yang susah untuk diimplementasikan bagi beberapa bahasa pemrograman lainnya. Dengan menggunakan one-liner, Anda dapat menulis kode yang lebih singkat dan efisien, sehingga dapat meningkatkan produktivitas dan membuat kode lebih mudah dibaca.


x = 1
y = 2

temp = x
x = y
y = temp

print("Setelah pertukaran :")
print("x = ", x)
print("y =", y)


"""Temp adalah variabel bebas yang diberikan oleh programmer untuk menyimpan nilai sementara selama proses pertukaran"""

x = 1
y = 2

x, y = y, x    # One-liner

print('Setelah pertukaran, ini bentuk ke-2: ')
print('x =', x)
print('y =', y)