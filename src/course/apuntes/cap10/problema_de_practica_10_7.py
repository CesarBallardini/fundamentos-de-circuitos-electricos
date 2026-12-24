"""Problema de práctica 10.7 (Alexander y Sadiku, 3.ª ed., sección 10.5, p. 426): transformación de fuentes.

Figura 10.19 (dada con impedancias): fuente de 4∠90° A (flecha hacia arriba) en paralelo con la rama 4 − j3 Ω; de
allí, 2 Ω y j1 Ω en serie hasta el nodo B; de B a tierra, j5 Ω y la rama 1 − j2 Ω, por la que baja Io.

Planteo: la fuente con 4 − j3 Ω en paralelo pasa a una fuente de tensión con la misma impedancia en serie; se suma
2 + j1 Ω, y la fuente de tensión con 6 − j2 Ω en serie vuelve a ser de corriente, en paralelo con j5 Ω y con la rama
de Io: un divisor de corriente. Comprobación: una ecuación nodal en B con el circuito original.

Respuesta del libro: Io = 3.288∠99.46° A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is = 4j  # 4∠90° A
    Z1 = 4 - 3j
    Vs = Is * Z1  # primera transformación
    Zs = Z1 + 2 + 1j  # serie con 2 + j1 Ω
    Is2 = Vs / Zs  # segunda transformación
    Y = [1 / Zs, 1 / 5j, 1 / (1 - 2j)]
    Io = Is2 * Y[2] / sum(Y)  # divisor de corriente
    # Comprobación: en el circuito original, la corriente de la fuente se reparte entre 4 − j3 Ω y la rama
    # 2 + j1 Ω en serie con j5 ∥ (1 − j2); la tensión de B, sobre la rama de Io.
    Zb = 1 / (1 / 5j + 1 / (1 - 2j))
    VB = Is * Z1 / (Z1 + 2 + 1j + Zb) * Zb
    return {'Vs [V]': Vs, 'Is2 [A]': Is2, 'Io [A]': Io, 'Io por divisores en el circuito original [A]': VB / (1 - 2j)}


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
