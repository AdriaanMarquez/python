# variables.py
login = "adri"
password = "1234"
peso = 68.5
jubilado = False

print( "tipo de login:" , type(login), "\n", login)

tipo = type(jubilado)
print(tipo)

if peso > 100:
    print ("sobrepeso")
else:
    print("ok el peso")

print("despues del if")