# hesaplamalar.py
def toplama():
    print("Toplama işlemi yapan programın kodları")
    input()

def carpma():
    print("Toplama işlemi yapan programın kodları")
    input()

def hesapmenu():
    print("\033[1;32;40m")
    #print("╔"+"═"*20+"╗")
    print("╔═════════════════════╗")
    print("║\033[1;31;40m   HESAPLAMALAR  \033[1;32;40m    ║")
    print("║                     ║")
    print("║  1-Toplama          ║")
    print("║  2-Çıkarma          ║")
    print("║  3-Çarpma           ║")
    print("║  2-Bölme            ║")
    print("║  3-Kare alan hesabı ║")
    print("║  4-Faktoriyel bulma ║")
    print("║  5-                 ║")
    print("║  6-                 ║")
    print("║  7-                 ║")
    print("║                     ║")
    print("║    Seçimiz nedir?   ║")
    print("╚═════════════════════╝")
    secim = input()
    if secim == "1":
        toplama()

