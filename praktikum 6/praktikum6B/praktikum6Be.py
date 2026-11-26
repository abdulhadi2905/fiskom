from math import exp

# SIMULASI PELURUHAN ZAT RADIOAKTIF
# METODE TURUNAN BEDA TENGAH

N0 = float(input("Masukkan jumlah zat awal (N0): "))
lamda = float(input("Masukkan konstanta peluruhan (lambda): "))
dt = float(input("Masukkan selang waktu (delta t): "))
tmax = float(input("Masukkan waktu akhir simulasi: "))

t = []
N = []

# Menghitung jumlah zat pada setiap waktu
waktu = 0

while waktu <= tmax:
    t.append(waktu)
    N.append(N0 * exp(-lamda * waktu))
    waktu = waktu + dt

print("\nHASIL SIMULASI PELURUHAN RADIOAKTIF")
print("----------------------------------------------------------")
print(f"{'Waktu':<12}{'Jumlah zat':<18}{'Turunan dN/dt':<18}")

# Menghitung turunan menggunakan beda tengah
for i in range(len(t)):
    if i == 0 or i == len(t) - 1:
        dN = "-"
    else:
        dN = (N[i+1] - N[i-1]) / (2 * dt)
        dN = f"{dN:.8f}"

    print(f"{t[i]:<12.4f}{N[i]:<18.8f}{dN:<18}")

print("----------------------------------------------------------")
print("Simulasi selesai")