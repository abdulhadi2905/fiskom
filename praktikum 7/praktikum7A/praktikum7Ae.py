
# MENGHITUNG JARAK PENERJUN PAYUNG
# METODE TRAPESIUM

from math import exp

# Diketahui
g = 9.8
m = 70
c = 12.5

# Fungsi kecepatan
def v(t):
    return (g*m/c) * (1 - exp(-c*t/m))

# Batas integrasi
a = 0
b = 15
N = int(input("Masukkan jumlah segmen N : "))

# Menghitung lebar segmen
h = (b-a)/N

# Inisialisasi integral
I = 0

# Proses perhitungan
for i in range(N+1):
    t = a + i*h
    vt = v(t)

    if i == 0 or i == N:
        I = I + vt
    else:
        I = I + 2*vt

# Menghitung hasil integral
I = I*h/2

# Menampilkan hasil
print("\nHASIL PERHITUNGAN")
print("Jumlah segmen :", N)
print("Lebar segmen  :", h)
print("Jarak         :", I, "meter")
