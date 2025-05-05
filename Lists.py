# LISTS

#1. Liste Tanımlama

"""
   - Listeler, [] karakterleri içerisinde virgülle ayrılmış elemanlardan oluşur.
   - Örnek: numbers = [1, 2, 3, 4, 5]
   - Boş bir liste, [] şeklinde tanımlanır.
"""

meyveler = ['elma', 'muz', 'kiraz']

sayilar = [1, 2, 3, 4, 5]

mixed_list = [1, 'hello', 3.14, True]

empty_list = []




#2. İndeksleme ve Erişim

"""
   - Listeler 0'dan başlayan indeksler kullanılarak indekslenir.
   - Örnek: numbers[0] # 1
   - Negatif indeksler, listenin sonundan başlar.
   - Örnek: numbers[-1] # 5
"""

meyveler[0] # 'elma'

sayilar[-1] # 5

mixed_list[1] # 'hello'



#3. Liste Metotları

"""
   - append() - Listenin sonuna eleman ekler.
   
   - insert() - Belirtilen indekse eleman ekler.
   
   - remove() - Belirtilen elemanı listeden kaldırır.
   
   - pop() - Belirtilen indeksteki elemanı listeden çıkarır ve döndürür.
   
   - index() - Belirtilen elemanın indeksini döndürür.
   
   - count() - Belirtilen elemanın listede kaç kez geçtiğini döndürür.
   
   - sort() - Listeyi sıralar.
   
   - reverse() - Listenin sırasını tersine çevirir.
"""

meyveler.append('portakal')

sayilar.insert(2, 10)

mixed_list.remove(True)

popped_item = numbers.pop(3)

index_of_banana = meyveler.index('muz')

count_of_3 = sayilar.count(3)

sayilar.sort()

meyveler.reverse()




# 4. Liste Slicing

"""
   - Listeler, [başlangıç:bitiş:adım] şeklinde dilimlenebilir.
   - Örnek: numbers[1:4] # [2, 3, 4]
   - Başlangıç veya bitiş indeksi atlanırsa, listenin başı veya sonu kabul edilir.
"""

sayilar[1:4] # [2, 3, 4]

sayilar[:3] # [1, 2, 3]

sayilar[2:] # [3, 4, 5]

sayilar[::2] # [1, 3, 5] (her 2. eleman)




# 5. Liste Operasyonları

"""
   - Concatenation (+) - İki listeyi birleştirir.
   - Repetition (*) - Listeyi belirtilen sayıda tekrarlar.
   - Membership (in) - Bir eleman listenin içinde olup olmadığını kontrol eder.
"""

combined_list = meyveler + sayilar

repeated_list = sayilar * 3

'muz' in meyveler # True




# 6. Nested Listeler

"""
   - Listeler içinde başka listeler de barındırabilir.
   - Örnek: matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
"""

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

matrix[1][2] # 6




# 7. Liste Comprehension

"""
   - Yeni bir listeyi, mevcut bir liste üzerinden kolayca oluşturmaya yarar.
   - Örnek: squares = [x**2 for x in range(5)]
"""

squares = [x**2 for x in range(5)]

even_numbers = [x for x in numbers if x % 2 == 0]