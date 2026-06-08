# -*- coding: utf-8 -*-
"""
06. Hash Fonksiyonları ve Güvenlik Özellikleri
Sınav Çalışma Notlarındaki Konuların Kod Yapısı:
- Tek Yönlülük (Preimage Resistance)
- İkinci Ön-Görü Direnci (2nd Preimage Resistance)
- Çarpışma Direnci (Collision Resistance)
- Doğum Günü Paradoksu Örneği
"""

import hashlib
import random

def demo_hash_properties():
    print("=== HASH GÜVENLİK ÖZELLİKLERİ ===")
    
    # 1. Preimage Resistance (Tek Yönlülük)
    print("\n1. Preimage Resistance (Tek Yönlülük):")
    print("   Verilen bir h(x) özet değerinden orijinal x girdisini bulmak imkansız olmalıdır.")
    mesaj = "Sınav Sorusu: RSA imzalama adımları"
    mesaj_hash = hashlib.sha256(mesaj.encode('utf-8')).hexdigest()
    print(f"   x = '{mesaj}'")
    print(f"   h(x) = {mesaj_hash}")
    print("   Saldırgan sadece h(x) değerini bilerek x'i geri üretemez.")

    # 2. 2nd Preimage Resistance
    print("\n2. İkinci Ön-Görü Direnci (2nd Preimage Resistance):")
    print("   Elimizde bir x1 girdisi ve bunun h(x1) özeti varken, h(x1) = h(x2) şartını sağlayan")
    print("   farklı bir x2 girdisi bulmak bilgisayarsal olarak imkansız olmalıdır.")
    print("   Bu özellik, mevcut bir mesajın yerine sahtesinin konulmasını engeller.")

    # 3. Collision Resistance (Çarpışma Direnci)
    print("\n3. Çarpışma Direnci (Collision Resistance):")
    print("   h(x1) = h(x2) ve x1 != x2 şartlarını sağlayan herhangi bir (x1, x2) çifti bulmak imkansız olmalıdır.")
    print("   Bu, en güçlü hash direnci özelliğidir.")

def birthday_paradox_demo():
    print("\n=== DOĞUM GÜNÜ PARADOKSU VE ÇARPIŞMA (COLLISION) ÖRNEĞİ ===")
    print("n-bitlik bir hash çıkışında çarpışma bulma olasılığı, doğum günü paradoksuna göre O(2^(n/2)) civarındadır.")
    print("Örnek olarak, 12-bitlik (yani 0-4095 arası) çok küçük bir hash fonksiyonu simüle edelim:")
    
    seen_hashes = {}
    attempts = 0
    
    while True:
        attempts += 1
        # Rastgele girdi üret
        x = str(random.random())
        # 12-bit hash (SHA256'nın ilk 3 heksadesimal karakteri)
        h = hashlib.sha256(x.encode()).hexdigest()[:3]
        
        if h in seen_hashes:
            print(f"Çarpışma Bulundu! (Deneme Sayısı: {attempts})")
            print(f"  x1: '{x}' -> Hash: {h}")
            print(f"  x2: '{seen_hashes[h]}' -> Hash: {h}")
            break
        seen_hashes[h] = x

if __name__ == "__main__":
    demo_hash_properties()
    birthday_paradox_demo()
