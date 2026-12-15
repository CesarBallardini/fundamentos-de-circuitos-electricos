"""Ejemplo 18.3 (Alexander y Sadiku, 3.ª ed., sección 18.2, p. 815): transformada de la exponencial de encendido.

Figura 18.7: f(t) = e^(−at)u(t), con a > 0. F(ω) = ∫ e^(−(a + jω)t) dt de 0 a ∞ = 1/(a + jω).
El programa lo comprueba integrando la definición con quad, parte real e imaginaria por separado, con a = 2 y
ω = 1 rad/s (datos supuestos): F(1) = 1/(2 + j) = 0.4472∠−26.57°.

Respuesta del libro: F(ω) = 1/(a + jω).
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    a, w = 2.0, 1.0  # 1/s y rad/s, datos supuestos de la comprobación
    real = quad(lambda t: np.exp(-a * t) * np.cos(w * t), 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0]
    imag = -quad(lambda t: np.exp(-a * t) * np.sin(w * t), 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0]
    F = complex(real, imag)
    return {
        'F(ω)': '1/(a + jω)',
        '|F(1)| con a = 2': abs(F),
        'ángulo de F(1) con a = 2 [°]': np.degrees(np.angle(F)),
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
