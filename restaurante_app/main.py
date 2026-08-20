from pathlib import Path

from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante
from servicios.archivo_servicio import ArchivoServicio


# Tupla: informacion estable del sistema, no cambia durante la ejecucion.
OPCIONES_MENU: tuple[tuple[str, str], ...] = (
    ("1", "Registrar producto"),
    ("2", "Registrar bebida"),
    ("3", "Buscar producto"),
    ("4", "Actualizar producto"),
    ("5", "Eliminar producto"),
    ("6", "Listar productos"),
    ("7", "Registrar usuario"),
    ("8", "Listar usuarios"),
    ("9", "Mostrar categorías"),
    ("0", "Salir"),
)


def mostrar_menu() -> None:
    print("\n========================================")
    print("        SISTEMA DE RESTAURANTE")
    print("========================================")
    for numero, descripcion in OPCIONES_MENU:
        if numero == "7":
            print("----------------------------------------")
        if numero == "9":
            print("----------------------------------------")
        print(f"{numero}. {descripcion}")
    print("----------------------------------------")


def pedir_precio(mensaje: str) -> float:
    while True:
        try:
            precio = float(input(mensaje))
            if precio > 0:
                return precio
            print("El precio debe ser mayor que cero.")
        except ValueError:
            print("Ingrese un valor numérico.")


