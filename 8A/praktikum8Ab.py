# PENYELESAIAN PERSAMAAN DIFERENSIAL BIASA ORDE 1
# METODE RUNGE-KUTTA ORDE 4

# Input data
x0 = float(input("Masukkan nilai awal x0: "))
y0 = float(input("Masukkan nilai awal y0: "))
h = float(input("Masukkan ukuran langkah (h): "))
xmaks = 2

# Inisialisasi
x = x0
y = y0
n = 0

print("\nHASIL PERHITUNGAN METODE RUNGE-KUTTA ORDE 4")
print("---------------------------------------------------------------")
print(f"{'Iterasi':<10}{'x':<12}{'y':<15}{'k1':<12}{'k2':<12}{'k3':<12}{'k4':<12}")

# Perulangan metode Runge-Kutta orde 4
while x < xmaks:

    # Menghitung k1
    k1 = h * (x * y)

    # Menghitung k2
    k2 = h * ((x + h/2) * (y + k1/2))

    # Menghitung k3
    k3 = h * ((x + h/2) * (y + k2/2))

    # Menghitung k4
    k4 = h * ((x + h) * (y + k3))

    # Menghitung nilai y berikutnya
    ybaru = y + (k1 + 2*k2 + 2*k3 + k4)/6

    # Menghitung nilai x berikutnya
    xbaru = x + h

    # Menampilkan hasil
    print(f"{n:<10}{x:<12.4f}{y:<15.6f}{k1:<12.6f}{k2:<12.6f}{k3:<12.6f}{k4:<12.6f}")

    # Memperbarui nilai
    x = xbaru
    y = ybaru
    n = n + 1

print("---------------------------------------------------------------")
print("Solusi akhir y(2) =", y)
print("Perhitungan selesai")