"""Problema de práctica 2.9 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 48): resistencia equivalente por reducción.

Figura 2.36, de los terminales hacia adentro: 2 Ω arriba y 1 Ω abajo hasta un resistor de 6 Ω vertical; después 3 Ω
arriba hasta un resistor de 4 Ω vertical; al final, 4 Ω arriba, 5 Ω a la derecha y 3 Ω abajo, los tres en serie.
Se reduce desde el extremo opuesto a los terminales.

Respuesta del libro: Req = 6 Ω.
"""

import sys


def paralelo(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1 / sum(1 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    r_fondo = paralelo(4 + 5 + 3, 4)  # el lazo del fondo en paralelo con el 4 Ω vertical
    r_medio = paralelo(3 + r_fondo, 6)
    return {'Req [Ω]': 2 + r_medio + 1}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
