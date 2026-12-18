"""Problema 14.104 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): filtro de doble sintonía.

40 Ω, 1.24 mH y 0.2 µF en serie; a la salida, 2 µF en paralelo con la rama de 4 Ω y 0.124 mH. Con
A = s²L1C1 + sR1C1 + 1 (la rama en serie por sC1), B = sL2 + R2 y E = s²C2L2 + sC2R2 + 1, la salida es
Zout = B/E y H = Zout/(Zs + Zout) = sC1·B/(A·E + sC1·B). Los máximos de |Vo| y la banda de media potencia (la
del máximo mayor) se obtienen de polinomios en x = ω².
"""

import math
import sys

import numpy as np

R1, L1, C1, C2, R2, L2 = 40.0, 1.24e-3, 0.2e-6, 2e-6, 4.0, 0.124e-3
NUM = np.polymul([C1, 0.0], [L2, R2])  # sC1·B
DEN = np.polyadd(np.polymul([L1 * C1, R1 * C1, 1.0], [C2 * L2, C2 * R2, 1.0]), NUM)  # A·E + sC1·B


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
    picos = maximos(NUM, DEN)
    modulos = [abs(h(w)) for w in picos]
    return {
        'Vo(s) [V]': fraccion(NUM, DEN),
        'ω de los máximos [rad/s]': picos,
        '|Vo| en los máximos [V]': modulos,
        'ω de media potencia [rad/s]': cruces(NUM, DEN, max(modulos) / math.sqrt(2)),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()
