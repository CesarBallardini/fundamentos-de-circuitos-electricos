"""Problema 6.11 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión de un capacitor con corriente escalonada.

Capacitor de 4 mF con v(0) = 10 V y la corriente de la figura 6.48: 15 mA de 0 a 2 s, −10 mA de 2 a 4 s, 0 de 4
a 6 s y 10 mA de 6 a 8 s; cero después. En cada tramo la tensión cambia en rampa con pendiente i/C; se arrastra
el valor final de cada tramo. La segunda respuesta es una lista de pendientes.
"""

import sys

import numpy as np


def numero(x):
    """Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico."""
    return f'{x:.4g}'.replace('-', '−')


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 4e-3  # F
    t = [0.0, 2.0, 4.0, 6.0, 8.0]  # s
    i = [15e-3, -10e-3, 0.0, 10e-3]  # A en cada tramo
    pendientes = [x / C for x in i]  # V/s
    v = 10.0 + np.concatenate(([0.0], np.cumsum(np.array(pendientes) * np.diff(t))))  # V en cada quiebre
    puntos = '; '.join(f'v({numero(tk)} s) = {numero(float(vk))} V' for tk, vk in zip(t, v, strict=True))
    return {'v(t)': f'rectas entre {puntos}; constante después', 'pendientes [V/s]': pendientes}


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con sus valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        elif isinstance(valor, list):
            texto = ', '.join(f'{x:.6g}' for x in valor)
        else:
            texto = f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
