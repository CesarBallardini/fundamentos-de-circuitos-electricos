"""Problema 6.71 (Alexander y Sadiku, 3.ª ed., sección 6.6): diseño de un integrador sumador.

Integrador sumador de un solo amplificador con C = 2 µF que da vo = −∫(v1 + 4v2 + 10v3) dt. Como
vo = −(1/C)∫Σ v_k/R_k dt, cada resistor es R_k = 1/(C·peso_k).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 2e-6  # F
    R1, R2, R3 = (1 / (C * peso) / 1e3 for peso in (1, 4, 10))  # kΩ
    return {'R1 [kΩ]': R1, 'R2 [kΩ]': R2, 'R3 [kΩ]': R3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
