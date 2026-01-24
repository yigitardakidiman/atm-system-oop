import os
import time

def oncekileri_sil():
    os.system("cls")

class BankaHesabi():
    def __init__(self,hesap_no="girilemdi" ,isim="girilmedi", soyad="giriledmi", password="girilmedi", bakiye=0):
        self.isim = isim
        self.hesap_no = hesap_no
        self.soyad = soyad
        self.password = password
        self.bakiye = bakiye
        

    def bakiye_goster(self):
        print(f"Bakiyeniz: {self.bakiye} TL")


    def hesap_bilgileri(self):
        print(f"""
-Hesap Sahibi: {self.isim} {self.soyad}
-Hesap Numarası: {self.hesap_no}
-Hesap Bakiyesi: {self.bakiye}
""") 
        

    def para_yatir(self,miktar):
        if miktar <= 0:
            raise ValueError("Geçersiz miktar girdiniz!")
        
        self.bakiye += miktar
        print(f"{miktar} TL eklendi. Yeni Bakiye: {self.bakiye}")


    def para_cek(self, miktar):
        if miktar <= 0:
            raise ValueError("Geçersiz miktar girdiniz!")

        if miktar > self.bakiye:
            print("Bankada o kadar paranız yok!")
            return

        self.bakiye -= miktar
        print(f"{miktar} TL çekildi. Yeni Bakiyeniz: {self.bakiye}")

hesaplar = {
    "1001": BankaHesabi("1001", "Yiğit", "Kıdıman", "1234", 2000),
    "1002": BankaHesabi("1002", "Ahmet", "blabla", "4321", 1500),
    "1003": BankaHesabi("1003", "Ayşe", "albalb", "1111", 3000),
}


oncekileri_sil()
print("********* ATM *********")
hesap_no = input("Hesap numaranızı girin: ")

if hesap_no not in hesaplar:
    print("Böyle bir hesap bulunamadı.")
    exit()

hesap = hesaplar[hesap_no]
kalan_hak = 3

while True:
    sifre = input("Şifrenizi girin: ")

    if sifre == hesap.password:
        print("Giriş başarılı.")
        time.sleep(1)
        break
    else:
        kalan_hak -= 1
        print(f"Hatalı şifre. Kalan hak: {kalan_hak}")

        if kalan_hak == 0:
            print("Hesap bloke edildi.")
            exit()


while True:
    oncekileri_sil()
    print("""
***** ATM ANA MENÜ *****
1. Bakiye Görüntüle
2. Hesap Bilgilerini Görüntüle
3. Para Yatır
4. Para Çek
5. Çıkış Yap
************************
""")
            
    try:
        islem = int(input("Yapmak istediğiniz işlemi seçin: "))

    except ValueError:
        oncekileri_sil()
        print("Lütfen Menüdeki işlemlerden birini seçin.")
        time.sleep(2)
        continue

    if islem == 1:

        oncekileri_sil()
        hesap.bakiye_goster()

    elif islem == 2:

        oncekileri_sil()
        hesap.hesap_bilgileri()

    elif islem == 3:

        oncekileri_sil()

        try:
            miktar = int(input("Ne kadar para yatırmak istiyorsunuz: "))
            hesap.para_yatir(miktar)
        except ValueError as e:
            print(e)

    elif islem == 4:

        oncekileri_sil()

        try:
            miktar = int(input("Ne kadar para çekmek istiyorsunuz: "))
            hesap.para_cek(miktar)
        except ValueError as e:
            print(e)

    elif islem == 5:
        oncekileri_sil()
        print("Çıkış yapılıyor...")
        time.sleep(1.5)
        break

    else: 
        print("Geçersiz işlem seçimi...")
    
    input("\nAna menüye dönmek için ENTER'a basın...")
            
