for i in range(1,10):
    
    for j in range(0,10):
        
        for y in range(0,10):
            
            sayi = (i*i*i + j*j*j + y*y*y)
            sayi2 = (i*100 + j*10 + y)
            
            if sayi == sayi2:
                print(sayi2)
                
sayi = int(input("sayıyı giriniz"))
if sayi % 5 == 0:
    print(sayi)
else:
    sayi = ((sayi // 5) +1)*5
    print(sayi)

carpim = 2 * 5
    
def SayiyiBesinKatinaYuvarlama():
    carpim = 5 * 3 
    print(carpim)
    

    
    
SayiyiBesinKatinaYuvarlama()
print(carpim)

def KotuEspri(besiktas):
    yildizSayisi = besiktas // 5
    print(yildizSayisi)
    
KotuEspri(16)
    
KotuEspri(besiktas=26)    
















    
    
    
    
    
    
    
    