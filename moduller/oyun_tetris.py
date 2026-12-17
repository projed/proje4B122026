# moduller/oyun_tetris.py
import random
import tkinter as tk

GENISLIK, YUKSEKLIK = 10, 20
BOYUT = 30
HIZ_MS = 400

SEKILLER = {
    "I": ("#00f0f0", [[(0, 1), (1, 1), (2, 1), (3, 1)], [(2, 0), (2, 1), (2, 2), (2, 3)]]),
    "O": ("#f0f000", [[(1, 0), (2, 0), (1, 1), (2, 1)]]),
    "T": ("#a000f0", [[(1, 0), (0, 1), (1, 1), (2, 1)], [(1, 0), (1, 1), (2, 1), (1, 2)], [(0, 1), (1, 1), (2, 1), (1, 2)], [(1, 0), (0, 1), (1, 1), (1, 2)]]),
    "S": ("#00f000", [[(1, 0), (2, 0), (0, 1), (1, 1)], [(1, 0), (1, 1), (2, 1), (2, 2)]]),
    "Z": ("#f00000", [[(0, 0), (1, 0), (1, 1), (2, 1)], [(2, 0), (1, 1), (2, 1), (1, 2)]]),
    "J": ("#0000f0", [[(0, 0), (0, 1), (1, 1), (2, 1)], [(1, 0), (2, 0), (1, 1), (1, 2)], [(0, 1), (1, 1), (2, 1), (2, 2)], [(1, 0), (1, 1), (0, 2), (1, 2)]]),
    "L": ("#f0a000", [[(2, 0), (0, 1), (1, 1), (2, 1)], [(1, 0), (1, 1), (1, 2), (2, 2)], [(0, 1), (1, 1), (2, 1), (0, 2)], [(0, 0), (1, 0), (1, 1), (1, 2)]]),
}


class Tetris:
    def __init__(self, root):
        self.root = root
        self.root.title("Tetris - Tkinter")

        self.skor = 0
        self.oyun_bitti = False

        self.skor_etiketi = tk.Label(root, text="Skor: 0", font=("Arial", 14, "bold"))
        self.skor_etiketi.pack(pady=5)

        self.tuval = tk.Canvas(
            root,
            width=GENISLIK * BOYUT,
            height=YUKSEKLIK * BOYUT,
            bg="#111111",
            highlightthickness=0,
        )
        self.tuval.pack()

        self.tahta = [[None for _ in range(GENISLIK)] for _ in range(YUKSEKLIK)]
        self.yeni_parca()

        self.root.bind("<Left>", lambda e: self.hareket(-1, 0))
        self.root.bind("<Right>", lambda e: self.hareket(1, 0))
        self.root.bind("<Down>", lambda e: self.hareket(0, 1))
        self.root.bind("<Up>", lambda e: self.dondur())
        self.root.bind("r", lambda e: self.yeniden_baslat())

        self.adim()

    def yeni_parca(self):
        tur = random.choice(list(SEKILLER.keys()))
        renk, donusler = SEKILLER[tur]
        self.parca = {
            "renk": renk,
            "donusler": donusler,
            "donus": 0,
            "x": GENISLIK // 2 - 2,
            "y": 0,
        }
        if not self.uygun_mu(self.parca["x"], self.parca["y"], self.parca["donus"]):
            self.oyun_bitti = True

    def hucreler(self, x, y, donus):
        return [(x + dx, y + dy) for dx, dy in self.parca["donusler"][donus]]

    def uygun_mu(self, x, y, donus):
        for hx, hy in self.hucreler(x, y, donus):
            if hx < 0 or hx >= GENISLIK or hy >= YUKSEKLIK:
                return False
            if hy >= 0 and self.tahta[hy][hx] is not None:
                return False
        return True

    def hareket(self, dx, dy):
        if self.oyun_bitti:
            return
        nx, ny = self.parca["x"] + dx, self.parca["y"] + dy
        if self.uygun_mu(nx, ny, self.parca["donus"]):
            self.parca["x"], self.parca["y"] = nx, ny
            self.ciz()
            return True
        return False

    def dondur(self):
        if self.oyun_bitti:
            return
        yeni_donus = (self.parca["donus"] + 1) % len(self.parca["donusler"])
        if self.uygun_mu(self.parca["x"], self.parca["y"], yeni_donus):
            self.parca["donus"] = yeni_donus
            self.ciz()

    def sabitle_ve_temizle(self):
        for hx, hy in self.hucreler(self.parca["x"], self.parca["y"], self.parca["donus"]):
            if 0 <= hy < YUKSEKLIK and 0 <= hx < GENISLIK:
                self.tahta[hy][hx] = self.parca["renk"]

        dolu_olmayan = [satir for satir in self.tahta if any(h is None for h in satir)]
        silinen = YUKSEKLIK - len(dolu_olmayan)
        if silinen > 0:
            self.tahta = [[None for _ in range(GENISLIK)] for _ in range(silinen)] + dolu_olmayan
            self.skor += silinen * 100
            self.skor_etiketi.config(text=f"Skor: {self.skor}")

        self.yeni_parca()

    def adim(self):
        if not self.oyun_bitti:
            if not self.hareket(0, 1):
                self.sabitle_ve_temizle()
            self.ciz()
            self.root.after(HIZ_MS, self.adim)
        else:
            self.ciz()
            self.tuval.create_text(
                GENISLIK * BOYUT // 2,
                YUKSEKLIK * BOYUT // 2,
                text="OYUN BİTTİ\nYeniden: R",
                fill="white",
                font=("Arial", 18, "bold"),
                justify="center",
            )

    def kare_ciz(self, x, y, renk):
        x1, y1 = x * BOYUT, y * BOYUT
        self.tuval.create_rectangle(x1, y1, x1 + BOYUT, y1 + BOYUT, fill=renk, outline="#222222")

    def ciz(self):
        self.tuval.delete("all")
        for y in range(YUKSEKLIK):
            for x in range(GENISLIK):
                if self.tahta[y][x]:
                    self.kare_ciz(x, y, self.tahta[y][x])
        if not self.oyun_bitti:
            for hx, hy in self.hucreler(self.parca["x"], self.parca["y"], self.parca["donus"]):
                if hy >= 0:
                    self.kare_ciz(hx, hy, self.parca["renk"])

    def yeniden_baslat(self):
        self.skor = 0
        self.oyun_bitti = False
        self.skor_etiketi.config(text="Skor: 0")
        self.tahta = [[None for _ in range(GENISLIK)] for _ in range(YUKSEKLIK)]
        self.yeni_parca()
        self.adim()

def tetrisoyna():
    pencere = tk.Tk()
    Tetris(pencere)
    pencere.mainloop()

if __name__ == "__main__":
    tetrisoyna()