import os

def cargar_inventario():
    inventario = {}
    if os.path.exists("inventario.txt"):
        with open("inventario.txt", "r") as archivo:
            for linea in archivo:
                producto, cantidad = linea.strip().split(",")
                inventario[producto] = int(cantidad)
    else:
        inventario = {"manzanas": 50, "peras": 20, "naranjas": 10}
    return inventario

def guardar_inventario(stock):
    with open("inventario.txt", "w") as archivo:
        for prod, cant in stock.items():
            archivo.write(f"{prod},{cant}\n")

def procesar_ventas(stock, transacciones):
    for producto, cantidad in transacciones:
        try:
            stock[producto] -= cantidad
            if stock[producto] < 0:
                stock[producto] = 0
        except KeyError:
            print(f"Aviso: '{producto}' no existe en el inventario.")
    
    alertas = {k: v for k, v in stock.items() if v < 5}
    return stock, alertas

if __name__ == "__main__":
    mi_stock = cargar_inventario()
    ventas_del_dia = [("manzanas", 5), ("peras", 18), ("uvas", 2)]
    nuevo_stock, alertas = procesar_ventas(mi_stock, ventas_del_dia)
    
    guardar_inventario(nuevo_stock)
    
    print(f"✅ Proceso terminado. Stock actualizado: {nuevo_stock}")
    if alertas:
        print(f"🚨 ¡ATENCIÓN! Reponer pronto: {list(alertas.keys())}")