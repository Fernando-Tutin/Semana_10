import json
from pathlib import Path

from modelos.producto import Producto
from modelos.bebida import Bebida


class ArchivoServicio:
    """Servicio encargado de la persistencia de productos en JSON.

    Concentra toda la lectura y escritura de datos/productos.json. No
    administra la coleccion de productos en memoria; esa
    responsabilidad sigue perteneciendo al servicio Restaurante.
    """

    def __init__(self, ruta_productos: str = "datos/productos.json") -> None:
        self._ruta_productos = Path(ruta_productos)

    def cargar_productos(self) -> list[Producto]:
        """Lee productos.json y reconstruye la lista de objetos Producto.

        Si el archivo no existe todavia, o su contenido no es un JSON
        valido, o no hay permisos para leerlo, el programa debe poder
        iniciar igualmente con una coleccion vacia en lugar de
        detenerse.
        """
        try:
            with open(self._ruta_productos, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)
        except FileNotFoundError:
            # Primer inicio: todavia no existe el archivo de productos.
            return []
        except json.JSONDecodeError:
            print("El archivo de productos no tiene un formato JSON válido.")
            return []
        except PermissionError:
            print("No hay permisos suficientes para leer el archivo de productos.")
            return []

        if not isinstance(datos, list):
            print("El archivo de productos debe contener una lista de registros.")
            return []

        productos: list[Producto] = []
        for registro in datos:
            if not isinstance(registro, dict):
                print("Se encontró un registro de producto con formato inválido y fue omitido.")
                continue

            try:
                productos.append(self._reconstruir_producto(registro))
            except KeyError as error:
                print(f"Se encontró un registro de producto incompleto (falta {error}) y fue omitido.")
            except ValueError as error:
                print(f"Se encontró un producto con datos inválidos y fue omitido: {error}")

        return productos

    def _reconstruir_producto(self, registro: dict) -> Producto:
        """Convierte un registro (dict) en un objeto Producto o Bebida.

        Utiliza la clave "tipo" para reconstruir la clase correcta.
        Las claves faltantes producen KeyError; los valores invalidos
        producen ValueError, ambos gestionados por quien llama a este
        metodo.
        """
        tipo = registro.get("tipo", "producto")

        if tipo == "bebida":
            return Bebida(
                registro["codigo"],
                registro["nombre"],
                registro["categoria"],
                registro["precio"],
                registro["tamano"],
                registro["envase"],
            )

        return Producto(
            registro["codigo"],
            registro["nombre"],
            registro["categoria"],
            registro["precio"],
        )

    def guardar_productos(self, productos: list[Producto]) -> bool:
        """Convierte la coleccion de productos a JSON y la guarda.

        Devuelve True si la escritura fue exitosa y False si no fue
        posible guardar (por ejemplo, por falta de permisos).
        """
        datos = [producto.to_dict() for producto in productos]

        try:
            self._ruta_productos.parent.mkdir(parents=True, exist_ok=True)
            with open(self._ruta_productos, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)
            return True
        except PermissionError:
            print("No hay permisos suficientes para guardar el archivo de productos.")
            return False
