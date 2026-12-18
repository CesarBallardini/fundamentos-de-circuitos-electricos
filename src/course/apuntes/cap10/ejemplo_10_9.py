"""Ejemplo 10.9 (Alexander y Sadiku, 3.ª ed., sección 10.6, pp. 428–429): Thevenin con una fuente dependiente.

Circuito de la figura 10.25: fuente de 15∠0° A que entra en el nodo superior T; de T a tierra, 2 Ω y
−j4 Ω en serie, por los que baja Io; de T al terminal a, 4 Ω y j3 Ω en serie; entre a y b (tierra), una fuente
dependiente 0.5Io que baja.

A circuito abierto, la corriente de 4 + j3 Ω es 0.5Io, y la LCK en T da 15 = Io + 0.5Io; con la LTK,
Vth = Io(2 − j4) − 0.5Io(4 + j3). Con la fuente independiente abierta y una de prueba Is que entra en a, la LCK
da Is = Io + 0.5Io, y Vs = Io(2 − j4 + 4 + j3), así que Zth = Vs/Is. IN = Vth/Zth.

Respuesta del libro: Vth = −j55 V, Zth = 4 − j0.667 Ω, IN = 13.56∠−80.54° A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Io = 15 / 1.5  # LCK en T a circuito abierto: 15 = Io + 0.5·Io
    Vth = Io * (2 - 4j) - 0.5 * Io * (4 + 3j)
    Is = 3.0  # fuente de prueba, como en el libro
    Io = Is / 1.5  # LCK con la fuente independiente abierta
    Zth = Io * (2 - 4j + 4 + 3j) / Is
    return {
        'Vth [V]': Vth,
        'Zth [Ω]': Zth,
        'IN [A]': Vth / Zth,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
