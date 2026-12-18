"""Problema 19.38 (Alexander y Sadiku, 3.ª ed., sección 19.4): impedancias de entrada y de salida de una red h.

Figura 19.95: [h] = [600 Ω, 0.04; 30, 2 mS], Zs = 2 kΩ, ZL = 400 Ω. Con la carga en las ecuaciones h, Zent = h11 −
h12·h21·ZL/(1 + h22·ZL); con la fuente anulada y una fuente de prueba en la salida, Zsal = (Zs + h11)/[(Zs + h11)·h22 −
h12·h21].
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    h11, h12, h21, h22 = 600.0, 0.04, 30.0, 2e-3
    Zs, ZL = 2000.0, 400.0
    return {
        'Zent [Ω]': h11 - h12 * h21 * ZL / (1 + h22 * ZL),
        'Zsal [Ω]': (Zs + h11) / ((Zs + h11) * h22 - h12 * h21),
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
