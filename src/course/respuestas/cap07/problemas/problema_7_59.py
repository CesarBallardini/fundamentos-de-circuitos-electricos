"""Problema 7.59 (Alexander y Sadiku, 3.ª ed., sección 7.6): tensión de un inductor con una fuente escalón.

La fuente vs = 18u(t) V con 6 Ω llega al nodo a, con 3 Ω a tierra y la serie 4 Ω + 1.5 H (vo en el inductor). El
Thevenin en a es 18·3/9 V con 6 ∥ 3 Ω; la corriente del inductor va de 0 a VTh/(RTh + 4) con τ = 1.5/(RTh + 4) s,
y vo = L di/dt, que en 0+ vale L·i(∞)/τ.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    VTh, RTh = 18.0 * 3.0 / (6.0 + 3.0), par(6.0, 3.0)
    i_inf = VTh / (RTh + 4.0)
    tau = 1.5 / (RTh + 4.0)
    vo0 = 1.5 * i_inf / tau
    return {'τ [s]': tau, 'vo(0+) [V]': vo0, 'vo(∞) [V]': 0.0, 'vo(t) [V]': f'${vo0:.4g}e^{{-{1 / tau:.4g}t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
