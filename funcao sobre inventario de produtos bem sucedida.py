inventario = []

def pedir_entero(mensaje):

    while True:

        try:

            valor = int(input(mensaje))

            if valor < 0:

                print("\nError. No se puede ingresar numeros negativos\n")
                continue

            return valor

        except ValueError:
            print("Error: debes ingresar numeros validos")


def pedir_decimal(mensaje):

    while True:

        try:

            valor = float(input(mensaje))

            if valor < 0:

                print("Error: debes solamente ingresar numero positivos")
                continue

            return valor

        except ValueError:

            print("Error: debes ingresar numeros validos")

def mostrar_inventario():

    if not inventario:
        print("Error: primero debe haber productos adentro del inventario")
        return
    
    print("\n" + "-" * 60)
    print(f"{'ID':<5}{'NOMBRE':<20}{'PRECIO':<15}{'STOCK':<10}")
    print("-" * 60)

    for producto in inventario:

        print(
            f"{producto['id']:<5}"
            f"{producto['nombre']:<20}"
            f"{producto['precio']:<15.2f}"
            f"{producto['stock']:<10}"
        )

    print("-" * 60)

def generar_id():
    if not inventario:
        return 1
    
    return inventario[-1]["id"] + 1


def agregar_productos():

    nombre = input("Ingrese el nombre del producto: ").strip()

    while not nombre:
        nombre = input("Error: el nombre no puede estar vacio. Ingrese el nombre nuevamente: ").strip()

    for producto in inventario:
        if producto["nombre"].lower() == nombre.lower():
            print("Error: el producto en cuestion ya fue agregado al inventario y no se permiten duplicatas.")
            return

    precio = pedir_decimal("Ingrese el precio del producto: ")
    stock = pedir_entero("Ingrese el stock del producto: ")

    producto = {
        "id": generar_id(),
        "nombre": nombre,
        "precio": precio,
        "stock": stock
    }


    inventario.append(producto)

    print("Producto agregado correctamente.")


def buscar_producto():

    buscar = input("Ingrese el nombre del producto que deseas buscar: ").lower()

    coincidir = []

    for producto in inventario:

        if buscar in producto["nombre"].lower():

            coincidir.append(producto)

    if not coincidir:
        print("No se encontraron productos que corresponden a la busqueda.")
        return
    
    print("\n----RESULTADOS DE LA BUSQUEDA----")
    print("-" * 60)
    print(f"{'ID':<5}{'NOMBRE':<20}{'PRECIO':<15}{'STOCK':<10}")
    print("-" * 60)

    print(
        f"{producto['id']:<5}"
        f"{producto['nombre']:<20}"
        f"{producto['precio']:<14.2f}"
        f"{producto['stock']:<10}"
    )

    print("-" * 60)


def stock_critico():

    criticos = []

    for producto in inventario:
        if producto < 6:
            criticos.append(producto)

    if not criticos:
        print("No hay productos con stock criticos")
        return

    print("\n" + "-" * 60)
    print(f"{'🚨 Productos con stock Critico 🚨':>28}")
    print("-" * 60)
    print(f"{'ID':<5}{'NOMBRE':<20}{'PRECIO':<15}{'STOCK':<10}")
    print("-" * 60)

    for producto in criticos:

        print(
            f"{producto['id']:<5}"
            f"{producto['nombre']:<20}"
            f"{producto['precio']:<15}"
            f"{producto['stock']:<10}"
        )

def modificar_stock():

    nombre = input("Ingrese el nombre del producto al cual deseas modificar el stock: ").lower()

    for producto in inventario:
        
        if producto["nombre"].lower() == nombre.lower():

            try:

                nuevo_stock = int(input("Ingrese el nuevo stock: "))

                if nuevo_stock <= 0:

                    print("Error: el stock tiene que ser mayor que cero.\n")
                    return
                
                producto["stock"] = nuevo_stock

                print("\nProducto actualizado con exito!")
                print(f"Nuevo stock: {producto['stock']}\n")
                return

            except ValueError:
                print("Error: debes ingresar solamente numeros naturales validos.")
                return
            
    print("Producto no encontrado.")


    print("Es recomendable reabestecer los productos mostrados")
    print("-" * 60)










            
            
