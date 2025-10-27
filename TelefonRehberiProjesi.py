phone_book={}
while True:
    print("1.Telefon ekle")
    print("2.Telefonu sil")
    print("3.Rehberi göster")
    print("4.çıkış")
    choice=input("Bir seçim yapınız (1-4):")
    if choice=="1":
      name=input("Bir isim giriniz:")
      phone=input("Telefon numarasını giriniz:")
      phone_book[name]=phone
      print(f"Telefona {name} kişisi eklendi.")
    elif choice=="2":
      sorgula=input("Silmek istediğin kişinin ismini gir:")
      if sorgula in phone_book:
           del phone_book[sorgula]
      else:
        print("Kişi bulunamadı")
    
    elif choice=="3":
       sorgula1=input("Rehberini görüntülemek istediğin kişinin ismini gir:")
       if sorgula1 in phone_book:
        print(f"{name}:{phone}")
       else:
        print("Kişi bulunamadı")
        
    elif choice=="4":
     print("Telefon rehberinden çıkış yapılıyor...")
     break
    else:
        print("lütfen 1 ile 4 arasında bir tuşlama yapınız")
        