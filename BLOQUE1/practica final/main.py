import funciones as f 
from productos import LISTA_dummy, PRODUCTOS_EJEMPLO


# lista = f.obtener_productos() # usando la API
lista =  LISTA_dummy        # si no usa la API

#print(lista)
# f.mostrar_productos(lista)
# texto = input("Buscar en el titulo: ")
# encontrados = f.buscar_por_titulo(lista, texto)
# f.mostrar_productos(encontrados)
# estadisticas = f.calcular_estadisticas(lista)
# print (estadisticas)
res = f.analizar_reviews(lista[0])
print (res)