# -*- coding: utf-8 -*-
"""
05. Asallık Testleri: Fermat ve Miller-Rabin
Sınav Çalışma Notlarındaki Örnek:
Aday Sayı: p' = 17
Fermat Tabanları: a = 2, a = 3
Miller-Rabin Tabanı: a = 3
"""

import random

def fermat_test(p_candidate, a_bases):
    print(f"\n--- Fermat Asallık Testi (Aday Sayı: {p_candidate}) ---")
    print("Formül: p asal ise, a^(p-1) = 1 mod p olmalıdır.")
    
    for a in a_bases:
        val = pow(a, p_candidate - 1, p_candidate)
        print(f" Taban a = {a}: {a}^{p_candidate-1} mod {p_candidate} = {val}")
        if val != 1:
            print(f" Sonuç: {p_candidate} KESİNLİKLE BİLEŞİK (Taban {a} asallığı yalanladı).")
            return False
            
    print(f" Sonuç: {p_candidate} MUHTEMELEN ASAL (Tabanlar {a_bases} doğruladı).")
    return True

def miller_rabin_test_steps(p_candidate, a):
    print(f"\n--- Miller-Rabin Asallık Testi (Aday Sayı: {p_candidate}, Taban a = {a}) ---")
    if p_candidate % 2 == 0:
        print("Çift sayılar (2 hariç) asallık testine sokulmaz.")
        return False
        
    # p' - 1 = 2^u * r yazımı (r tek sayı)
    r = p_candidate - 1
    u = 0
    while r % 2 == 0:
        r //= 2
        u += 1
        
    print(f"1. {p_candidate} - 1 = 2^{u} * {r} olarak yazıldı (u = {u}, r = {r})")
    
    # Adım 2: z = a^r mod p' hesapla
    z = pow(a, r, p_candidate)
    print(f"2. Başlangıç z = {a}^{r} mod {p_candidate} = {z}")
    
    if z == 1 or z == p_candidate - 1:
        print(f"   z == 1 veya z == p'-1 ({p_candidate-1}) olduğu için: {p_candidate} MUHTEMELEN ASAL.")
        return True
        
    # Adım 3: Kareleme zinciri (j = 1 to u-1)
    for j in range(1, u):
        old_z = z
        z = (z * z) % p_candidate
        print(f"   j = {j}: z = {old_z}^2 mod {p_candidate} = {z}")
        
        if z == p_candidate - 1:
            print(f"   z == p'-1 ({p_candidate-1}) bulundu! Döngü kırıldı. {p_candidate} MUHTEMELEN ASAL.")
            return True
        if z == 1:
            print(f"   z == 1 çıktı (p'-1 bulunamadan önce). {p_candidate} KESİNLİKLE BİLEŞİK.")
            return False
            
    print(f"   Hiçbir adımda p'-1 bulunamadı. {p_candidate} KESİNLİKLE BİLEŞİK.")
    return False

def carmichael_demo():
    # Carmichael sayıları Fermat testini kandırır ama Miller-Rabin bunları yakalar
    c_num = 561 # 3 * 11 * 17
    print(f"\n--- Carmichael Sayısı Gösterimi (Örn: {c_num}) ---")
    print(f"Fermat testi için {c_num} sayısını a=2 tabanında deneyelim:")
    pow_val = pow(2, c_num - 1, c_num)
    print(f" 2^{c_num-1} mod {c_num} = {pow_val} => Fermat'a göre MUHTEMELEN ASAL!")
    
    print(f"Şimdi aynı sayı için Miller-Rabin testini a=2 tabanında çalıştıralım:")
    miller_rabin_test_steps(c_num, 2)

if __name__ == "__main__":
    # Sınav notlarındaki örnek: p' = 17
    p_cand = 17
    fermat_test(p_cand, [2, 3])
    miller_rabin_test_steps(p_cand, 3)
    
    # Ekstra Carmichael Örneği
    carmichael_demo()
