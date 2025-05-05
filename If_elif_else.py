# IF - ELIF -ELSE

# 1- if Deyimi

"""
   - if deyimi, belirli bir koşulun doğru olup olmadığını kontrol eder.
   
   - Eğer koşul doğruysa, if bloğu içindeki kodlar çalıştırılır.
   
"""
    age1 = 18
     if age1 >= 18:
         print("You are an adult.")
    

# 2-elif Deyimi

"""
   - elif deyimi, birden fazla koşul kontrol etmek için kullanılır.
   
   - if koşulunun yanlış olması durumunda, elif koşulları sırayla kontrol edilir.
"""  
     score = 85
     if score >= 90:
         print("Grade: A")
     elif score >= 80:
         print("Grade: B")
     elif score >= 70:
         print("Grade: C")
     else:
         print("Grade: F")
     ```
     
     
     

# 3- else Deyimi

"""
else deyimi, if ve elif koşullarının hiçbirinin sağlanmaması durumunda çalışır.
"""

     weather = "rainy"
     if weather == "sunny":
         print("It's a beautiful day!")
     else:
         print("Stay inside.")
     ```

# 4-Koşul Operatörleri

"""

     - `==` (eşittir)
     
     - `!=` (eşit değildir)
     
     - `>` (büyüktür)
     
     - `<` (küçüktür)
     
     - `>=` (büyük eşittir)
     
     - `<=` (küçük eşittir)
"""

# 5- Mantıksal Operatörler

   - `and`: İki koşulun da doğru olması gerekir.
   - `or`: Koşullardan en az birinin doğru olması gerekir.
   - `not`: Koşulun tersini alır.
   
     age2 = 25
     if age1 >= 18 and age2 < 65:
         print("sen bir yetişkinsin")
     elif age1 < 18 or age2 >= 65:
         print("sen bir yetişkin değilsin.")
     ```

# 6- Koşul İfadeleri

"""
   - Tek satırda basit koşul kontrolleri yapılabilir.
""" 
     number = 7
     result = "Positive" if number > 0 else "Negative or Zero"
     print(result)  # Output: Positive
     

