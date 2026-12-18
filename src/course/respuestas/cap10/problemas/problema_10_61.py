"""Problema 10.61 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin con una fuente controlada por corriente.

Figura 10.104: fuente de 2∠0° A que entra en el nodo A; de A a tierra −j3 Ω (corriente Ix, hacia abajo); de A al
terminal a 4 Ω, y una fuente controlada 1.5Ix que entra en a.

A circuito abierto, la corriente de los 4 Ω (de A hacia a) es −1.5Ix, y la LCK en A da 2 = Ix − 1.5Ix: Ix = −4 A
y Vth = −j3·Ix + 4·1.5Ix. Con la fuente anulada y 1 A que entra en a, la corriente de a hacia A es 1 + 1.5Ix y
es la misma Ix: Ix = −2 A, y Zth = −j3·Ix + 4·Ix.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Ix = 2 / (1 - 1.5)  # a circuito abierto
    Vth = -3j * Ix + 4 * 1.5 * Ix  # VA más la caída en los 4 Ω (la corriente va de a hacia A)
    Ix = 1 / (1 - 1.5)  # con 1 A de prueba en a
    Zth = -3j * Ix + 4 * Ix
    return {
        'Zth [Ω]': Zth,
        'Vth [V]': Vth,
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
