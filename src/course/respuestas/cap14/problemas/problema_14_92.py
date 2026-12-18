"""Problema 14.92 (Alexander y Sadiku, 3.ª ed., sección 14.10): máximo y media potencia de la red del problema 14.46.

La red del problema 14.46: H = Vo/I = s/(2s² + 4s + 2) = 0.5s/(s + 1)². |H| = 0.5ω/(1 + ω²) tiene su máximo,
0.25, en ω = 1 rad/s, y vale 0.25/√2 en ω = √2 ∓ 1. Aquí se buscan como raíces de polinomios en x = ω²: la
derivada de |H|² y |H|² − (máximo)²/2.
"""

import math
import sys

import numpy as np

NUM = np.array([1.0, 0.0])
DEN = np.array([2.0, 4.0, 2.0])


def escalado(p, w):
    """Los coeficientes de p(w·u) en potencias de u: el de s^k se multiplica por w^k."""
    return np.asarray(p, dtype=float) * w ** np.arange(len(p) - 1, -1, -1)


def modulo2(p):
    """|p(jω)|² como polinomio en x = ω²: p(s)·p(−s), con s² = −x."""
    q = np.polymul(p, p * (-1.0) ** np.arange(len(p) - 1, -1, -1))
    pares = q[::-1][::2]  # coeficientes de s⁰, s², s⁴…
    return (pares * (-1.0) ** np.arange(len(pares)))[::-1]


def positivas(raices):
    """Las raíces reales y positivas, ordenadas."""
    reales = raices[(abs(raices.imag) < 1e-9 * abs(raices)) & (raices.real > 0)].real
    return np.sort(reales)


def maximos(num, den):
    """Pulsaciones de los máximos locales de |H|: donde la derivada de |N|²/|D|² en x = ω² pasa de + a −."""
    w = abs(den[-1] / den[0]) ** (1 / (len(den) - 1))  # escala que deja los coeficientes cerca de 1
    n2, d2 = modulo2(escalado(num, w)), modulo2(escalado(den, w))
    derivada = np.polysub(np.polymul(np.polyder(n2), d2), np.polymul(n2, np.polyder(d2)))
    x = [t for t in positivas(np.roots(derivada)) if np.polyval(derivada, t * (1 - 1e-6)) > 0]
    return [w * math.sqrt(t) for t in x if np.polyval(derivada, t * (1 + 1e-6)) < 0]


def cruces(num, den, nivel):
    """Pulsaciones donde |H| = nivel: raíces positivas de |N|² − nivel²·|D|² en x = ω²."""
    w = abs(den[-1] / den[0]) ** (1 / (len(den) - 1))
    n2, d2 = modulo2(escalado(num, w)), modulo2(escalado(den, w))
    return [w * math.sqrt(t) for t in positivas(np.roots(np.polysub(n2, nivel**2 * d2)))]


def h(omega):
    """H(jω) = N(jω)/D(jω)."""
    return complex(np.polyval(NUM, 1j * omega) / np.polyval(DEN, 1j * omega))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    (omega_max,) = maximos(NUM, DEN)
    maximo = abs(h(omega_max))
    omega1, omega2 = cruces(NUM, DEN, maximo / math.sqrt(2))
    return {'ω del máximo [rad/s]': omega_max, '|H| máximo [Ω]': maximo, 'ω1 [rad/s]': omega1, 'ω2 [rad/s]': omega2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
