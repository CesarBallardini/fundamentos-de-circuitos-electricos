"""Problema 6.42 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente de un inductor con pulsos de tensión.

Inductor de 5 H con los pulsos de 10 V de la figura 6.67 (de 0 a 1 s, de 2 a 3 s y de 4 a 5 s; 0 V entre ellos y
después) e i(0) = −1 A. Durante cada pulso la corriente crece 10/5 = 2 A/s; entre pulsos queda constante. Se
integra por tramos y se escribe la corriente en cada quiebre.
"""

import sys

import numpy as np


def numero(x):
    """Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico."""
    return f'{x:.4g}'.replace('-', '−')


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 5.0  # H
    t = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0]  # s
    v = [10.0, 0.0, 10.0, 0.0, 10.0]  # V en cada tramo
    i = -1.0 + np.concatenate(([0.0], np.cumsum(np.array(v) / L * np.diff(t))))  # A en cada quiebre
    puntos = '; '.join(f'i({numero(tk)} s) = {numero(float(ik))} A' for tk, ik in zip(t, i, strict=True))
    final = numero(float(i[-1]))  # A, después del último pulso
    texto = f'rampas de {10 / L:g} A/s durante los pulsos y constante entre ellos: {puntos}; {final} A después'
    return {'i(t)': texto}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
