"""Ejemplo 18.2 (Alexander y Sadiku, 3.ª ed., sección 18.2, p. 815): transformada de un pulso rectangular.

Figura 18.4: un pulso de altura A y ancho τ centrado en el origen. Integrando e^(−jωt) entre −τ/2 y τ/2,
F(ω) = Aτ sen(ωτ/2)/(ωτ/2) = Aτ senc(ωτ/2); con A = 10 y τ = 2, F = 20 senc ω.
El programa integra la definición con quad: como el pulso es par, la parte con sen ωt (impar) se anula y F es
real, ∫ A cos ωt dt. Calcula F(0), que es el área Aτ, F(1) y el primer cero, ω = 2π/τ, buscándolo con brentq.

Respuesta del libro: F(ω) = Aτ senc(ωτ/2) = 20 senc ω (figura 18.5).
"""

import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    A, tau = 10.0, 2.0  # V, s

    def transformada(w):
        """La transformada por la definición: el pulso es par, así que es ∫ A cos ωt dt entre −τ/2 y τ/2."""
        return quad(lambda t: A * np.cos(w * t), -tau / 2, tau / 2, epsabs=1e-12, epsrel=1e-10)[0]

    return {
        'F(ω)': 'Aτ senc(ωτ/2) = 20 senc ω',
        'F(0)': transformada(0.0),
        'F(1)': transformada(1.0),
        'primer cero [rad/s]': brentq(transformada, 2.0, 4.0, xtol=1e-14),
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
