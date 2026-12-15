"""Problema 7.57 (Alexander y Sadiku, 3.ª ed., sección 7.6): dos ramas RL que se descargan por separado.

5 A, 6 Ω, una llave que se cierra en t = 0, y las ramas 5 Ω + 2.5 H (i1) y 20 Ω + 4 H (i2), todo en paralelo.
Antes, con los inductores en cortocircuito, el nodo queda a 5/(1/6 + 1/5 + 1/20) V; i1 = v/5 e i2 = v/20. La llave
cerrada pone las ramas en cortocircuito y cada una decae con su propia τ = L/R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v0 = 5.0 / (1 / 6 + 1 / 5 + 1 / 20)
    i1, tau1 = v0 / 5.0, 2.5 / 5.0
    i2, tau2 = v0 / 20.0, 4.0 / 20.0
    return {
        'i1(t) [A]': f'${i1:.4g}e^{{-{1 / tau1:.4g}t}}$',
        'i2(t) [A]': f'${i2:.4g}e^{{-{1 / tau2:.4g}t}}$',
        'τ1 [s]': tau1,
        'τ2 [s]': tau2,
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
