
# PENYELESAIAN PERSAMAAN DIFERENSIAL BIASA ORDE 1
# METODE MILNE

# Input data
x0 = 0
y0 = 1
h = 0.01
xa = 2

# Menghitung jumlah iterasi
N = int((xa - x0) / h)

# Fungsi diferensial
def f(x, y):
    return x * y

# Inisialisasi
x = [x0 + i*h for i in range(N+1)]
y = [0] * (N+1)
F = [0] * (N+1)

y[0] = y0
F[0] = f(x[0], y[0])

# Menghitung tiga nilai awal dengan RK4
for i in range(3):

    k1 = h * f(x[i], y[i])
    k2 = h * f(x[i] + h/2, y[i] + k1/2)
    k3 = h * f(x[i] + h/2, y[i] + k2/2)
    k4 = h * f(x[i] + h, y[i] + k3)

    y[i+1] = y[i] + (k1 + 2*k2 + 2*k3 + k4)/6
    F[i+1] = f(x[i+1], y[i+1])

# Menampilkan nilai awal
print("\nHASIL PERHITUNGAN METODE MILNE")
print("------------------------------------------------")
print(f"{'Iterasi':<10}{'x':<12}{'y':<15}")
for i in range(4):
    print(f"{i:<10}{x[i]:<12.4f}{y[i]:<15.10f}")

# Proses prediktor dan korektor Milne
toleransi = 0.000000000001

for i in range(3, N):

    # Prediktor Milne
    yp = y[i-3] + (4*h/3) * (
        2*F[i] - F[i-1] + 2*F[i-2]
    )

    # Menghitung fungsi dari nilai prediksi
    fp = f(x[i+1], yp)

    # Korektor Milne
    yc = y[i-1] + (h/3) * (
        fp + 4*F[i] + F[i-1]
    )

    # Mengulangi koreksi sampai konvergen
    while True:
        fc = f(x[i+1], yc)

        ybaru = y[i-1] + (h/3) * (
            fc + 4*F[i] + F[i-1]
        )

        if abs(ybaru - yc) < toleransi:
            yc = ybaru
            break

        yc = ybaru

    # Menyimpan hasil koreksi
    y[i+1] = yc
    F[i+1] = f(x[i+1], y[i+1])

    # Menampilkan hasil
    print(f"{i+1:<10}{x[i+1]:<12.4f}{y[i+1]:<15.10f}")

print("------------------------------------------------")
print("Nilai akhir y(2) =", y[N])
print("Perhitungan selesai")
