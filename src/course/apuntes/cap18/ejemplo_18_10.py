"""Ejemplo 18.10 (Alexander y Sadiku, 3.ª ed., sección 18.5, pp. 834–835): la energía en una banda de frecuencias.

La tensión v(t) = e^(−2t)u(t) V está aplicada a 1 Ω. Con F(ω) = 1/(2 + jω), |F|² = 1/(4 + ω²) y, por (18.64) y
(18.65), W = (1/π) ∫ |F|² dω de 0 a ∞ y la energía en −10 < ω < 10 rad/s es la misma integral de 0 a 10.
El programa integra con quad; la fracción es (2/π) arctan 5.

Respuesta del libro: W = 0.25 J, 0.218 J en la banda, 87.4 %.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""

    def modulo2(w):
        """|F(ω)|² de e^(−2t)u(t)."""
        return 1 / (4 + w**2)

    W = quad(modulo2, 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0] / np.pi
    W_banda = quad(modulo2, 0, 10, epsabs=1e-12, epsrel=1e-10)[0] / np.pi
    return {'W total [J]': W, 'W en |ω| < 10 rad/s [J]': W_banda, 'porcentaje [%]': 100 * W_banda / W}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
