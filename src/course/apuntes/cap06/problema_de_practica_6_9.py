"""Problema de práctica 6.9 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 229): corriente y energía a partir de v.

Un inductor de 2 H recibe v = 10(1 − t) V, con i(0) = 2 A. De (6.21),
i(t) = i(0) + (1/L)∫₀ᵗ v dτ = 2 + 5t − 2.5t² A; w = L·i²/2.

Respuesta del libro: −18 A y 320 J (errata: la energía es 324 J, ver los apuntes).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L, i0 = 2.0, 2.0  # H, A

    def i(t):
        return i0 + (10 * t - 5 * t**2) / L  # la integral de 10(1 − τ) es 10t − 5t²

    return {'i(t) [A]': '$2+5t-2.5t^2$', 'i(4 s) [A]': i(4.0), 'w(4 s) [J]': 0.5 * L * i(4.0) ** 2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
