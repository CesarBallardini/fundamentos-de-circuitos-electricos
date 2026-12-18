"""Problema 7.43 (Alexander y Sadiku, 3.ª ed., sección 7.5): capacitor con una fuente de corriente dependiente.

80 V, 40 Ω y una llave que se abre en t = 0 llegan al nodo a, con el capacitor de 3 F, una fuente de corriente
dependiente 0.5i que entra en a, y 30 Ω + 50 Ω (corriente i) a tierra. Antes, con el capacitor abierto, la LCK en
a da (80 − v)/40 + 0.5v/80 = v/80. Después, C dv/dt = 0.5i − i con i = v/80: la resistencia que ve el capacitor
es v/(i − 0.5i) = 160 Ω, τ = 160·3 s, e i decae con v.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # LCK en a antes de abrir: v(1/40 + 1/80 − 0.5/80) = 80/40
    v0 = float(np.linalg.solve([[1 / 40 + 1 / 80 - 0.5 / 80]], [80.0 / 40.0])[0])
    i0 = v0 / 80.0
    tau = (80.0 / (1.0 - 0.5)) * 3.0
    return {
        'i, t < 0 [A]': i0,
        'τ [s]': tau,
        'i(0+) [A]': i0,
        'i(∞) [A]': 0.0,
        'i(t) [A]': f'${i0:.4g}e^{{-t/{tau:.4g}}}$',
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
