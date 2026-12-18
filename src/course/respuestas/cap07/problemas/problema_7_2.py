"""Problema 7.2 (Alexander y Sadiku, 3.ª ed., sección 7.2): constante de tiempo de un RC.

Una fuente de 50 V con 120 Ω en serie llega al nodo b; de b, 80 Ω van a tierra y 12 Ω llevan al capacitor de
0.5 mF. Con la fuente en cortocircuito, el capacitor ve 12 Ω en serie con 120 ∥ 80 Ω; τ = RTh·C.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    RTh = 12.0 + par(120.0, 80.0)
    tau = RTh * 0.5e-3
    return {'RTh [Ω]': RTh, 'τ [ms]': tau * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
