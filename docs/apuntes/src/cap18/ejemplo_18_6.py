"""Ejemplo 18.6 (Alexander y Sadiku, 3.ª ed., sección 18.3, pp. 828–829): inversas por fracciones parciales.

a) F(ω) = (10jω + 4)/((jω)² + 6jω + 8). Con s en lugar de jω, F(s) = (10s + 4)/((s + 4)(s + 2)) =
A/(s + 4) + B/(s + 2); cada residuo es el numerador sobre la derivada del denominador en el polo, y con la tabla
18.2, f(t) = (A e^(−4t) + B e^(−2t))u(t).
b) G(ω) = (ω² + 21)/(ω² + 9) = 1 + 12/(ω² + 9); como e^(−a|t|) ⇔ 2a/(a² + ω²) con a = 3, el segundo término es
(12/6)·6/(9 + ω²) y g(t) = δ(t) + 2e^(−3|t|).

Respuesta del libro: a) f(t) = (18e^(−4t) − 8e^(−2t))u(t); b) g(t) = δ(t) + 2e^(−3|t|).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    num, den = [10.0, 4.0], [1.0, 6.0, 8.0]  # a) F(s) = (10s + 4)/(s² + 6s + 8)
    polos = np.sort(np.roots(den).real)  # −4 y −2
    A, B = np.polyval(num, polos) / np.polyval(np.polyder(den), polos)
    resto = 21.0 - 9.0  # b) (ω² + 21)/(ω² + 9) = 1 + 12/(ω² + 9)
    a = 3.0  # 1/s: 2a/(a² + ω²) con a² = 9
    amplitud = resto / (2 * a)
    return {
        'a) A (polo en s = −4)': A,
        'a) B (polo en s = −2)': B,
        'a) f(t)': f'({A:.6g}e^(−4t) − {-B:.6g}e^(−2t)) u(t)',
        'b) amplitud de e^(−3|t|)': amplitud,
        'b) g(t)': f'δ(t) + {amplitud:.6g}e^(−3|t|)',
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
