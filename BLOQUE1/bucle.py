# # bucle for básico

# # con índices y uso range
# for i in range(5):
#     print(f"{i} ")

# for i in range(5):
#     print(f"{i} ", end=" ")

# for i in range(10, 20):
#     print(f"{i} ", end=" ")

# Suma números
suma = 0  # acamulador
ini =  int (input("Inicio: "))
fin =  int (input("fin: "))


for i in range(ini, fin+1):
    print i 
    suma = suma + i
print("\nSuma:", suma)

# while

numero = int(input("Introduce un número (0 para terminar): "))

while numero != 0:
    print("Has introducido:", numero)
    numero = int(input("Introduce otro número (0 para terminar): "))

print("Fin del programa")