# -*- coding: utf-8 -*-
"""
03. AES (Advanced Encryption Standard) — 1 Round İşlemleri
Sınav Çalışma Notlarındaki Konuların Kod Yapısı:
- 4x4 State Matrisi
- 1 Round içindeki 4 katman (SubBytes, ShiftRows, MixColumns, AddRoundKey)
- ShiftRows Gösterimi (Satır kaydırmalar)
- MixColumns mantığı (GF(2^8) çarpımı)
"""

# Basit AES S-Box (bazı örnek değerler)
AES_SBOX = {
    0x00: 0x63, 0x12: 0xc9, 0x19: 0xd4, 0x45: 0x6e,
    0x9a: 0xb4, 0x7b: 0x21, 0xd4: 0x48, 0x2f: 0x15
}

def print_state(state, label):
    print(f"\n--- State Matrisi: {label} ---")
    for i in range(4):
        row_str = " | ".join(f"0x{state[i][j]:02x}" for j in range(4))
        print(f" Satır {i}: [ {row_str} ]")

def sub_bytes(state):
    print("\n[Adım 1] SubBytes: Her byte bağımsız olarak S-Box tablosuna göre dönüştürülür.")
    new_state = [[0]*4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            val = state[i][j]
            # Örnek S-Box'ta yoksa rastgele bir dönüşüm gösterelim
            new_state[i][j] = AES_SBOX.get(val, (val ^ 0x63) & 0xFF)
    return new_state

def shift_rows(state):
    print("\n[Adım 2] ShiftRows: Satırlar sola dairesel olarak kaydırılır.")
    print("  Satır 0: 0 byte kaydırılır.")
    print("  Satır 1: 1 byte sola kaydırılır.")
    print("  Satır 2: 2 byte sola kaydırılır.")
    print("  Satır 3: 3 byte sola kaydırılır.")
    
    new_state = [[0]*4 for _ in range(4)]
    # Row 0
    new_state[0] = state[0][:]
    # Row 1
    new_state[1] = state[1][1:] + state[1][:1]
    # Row 2
    new_state[2] = state[2][2:] + state[2][:2]
    # Row 3
    new_state[3] = state[3][3:] + state[3][:3]
    return new_state

def mix_columns(state):
    print("\n[Adım 3] MixColumns: Her sütun GF(2^8) alanında 4x4 sabit bir matris ile çarpılır.")
    print("  Bu adım difüzyon sağlar. Son roundda yapılmaz!")
    # Basit bir XOR karıştırmasıyla GF(2^8) çarpımını sembolize edelim
    new_state = [[0]*4 for _ in range(4)]
    for col in range(4):
        # Sütundaki byte'lar
        c0 = state[0][col]
        c1 = state[1][col]
        c2 = state[2][col]
        c3 = state[3][col]
        
        # Basit bir lineer kombinasyon simülasyonu
        new_state[0][col] = (c0 ^ c1 ^ c2 ^ c3) & 0xFF
        new_state[1][col] = (c1 ^ c2 ^ c3) & 0xFF
        new_state[2][col] = (c2 ^ c3 ^ c0) & 0xFF
        new_state[3][col] = (c3 ^ c0 ^ c1) & 0xFF
    return new_state

def add_round_key(state, key):
    print("\n[Adım 4] AddRoundKey: State matrisi ile round anahtarı bitwise XOR'lanır.")
    new_state = [[0]*4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            new_state[i][j] = state[i][j] ^ key[i][j]
    return new_state

if __name__ == "__main__":
    # 16 byte veri (State Matrisi sütun sütun doldurulur)
    # Notlardaki ShiftRows görseline benzemesi için hücreleri isimlendirelim:
    # b0  b4  b8  b12
    # b1  b5  b9  b13
    # b2  b6  b10 b14
    # b3  b7  b11 b15
    initial_state = [
        [0x00, 0x04, 0x08, 0x0c], # b0,  b4,  b8,  b12
        [0x01, 0x05, 0x09, 0x0d], # b1,  b5,  b9,  b13
        [0x02, 0x06, 0x0a, 0x0e], # b2,  b6,  b10, b14
        [0x03, 0x07, 0x0b, 0x0f]  # b3,  b7,  b11, b15
    ]
    
    # Basit bir Round Anahtarı (XOR için)
    round_key = [
        [0x10, 0x20, 0x30, 0x40],
        [0x11, 0x21, 0x31, 0x41],
        [0x12, 0x22, 0x32, 0x42],
        [0x13, 0x23, 0x33, 0x43]
    ]
    
    print_state(initial_state, "Başlangıç (Plaintext / Önceki Round Çıktısı)")
    
    # 1. SubBytes
    state = sub_bytes(initial_state)
    print_state(state, "SubBytes Sonrası")
    
    # 2. ShiftRows
    state = shift_rows(state)
    print_state(state, "ShiftRows Sonrası")
    
    # 3. MixColumns
    state = mix_columns(state)
    print_state(state, "MixColumns Sonrası")
    
    # 4. AddRoundKey
    state = add_round_key(state, round_key)
    print_state(state, "AddRoundKey Sonrası (Round Çıktısı)")
