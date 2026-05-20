from abc import ABC, abstractmethod


# ==========================================
# BÖLÜM 2.3 - SOYUT KAYNAK SINIFI (ABC)
# ==========================================
class Kaynak(ABC):
    def __init__(self, baslik, kayitNo):
        self._baslik = baslik
        self._kayitNo = kayitNo

    @property
    def baslik(self):
        return self._baslik

    @baslik.setter
    def baslik(self, value):
        if not value:
            raise ValueError("Başlık boş bırakılamaz.")
        self._baslik = value

    @property
    def kayitNo(self):
        return self._kayitNo

    @kayitNo.setter
    def kayitNo(self, value):
        if not value:
            raise ValueError("Kayıt numarası boş bırakılamaz.")
        self._kayitNo = value


# ==========================================
# BÖLÜM 2.2 - TÜRETİLMİŞ SINIFLAR (KALITIM)
# ==========================================
class Kitap(Kaynak):
    def __init__(self, baslik, kayitNo, yazar, sayfa_sayisi):
        super().__init__(baslik, kayitNo)
        self._yazar = yazar
        self._sayfa_sayisi = sayfa_sayisi

    @property
    def yazar(self):
        return self._yazar

    @yazar.setter
    def yazar(self, value):
        self._yazar = value

    @property
    def sayfa_sayisi(self):
        return self._sayfa_sayisi

    @sayfa_sayisi.setter
    def sayfa_sayisi(self, value):
        self._sayfa_sayisi = value

    def __str__(self):
        return f"[Kitap] Kayıt No: {self.kayitNo} | Başlık: {self.baslik} | Yazar: {self.yazar} | Sayfa: {self.sayfa_sayisi}"


class Dergi(Kaynak):
    def __init__(self, baslik, kayitNo, yayin_donemi, sayi_no):
        super().__init__(baslik, kayitNo)
        self._yayin_donemi = yayin_donemi
        self._sayi_no = sayi_no

    @property
    def yayin_donemi(self):
        return self._yayin_donemi

    @yayin_donemi.setter
    def yayin_donemi(self, value):
        self._yayin_donemi = value

    @property
    def sayi_no(self):
        return self._sayi_no

    @sayi_no.setter
    def sayi_no(self, value):
        self._sayi_no = value

    def __str__(self):
        return f"[Dergi] Kayıt No: {self.kayitNo} | Başlık: {self.baslik} | Dönem: {self.yayin_donemi} | Sayı No: {self.sayi_no}"


# ==========================================
# BÖLÜM 2.3 - SOYUT İŞLEM SINIFI (ABC)
# ==========================================
class Islem(ABC):
    @abstractmethod
    def ekle(self):
        pass

    @abstractmethod
    def sil(self):
        pass

    @abstractmethod
    def guncelle(self):
        pass

    @abstractmethod
    def listele(self):
        pass


# ==========================================
# İŞLEM SINIFLARININ GERÇEKLENMESİ
# ==========================================
class KitapIslem(Islem):
    def __init__(self):
        self.kitaplar = []

    def ekle(self):
        print("\n--- Kitap Ekle ---")
        kayitNo = input("Kitabın kayıt numarasını girin: ")

        for k in self.kitaplar:
            if k.kayitNo == kayitNo:
                print("Hata: Bu kayıt numarası ile zaten bir kitap kayıtlı!")
                return

        baslik = input("Kitabın başlığını girin: ")
        yazar = input("Kitabın yazarını girin: ")
        sayfa_sayisi = input("Kitabın sayfa sayısını girin: ")

        yeni_kitap = Kitap(baslik, kayitNo, yazar, sayfa_sayisi)
        self.kitaplar.append(yeni_kitap)
        print("Kitap başarıyla eklendi.")
        print(f"Toplam Kitap Sayısı: {len(self.kitaplar)}")

    def sil(self):
        print("\n--- Kitap Sil ---")
        kayitNo = input("Silmek istediğiniz kitabın kayıt numarasını girin: ")
        for k in self.kitaplar:
            if k.kayitNo == kayitNo:
                self.kitaplar.remove(k)
                print("Kitap başarıyla silindi.")
                return
        print("Kayıt bulunamadı.")

    def guncelle(self):
        print("\n--- Kitap Güncelle ---")
        kayitNo = input("Güncellemek istediğiniz kitabın kayıt numarasını girin: ")
        for k in self.kitaplar:
            if k.kayitNo == kayitNo:
                print(f"Mevcut Başlık: {k.baslik}")
                k.baslik = input("Yeni başlığı girin (Aynı bırakmak için Enter): ") or k.baslik
                k.yazar = input("Yeni yazarı girin (Aynı bırakmak için Enter): ") or k.yazar
                k.sayfa_sayisi = input("Yeni sayfa sayısını girin (Aynı bırakmak için Enter): ") or k.sayfa_sayisi
                print("Kitap başarıyla güncellendi.")
                return
        print("Kayıt bulunamadı.")

    def listele(self):
        print("\n--- Kitap Listesi ---")
        if not self.kitaplar:
            print("Kayıt bulunamadı.")
            return
        for k in self.kitaplar:
            print(k)


