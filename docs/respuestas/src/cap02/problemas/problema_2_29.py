"""Problema 2.29 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): escalera de resistores de 1 Ω.

Figura 2.93: escalera de resistores de 1 Ω: serie, paralelo, serie, paralelo, y al final un resistor serie
y uno paralelo, que suman 2 Ω. Se reduce desde el extremo: cada paso es R = Rserie + Rparalelo ∥ R.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 1.0 + 1.0  # el extremo: serie y paralelo finales
    for r_serie, r_paralelo in ((1.0, 1.0), (1.0, 1.0)):
        R = r_serie + par(r_paralelo, R)
    return {'Req [Ω]': R}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
