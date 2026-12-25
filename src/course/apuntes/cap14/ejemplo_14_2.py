"""Ejemplo 14.2 (Alexander y Sadiku, 3.ª ed., sección 14.2, p. 617): ganancia de corriente, ceros y polos.

Figura 14.6: la fuente ii alimenta dos ramas en paralelo, 4 Ω en serie con 2 H y el capacitor de 0.5 F, por el
que circula io. Por división de corriente, con s = jω,
Io/Ii = (4 + 2s)/(4 + 2s + 1/(0.5s)) = 0.5s(4 + 2s)/(1 + 0.5s(4 + 2s)) = s(s + 2)/(s² + 2s + 1).
Los ceros son las raíces del numerador y los polos las del denominador; s² + 2s + 1 = (s + 1)² da un polo doble.
Los coeficientes van del de mayor grado al independiente. En ω = 1 rad/s (s = j), Io/Ii = (4 + j2)/4 = 1 + j0.5.

Respuesta del libro: Io/Ii = s(s + 2)/(s² + 2s + 1); ceros en 0 y −2; polo doble en −1.
"""

import cmath
import math
import sys

import numpy as np


def raices(a, b, c):
    """Raíces reales de as² + bs + c (con el discriminante ≥ 0): primero la de +√, después la de −√."""
    raiz = math.sqrt(b * b - 4 * a * c)
    return [(-b + raiz) / (2 * a), (-b - raiz) / (2 * a)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    rama = [2.0, 4.0]  # 4 + 2s
    admitancia_c = [0.5, 0.0]  # 0.5s: Io/Ii = Zrama/(Zrama + 1/0.5s), multiplicando arriba y abajo por 0.5s
    num = np.polymul(rama, admitancia_c)
    den = np.polyadd(num, [1.0])
    ganancia = np.polyval(num, 1j) / np.polyval(den, 1j)  # en s = jω con ω = 1 rad/s
    return {
        'numerador': [float(x) for x in num],
        'denominador': [float(x) for x in den],
        'ceros': raices(*num),
        'polos': raices(*den),
        '|Io/Ii| en 1 rad/s': abs(ganancia),
        'fase de Io/Ii en 1 rad/s [°]': math.degrees(cmath.phase(ganancia)),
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
