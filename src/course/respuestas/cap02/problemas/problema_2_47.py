"""Problema 2.47 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): un rombo con un conductor.

Figura 2.111: un rombo de nodos c, d, f y e con 5 Ω (c–d), 20 Ω (d–f), 3 Ω (e–f) y 6 Ω (c–e); 10 Ω de d al
terminal a y 8 Ω de e al terminal b. Un conductor une c con f: 5 ∥ 20 queda entre d y c–f, y 6 ∥ 3 entre c–f y e.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Rab [Ω]': 10.0 + par(5.0, 20.0) + par(6.0, 3.0) + 8.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
