"""Problema 13.28 (Alexander y Sadiku, 3.ª ed., sección 13.3): reactancia que maximiza la potencia de la carga.

Vs, 8 Ω, −jX y una bobina de j12 Ω (punto arriba), acoplada (j10 Ω) con una de j15 Ω (punto arriba)
cargada con 20 Ω. La potencia de la carga, |jωM·I1/(20 + j15)|²·20, crece con |I1|: se anula la reactancia de
Zent = 8 + j12 − jX + 100/(20 + j15). El máximo no depende de Vs ni de los puntos.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    reflejada = 10**2 / (20 + 15j)  # ω²M²/Z22
    return {'X [Ω]': 12 + reflejada.imag}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
