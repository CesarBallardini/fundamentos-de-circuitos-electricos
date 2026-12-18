"""Problema 7.17 (Alexander y Sadiku, 3.ª ed., sección 7.3): respuesta natural de un RL con la fuente apagada.

Una fuente v(t), con 1 Ω en serie, llega a la salida vo, cargada por 3 Ω en serie con 1/4 H; i(0) = 2 A y v = 0
para t > 0. Con la fuente en cortocircuito el inductor ve 1 + 3 Ω, τ = L/4 Ω; la corriente vuelve por 1 Ω y
vo = −1 Ω·i.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0 = 2.0
    tau = 0.25 / (1.0 + 3.0)
    vo0 = -1.0 * i0
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': 0.0,
        'vo(t) [V]': f'${vo0:.4g}e^{{-{k:.4g}t}}$',
        'i(t) [A]': f'${i0:.4g}e^{{-{k:.4g}t}}$',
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
