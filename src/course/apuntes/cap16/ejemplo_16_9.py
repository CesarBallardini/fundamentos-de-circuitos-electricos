"""Ejemplo 16.9 (Alexander y Sadiku, 3.ª ed., sección 16.4, p. 729): una función de transferencia y tres respuestas.

La fuente Vi llega por 1 Ω al nodo a, con 1 Ω a tierra; de a, un inductor de 1 H lleva a la carga de 1 Ω, con Vo.
Por el método de la escalera, con Vo = 1 V: la carga y el inductor llevan 1 A, Va = s + 1, el resistor del nodo
a lleva s + 1, el de entrada s + 2, y Vi = Va + (s + 2) = 2s + 3; H = 1/(2s + 3). Las tres respuestas:
h(t) = L⁻¹{H}; al escalón, L⁻¹{H/s}; a 8cos 2t, L⁻¹{H·8s/(s² + 4)}.

Respuesta del libro: H(s) = 1/(2s + 3); h(t) = 0.5e^(−1.5t)u(t); al escalón, vo(t) = (1/3)(1 − e^(−1.5t))u(t) V;
a 8cos 2t, vo(t) = (24/25)(−e^(−1.5t) + cos 2t + (4/3) sen 2t)u(t) V.
"""

import cmath
import math
import sys

import numpy as np
from scipy.signal import residue


def inversa(num, den, t):
    """Valor en t > 0 de la inversa de N(s)/D(s), por fracciones parciales (sin los impulsos de la parte entera).

    residue da los residuos r y los polos p; un polo repetido aparece seguido, con r/(s − p)^m para m = 1, 2, …,
    que en el tiempo es r·t^(m − 1)/(m − 1)!·e^(pt). Los pares complejos dan dos términos conjugados.
    """
    r, p, _ = residue(num, den)
    total = 0j
    m = 1
    for k in range(len(p)):
        m = m + 1 if k > 0 and abs(p[k] - p[k - 1]) < 1e-6 * max(1.0, abs(p[k])) else 1
        total += r[k] * t ** (m - 1) / math.factorial(m - 1) * cmath.exp(p[k] * t)
    return float(total.real)


def poli_texto(c):
    """Texto de un polinomio (coeficientes en potencias decrecientes de s): [2, 12, 1] da «2s^2 + 12s + 1»."""
    grado = len(c) - 1
    texto = ''
    for k, x in enumerate(c):
        x = round(float(x), 9) + 0.0
        if x == 0:
            continue
        p = grado - k
        modulo = f'{abs(x):g}'
        cuerpo = modulo if p == 0 else ('' if modulo == '1' else modulo) + ('s' if p == 1 else f's^{p}')
        if not texto:
            texto = '-' + cuerpo if x < 0 else cuerpo
        else:
            texto += (' - ' if x < 0 else ' + ') + cuerpo
    return texto or '0'


def cociente_texto(num, den):
    """«N/D», con paréntesis en los polinomios de más de un término."""
    partes = [poli_texto(c) for c in (num, den)]
    return '/'.join(f'({t})' if ' ' in t else t for t in partes)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    va = [1.0, 1.0]  # Vo = 1 V: la carga y el inductor llevan 1 A, Va = s + 1
    i_entrada = np.polyadd(va, [1.0])  # (s + 1) por el resistor de a, más 1 A: s + 2
    vi = np.polyadd(va, i_entrada)  # Vi = Va + 1 Ω·(s + 2) = 2s + 3
    num, den = [1.0], vi  # H = Vo/Vi
    return {
        'H(s)': cociente_texto(num, den),
        'impulso: vo(1 s) [V]': inversa(num, den, 1.0),
        'escalón: vo(1 s) [V]': inversa(num, np.polymul(den, [1.0, 0.0]), 1.0),
        'coseno: vo(1 s) [V]': inversa(np.polymul(num, [8.0, 0.0]), np.polymul(den, [1.0, 0.0, 4.0]), 1.0),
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
