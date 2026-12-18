"""Problema 7.78 (Alexander y Sadiku, 3.ª ed., sección 7.8): inductor que pasa a alimentarse por otro resistor.

108 V y una llave de dos vías: por la posición a, 6 Ω hasta el nodo n; por la b, 3 Ω hasta n. En n, 6 Ω a tierra y
4 Ω en serie con 2 H (i). La llave pasa de a a b en t = 0. Antes, con el inductor en cortocircuito, vn es el
divisor de 108 V entre 6 Ω y 6 ∥ 4 Ω, e i = vn/4. Después, el Thevenin en n es 108·6/9 V con 3 ∥ 6 Ω:
i(∞) = VTh/(RTh + 4) y τ = L/(RTh + 4).
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vn0 = 108.0 * par(6.0, 4.0) / (6.0 + par(6.0, 4.0))
    i0 = vn0 / 4.0
    VTh, RTh = 108.0 * 6.0 / 9.0, par(3.0, 6.0)
    i_inf = VTh / (RTh + 4.0)
    tau = 2.0 / (RTh + 4.0)
    return {
        'τ [s]': tau,
        'i(0+) [A]': i0,
        'i(∞) [A]': i_inf,
        'i(t) [A]': f'${i_inf:.4g} - {i_inf - i0:.4g}e^{{-{1 / tau:.4g}t}}$',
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
