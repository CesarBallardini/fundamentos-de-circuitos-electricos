"""Problema 16.59 (Alexander y Sadiku, 3.ª ed., sección 16.6): síntesis de un pasabajos de Sallen–Key.

Con resistores Y1 = 1/R1, Y2 = 1/R2 y capacitores Y3 = sC1, Y4 = sC2 en la topología de ganancia unitaria,

    Vo/Vent = (1/(R1R2C1C2))/(s² + s(1/R1 + 1/R2)/C2 + 1/(R1R2C1C2))

y la función pedida exige (1/R1 + 1/R2)/C2 = 100 y 1/(R1R2C1C2) = 10⁶. Hay dos ecuaciones para tres incógnitas:
con R1 = 1 kΩ (dato) se eligió R2 = R1.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1 = 1e3
    R2 = R1  # elegido
    C2 = (1.0 / R1 + 1.0 / R2) / 100.0  # (1/R1 + 1/R2)/C2 = 100
    C1 = 1.0 / (R1 * R2 * 1e6 * C2)  # 1/(R1·R2·C1·C2) = 10⁶
    return {
        'R2 [Ω]': R2,
        'C1 [nF]': C1 * 1e9,
        'C2 [µF]': C2 * 1e6,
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
