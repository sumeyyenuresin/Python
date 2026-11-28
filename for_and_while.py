# FOR VE WHILE

# for Döngüsü

# 1- Tanım ve Kullanım

"""
   - for döngüsü, bir dizi veya koleksiyon üzerinde yinelemek (iterate) için kullanılır.
   - Belirli bir sayı kadar veya bir koleksiyon üzerinde belirli bir işlemi tekrarlamak için kullanılır.
"""   
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)




# 2- range() Fonksiyonu

"""
   - range() fonksiyonu, belirli bir aralıktaki sayıları üreten bir koleksiyon oluşturur.

   - range(başlangıç, bitiş, adım) şeklinde kullanılır.
"""

for i in range(1, 6, 2):
    print(i)  # Output: 1 3 5




# 3- Döngü Kontrolü

"""
   - break: Döngüyü sonlandırır.,

   - continue: Mevcut yinelemeden çıkar ve döngünün bir sonraki yinelemesine geçer.
"""







# while Döngüsü

# 1- Tanım ve Kullanım

"""
   - while döngüsü, belirli bir koşul doğru olduğu sürece tekrarlar.

   - Koşul her seferinde kontrol edilir ve koşul yanlış olduğunda döngü sonlandırılır.
"""
count = 0
while count < 5:
    print(count)
    count += 1

     


# 2- Sonsuz Döngüler

"""
   - Koşulu her zaman doğru olan while döngüleri, sonsuz döngülere neden olabilir.

   - Bu durumu engellemek için koşul kontrolünün doğru yapılması önemlidir.
"""




# 3- Döngü Kontrolü

"""
   - break: Döngüyü sonlandırır.

   - continue: Mevcut yinelemeden çıkar ve döngünün bir sonraki yinelemesine geçer.
"""


#############################################################################################

# for ile basit listeleme 

fruits = ["apple", "banana", "cherry"]  
for fruit in fruits:  
    print(fruit)


# for ile Sayı Dizisi Üzerinde Yineleme

for i in range(1, 6):  
    print(i)  # Output: 1 2 3 4 5  


# for ile String Üzerinde Yineleme

name = "John"  
for char in name:  
    print(char) 

    

# for Döngü Kontrolü

numbers = [1, 2, 3, 4, 5]  
for num in numbers:  
    if num == 3:  
        continue  
    print(num)  


# while ile Sayaç Kullanma

count = 0  
while count < 3:  
    print("Hello")  
    count += 1  


# while ile Kullanıcı Girişi 

username = ""  
while username.strip() == "":  
    username = input("Please enter your username: ")  
print(f"Welcome, {username}!") 


# while ile Döngü Kontrolü

number = 0  
while number < 10:  
    if number % 2 == 0:  
        number += 1  
        continue  
    print(number)  
    number += 1


# while ile Sonsuz Döngü

while True:  
    print("This is an infinite loop.")
    break  # örneği çalıştırırken program takılı kalmasın diye döngüden çıkıyoruz
