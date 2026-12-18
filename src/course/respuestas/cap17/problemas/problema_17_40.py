"""Problema 17.40 (Alexander y Sadiku, 3.ª ed., sección 17.4): rampa de 2 a 0 en un RC con una fuente controlada 2vx.

vs cae de 2 a 0 en 0 < t < 1 y vale 0 en 1 < t < 2 (T = 2 s, ω0 = π): a0 = 1/2,
an = 2(1 − (−1)^n)/(n²π²), bn = 2/(nπ). El circuito: 1 Ω en serie, 0.25 F a tierra en el nodo x, y la fuente
controlada 2vx en serie, de modo que vo = vx + 2vx = 3vx cae sobre 3 Ω. LCK en x: vs − vx = 0.25s·vx + vo/3, así
que H(s) = 12/(s + 8) y H(0) = 1.5.
"""

import sys

import numpy as np

T = 2  # período [s]
W0 = 2 * np.pi / T  # frecuencia fundamental [rad/s]
A0 = 0.5  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 2 * (1 - (-1) ** n) / (n * np.pi) ** 2


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 2 / (n * np.pi)


def cn(n):
    """Coeficiente complejo cn = (an − j·bn)/2 (n ≥ 1)."""
    return (an(n) - 1j * bn(n)) / 2


def h(s):
    """vo/vs: vx = vs·4/(s + 8) y vo = 3vx (la fuente dependiente suma 2vx a vx)."""
    return 12 / (s + 8)


def salida(n):
    """Coeficientes complejos de la salida: cn(salida) = H(jnω0)·cn(entrada)."""
    return h(1j * n * W0) * cn(n)


CD_SALIDA = 0.0 if C0 == 0 else float(np.real(C0 * h(0)))  # cd de la salida, H(0)·c0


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
        'vs(t) [V]': r'$\dfrac12 + \displaystyle\sum_{n=1}^{\infty}\left[\dfrac{2(1 - (-1)^n)}{n^2\pi^2}\cos n'
        r'\pi t + \dfrac{2}{n\pi}\,\text{sen}\,n\pi t\right]$',
        'vo(t) [V]': r'$0.75 + \displaystyle\sum_{n=1}^{\infty}\dfrac{12}{\sqrt{64 + n^2\pi^2}}\left[a_n\cos(n'
        r'\pi t - \theta_n) + b_n\,\text{sen}(n\pi t - \theta_n)\right]$, $\theta_n = \tan^{-1}'
        r'\dfrac{n\pi}{8}$',
        'Vo1, Vo2, Vo3 [V]': limpio(2 * salida(np.arange(1, 4))),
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
