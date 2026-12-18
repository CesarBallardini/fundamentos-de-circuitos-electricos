"""Problema 6.77 (Alexander y Sadiku, 3.ª ed., sección 6.6): la entrada de un integrador con pérdidas.

Figura 6.92: integrador con pérdidas (Ri = 1 MΩ en la entrada, Rf = 1 MΩ ∥ C = 1 µF de realimentación); la salida
es un triángulo de ±4 V con picos en 1 s y 3 s. La LCK en la entrada inversora, vi/Ri + vo/Rf + C dvo/dt = 0, da
vi = −vo − dvo/dt (RiC = 1 s). Tramo por tramo: vo = 4t, 8 − 4t y 4t − 16 V, con pendientes 4, −4 y 4 V/s.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # vi = −vo − dvo/dt: en 0–1 s, −4t − 4; en 1–3 s, −(8 − 4t) + 4 = 4t − 4; en 3–4 s, −(4t − 16) − 4 = 12 − 4t.
    return {'vi(t) [V]': '$-4-4t$ en 0 < t < 1 s; $4t-4$ en 1 < t < 3 s; $12-4t$ en 3 < t < 4 s'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
