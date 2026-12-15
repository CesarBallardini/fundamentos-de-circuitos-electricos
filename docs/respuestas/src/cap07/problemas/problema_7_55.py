"""Problema 7.55 (Alexander y Sadiku, 3.ª ed., sección 7.6): inductor alimentado por una fuente de tensión dependiente.

24 V y 3 Ω llegan por una llave de dos vías al nodo P; el otro contacto lleva a 8 Ω y 20 V. En P, una fuente de
tensión 4io (io, la corriente de P hacia el 3 Ω) y la serie 0.5 H + 2 Ω (tensión v en el resistor). Antes:
io = (4io − 24)/3 da io = 24 A y vP = 4io; el inductor en cortocircuito lleva vP/2 y v = vP. Después, la rama de
3 Ω queda abierta, io = 0, la fuente dependiente es un cortocircuito y el inductor se descarga en 2 Ω.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    io = float(np.linalg.solve([[3.0 - 4.0]], [-24.0])[0])  # 3io = 4io − 24
    v0 = 4.0 * io  # vP: toda en el resistor de 2 Ω (inductor en cortocircuito)
    tau = 0.5 / 2.0
    return {
        'v, t < 0 [V]': v0,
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
