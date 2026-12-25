"""Ejemplo propio 11.6 (sección 11.8): un banco de capacitores para una planta industrial.

Datos supuestos: planta de 3 MW con fp 0.78 atrasado en una barra de 13.2 kV (7.621 kV de fase), 50 Hz, alimentada
por un alimentador de 1.5 + j3.0 Ω por fase; banco en estrella para fp 0.95; tensión de la planta fija en los dos
casos. QC = P(tan θ1 − tan θ2); C = (QC/3)/(ω Vfase²); I = (S/3Vfase)*; pérdidas 3I²R; VS = Vfase + Z I.
Comprobación: la planta como impedancia, el alimentador y la fuente de la tensión de envío calculada reproducen la
tensión de la planta y la corriente.

Resultado de los apuntes: QC = 1.421 Mvar, C = 25.96 µF; I = 168.2∠−38.74° A y 138.1∠−18.19° A; pérdidas 127.3 y
85.8 kW; VS = 8137∠1.66° V y 7954∠2.37° V; con fp 1, 77.5 kW y 131.2 A.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    P, fp1, fp2 = 3e6, 0.78, 0.95  # W, atrasados
    Vfase = 13.2e3 / math.sqrt(3)  # V rms, referencia
    Zal = 1.5 + 3.0j  # Ω por fase
    w = 2 * math.pi * 50
    th1, th2 = math.acos(fp1), math.acos(fp2)
    Q1, Q2 = P * math.tan(th1), P * math.tan(th2)
    Qc = Q1 - Q2
    C = Qc / 3 / (w * Vfase**2)
    salida = {
        'Q1 [Mvar]': Q1 / 1e6,
        'Q2 [Mvar]': Q2 / 1e6,
        'Qc [Mvar]': Qc / 1e6,
        'C por fase [µF]': C * 1e6,
        'Xc [Ω]': 1 / (w * C),
        'I del capacitor [A]': w * C * Vfase,
    }
    for nombre, Q in (('antes', Q1), ('después', Q2), ('con fp 1', 0.0)):
        Ial = (complex(P, Q) / 3 / Vfase).conjugate()
        VS = Vfase + Zal * Ial
        salida[f'I {nombre} [A]'] = Ial
        salida[f'|I| {nombre} [A]'] = abs(Ial)
        salida[f'pérdidas {nombre} [kW]'] = 3 * abs(Ial) ** 2 * Zal.real / 1e3
        salida[f'Q del alimentador {nombre} [kvar]'] = 3 * abs(Ial) ** 2 * Zal.imag / 1e3
        salida[f'|VS| {nombre} [V]'] = abs(VS)
        salida[f'∠VS {nombre} [°]'] = math.degrees(cmath.phase(VS))
        salida[f'VS entre fases {nombre} [kV]'] = abs(VS) * math.sqrt(3) / 1e3
    # Comprobación: la planta como R en serie con L por fase (1 MW y Q1/3 a la tensión de fase), alimentada desde la
    # tensión de envío calculada, sola y con el capacitor en paralelo.
    Zplanta = Vfase**2 / complex(P, Q1).conjugate() * 3
    salida['R de la planta [Ω]'] = Zplanta.real
    salida['L de la planta [mH]'] = Zplanta.imag / w * 1e3
    for nombre, Zeq in (('antes', Zplanta), ('después', 1 / (1 / Zplanta + 1j * w * C))):
        VS = cmath.rect(salida[f'|VS| {nombre} [V]'], math.radians(salida[f'∠VS {nombre} [°]']))
        salida[f'|Vplanta| {nombre} [V]'] = abs(VS * Zeq / (Zal + Zeq))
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
