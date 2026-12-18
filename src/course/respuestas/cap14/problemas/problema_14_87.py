"""Problema 14.87 (Alexander y Sadiku, 3.ª ed., sección 14.10): escalera CR de tres secciones.

Tres secciones con 1 F en serie y 1 Ω a tierra; la salida es el último resistor. Se recorre la escalera desde la
salida con Vo = 1: la corriente de cada resistor es su tensión, y cada capacitor suma I/s a la tensión. Para no
manejar fracciones, en cada capacitor se multiplica todo por s (V ← sV + I, I ← sI), así que al final la entrada
es Vi(s) y la salida, s³. H = s³/(s³ + 6s² + 5s + 1): H(0) = 0 y H(∞) = 1, un pasaaltas, con ω0 donde
|H| = 1/√2.
"""

import math
import sys

import numpy as np


def numero(x):
    r"""Número con 4 cifras significativas, en KaTeX (1.5e+08 se escribe 1.5\times 10^{8})."""
    if abs(x) < 1e-12:
        return '0'
    mantisa, _, exponente = f'{x:.4g}'.partition('e')
    return rf'{mantisa}\times 10^{{{int(exponente)}}}' if exponente else mantisa


def polinomio(c):
    """El polinomio en s de coeficientes c (del de mayor grado al independiente), en KaTeX."""
    partes = []
    for i, x in enumerate(c):
        k = len(c) - 1 - i  # grado del término
        if x == 0:
            continue
        potencia = '' if k == 0 else 's' if k == 1 else f's^{{{k}}}'
        modulo = '' if abs(x) == 1 and k > 0 else numero(abs(x))
        separador = ' ' if modulo.endswith('}') and potencia else ''
        signo = ('-' if x < 0 else '') if not partes else ('- ' if x < 0 else '+ ')
        partes.append(f'{signo}{modulo}{separador}{potencia}')
    return ' '.join(partes) if partes else '0'


def fraccion(num, den):
    """num/den en KaTeX, con el denominador mónico y los coeficientes redondeados a 12 cifras."""
    num, den = ([float(f'{x / den[0]:.12g}') for x in p] for p in (num, den))
    signo = '-' if all(x <= 0 for x in num) else ''
    if signo:
        num = [-x for x in num]
    return rf'${signo}\frac{{{polinomio(num)}}}{{{polinomio(den)}}}$'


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


def cruces(num, den, nivel):
    """Pulsaciones donde |H| = nivel: raíces positivas de |N|² − nivel²·|D|² en x = ω²."""
    w = abs(den[-1] / den[0]) ** (1 / (len(den) - 1))
    n2, d2 = modulo2(escalado(num, w)), modulo2(escalado(den, w))
    return [w * math.sqrt(t) for t in positivas(np.roots(np.polysub(n2, nivel**2 * d2)))]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v, i = np.array([1.0]), np.array([1.0])  # en la salida: Vo = 1 y la corriente del último resistor
    for seccion in range(3):
        v = np.polyadd(np.polymul(v, [1.0, 0.0]), i)  # el capacitor, multiplicando por s
        i = np.polymul(i, [1.0, 0.0])
        if seccion < 2:
            i = np.polyadd(i, v)  # más la corriente del resistor de 1 Ω
    num, den = np.polymul([1.0], [1.0, 0.0, 0.0, 0.0]), v  # s³ / Vi(s)
    (omega0,) = cruces(num, den, 1 / math.sqrt(2))
    return {
        'H(s)': fraccion(num, den),
        'H(0)': num[-1] / den[-1],
        'H(∞)': num[0] / den[0],
        'tipo': 'pasaaltas',
        'ω0 [rad/s]': omega0,
        'f0 [Hz]': omega0 / (2 * math.pi),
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
