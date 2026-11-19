
# MENGHITUNG PANAS TOTAL KOLEKTOR SURYA
# METODE TRAPESIUM

# Data diketahui
A = 150000
eab = 0.45

# Data pengukuran
q = [
    0.1, 1.62, 5.32, 6.29, 7.8, 8.81, 8.00,
    8.57, 8.03, 7.04, 6.27, 5.56, 3.54, 1.0
]

# Batas integrasi
a = 0
b = 13
N = 13

# Menghitung lebar segmen
h = (b-a)/N

# Inisialisasi integral
I = 0

# Proses perhitungan
for i in range(N+1):
    t = a + i*h
    qt = q[i]

    if i == 0 or i == N:
        I = I + qt
    else:
        I = I + 2*qt

# Menghitung integral
I = I*h/2

# Menghitung panas total
H = eab*A*I

# Menampilkan hasil
print("\nHASIL PERHITUNGAN")
print("Jumlah segmen :", N)
print("Lebar segmen  :", h)
print("Hasil integral:", I)
print("Efisiensi     :", eab)
print("Luas panel    :", A, "cm^2")
print("Panas total   :", H, "kalori")
