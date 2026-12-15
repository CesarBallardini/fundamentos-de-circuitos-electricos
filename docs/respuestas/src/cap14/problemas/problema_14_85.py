"""Problema 14.85 (Alexander y Sadiku, 3.ª ed., sección 14.10): transimpedancia de un pasaaltas de segundo orden.

La fuente Is entra al nodo a; de a salen 200 Ω a tierra y 10 nF hasta b; de b, 30 mH y 100 Ω a tierra (la salida).
Con Zb = sL ∥ R2, la corriente se divide entre R1 y la rama C + Zb: H = Vo/Is = R1·Zb/(R1 + 1/sC + Zb), y
multiplicando por sC(sL + R2), H = s²R1R2LC/(s²LC(R1 + R2) + s(R1R2C + L) + R2). Los dos polos son reales (las
esquinas); K = coeficiente de s² del numerador / término independiente del denominador. H(0) = 0 y
H(∞) = R1R2/(R1 + R2); ωc es donde |H| = H(∞)/√2.
"""

import math
import sys

import numpy as np

R1, R2, C, L = 200.0, 100.0, 10e-9, 30e-3
NUM = np.array([R1 * R2 * L * C, 0.0, 0.0])
DEN = np.array([L * C * (R1 + R2), R1 * R2 * C + L, R2])
# Forma estándar K·(jω)²/((1 + jω/p1)(1 + jω/p2)), con p1 y p2 las raíces (reales) de DEN cambiadas de signo.
K = NUM[0] / DEN[-1]
N = 2
SIMPLES = [(float(p), -1) for p in sorted(-np.roots(DEN).real)]
CUADRATICOS = []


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


def pendientes():
    """Pendiente de la asíntota de magnitud en cada tramo, en dB/década: ±20 por cada cero o polo simple."""
    cambios = {}
    for z, n in SIMPLES:
        cambios[z] = cambios.get(z, 0) + 20 * n
    for wn, _, n in CUADRATICOS:
        cambios[wn] = cambios.get(wn, 0) + 40 * n
    resultado = [20 * N]
    for w in sorted(cambios):
        resultado.append(resultado[-1] + cambios[w])
    return resultado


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
    alta = NUM[0] / DEN[0]  # H(∞)
    baja = 90 * N  # fase en ω → 0
    (omega_c,) = cruces(NUM, DEN, alta / math.sqrt(2))
    return {
        'H(s) [Ω]': fraccion(NUM, DEN),
        'forma estándar': forma_estandar(),
        'esquinas [rad/s]': [z for z, _ in SIMPLES],
        'pendientes de la asíntota [dB/década]': pendientes(),
        'H(∞) [Ω]': alta,
        'ωc (−3 dB) [rad/s]': omega_c,
        'fase en ω → 0 y en ω → ∞ [°]': [float(baja), float(baja + sum(90 * n for _, n in SIMPLES))],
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
