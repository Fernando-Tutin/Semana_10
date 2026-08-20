from modelos.producto import Producto


class Bebida(Producto):
    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tamano: str,
        envase: str
    ) -> None:

        super().__init__(codigo, nombre, categoria, precio)

        self._tamano = tamano
        self._envase = envase

    @property
    def tamano(self) -> str:
        return self._tamano

    @property
    def envase(self) -> str:
        return self._envase

    def mostrar_informacion(self) -> str:
        return (
            f"[Bebida] "
            f"Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"Tamaño: {self._tamano} | "
            f"Envase: {self._envase}"
        )

    def to_dict(self) -> dict:
        """Convierte la bebida a un diccionario compatible con JSON.

        Extiende el diccionario base de Producto agregando el tipo y los
        campos propios de Bebida, para no perder esta informacion al
        persistir la coleccion.
        """
        datos = super().to_dict()
        datos["tipo"] = "bebida"
        datos["tamano"] = self.tamano
        datos["envase"] = self.envase
        return datos
