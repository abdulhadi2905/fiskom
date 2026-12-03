
import math

# Fungsi persamaan diferensial
def f(t, T):
    rho = 300
    v = 0.001
    A = 0.25
    c = 900
    hc = 30
    epsilon = 0.8
    sigma = 5.67e-8
    Ta = 298.15

    return -(A / (rho * c * v)) * (
        epsilon * sigma * (T**4 - Ta**4)
        + hc * (T - Ta)
    )

# Input data
T0 = float(input("Masukkan suhu awal logam (K): "))
t0 = 0
ta = 180
h = 0.01

# Menghitung jumlah iterasi
N = int((ta - t0) / h)

# Nilai awal
t = t0
T = T0

print("\nHasil Perhitungan Metode Euler")
print("===================================")
print("Waktu (s)\tSuhu (K)")
print("===================================")
print(f"{t:.2f}\t\t{T:.6f}")

# Perulangan metode Euler
for i in range(1, N + 1):
    Tbaru = T + h * f(t, T)
    t = t + h
    T = Tbaru

    if i % 100 == 0:
        print(f"{t:.2f}\t\t{T:.6f}")

print("===================================")
print("Suhu akhir =", T, "K")
print("Suhu akhir =", T - 273.15, "derajat C")
