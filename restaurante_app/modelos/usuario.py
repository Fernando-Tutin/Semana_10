class Usuario:
    """Usuario entidad general que representa a una persona registrada en el
    sistema. Anteriormente esta informacion se manejaba mediante la
    clase Cliente; en esta Semana 9 se generaliza como Usuario para que
    el proyecto pueda evolucionar mas adelante hacia distintos tipos
    de usuario sin implementar todavia una jerarquia adicional.
    """

    def __init__(
        self,
        identificacion: str,
        nombre: str,
        correo: str
    ) -> None:

        self.identificacion = identificacion
        self.nombre = nombre
        self.correo = correo

    @property
    def identificacion(self) -> str:
        return self._identificacion

    @identificacion.setter
    def identificacion(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La identificación del usuario no puede estar vacía.")
        self._identificacion = valor.strip()

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre del usuario no puede estar vacío.")
        self._nombre = valor.strip()

    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        if not valor or "@" not in valor or "." not in valor:
            raise ValueError("El correo del usuario no tiene un formato válido.")
        self._correo = valor.strip()

    def mostrar_informacion(self) -> str:
        return (
            f"Identificación: {self._identificacion} | "
            f"Nombre: {self._nombre} | "
            f"Correo: {self._correo}"
        )
