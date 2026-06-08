# -*- coding: utf-8 -*-
"""
07. Keccak (SHA-3) Algoritması ve Sünger Yapısı
Sınav Çalışma Notlarındaki Konuların Kod Yapısı:
- Sponge (Sünger) Tasarımı (Absorb ve Squeeze Aşamaları)
- Keccak-f Permütasyonunun 5 Adımı: theta, rho, pi, chi, iota
"""

def explain_sponge_construction():
    print("=== KECCAK SÜNGER (SPONGE) YAPISI ===")
    print("Sünger yapısı iki ana aşamadan oluşur:")
    print("\n1. Absorbing (Emme) Aşaması:")
    print("   - Mesaj bloklara (M0, M1, ...) bölünür.")
    print("   - Her mesaj bloğu, iç durum matrisinin (state) ilk kısımları ile XOR'lanır (r bit).")
    print("   - Ardından Keccak-f[1600] permütasyon fonksiyonu çalıştırılarak tüm durum karıştırılır.")
    
    print("\n2. Squeezing (Sıkma) Aşaması:")
    print("   - İstenilen uzunlukta hash çıktısı elde edilene kadar state matrisinden bitler okunur.")
    print("   - Her okumadan sonra Keccak-f permütasyonu tekrar çalıştırılarak yeni bitler üretilir.")

def explain_keccak_f_steps():
    print("\n=== KECCAK-F[1600] PERMÜTASYONUNUN 5 ADIMI (HER ROUND) ===")
    print("Keccak-f fonksiyonunun bir round'u 5 adımdan oluşur:")
    
    steps = {
        "theta (θ)": "Her bite komşu sütunların XOR'u eklenerek karıştırma sağlanır (Difüzyon).",
        "rho (ρ)": "Her 64-bitlik kelime (lane) belirli bir sabit miktarda dairesel olarak kaydırılır.",
        "pi (π)": "Matristeki kelimelerin (lane'lerin) konumları karıştırılarak yer değiştirilir.",
        "chi (χ)": "Tek doğrusal olmayan adımdır. Bitler komşu bitlerin AND ve NOT kapılarıyla XOR'lanır (S-Box işlevi görür).",
        "iota (ι)": "Her round için farklı olan bir 'Round Sabiti' XOR'lanır. Bu adım simetriyi kırar."
    }
    
    for name, desc in steps.items():
        print(f" - {name:10s} : {desc}")

if __name__ == "__main__":
    explain_sponge_construction()
    explain_keccak_f_steps()
