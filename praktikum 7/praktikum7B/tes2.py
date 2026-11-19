
from math import pi, exp

# Konstanta
h_planck = 6.6256e-27
c = 2.99792e10
k = 1.3805e-16
T = 200

# Menghitung konstanta Planck
A1 = 2 * pi * c**2 * h_planck
A2 = h_planck * c / k

# Fungsi Planck
def f(lam):
    return A1 / (lam**5 * (exp(A2 / (lam * T)) - 1))

# Batas integrasi
a = 100
b = 150
N = int(input("Masukkan jumlah segmen N : "))

# Lebar langkah
dx = (b - a) / N

# Perhitungan Simpson 1/3
S = 0

for i in range(N + 1):
    lam = a + i * dx
    nilai = f(lam)

    if i == 0 or i == N:
        w = 1
    elif i % 2 == 1:
        w = 4
    else:
        w = 2

    S = S + w * nilai

    print("i =", i, "lambda =", lam,
          "f(lambda) =", nilai)

# Hasil integral
E = dx * S / 3

print("\nA1 =", A1)
print("A2 =", A2)
print("Lebar langkah =", dx)
print("Energi radiasi =", E)

# SIMULASI ENERGI RADIASI
print("\nSIMULASI ENERGI RADIASI BENDA HITAM")
print("Panjang gelombang (cm)    Energi (erg/cm2/det)")

for i in range(N+1):
    lam = a + i * dx
    energi = f(lam) * dx
    print(lam, "                 ", energi)
