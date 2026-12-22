"""Problema de práctica 4.15 (Alexander y Sadiku, 3.ª ed., sección 4.9, p. 155): barrido de la carga con 2 kΩ.

El circuito de la figura 4.55 con el resistor de 1 kΩ cambiado por uno de 2 kΩ: una fuente de 1 V en serie con
2 kΩ alimenta la carga RL. Como en el ejemplo 4.15, RL va de 100 Ω a 5 kΩ cada 100 Ω y p = RL·(1/(2 kΩ + RL))².

Respuesta del libro: 125 µW.
"""

import sys

import numpy as np


def resolver():
    """El barrido de la carga: dónde está el máximo y cuánto vale, con la unidad en la clave."""
    rl = np.arange(100.0, 5000.0 + 1.0, 100.0)  # Ω
    p = rl * (1.0 / (2e3 + rl)) ** 2  # W
    k = int(np.argmax(p))
    return {
        'RL de máxima potencia [kΩ]': float(rl[k]) / 1e3,
        'p máx [µW]': float(p[k]) * 1e6,
        'p con 1 kΩ [µW]': float(p[rl == 1000.0][0]) * 1e6,
        'p con 4 kΩ [µW]': float(p[rl == 4000.0][0]) * 1e6,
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
