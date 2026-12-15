"""Problema 2.41 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): el resistor que da 50 Ω de entrada.

Figura 2.105: 30 Ω hasta A; de A a la referencia, 60 Ω en paralelo con la rama 10 Ω, R y tres resistores de
12 Ω en paralelo (4 Ω), en serie. Se pide R para que la resistencia de entrada sea 50 Ω:
30 + 60(R + 14)/(R + 74) = 50, es decir 60(R + 14) = 20(R + 74).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = (20.0 * 74.0 - 60.0 * 14.0) / (60.0 - 20.0)  # de 60(R + 14) = 20(R + 74)
    return {'R [Ω]': R}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
