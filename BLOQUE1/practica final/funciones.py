import requests


def buscar_por_titulo(productos, texto):
    texto = texto.strip().lower()
    resultado = []
    for x in productos:
        if texto in x['title'].lower():
            resultado.append(x)
        
    return resultado
# def filtrar_productos(productos, categoria=None, precio_max=None, solo_disponibles=False):

def analizar_reviews(producto):
    lreviews = producto.get("reviews", [])
    nreviews = len(lreviews)

    if nreviews == 0:
        return{ "num_reviews": nreviews,"media_reviews": None,"positivas":positivas
        }

    suma = 0
    positivas = 0

    for review in lreviews:
        suma += review["rating"]
        if review["rating"] >=4:
            positivas +=1


    media =suma /nreviews

    

    return{ "num_reviews": nreviews,"media_reviews": media,"positivas":positivas
    }

# URL de la API
URL_PRODUCTOS = "https://dummyjson.com/products"


def calcular_estadisticas(lproductos):

    total=len(lproductos)
    suma = 0
    stock = 0 
    precio_medio = 0
    mas_caro = None
        
    if total != 0:
        mas_caro =lproductos[0]
        for producto in lproductos:
            suma += producto["price"]
            stock += producto["stock"]
            if ( mas_caro ["price"] < producto["price"]):
                mas_caro = producto
        precio_medio = suma / total
        
    res = {
        "total": total,
        "precio_medio": precio_medio,
        "stock": stock,
        "mas_caro": mas_caro
    }
    return res











def obtener_productos(limite=10, skip=10):
    """Consulta DummyJSON y devuelve la lista 'products'.

    Propaga RequestException si falla HTTP o la conexión y ValueError si
    la respuesta no contiene la estructura esperada.
    """
    if not isinstance(limite, int) or isinstance(limite, bool) or limite <= 0:
        raise ValueError("El límite debe ser un entero positivo")

    respuesta = requests.get(
        URL_PRODUCTOS,
        params={"limit": limite, "skip": skip},
        timeout=10,
    )
    respuesta.raise_for_status()  #  Si error (400 a 599), excepción HTTPError; si ok devuelve None.
    datos = respuesta.json()

    if not isinstance(datos, dict) or not isinstance(datos.get("products"), list):
        raise ValueError("Respuesta inesperada: falta la lista 'products'")

    return datos["products"]

def mostrar_productos(productos):
    
    if productos:

        print (f"{'ID':<4}  {'PRODUCTO':<26} {'CATEGORIA':<6} {'PRECIO':<5} {'STOCK':<10}")
        print ("-"*79)

        for p in productos:
                print(f"{p['id']} {p['title']:<30} {p['category']:<10} {p['price']:<5} {p['stock']:<10} ")
    else: 
        print ("No hay elementos en esta lista")
        