
# PRAKTIKUM 8Ag
# GETARAN MASSA-PEGAS DENGAN REDAMAN
# METODE RUNGE-KUTTA ORDE 2 (HEUN)

# Konstanta
k = 200
beta = 5
m = 0.5

# Kondisi awal
t0 = 0.0
ta = 5.0
y1 = 0.1       # Perpindahan awal
y2 = 0.0       # Kecepatan awal
h = 0.01

# Menghitung jumlah iterasi
N = int((ta - t0) / h)

# Nilai awal waktu
t = t0

print("Hasil Perhitungan Metode RK2")
print("---------------------------------------------")
print("Waktu (s)\tPerpindahan (m)\tKecepatan (m/s)")
print("---------------------------------------------")
print(f"{t:.2f}\t\t{y1:.8f}\t{y2:.8f}")

# Perulangan metode RK2
for i in range(1, N + 1):

    # Koefisien tahap pertama
    k1 = h * y2
    l1 = h * (-(beta/m)*y2 - (k/m)*y1)

    # Koefisien tahap kedua
    k2 = h * (y2 + l1)
    l2 = h * (-(beta/m)*(y2 + l1) - (k/m)*(y1 + k1))

    # Menghitung nilai baru
    y1baru = y1 + (k1 + k2)/2
    y2baru = y2 + (l1 + l2)/2

    y1 = y1baru
    y2 = y2baru
    t = t + h

    # Menampilkan hasil setiap 0.1 detik
    if i % 10 == 0:
        print(f"{t:.2f}\t\t{y1:.8f}\t{y2:.8f}")

print("---------------------------------------------")
print("Perpindahan akhir =", y1, "m")
print("Kecepatan akhir =", y2, "m/s")
