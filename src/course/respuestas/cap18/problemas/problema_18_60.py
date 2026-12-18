"""Problema 18.60 (Alexander y Sadiku, 3.ª ed., sección 18.7): respuesta a una suma de senoides.

Fuente is = 10 + 8 cos(2πt + 30°) + 5 cos(4πt − 150°) mA sobre 1 F ∥ (2 Ω en serie con 1 H); v del inductor.

Planteo: Divisor de corriente: IL = Is/(1 + jω)² y V = jωIL; cada armónica con su ω (fasores de pico); la cd da V =
0 porque el inductor es un cortocircuito.

Los fasores son de pico (mA y mV); v(t) se escribe con el módulo y el ángulo de cada uno.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    entradas = {  # fasores de pico de la fuente, en mA
        2 * math.pi: cmath.rect(8, math.radians(30)),
        4 * math.pi: cmath.rect(5, math.radians(-150)),
    }
    V = {w: 1j * w * corriente / (1 + 1j * w) ** 2 for w, corriente in entradas.items()}  # V = jω·IL
    v1, v2 = V[2 * math.pi], V[4 * math.pi]
    texto = (
        rf'${abs(v1):.4g}\cos(2\pi t - {-math.degrees(cmath.phase(v1)):.2f}^\circ)'
        rf' + {abs(v2):.4g}\cos(4\pi t + {math.degrees(cmath.phase(v2)):.2f}^\circ)$'
    )
    return {'V(2π) [mV]': v1, 'V(4π) [mV]': v2, 'v(t) [mV]': texto}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
