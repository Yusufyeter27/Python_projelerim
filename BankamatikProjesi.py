yusufHesap={"ad":"Yusuf Yeter","hesapNo":"12345678","bakiye":5000,"ekHesap":3000}
ipekHesap={"ad":"İpek Yeter","hesapNo":"87456321","bakiye":4000,"ekHesap":2000}

def paracekme(hesap,miktar):
    print(f"Merhaba {hesap['ad']}")
    if hesap["bakiye"]>=miktar:
        hesap["bakiye"]-=miktar
        print(f"Paranızı alabilirsiniz")
    else:
        toplam=hesap["bakiye"]+hesap["ekHesap"]
        if toplam>=miktar:
          ekHesapKullanımı=input("Ek hesap kullanılsın mı?(evet/hayır):")
          if ekHesapKullanımı=="evet":
            ekHesapKullanılıcak=miktar-hesap["bakiye"]
            hesap["bakiye"]=0
            hesap["ekHesap"]-=ekHesapKullanılıcak
            print("Paranızı alabilirsiniz")
          else:
            print(f"{hesap["hesapNo"]} nolu hesabınızda {hesap["bakiye"]} bulunmaktadır")
        else:
            print("Üzgünüz bakiye yetersiz")
def bakiyeSorgulama(hesap):
    print(f"{hesap["hesapNo"]} nolu hesabınızda {hesap["bakiye"]} tl kalmıştır ve limitiniz {hesap["ekHesap"]} tl'dir")

paracekme(yusufHesap,3000)
bakiyeSorgulama(yusufHesap)

print("**************")

paracekme(yusufHesap,4000)
bakiyeSorgulama(yusufHesap)
           