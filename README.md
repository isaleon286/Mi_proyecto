# TRABAJO DE POO

**Aplicación educativa de terminal** para aprender Programación Orientada a Objetos en Python, desde conceptos básicos hasta mixins. 18 bloques temáticos con ejercicios interactivos, validación de entrada, persistencia de resultados y documentación de asistencia IA.

---

## Quick path

1. **Ejecutar**: `python views/main.py` (desde la raíz del proyecto)
2. **Navegar**: elegí un bloque del 0 al 17, luego un ejercicio del 1 al 4
3. **Salir**: opción 18 (o `S`) en el menú principal

---

## Estructura del proyecto

```
TRABAJO DE POO/
│
├── views/                        # Sistema de UI y navegación
│   ├── main.py                   # Entry point del programa
│   ├── menu.py                   # Punto de inicio del menú general
│   └── ui/                       # Paquete de componentes de interfaz
│       ├── __init__.py           # Export público de todas las clases
│       ├── base.py               # UIComponent — clase base abstracta
│       ├── boton.py              # Boton — sistema formal de botones
│       ├── json_handler.py       # JSONHandler — carga menu_data.json
│       ├── marco.py              # Marco — limpiar pantalla, títulos, recuadros
│       ├── tabla.py              # Tabla — mostrar datos en formato tabla
│       ├── menu.py               # Menu — menú principal con botones
│       ├── sub_menu.py           # SubMenu — menú de ejercicios por bloque
│       ├── validation_engine.py  # ValidationEngine — validación interactiva
│       ├── validation.py         # Validation — validador legacy (DEPRECATED)
│       ├── exercise_doc.py       # ExerciseDoc + IAMetadata — dataclasses
│       └── txt_persistence.py    # TxtPersistence — guardar resultados en .txt
│
├── bloques/                      # 18 bloques de ejercicios (clases POO)
│   ├── bloque0.py                # Introducción a POO
│   ├── bloque1.py                # El Constructor __init__
│   ├── bloque2.py                # Variables y tipos de datos
│   ├── bloque3.py                # Operadores
│   ├── bloque4.py                # Entrada y salida (input/print)
│   ├── bloque5.py                # Condicionales (if/elif/else)
│   ├── bloque6.py                # Bucles (for/while)
│   ├── bloque7.py                # Funciones
│   ├── bloque8.py                # Listas
│   ├── bloque9.py                # Tuplas
│   ├── bloque10.py               # Diccionarios
│   ├── bloque11.py               # Conjuntos (set)
│   ├── bloque12.py               # Excepciones (try/except)
│   ├── bloque13.py               # Decoradores
│   ├── bloque14.py               # Unpacking (desempaquetado)
│   ├── bloque15.py               # Funciones de orden superior
│   ├── bloque16.py               # Archivos y JSON
│   └── bloque17.py               # Mixins
│
├── Archivos/                     # Datos y persistencia
│   ├── menu_data.json            # Configuración de bloques y ejercicios
│   └── txt/                      # Resultados guardados (inmutables)
│
└── openspec/                     # Artefactos SDD (especificaciones y diseño)
    ├── specs/                    # Especificaciones técnicas
    └── changes/archive/          # Historial de cambios archivados
```

---

## Cómo funciona el sistema

### Flujo de navegación

```
main.py
  │
  ▼
Menu.mostrar()          ← Menú principal con 18 bloques
  │
  ├── [0] → ejecutar TODOS los bloques en secuencia
  ├── [1-17] → SubMenu del bloque seleccionado
  └── [18] → salir del programa
         │
         ▼
      SubMenu.mostrar()    ← Lista de ejercicios del bloque
         │
         ├── [1-4] → ejecutar ejercicio (con enunciado, desarrollo, código y resultado)
         ├── [V]   → volver al menú principal
         │
         ▼
      Ejecución del ejercicio
         │
         ├── ValidationEngine (si requiere input del usuario)
         ├── Muestra: enunciado → desarrollo → código → resultado
         └── TxtPersistence (guarda resultado en Archivos/txt/)
```

### Las clases del sistema

