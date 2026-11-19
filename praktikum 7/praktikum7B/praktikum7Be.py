
# MENGHITUNG MASSA FLAT
# METODE SIMPSON 1/3

from math import sin, exp

# Fungsi massa jenis
def f(x, y):
    return 1 / (x + y)**2

# Batas integral
a = float(input("Masukkan batas bawah x: "))
b = 10

# Jumlah interval
Nx = int(input("Masukkan jumlah interval x: "))
Ny = int(input("Masukkan jumlah interval y: "))

# Pemeriksaan interval
if Nx <= 0 or Ny <= 0 or Nx % 2 != 0 or Ny % 2 != 0:
    print("Jumlah interval harus positif dan genap")

elif a <= 0 or a >= b:
    print("Batas bawah x harus lebih besar dari 0 dan kurang dari 10")

else:
    # Lebar langkah integral luar
    hx = (b - a) / Nx

    # Integral dalam
    hasil = []

    for i in range(Nx + 1):
        x = a + i * hx

        # Batas integral dalam
        c = 0
        d = exp(-sin(2*x))

        hy = (d - c) / Ny
        Sy = 0

        for j in range(Ny + 1):
            y = c + j * hy

            if j == 0 or j == Ny:
                w = 1
            elif j % 2 == 1:
                w = 4
            else:
                w = 2

            Sy = Sy + w * f(x, y)

        # Hasil integral dalam
        g = hy * Sy / 3
        hasil.append(g)

        print("x =", x, "Integral dalam =", g)

    # Integral luar
    Sx = 0

    for i in range(Nx + 1):
        if i == 0 or i == Nx:
            w = 1
        elif i % 2 == 1:
            w = 4
        else:
            w = 2

        Sx = Sx + w * hasil[i]

    # Hasil massa
    M = hx * Sx / 3

    print("\nHASIL PERHITUNGAN")
    print("Batas bawah x =", a)
    print("Batas atas x =", b)
    print("Lebar langkah x =", hx)
    print("Massa flat =", M)
