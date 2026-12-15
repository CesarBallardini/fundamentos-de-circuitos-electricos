"""Problema 17.41 (Alexander y Sadiku, 3.ª ed., sección 17.4): ∣sen t∣ en un pasabajas de 2 H y 0.1 F ∥ 10 Ω.

vent = ∣sen t∣ (pico 1 V) es la rectificada de onda completa de la tabla 17.3 con A = 1 y T = π (ω0 = 2):
a0 = 2/π y an = −4/(π(4n² − 1)). Alimenta 2 H en serie con 0.1 F ∥ 10 Ω; vo está sobre el paralelo.
H = Zp/(j2ω + Zp) con Zp = 10/(1 + jω): H(s) = 5/(s² + s + 5), que deja pasar la cd entera.
"""

import sys

import numpy as np

T = np.pi  # período [s]
W0 = 2 * np.pi / T  # frecuencia fundamental [rad/s]
A0 = 2 / np.pi  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return -4 / (np.pi * (4 * n**2 - 1))


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 0 * n


def cn(n):
    """Coeficiente complejo cn = (an − j·bn)/2 (n ≥ 1)."""
    return (an(n) - 1j * bn(n)) / 2


def h(s):
    """vo/vent: 2 H en serie con 0.1 F ∥ 10 Ω."""
    return 5 / (s**2 + s + 5)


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
        'vent(t) [V]': r'$\dfrac{2}{\pi} - \dfrac{4}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos 2nt}{4n^2 -'
        r' 1}$',
        'vo(t) [V]': r'$\dfrac{2}{\pi} - \dfrac{40}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(2nt - '
        r'\theta_n)}{(4n^2 - 1)\sqrt{(10 - 8n^2)^2 + 16n^2}}$, $\theta_n = \tan^{-1}\dfrac{4n}{10'
        r' - 8n^2}$ (segundo cuadrante si $n \geq 2$)',
        'vo cd [V]': CD_SALIDA,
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