| Clase | Archivo | Función |
|-------|---------|---------|
| **Menu** | `views/ui/menu.py` | Menú principal con lista de bloques, dispatch centralizado |
| **SubMenu** | `views/ui/sub_menu.py` | Menú de ejercicios por bloque, ejecuta y persiste resultados |
| **Marco** | `views/ui/marco.py` | Limpia pantalla, dibuja títulos centrados y recuadros |
| **Tabla** | `views/ui/tabla.py` | Muestra datos en formato tabla con columnas |
| **Boton** | `views/ui/boton.py` | Botón formal con label, acción y estado enabled/disabled |
| **JSONHandler** | `views/ui/json_handler.py` | Carga `menu_data.json`, resuelve funciones vía importlib |
| **ValidationEngine** | `views/ui/validation_engine.py` | 5 validadores interactivos (entero, texto, opciones, sí/no, decimal) |
| **TxtPersistence** | `views/ui/txt_persistence.py` | Guarda resultados en .txt con hash SHA256 y flag readonly |
| **ExerciseDoc** | `views/ui/exercise_doc.py` | Dataclass con enunciado, desarrollo, respuesta, código y metadata IA |
| **IAMetadata** | `views/ui/exercise_doc.py` | Dataclass con modelo IA, prompts usados y fecha |
| **UIComponent** | `views/ui/base.py` | Clase base abstracta para todos los componentes UI |

### Sistema de botones (Boton + Dispatch)

Cada opción del menú se representa como un `Boton` con:

- **key**: identificador único
- **label**: texto visible
- **accion**: tipo de acción (`navegar`, `volver`, `salir`, `ejecutar`)
- **enabled**: si está habilitado

El dispatch centralizado en Menu y SubMenu recibe el input del usuario y ejecuta la acción correspondiente:

```python
def _dispatch(self, opcion):
    if opcion == "volver":
        return "navigate:back"
    if 1 <= opcion <= len(self.ejercicios):
        self.ejecutar_ejercicio(self.ejercicios[opcion - 1])
```

### Validación de entrada (ValidationEngine)

Reemplaza el `input()` + validación manual por validadores reutilizables:

```python
edad = ValidationEngine.entero("Ingrese su edad: ", min_val=0, max_val=120)
# Si el usuario ingresa "abc" → muestra error y repite
# Si ingresa "150" → muestra "El valor debe ser menor o igual a 120" y repite
```

| Validador | Descripción | Ejemplo |
|-----------|-------------|---------|
| `entero(prompt, min_val, max_val)` | Número entero en rango | `entero("Edad: ", 0, 120)` |
| `texto(prompt, required, vacio_ok)` | Texto no vacío | `texto("Nombre: ")` |
| `opciones(prompt, opciones)` | Selección de lista | `opciones("Color: ", ["Rojo","Azul"])` |
| `si_no(prompt)` | Respuesta sí/no | `si_no("¿Continuar?")` |
| `decimal(prompt, min_val, max_val)` | Número decimal | `decimal("Precio: ", 0)` |

### Persistencia de resultados (TxtPersistence)

Cada vez que se ejecuta un ejercicio, `SubMenu` invoca automáticamente `TxtPersistence` para guardar el resultado:

```
Archivos/txt/bloque5_ejercicio1_20260516_143022.txt
```

Cada archivo contiene:

```
=== INICIO ===
Timestamp: 2026-05-16T14:30:22
Bloque: 5
Ejercicio: 1
[contenido del resultado]
--- HASH INTEGRIDAD ---
a3f2b8c1d9e0...  ← SHA256 del contenido previo
```

El archivo se marca como **solo lectura** post-escritura. Si alguien lo modifica manualmente, el hash no coincide y `TxtPersistence.verify()` lo detecta.

### Documentación IA (IAMetadata)

Cada bloque incluye metadatos de la IA utilizada para generar/mejorar los ejercicios:

```python
IA_METADATA = {
    1: {
        "modelo": "Gemini",
        "prompt_usado": "Crea un ejercicio sobre...",
        "prompt_proceso_similar": "Genera un problema parecido...",
        "resolucion_proceso_similar": "Se resolvió...",
        "repeticion_hasta_comprension": 1
    },
    # ...
}
```

Esto permite a los estudiantes documentar el uso de herramientas de IA en su proceso de aprendizaje.

---

## Los 18 bloques de ejercicios

Cada bloque tiene 4 ejercicios (1 al 4). Los ejercicios 1-3 cubren conceptos fundamentales del tema. El ejercicio 4 es un ejercicio integrador más completo.

