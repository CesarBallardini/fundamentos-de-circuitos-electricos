"""Problema 14.91 (Alexander y Sadiku, 3.ª ed., sección 14.10): respuesta del circuito tanque.

El tanque del problema 14.39 (40 mH en serie con 50 Ω, en paralelo con 1 µF) alimentado con Io: la tensión del
capacitor por unidad de Io es Z = (R + sL)/(1 + s²LC + sRC). La fase se anula en ω0² = 1/(LC) − (R/L)²
(problema 14.39); el máximo de |Z| está donde se anula la derivada de |Z|² respecto de ω². Con Q ≈ 4 las dos
«resonancias» no coinciden.
"""

import math
import sys

import numpy as np

R, L, C = 50.0, 0.04, 1e-6
NUM = np.array([L, R])
DEN = np.array([L * C, R * C, 1.0])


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


def h(omega):
    """H(jω) = N(jω)/D(jω)."""
    return complex(np.polyval(NUM, 1j * omega) / np.polyval(DEN, 1j * omega))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    (omega_max,) = maximos(NUM, DEN)
    return {
        'V/Io(s) [Ω]': fraccion(NUM, DEN),
        'ω de fase nula [rad/s]': math.sqrt(1 / (L * C) - (R / L) ** 2),
        'ω del máximo de |V| [rad/s]': omega_max,
        'f del máximo [Hz]': omega_max / (2 * math.pi),
        '|V/Io| máximo [Ω]': abs(h(omega_max)),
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
