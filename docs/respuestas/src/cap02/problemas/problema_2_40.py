"""Problema 2.40 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): escalera alimentada por 10 V.

Figura 2.104: una fuente de 10 V y una escalera: 3 Ω serie, 4 Ω paralelo, 2 Ω serie, 6 Ω paralelo, y al final
1 Ω y 2 Ω en serie. Se reduce desde el extremo; I = 10/Req.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 1.0 + 2.0  # el extremo
    for r_serie, r_paralelo in ((2.0, 6.0), (3.0, 4.0)):
        R = r_serie + par(r_paralelo, R)
    return {'Req [Ω]': R, 'I [A]': 10.0 / R}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
