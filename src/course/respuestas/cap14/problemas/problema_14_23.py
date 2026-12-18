"""Problema 14.23 (Alexander y Sadiku, 3.ª ed., sección 14.4): H(ω) con un polo doble leída de un diagrama.

El diagrama sube 20 dB/década hasta 0 dB en 1 rad/s, queda plano hasta 10 rad/s y después baja 40 dB/década. La
pendiente inicial es un cero en el origen, y la recta pasa por 0 dB en ω = 1, así que K = 1; el quiebre a 0 en
1 rad/s es un polo y el de −40 dB/década en 10 rad/s, un polo doble (la asíntota no lo distingue de un par
complejo en 10 rad/s). La forma estándar se escribe como texto.
"""

import sys

# Forma estándar K·(jω)^N·Π(1 + jω/z)^n·Π[1 + j2ζω/ωn + (jω/ωn)²]^n, con n < 0 para los polos.
K = 10 ** (0 / 20)
N = 1
SIMPLES = [(1.0, -1), (10.0, -2)]  # (esquina z en rad/s, n)
CUADRATICOS = []  # (ωn en rad/s, ζ, n)


def numero(x):
    r"""Número con 4 cifras significativas, en KaTeX (1.5e+08 se escribe 1.5\times 10^{8})."""
    if abs(x) < 1e-12:
        return '0'
    mantisa, _, exponente = f'{x:.4g}'.partition('e')
    return rf'{mantisa}\times 10^{{{int(exponente)}}}' if exponente else mantisa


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


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'H(ω)': forma_estandar(r'j\omega')}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
