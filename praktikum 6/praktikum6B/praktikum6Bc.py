
import math
import matplotlib.pyplot as plt

# MENGHITUNG LAJU ALIRAN KALOR PADA BATANG

# Input data
K = float(input("Masukkan konduktivitas termal (K): "))
A = float(input("Masukkan luas penampang (A): "))

x = [2, 20]
daftar_dT = []

for X in x:

    # Menghitung turunan temperatur
    dT = math.exp(-X**2) * (1 - 2*X**2) - 1 / math.cos(X)**2
    daftar_dT.append(dT)

    # Menghitung laju aliran kalor
    Q = -K * A * dT

    print("\nHasil Perhitungan pada x =", X, "mm")
    print("Turunan temperatur =", dT)
    print("Laju aliran kalor  =", Q)

# VISUALISASI PENGARUH K DAN A TERHADAP Q

faktor = [0.2, 0.5, 0.8, 1.0, 1.3, 1.6, 2.0]

variasi_K = [K * f for f in faktor]
variasi_A = [A * f for f in faktor]

# Variasi K dengan A tetap
Q_var_K_x2 = [-k * A * daftar_dT[0] for k in variasi_K]
Q_var_K_x20 = [-k * A * daftar_dT[1] for k in variasi_K]

# Variasi A dengan K tetap
Q_var_A_x2 = [-K * a * daftar_dT[0] for a in variasi_A]
Q_var_A_x20 = [-K * a * daftar_dT[1] for a in variasi_A]

# Membuat grafik
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Grafik pengaruh K
ax1.plot(variasi_K, Q_var_K_x2, marker='o', label='x = 2 mm')
ax1.plot(variasi_K, Q_var_K_x20, marker='s', linestyle='--', label='x = 20 mm')
ax1.set_title('Pengaruh K terhadap Q')
ax1.set_xlabel('Konduktivitas Termal (K)')
ax1.set_ylabel('Laju Aliran Kalor (Q)')
ax1.grid()
ax1.legend()

# Grafik pengaruh A
ax2.plot(variasi_A, Q_var_A_x2, marker='o', label='x = 2 mm')
ax2.plot(variasi_A, Q_var_A_x20, marker='s', linestyle='--', label='x = 20 mm')
ax2.set_title('Pengaruh A terhadap Q')
ax2.set_xlabel('Luas Penampang (A)')
ax2.set_ylabel('Laju Aliran Kalor (Q)')
ax2.grid()
ax2.legend()

plt.tight_layout()
plt.show()
