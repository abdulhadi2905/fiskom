# MENGHITUNG KECEPATAN DAN PERCEPATAN GERAK PELURU
# METODE BEDA MAJU

import math
import matplotlib.pyplot as plt

# Input data
v0 = float(input("Masukkan kecepatan awal (m/s): "))
sudut = float(input("Masukkan sudut elevasi (derajat): "))
dt = float(input("Masukkan selang waktu (delta t): "))
tmax = float(input("Masukkan waktu akhir simulasi: "))

# Konstanta gravitasi
g = 9.8

# Konversi sudut derajat ke radian
x = math.radians(sudut)

# Menghitung sinus dan cosinus
cosx = math.cos(x)
sinx = math.sin(x)

# Inisialisasi waktu
t = 0
n = 0

# List untuk menampung data plot
list_sx = []
list_sy = []
list_t = []
list_vx = []
list_vy = []

print("\nHASIL SIMULASI GERAK PELURU")
print("---------------------------------------------------------------")
print(f"{'N':<5}{'Waktu':<10}{'Vx':<12}{'Vy':<12}{'V':<12}{'Ax':<12}{'Ay':<12}{'A':<12}")

while t <= tmax:

    # Menghitung posisi pada waktu t
    sx0 = v0 * cosx * t
    sy0 = v0 * sinx * t - 0.5 * g * t**2

    # Menghitung posisi pada waktu t + dt
    sx1 = v0 * cosx * (t + dt)
    sy1 = v0 * sinx * (t + dt) - 0.5 * g * (t + dt)**2

    # Menghitung posisi pada waktu t + 2dt
    sx2 = v0 * cosx * (t + 2*dt)
    sy2 = v0 * sinx * (t + 2*dt) - 0.5 * g * (t + 2*dt)**2

    # Menghitung kecepatan metode beda maju
    vx = (sx1 - sx0) / dt
    vy = (sy1 - sy0) / dt

    # Menghitung percepatan metode beda maju
    ax = (sx2 - 2*sx1 + sx0) / dt**2
    ay = (sy2 - 2*sy1 + sy0) / dt**2

    # Menghitung besar kecepatan
    v = math.sqrt(vx**2 + vy**2)

    # Menghitung besar percepatan
    a = math.sqrt(ax**2 + ay**2)

    # Menyimpan data selama peluru belum jatuh ke tanah
    if sy0 >= 0:
        list_t.append(t)
        list_sx.append(sx0)
        list_sy.append(sy0)
        list_vx.append(vx)
        list_vy.append(vy)

    # Menampilkan hasil
    print(f"{n:<5}{t:<10.3f}{vx:<12.5f}{vy:<12.5f}{v:<12.5f}{ax:<12.5f}{ay:<12.5f}{a:<12.5f}")

    # Menambah waktu dan iterasi
    t = t + dt
    n = n + 1

print("---------------------------------------------------------------")
print("Simulasi selesai")

# ==========================================================
# PLOT MATPLOTLIB
# ==========================================================

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Plot 1: Lintasan parabola
ax1.plot(list_sx, list_sy, color='b', linewidth=2, marker='o', markersize=3)
ax1.set_title('Lintasan Gerak Peluru')
ax1.set_xlabel('Posisi X (m)')
ax1.set_ylabel('Posisi Y (m)')
ax1.grid(True)

# Plot 2: Kecepatan terhadap waktu
ax2.plot(list_t, list_vx, label='Vx (m/s)', color='g')
ax2.plot(list_t, list_vy, label='Vy (m/s)', color='orange')
ax2.set_title('Komponen Kecepatan terhadap Waktu')
ax2.set_xlabel('Waktu t (s)')
ax2.set_ylabel('Kecepatan (m/s)')
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.show()