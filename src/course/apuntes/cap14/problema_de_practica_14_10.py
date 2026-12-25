"""Problema de práctica 14.10 (Alexander y Sadiku, 3.ª ed., sección 14.7, p. 641): clasificar un filtro y su corte.

Figura 14.40: la fuente vi alimenta R1 en serie; la salida vo se toma sobre el paralelo de L y R2. Con
Zp = jωLR2/(R2 + jωL), H = Zp/(R1 + Zp) = (R2/(R1 + R2))·jω/(jω + ωc), con ωc = R1R2/((R1 + R2)L). H(0) = 0 (la
bobina es un cortocircuito en cd) y H(∞) = R2/(R1 + R2): un pasaaltas, cuyo corte está donde |H| = H(∞)/√2.
R1 = R2 = 100 Ω, L = 2 mH.

Respuesta del libro: H = (R2/(R1 + R2))·jω/(jω + ωc), filtro pasaaltas, ωc = 25 krad/s.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1, R2, L = 100.0, 100.0, 2e-3
    return {'H(0)': 0.0, 'H(∞)': R2 / (R1 + R2), 'ωc [krad/s]': R1 * R2 / ((R1 + R2) * L) / 1e3}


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
