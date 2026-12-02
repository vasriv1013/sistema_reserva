import os

from config import TITULO_SISTEMA, ANCHO_PANTALLA

from espacios import (
    obtener_todos_los_espacios,
    buscar_espacio_por_codigo,
    obtener_espacios_disponibles,
    obtener_tipos_de_espacio,
    # SEMANA 2: función para guardar un espacio nuevo.
    registrar_espacio,
    # ===== INICIO SEMANA 3 =====
    # SEMANA 3: función para actualizar un espacio existente.
    actualizar_espacio,
    # ===== FIN SEMANA 3 =====
    # ===== INICIO SEMANA 4 =====
    # SEMANA 4: función para eliminar un espacio existente.
    eliminar_espacio
    # ===== FIN SEMANA 4 =====
)


def limpiar_pantalla():
    """
    Limpia la terminal dependiendo del sistema operativo.
    """

    os.system("cls" if os.name == "nt" else "clear")


def linea(caracter="="):
    """
    Imprime una línea utilizando el ancho definido.
    """

    print(caracter * ANCHO_PANTALLA)


def titulo(texto):
    """
    Muestra encabezados centrados.
    """

    linea("=")

    print(texto.center(ANCHO_PANTALLA))

    linea("=")


def pausa():

    print()

    input("Presione ENTER para continuar...")


def menu_principal():

    limpiar_pantalla()

    titulo(TITULO_SISTEMA)

    print()
    print("  1. Listar espacios")
    print("  2. Consultar espacio")
    print("  3. Ver espacios disponibles")
    print("  4. Ver tipos de espacios")
    # SEMANA 2: nueva opción del menú.
    print("  5. Registrar espacio")
    # ===== INICIO SEMANA 3 =====
    # SEMANA 3: nueva opción del menú.
    print("  6. Actualizar espacio")
    # ===== FIN SEMANA 3 =====
    # ===== INICIO SEMANA 4 =====
    # SEMANA 4: nueva opción del menú.
    print("  7. Eliminar espacio")
    # ===== FIN SEMANA 4 =====
    print("  8. Salir")
    print()

    linea("-")

    opcion = input("Seleccione una opción: ")

    return opcion


def mostrar_tabla(espacios):

    if not espacios:

        print()
        print("No existen registros para mostrar.")

        return

    print()

    print(
        f"{'CÓDIGO':<10}"
        f"{'NOMBRE':<30}"
        f"{'TIPO':<16}"
        f"{'CAP.':<7}"
        f"{'ESTADO':<15}"
    )

    linea("-")

    for espacio in espacios:

        print(
            f"{espacio['codigo']:<10}"
            f"{espacio['nombre'][:28]:<30}"
            f"{espacio['tipo'][:14]:<16}"
            f"{espacio['capacidad']:<7}"
            f"{espacio['estado']:<15}"
        )


def listar_espacios():

    limpiar_pantalla()

    titulo("LISTADO GENERAL DE ESPACIOS")

    espacios = obtener_todos_los_espacios()

    mostrar_tabla(espacios)

    print()

    linea("-")

    print(f"Total de espacios registrados: {len(espacios)}")

    pausa()


def consultar_espacio():

    limpiar_pantalla()

    titulo("CONSULTA DE ESPACIO")

    print()

    codigo = input(
        "Ingrese el código del espacio: "
    ).strip()

    if codigo == "":

        print()
        print("Debe ingresar un código.")

        pausa()

        return

    espacio = buscar_espacio_por_codigo(codigo)

    if espacio is None:

        print()
        print("Espacio no encontrado.")

        pausa()

        return

    print()

    linea("-")

    print(f"Código       : {espacio['codigo']}")
    print(f"Nombre       : {espacio['nombre']}")
    print(f"Tipo         : {espacio['tipo']}")
    print(f"Capacidad    : {espacio['capacidad']} personas")
    print(f"Ubicación    : {espacio['ubicacion']}")
    print(f"Estado       : {espacio['estado']}")

    linea("-")

    pausa()


# SEMANA 2: pantalla, validación y registro de un espacio nuevo.
def registrar_nuevo_espacio():
    """
    Solicita los datos de un espacio y lo guarda si son válidos.
    """

    limpiar_pantalla()

    titulo("REGISTRO DE ESPACIO")

    print()

    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    tipo = input("Tipo: ").strip()
    capacidad_texto = input("Capacidad: ").strip()
    ubicacion = input("Ubicación (opcional): ").strip()

    if codigo == "" or nombre == "" or tipo == "":

        print()
        print("Código, nombre y tipo son obligatorios.")

        pausa()

        return

    try:
        capacidad = int(capacidad_texto)

    except ValueError:

        print()
        print("La capacidad debe ser un número entero.")

        pausa()

        return

    if capacidad <= 0:

        print()
        print("La capacidad debe ser mayor que cero.")

        pausa()

        return

    if buscar_espacio_por_codigo(codigo) is not None:

        print()
        print("Ya existe un espacio con ese código.")

        pausa()

        return

    registrado = registrar_espacio(
        codigo,
        nombre,
        tipo,
        capacidad,
        ubicacion
    )

    print()

    if registrado:
        print("Espacio registrado correctamente.")

    else:
        print("No se pudo registrar: el código ya existe.")

    pausa()


