"""Problema de práctica 14.13 (Alexander y Sadiku, 3.ª ed., sección 14.8, p. 648): un rechazabanda activo.

Figura 14.47: un pasabajas inversor (R en la entrada, R en paralelo con C1 en la realimentación) y un pasaaltas
inversor (R en serie con C2 en la entrada, R en la realimentación) se suman en un inversor (Ri en cada entrada, Rf
en la realimentación): H = (Rf/Ri)(1/(1 + jωRC1) + jωRC2/(1 + jωRC2)) (14.74). Con ω0 = 20 krad/s y Q = 10,
B = ω0/Q; ω1 y ω2 cumplen ω1ω2 = ω0² y ω2 − ω1 = B. El pasabajas fija la esquina inferior, C1 = 1/(Rω1), y el
pasaaltas la superior, C2 = 1/(Rω2); la ganancia de las dos bandas pasantes es K = Rf/Ri = 5 (14.76).
Comprobación: |H| en cd y en ω0 con los elementos hallados, y |H(ω0)| con los capacitores del libro.

Respuesta del libro: C1 = 4.762 nF, C2 = 5.263 nF, Rf = 50 kΩ (errata: los dos capacitores están intercambiados;
con los valores impresos el pasabajas corta en 21 krad/s, por encima del pasaaltas, y no hay banda rechazada).
"""

import math
import sys


def h(omega, r, c1, c2, k):
    """H = K(1/(1 + jωRC1) + jωRC2/(1 + jωRC2)), la suma de los dos inversores de la figura 14.47."""
    return k * (1 / (1 + 1j * omega * r * c1) + 1j * omega * r * c2 / (1 + 1j * omega * r * c2))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    omega0, Q, K, R, Ri = 20e3, 10.0, 5.0, 10e3, 10e3
    B = omega0 / Q
    omega1 = -B / 2 + math.sqrt(B * B / 4 + omega0**2)
    omega2 = omega1 + B
    C1 = 1 / (R * omega1)
    C2 = 1 / (R * omega2)
    return {
        'ω1 [krad/s]': omega1 / 1e3,
        'ω2 [krad/s]': omega2 / 1e3,
        'C1 [nF]': C1 * 1e9,
        'C2 [nF]': C2 * 1e9,
        'Rf [kΩ]': K * Ri / 1e3,
        '|H| en 1 Hz': abs(h(2 * math.pi, R, C1, C2, K)),
        '|H| en ω0': abs(h(omega0, R, C1, C2, K)),
        '|H| en ω0 con los capacitores del libro': abs(h(omega0, R, 4.762e-9, 5.263e-9, K)),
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