class DergiIslem(Islem):
    def __init__(self):
        self.dergiler = []

    def ekle(self):
        print("\n--- Dergi Ekle ---")
        kayitNo = input("Derginin kayıt numarasını girin: ")

        for d in self.dergiler:
            if d.kayitNo == d.kayitNo:  # Küçük bir mantık düzeltmesi
                if d.kayitNo == kayitNo:
                    print("Hata: Bu kayıt numarası ile zaten bir dergi kayıtlı!")
                    return

        baslik = input("Derginin başlığını girin: ")
        yayin_donemi = input("Yayın dönemini girin (Aylık/Haftalık): ")
        sayi_no = input("Derginin sayı numarasını girin: ")

        yeni_dergi = Dergi(baslik, kayitNo, yayin_donemi, sayi_no)
        self.dergiler.append(yeni_dergi)
        print("Dergi başarıyla eklendi.")
        print(f"Toplam Dergi Sayısı: {len(self.dergiler)}")

    def sil(self):
        print("\n--- Dergi Sil ---")
        kayitNo = input("Silmek istediğiniz derginin kayıt numarasını girin: ")
        for d in self.dergiler:
            if d.kayitNo == kayitNo:
                self.dergiler.remove(d)
                print("Dergi başarıyla silindi.")
                return
        print("Kayıt bulunamadı.")

    def guncelle(self):
        print("\n--- Dergi Güncelle ---")
        kayitNo = input("Güncellemek istediğiniz derginin kayıt numarasını girin: ")
        for d in self.dergiler:
            if d.kayitNo == kayitNo:
                print(f"Mevcut Başlık: {d.baslik}")
                d.baslik = input("Yeni başlığı girin (Aynı bırakmak için Enter): ") or d.baslik
                d.yayin_donemi = input("Yeni yayın dönemini girin (Aynı bırakmak için Enter): ") or d.yayin_donemi
                d.sayi_no = input("Yeni sayı numarasını girin (Aynı bırakmak için Enter): ") or d.sayi_no
                print("Dergi başarıyla güncellendi.")
                return
        print("Kayıt bulunamadı.")

    def listele(self):
        print("\n--- Dergi Listesi ---")
        if not self.dergiler:
            print("Kayıt bulunamadı.")
            return
        for d in self.dergiler:
            print(d)


# ==========================================
# BÖLÜM 1.1 / 1.3 - MENÜ SINIFI VE DÖNGÜSÜ
# ==========================================
class Menu:
    @staticmethod
    def menuyu_goster():
        print("\n" + "=" * 30)
        print("1. Kitap Ekle")
        print("2. Kitap Sil")
        print("3. Kitap Güncelle")
        print("4. Kitapları Listele")
        print("5. Dergi Ekle")
        print("6. Dergi Sil")
        print("7. Dergi Güncelle")
        print("8. Dergileri Listele")
        print("9. Çıkış")
        print("=" * 30)


if __name__ == "__main__":
    kitap_sistemi = KitapIslem()
    dergi_sistemi = DergiIslem()

    while True:
        Menu.menuyu_goster()
        secim = input("Yapmak istediğiniz işlemi seçin (1-9): ")

        if secim == "1":
            kitap_sistemi.ekle()
        elif secim == "2":
            kitap_sistemi.sil()
        elif secim == "3":
            kitap_sistemi.guncelle()
        elif secim == "4":
            kitap_sistemi.listele()
        elif secim == "5":
            dergi_sistemi.ekle()
        elif secim == "6":
            dergi_sistemi.sil()6
        elif secim == "7":
            dergi_sistemi.guncelle()
        elif secim == "8":
            dergi_sistemi.listele()
        elif secim == "9":
            print("Sistemden çıkılıyor. İyi günler!")
            break
        else:
            print("Geçersiz seçim! Lütfen 1-9 arasında bir değer girin.")