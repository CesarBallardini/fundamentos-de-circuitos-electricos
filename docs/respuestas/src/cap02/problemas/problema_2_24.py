"""Problema 2.24 (Alexander y Sadiku, 3.ª ed., sección 2.4): ganancia con una fuente de corriente controlada.

Figura 2.88: Vs alimenta R1 y R2 en serie, con la corriente Io; la fuente controlada αIo, hacia abajo, está en
paralelo con R3 y R4, sobre los que está Vo. Io = Vs/(R1 + R2) y Vo = −αIo·(R3 ∥ R4), así que
Vo/Vs = −αR3R4/((R1 + R2)(R3 + R4)). Con todos los resistores iguales, Vo/Vs = −α/4, y para Vo/Vs = −10 hace
falta α = 40. La primera respuesta es una expresión: el programa la escribe como texto y calcula la segunda.
"""

import sys


def ganancia(alfa, r1, r2, r3, r4):
    """Vo/Vs de la figura 2.88: Io = Vs/(R1 + R2) y αIo baja por R3 ∥ R4."""
    return -alfa * (r3 * r4 / (r3 + r4)) / (r1 + r2)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # La ganancia es proporcional a α: con R iguales y α = 1 vale −1/4.
    alfa = -10.0 / ganancia(1.0, 1.0, 1.0, 1.0, 1.0)
    return {
        'Vo/Vs': r'$-\dfrac{\alpha R_3 R_4}{(R_1+R_2)(R_3+R_4)}$',
        'α (R iguales, Vo/Vs = −10)': alfa,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
