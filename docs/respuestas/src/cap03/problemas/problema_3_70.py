"""Problema 3.70 (Alexander y Sadiku, 3.ª ed., sección 3.6): nodal por inspección con conductancias.

Figura 3.114, con conductancias en siemens: 4 A que entran a V1; 1 S y 2 S de V1 a tierra (ix por el de 2 S, así
que ix = 2V1); una fuente controlada 4ix de V2 a V1; 5 S de V2 a tierra; 2 A que salen de V2. No hay conductancia
entre V1 y V2: G es diagonal. Las ecuaciones son 3V1 = 4 + 4ix y 5V2 = −2 − 4ix; se reemplaza ix.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V1 = 4 / (3 - 4 * 2)  # 3V1 = 4 + 4ix, con ix = 2V1
    V2 = (-2 - 4 * 2 * V1) / 5  # 5V2 = −2 − 4ix
    return {
        'ecuaciones': '3V1 = 4 + 4ix, 5V2 = −2 − 4ix, con ix = 2V1',
        'V1 [V]': V1,
        'V2 [V]': V2,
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
