print ("NAMA : SITI ZULAIKHA BAKRI")
print ("KELOMPOK 7A")
print ("ASISTEN PEMBIMBING : MUHAMMAD REYVANZ FAIZACKY")

nim = (input ("NIM:"))
digitterakhir = nim [:4]

bulan_1= int (digitterakhir [:2])
bulan_2= int (digitterakhir [2:]) 
print ("AB(bulan_1) = ", bulan_1 )
print ("CD(bulan_2) =", bulan_2 )

biaya_energi = 1500
biaya_beban_tetap = 20000
biaya_tetap = 2 * biaya_beban_tetap

total_kwh = bulan_1 + bulan_2
print ("total pemakaian kwh selama 2 bulan =",total_kwh,"kwh")

biaya_bulan1 = bulan_1 * biaya_energi
biaya_bulan2 = bulan_2 * biaya_energi
print ("biaya energi yang dikeluarkan pada bulan 1 dan bulan 2 adalah=")
print ("biaya energi bulan 1 = Rp",biaya_bulan1)
print ("biaya energi bulan 2 = Rp",biaya_bulan2)

biaya_1 = biaya_energi * bulan_1
biaya_2 = biaya_energi * bulan_2
biaya_sebelum_pajak_dan_admin = biaya_1 + biaya_2 + biaya_tetap
print ("biaya total yang dikeluarkan selama 2 bulan sebelum adanya pajak dan administrasi adalah =",biaya_sebelum_pajak_dan_admin)

pajak = 5/100 * (biaya_1 +biaya_2)
print ("pajak yang harus dibayar adalah = Rp",int(pajak))
admin = 2/100 * (biaya_1 +biaya_2 +biaya_tetap+ pajak)
print ("biaya administrasi yang harus dibayar adalah : Rp",int(admin))
total_tagihan = biaya_bulan1 + biaya_bulan2 + biaya_1 + biaya_2 +biaya_tetap + pajak + admin
print ("total tagihan yang harus dibayar adalah: Rp",int(total_tagihan))

 

