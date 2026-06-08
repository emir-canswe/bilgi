# -*- coding: utf-8 -*-
"""
01. Affine (Doğrusal) Şifreleme ve Deşifreleme
Sınav Çalışma Notlarındaki Örnek:
Anahtar: (a=5, b=8)
Mesaj: "HELLO"
"""

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def mod_inverse(a, m):
    # Genişletilmiş Öklid Algoritması ile modüler ters bulma (a * x = 1 mod m)
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def affine_encrypt(text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError(f"a={a} ve 26 aralarında asal olmalıdır (gcd(a, 26) = {gcd(a, 26)} != 1).")
    
    encrypted_text = ""
    print("\n--- Şifreleme Adımları (y = (a * x + b) mod 26) ---")
    for char in text.upper():
        if char.isalpha():
            x = ord(char) - ord('A')
            y = (a * x + b) % 26
            encrypted_char = chr(y + ord('A'))
            print(f"{char} ({x}) -> (5 * {x} + 8) mod 26 = {a*x + b} mod 26 = {y} -> {encrypted_char}")
            encrypted_text += encrypted_char
        else:
            encrypted_text += char
    return encrypted_text

def affine_decrypt(cipher_text, a, b):
    a_inv = mod_inverse(a, 26)
    if a_inv is None:
        raise ValueError(f"a={a} değerinin mod 26'ya göre tersi yoktur!")
    
    print(f"\nModüler Ters Hesaplama: a={a} için a^-1 mod 26 = {a_inv}")
    print("\n--- Deşifreleme Adımları (x = a^-1 * (y - b) mod 26) ---")
    decrypted_text = ""
    for char in cipher_text.upper():
        if char.isalpha():
            y = ord(char) - ord('A')
            # Python'da negatif sayıların modu otomatik olarak pozitif modüler aritmetiğe göre hesaplanır
            x = (a_inv * (y - b)) % 26
            decrypted_char = chr(x + ord('A'))
            print(f"{char} ({y}) -> {a_inv} * ({y} - {b}) mod 26 = {a_inv * (y - b)} mod 26 = {x} -> {decrypted_char}")
            decrypted_text += decrypted_char
        else:
            decrypted_text += char
    return decrypted_text

if __name__ == "__main__":
    mesaj = "HELLO"
    a, b = 5, 8
    
    print(f"Giriş Mesajı: {mesaj}")
    print(f"Anahtarlar: a = {a}, b = {b}")
    
    # Şifreleme
    sifreli = affine_encrypt(mesaj, a, b)
    print(f"\nŞifreli Sonuç: {sifreli}")
    
    # Deşifreleme
    cozulmus = affine_decrypt(sifreli, a, b)
    print(f"\nDeşifrelenmiş Sonuç: {cozulmus}")
