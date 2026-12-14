#Creador de Logs: script que pida al usuario su nombre y un mensaje. El script debe añadir (modo 'a') una línea al fichero mi_log.txt con el formato: [Nombre]: Mensaje. Si ejecutas el script 3 veces, el fichero debería tener 3 líneas.

FICHERO = "mi_log.txt"

nombre = input("Dime tu nombre: ")
mensaje = input("Dame tu mensaje: ")

try:
    with open(FICHERO, "a") as f:
        # f es la variable que maneja el fichero
        contenido = f.write(f"[{nombre}]: {mensaje} \n")
except FileNotFoundError as d:
    print(f"No se encuentra el archivo {FICHERO}")
except Exception as e:
    print(f"ERROR {e}")