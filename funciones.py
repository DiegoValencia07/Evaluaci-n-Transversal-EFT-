def mostrar_opciones():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("====================================")
def solicitar_opcion():
    try:
        opcion = int(input("Seleccione una opción (1-6): "))
        return opcion
    except ValueError:
        return -1
def unidades_categoria(categoria):
def busqueda_precio(p_min, p_max):
def buscar_codigo(codigo):
def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
    print("\n ---Ingreso de Producto---")
    nom = input("Ingrese el nombre del producto: ")
    cat = input("Ingrese la categoría del producto: ")
    mrc = input("Ingrese la marca del producto: ")
    pkg = input("Ingrese el peso del producto: ")
    imp = input("Indique si el producto es importado (si/no): ")
    cch = input("Indique si el producto es para cahorros (si/no): ")
def eliminar_producto(codigo):
productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
}
stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3]
}