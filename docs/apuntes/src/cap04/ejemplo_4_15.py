"""Ejemplo 4.15 (Alexander y Sadiku, 3.ª ed., sección 4.9, pp. 154–155): barrido de la carga para la máxima potencia.

Figura 4.55: una fuente de 1 V en serie con 1 kΩ alimenta una carga RL. Como el barrido del libro, RL va de
100 Ω a 5 kΩ cada 100 Ω, y la potencia en la carga es p = RL·(1/(1 kΩ + RL))²; el máximo está en RL = 1 kΩ.

Respuesta del libro: máxima potencia 250 µW con RL = 1 kΩ (con 500 Ω y con 2 kΩ, 222 µW, de la curva).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    rl = np.arange(100.0, 5000.0 + 1.0, 100.0)  # Ω
    p = rl * (1.0 / (1e3 + rl)) ** 2  # W
    k = int(np.argmax(p))
    return {
        'RL de máxima potencia [kΩ]': float(rl[k]) / 1e3,
        'p máx [µW]': float(p[k]) * 1e6,
        'p con 500 Ω [µW]': float(p[rl == 500.0][0]) * 1e6,
        'p con 2 kΩ [µW]': float(p[rl == 2000.0][0]) * 1e6,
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
