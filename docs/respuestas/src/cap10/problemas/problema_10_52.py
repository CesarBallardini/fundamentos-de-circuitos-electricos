"""Problema 10.52 (Alexander y Sadiku, 3.ª ed., sección 10.5): transformaciones de fuentes y división de corriente.

Figura 10.96: fuente de 60∠0° V con 2 + j4 Ω en serie hasta el nodo A; de A a tierra 6 Ω; de A a B −j2 Ω; de B a
tierra 4 − j3 Ω (corriente Ix), y una fuente de 5∠90° A que entra en B.

La fuente de 60 V con 2 + j4 Ω pasa a fuente de corriente; con los 6 Ω vuelve a fuente de tensión, de
impedancia Zeq = (2 + j4) ∥ 6; se le suma −j2 Ω y se la pasa otra vez a fuente de corriente, en paralelo con la
de 5∠90° A; la división de corriente con 4 − j3 Ω da Ix.
"""

import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Zeq = par(2 + 4j, 6)
    Veq = 60 / (2 + 4j) * Zeq
    Za = Zeq - 2j
    I_total = Veq / Za + 5j  # las dos fuentes de corriente en paralelo
    Ix = I_total * par(Za, 4 - 3j) / (4 - 3j)
    return {
        'Ix [A]': Ix,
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
