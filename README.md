# Restaurante App — Semana 10

**Estudiante:** Fernando Tutin
**Asignatura:** Programación Orientada a Objetos
**Unidad 3:** Manipulación de archivos y manejo de excepciones — Tema: Manejo de archivos, excepciones y persistencia JSON

## Descripción del sistema

`restaurante_app` es un sistema de consola para la administración básica de
un restaurante. Permite registrar, buscar, actualizar, eliminar y listar
productos (incluyendo bebidas, un tipo especializado de producto), registrar
y listar usuarios, y consultar las categorías de productos registradas.

Este proyecto es la evolución del `restaurante_app` de la Semana 9. La
arquitectura modular (`modelos/`, `servicios/`, `main.py`) y todas las
funcionalidades anteriores se conservan sin cambios. La mejora de esta
semana es que **los productos ya no se pierden al cerrar el programa**:
se guardan y se recuperan automáticamente mediante un archivo JSON.

## Estructura del proyecto

```
restaurante_app/
├── datos/
│   └── productos.json        # Persistencia de productos
├── modelos/
│   ├── __init__.py
│   ├── producto.py            # Clase Producto (+ to_dict)
│   ├── bebida.py              # Clase Bebida, hereda de Producto (+ to_dict)
│   └── usuario.py             # Clase Usuario (no se persiste esta semana)
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py    # Lectura y escritura de productos.json
│   └── restaurante.py         # Administra las colecciones en memoria
├── main.py                     # Punto de arranque y menú interactivo
└── README.md
```

## Responsabilidad de los componentes

- **`modelos/producto.py`**: representa un producto (código, nombre,
  categoría, precio) con sus validaciones. Incorpora `to_dict()`, que
  convierte el objeto en un diccionario compatible con JSON.
- **`modelos/bebida.py`**: especialización de `Producto` para bebidas. Su
  `to_dict()` extiende el de `Producto` agregando `tipo: "bebida"`, tamaño y
  envase, para no perder esa información al guardar.
- **`modelos/usuario.py`**: se conserva igual que en la Semana 9; su
  información permanece en memoria y no se persiste esta semana.
- **`servicios/restaurante.py`**: sigue siendo el único responsable de
  administrar las colecciones de `Producto` y `Usuario` (registrar, buscar,
  actualizar, eliminar, listar). Ahora puede recibir una lista de productos
  ya cargados al construirse, para que `main.py` no manipule la lista
  interna directamente.
- **`servicios/archivo_servicio.py`**: nuevo servicio, responsable
  exclusivo de la persistencia. Concentra toda la lectura y escritura de
  `datos/productos.json` mediante `with open()`, `json.load()` y
  `json.dump()`, y es quien reconstruye los objetos `Producto`/`Bebida` a
  partir de los registros guardados.
- **`main.py`**: crea `ArchivoServicio` y `Restaurante`, carga los
  productos guardados al iniciar, coordina el menú y solicita el guardado
  después de registrar, actualizar o eliminar un producto correctamente.

## Funcionamiento de `productos.json`

Cada producto se guarda como un diccionario con una clave `"tipo"` que
indica si corresponde a un `Producto` o a una `Bebida`:

```json
[
    {
        "tipo": "producto",
        "codigo": "P001",
        "nombre": "Hamburguesa",
        "categoria": "Comida rapida",
        "precio": 5.5
    },
    {
        "tipo": "bebida",
        "codigo": "B001",
        "nombre": "Jugo",
        "categoria": "Bebida",
        "precio": 2.0,
        "tamano": "Mediano",
        "envase": "Vaso"
    }
]
```

### Flujo de carga (al iniciar `main.py`)

1. Se crea `ArchivoServicio` apuntando a `datos/productos.json`.
2. `cargar_productos()` intenta abrir el archivo con `json.load()`.
3. Se valida que el contenido sea una lista de diccionarios.
4. Cada registro se convierte de nuevo en `Producto` o `Bebida` según su
   clave `"tipo"`.
5. La lista de objetos se entrega a `Restaurante` al construirlo.
6. El menú trabaja normalmente con objetos `Producto`, no con diccionarios.

### Flujo de guardado (tras registrar, actualizar o eliminar)

