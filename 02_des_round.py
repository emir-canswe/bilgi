# -*- coding: utf-8 -*-
"""
02. DES (Data Encryption Standard) — 1 Round ve f Fonksiyonu
Sınav Çalışma Notlarındaki Konuların Kod Yapısı:
- Key Schedule (C_0, D_0 ve Kaydırma Miktarları)
- f Fonksiyonu Adımları (Expansion, XOR, S-Box, Permütasyon P)
- S-Box kullanımı (6-bit giriş -> 4-bit çıkış)
"""

# Gerçek DES S-Box 1 Tablosu
S_BOX_1 = [
    [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
    [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
    [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
    [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13]
]

def print_binary(val, bits):
    return bin(val)[2:].zfill(bits)

def key_schedule_demo():
    print("\n=== DES ANAHTAR PLANI (KEY SCHEDULE) GÖSTERİMİ ===")
    print("64-bit anahtar PC-1 permütasyonu ile 56-bite düşürülür ve iki adet 28-bitlik C0, D0 parçasına bölünür.")
    print("Her roundda kaydırma miktarı:")
    print("Round 1, 2, 9, 16 -> 1 bit Sola Kaydırma")
    print("Diğer Roundlar -> 2 bit Sola Kaydırma")
    
    # Basit bir 28-bitlik C0 ve D0 gösterimi
    C = 0b1100110011001100110011001100
    D = 0b1010101010101010101010101010
    
    print(f"Başlangıç C0: {print_binary(C, 28)}")
    print(f"Başlangıç D0: {print_binary(D, 28)}")
    
    for round_num in range(1, 17):
        shift = 1 if round_num in [1, 2, 9, 16] else 2
        # 28-bit dairesel sola kaydırma (circular left shift)
        C = ((C << shift) | (C >> (28 - shift))) & 0xFFFFFFF
        D = ((D << shift) | (D >> (28 - shift))) & 0xFFFFFFF
        print(f"Round {round_num:2d} (Kaydırma: {shift} bit) -> C{round_num}: {print_binary(C, 28)} | D{round_num}: {print_binary(D, 28)}")

def s_box_lookup_demo(bits_in):
    """
    bits_in: 6-bitlik bir tam sayı (0-63 arası)
    S-Box giriş: 6 bit. 
    İlk ve son bit (1. ve 6. bitler) -> Satır (0-3)
    Orta 4 bit (2., 3., 4. ve 5. bitler) -> Sütun (0-15)
    """
    if not (0 <= bits_in < 64):
        raise ValueError("Giriş 6-bit olmalıdır (0-63 arası).")
        
    bin_str = print_binary(bits_in, 6)
    
    # Satır bitleri: 1. ve 6. bit
    row_bin = bin_str[0] + bin_str[5]
    row = int(row_bin, 2)
    
    # Sütun bitleri: 2, 3, 4, 5. bitler
    col_bin = bin_str[1:5]
    col = int(col_bin, 2)
    
    val_out = S_BOX_1[row][col]
    bin_out = print_binary(val_out, 4)
    
    print("\n=== DES S-BOX KULLANIMI ===")
    print(f"6-bit Giriş: {bin_str}")
    print(f"Satır Seçimi (İlk ve Son Bit): '{row_bin}' -> Ondalık: {row}")
    print(f"Sütun Seçimi (Orta 4 Bit): '{col_bin}' -> Ondalık: {col}")
    print(f"S-Box 1 [{row}][{col}] Değeri: {val_out} -> 4-bit Çıkış: {bin_out}")
    return val_out

def des_f_function_concept_demo():
    print("\n=== DES f FONKSİYONU 4 ADIM KONSEPTİ ===")
    print("1. Genişletme (Expansion E): 32-bit R(i-1) verisi E-Tablosu ile 48-bite çıkarılır.")
    print("2. XOR İşlemi: Elde edilen 48-bit veri, 48-bitlik Round Anahtarı K(i) ile XOR'lanır.")
    print("3. S-Box (Sıkıştırma): 48-bit veri, 8 adet S-Box'a 6'şar bitlik 8 gruba bölünerek sokulur.")
    print("   Her S-Box 6-biti 4-bite düşürür. Toplam çıkış tekrar 32-bit (8 * 4) olur.")
    print("4. Permütasyon P: 32-bitlik S-Box çıkışı P-Tablosu ile karıştırılarak difüzyon sağlanır.")
    
    # Örnek değerler
    R_prev = 0x12345678 # 32-bit
    K_curr = 0xabcdef123456 # 48-bit
    print(f"\nÖrnek R(i-1): 0x{R_prev:08x} ({print_binary(R_prev, 32)})")
    print(f"Örnek K(i):   0x{K_curr:012x} ({print_binary(K_curr, 48)})")

def feistel_round_concept():
    print("\n=== FEISTEL ROUND YAPISI ===")
    print("Formül:")
    print("  L(i) = R(i-1)")
    print("  R(i) = L(i-1) XOR f(R(i-1), K(i))")
    print("\nBu yapı sayesinde deşifreleme yaparken f fonksiyonunun tersini almaya gerek kalmaz.")

if __name__ == "__main__":
    key_schedule_demo()
    s_box_lookup_demo(0b110101) # Örnek 6 bit giriş
    des_f_function_concept_demo()
    feistel_round_concept()
