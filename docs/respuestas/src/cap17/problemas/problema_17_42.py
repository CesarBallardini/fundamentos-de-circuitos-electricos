"""Problema 17.42 (Alexander y Sadiku, 3.ª ed., sección 17.4): cuadrada de ±10 V en un integrador de 10 kΩ y 40 nF.

vs = ±10 V con T = 2 s: vs = (40/π)Σ sen(nπt)/n con n impar. Con el amplificador ideal, vo = −(1/RC)∫vs dt y
H = −1/(jωRC), RC = 0.4 ms: cada término (40/(nπ)) sen nπt da (40/(nπ))(2500/(nπ)) cos nπt. La salida es una
triangular de ±12.5 kV, cuyo pico es (10⁵/π²)Σ 1/n² (n impar) = (10⁵/π²)(π²/8). La cd de un integrador ideal
queda indeterminada; se toma nula.
"""

import sys

import numpy as np

T = 2  # período [s]
W0 = 2 * np.pi / T  # frecuencia fundamental [rad/s]
A0 = 0  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 0 * n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 40 / (n * np.pi) * np.mod(n, 2)


def cn(n):
    """Coeficiente complejo cn = (an − j·bn)/2 (n ≥ 1)."""
    return (an(n) - 1j * bn(n)) / 2


def h(s):
    """vo/vs del integrador: −1/(sRC)."""
    return -1 / (s * 10e3 * 40e-9)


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
        'vo(t) [V]': r'$\dfrac{10^5}{\pi^2}\displaystyle\sum_{n\ \text{impar}}\dfrac{\cos n\pi t}{n^2}$',
        'Vo1, Vo3, Vo5 [V]': limpio(2 * salida(np.array([1, 3, 5]))),
        'vo pico [V]': float(40 / (np.pi**2 * 10e3 * 40e-9) * np.pi**2 / 8),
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
