"""Ejemplo propio 7.4: la precarga del enlace de cd de un convertidor.

Una batería de 800 V carga el banco de 10 mF del enlace de cd a través de un resistor de precarga de 20 Ω; al 95 %
un contactor pone el resistor en cortocircuito.

Planteo: respuesta escalón RC desde cero, v = Vs(1 − e^(−t/τ)) e i = (Vs/R)e^(−t/τ); el 95 % se alcanza en τ ln 20.
Energías hasta ese instante: la del capacitor, CV²/2; la del resistor, la integral de Ri², CVs²/2 · (1 − e^(−2t/τ));
la de la batería, Vs q.

Resultados de los apuntes: τ = 0.2 s, 40 A, 0.599 s; 2888 J en el capacitor, 3192 J en el resistor y 6080 J de la
batería.
"""

import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    Vs, R, C = 800.0, 20.0, 10e-3
    tau = R * C
    t95 = tau * math.log(20.0)
    v95 = 0.95 * Vs
    return {
        'τ [s]': tau,
        'I máx [A]': Vs / R,
        't95 [s]': t95,
        'W del capacitor [J]': 0.5 * C * v95**2,
        'W del resistor [J]': 0.5 * C * Vs**2 * (1.0 - math.exp(-2.0 * t95 / tau)),
        'W de la batería [J]': Vs * C * v95,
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
