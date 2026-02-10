import os

# Labirent (Daha basit 3x3 bir yapı ile test edelim)
harita = [
    ["#", "#", "#", "#", "#"],
    ["#", "P", " ", " ", "#"],
    ["#", "#", "#", " ", "#"],
    ["#", "E", " ", " ", "#"],
    ["#", "#", "#", "#", "#"]
]

# Oyuncunun konumu (Satır 1, Sütun 1)
y, x = 1, 1

print("--- VS CODE LABİRENT TESTİ ---")
print("Hareket için W, A, S, D yazıp ENTER tuşuna bas.\n")

while True:
    # Haritayı her seferinde yazdır
    for satir in harita:
        print(" ".join(satir))
    
    secim = input("\nHamleniz (W/A/S/D): ").upper()

    # Eğer hiçbir şey yazmadan Enter'a basılırsa hata vermemesi için
    if not secim:
        continue

    ny, nx = y, x # Yeni koordinat adayları

    if secim == "W": ny -= 1
    elif secim == "S": ny += 1
    elif secim == "A": nx -= 1
    elif secim == "D": nx += 1
    elif secim == "Q": break # Çıkış için Q

    # Hareket Kontrolü
    hedef = harita[ny][nx]

    if hedef == "#":
        print("\n>> DUVAR! Başka yöne git.\n")
    elif hedef == "E":
        print("\n*** TEBRİKLER, ÇIKIŞA ULAŞTIN! ***")
        break
    else:
        # Eski yeri boşalt, yeni yere geç
        harita[y][x] = " "
        y, x = ny, nx
        harita[y][x] = "P"
        print("\n" * 5) # Ekranı yukarı kaydırır