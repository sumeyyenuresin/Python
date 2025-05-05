
# DICTIONARY 

# 1-Kişi Bilgileri

kisi = {
"ad": "Sümeyye Nur",
"soyad": "Esin",
"yas": 20,
"email": "23010903079@subu.edu.tr"
}




# 2-Adres Bilgileri:

adres = {
"sehir": "Sakarya",
"ilçe": "Serdivan",
"mahalle": "kemalpasa Mahallesi",
"cadde": "Universite caddesi",
"no": 100
}

print(adres["cadde"])




# 3-Ürün Bilgileri

urun = {
"ad": "Elma",
"fiyat": 5.99,
"stok": 42,
"kategori": "Meyve"
}
print(urun["kategori"]) # "Meyve"




# 4-Öğrenci Notları

notlar = {
"Sümeyye": 80,
"Sıla": 75,
"Hatice": 70,
"Elif": 65
} 
print(notlar["Sıla"]) # 75




# 5-Şehir Bilgileri:

sehirler = {
"İstanbul": {
"nüfus": 15505527,
"bolge": "Marmara"
},
"Ankara": {
"nüfus": 5639076,
"bolge": "İç Anadolu"
},
"İzmir": {
"nüfus": 3097559,
"bolge": "Ege"
}
}
print(sehirler["İzmir"]["nüfus"]) # 3097559