1. El usuario ejecuta una operación desde el menú.
2. `main.py` solicita la operación al servicio `Restaurante`.
3. `Restaurante` modifica su colección en memoria.
4. Si la operación fue exitosa, `main.py` llama a
   `archivo_servicio.guardar_productos(restaurante.listar_productos())`.
5. `ArchivoServicio` convierte cada producto con `to_dict()` y sobrescribe
   `productos.json` con `json.dump()`.

## Excepciones controladas

`archivo_servicio.py` gestiona de forma específica cada situación prevista,
sin usar capturas genéricas:

| Excepción | Dónde se controla | Comportamiento |
|---|---|---|
| `FileNotFoundError` | `cargar_productos()` | El programa inicia con una colección vacía si `productos.json` todavía no existe. |
| `json.JSONDecodeError` | `cargar_productos()` | Si el archivo existe pero su contenido no es JSON válido, se informa y se inicia con una colección vacía. |
| `PermissionError` | `cargar_productos()` y `guardar_productos()` | Se informa que no hay permisos suficientes para leer o escribir, sin detener el programa. |
| `KeyError` | `cargar_productos()` (por registro) | Si un registro no tiene alguna clave esperada (`codigo`, `nombre`, `categoria`, `precio`, o `tamano`/`envase` en bebidas), ese registro se omite y se informa cuál. |
| `ValueError` | `cargar_productos()` (por registro) y en los formularios de `main.py` | Si un registro tiene datos inválidos (por ejemplo, un precio negativo), se omite ese registro puntual sin afectar a los demás ni detener el programa. |

Un registro defectuoso nunca impide cargar el resto de la colección.

En `main.py`, cada función del menú que puede fallar (registrar producto,
registrar bebida, actualizar producto, registrar usuario) usa la estructura
completa `try / except / else`: el bloque `try` contiene únicamente la
construcción del objeto o la operación que puede lanzar `ValueError`; el
bloque `except` responde a esa situación concreta; y el bloque `else` se
ejecuta solo cuando no hubo excepción, para continuar con el registro y el
guardado. No se utiliza una captura genérica (`except Exception` o
`except: pass`) en ningún punto del programa: cada excepción manejada
responde a una causa concreta y anticipada.

## Cómo ejecutar el programa

Requiere Python 3.10 o superior.

```bash
cd restaurante_app
python main.py
```

Desde el menú se puede registrar productos y bebidas, buscarlos, actualizarlos,
eliminarlos, listarlos, registrar y listar usuarios, y consultar las
categorías únicas. Todas las operaciones sobre productos actualizan
automáticamente `datos/productos.json`.

## Cómo se comprobó la persistencia

1. Se ejecutó `main.py` y se registró un producto y una bebida.
2. Se verificó que `datos/productos.json` contenía ambos registros con la
   estructura esperada.
3. Se cerró por completo la aplicación (opción `0. Salir`).
4. Se volvió a ejecutar `main.py`: el programa mostró
   `"Se cargaron 2 producto(s) desde productos.json."` y `Listar productos`
   mostró correctamente ambos registros como objetos `Producto`/`Bebida`.
5. Se actualizó el producto y se eliminó la bebida; `productos.json` reflejó
   de inmediato el nuevo estado.
6. Se reinició la aplicación una vez más y se confirmó que solo quedaba el
   producto actualizado, demostrando que los cambios (no solo los registros
   originales) también persisten.
7. Adicionalmente se probó el comportamiento ante un archivo `productos.json`
   con contenido no válido y ante registros incompletos o con datos
   inválidos: en todos los casos el programa continuó funcionando,
   informando el problema y descartando únicamente el registro afectado.

## Reflexión

Persistir información en un archivo obliga a pensar en el programa como algo
que vive más allá de una sola ejecución: los datos deben sobrevivir al
cierre y reconstruirse correctamente al volver a iniciar. Separar esta
responsabilidad en `ArchivoServicio` mantiene a `Restaurante` enfocado en la
lógica del negocio y evita mezclar el manejo de archivos con las reglas del
dominio. Además, controlar cada excepción de forma específica (archivo
ausente, JSON corrupto, permisos, registros incompletos o inválidos) permite
que un solo dato defectuoso no comprometa toda la aplicación, algo esencial
cuando la información proviene de un archivo externo que puede ser
modificado o corrompido fuera del control del programa.
