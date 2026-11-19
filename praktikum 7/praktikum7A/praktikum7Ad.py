
# MENGHITUNG VOLUME BENDA PUTAR
# METODE TRAPESIUM

from math import pi

# Definisi fungsi
def f(x):
    return (1 + (x/2)**2)**2

# Batas integrasi
a = 0
b = 2

# Nilai eksak integral
I_eksak = 56/15
V_eksak = pi * I_eksak

# Jumlah segmen
daftar_N = [2, 4, 8, 16]

print("HASIL PERHITUNGAN VOLUME BENDA PUTAR")

for N in daftar_N:

    # Menghitung langkah integrasi
    h = (b-a)/N
    I = 0

    # Perulangan metode Trapesium
    for i in range(N+1):
        x = a + i*h
        fx = f(x)

        if i == 0 or i == N:
            I = I + fx
        else:
            I = I + 2*fx

    # Menghitung integral numerik
    I = I*h/2

    # Menghitung volume
    V = pi*I

    # Menghitung error
    selisih0 = abs(I_eksak - I)
    error0 = selisih0/I_eksak

    selisih = abs(V_eksak - V)
    error = selisih/V_eksak

    # Menampilkan hasil
    print("Langkah integrasi :", h)
    print("Hasil integral    :", I)
    print("Volume numerik    :", V)
    print("Volume eksak      :", V_eksak)
    print("Selisih integral  :", selisih0)
    print("Error integral (%) :", error0*100, "%")
    print("Selisih volume    :", selisih)
    print("Error (%)         :", error*100, "%")
    print(" ")