def guardar_productos(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    """Persiste en productos.json el estado actual de la colección.

    Se llama únicamente después de que una operación sobre productos
    se realizó correctamente en el servicio Restaurante.
    """
    guardado = archivo_servicio.guardar_productos(restaurante.listar_productos())
    if not guardado:
        print("Los cambios no pudieron guardarse en el archivo de productos.")


def registrar_producto(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n===== REGISTRAR PRODUCTO =====")

    codigo = input("Código: ")
    nombre = input("Nombre: ")
    categoria = input("Categoría: ")
    precio = pedir_precio("Precio: ")

    try:
        producto = Producto(codigo, nombre, categoria, precio)
    except ValueError as error:
        print(f"No se pudo registrar el producto: {error}")
    else:
        # else se ejecuta solo si Producto(...) no generó ValueError.
        if restaurante.registrar_producto(producto):
            print("Producto registrado correctamente.")
            guardar_productos(restaurante, archivo_servicio)
        else:
            print("Ya existe un producto con ese código.")


def registrar_bebida(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n===== REGISTRAR BEBIDA =====")

    codigo = input("Código: ")
    nombre = input("Nombre: ")
    categoria = input("Categoría: ")
    precio = pedir_precio("Precio: ")
    tamano = input("Tamaño: ")
    envase = input("Tipo de envase: ")

    try:
        bebida = Bebida(codigo, nombre, categoria, precio, tamano, envase)
    except ValueError as error:
        print(f"No se pudo registrar la bebida: {error}")
    else:
        if restaurante.registrar_producto(bebida):
            print("Bebida registrada correctamente.")
            guardar_productos(restaurante, archivo_servicio)
        else:
            print("Ya existe un producto con ese código.")


def buscar_producto(restaurante: Restaurante) -> None:
    print("\n===== BUSCAR PRODUCTO =====")

    codigo = input("Código a buscar: ")
    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("No se encontró ningún producto con ese código.")
    else:
        print(producto.mostrar_informacion())


def actualizar_producto(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n===== ACTUALIZAR PRODUCTO =====")

    codigo = input("Código del producto a actualizar: ")
    if restaurante.buscar_producto(codigo) is None:
        print("No se encontró ningún producto con ese código.")
        return

    nuevo_nombre = input("Nuevo nombre: ")
    nueva_categoria = input("Nueva categoría: ")
    nuevo_precio = pedir_precio("Nuevo precio: ")

    try:
        actualizado = restaurante.actualizar_producto(
            codigo, nuevo_nombre, nueva_categoria, nuevo_precio
        )
    except ValueError as error:
        print(f"No se pudo actualizar el producto: {error}")
    else:
        if actualizado:
            print("Producto actualizado correctamente.")
            guardar_productos(restaurante, archivo_servicio)
        else:
            print("No se encontró ningún producto con ese código.")


def eliminar_producto(restaurante: Restaurante, archivo_servicio: ArchivoServicio) -> None:
    print("\n===== ELIMINAR PRODUCTO =====")

    codigo = input("Código del producto a eliminar: ")
    if restaurante.eliminar_producto(codigo):
        print("Producto eliminado correctamente.")
        guardar_productos(restaurante, archivo_servicio)
    else:
        print("No se encontró ningún producto con ese código.")


def listar_productos(restaurante: Restaurante) -> None:
    print("\n===== LISTA DE PRODUCTOS =====")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for producto in productos:
        print(producto.mostrar_informacion())


def registrar_usuario(restaurante: Restaurante) -> None:
    print("\n===== REGISTRAR USUARIO =====")

    identificacion = input("Identificación: ")
    nombre = input("Nombre: ")
    correo = input("Correo: ")

    try:
        usuario = Usuario(identificacion, nombre, correo)
    except ValueError as error:
        print(f"No se pudo registrar el usuario: {error}")
    else:
        if restaurante.registrar_usuario(usuario):
            print("Usuario registrado correctamente.")
        else:
            print("Ya existe un usuario con esa identificación.")


def listar_usuarios(restaurante: Restaurante) -> None:
    print("\n===== LISTA DE USUARIOS =====")

    usuarios = restaurante.listar_usuarios()

    if not usuarios:
        print("No existen usuarios registrados.")
        return

    for usuario in usuarios:
        print(usuario.mostrar_informacion())


def mostrar_categorias(restaurante: Restaurante) -> None:
    print("\n===== CATEGORÍAS REGISTRADAS =====")

    categorias = restaurante.obtener_categorias_unicas()

    if not categorias:
        print("Aún no hay categorías registradas.")
        return

    for categoria in sorted(categorias):
        print(f"- {categoria}")


def main() -> None:
    # La ruta se calcula relativa a este archivo para que el programa
    # funcione sin importar desde donde se ejecute.
    ruta_productos = Path(__file__).resolve().parent / "datos" / "productos.json"
    archivo_servicio = ArchivoServicio(str(ruta_productos))

    # Se cargan los productos guardados y se entregan al servicio al
    # construirlo; main.py no vuelve a tocar la lista interna.
    productos_guardados = archivo_servicio.cargar_productos()
    restaurante = Restaurante(productos_guardados)

    if productos_guardados:
        print(f"Se cargaron {len(productos_guardados)} producto(s) desde productos.json.")
    else:
        print("No se encontraron productos guardados. Se inicia con una colección vacía.")

    # Diccionario: relaciona cada opción del menú con la función que
    # debe ejecutarse. Evita una cadena extensa de condicionales.
    acciones = {
        "1": lambda: registrar_producto(restaurante, archivo_servicio),
        "2": lambda: registrar_bebida(restaurante, archivo_servicio),
        "3": lambda: buscar_producto(restaurante),
        "4": lambda: actualizar_producto(restaurante, archivo_servicio),
        "5": lambda: eliminar_producto(restaurante, archivo_servicio),
        "6": lambda: listar_productos(restaurante),
        "7": lambda: registrar_usuario(restaurante),
        "8": lambda: listar_usuarios(restaurante),
        "9": lambda: mostrar_categorias(restaurante),
    }

    while True:

        mostrar_menu()

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "0":
            print("\nGracias por utilizar el sistema.")
            break

        accion = acciones.get(opcion)

        if accion is None:
            print("Opción no válida.")
        else:
            # Cada función del menú controla sus propias excepciones
            # específicas (ValueError en los formularios, y las
            # excepciones de archivo dentro de ArchivoServicio). No se
            # usa aquí una captura genérica para no ocultar errores
            # que no fueron anticipados.
            accion()


if __name__ == "__main__":
    main()
