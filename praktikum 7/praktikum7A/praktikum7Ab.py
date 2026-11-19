
# MENGHITUNG INTEGRAL FUNGSI SEMBARANG
# METODE SIMPSON 1/3

# Memasukkan fungsi
f = input("Masukkan fungsi f(x) : ")
a = float(input("Masukkan batas bawah a : "))
b = float(input("Masukkan batas atas b : "))
N = int(input("Masukkan jumlah segmen N : "))
Ie = float(input("Masukkan nilai eksak integral: "))

fx = eval("lambda x: " + f)
h = (b-a)/N
I = 0

# Perhitungan metode Simpson 1/3
for i in range(N+1):
    x = a + i*h

    if i == 0 or i == N:
        I = I + fx(x)
    elif i % 2 == 1:
        I = I + 4*fx(x)
    else:
        I = I + 2*fx(x)

# Menghitung hasil integral
I = I*h/3

selisih = abs(Ie - I)
error = abs(selisih / Ie)

# Menampilkan hasil
print("\nHASIL PERHITUNGAN")
print("Langkah integrasi :", h)
print("Hasil Numerik     :", I)
print("Hasil Eksak       :", Ie)
print("Selisih           :", selisih)
print("Error             :", error)
print("Error (%)         :", error * 100, "%")
