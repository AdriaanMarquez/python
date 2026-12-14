#Lector de Configuración: Usando el fichero config.ini utilizado, escriba un script que lea el fichero línea por línea. Debe imprimir solo la línea que contiene la "ip".
#Contador de Líneas: Escribe un script que lea el fichero config.ini (o mi_log.txt si ya lo has creado). El script debe contar cuántas líneas tiene el fichero sin usar .read(). Al final, debe imprimir: El fichero tiene X líneas.

FICHERO = "config.ini"
contador = 0


try:
    with open(FICHERO, "r") as f:
        for linea in f:
            linea = linea.strip()
            if "ip" in linea:
                print(linea)
                linea = linea.split("=")
                ip = lista.split[1]
            contador += 1

except FileNotFoundError as d:
    print(f"No se encuentra el archivo {FICHERO}")
    
except Exception as e:
    print(f"ERROR {e}")

print("numero de lineas:", contador)
print(f"IP: {ip}")
