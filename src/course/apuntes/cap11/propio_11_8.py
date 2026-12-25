"""Ejemplo propio 11.8 (sección 11.9.2): una factura con cargo por demanda y recargo por factor de potencia.

Datos supuestos: demanda máxima 1200 kW, 420 MWh y 380 Mvarh en el mes; cargo fijo USD 250, demanda USD 9.00 por kW,
energía USD 0.075 por kWh los primeros 100 000 kWh y USD 0.062 el resto; recargo del 1 % de los cargos por demanda
y energía por cada centésima completa del fp medio por debajo de 0.90, con fp = WP/√(WP² + WQ²). Banco para fp
medio 0.96 con 600 h de trabajo, elegido de 450 kvar a USD 25 por kvar. Comprobación: la factura con fp 0.96 no
tiene recargo, y la diferencia es el recargo.

Resultado de los apuntes: fp = 0.742, recargo 15 %, factura USD 44 111.00; WQ = 122.5 Mvarh, 0.429 Mvar; banco
USD 11 250; factura después USD 38 390.00.
"""

import math
import sys


def factura(demanda_kw, wp_kwh, wq_kvarh):
    """La factura del mes en USD: demanda en kW, energías activa y reactiva en kWh y kvarh."""
    fp = wp_kwh / math.hypot(wp_kwh, wq_kvarh)
    centesimas = max(0, math.floor(round((0.90 - fp) * 100, 9)))
    demanda = 9.00 * demanda_kw
    energia = 0.075 * min(wp_kwh, 100_000) + 0.062 * max(wp_kwh - 100_000, 0)
    recargo = centesimas / 100 * (demanda + energia)
    return 250 + demanda + energia + recargo, fp, centesimas, recargo


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    D, WP, WQ = 1200.0, 420e3, 380e3  # kW, kWh, kvarh
    total, fp, centesimas, recargo = factura(D, WP, WQ)
    WQ2 = WP * math.tan(math.acos(0.96))
    Qc = (WQ - WQ2) / 600  # kvar
    banco = 450.0  # kvar, el escalón elegido
    despues, fp2, _, _ = factura(D, WP, WQ2)
    return {
        'fp medio': fp,
        'centésimas por debajo de 0.90': centesimas,
        'recargo [USD]': recargo,
        'factura [USD]': total,
        'WQ con fp 0.96 [Mvarh]': WQ2 / 1e3,
        'Qc [Mvar]': Qc / 1e3,
        'costo del banco [USD]': 25 * banco,
        'factura después [USD]': despues,
        'fp medio después': fp2,
        'meses para pagar el banco': 25 * banco / recargo,
        'demanda en kVA con fp 0.742 [kVA]': D / fp,
        'demanda en kVA con fp 0.96 [kVA]': D / 0.96,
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
