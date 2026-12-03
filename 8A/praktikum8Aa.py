# PENYELESAIAN PERSAMAAN DIFERENSIAL BIASA ORDE 1
# METODE EULER

# Input data
t0 = float(input("Masukkan waktu awal (t0): "))
y0 = float(input("Masukkan nilai awal (y0): "))
h = float(input("Masukkan ukuran langkah (h): "))
tmaks = float(input("Masukkan waktu maksimum: "))

# Inisialisasi
t = t0
y = y0
n = 0

print("\nHASIL PERHITUNGAN METODE EULER")
print("---------------------------------------------")
print(f"{'Iterasi':<12}{'Waktu (t)':<15}{'Nilai (y)':<15}")

# Perulangan metode Euler
while t <= tmaks:

    # Menghitung turunan
    f = y - t**2 + 1

    # Menampilkan hasil
    print(f"{n:<12}{t:<15.4f}{y:<15.6f}")

    # Menghitung nilai berikutnya
    ybaru = y + h * f
    tbaru = t + h

    # Memperbarui nilai
    y = ybaru
    t = tbaru
    n = n + 1

print("---------------------------------------------")
print("Solusi akhir y =", y if abs(t - tmaks) < 1e-10 else "Lihat nilai pada iterasi terakhir")
print("Perhitungan selesai")