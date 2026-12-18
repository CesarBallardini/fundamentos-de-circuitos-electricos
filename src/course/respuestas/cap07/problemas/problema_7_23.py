"""Problema 7.23 (Alexander y Sadiku, 3.ª ed., sección 7.3): respuesta natural de un RL con un divisor.

1 Ω (vx) del nodo a a tierra, 3 Ω de a a b, y en b el inductor de 1/3 H y 2 Ω (vo) a tierra; vo(0) = 2 V. El
inductor ve 2 Ω ∥ (3 + 1) Ω, τ = L/RTh; vx se obtiene del divisor 1/(3 + 1) aplicado a vo.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo0 = 2.0
    tau = (1.0 / 3.0) / par(2.0, 3.0 + 1.0)
    vx0 = vo0 * 1.0 / (3.0 + 1.0)
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': 0.0,
        'vo(t) [V]': f'${vo0:.4g}e^{{-{k:.4g}t}}$',
        'vx(t) [V]': f'${vx0:.4g}e^{{-{k:.4g}t}}$',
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
