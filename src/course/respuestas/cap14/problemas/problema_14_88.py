"""Problema 14.88 (Alexander y Sadiku, 3.ª ed., sección 14.10): pasabanda de cuarto orden.

1∠0° V; 1 Ω y 2 H en serie hasta a; 1 F y 1 H de a a tierra; 2 F de a a b y 1 Ω de b a tierra (Vo). Nodal en s:
en b, Vb = 2s(Va − Vb), así que Va = Vb(1 + 2s)/(2s); en a, con Z1 = 1 + 2s,
Vi = Va + Z1[Va(s + 1/s) + Vb]. Multiplicando por 2s², Vi·2s² = Vb[s(1 + 2s) + (1 + 2s)((1 + 2s)(s² + 1) + 2s²)],
y H = 2s²/(4s⁴ + 8s³ + 9s² + 5s + 1). El denominador es 4(s + 0.5)²(s² + s + 1): un polo doble en 0.5 rad/s y un
par complejo con ωn = 1 y ζ = 0.5. El máximo de |H| está donde se anula la derivada de |H|² respecto de ω².
"""

import math
import sys

import numpy as np

Z1 = np.array([2.0, 1.0])  # 1 + 2s
NUM = np.array([2.0, 0.0, 0.0])
# Vi·2s² = Vb·[s(1 + 2s) + (1 + 2s)((1 + 2s)(s² + 1) + 2s²)]
INTERIOR = np.polyadd(np.polymul(Z1, [1.0, 0.0, 1.0]), [2.0, 0.0, 0.0])  # (1 + 2s)(s² + 1) + 2s²
DEN = np.polyadd(np.polymul(Z1, [1.0, 0.0]), np.polymul(Z1, INTERIOR))
# Forma estándar: DEN = 4(s + 0.5)²(s² + s + 1), es decir K = 2/(4·0.5²·1), N = 2, un polo doble en 0.5 rad/s y un
# polo cuadrático con ωn = 1 rad/s y ζ = 0.5.
K = NUM[0] / (DEN[0] * 0.5**2 * 1**2)
N = 2
SIMPLES = [(0.5, -2)]
CUADRATICOS = [(1.0, 0.5, -1)]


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


def forma_estandar(variable=r'j\omega'):
    """La forma estándar en KaTeX, como la página de respuestas."""
    arriba, abajo = [], []

    def poner(texto, n):
        (arriba if n > 0 else abajo).append(texto if abs(n) == 1 else f'{texto}^{{{abs(n)}}}')

    if N:
        poner(variable if abs(N) == 1 else f'({variable})', N)
    for z, n in SIMPLES:
        poner(f'(1 + {variable})' if z == 1 else f'(1 + {variable}/{numero(z)})', n)
    for wn, zeta, n in CUADRATICOS:
        lineal = numero(2 * zeta / wn)
        lineal = '' if lineal == '1' else lineal
        cuadrado = variable if numero(wn) == '1' else f'{variable}/{numero(wn)}'
        poner(rf'\left[1 + j{lineal}\omega + ({cuadrado})^{{2}}\right]', n)
    k = '' if abs(K - 1) < 1e-12 and (arriba or abajo) else numero(K)
    numerador = k + ''.join(arriba) if arriba else k or '1'
    return rf'$\frac{{{numerador}}}{{{"".join(abajo)}}}$' if abajo else f'${numerador}$'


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
    picos = maximos(NUM, DEN)
    return {
        'H(s)': fraccion(NUM, DEN),
        'H(0)': NUM[-1] / DEN[-1],
        'H(∞)': 0.0,  # el numerador tiene menor grado
        'ω de los máximos [rad/s]': picos,
        '|H| en los máximos [dB]': [20 * math.log10(abs(h(w))) for w in picos],
        'forma estándar': forma_estandar(),
        'esquinas [rad/s]': sorted([z for z, _ in SIMPLES] + [wn for wn, _, _ in CUADRATICOS]),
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
