#Matrisler
"""
a=[[1,2,3,4],[5,6,7,8]]
for i in range(len(a)):
    for j in range(len(a[i])):
        print(a[i][j],end=" ")
    print()
"""
"""
import random
m=int(input("satır sayısını giriniz:"))
n=int(input("sütun sayısını giriniz:"))

matris=[[int(10*random.random()) for i in range(n)]for i in range(m)]
print(matris)
"""
"""
import random
def matrisYaz(matris,isim):
    print(isim)
    for i in range(len(matris)):
        for j in range(len(matris[i])):
            print(matris[i][j],end=" ")
        print()
A=[[int(10*random.random()) for i in range(4)] for i in range(4)]
matrisYaz(A,"A")
B=[[int(10*random.random()) for i in range(4)] for i in range(4)]
matrisYaz(B,"B")

C=[[0 for i in range(4)] for J in range(4)]
for i in range(4):
  for j in range(4):
    C[i][j]=A[i][j]+B[i][j]
matrisYaz(C,"C")
"""
#kare matrisi
"""
def karematris(n):
    matris=[[i*j for j in range(1,n+1)]for i in range(1,n+1)]
    return matris
n=int(input("Bir sayı giriniz:"))
matrisSonuc=karematris(n)
print("\nKare matrisi:")
for i in matrisSonuc:
    print(i)
"""

#Birim matris oluşturma
"""
def birimMatris(n):
    matris=[[1 if i==j else 0 for j in range(n)]for i in range(n)]
    return matris
n=int(input("Bir sayı giriniz:"))
matrisSonuc=birimMatris(n)
print("\nBirim matrisi:")
for i in matrisSonuc:
    print(i)
"""

#Sıfır matris oluşturma
"""
def sıfırMatris(n):
    matris=[[0 for _ in range(n)] for i in range(n)]
    return matris
n=3
matrisSonuc=sıfırMatris(n)
print("\nSıfır matris:")
for i in matrisSonuc:
    print(i)
"""

#Bir matrisin tüm değerlerinin karesinden oluşan yeni bir matris
"""
a=[[1,2,3],[4,5,6],[7,8,9]]

def kareleriMatrisi(a):
    return [[i**2 for i in satir]for satir in a]
matrisSonuc=kareleriMatrisi(a)
for x in matrisSonuc:
    print(x)
"""

#matrisin satır toplamı
"""
import random
def MatrisiEkranaYaz(Matris,Ad):
   print(Ad)
   for i in range(len(Matris)):
       for j in range(len(Matris[i])):
           print(Matris[i][j], end=" ")
       print()
b=int(input("Bir sayı giriniz:"))
A=[[int(10*random.random()) for i in range(b)] for j in range(b)]
MatrisiEkranaYaz(A,'A')

satirtop = []
for j in range(b): 
   top = 0
   for i in range(b):
       top+=A[j][i]
   satirtop.append(top)
print("Satirtop",satirtop)
"""

#Matristeki en büyük sayıyı bul.
"""
import random
def  matrisBulma(matris,isim):
    print(isim)
    for i in range(len(matris)):
        for j in range(len(matris[i])):
            print(matris[i][j],end=" ")
        print()
a=int(input("Bir sayı giriniz:"))
matris=[[int(random.randint(1,100))for i in range(a)]for i in range(a)]
matrisBulma(matris,"A")
enBuyuk=-9999
for i in range(len(matris)):
    for j in range(len(matris[i])):
        if matris[i][j]>enBuyuk:
           enBuyuk=matris[i][j]
print(enBuyuk)
"""