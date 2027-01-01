class Ogrenci:
    def __init__(self, isim, puanlar):
        self.isim = isim
        self.puanlar = puanlar

    def ortalama(self):
        return sum(self.puanlar) / len(self.puanlar)

    def gecti_mi(self):
        if self.ortalama() >= 80:
            return True
        else:
            return False

ali = Ogrenci("Ali", [70, 80])
ayse = Ogrenci("Ayşe", [90, 100])
print(ali.gecti_mi())    # False
print(ayse.gecti_mi()) 
    