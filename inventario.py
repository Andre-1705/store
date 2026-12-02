import sqlite3

conexion = sqlite3.connect("inventario.db")
conexion.row_factory = sqlite3.Row  # permite leer columnas por nombre: producto["nombre"]
cursor = conexion.cursor()

# Reemplaza a productos = [] 
cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos (
        id          INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre      TEXT    NOT NULL,
        descripcion TEXT,
        cantidad    INTEGER NOT NULL,
        precio      REAL    NOT NULL,
        categoria   TEXT
    )
""")
conexion.commit()

def pedir_entero(mensaje):  # Una sola función, arriba de todo, fuera del while
    while True:
        dato = input(mensaje).strip()
        if dato.isdigit():
            return int(dato)
        print("\nIngrese correctamente, solo números enteros positivos.")

def pedir_nombre(mensaje):
    while True:
        dato = input(mensaje).strip()
        if len(dato) > 0:
            return dato.title()
        print("\nIngrese correctamente, solo letras y espacios.")

ancho = 120
print("_" * ancho)
titulo = "Crud de productos básicos"
print(f"\n{titulo.center(ancho)}")
print("_" * ancho)
nombre = input("\nIngrese su nombre: ")
print()
print(f"\nHola {nombre.strip().title()}, bienvenido/a! a la tienda de productos básicos")



menu = """\n--- MENÚ ---\n \n1. Agregar producto\n\n2. Actualizar producto\n\n3. Borrar producto por nombre\n\n4. Listar productos \n\n5. Listar por categoria\n\n6. Borrar producto por posición\n\n7. Salir\n\n"""

while True:
    print(menu)
    opcion = input("Seleccione una opcion: ")
    match opcion:
        case '1':
            print("\nSector: Agregar un producto")
            print("-" * 35)
            nombre_producto = pedir_nombre("\nNombre del producto: ").strip().title()
            precio_producto = pedir_entero("\nPrecio del producto: ")       # se LLAMA con ()
            cantidad_producto = pedir_entero("\nCantidad de productos: ")   # Misma función, otro uso
            descripcion_producto = input("Descripción del producto: ")
            cursor.execute(
                "INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) VALUES (?, ?, ?, ?, ?)",
                  (nombre_producto, descripcion_producto, cantidad_producto, precio_producto, categoria_producto)
                )
            conexion.commit()
            print("\nProducto agregado.")
            categoria_producto = pedir_nombre("\nCategoria del producto: ").strip().title()
            if len(nombre_producto) > 0 and len(categoria_producto) > 0:    # precio/cantidad ya vienen validados
                print("\nProducto agregado.")
            else:
                print("Error al agregar el producto.")
        case '2':
            print("\nSector: Actualizar producto")
            print("-" *35)
            id_actualizar = pedir_nombre("\nIngrese el IDdel producto a actualizar: ").strip().title()
            cursor.execute("SELECT * FROM productos WHERE id = ?", (id_actualizar,))
            producto = cursor.fetchone()
            if producto is None:
                print("\nProducton no encontrado")
            else:
                print(f"\nProducto encontrado: {producto['nombre']}")
                print(f"\nPrecio actual: {producto['precio']}")
                producto["precio"] = pedir_entero("\nIngrese precio nuevo: ")      # CAMBIO: función en vez de int()
                print(f"\nCantidad actual: {producto['cantidad']}")
                producto["cantidad"] = pedir_entero("\nIngrese cantidad nueva: ")  # CAMBIO
                categoria_nueva = pedir_nombre("\nIngrese la nueva categoría: ").strip().title()
            if len(categoria_nueva) > 0:
                producto["categoria"] = categoria_nueva
                print("\nProducto actualizado.")
            else:
                print("\nError al actualizar el producto.")
                break
        case '3':
            print("\nSector: Borrar producto por nombre")
            print("-" * 35)
            nombre_borrar = pedir_nombre("\nIngrese el nombre del producto a borrar: ").strip().title()
            for i, producto in enumerate(productos):
                if producto["nombre"] == nombre_borrar:
                    productos.pop(i)
                    print("\nProducto borrado.")  # CAMBIO: sin el if len() que fallaba con el último producto
                    break
            else:
                print("\nProducto no encontrado.")
        case '4':
            print("\nSector: Listar productos")
            print("-" *35)
            if not productos:  # chequeo ANTES del for 
                print("\nNo hay productos en stock.")
            else:
                for i, producto in enumerate(productos):
                    print(f"\n{i}. {producto['nombre']}: ${producto['precio']} | Stock: {producto['cantidad']} | Categoria: {producto['categoria']}")
        case '5':
            print("\nSector: Listar por categoria")
            print("-" * 35)
            categoria_buscar = pedir_nombre("\nIngrese la categoria: ").strip().title().capitalize()
            encontradas = False
            for i, producto in enumerate(productos):
                if producto["categoria"] == categoria_buscar:
                    print(f"\n{i}. {producto['nombre']}: ${producto['precio']} | Stock: {producto['cantidad']} | Categoria: {producto['categoria']}")
                    encontradas = True
            if not encontradas:
                print("\nNo hay productos en esa categoría.")
        case '6':
            print("\nSector: Borrar producto por posición")
            print("-" * 35)
            if not productos:
                print("\nNo hay productos para borrar.")
            else:
                for i, producto in enumerate(productos):  # Muestra la lista numerada antes de pedir
                    print(f"{i}. {producto['nombre']}")
                posicion_borrar = pedir_entero("\nIngrese el número que indica la posición del producto a borrar: ")
                if 0 <= posicion_borrar < len(productos):
                    productos.pop(posicion_borrar)
                    print("\nProducto borrado.")
                else:
                    print("\nPosición no válida.")
        case '7':
            print("\nSector: Salida")
            print("-" *35)
            print("\nSu sistema ha sido actualizado. Gracias por usarlo!")
            break
        case _:
            print("\nOpción no válida. Por favor ingrese de nuevo.")