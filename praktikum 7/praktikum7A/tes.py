# MENGHITUNG JARAK TEMPUH MOBIL BERDASARKAN INTEGRAL NUMERIK
# MENGGUNAKAN METODE TRAPESIUM

# Parameter yang diketahui
M = 100.0       # Massa mobil (kg)
beta = 8.276    # Koefisien hambatan aerodinamika
k = 2000.0      # Tahanan gelinding ban
v_awal = 30.0   # Kecepatan awal (m/dt)
v_akhir = 15.0  # Kecepatan akhir (m/dt)

# Jumlah segmen N (harus genap/bebas untuk trapesium, makin besar makin teliti)
N = 1000

# Fungsi integran f(v) = (M * v) / (beta * v^2 + k)
def fungsi_jarak(v):
    return (M * v) / (beta * v**2 + k)

# Batas integrasi dari v_akhir ke v_awal (atau sebaliknya tergantung arah perubahan)
a = v_akhir
b = v_awal

# Menghitung besar langkah h
h = (b - a) / N

# Inisialisasi sum dengan f(a) + f(b)
sum_val = fungsi_jarak(a) + fungsi_jarak(b)

# Perulangan menggunakan Aturan Trapesium dari i = 1 sampai N-1
for i in range(1, N):
    v = a + i * h
    sum_val = sum_val + 2 * fungsi_jarak(v)

# Menghitung hasil akhir integral (jarak x)
jarak_total = sum_val * h / 2

# Menampilkan hasil
print("\nHASIL PERHITUNGAN SIMULASI JARAK MOBIL")
print("--------------------------------------------------")
print(f"Kecepatan Awal (v1)  = {v_awal} m/dt")
print(f"Kecepatan Akhir (v2) = {v_akhir} m/dt")
print(f"Jumlah Segmen (N)    = {N}")
print(f"Jarak Tempuh (x)     = {jarak_total:.4f} meter")
print("--------------------------------------------------")
print("Simulasi selesai")