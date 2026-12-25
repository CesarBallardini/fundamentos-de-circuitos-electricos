"""Ejemplo propio 12.6: una carga desbalanceada de cuatro hilos y el neutro cortado (datos supuestos).

Tablero de 220/380 V, 50 Hz, secuencia abc, Van = 220∠0° V; cargas entre fase y neutro: 4.4 kW en a, 2.2 kW en b,
3.3 kVA con fp 0.8 inductivo en c, todas a 220 V (|Z| = Vp²/S). Con el neutro, cada carga tiene su tensión de fase;
con el neutro cortado, VNn sale de Millman: VNn = ΣYk·Vkn / ΣYk.

Resultado de los apuntes: In = 17.91∠20.36° A, S = 9240 + j1980 VA; con el neutro cortado VNn = 91.75∠32.45° V,
VAN = 150.8∠−19.05°, VBN = 304.3∠−128.01°, VCN = 234.7∠142.99° V, corrientes de 13.71, 13.83 y 16.00 A,
potencias de 2068, 4210 y 3005 W, S = 9282.9 + j2253.7 VA.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


VP = 220.0


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v = [fasor(VP, 0), fasor(VP, -120), fasor(VP, 120)]
    z = [VP**2 / 4400, VP**2 / 2200, fasor(VP**2 / 3300, math.degrees(math.acos(0.8)))]
    i = [vk / zk for vk, zk in zip(v, z, strict=True)]
    y = [1 / zk for zk in z]
    v_nn = sum(vk * yk for vk, yk in zip(v, y, strict=True)) / sum(y)  # Millman
    vc = [vk - v_nn for vk in v]  # tensiones de las cargas con el neutro cortado
    ic = [vk * yk for vk, yk in zip(vc, y, strict=True)]
    return {
        'ZC [Ω]': z[2],
        'Ia [A]': i[0],
        'Ib [A]': i[1],
        'Ic [A]': i[2],
        'In [A]': sum(i),
        'S con neutro [VA]': sum(vk * ik.conjugate() for vk, ik in zip(v, i, strict=True)),
        'VNn [V]': v_nn,
        'VAN con el neutro cortado [V]': vc[0],
        'VBN con el neutro cortado [V]': vc[1],
        'VCN con el neutro cortado [V]': vc[2],
        '|Ia| con el neutro cortado [A]': abs(ic[0]),
        '|Ib| con el neutro cortado [A]': abs(ic[1]),
        '|Ic| con el neutro cortado [A]': abs(ic[2]),
        'Pa con el neutro cortado [W]': (vc[0] * ic[0].conjugate()).real,
        'Pb con el neutro cortado [W]': (vc[1] * ic[1].conjugate()).real,
        'Pc con el neutro cortado [W]': (vc[2] * ic[2].conjugate()).real,
        'S con el neutro cortado [VA]': sum(vk * ik.conjugate() for vk, ik in zip(vc, ic, strict=True)),
        '|VAB| con el neutro cortado [V]': abs(vc[0] - vc[1]),
    }


def main():
    """Imprime cada magnitud, «nombre = valor unidad»; un fasor, además, con su módulo y su ángulo."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω, ∠ y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: se imprime 0.
            real, imag = (x if abs(x) > 1e-9 * abs(valor) else 0.0 for x in (valor.real, valor.imag))
            modulo = f'{abs(valor):.6g} {unidad}'.rstrip()
            print(f'{nombre} = {real:.6g}{imag:+.6g}j {unidad}'.rstrip())
            print(f'{" " * len(nombre)} = {modulo} ∠ {math.degrees(math.atan2(imag, real)):.6g}°')
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
