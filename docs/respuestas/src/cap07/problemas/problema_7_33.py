"""Problema 7.33 (Alexander y Sadiku, 3.ª ed., sección 7.4): corriente de un inductor con un impulso de tensión.

Un inductor de 10 mH, sin corriente inicial, recibe v = 20δ(t − 2) mV. i = (1/L)∫v dt, y la integral de un
impulso es un escalón: la corriente salta en t = 2 s a 20 mV·s/10 mH y permanece en ese valor.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    salto = 20e-3 / 10e-3  # A: peso del impulso [V·s] dividido por L [H]
    return {'i(t) [A]': f'${salto:.4g}u(t-2)$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
