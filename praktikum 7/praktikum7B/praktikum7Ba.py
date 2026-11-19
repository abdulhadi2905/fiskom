
# Program Integral Metode Romberg

# Input fungsi
f = input("Masukkan fungsi f(x): ")
fungsi = eval("lambda x: " + f)

# Input batas integrasi
a = float(input("Batas bawah (a): "))
b = float(input("Batas atas (b): "))

# Input toleransi error
e = float(input("Toleransi error: "))

# Inisialisasi
R = []
n = 0
error = 1

while error > e:

    # Menghitung aturan trapesium
    h = (b - a) / (2**n)
    jumlah = 0

    for i in range(1, 2**n):
        x = a + i * h
        jumlah = jumlah + fungsi(x)

    T = h * (fungsi(a) + fungsi(b) + 2 * jumlah) / 2

    # Menyimpan hasil trapesium
    R.append([T])

    # Ekstrapolasi Romberg
    for j in range(1, n + 1):
        nilai = R[n][j-1] + (R[n][j-1] - R[n-1][j-1]) / (4**j - 1)
        R[n].append(nilai)

    # Menghitung error
    if n > 0:
        hasil = R[n][n]
        hasil_lama = R[n-1][n-1]
        error = abs(hasil - hasil_lama)

    print("Nilai integral =", hasil)
    print("Error =", error)
    n = n + 1

# Hasil akhir
print("\nHasil Integral Metode Romberg")
print("Nilai integral =", hasil)
print("Error =", error)
print("Jumlah iterasi =", n)
