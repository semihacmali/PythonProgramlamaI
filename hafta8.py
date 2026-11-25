#taban ve yukseklikle üçgen alan hesapla
taban = int(input("tabanı giriniz"))
yukseklik = int(input("yükseklik giriniz"))
alan = (taban*yukseklik)/2
print("Alan = ", alan)
":)" "d:" "(-_-)" ":D" ":/" ";("
#hipotenus hesaplama
a = int(input("a değerini giriniz"))
b = int(input("b değerini giriniz"))
ilkDeger = pow(a,2)
ikinciDeger = pow(b,2)
toplam = ilkDeger + ikinciDeger
hipotenus = pow(toplam,1/2)
print("hipotenus = ", hipotenus)

#kürenin alanı ve hacmi
#alan = 4 pi r r
#hacim = 4/3 pi r r r
from math import pi

r = float (input("kürenin yarıçapını (r) giriniz"))
alan = 4 * pi * r * r 
hacim = (4 / 3) * pi * r * r * r
print("kürenin alanı :", alan) 
print("kürenin hacmi :", hacim)

sayi = int(input("sayi giriniz:"))
if sayi % 2 == 0 : 
    print (f"{sayi} bir çift sayidir.")
else:
    print (f"{sayi} bir tek sayidir. ")




sayi = int(input("sayı: "))

asalmi = True 
        
for i in range (2, sayi):
    if (sayi % i == 0):
        print("bolen sayi : ", i)
        asalmi = False
        break 
    
if asalmi:
    print("sayı asaldır.")
else:
    print("sayı asal değildir.")
    
# ÖDEV:1'DEN "n"e kadar olan sayıların tek döngüyle 
# tüm sayıların toplamı, çift sayıların toplamı 
# 5'İn katı olan sayıların toplamı
# faktoriyel hesabını yapacağız 
# fibonacci serisi 
# altın oran 








