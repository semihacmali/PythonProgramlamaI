toplam = 1+2+3+4+5+6+7+8+9+10
print(toplam)

toplam = 0
for i in range(11):
    toplam = toplam + i
    print(i)
print(toplam)

carpim = 1
for i in range(6):
    carpim = carpim * i
print(carpim)

carpim = 1
for i in range(1,6):
    carpim = carpim * i
print(carpim)

#1,5,9,13,17,21...., 100'e kadar olan
#sayilarin toplami ?
toplam = 0
for sayi in range(1,101,4):
    toplam = toplam + sayi
    print(sayi)
print(toplam)

print(10%3)

#20 yi tam bolen sayilari bul
print(20%6)
for i in range(2,21):
    if (20%i) == 0:
        print(i)

for i in range(2,51):
    print(i)
    print("------------")
    for j in range(2,i+1):
        #print(j)
        if(i%j == 0):
            print(j)
    print("------------")


1x1=1
1x2=2
1x10=10
---------
2x1=2


















