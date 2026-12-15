"""Problema 7.29 (Alexander y Sadiku, 3.ª ed., sección 7.4): exponenciales encendidas por escalones y un impulso.

a) x(t) = 10e^(−t)u(t − 1): cero hasta t = 1, donde salta a 10e^(−1); b) y(t) = 10e^(−(t − 1))u(t): cero hasta
t = 0, donde salta a 10e; c) z(t) = cos 4t·δ(t − 1) = cos(4)·δ(t − 1), por la propiedad f(t)δ(t − a) = f(a)δ(t − a).
Los valores de los saltos y del peso del impulso se calculan; las respuestas describen las gráficas.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    x1 = 10.0 * math.exp(-1.0)  # salto de x en t = 1
    y0 = 10.0 * math.exp(1.0)  # salto de y en t = 0
    peso = math.cos(4.0)  # peso del impulso de z en t = 1
    return {
        'a) x(t)': f'0 para t < 1; en t = 1 salta a $10e^{{-1}}$ = {x1:.4g} y decae como $10e^{{-t}}$',
        'b) y(t)': f'0 para t < 0; en t = 0 salta a $10e$ = {y0:.4g} y decae como $10e^{{-(t-1)}}$',
        'c) z(t)': rf'$\cos(4)\,\delta(t-1) = {peso:.4g}\,\delta(t-1)$: un impulso negativo en t = 1',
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
