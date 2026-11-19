
# Program Integral Lipat Dua
# Metode Simpson 1/3

# Input fungsi
f = input("Masukkan fungsi f(x,y): ")
fungsi = eval("lambda x,y: " + f)

# Batas integral dalam
c = float(input("Batas bawah y: "))
d = float(input("Batas atas y: "))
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
    hy = (d - c) / Ny
    hx = (b - a) / Nx

    hasil = []
    print(f"{'No':<5} | {'Nilai x':<20} | {'Hasil Integral Dalam (g)':<25}")
    for i in range(Nx + 1):
        x = a + i * hx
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

        print(f"{i+1:<5} | {x:<20} | {g:<25}")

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
