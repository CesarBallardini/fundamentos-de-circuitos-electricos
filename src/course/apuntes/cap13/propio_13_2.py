"""Ejemplo propio 13.2 (apuntes del capítulo 13, sección 13.5): impedancia de cortocircuito y por unidad.

Datos supuestos: el transformador del ejemplo propio 13.1 es de 40 MVA, 132/13.2 kV, uk = 10 % y Pcc = 180 kW. En
la base del transformador r = Pcc/Sn y x = √(uk² − r²); en ohms, z·Zb de cada lado. Con Sb = 40 MVA y tensiones
base de 132 y 13.2 kV el ideal desaparece y queda un solo lazo, i = 1/(zT + za + zc). Comprobación: el mismo
cálculo en ohms referidos a 132 kV.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Sn, VH, VL, uk, Pcc = 40e6, 132e3, 13.2e3, 0.10, 180e3  # VA, V, V, —, W
    r = Pcc / Sn
    x = math.sqrt(uk**2 - r**2)
    zT = r + 1j * x
    ZbH, ZbL = VH**2 / Sn, VL**2 / Sn
    IbH, IbL = Sn / (math.sqrt(3) * VH), Sn / (math.sqrt(3) * VL)
    Za = 0.4 + 0.8j  # Ω, en 13.2 kV
    Zc = cmath.rect(VL**2 / 15e6, math.acos(0.9))  # Ω, la carga del ejemplo propio 13.1
    za, zc = Za / ZbL, Zc / ZbL
    i = 1 / (zT + za + zc)
    vc = zc * i
    vb = (za + zc) * i
    s = 1 * i.conjugate()
    # Comprobación en ohms referidos a 132 kV (n² = 0.01)
    I132 = (VH / math.sqrt(3)) / (zT * ZbH + 100 * Za + 100 * Zc)
    return {
        'r': r,
        'x': x,
        'X/R': x / r,
        'ZT en 132 kV [Ω]': zT * ZbH,
        'ZT en 13.2 kV [Ω]': zT * ZbL,
        'In en 132 kV [A]': IbH,
        'tensión del ensayo en 132 kV [kV]': uk * VH / 1000,
        'za': za,
        'zc': zc,
        'i': i,
        '|i|': abs(i),
        '∠i [°]': math.degrees(cmath.phase(i)),
        '|vc|': abs(vc),
        '∠vc [°]': math.degrees(cmath.phase(vc)),
        'I alimentador [A]': abs(i) * IbL,
        'I en 132 kV [A]': abs(i) * IbH,
        'Vc entre fases [kV]': abs(vc) * VL / 1000,
        '|v bornes|': abs(vb),
        '∠v bornes [°]': math.degrees(cmath.phase(vb)),
        'V bornes entre fases [kV]': abs(vb) * VL / 1000,
        'S desde 132 kV [MVA]': s * Sn / 1e6,
        'pérdidas del transformador [MVA]': abs(i) ** 2 * zT * Sn / 1e6,
        'icc': 1 / uk,
        'Icc en 13.2 kV [kA]': IbL / uk / 1000,
        'Scc [MVA]': Sn / uk / 1e6,
        'I en 132 kV, en ohms [A]': abs(I132),
        'Vc en ohms, entre fases [kV]': math.sqrt(3) * abs(Zc * I132 * 10) / 1000,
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
