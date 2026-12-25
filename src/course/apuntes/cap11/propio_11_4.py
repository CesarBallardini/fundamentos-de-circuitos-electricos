"""Ejemplo propio 11.4 (sección 11.6): el flujo de potencia por una línea entre dos barras.

Datos supuestos (la línea de 132 kV y 80 km del capítulo 9): Z = 9.6 + j32 Ω por fase, 50 Hz; barra A a
132/√3 = 76.210 kV de fase, a 0°; barra B a 105.2/√2 = 74.388 kV de fase, a −12° (128.84 kV entre fases). Valores
eficaces por fase: I = (VA − VB)/Z, SA = 3 VA I*, SB = 3 VB I*, pérdidas 3 I² Z. Línea sin resistencia:
P = VA VB sen δ / X y QA = (VA² − VA VB cos δ)/X con tensiones entre fases; máximo con δ = 90°. La resistencia con
la que QA se anula se busca por bisección. Comprobación: SA − SB = pérdidas.

Resultado de los apuntes: I = 474.3∠4.13° A; SA = 108.16 − j7.81 MVA; SB = 101.68 − j29.41 MVA; pérdidas
6.48 + j21.60 MVA; sin resistencia, P = 110.5 MW, máximo 531.5 MW y QA = 24.6 Mvar; QA = 0 con X/R = 4.49.
"""

import cmath
import math
import sys


def potencia_a(r, x, va, vb):
    """La potencia compleja trifásica que sale de A, en VA, con las tensiones de fase va y vb."""
    corriente = (va - vb) / complex(r, x)
    return 3 * va * corriente.conjugate()


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, X = 9.6, 32.0  # Ω por fase
    VA = 132e3 / math.sqrt(3) + 0j  # V rms de fase
    VB = cmath.rect(105.2e3 / math.sqrt(2), math.radians(-12))
    Ilinea = (VA - VB) / complex(R, X)
    SA = 3 * VA * Ilinea.conjugate()
    SB = 3 * VB * Ilinea.conjugate()
    perdidas = 3 * abs(Ilinea) ** 2 * complex(R, X)
    UA, UB, delta = 132e3, abs(VB) * math.sqrt(3), math.radians(12)  # entre fases
    # Resistencia con la que QA se anula, con δ y X fijos (QA baja al crecer R).
    a, b = 0.0, R
    for _ in range(80):
        m = (a + b) / 2
        if potencia_a(m, X, VA, VB).imag > 0:
            a = m
        else:
            b = m
    return {
        '|VB| entre fases [kV]': UB / 1e3,
        'I [A]': Ilinea,
        '|I| [A]': abs(Ilinea),
        '∠I [°]': math.degrees(cmath.phase(Ilinea)),
        'SA [MVA]': SA / 1e6,
        'SB [MVA]': SB / 1e6,
        'pérdidas [MVA]': perdidas / 1e6,
        'SA − SB [MVA]': (SA - SB) / 1e6,
        'P sin resistencia [MW]': UA * UB * math.sin(delta) / X / 1e6,
        'P máxima sin resistencia [MW]': UA * UB / X / 1e6,
        'QA sin resistencia [Mvar]': (UA**2 - UA * UB * math.cos(delta)) / X / 1e6,
        'X/R con QA nula': X / ((a + b) / 2),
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
