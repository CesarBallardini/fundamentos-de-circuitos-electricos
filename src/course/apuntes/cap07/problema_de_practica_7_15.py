"""Problema de práctica 7.15 (Alexander y Sadiku, 3.ª ed., sección 7.7, p. 287): un integrador con pérdidas.

Figura 7.58: la fuente de 4 mV y un resistor de 10 kΩ llegan, por un interruptor que se cierra en t = 0, a la entrada
inversora; de esa entrada a la salida vo hay 100 kΩ en paralelo con 1 µF (v, + a la izquierda); la entrada no
inversora está a tierra; el capacitor parte descargado.

Planteo: la entrada inversora está a 0 V; la corriente de entrada 4 mV/10 kΩ circula por la retroalimentación, donde
el capacitor se carga con τ = 100 kΩ · 1 µF hacia el valor del inversor, −(100/10) · 4 mV; v = −vo.

Respuesta del libro: v = 40(1 − e^(−10t)) mV, vo = 40(e^(−10t) − 1) mV.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas (tensiones en mV), con la unidad en la clave."""
    vs, R1, Rf, C = 4.0, 10e3, 100e3, 1e-6
    vo_inf = -Rf / R1 * vs
    tau = Rf * C
    vo = vo_inf * (1.0 - math.exp(-0.1 / tau))
    return {'vo(∞) [mV]': vo_inf, 'τ [s]': tau, 'v(0.1 s) [mV]': -vo, 'vo(0.1 s) [mV]': vo}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
