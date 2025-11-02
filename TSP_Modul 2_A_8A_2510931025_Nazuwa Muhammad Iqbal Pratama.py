nim= str(input("masukkan nim: "))
nama= str(input("masukkan nama: "))
kelompok= str(input("masukkan kelompok: "))
namaasistenpembimbing= (input("masukkan nama asisten pembimbing: "))
print("======================================================")
print("program menghitung belanja pelanggan sesuai membership")
print ("\n") 

ABC= int(input("tiga digit nim diawal: "))
D= int(input("satu digit nim diakhir: "))

member_silver= 1-4
member_gold= 5-7
member_platinum= 8-9
non_member= 0

if 1<=D<=4 :
    membership= "member_silver"
    diskon= 5/100
elif 5<=D<=7 :
    membership= "member_gold"
    diskon= 10/100
elif 8<=D<=9 :
    membership= "member_platinum"
    diskon= 15/100
else:
    membership= "non_member"
    diskon= 0/100

print("pilih metode pembayaran")
print("1.tunai")
print("2.qris")
print("3.debit")
metode= int(input("masukkan metode 1,2,3 : "))

if metode == 1 :
    metode_pembayaran= "tunai"
    biaya_tambahan= 0
elif metode== 2 : 
    metode_pembayaran= "qris"
    biaya_tambahan= 2500
elif metode == 3.: 
    metode_pembayaran= "debit"
    biaya_tambahan= 5000 

total_belanja= ABC * 1000
besar_diskon= total_belanja * diskon
setelah_diskon= total_belanja - besar_diskon
total_akhir= setelah_diskon + biaya_tambahan 

print("tentukan total belanja pelangga:", total_belanja)
print("tentukan jenis membership pelangga:", membership)
print("hitung dan tampilkan besar diskon sesuai member:",besar_diskon )
print("hitung total belanja setelah diskon:", setelah_diskon)
print("tentukan metode pembayaran tunai/qris/debit:", metode_pembayaran)
print("hitung dan tampilkan total biaya akhir yang harus dibayar pelanggan:", total_akhir)