# ===== INICIO SEMANA 3 =====
# SEMANA 3: pantalla para editar datos sin cambiar el código.
def actualizar_datos_espacio():
    """
    Solicita un código y actualiza los datos editables del espacio.
    """

    limpiar_pantalla()

    titulo("ACTUALIZACIÓN DE ESPACIO")

    print()

    codigo = input("Código del espacio a actualizar: ").strip()

    if codigo == "":

        print()
        print("Debe ingresar un código.")

        pausa()

        return

    espacio = buscar_espacio_por_codigo(codigo)

    if espacio is None:

        print()
        print("Espacio no encontrado.")

        pausa()

        return

    print()
    print("Presione ENTER para conservar el valor actual.")
    print()

    nombre = input(f"Nombre [{espacio['nombre']}]: ").strip()
    tipo = input(f"Tipo [{espacio['tipo']}]: ").strip()
    capacidad_texto = input(
        f"Capacidad [{espacio['capacidad']}]: "
    ).strip()

    ubicacion_actual = espacio["ubicacion"] or ""
    ubicacion = input(f"Ubicación [{ubicacion_actual}]: ").strip()

    if nombre == "":
        nombre = espacio["nombre"]

    if tipo == "":
        tipo = espacio["tipo"]

    if capacidad_texto == "":
        capacidad = espacio["capacidad"]

    else:
        try:
            capacidad = int(capacidad_texto)

        except ValueError:

            print()
            print("La capacidad debe ser un número entero.")

            pausa()

            return

    if capacidad <= 0:

        print()
        print("La capacidad debe ser mayor que cero.")

        pausa()

        return

    if ubicacion == "":
        ubicacion = ubicacion_actual

    actualizado = actualizar_espacio(
        espacio["codigo"],
        nombre,
        tipo,
        capacidad,
        ubicacion
    )

    print()

    if actualizado:
        print("Espacio actualizado correctamente.")

    else:
        print("No se pudo actualizar el espacio.")

    pausa()
# ===== FIN SEMANA 3 =====


# ===== INICIO SEMANA 4 =====
# SEMANA 4: pantalla de confirmación y eliminación de un espacio.
def eliminar_datos_espacio():
    """
    Busca un espacio por código y lo elimina después de confirmarlo.
    """

    limpiar_pantalla()

    titulo("ELIMINACIÓN DE ESPACIO")

    print()

    codigo = input("Código del espacio a eliminar: ").strip()

    if codigo == "":

        print()
        print("Debe ingresar un código.")

        pausa()

        return

    espacio = buscar_espacio_por_codigo(codigo)

    if espacio is None:

        print()
        print("Espacio no encontrado.")

        pausa()

        return

    print()
    print(f"Código : {espacio['codigo']}")
    print(f"Nombre : {espacio['nombre']}")
    print(f"Tipo   : {espacio['tipo']}")
    print()

    confirmacion = input(
        "¿Confirma eliminar este espacio? (S/N): "
    ).strip().upper()

    if confirmacion != "S":

        print()
        print("Eliminación cancelada.")

        pausa()

        return

    eliminado = eliminar_espacio(espacio["codigo"])

    print()

    if eliminado:
        print("Espacio eliminado correctamente.")

    else:
        print("No se pudo eliminar el espacio.")

    pausa()
# ===== FIN SEMANA 4 =====


def listar_disponibles():

    limpiar_pantalla()

    titulo("ESPACIOS DISPONIBLES")

    espacios = obtener_espacios_disponibles()

    mostrar_tabla(espacios)

    print()

    linea("-")

    print(
        f"Cantidad de espacios disponibles: "
        f"{len(espacios)}"
    )

    pausa()


def listar_tipos():

    limpiar_pantalla()

    titulo("TIPOS DE ESPACIOS")

    tipos = obtener_tipos_de_espacio()

    print()

    if not tipos:

        print("No existen tipos registrados.")

    else:

        tipos_ordenados = sorted(tipos)

        contador = 1

        for tipo in tipos_ordenados:

            print(f"  {contador}. {tipo}")

            contador += 1

    print()

    linea("-")

    print(f"Cantidad de tipos diferentes: {len(tipos)}")

    pausa()


def ejecutar_sistema():

    while True:

        opcion = menu_principal()

        if opcion == "1":

            listar_espacios()

        elif opcion == "2":

            consultar_espacio()

        elif opcion == "3":

            listar_disponibles()

        elif opcion == "4":

            listar_tipos()

        # SEMANA 2: registro de espacios desde el menú principal.
        elif opcion == "5":

            registrar_nuevo_espacio()

        # ===== INICIO SEMANA 3 =====
        # SEMANA 3: actualización de espacios desde el menú principal.
        elif opcion == "6":

            actualizar_datos_espacio()

        # ===== FIN SEMANA 3 =====
        # ===== INICIO SEMANA 4 =====
        # SEMANA 4: eliminación de espacios desde el menú principal.
        elif opcion == "7":

            eliminar_datos_espacio()

        # ===== FIN SEMANA 4 =====
        elif opcion == "8":

            limpiar_pantalla()

            titulo(TITULO_SISTEMA)

            print()
            print(
                "Sistema finalizado correctamente."
                .center(ANCHO_PANTALLA)
            )
            print()

            break

        else:

            print()
            print("Opción incorrecta.")

            pausa()


if __name__ == "__main__":

    ejecutar_sistema()