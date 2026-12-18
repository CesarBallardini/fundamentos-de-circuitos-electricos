"""Ejemplo 18.4 (Alexander y Sadiku, 3.ª ed., sección 18.3, pp. 826–827): transformadas de sgn(t), e^(−a|t|) y sen t/t.

a) sgn(t) = u(t) − u(−t) = 2u(t) − 1, o bien su derivada es 2δ(t): las tres formas dan 2/jω.
b) e^(−a|t|) = e^(−at)u(t) + e^(at)u(−t): 1/(a + jω) + 1/(a − jω) = 2a/(a² + ω²).
c) El pulso de ancho 2 da 2 sen ω/ω; por dualidad, sen t/t ⇔ π[u(ω + 1) − u(ω − 1)].

Las respuestas son expresiones y el programa las escribe como texto. Además comprueba b) integrando la definición
con quad en ω = 2 rad/s con a = 1 (la señal es par: F = 2 ∫ e^(−t) cos ωt dt de 0 a ∞), y c) con la inversa del
rectángulo, (1/2π) ∫ π e^(jωt) dω entre −1 y 1, en t = 2 s, que debe dar sen 2/2.

Respuesta del libro: a) 2/jω; b) 2a/(a² + ω²); c) π[u(ω + 1) − u(ω − 1)].
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    a, w = 1.0, 2.0  # b): 1/s y rad/s, datos supuestos de la comprobación
    Fb = 2 * quad(lambda t: np.exp(-a * t) * np.cos(w * t), 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0]
    t = 2.0  # c): s
    fc = quad(lambda v: np.pi * np.cos(v * t), -1, 1, epsabs=1e-12, epsrel=1e-10)[0] / (2 * np.pi)
    return {
        'a) transformada de sgn(t)': '2/(jω)',
        'b) transformada de e^(−a|t|)': '2a/(a² + ω²)',
        'c) transformada de sen t/t': 'π[u(ω + 1) − u(ω − 1)]',
        'b) F(2) con a = 1': Fb,
        'c) sen t/t en t = 2, por la inversa': fc,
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
