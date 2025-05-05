#Break ve Contınue

# 1-Break İfadesi

"""
Döngüleri (for ve while) sonlandırmak için kullanılır.
Döngü içerisinde break ifadesi ile karşılaşıldığında, döngü anında sonlandırılır ve program, döngünün hemen dışındaki ilk satırdan devam eder.
"""
for i in range(1, 11):  
    if i == 5:  
        break  
    print(i)  
# Çıktı: 1 2 3 4

# 2-Continue

"""
döngü içerisindeki o anki yinelemeden vazgeçip, bir sonraki yinelemeye geçmek için kullanılır.
continue ifadesi ile karşılaşıldığında, o anki yineleme sonlandırılır ve döngü, bir sonraki yineleme ile devam eder.
"""

for i in range(1, 11):  
    if i % 2 == 0:  
        continue  
    print(i)  
# Çıktı: 1 3 5 7 9