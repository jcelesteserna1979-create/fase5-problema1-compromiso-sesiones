# Nombre del estudiante: Jorge Serna Rengifo
# Grupo: 213022_975
# Programa: Ingenieria en inteligencia artificial y ciencia de datos
# Codigo Fuente: autoria propia

# Matriz con los datos de las sesiones de los clientes
# Cada fila contiene: ID, duracion en segundos y numero de clics

MATRIZ_SESIONES = [
    [1001, 220, 12],
    [1002, 45, 6],
    [1003, 130, 2],
    [1004, 120, 5],
    [1005, 180, 9]
]


def clasificar_compromiso(duracion, clics):
    """
    Determina el nivel de compromiso de una sesion
    teniendo en cuenta su duracion y numero de clics.
    """

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


def generar_informe(matriz):
    """
    Recorre la matriz y muestra el ID del cliente
    junto con su clasificacion de compromiso.
    """

    print("\n===== INFORME DE COMPROMISO DE CLIENTES =====")
    print("ID del cliente       Clasificacion")
    print("--------------------------------------------")

    for sesion in matriz:

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        clasificacion = clasificar_compromiso(duracion, clics)

        print(f"{id_cliente}                 {clasificacion}")

    print("--------------------------------------------")
    print("Fin del informe.")


# Ejecutar el programa
if __name__ == "__main__":
    generar_informe(MATRIZ_SESIONES)