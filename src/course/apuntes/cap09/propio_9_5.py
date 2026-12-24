"""Ejemplo propio 9.5 (apuntes del capítulo 9, sección 9.7): una carga con un banco de capacitores en derivación.

Datos supuestos: barra de 13.2 kV y 50 Hz; carga de 40 + j30 Ω por fase. Ycarga = 1/(40 + j30); el banco aporta
ωC = −Im Ycarga para que la corriente del alimentador quede en fase con la tensión de fase, de amplitud
Vm = √2·13.2/√3 kV. Icarga = Vm·Ycarga, Ibanco = Vm·jωC, Ialim = Icarga + Ibanco.

Resultado de los apuntes: C = 38.20 µF, Icarga = 215.6∠−36.87° A, Ibanco = 129.3∠90° A, Ialim = 172.4∠0° A;
la corriente del alimentador baja un 20 % y sus pérdidas un 36 %.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    omega = 2 * math.pi * 50
    Y_carga = 1 / (40 + 30j)
    C = -Y_carga.imag / omega
    Vm = math.sqrt(2) * 13.2e3 / math.sqrt(3)
    I_carga = Vm * Y_carga
    I_banco = Vm * 1j * omega * C
    I_alim = I_carga + I_banco
    return {
        'Ycarga [S]': Y_carga,
        'C [µF]': C * 1e6,
        'Vm [kV]': Vm / 1e3,
        'Icarga [A]': I_carga,
        'Ibanco [A]': I_banco,
        'Ialim [A]': I_alim,
        'reducción de la corriente [%]': (1 - abs(I_alim) / abs(I_carga)) * 100,
        'reducción de las pérdidas [%]': (1 - (abs(I_alim) / abs(I_carga)) ** 2) * 100,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
