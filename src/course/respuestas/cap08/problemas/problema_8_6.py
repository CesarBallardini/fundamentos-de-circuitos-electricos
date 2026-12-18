"""Problema 8.6 (Alexander y Sadiku, 3.ª ed., sección 8.2): valores iniciales y finales en forma simbólica.

La fuente Vs·u(t) y Rs llegan al nodo a; de a a la referencia, C, y una rama con R (tensión vR) en serie con L
(tensión vL). La respuesta es simbólica.

En 0+ el capacitor y el inductor siguen descargados: vC = 0 e iL = 0, así que vR = R·iL = 0 y vL = vC − vR = 0. La
corriente Vs/Rs entra entera al capacitor: dvC/dt = Vs/(Rs·C), y diL/dt = vL/L = 0. Entonces dvR/dt = R·diL/dt = 0
y dvL/dt = dvC/dt − dvR/dt = Vs/(RsC). En cd, el inductor es un corto: divisor de tensión entre Rs y R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Respuesta simbólica: los valores nulos lo son para cualquier Vs, Rs, R, L y C.
    return {
        'a) vR(0+) [V]': 0.0,
        'a) vL(0+) [V]': 0.0,
        'b) dvR/dt(0+) [V/s]': 0.0,
        'b) dvL/dt(0+) [V/s]': '$V_s/(R_sC)$',
        'c) vR(∞) [V]': '$RV_s/(R_s + R)$',
        'c) vL(∞) [V]': 0.0,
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
