# TUPLE VE SET

#Demet (Tuple):

# 1. Tanımlama

"""
   - Demet, () parantezleri içinde virgülle ayrılmış elemanlardan oluşur.
   
   - Örnek: point = (3, 4)

   
   - Tek bir eleman içeren demet, (5,) şeklinde tanımlanır.
"""



# 2- İmmutablelık

"""
   - Demetler, değiştirilemez (immutable) veri tipleridir.
   
   - Eleman ekleme, çıkarma veya değiştirme işlemleri yapılamaz.
"""


# 3- İndeksleme ve Erişim

"""
   - Demetler, liste gibi 0'dan başlayan indekslerle erişilebilir.
   
   - Örnek: point[0] # 3
"""




# 4- Demet Operasyonları

"""
   - Concatenation (+) - İki demeti birleştirir.
   
   - Repetition (*) - Demeti belirtilen sayıda tekrarlar.
   
   - Membership (in) - Bir eleman demetin içinde olup olmadığını kontrol eder.
"""



# Küme (Set):

# 1- Tanımlama

"""
   - Kümeler, {} süslü parantezleri içinde virgülle ayrılmış elemanlardan oluşur.
   
   - Örnek: fruits = {'apple', 'banana', 'cherry'}
   
   - Boş bir küme, set() ile oluşturulur.
"""




# 2- Tekil Elemanlar

"""
   - Kümeler, her eleman yalnızca bir kez bulunur.
   
   - Tekrarlayan elemanlar otomatik olarak atlanır.
"""



# 3- Küme Metodları

"""
   - add() - Kümeye eleman ekler.
   
   - remove() / discard() - Kümedeki belirtilen elemanı kaldırır.
   
   - union() - İki kümenin birleşimini döndürür.
   
   - intersection() - İki kümenin kesişimini döndürür.
   
   - difference() - İki kümenin farkını döndürür.
"""



# 4- Küme Operasyonları

"""
- | (union) - İki kümenin birleşimini döndürür.

   - & (intersection) - İki kümenin kesişimini döndürür.
   
   - - (difference) - İki kümenin farkını döndürür.
   
   - ^ (symmetric_difference) - İki kümenin simetrik farkını döndürür.
"""
####################################################################################################################


# Tuple (demet) Örnekleri

# Konum Bilgisi:

koordinat = (41.0086, 28.9786)
print(koordinat[0]) # 41.0086

# Adres Bilgisi:

adres = ("Sakarya", "Serdivan", "KemalpasaMah.", "universite caddesi No:100")
print(adres[2]) # "Kemalpasa Mah."

# Kişi Bilgileri:

kisi = ("Sümeyye Nur", "Esin", 20, "23010903079@subu.edu.tr")
print(kisi[-1]) # "23010903079@subu.edu.tr"




#Set (küme) Örnekleri

# Meyveler:

meyveler = {"elma", "armut", "portakal", "muz", "kiraz"}
print("muz" in meyveler) # True

# Renkler:

renkler = {"kırmızı", "mavi", "yeşil", "sarı", "mor"}
renkler.add("turuncu")
print(renkler) # {'kırmızı', 'mavi', 'mor', 'sarı', 'turuncu', 'yeşil'}

# Şehirler:

sehirler = {"İstanbul", "Ankara", "İzmir", "Bursa", "Adana"}
sehirler.remove("Bursa")
print(sehirler) # {'Adana', 'Ankara', 'İstanbul', 'İzmir'}
