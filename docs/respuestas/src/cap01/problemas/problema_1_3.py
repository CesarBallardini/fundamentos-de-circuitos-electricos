"""Problema 1.3 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga a partir de la corriente y de la carga inicial.

q(t) = q(0) + ∫₀ᵗ i dτ: a) i = 3 A con q(0) = 1 C da 3t + 1 C; b) i = 2t + 5 mA con q(0) = 0 da t² + 5t mC;
c) i = 20 cos(10t + π/6) μA con q(0) = 2 μC da 2 sen(10t + π/6) + 1 μC (la primitiva vale 1 μC en t = 0);
d) i = 10e^−30t sen 40t A con q(0) = 0, con ∫ e^{aτ} sen bτ dτ = e^{aτ}(a sen bτ − b cos bτ)/(a² + b²), da
0.16 − e^−30t (0.16 cos 40t + 0.12 sen 40t) C.

Las respuestas son funciones del tiempo: se imprimen como texto, con la fórmula en LaTeX.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) q [C]': '$3t+1$',
        'b) q [mC]': '$t^2+5t$',
        'c) q [μC]': r'$2\sin(10t+\pi/6)+1$',
        'd) q [C]': r'$0.16-e^{-30t}\,(0.16\cos 40t+0.12\sin 40t)$',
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
