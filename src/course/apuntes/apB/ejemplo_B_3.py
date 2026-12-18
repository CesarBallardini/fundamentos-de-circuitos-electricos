"""Ejemplo B.3 (Alexander y Sadiku, 3.ª ed., sección B.2, pp. A-12 y A-13): operaciones con A = 2 + j5 y B = 4 − j6.

a) A*(A + B), con el conjugado A* = 2 − j5 y A + B = 6 − j: el producto es (2 − j5)(6 − j).
b) (A + B)/(A − B), con A − B = −2 + j11: el cociente se racionaliza multiplicando por el conjugado del
denominador, −2 − j11, y dividiendo por (−2)² + 11² = 125.

Respuesta del libro: a) 7 − j32, b) −0.184 − j0.512.
"""

import sys


def resolver():
    """Parte real e imaginaria de cada resultado, con la unidad en la clave."""
    A = 2 + 5j
    B = 4 - 6j
    a = A.conjugate() * (A + B)
    b = (A + B) / (A - B)
    return {
        'a) parte real': a.real,
        'a) parte imaginaria': a.imag,
        'b) parte real': b.real,
        'b) parte imaginaria': b.imag,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
