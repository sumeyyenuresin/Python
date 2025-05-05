#FONKSİYONLAR

# 1-Fonkisyon Tanımlama

"""
Fonksiyonlar, def anahtar kelimesi ile tanımlanır.

Fonksiyon adı, parantez içindeki parametreler ve fonksiyonun gövdesi yer alır.

"""

def hello_world():  
    print("Hello, World!")  





# 2-Fonksiyon Çağırma

"""

Tanımlanan fonksiyonlar, adları ile çağrılır.

Fonksiyonu çağırırken, parantez içine gerekli argümanlar geçilir.

"""
hello_world() # Çıktı: Hello, World!




# 3-Parametreler

"""

Fonksiyonlara parametre geçilebilir. Parametreler, fonksiyonun gövdesinde kullanılabilir.

"""

def greet(name):  
    print(f"merhaba, {name}!")  

greet("Madonna") # Çıktı: merhaba, Madonna!




# 4-Geri Dönüş Değerleri

"""

Fonksiyonlar, return anahtar kelimesi ile bir değer döndürebilir.

Fonksiyon çağrıldığında, return ile döndürülen değer elde edilebilir.

"""

def add(a, b):  
    return a + b  

result = add(3, 4)  
print(result) # Çıktı: 7




# 5-Varsayılan Parametreler

"""

Fonksiyonlara varsayılan parametreler tanımlanabilir.

Fonksiyon çağrılırken, varsayılan parametreler atlanabilir.

"""

def greet(name="dunya"):  
    print(f"merhaba, {name}!")  

greet() # Çıktı: merhaba, dunya!  
greet("madonna") # Çıktı: merhaba, madonna!

# 6-Anonim (Lambda) Fonksiyonlar

"""

Python'da anonim fonksiyonlar, lambda anahtar kelimesi ile tanımlanır.

Lambda fonksiyonlar, tek ifadeden oluşan küçük fonksiyonlardır.

"""
square = lambda x: x ** 2  
print(square(5)) # Çıktı: 25




# Fonksiyon örnekleri

#Hesap Makinesi

def hesap_makinesi(islem, a, b):  
    if islem == "+":  
        return a + b  
    elif islem == "-":  
        return a - b  
    elif islem == "*":  
        return a * b  
    elif islem == "/":  
        if b == 0:  
            return "Hata: Sıfıra bölünemez"  
        else:  
            return a / b  
    else:  
        return "Geçersiz işlem"  

print(hesap_makinesi("+", 5, 3))  # Çıktı: 8  
print(hesap_makinesi("-", 10, 4))  # Çıktı: 6  
print(hesap_makinesi("*", 4, 6))  # Çıktı: 24  
print(hesap_makinesi("/", 15, 3))  # Çıktı: 5.0  
print(hesap_makinesi("/", 10, 0))  # Çıktı: Hata: Sıfıra bölünemez  
print(hesap_makinesi("%", 8, 4))  # Çıktı: Geçersiz işlem

# Öğrenci Bilgileri Fonksiyonu

def ogrenci_bilgileri(ad, soyad, yas, numara, not1, not2, not3):  
    ortalama = (not1 + not2 + not3) / 3  
    durum = "Geçti" if ortalama >= 50 else "Kaldı"  
    
    print(f"Ad: {ad}")  
    print(f"Soyad: {soyad}")  
    print(f"Yaş: {yas}")  
    print(f"Numara: {numara}")  
    print(f"Notlar: {not1}, {not2}, {not3}")  
    print(f"Ortalama: {ortalama:.2f}")  
    print(f"Durum: {durum}")  

ogrenci_bilgileri("Madonna", "Rossa", 18, 123, 80, 75, 90)  
# Çıktı:  
# Ad: Madonna  
# Soyad: Rossa 
# Yaş: 20 
# Numara: 123  
# Notlar: 80, 75, 90  
# Ortalama: 81.67  
# Durum: Geçti


# Dosya İşlemleri Fonskiyonu

def dosya_islemleri(dosya_adi, islem, icerik=None):  
    if islem == "oku":  
        try:  
            with open(dosya_adi, "r") as dosya:  
                return dosya.read()  
        except FileNotFoundError:  
            return "Dosya bulunamadı"  
    elif islem == "yaz":  
        try:  
            with open(dosya_adi, "w") as dosya:  
                dosya.write(icerik)  
            return "Dosya yazma işlemi başarılı"  
        except:  
            return "Dosya yazma işlemi başarısız"  
    else:  
        return "Geçersiz işlem"  

print(dosya_islemleri("örnek.txt", "oku"))  # Dosya bulunamadı  
print(dosya_islemleri("örnek.txt", "yaz", "Bu bir örnek dosyadır."))  # Dosya yazma işlemi başarılı


