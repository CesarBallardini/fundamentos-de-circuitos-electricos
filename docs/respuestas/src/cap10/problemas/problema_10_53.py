"""Problema 10.53 (Alexander y Sadiku, 3.ª ed., sección 10.5): transformaciones de fuentes en una escalera.

Figura 10.97: fuente de 20∠0° V con 4 Ω en serie hasta el nodo A; de A a tierra j2 Ω; de A a B −j3 Ω; de B a
tierra 2 Ω; de B a C j4 Ω, y de C a tierra −j2 Ω, con la tensión Vo.

Transformaciones sucesivas: 5 A en paralelo con 4 Ω y j2 Ω (Z1); vuelta a fuente de tensión 5·Z1 con Z1 y
−j3 Ω en serie (Z2); otra vez a fuente de corriente, en paralelo con 2 Ω (Z3); y al final el divisor con j4 y
−j2 Ω.
"""

import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Z1 = par(4, 2j)
    V1 = 5 * Z1  # 20 V/4 Ω = 5 A
    Z2 = Z1 - 3j
    Z3 = par(Z2, 2)
    V3 = V1 / Z2 * Z3
    Vo = V3 * (-2j) / (Z3 + 4j - 2j)
    return {
        'Vo [V]': Vo,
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
