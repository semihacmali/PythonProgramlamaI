a = 15
b = 20
c = b
b = a
a = c

b = a + b
a = b - a
b = b - a

birinci = 1
ikinci = 1
ucuncu = birinci + ikinci
dorduncu = ucuncu + ikinci
besinci = dorduncu + ucuncu
altinci = besinci + dorduncu
yedinci = altinci + besinci
sekizinci = yedinci + altinci
dokuzuncu = sekizinci + yedinci
onuncu = dokuzuncu + sekizinci

a = 1
b = 1
print(a)
print(b)
for i in range(10):
    c = a + b
    a = b
    b = c
    print(c)
    
sayi = 35

#0-100 arasında olacak
#5 hakkınız olacak 
#5 hakta bulamazsanız yenildin
#bulduğunda kazandın
#bilgisayarın sayisi 50
# benim tahminim 30
# tahmin ettiğin sayi asil 
# sayıdan küçük
import random

uretilenSayi=random.randint(0, 100)

hak = 5
while hak > 0:
    oyuncu = int(input("0 ile 100 arası bir sayı gir:"))
    if oyuncu == uretilenSayi:
        print("kazandın")
        break
    elif oyuncu < uretilenSayi:
        print("Girdiğin sayı asıl sayıdan küçük")
    else:
        print("Girdiğin sayı asıl sayıdan büyük")
    
    hak -= 1
    print("Kalan hak:",hak)
if hak == 0 and oyuncu != uretilenSayi:
    print("KAYBETİN")
    print("Asıl Sayı:",uretilenSayi)







    









