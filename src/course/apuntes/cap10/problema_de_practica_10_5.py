"""Problema de práctica 10.5 (Alexander y Sadiku, 3.ª ed., sección 10.4, p. 422): superposición.

El circuito del problema de práctica 10.3 (figura 10.8): Io baja por el resistor de 8 Ω, en serie con −j2 Ω entre
el nodo M y tierra; j4 Ω de M a tierra; 6 Ω de M al borne + de la fuente de 10∠30° V; fuente de 2∠0° A que entra a M.

Planteo: Io = Io' + Io'', con Io' debida a la fuente de tensión (la de corriente abierta) e Io'' a la de corriente
(la de tensión en corto). Las dos fuentes tienen la misma frecuencia y los aportes se suman como fasores.

Respuesta del libro: Io = 1.194∠65.45° A.
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    E = cmath.rect(10, math.radians(30))
    Zi = 8 - 2j  # la rama de Io, del nodo M a tierra
    # Fuente de tensión sola: divisor entre 6 Ω y j4 ∥ (8 − j2).
    Zp = par(4j, Zi)
    VM1 = E * Zp / (6 + Zp)
    # Fuente de corriente sola: 2 A sobre 6 ∥ j4 ∥ (8 − j2).
    VM2 = 2 * par(6, 4j, Zi)
    return {
        'Io con la fuente de tensión [A]': VM1 / Zi,
        'Io con la fuente de corriente [A]': VM2 / Zi,
        'Io [A]': (VM1 + VM2) / Zi,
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
