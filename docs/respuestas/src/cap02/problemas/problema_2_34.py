"""Problema 2.34 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): resistencia vista por una fuente y su potencia.

Figura 2.98: la fuente de 12 V ve 20 Ω en serie con 40 Ω en paralelo con el resto: 8 Ω arriba y 12 Ω abajo
en serie con otro 40 Ω en paralelo con el lazo de 10 Ω, 20 Ω y 10 Ω. Se reduce desde el extremo; p = V²/Req.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Req = 20.0 + par(40.0, 8.0 + 12.0 + par(40.0, 10.0 + 20.0 + 10.0))
    return {'Req [Ω]': Req, 'p [W]': 12.0**2 / Req}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
