
# PENYELESAIAN PERSAMAAN DIFERENSIAL BIASA ORDE 1
# METODE EULER

# Persamaan diferensial: dy/dx + 2y = 0
# dy/dx = -2y

# Definisi fungsi
def f(x, y):
    return -2 * y

# Input data
x0 = float(input("Masukkan nilai awal x0: "))
y0 = float(input("Masukkan nilai awal y0: "))
xa = float(input("Masukkan batas akhir x: "))
h = float(input("Masukkan ukuran langkah h: "))

# Menghitung jumlah iterasi
N = round((xa - x0) / h)

# Pemeriksaan data
if h <= 0 or xa < x0:
    print("Data input tidak valid!")

elif abs(x0 + N*h - xa) > 1e-9:
    print("Batas akhir harus sesuai dengan ukuran langkah!")

else:
    # Inisialisasi
    x = x0
    y = y0

    print("\nHASIL PERHITUNGAN METODE EULER")
    print("------------------------------------------")
    print(f"{'Iterasi':<10}{'x':<12}{'y':<18}")

    # Menampilkan nilai awal
    print(f"{0:<10}{x:<12.4f}{y:<18.10f}")

    # Perulangan metode Euler
    for i in range(1, N + 1):

        # Menghitung nilai y berikutnya
        ybaru = y + h * f(x, y)

        # Memperbarui nilai x dan y
        x = x + h
        y = ybaru

        # Menampilkan hasil
        print(f"{i:<10}{x:<12.4f}{y:<18.10f}")

    print("------------------------------------------")
    print("Nilai akhir y =", y)
    print("Perhitungan selesai")
