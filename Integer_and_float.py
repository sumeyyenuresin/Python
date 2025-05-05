# INTEGER VE FLOAT

# 1-Integer (tam sayı)

""""
Tam sayıları ifade eder, örneğin 0, 5, -10, 100 gibi.
Integer değerler tam sayı olmalıdır, kesirli değerler olamaz.
Aritmetik işlemler (toplama, çıkarma, çarpma, bölme vb.) için kullanılır.
int() fonksiyonu ile integer türünde veri oluşturulur.
"""

x = 5
y = -10
z = 0
a = int(3.14) # 3
b = int(-2.7) # -2
c = 2 + 3 # 5
d = 10 - 4 # 6
e = 3 * 7 # 21
f = 15 // 4 # 3 (tam sayı bölme)
g = 15 % 4 # 3 (kalan)


# 2-Float (kayan noktalı sayı)

"""
Ondalıklı sayıları ifade eder, örneğin 3.14, -2.5, 0.0 gibi.
Kayan noktalı sayılar, integer'lara göre daha büyük aralıkta sayıları tutabilir.
Hassas matematiksel hesaplamalar için kullanılır.
float() fonksiyonu ile float türünde veri oluşturulur.
"""
x = 3.14
y = -2.5
z = 0.0
a = float(5) # 5.0
b = float("-1.7") # -1.7
c = 2.1 + 3.4 # 5.5
d = 10.0 - 4.2 # 5.8
e = 3.0 * 7.0 # 21.0
f = 10.0 / 3.0 # 3.3333333333333335
g = abs(-4.5) # 4.5 (mutlak değer)
h = pow(2.0, 3.0) # 8.0 (üs alma)
i = math.sqrt(16.0) # 4.0 (kare kök)



# 3-Aritmetik İşlemler

"""
Integer ve float türleri arasında aritmetik işlemler yapılabilir.
Toplama (+), çıkarma (-), çarpma (*), bölme (/) gibi temel işlemler kullanılabilir.
Tam sayı bölme (//) ve kalan bulma (%) gibi özel işlemler de mevcuttur.
"""

x = int(3.14) # 3
y = float(5) # 5.0
z = int("42") # 42
a = float("-2.7") # -2.7




# 4-Tip Dönüşümleri

"""
int() ve float() fonksiyonları ile integer ve float türleri arasında dönüşüm yapılabilir.
int(3.14) # 3
float(5) # 5.0

"""




# 5-Matematiksel Fonksiyonlar:

""""
math modülü, matematiksel fonksiyonlar sunar (örn. abs(), pow(), sqrt() vb.).
import math
math.sqrt(16) # 4.0

"""
import math
math.pi # 3.141592653589793
math.e # 2.718281828459045
math.log(10) # 2.302585092994046
math.sin(math.pi/2) # 1.0
math.sqrt(25) # 5.0




# 6-Hassasiyet ve Doğruluk:

"""
Float değerler, ondalıklı kısımdaki basamak sayısına göre hassasiyetleri değişir.
Floating-point hesaplamalar, küçük hatalara neden olabilir.
Hassas hesaplamalar gerektiren durumlarda decimal modülü kullanılabilir.

"""