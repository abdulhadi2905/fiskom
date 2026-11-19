
# Program Integral Lipat Dua
# Metode Simpson 1/3
from math import sin, exp, pi

# Fungsi
f = input("Masukkan fungsi f(x,y): ")
fungsi = eval("lambda x,y: " + f)

# Batas integral dalam (y)
c = 0

# Batas integral luar (x)
a = 0
b = pi

# Jumlah interval
Nx = 10
Ny = 10

# Menghitung lebar langkah integral luar
hx = (b - a) / Nx

# Tahap 1: Menghitung integral dalam
hasil = []

print("HASIL INTEGRAL DALAM")

for i in range(Nx + 1):
    x = a + i * hx

    # Batas atas integral dalam bergantung pada x
    d = sin(x)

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

    print("x =", x, "Hasil integral dalam =", g)

# Tahap 2: Menghitung integral luar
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

# Hasil akhir
print("\nHASIL INTEGRAL LUAR")
print("Hasil integral lipat dua =", I)
