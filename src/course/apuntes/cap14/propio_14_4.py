"""Ejemplo propio 14.4: el filtro de quinta armónica a otra frecuencia y a otra tensión (datos supuestos).

El filtro del ejemplo propio 14.3 (R = 5.5714 Ω, L = 150.93 mH, C = 3.0390 µF; 17.424 Mvar a 132 kV y 50 Hz,
sintonizado en h = 4.7 con Q = 40), escalado con (14.86): R' = Km·R, L' = (Km/Kf)·L, C' = C/(Km·Kf). a) A 60 Hz con
el mismo h: Kf = 1.2, Km = 1. b) A 13.2 kV con la misma potencia reactiva: Km = (13.2/132)² = 0.01, Kf = 1. c) Las
dos a la vez. Comprobación de cada circuito escalado: sintonía 1/(2π√(L'C')), Q = ωt·L'/R', |XL − XC| a la
fundamental y la potencia reactiva V²/|XL − XC|.

Resultado de los apuntes: a) 5.5714 Ω, 125.77 mH, 2.5325 µF, 282 Hz; b) 0.055714 Ω, 1.5093 mH, 303.90 µF, 235 Hz;
c) 0.055714 Ω, 1.2577 mH, 253.25 µF, 282 Hz; Q = 40, 1000, 10 y 10 Ω, 17.424 Mvar en los tres.
"""

import math
import sys

# Filtro de 132 kV y 50 Hz: Xf = 1000 Ω, sintonía en h = 4.7, Q = 40.
H_T, Q_F = 4.7, 40.0
X_C = 1000 / (1 - 1 / H_T**2)
X_L = X_C / H_T**2
W = 2 * math.pi * 50
R, L, C = H_T * X_L / Q_F, X_L / W, 1 / (W * X_C)

CASOS = {'a) 60 Hz': (1.2, 1.0, 132.0), 'b) 13.2 kV': (1.0, 0.01, 13.2), 'c) 13.2 kV y 60 Hz': (1.2, 0.01, 13.2)}


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    salida = {}
    for caso, (kf, km, v) in CASOS.items():
        r, ind, cap = km * R, km / kf * L, C / (km * kf)
        w1 = kf * W
        f_t = 1 / (2 * math.pi * math.sqrt(ind * cap))
        x_f = abs(w1 * ind - 1 / (w1 * cap))
        salida |= {
            f"{caso}: R' [Ω]": r,
            f"{caso}: L' [mH]": ind * 1e3,
            f"{caso}: C' [µF]": cap * 1e6,
            f'{caso}: ft [Hz]': f_t,
            f'{caso}: Q': 2 * math.pi * f_t * ind / r,
            f'{caso}: |XL − XC| a la fundamental [Ω]': x_f,
            f'{caso}: |Zf| a la fundamental [Ω]': abs(complex(r, w1 * ind - 1 / (w1 * cap))),
            f'{caso}: potencia reactiva [Mvar]': v**2 / x_f,
        }
    return salida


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
