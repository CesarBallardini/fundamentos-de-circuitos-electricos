"""Problema 7.56 (Alexander y Sadiku, 3.ª ed., sección 7.6): inductor cuando se desconecta una fuente de corriente.

2 A y 12 Ω están unidos por una llave, que se abre en t = 0, al nodo b; en b, 20 Ω a tierra, 6 Ω hasta 0.5 H
(tensión v) y 5 Ω hasta una fuente de 20 V. Antes, nodal en b con el inductor en cortocircuito: vb(1/12 + 1/20 +
1/6 + 1/5) = 2 + 20/5, i = vb/6. Después, el Thevenin en b es 20·20/25 V con 20 ∥ 5 Ω: i(∞) = VTh/(RTh + 6),
τ = L/(RTh + 6), y v = L di/dt.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vb = (2.0 + 20.0 / 5.0) / (1 / 12 + 1 / 20 + 1 / 6 + 1 / 5)
    i0 = vb / 6.0
    VTh, RTh = 20.0 * 20.0 / 25.0, par(20.0, 5.0)
    i_inf = VTh / (RTh + 6.0)
    tau = 0.5 / (RTh + 6.0)
    v0 = 0.5 * (i_inf - i0) / tau  # L di/dt en 0+
    return {
        'i(0) [A]': i0,
        'i(∞) [A]': i_inf,
        'τ [s]': tau,
        'v(0+) [V]': v0,
        'v(∞) [V]': 0.0,
        'v(t) [V]': f'${v0:.4g}e^{{-{1 / tau:.4g}t}}$',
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
