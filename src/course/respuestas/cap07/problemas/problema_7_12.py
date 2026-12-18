"""Problema 7.12 (Alexander y Sadiku, 3.ª ed., sección 7.3): descarga de un inductor en 4 Ω.

12 V, una llave y 3 Ω llegan al paralelo de 4 Ω y 2 H (i); la llave se abre en t = 0. Antes, el inductor en
cortocircuito toma toda la corriente 12/3 A; después se descarga en 4 Ω, τ = 2/4 s.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0 = 12.0 / 3.0
    tau = 2.0 / 4.0
    return {'τ [s]': tau, 'i(0+) [A]': i0, 'i(∞) [A]': 0.0, 'i(t) [A]': f'${i0:.4g}e^{{-{1 / tau:.4g}t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
