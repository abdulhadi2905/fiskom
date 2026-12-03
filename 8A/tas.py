# PENYELESAIAN PERSAMAAN DIFERENSIAL BIASA ORDE 1
# METODE RUNGE-KUTTA ORDE 4

# Input data
t0 = float(input("Masukkan waktu awal (t0): "))
ta = float(input("Masukkan waktu akhir (ta): "))
y0 = float(input("Masukkan nilai awal (y0): "))
h = float(input("Masukkan ukuran langkah (h): "))

# Menghitung jumlah iterasi
N = int((ta - t0) / h)

# Inisialisasi
t = t0
y = y0

print("\nHASIL PERHITUNGAN RUNGE-KUTTA ORDE 4")
print("-----------------------------------------------")
print(f"{'Iterasi':<10}{'Waktu (t)':<15}{'Nilai (y)':<15}")

# Perulangan Runge-Kutta orde 4
for i in range(1, N + 1):

    # Menghitung k1
    k1 = h * (y - t**2 + 1)

    # Menghitung k2
    k2 = h * ((y + k1/2) - (t + h/2)**2 + 1)

    # Menghitung k3
    k3 = h * ((y + k2/2) - (t + h/2)**2 + 1)

    # Menghitung k4
    k4 = h * ((y + k3) - (t + h)**2 + 1)

    # Menghitung nilai y berikutnya
    y = y + (k1 + 2*(k2 + k3) + k4)/6

    # Menghitung waktu berikutnya
    t = t + h

    # Menampilkan hasil
    print(f"{i:<10}{t:<15.4f}{y:<15.6f}")

print("-----------------------------------------------")
print("Nilai akhir y =", y)
print("Perhitungan selesai")