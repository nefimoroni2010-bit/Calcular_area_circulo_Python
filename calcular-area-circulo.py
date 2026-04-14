import math

# Paso1: Solicitar al usuario que ingrese el radio del circulo.

radio = float(input("Ingrese el radio del circulo:"))

 # Paso2: alcular el area del circulo utilazando la formula area = π * radio^2

area = math.pi * (radio ** 2)

# Paso3 Mostrar al usuario el area calculada.

print("El area del circulo con radio", radio, "es", area)
