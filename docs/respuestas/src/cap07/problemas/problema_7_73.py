"""Problema 7.73 (Alexander y Sadiku, 3.ª ed., sección 7.7): inversor con un RC serie en la entrada.

Amplificador inversor con R1 = 10 kΩ en serie con C = 20 µF (v, v(0) = 1 V) en la entrada y Rf = 20 kΩ en la
realimentación; la entrada es 4u(t) V. La entrada inversora es tierra virtual: R1 y C forman un RC serie con
τ = R1·C, v va de 1 V a 4 V, y la corriente (4 − v)/R1 pasa por Rf: vo = −Rf·(4 − v)/R1.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, C, Rf, v0, vs = 10e3, 20e-6, 20e3, 1.0, 4.0
    tau = R1 * C
    vo0 = -Rf * (vs - v0) / R1
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': 0.0,
        'vo(t) [V]': f'${vo0:.4g}e^{{-{k:.4g}t}}$',
        'v(t) [V]': f'${vs:.4g} - {vs - v0:.4g}e^{{-{k:.4g}t}}$',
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
