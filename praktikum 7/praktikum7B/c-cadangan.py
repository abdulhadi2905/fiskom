import math  # <--- 1. TAMBAHAN: agar sin, log (ln), dan exp bisa dibaca

# Program Integral Lipat Dua
# Metode Simpson 1/3

# Input fungsi
f = input("Masukkan fungsi f(x,y): ")
fungsi = eval("lambda x,y: " + f, {"math": math, "sin": math.sin, "cos": math.cos, "exp": math.exp, "log": math.log})

# Batas integral dalam (berupa fungsi x)
c_input = input("Batas bawah y (dalam fungsi x): ")  # <--- 2. PERUBAHAN: input sebagai string/fungsi
d_input = input("Batas atas y (dalam fungsi x): ")   # <--- 2. PERUBAHAN: input sebagai string/fungsi
batas_bawah_y = eval("lambda x: " + c_input, {"math": math, "sin": math.sin, "cos": math.cos, "exp": math.exp, "log": math.log})
batas_atas_y = eval("lambda x: " + d_input, {"math": math, "sin": math.sin, "cos": math.cos, "exp": math.exp, "log": math.log})
Ny = int(input("Jumlah pembagian Ny: "))

# Batas integral luar
a = float(input("Batas bawah x: "))
b = float(input("Batas atas x: "))
Nx = int(input("Jumlah pembagian Nx: "))

# Pemeriksaan jumlah pembagian
if Nx % 2 != 0 or Ny % 2 != 0:
    print("Jumlah pembagian harus genap")

else:
    # Tahap 1: Integral dalam
    hx = (b - a) / Nx

    hasil = []
    print(f"\n{'No':<5} | {'Nilai x':<20} | {'Hasil Integral Dalam (g)':<25}")
    for i in range(Nx + 1):
        x = a + i * hx
        
        # <--- 3. PERUBAHAN: Hitung batas c, d, dan hy di dalam loop x
        c = batas_bawah_y(x)
        d = batas_atas_y(x)
        hy = (d - c) / Ny
        
        S = 0

        for j in range(Ny + 1):
            y = c + j * hy

            if j == 0 or j == Ny:
                w = 1
            elif j % 2 == 1:
                w = 4
            else:
                w = 2

            S = S + w * fungsi(x, y)

        g = hy * S / 3
        hasil.append(g)

        print(f"{i+1:<5} | {x:<20.6f} | {g:<25.6f}")

    # Tahap 2: Integral luar
    S = 0

    for i in range(Nx + 1):

        if i == 0 or i == Nx:
            w = 1
        elif i % 2 == 1:
            w = 4
        else:
            w = 2

        S = S + w * hasil[i]

    I = hx * S / 3

    print("\nHasil integral lipat dua =", I)