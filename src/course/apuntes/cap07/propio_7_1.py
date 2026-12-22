"""Ejemplo propio 7.1: el resistor de descarga de una unidad de capacitor.

Una unidad de 5 µF conectada entre fase y neutro de una red de 13.2 kV, 50 Hz, queda cargada al pico de la tensión de
fase, V0 = √2 · 13.2/√3 kV, cuando su interruptor abre; el resistor de descarga R, en paralelo, la descarga con
v = V0 e^(−t/RC). Requisitos de referencia (normas, no del libro): 75 V en 10 minutos (IEC 60871-1) y 50 V en
5 minutos (IEEE Std 18).

Planteo: el tiempo hasta una tensión Vr es τ ln(V0/Vr); cada requisito da una constante de tiempo máxima y, con
C = 5 µF, un R máximo. Con R = 20 MΩ: τ, el tiempo hasta 75 V, la tensión al minuto, la corriente inicial, la
potencia que disipa R en servicio (tensión de fase eficaz) y la energía total disipada.

Resultados de los apuntes: R ≤ 24.2 MΩ (IEC), R ≤ 11.2 MΩ (IEEE); con 20 MΩ, τ = 100 s, 497 s hasta 75 V, 5.91 kV al
minuto, 0.54 mA al principio, 2.9 W en servicio y 290.4 J.
"""

import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    C = 5e-6
    V_fase = 13.2e3 / math.sqrt(3.0)  # valor eficaz
    V0 = math.sqrt(2.0) * V_fase
    R_iec = 600.0 / math.log(V0 / 75.0) / C
    R_ieee = 300.0 / math.log(V0 / 50.0) / C
    R = 20e6
    tau = R * C
    return {
        'V0 [kV]': V0 / 1e3,
        'R máx IEC [MΩ]': R_iec / 1e6,
        'R máx IEEE [MΩ]': R_ieee / 1e6,
        'τ [s]': tau,
        't hasta 75 V [s]': tau * math.log(V0 / 75.0),
        'v(60 s) [kV]': V0 * math.exp(-60.0 / tau) / 1e3,
        'I0 [mA]': V0 / R * 1e3,
        'P en servicio [W]': V_fase**2 / R,
        'W [J]': 0.5 * C * V0**2,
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
