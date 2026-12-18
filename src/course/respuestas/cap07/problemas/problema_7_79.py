"""Problema 7.79 (Alexander y Sadiku, 3.ª ed., sección 7.8): inductor que pasa de 12 V a una fuente de 4 V invertida.

Una llave de dos vías tiene el polo común unido a 3 Ω, que van al nodo n con 0.1 H (io) y 4 Ω a tierra. Posición
a: fuente de 12 V; posición b: 5 Ω en serie con una fuente de 4 V con el borne negativo hacia el resistor. La
llave pasa de a a b en t = 0. Antes, io = 12/3 A (inductor en cortocircuito); después, io(∞) = −4/(3 + 5) A y el
inductor ve (3 + 5) ∥ 4 Ω.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    io0 = 12.0 / 3.0
    io_inf = -4.0 / (3.0 + 5.0)
    tau = 0.1 / par(3.0 + 5.0, 4.0)
    return {
        'τ [s]': tau,
        'io(0+) [A]': io0,
        'io(∞) [A]': io_inf,
        'io(t) [A]': f'${io_inf:.4g} + {io0 - io_inf:.4g}e^{{-{1 / tau:.4g}t}}$',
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
