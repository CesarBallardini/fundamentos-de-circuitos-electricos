"""Problema 6.45 (Alexander y Sadiku, 3.ª ed., sección 6.4): corriente de un inductor con tensión en diente de sierra.

Inductor de 10 mH con la tensión de la figura 6.68 (sube en rampa de 0 a 5 V entre 0 y 1 s, salta a −5 V y
vuelve en rampa a 0 en 2 s) e i(0) = 0. i(t) = (1/L)∫₀ᵗ v dτ por tramos: (5/2L)t² hasta 1 s; desde 1 s,
i(1) + (1/L)∫₁ᵗ (5τ − 10) dτ; después de 2 s, el valor que queda.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L = 10e-3  # H
    a = 5 / 2 / L  # A/s², coeficiente de t² (∫ 5τ dτ = 5t²/2)
    b = 10 / L  # A/s, coeficiente de t en el segundo tramo
    c = a * 1**2 - (a * 1**2 - b * 1)  # A: i(1) menos lo que valen a·t² − b·t en t = 1
    final = a * 2**2 - b * 2 + c  # A en t = 2 s
    return {'i(t) [A]': f'${a:g}t^2$ en 0 < t < 1; ${a:g}t^2-{b:g}t+{c:g}$ en 1 < t < 2; {final:g} en t > 2'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
