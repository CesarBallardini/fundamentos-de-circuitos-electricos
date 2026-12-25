"""Problema de práctica 13.16 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 594): acoplar una carga de 100 Ω.

Una fuente de 30 V con resistencia interna Rs alimenta una carga RL = 100 Ω a través de un ideal 1:n (figura 13.64).
El enunciado dice Rs = 2.5 Ω, pero la respuesta del libro (n = 0.2, 3 V) corresponde a Rs = 2.5 kΩ (errata de los
apuntes); se resuelve con 2.5 kΩ. Con (13.73), n² = RL/Rs; adaptada, la carga reflejada es Rs, la tensión del
primario es la mitad de la de la fuente y la de la carga, n veces esa. Comprobación: la potencia de la carga es la
máxima, Vs²/(4 Rs), y la misma que entra al primario.

Respuesta del libro: n = 0.2, VL = 3 V.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, Rs, RL = 30.0, 2.5e3, 100.0  # V, Ω, Ω
    n = math.sqrt(RL / Rs)
    Zent = RL / n**2
    V1 = Vs * Zent / (Rs + Zent)
    VL = n * V1
    Rs_impreso = 2.5  # Ω, el valor del enunciado
    n_impreso = math.sqrt(RL / Rs_impreso)
    return {
        'n': n,
        'Zent [Ω]': Zent,
        'V1 [V]': V1,
        'VL [V]': VL,
        'P carga [mW]': VL**2 / RL * 1000,
        'Pmáx = Vs²/(4 Rs) [mW]': Vs**2 / (4 * Rs) * 1000,
        'P primario [mW]': V1**2 / Zent * 1000,
        'n con Rs = 2.5 Ω': n_impreso,
        'VL con Rs = 2.5 Ω [V]': n_impreso * Vs / 2,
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
