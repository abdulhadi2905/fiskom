# SIMULASI GERAK PELURU DENGAN HAMBATAN UDARA
# METODE TURUNAN BEDA MAJU

import math

# Input data
v0 = float(input("Masukkan kecepatan awal (m/s): "))
sudut = float(input("Masukkan sudut elevasi (derajat): "))
m = float(input("Masukkan massa peluru (kg): "))
B = float(input("Masukkan koefisien hambatan udara (B): "))
dt = float(input("Masukkan selang waktu (delta t): "))

# Konstanta gravitasi
g = 9.8

# Konversi sudut ke radian
sudut = math.radians(sudut)

# Komponen kecepatan awal
vx0 = v0 * math.cos(sudut)
vy0 = v0 * math.sin(sudut)

# Inisialisasi posisi dan waktu
x = 0
y = 0
t = 0
n = 0

print("\nSIMULASI GERAK PELURU DENGAN HAMBATAN UDARA")
print("--------------------------------------------------------------------------")
print(f"{'N':<5}{'Waktu':<10}{'Vx':<12}{'Vy':<12}{'V':<12}{'Ax':<12}{'Ay':<12}{'A':<12}")

# Menyimpan komponen kecepatan
vx = vx0
vy = vy0

while y >= 0:

    # Menghitung besar kecepatan
    v = math.sqrt(vx**2 + vy**2)

    # Menghitung percepatan akibat hambatan udara
    ax = -B * v * vx / m
    ay = -g - B * v * vy / m

    # Menghitung besar percepatan
    a = math.sqrt(ax**2 + ay**2)

    # Menampilkan hasil
    print(f"{n:<5}{t:<10.3f}{vx:<12.5f}{vy:<12.5f}{v:<12.5f}{ax:<12.5f}{ay:<12.5f}{a:<12.5f}")

    # Menghitung posisi dengan turunan beda maju
    xbaru = x + vx * dt
    ybaru = y + vy * dt

    # Menghitung kecepatan pada waktu berikutnya
    vxbaru = vx + ax * dt
    vybaru = vy + ay * dt

    # Memperbarui posisi dan kecepatan
    x = xbaru
    y = ybaru
    vx = vxbaru
    vy = vybaru

    # Memperbarui waktu dan iterasi
    t = t + dt
    n = n + 1

print("--------------------------------------------------------------------------")
print("Jarak horizontal terakhir =", x, "meter")
print("Waktu simulasi terakhir   =", t, "sekon")
print("Simulasi selesai")