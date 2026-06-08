# -*- coding: utf-8 -*-
"""
04. RSA Şifreleme ve İmzalama Protokolü
Sınav Çalışma Notlarındaki Örnek:
p = 7, q = 13
n = 91, Phi(n) = 72
e = 5, d = 29
Mesaj: x = 65
"""

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def ext_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd_val, x1, y1 = ext_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd_val, x, y

def mod_inverse(e, phi):
    gcd_val, x, y = ext_gcd(e, phi)
    if gcd_val != 1:
        return None
    else:
        return x % phi

def square_and_multiply(base, exponent, modulus):
    # Üs almayı adım adım yazdıran fonksiyon
    binary_exponent = bin(exponent)[2:]
    result = 1
    print(f" Hesaplama: {base}^{exponent} mod {modulus}")
    print(f" Üs ikilik tabanda: {binary_exponent}")
    
    for i, bit in enumerate(binary_exponent):
        old_res = result
        result = (result * result) % modulus
        print(f" Adım {i+1}a (Kare al): {old_res}^2 mod {modulus} = {result}")
        if bit == '1':
            old_res = result
            result = (result * base) % modulus
            print(f" Adım {i+1}b (Çarp):    {old_res} * {base} mod {modulus} = {result}")
            
    return result

if __name__ == "__main__":
    print("=== RSA ANAHTAR ÜRETİMİ ===")
    p, q = 7, 13
    print(f"Seçilen asallar: p = {p}, q = {q}")
    
    n = p * q
    print(f"1. n = p * q = {p} * {13} = {n}")
    
    phi = (p - 1) * (q - 1)
    print(f"2. Phi(n) = (p-1)*(q-1) = {p-1} * {q-1} = {phi}")
    
    e = 5
    print(f"3. gcd(e, Phi(n)) = gcd({e}, {phi}) = {gcd(e, phi)} (Açık Anahtar Üssü)")
    
    d = mod_inverse(e, phi)
    print(f"4. d * e = 1 mod Phi(n) => d = {d} (Özel Anahtar Üssü)")
    print(f"   Açık Anahtar: (n={n}, e={e})")
    print(f"   Özel Anahtar: (d={d})")
    
    print("\n=== RSA ŞİFRELEME (Mesaj x = 65) ===")
    # Şifreleme: y = x^e mod n
    sifreli = square_and_multiply(65, e, n)
    print(f"Şifreli Mesaj (y): {sifreli}")
    
    print("\n=== RSA DEŞİFRELEME ===")
    # Deşifreleme: x = y^d mod n
    cozulmus = square_and_multiply(sifreli, d, n)
    print(f"Deşifrelenmiş Mesaj (x): {cozulmus}")
    
    print("\n=== RSA İMZALAMA PROTOKOLÜ (Mesaj x = 65) ===")
    print("Klasik İmza Oluşturma (Özel Anahtar d ile): s = x^d mod n")
    signature = square_and_multiply(65, d, n)
    print(f"İmza (s): {signature}")
    
    print("\nNotlardaki Örnek Açıklaması:")
    print("Notlarda imza formülü yazılırken küçük bir indis hatasıyla s = 65^5 mod 91 yazılmış olabilir.")
    print("Fakat bu özel örnekte şans eseri 65^5 mod 91 de 39, 65^29 mod 91 de 39 çıkmaktadır!")
    print(f"Sayısal doğrulama (65^5 mod 91): {pow(65, 5, 91)}")
    print(f"Sayısal doğrulama (65^29 mod 91): {pow(65, 29, 91)}")
    
    print("\nİmza Doğrulama (Açık Anahtar e ile): z = s^e mod n")
    verified = square_and_multiply(signature, e, n)
    print(f"Doğrulanan Özet (z): {verified}")
    if verified == 65:
        print("İMZA GEÇERLİ (z == x)")
    else:
        print("İMZA GEÇERSİZ")
