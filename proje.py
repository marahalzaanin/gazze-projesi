"""
Genel Akışı

1.Sistem başlatılır ve kullanıcıya giriş ekranı gösterilir.
2.Kullanıcıdan giriş türü seçmesi istenir.
3.Sisteme vatandaş veya yetkili olarak giriş yapılır.
4.Vatandaş giriş yaptıktan sonra yeni bir acil durum bildirimi oluşturabilir.
5.Oluşturulan bildirim sistemde kayıt altına alınır.
6.Yetkili kullanıcılar sisteme giriş yaparak gelen bildirimleri görüntüler.
7.Bildirimler önem derecesine göre değerlendirilir ve öncelik sırasına konur.
8.Operasyon Koordinatörü uygun görev dağılımını yapar.
9.Sağlık Koordinatörü sağlıkla ilgili vakaları takip eder ve gerekli yönlendirmeleri yapar.
10.Gönüllü, kendisine atanan görevleri görüntüler ve durum güncellemesi yapar.
11.Acil Durum Yöneticisi tüm sistemi kontrol eder ve genel denetimi sağlar.
12.Vatandaş, oluşturduğu bildirimin son durumunu sistem üzerinden takip edebilir.

"""


import sqlite3

print("GAZZE ACİL DURUM VE KRİZ YÖNETİM SİSTEMİ\n")

kullanicilar = {

    "2": {"rol": "Gönüllü", "sifre": "1111"},
    "3": {"rol": "Operasyon Koordinatörü", "sifre": "2222"},
    "4": {"rol": "Sağlık Koordinatörü", "sifre": "3333"},
    "5": {"rol": "Acil Durum Yöneticisi", "sifre": "4444"}
}

bildirimler = []
baglanti = sqlite3.connect("gazze.db")
imlec = baglanti.cursor()
imlec.execute("""

CREATE TABLE IF NOT EXISTS bildirimler (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    isim TEXT,
    konu TEXT,
    durum TEXT
)
""")
baglanti.commit()


def menu_goster():

    print("------ KULLANICI TÜRÜ SEÇİNİZ ------\n")
    print("1- Vatandaş")
    print("2- Gönüllü")
    print("3- Operasyon Koordinatörü")
    print("4- Sağlık Koordinatörü")
    print("5- Acil Durum Yöneticisi\n")

def rol_sec():
    secim = input("Seçiminiz: ")
    return secim


def sifre_kontrol(girilen, dogru):
    if (girilen == dogru):
        return True
    else:
        return False


def vatandas_islemleri():
    ad = input("Adınızı giriniz: ")
    print("Hoş geldiniz,", ad, "\n")
    print("1- Acil durum bildirimi oluştur")
    print("2- Bildirim durumu öğren\n")
    secim = input("Seçim: ")
    if (secim == "1"):
        konu = input("Acil durum konusunu yazınız: ")
        bildirim = {
            "isim": ad,
            "konu": konu,
            "durum": "Değerlendirme aşamasında"
        }
        bildirimler.append(bildirim)
        imlec.execute(
            "INSERT INTO bildirimler (isim, konu, durum) VALUES (?, ?, ?)",
            (ad, konu, "Değerlendirme aşamasında")
        )
        baglanti.commit()
        print("Bildiriminiz alınmıştır.\n")
    elif (secim == "2"):
        print("Bildiriminiz değerlendirme aşamasındadır.\n")
    else:
        print("Geçersiz seçim\n")


def gonullu_islemleri():
    print("1- Görevleri görüntüle")
    print("2- Görev durumunu güncelle\n")
    secim = input("Seçim: ")
    if (secim == "1"):
        print("Görevler görüntüleniyor.\n")
    elif (secim == "2"):
        print("Görev durumu güncellendi.\n")
    else:
        print("Geçersiz seçim\n")


def operasyon_islemleri():
    print("1- Bildirimleri görüntüle")
    print("2- Görev dağılımı yap\n")
    secim = input("Seçim: ")
    if (secim == "1"):
        imlec.execute("SELECT * FROM bildirimler")
        veriler = imlec.fetchall()
        print("\n--- BİLDİRİMLER ---\n")
        for i in veriler:
            print(i)
        print()
    elif (secim == "2"):
        print("Görev dağılımı yapıldı.\n")
    else:
        print("Geçersiz seçim\n")


def saglik_islemleri():
    print("1- Sağlık vakalarını görüntüle")
    print("2- Ambulans yönlendir\n")
    secim = input("Seçim: ")
    if (secim == "1"):
        print("Sağlık vakaları görüntüleniyor.\n")
    elif (secim == "2"):
        print("Ambulans yönlendirildi.\n")
    else:
        print("Geçersiz seçim\n")


def yonetici_islemleri():
    print("1- Tüm bildirimleri görüntüle")
    print("2- Bildirim önceliği belirle\n")
    secim = input("Seçim: ")
    if (secim == "1"):
        imlec.execute("SELECT * FROM bildirimler")
        veriler = imlec.fetchall()
        print("\n--- TÜM BİLDİRİMLER ---\n")
        for i in veriler:
            print(i)
        print()

    elif (secim == "2"):
        print("Öncelik belirlendi.\n")
    else:
        print("Geçersiz seçim\n")

def yetkili_giris(rol):
    sifre = input("Şifre giriniz: ")
    kontrol = sifre_kontrol(
        sifre,
        kullanicilar[rol]["sifre"]
    )

    if (kontrol == True):
        print(kullanicilar[rol]["rol"], "girişi başarılı\n")
        if (rol == "2"):
            gonullu_islemleri()
        elif (rol == "3"):
            operasyon_islemleri()
        elif (rol == "4"):
            saglik_islemleri()
        elif (rol == "5"):
            yonetici_islemleri()
    else:
        print("Şifre yanlış\n")

while (True):
    menu_goster()
    rol = rol_sec()
    if (rol == "1"):
        vatandas_islemleri()
    elif (rol in kullanicilar):
        yetkili_giris(rol)
    else:
        print("Geçersiz rol seçimi\n")
    devam = input(
        "Tekrar işlem yapmak ister misiniz? (e/h): "
    )
    if (devam == "h"):
        print("Program sonlandırıldı.")
        break


baglanti.close()
