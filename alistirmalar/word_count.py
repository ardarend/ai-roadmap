def kelime_say(metin, n=4):
    metin = metin.lower()
    for isaret in [",", ".", ";"]:
        metin = metin.replace(isaret, " ")
    kelimeler = metin.split()
    sayac = {}
    for kelime in kelimeler:
        if kelime in sayac:
            sayac[kelime] += 1
        else:
            sayac[kelime] = 1
    sirali = sorted(sayac.items(), key=lambda cift: cift[1], reverse=True)
    return sirali[:n]
metin = "Veri, veri ve yine veri. Model veriyi öğrenir; model yanılır."
print(kelime_say(metin))
# beklenen: [('veri', 3), ('model', 2), ('ve', 1)]