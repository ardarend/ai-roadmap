import csv

class Dataset:
    def __init__(self, yol):
        with open(yol, encoding="utf-8") as dosya:
            self.satirlar = list(csv.DictReader(dosya))

        for satir in self.satirlar:
            try:
                satir["puan"] = int(satir["puan"])
            except (ValueError, TypeError):
                satir["puan"] = None

    def __len__(self):
        return len(self.satirlar)

    def __getitem__(self, i):
        return self.satirlar[i]

    def ortalama(self):
        puanlar = []

        for satir in self.satirlar:
            if satir["puan"] is not None:
                puanlar.append(satir["puan"])

        if len(puanlar) == 0:
            return None

        return sum(puanlar) / len(puanlar)


veri = Dataset("alistirmalar/ogrenciler.csv")

print(len(veri))
print(veri[0])
print(veri[2])
print(veri.ortalama())