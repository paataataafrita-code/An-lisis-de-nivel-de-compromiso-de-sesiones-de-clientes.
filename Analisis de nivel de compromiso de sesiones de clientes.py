# ============================================================
# Evaluación Final POA - Problema 1
# Análisis de nivel de compromiso de sesiones de clientes
# ============================================================

# Datos iniciales: matriz con [ID Cliente, Duración (seg), Eventos Clics]
sesiones = [
    [101, 200, 10],
    [102, 50,  2 ],
    [103, 120, 5 ],
    [104, 300, 15],
    [105, 55,  8 ],
    [106, 90,  3 ],
    [107, 250, 9 ],
]

# ============================================================
# Módulo: clasificar el nivel de compromiso de una sesión
# ============================================================
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# ============================================================
# Generación del informe
# ============================================================
def generar_informe(sesiones):
    print("=" * 40)
    print("   INFORME DE NIVEL DE COMPROMISO")
    print("=" * 40)
    print(f"{'ID Cliente':<15} {'Clasificación':<15}")
    print("-" * 40)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion   = sesion[1]
        clics      = sesion[2]
        nivel      = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} {nivel:<15}")

    print("=" * 40)

# ============================================================
# Programa principal
# ============================================================
generar_informe(sesiones)