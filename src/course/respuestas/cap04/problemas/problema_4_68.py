"""Problema 4.68 (Alexander y Sadiku, 3.ª ed., sección 4.8): resistor variable del lado de la fuente.

Figura 4.134: 12 V (+ en p) con un resistor variable R en serie hasta m; 10 Ω + 8 V (+ arriba) de m a tierra;
20 Ω de m a tierra. R está del lado de la fuente, no de la carga, así que no vale R = RTh. Con el equivalente de la
izquierda (12·20/(R + 20) V y 20R/(R + 20) Ω), la corriente del 10 Ω es i = (80 − 8R)/(30R + 200); su módulo es
máximo en R = 0 (0.4 A; para R → ∞ tiende a 8/30 A). Se recorre R de 0 a 1 kΩ.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r = np.linspace(0.0, 1000.0, 100001)  # R de 0 a 1 kΩ, cada 10 mΩ
    i = (80.0 - 8.0 * r) / (30.0 * r + 200.0)  # corriente del 10 Ω
    k = int(np.argmax(np.abs(i)))
    return {'R [Ω]': float(r[k]), 'p máx 10 Ω [W]': 10.0 * float(i[k]) ** 2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
