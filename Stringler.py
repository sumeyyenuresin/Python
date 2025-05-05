#STRINGLER


# 1-String Tanımlama

print("hello world")

# Tek tırnak ya da çift tırnak içerisinde yazabiliriz.

print('hello world')

print("hello \tworld") #  \t bir tab boşluk bırakmamızı sağlar.




# 2-String İndeksleme

metin = "Elma"
metin[0] # 'E'
metin[-1] # 'a'

#string ifadeler " " içerisinde yazılmalıdır.
#string ifadeler bu şekilde toplanırsa yanyana yazılmış olur.




# 3-String Metodları

len("Python") #6

"python".upper() # 'PYTHON'

" Merhaba ".strip() # 'Merhaba'

"Elma,Armut,Portakal".split(",") # ['Elma', 'Armut', 'Portakal']

"-".join(["Bir","İki","Üç"]) # 'Bir-İki-Üç'

"Merhaba Dünya".replace("Dünya", "Arkadaşlar") # 'Merhaba Arkadaşlar'




# 4-String Formatlama

isim = "Madonna"
print(f"Merhaba {isim}") # Merhaba Madonna
"Benim adım {} ve yaşım {}.".format("Madonna", 20) # Benim adım Madonna ve yaşım 20




# 5-String Operasyonları

"Merhaba " + "Dünya"  # 'Merhaba Dünya'
"Python " * 3         # 'Python Python Python '
"a" in "Kitap"        # True














# PYTHON da Genel komutlar

"""
print(): Ekrana bir metin, değişken veya ifade yazdırmak için kullanılır.

input(): Kullanıcıdan bir değer girmesini ister.

len(): Bir nesnenin (liste, dize, demet vb.) uzunluğunu döndürür.

type(): Bir değişkenin veri tipini döndürür.

range(): Belirtilen aralık içerisinde sayılar üreten bir nesne döndürür.

sorted(): Bir listeyi veya diziyi sıralamak için kullanılır.

sum(): Bir listenin veya dizinin elemanlarının toplamını döndürür.

max(): Bir listedeki veya dizideki en büyük değeri döndürür.

min(): Bir listedeki veya dizideki en küçük değeri döndürür.

abs(): Bir sayının mutlak değerini döndürür.

round(): Bir sayıyı belirtilen basamak sayısına yuvarlar.

open(): Bir dosya açmak için kullanılır.

str(): Bir değeri dizeye dönüştürür.

int(): Bir değeri tamsayıya dönüştürür.

float(): Bir değeri ondalıklı sayıya dönüştürür.

list(): Bir listeyi oluşturmak için kullanılır.

tuple(): Bir demeti oluşturmak için kullanılır.

set(): Bir kümeyi oluşturmak için kullanılır.

dict(): Bir sözlüğü oluşturmak için kullanılır.

enumerate(): Bir listeyi döngüye sokarken indeks ve değer çiftlerini elde etmek için kullanılır.

"""

