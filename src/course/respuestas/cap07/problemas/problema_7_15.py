"""Problema 7.15 (Alexander y Sadiku, 3.ª ed., sección 7.3): constantes de tiempo de dos redes RL.

a) El inductor de 5 H forma un lazo con 12 Ω y con el paralelo de 10 Ω y 40 Ω; b) el de 20 mH, en serie con 8 Ω,
está en paralelo con 40 Ω y 160 Ω. En cada una, τ = L/RTh con la resistencia que ve el inductor.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Ra = 12.0 + par(10.0, 40.0)
    Rb = 8.0 + par(40.0, 160.0)
    return {'a) τ [s]': 5.0 / Ra, 'b) τ [ms]': 20e-3 / Rb * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
