
# --------------------------------------------------------------
# CONSTANTES (umbrales de la lógica de negocio)
# --------------------------------------------------------------
DURACION_ALTA = 180   # Alto: duración mayor a 180 segundos
CLICS_ALTOS = 8       # Alto: clics mayor a 8
DURACION_BAJA = 60    # Bajo: duración menor a 60 segundos
CLICS_BAJOS = 3       # Bajo: clics menor a 3
# --------------------------------------------------------------
# DATOS INICIALES
# Matriz con formato por fila: [ID del cliente, Duración (s), Clics]
# --------------------------------------------------------------
sesiones = [
    [101, 240, 12],   # Alto
    [102, 45, 10],    # Bajo (duración < 60)
    [103, 120, 5],    # Medio
    [104, 300, 2],    # Bajo (clics < 3)
    [105, 180, 9],    # Medio (duración = 180, no es > 180)
    [106, 200, 8],    # Medio (clics = 8, no es > 8)
    [107, 60, 3],     # Medio (límites exactos de "Bajo")
    [108, 185, 15],   # Alto
]
# --------------------------------------------------------------
# MÓDULO (FUNCIÓN): clasificación de compromiso de una sesión
# --------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Recibe la duración y los clics de una sesión y retorna
    "Alto", "Bajo" o "Medio" según las reglas de negocio."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"
# --------------------------------------------------------------
# SALIDA: informe de compromiso por cliente
# --------------------------------------------------------------
def mostrar_informe(matriz):
    """Recorre la matriz y muestra el ID del cliente con su
    clasificación final de compromiso."""
    print("=" * 40)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID del cliente':<20}{'Compromiso':<15}")
    print("-" * 40)
    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<20}{nivel:<15}")
    print("=" * 40)
6
# --------------------------------------------------------------
# PROGRAMA PRINCIPAL
# --------------------------------------------------------------
def main():
    mostrar_informe(sesiones)
if __name__ == "__main__":
    main()
