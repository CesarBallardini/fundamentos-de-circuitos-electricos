"""Problema 7.47 (Alexander y Sadiku, 3.ª ed., sección 7.5): fuentes de corriente que se encienden en t = 0 y en t = 1.

El capacitor de 0.1 F une dos nodos con 2 Ω (izquierdo) y 8 Ω (derecho) a tierra; 3u(t) A salen del nodo
derecho y 3u(t − 1) A entran al izquierdo; v es la tensión del nodo izquierdo menos la del derecho. El capacitor
ve 2 + 8 Ω (τ = 1 s). Entre 0 y 1, v tiende a 3·8 = 24 V desde 0; desde t = 1, a 3·2 + 24 V desde v(1).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tau = (2.0 + 8.0) * 0.1
    v_inf1 = 3.0 * 8.0
    v1 = v_inf1 * (1.0 - math.exp(-1.0 / tau))
    v_inf2 = 3.0 * 2.0 + 3.0 * 8.0
    return {
        'τ [s]': tau,
        'v(t), 0 < t < 1 [V]': f'${v_inf1:.4g} - {v_inf1:.4g}e^{{-t}}$',  # τ = 1 s
        'v(1) [V]': v1,
        'v(t), t > 1 [V]': f'${v_inf2:.4g} - {v_inf2 - v1:.4g}e^{{-(t-1)}}$',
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
