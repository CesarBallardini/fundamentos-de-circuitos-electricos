"""Problema 6.53 (Alexander y Sadiku, 3.ª ed., sección 6.5): inductancia equivalente de la figura 6.75.

Figura 6.75 (en mH), nodos a, N1 a N5 y b: a–N1 6; N1–N2 8; N2–N3 12; N1–N3 5; N3–N5 4; N3–N4 6; N1–N4 8;
N4–N5 8; N4–b 10. N1–N3 = 5 ∥ (8 + 12) = 4; N3–N4 = 6 ∥ (4 + 8) = 4; N1–N4 = 8 ∥ (4 + 4) = 4; en serie con 6 y 10.
"""

import sys


def paralelo(*inductancias):
    """Inductancia equivalente de inductores en paralelo."""
    return 1.0 / sum(1.0 / x for x in inductancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    n1n3 = paralelo(5.0, 8.0 + 12.0)  # mH
    n3n4 = paralelo(6.0, 4.0 + 8.0)
    return {'Leq [mH]': 6.0 + paralelo(8.0, n1n3 + n3n4) + 10.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
