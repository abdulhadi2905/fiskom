
# MENGHITUNG FLUKS MAGNET
# METODE SIMPSON 3/8 DAN 1/3

from math import pi

# Data diketahui
mu0 = 4*pi*10**-7
I = 40
L = 0.4

# Fungsi fluks magnet
def f(r):
    return (mu0*I*L)/(2*pi*r)

# Batas integrasi
a = 0.02
b = 0.12
h = 0.02

# Data perhitungan
N = 5

for i in range(N+1):
    r = a+i*h

# Simpson 3/8 untuk 3 segmen pertama
I38 = (3*h/8)*(
    f(a)+3*f(a+h)+3*f(a+2*h)+f(a+3*h)
)

# Simpson 1/3 untuk 2 segmen terakhir
I13 = (h/3)*(
    f(a+3*h)+4*f(a+4*h)+f(a+5*h)
)

# Fluks total
fluks = I38+I13

print("\nHASIL PERHITUNGAN")
print("Simpson 3/8 :", I38, "Wb")
print("Simpson 1/3 :", I13, "Wb")
print("Fluks total :", fluks, "Wb")

# SIMULASI FLUKS MAGNET
print("\nSIMULASI FLUKS MAGNET")
print("Jarak (m)             Fluks (Wb)")

for i in range(N+1):
    r = a+i*h
    simulasi = f(r)*h
    print(f"{r:<20} {simulasi:<25}")