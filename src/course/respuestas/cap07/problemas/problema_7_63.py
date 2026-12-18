"""Problema 7.63 (Alexander y Sadiku, 3.ª ed., sección 7.6): descarga de un inductor cuando la fuente se anula.

La fuente 10u(−t) V con 5 Ω llega al nodo a, con 20 Ω y 0.5 H (i, v) a tierra. Antes, el inductor en
cortocircuito lleva 10/5 A y v = 0. Después la fuente vale 0 y el inductor ve 5 ∥ 20 Ω: τ = L/(5 ∥ 20) y
v = L di/dt.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0 = 10.0 / 5.0
    tau = 0.5 / par(5.0, 20.0)
    v0 = -0.5 * i0 / tau  # L di/dt en 0+
    k = 1.0 / tau
    return {
        'i, t < 0 [A]': i0,
        'v, t < 0 [V]': 0.0,
        'i(t), t > 0 [A]': f'${i0:.4g}e^{{-{k:.4g}t}}$',
        'v(t), t > 0 [V]': f'${v0:.4g}e^{{-{k:.4g}t}}$',
        'τ [s]': tau,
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
