"""Problema 17.51 (Alexander y Sadiku, 3.ª ed., sección 17.6): f = t² en 0 < t < T, serie exponencial (T = 2).

∫t²e^(−jωt)dt = e^(−jωt)(jt²/ω + 2t/ω² − 2j/ω³); entre 0 y T, con e^(−jωT) = 1 para ω = nω0, quedan
jT²/ω + 2T/ω², y cn = T²(1/(2π²n²) + j/(2πn)); c0 = T²/3. Con T = 2: cn = 2/(π²n²) + j2/(πn) y c0 = 4/3.
"""

import sys

import numpy as np

T = 2  # período [s]
C0 = 4 / 3  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return 2 / (np.pi * n) ** 2 + 2j / (np.pi * n)


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'cn (T general)': r'$T^2\left(\dfrac{1}{2\pi^2n^2} + \dfrac{j}{2\pi n}\right)$, $c_0 = \dfrac{T^2}{3}$',
        'cn (T = 2)': r'$\dfrac{2}{\pi^2n^2} + j\dfrac{2}{\pi n}$, $c_0 = \dfrac43$',
        'c0': limpio(C0)[0],
        'c1…c3': limpio(cn(np.arange(1, 4))),
        'f(t) (T = 2)': r'$\dfrac43 + \displaystyle\sum_{n \neq 0}\left(\dfrac{2}{\pi^2n^2} + j\dfrac{2}{\pi n}'
        r'\right)e^{jn\pi t}$',
    }


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
