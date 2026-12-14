# lógica o booleana
autorizado = False    # el otro valor posible True
print( type(autorizado)  )


edad = input ("Edad: ")

print (type(edad)) #"21" vs 21
edad = float(edad)
print (edad, type(edad))

# if autorizado==True:  # autorizado==True <=> autorizado 
#     print("Puede pasar")
#     print("segundo")
# else:
#     print("No puede pasar")

if 21<edad<25:  # 21< edad and edad<25:
    print("entre 21 y 25")
else:
    print("No esta en el rango")

print(edad +1)
print(edad *26)
print(edad /92)

saldo = int(input("Saldo: "))
edad = int(input("Edad: "))

if (edad > 18 or saldo > 5000):
    print("Puede apostar")
else:
    print("No puedes menor")