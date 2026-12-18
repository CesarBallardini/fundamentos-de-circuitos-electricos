"""Problema 14.80 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalamiento y Thevenin con una fuente dependiente.

0.5 F de a a b (Ix hacia abajo); 1 H de a a c; 2 Ω y una fuente 0.5Ix hacia c, de c a b. a) Km = 200 y
Kf = 10⁴: R' = 400 Ω, L' = 20 mH y C' = 0.25 µF; la fuente 0.5Ix no cambia. b) ZTh del circuito escalado en
ω = 10⁴ rad/s, con una fuente de prueba de 1 A en a: Ix = sC·Va e IL = 1 − Ix; en c, Vc = R(IL + 0.5Ix), y
Va = sL·IL + Vc, de donde ZTh = Va = (sL + R)/(1 + s²LC + 0.5sRC).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Km, Kf = 200, 1e4
    R, L, C = 2 * Km, 1 * Km / Kf, 0.5 / (Km * Kf)
    s = 1j * 1e4
    return {
        "a) R' [Ω]": R,
        "a) L' [H]": L,
        "a) C' [F]": C,
        'b) ZTh [Ω]': (s * L + R) / (1 + s**2 * L * C + 0.5 * s * R * C),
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
