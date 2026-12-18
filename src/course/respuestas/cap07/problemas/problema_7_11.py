"""Problema 7.11 (Alexander y Sadiku, 3.ª ed., sección 7.3): descarga de un inductor con dos resistores.

24 V, 3 Ω y una llave llegan al nodo a; de a, 4 Ω van a tierra y 4 H llevan al nodo b, con 8 Ω a tierra (io).
Antes, el inductor es un cortocircuito: va = 24·(4 ∥ 8)/(3 + 4 ∥ 8) e io(0) = va/8. Al abrirse la llave, el
inductor ve 4 + 8 Ω, τ = L/R.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    va = 24.0 * par(4.0, 8.0) / (3.0 + par(4.0, 8.0))
    io0 = va / 8.0
    tau = 4.0 / (4.0 + 8.0)
    return {'τ [s]': tau, 'io(0+) [A]': io0, 'io(∞) [A]': 0.0, 'io(t) [A]': f'${io0:.4g}e^{{-{1 / tau:.4g}t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
