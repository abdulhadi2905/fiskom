
import math

# Fungsi persamaan diferensial
def f(x, y):
    return (2 * (3 * y + 7)) / (1 + math.sqrt(1 + 4 * x * (3 * y + 7)))

# Input data
x0 = float(input("Masukkan nilai x awal: "))
y0 = float(input("Masukkan nilai y awal: "))
xa = float(input("Masukkan nilai x akhir: "))
h = 0.01

# Menghitung jumlah iterasi
N = int((xa - x0) / h)

# Nilai awal
x = x0
y = y0

print("\nHasil Perhitungan Metode Euler")
print("================================")
print("No\t x\t\t y")
print("================================")
print(f"0\t {x:.2f}\t\t {y:.10f}")

# Perulangan metode Euler
for i in range(1, N + 1):
    ybaru = y + h * f(x, y)
    x = x + h
    y = ybaru

    print(f"{i}\t {x:.2f}\t\t {y:.10f}")

print("================================")
print("Nilai y akhir =", y)
