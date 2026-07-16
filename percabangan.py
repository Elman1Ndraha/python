# Percabangan Python cek if
# Kalau salah → cek elif
# Kalau semua salah → jalankan else

ketersediaan = "Daging ayam"

if ketersediaan == "Daging ayam":
    print("Ibu membeli dan memasak ayam\n")
else:
    print("Ibu membeli dan memasak tempe")
    
    
    
#ELSE

tinggi_badan = 120


if tinggi_badan >=160:
    print("Anda bisa masuk ke dalam wahana")
else:
    print("Maaf, Anda tidak bisa masuk ke dalam wahana\n")
    
    
#ELIF
nilai = 65

if nilai >=80:
   print("Selamat! Anda mendapat nilai A")
   print("Pertahankan!")
elif nilai >=70:
   print("Hore! Anda mendapat nilai B")
   print("Tingkatkan!")
elif nilai >=60:
   print("Hmm.. Anda mendapat nilai C")
   print("Ayo semangat!\n")
else:
   print("Waduh, Anda mendapat nilai D")
   print("Yuk belajar lebih giat lagi!")
   
   
"""contoh kondisi bersarang lagi"""
nilai = 81
perilaku = 'tidak baik'

if nilai>=80 and perilaku == 'baik':
   print("Selamat! Anda mendapat nilai A dan telah berkelakuan baik")
   print("Pertahankan!")
elif nilai>=80 and perilaku != 'baik':
   print("Kamu mendapatkan nilai A, tetapi perilaku Anda kurang baik")
   print("Perbaiki lagi ya!")
else:
   print("Yuk belajar lebih giat lagi!")