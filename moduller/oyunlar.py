# moduller/oyunlar.py

def oyunmenu():
    print("\033[1;32;40m")
    #print("╔"+"═"*20+"╗")
    print("╔═════════════════════╗")
    print("║\033[1;31;40m   OYUNLAR  \033[1;32;40m    ║")
    print("║                     ║")
    print("║  1- taş-kağıt-makas ║")
    print("║  2- adam asmaca     ║")
    print("║  3- yılan           ║")
    print("║  4- Tetris          ║")
    print("║  3-                 ║")
    print("║                     ║")
    print("║    Seçimiz nedir?   ║")
    print("╚═════════════════════╝")
    secim = input()
    if secim == "1":
        import moduller.oyun_taskagitmakas
        moduller.oyun_taskagitmakas.tkmoyna()
    elif secim == "4":
        import moduller.oyun_tetris
        moduller.oyun_tetris.tetrisoyna()

