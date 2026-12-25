"""Problema de práctica 13.15 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 593): un transformador de medición.

Para medir la tensión de una línea de 13.2 kV con un voltímetro de 120 V (figura 13.61), el transformador reduce la
tensión en la relación de vueltas N1/N2 = V1/V2; con n = N2/N1 de (13.52), la lectura es n veces la tensión de la
línea. Comprobación: la lectura de 120 V multiplicada por N1/N2 devuelve los 13.2 kV.

Respuesta del libro: 110.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V1, V2 = 13.2e3, 120.0  # V
    relacion = V1 / V2
    return {
        'N1/N2': relacion,
        'n': 1 / relacion,
        'tensión de la línea con la lectura [kV]': V2 * relacion / 1000,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
