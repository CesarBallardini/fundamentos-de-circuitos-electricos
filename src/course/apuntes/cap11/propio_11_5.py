"""Ejemplo propio 11.5 (sección 11.7): el balance de potencia de un alimentador con varias cargas.

Datos supuestos, por fase, 50 Hz: barra S a 13.2/√3 kV (referencia); tramo 1 (S-B) 1.2 + j2.4 Ω, tramo 2 (B-C)
0.9 + j1.8 Ω, carga B 60 + j30 Ω, carga C 80 + j40 Ω, banco en C −j250 Ω. Análisis nodal en B y C; potencias
trifásicas: 3I²Z en los tramos, 3V²/Z* en las cargas y el banco, 3 VS I1* en la fuente. Comprobación: la suma de lo
absorbido es lo que entrega la fuente; las potencias aparentes no se suman.

Resultado de los apuntes: VB = 7274∠−2.53° V, VC = 7196∠−3.50° V; fuente 3798.4 + j1470.4 kVA; suma de las |S|
5011.6 kVA contra 4073.1 kVA.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    VS = 13.2e3 / math.sqrt(3) + 0j  # V rms de fase
    Z1, Z2, ZB, ZC, ZK = 1.2 + 2.4j, 0.9 + 1.8j, 60 + 30j, 80 + 40j, -250j  # Ω
    Y1, Y2, YB, YC, YK = (1 / z for z in (Z1, Z2, ZB, ZC, ZK))
    Ybus = np.array([[Y1 + Y2 + YB, -Y2], [-Y2, Y2 + YC + YK]])
    VB, VC = np.linalg.solve(Ybus, np.array([Y1 * VS, 0]))
    I1, I2 = (VS - VB) / Z1, (VB - VC) / Z2
    S = {
        'fuente, entregada': 3 * VS * I1.conjugate(),
        'tramo 1': 3 * abs(I1) ** 2 * Z1,
        'carga B': 3 * abs(VB) ** 2 / ZB.conjugate(),
        'tramo 2': 3 * abs(I2) ** 2 * Z2,
        'carga C': 3 * abs(VC) ** 2 / ZC.conjugate(),
        'banco': 3 * abs(VC) ** 2 / ZK.conjugate(),
    }
    absorbido = sum(s for nombre, s in S.items() if nombre != 'fuente, entregada')
    salida = {
        'VB [V]': complex(VB),
        'VC [V]': complex(VC),
        '|VB| [V]': abs(VB),
        '∠VB [°]': math.degrees(cmath.phase(VB)),
        '|VC| [V]': abs(VC),
        '∠VC [°]': math.degrees(cmath.phase(VC)),
        '|I1| [A]': abs(I1),
        '∠I1 [°]': math.degrees(cmath.phase(I1)),
        '|I2| [A]': abs(I2),
        '∠I2 [°]': math.degrees(cmath.phase(I2)),
    }
    salida.update({f'S {nombre} [kVA]': complex(s) / 1e3 for nombre, s in S.items()})
    salida['S absorbida en total [kVA]'] = complex(absorbido) / 1e3
    modulos = [abs(s) for nombre, s in S.items() if nombre != 'fuente, entregada']
    salida['suma de las |S| absorbidas [kVA]'] = float(sum(modulos)) / 1e3
    salida['fp de la fuente'] = S['fuente, entregada'].real / abs(S['fuente, entregada'])
    return salida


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
