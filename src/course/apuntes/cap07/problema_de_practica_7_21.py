"""Problema de práctica 7.21 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 298): el retardo de un relevador.

La bobina de un relevador, de 200 Ω y 500 mH (el modelo de la figura 7.77b), se conecta a 110 V y cierra sus
contactos cuando su corriente llega a 350 mA; parte sin corriente.

Planteo: respuesta escalón RL, i = (V/R)(1 − e^(−t/τ)) con τ = L/R; el retardo es el instante en que i cruza el
umbral, td = τ ln[i(∞)/(i(∞) − 350 mA)].

Respuesta del libro: 2.529 ms.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, V, umbral = 200.0, 0.5, 110.0, 0.35
    i_inf = V / R
    tau = L / R
    td = tau * math.log(i_inf / (i_inf - umbral))
    return {'i(∞) [mA]': i_inf * 1e3, 'τ [ms]': tau * 1e3, 'td [ms]': td * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
