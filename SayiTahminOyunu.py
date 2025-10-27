import random
sayi=random.randint(0,10)
hak=5
sayac=0
puan=100
while hak>0:
    hak-=1
    sayac+=1
    tahminSayisi=int(input("Bir sayı giriniz:"))
    if tahminSayisi==sayi:
       print(f"tebrikler {sayac}. defada bildiniz")
       print("puanınız:",puan-(sayac*20)+20)
       break
    elif sayi>tahminSayisi:
        print("yukarı")
    else:
        print("aşağıya")
    if hak==0:
        print(f"hakkınız bitti ve tutulan sayı :{sayi}")