
# MENGHITUNG JARAK MOBIL
# METODE TRAPESIUM

# Data diketahui
M = float(input("Masukkan massa mobil M : "))
N = int(input("Masukkan jumlah segmen N : "))
Ie = float(input("Masukkan nilai eksak integral: "))

beta = 8.276
k = 2000

# Fungsi integrasi
def f(v):
    return (M*v**2)/(beta*v**2+k)

# Batas integrasi
a = 15
b = 30

# Menghitung lebar segmen
h = (b-a)/N

# Inisialisasi integral
I = 0

# Proses perhitungan
for i in range(N+1):
    v = a + i*h
    fv = f(v)

    if i == 0 or i == N:
        I = I + fv
    else:
        I = I + 2*fv

# Menghitung jarak
I = I*h/2

selisih = abs(Ie - I)
error = abs(selisih / Ie)

# Menampilkan hasil
print("\nHASIL PERHITUNGAN")
print("Lebar segmen      :", h)
print("Jarak mobil       :", I, "meter")
print("Jarak mobil eksak :", Ie, "meter")
print("Selisih           :", selisih)
print("Error             :", error)
print("Error (%)         :", error * 100, "%")

