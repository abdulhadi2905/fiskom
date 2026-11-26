# SIMULASI GERAK PENDULUM DENGAN REDAMAN
# METODE TURUNAN BEDA TENGAH

import math

# Baca nilai awal
L = float(input("Masukkan panjang tali (m): "))
m = float(input("Masukkan massa pendulum (kg): "))
theta0 = float(input("Masukkan sudut awal (radian): "))
omega0 = float(input("Masukkan kecepatan sudut awal (rad/s): "))
q = float(input("Masukkan parameter redaman (q): "))

g = 9.8

dt = float(input("Masukkan selang waktu (dt): "))
tmaks = float(input("Masukkan waktu maksimum (s): "))

# Inisialisasi
t = 0
n = 0

# List untuk menyimpan sudut
theta = [theta0]

# Menghitung percepatan sudut awal
alpha0 = -(g/L)*theta0 - (q/(m*L))*omega0

# Menghitung sudut pada waktu berikutnya
theta1 = theta0 + omega0*dt + 0.5*alpha0*dt**2

theta.append(theta1)

print("\nSIMULASI PENDULUM DENGAN REDAMAN")
print("---------------------------------------------------")
print(f"{'Waktu(s)':<12}{'Sudut(rad)':<15}{'Kecepatan(rad/s)':<20}{'Posisi(m)':<12}")

# Menghitung data berikutnya
while t <= tmaks:

    if n == 0:
        sudut = theta[0]
        kecepatan = omega0
        percepatan = alpha0
    else:
        # Menghitung kecepatan dengan beda tengah
        kecepatan = (theta[n+1] - theta[n-1]) / (2*dt)

        # Menghitung percepatan dengan beda tengah
        percepatan = (theta[n+1] - 2*theta[n] + theta[n-1]) / dt**2

        sudut = theta[n]

    # Menghitung posisi busur
    s = L * sudut

    # Menampilkan hasil
    print(f"{t:<12.3f}{sudut:<15.6f}{kecepatan:<20.6f}{s:<12.6f}")

    # Menghitung percepatan sudut untuk titik berikutnya
    alpha = -(g/L)*sudut - (q/(m*L))*kecepatan

    # Menghitung sudut berikutnya
    theta_baru = 2*theta[n] - theta[n-1] + alpha*dt**2 if n > 0 else theta[1] + omega0*dt + 0.5*alpha*dt**2

    theta.append(theta_baru)

    # Memperbarui waktu dan iterasi
    t = t + dt
    n = n + 1

    if n >= 100000:
        break

print("---------------------------------------------------")
print("Jumlah iterasi =", n)
print("Simulasi selesai")