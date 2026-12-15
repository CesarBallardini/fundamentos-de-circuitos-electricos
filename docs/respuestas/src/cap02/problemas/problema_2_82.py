"""Problema 2.82 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): resistencias entre pares de terminales.

Figura 2.141: un arreglo con terminales 1 a 4: 20 Ω del 4 a A y del 3 a B; 10 Ω de A a B; 40 Ω de B al
terminal 2; 10 Ω de A al terminal 2; 80 Ω del 1 a A. El rectángulo del dibujo es el contorno del encapsulado, no un
conductor. Entre dos terminales, los libres no conducen: serie-paralelo.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r_A2 = par(10.0, 10.0 + 40.0)  # de A al terminal 2
    r_AB = par(10.0, 10.0 + 40.0)  # de A a B
    return {'a) R12 [Ω]': 80.0 + r_A2, 'b) R13 [Ω]': 80.0 + r_AB + 20.0, 'c) R14 [Ω]': 80.0 + 20.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
