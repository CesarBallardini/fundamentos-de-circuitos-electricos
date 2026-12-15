"""Problema 10.69 (Alexander y Sadiku, 3.ª ed., sección 10.7): derivador inversor.

Figura 10.112: inversor con un capacitor C en la entrada y un resistor R en la realimentación; la fuente es
vs = Vm sen ωt, con ω = 1/RC.

Vo/Vs = −R/(1/jωC) = −jωRC. Con ωRC = 1 y Vs = Vm∠−90°, Vo = −j·Vm∠−90° = Vm∠180°. Las respuestas son
expresiones: el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Vo/Vs': r'$-j\omega RC$',
        'vo(t)': r'$V_m\cos(\omega t + 180^\circ) = -V_m\cos\omega t$',
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
