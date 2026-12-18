"""Problema 14.21 (Alexander y Sadiku, 3.ª ed., sección 14.4): diagrama de Bode con un cuadrático de raíces reales.

H(s) = s(s + 20)/((s + 1)(s² + 60s + 400)). El cuadrático tiene ωn = 20 y ζ = 60/(2·20) = 1.5 > 1, así que
son dos polos reales: s² + 60s + 400 = (s + 30 − √500)(s + 30 + √500), en 7.639 y 52.36 rad/s. Con
K = 20/(1·400) = 0.05: H = 0.05jω(1 + jω/20)/((1 + jω)(1 + jω/7.639)(1 + jω/52.36)).

En la forma estándar, cada polo simple (n = −1) resta 20 dB/década a la pendiente de la asíntota desde su esquina
y 90° a la fase, y cada cero los suma; un factor (jω)^N da 20N dB/década y 90N° desde el comienzo. Se dan las
esquinas, las pendientes, el valor exacto de |H| y de la fase en cada esquina y la fase en los extremos.
"""

import math
import sys

# Forma estándar K·(jω)^N·Π(1 + jω/z)^n·Π[1 + j2ζω/ωn + (jω/ωn)²]^n, con n < 0 para los polos.
K = 20 / (1 * 400)
N = 1
SIMPLES = [(1.0, -1), (30 - math.sqrt(500), -1), (20.0, 1), (30 + math.sqrt(500), -1)]  # (esquina z en rad/s, n)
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


def h(omega):
    """H(jω) en la forma estándar."""
    jw = 1j * omega
    valor = K * jw**N
    for z, n in SIMPLES:
        valor *= (1 + jw / z) ** n
    for wn, zeta, n in CUADRATICOS:
        valor *= (1 + 2j * zeta * omega / wn + (jw / wn) ** 2) ** n
    return valor


def fase(omega):
    """Fase de H(jω) en grados, continua desde ω → 0 (sin saltos de 360°)."""
    valor = 90 * N + (180 if K < 0 else 0)
    for z, n in SIMPLES:
        valor += n * math.degrees(math.atan(omega / z))
    for wn, zeta, n in CUADRATICOS:
        valor += n * math.degrees(math.atan2(2 * zeta * omega / wn, 1 - (omega / wn) ** 2))
    return valor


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


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    esquinas = sorted([z for z, _ in SIMPLES] + [wn for wn, _, _ in CUADRATICOS])
    baja = 90 * N + (180 if K < 0 else 0)  # fase en ω → 0
    alta = baja + sum(90 * n for _, n in SIMPLES) + sum(180 * n for _, _, n in CUADRATICOS)
    return {
        'forma estándar': forma_estandar(),
        'esquinas [rad/s]': esquinas,
        'pendientes de la asíntota [dB/década]': pendientes(),
        '|H| en las esquinas [dB]': [20 * math.log10(abs(h(w))) for w in esquinas],
        'fase en las esquinas [°]': [fase(w) for w in esquinas],
        'fase en ω → 0 y en ω → ∞ [°]': [float(baja), float(alta)],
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
