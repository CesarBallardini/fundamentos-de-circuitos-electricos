"""Problema 2.68 (Alexander y Sadiku, 3.ª ed., sección 2.8): el error de un amperímetro.

Figura 2.128: una fuente de 4 V, un resistor de 16 Ω con la corriente I, y 40 Ω en paralelo con 60 Ω. Un
amperímetro de 1 Ω en serie agrega su resistencia; el error es relativo a la corriente sin medidor.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Rp = 1.0 / (1.0 / 40.0 + 1.0 / 60.0)
    i = 4.0 / (16.0 + Rp)
    i_med = 4.0 / (16.0 + 1.0 + Rp)
    return {'a) I [A]': i, "b) I' [A]": i_med, 'c) error [%]': abs(i - i_med) / i * 100}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
