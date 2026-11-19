
# Program Integral Lipat Dua
# Metode Simpson 1/3

# Input fungsi
f = input("Masukkan fungsi f(x,y): ")
fungsi = eval("lambda x,y: " + f)

# Batas integral dalam (x)
a = float(input("Batas bawah x: "))
b = float(input("Batas atas x: "))
Nx = int(input("Jumlah pembagian Nx: "))

# Batas integral luar (y)
c = float(input("Batas bawah y: "))
d = float(input("Batas atas y: "))
Ny = int(input("Jumlah pembagian Ny: "))

# Pemeriksaan jumlah pembagian
if Nx <= 0 or Ny <= 0 or Nx % 2 != 0 or Ny % 2 != 0:
    print("Jumlah pembagian Nx dan Ny harus positif dan genap")

else:
    hx = (b - a) / Nx
    hy = (d - c) / Ny

    # Tahap 1: Menghitung integral dalam terhadap x
    hasil = []

    print("\nHASIL INTEGRAL DALAM")

    for j in range(Ny + 1):
        y = c + j * hy
        S = 0

        for i in range(Nx + 1):
            x = a + i * hx

            if i == 0 or i == Nx:
                w = 1
            elif i % 2 == 1:
                w = 4
            else:
                w = 2

            S = S + w * fungsi(x, y)

        g = hx * S / 3
        hasil.append(g)

        print("y =", y, "Hasil integral dalam =", g)

    # Tahap 2: Menghitung integral luar terhadap y
    S = 0

    for j in range(Ny + 1):

        if j == 0 or j == Ny:
            w = 1
        elif j % 2 == 1:
            w = 4
        else:
            w = 2

        S = S + w * hasil[j]

    I = hy * S / 3

    # Menampilkan hasil
    print("\nHASIL INTEGRAL LUAR")
    print("Hasil integral lipat dua =", I)
