# -*- coding: utf-8 -*-
"""
08. Diffie-Hellman Anahtar Değişimi
Sınav Çalışma Notlarındaki Örnek:
Ortak Parametreler: p = 29, alpha = 2 (ilkel kök)
Alice Gizli Değeri: a = 5
Bob Gizli Değeri: b = 12
"""

if __name__ == "__main__":
    print("=== DİFFİE-HELLMAN ANAHTAR DEĞİŞİMİ ===")
    
    # Ortak parametreler
    p = 29
    alpha = 2
    print(f"Ortak Parametreler: Asal Sayı (p) = {p}, Taban (alpha) = {alpha}")
    
    # Alice işlemleri
    a = 5
    A = pow(alpha, a, p)
    print(f"\n[Alice] Gizli Anahtar (a): {a}")
    print(f"[Alice] Hesaplanan Açık Değer (A = alpha^a mod p): 2^{a} mod {p} = {A}")
    
    # Bob işlemleri
    b = 12
    B = pow(alpha, b, p)
    print(f"\n[Bob]   Gizli Anahtar (b): {b}")
    print(f"[Bob]   Hesaplanan Açık Değer (B = alpha^b mod p): 2^{b} mod {p} = {B}")
    
    print("\n--- Ortak Gizli Anahtar Türetimi (Ortak Kanal Üzerinden Gönderim Sonrası) ---")
    
    # Alice ortak anahtarı hesaplar: K = B^a mod p
    K_alice = pow(B, a, p)
    print(f"[Alice] K = B^a mod p = {B}^{a} mod {p} = {K_alice}")
    
    # Bob ortak anahtarı hesaplar: K = A^b mod p
    K_bob = pow(A, b, p)
    print(f"[Bob]   K = A^b mod p = {A}^{b} mod {p} = {K_bob}")
    
    if K_alice == K_bob:
        print(f"\nBaşarılı! Ortak Gizli Anahtar: {K_alice} (k = alpha^(a*b) mod p)")
    else:
        print("\nHata: Ortak anahtarlar uyuşmuyor.")
