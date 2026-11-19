
# MENGHITUNG INTEGRAL FUNGSI SEMBARANG
# METODE SIMPSON 3/8

# Memasukkan fungsi
f = input("Masukkan fungsi f(x) : ")
a = float(input("Masukkan batas bawah a : "))
b = float(input("Masukkan batas atas b : "))
N = int(input("Masukkan jumlah segmen N : "))
I_eksak = float(input("Masukkan nilai eksak integral: "))

fx = eval("lambda x: " + f)
h = (b-a)/N
I = 0

# Perhitungan metode Simpson 3/8
for i in range(N+1):
    x = a + i*h

    if i == 0 or i == N:
        I = I + fx(x)
    elif i % 3 == 0:
        I = I + 2*fx(x)
    else:
        I = I + 3*fx(x)

# Menghitung hasil integral
I = I*3*h/8

selisih = abs(I_eksak - I)
error = abs(selisih / I_eksak)

# Menampilkan hasil
print("\nHASIL PERHITUNGAN")
print("Langkah integrasi :", h)
print("Hasil Numerik     :", I)
print("Hasil Eksak       :", I_eksak)
print("Selisih           :", selisih)
print("Error             :", error)
print("Error (%)         :", error * 100, "%")