| Bloque | Tema | Ejercicios |
|--------|------|------------|
| **0** | **Introducción a POO** | Identificar clases en un sistema real, crear la clase Persona, entender clase vs objeto |
| **1** | **El Constructor __init__** | Clase Producto con validación, Estudiante con notas, @classmethod desde_diccionario |
| **2** | **Variables y tipos de datos** | Tipos simples y complejos, acceso por índice y slicing, clase con str/list/dict |
| **3** | **Operadores** | Operadores aritméticos, == vs is, precedencia de operadores |
| **4** | **Entrada y salida** | Input con f-strings, suma y promedio, concatenación sin casting |
| **5** | **Condicionales** | Par/impar, calificación con letras, sistema de login |
| **6** | **Bucles** | While del 1 al 10, enumerate con frutas, list comprehension |
| **7** | **Funciones** | Función doble, *args para sumar lista, factorial recursivo |
| **8** | **Listas** | Append + sort, sum/max/min, referencia vs copia |
| **9** | **Tuplas** | Inmutabilidad, unpacking con *resto, coordenadas con for |
| **10** | **Diccionarios** | Acceso [] y get(), iteración items(), referencia vs copia |
| **11** | **Conjuntos** | Unión/intersección/diferencia, eliminar duplicados, diferencia simétrica |
| **12** | **Excepciones** | ValueError en input, IndexError en lista, try/except múltiple |
| **13** | **Decoradores** | Decorador @iniciar, decorador @validar_positivo, decorador @log |
| **14** | **Unpacking** | Desempaquetado con *mitad, *lista como argumentos, **dict |
| **15** | **Orden Superior** | map() +1, filter() >3, reduce() multiplicación |
| **16** | **Archivos y JSON** | Escribir/leer .txt, json.dump/load, lista de usuarios en JSON |
| **17** | **Mixins** | PromedioMixin, ValidacionMixin, ExportarMixin |

### Ejercicio 4 — Ejercicios integradores

Cada bloque tiene un ejercicio 4 que integra todos los conceptos del bloque:

| Bloque | Ejercicio 4 | Qué hace |
|--------|-------------|----------|
| 0 | Clases en una biblioteca | Identifica 5 clases del mundo real |
| 1 | Factura con validación | Clase Factura con items y @classmethod |
| 2 | Tipos complejos prácticos | Lista de compras, tupla de coordenadas, dict de inventario |
| 3 | Calculadora de descuento | Precio, % descuento, IVA paso a paso |
| 4 | Sistema de encuesta | Recopila datos personales y muestra resumen |
| 5 | Calculadora de IMC | Clasifica peso según IMC |
| 6 | Tabla de multiplicar | For anidados con formato de tabla |
| 7 | Calculadora geométrica | Áreas con funciones lambda y *args |
| 8 | Sistema de notas | Ingreso, promedio, ordenamiento, max/min |
| 9 | Registro de ciudades | Lista de tuplas con desempaquetado |
| 10 | Agenda telefónica | CRUD básico con dict anidado |
| 11 | Operaciones entre estudiantes | Unión, intersección, diferencia de conjuntos |
| 12 | Calculadora robusta | Manejo de ValueError, ZeroDivisionError, TypeError |
| 13 | Decorador @tiempo_ejecucion | Mide tiempo de ejecución de funciones |
| 14 | Unpacking avanzado | Swap, coordenadas, merge de configuraciones |
| 15 | Pipeline de datos | map → filter → reduce sobre lista de ventas |
| 16 | Sistema de notas persistente | Guarda/carga JSON con with |
| 17 | Sistema completo con mixins | SerializadorMixin + ValidacionMixin en Producto |

---

## Cómo funciona cada ejercicio

Cada ejercicio se implementa como un **método estático** dentro de la clase `BloqueN`:

```python
class Bloque5:
    @staticmethod
    def ejercicio1():
        """Par o impar — determina si un número ingresado es par o impar."""
        num = ValidationEngine.entero("Ingrese un número: ")
        if num % 2 == 0:
            print(f"{num} es PAR")
        else:
            print(f"{num} es IMPAR")
```

Al ejecutarse desde el SubMenu:

1. Se limpia la pantalla
2. Se muestra el título del bloque y ejercicio
3. Se muestra el **enunciado** (qué debe hacer el programa)
4. Se muestra el **desarrollo** (explicación paso a paso)
5. Se ejecuta el código (posiblemente con input del usuario validado)
6. Se muestra el **resultado**
7. Se guarda el resultado en `Archivos/txt/`
8. Se pausa hasta que el usuario presione Enter

---

## Requisitos

- **Python 3.11+** (tipado con `int | None`, `list[str]`)
- Sin dependencias externas — solo **stdlib**

---

## Convenciones de código

- **POO puro**: cada bloque es una clase `BloqueN`, cada ejercicio es un método `@staticmethod`
- **Sin funciones sueltas**: no hay funciones `menu_bloqueN()` ni `ejecutar_bloqueN()` a nivel de módulo
- **Nombres en español**: clases, métodos y comentarios en español (proyecto educativo)
- **Validación centralizada**: usar `ValidationEngine` en lugar de `input()` + validación inline
- **Documentación IA**: cada ejercicio expone metadatos de asistencia vía `IA_METADATA`

---

## Licencia

Proyecto educativo — uso libre para aprendizaje de POO en Python.
