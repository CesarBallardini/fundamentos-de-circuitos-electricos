"""Problema 6.26 (Alexander y Sadiku, 3.ª ed., sección 6.3): tres capacitores en paralelo sobre 150 V.

Capacitores de 5, 10 y 20 µF en paralelo sobre 150 V. La capacitancia total es la suma; cada carga es q = C·150 V
y la energía total, C_total·v²/2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    capacitancias = (5e-6, 10e-6, 20e-6)  # F
    total = sum(capacitancias)
    resultado = {'a) C total [µF]': total * 1e6}
    resultado.update({f'b) q {round(c * 1e6)} µF [mC]': c * 150 * 1e3 for c in capacitancias})
    resultado['c) w [J]'] = 0.5 * total * 150**2
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
