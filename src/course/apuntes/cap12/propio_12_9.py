"""Ejemplo propio 12.9: los dos wattímetros en la planta y en la carga de cuatro hilos (datos supuestos).

W1 en la línea a y W2 en la c, con la línea b común, secuencia abc. Carga balanceada: P1 = VL·IL·cos(θ + 30°),
P2 = VL·IL·cos(θ − 30°), QT = √3(P2 − P1). La planta de 150 kW del ejemplo propio 12.4 (fp 0.75, y 0.95 con el
banco), un motor en vacío de 12 kW con fp 0.3, y la carga del ejemplo propio 12.6: P1 = Re(Vab·Ia*),
P2 = Re(Vcb·Ic*).

Resultado de los apuntes: 36.81 y 113.19 kW sin el banco, 60.77 y 89.23 kW con él; motor −5.02 y 17.02 kW;
cuatro hilos 6600 y 5674.7 W (suma 12 274.7 W frente a 9240 W, error 3034.7 W = −Re(Vbn·In*)); tres wattímetros
4400, 2200 y 2640 W; neutro cortado 3424.7 y 5858.3 W.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


VL = 380.0


def lecturas(p, fp):
    """P1, P2 y QT de una carga balanceada de potencia p y factor de potencia fp inductivo."""
    theta = math.acos(fp)
    vl_il = p / fp / math.sqrt(3)  # VL·IL = S/√3
    p1 = vl_il * math.cos(theta + math.pi / 6)
    p2 = vl_il * math.cos(theta - math.pi / 6)
    return p1, p2, math.sqrt(3) * (p2 - p1)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    p1, p2, qt = lecturas(150e3, 0.75)
    p1b, p2b, qtb = lecturas(150e3, 0.95)
    p1m, p2m, qtm = lecturas(12e3, 0.3)
    v = [fasor(220, 0), fasor(220, -120), fasor(220, 120)]
    z = [220**2 / 4400, 220**2 / 2200, fasor(220**2 / 3300, math.degrees(math.acos(0.8)))]
    i = [vk / zk for vk, zk in zip(v, z, strict=True)]
    y = [1 / zk for zk in z]
    v_nn = sum(vk * yk for vk, yk in zip(v, y, strict=True)) / sum(y)
    ic = [(vk - v_nn) * yk for vk, yk in zip(v, y, strict=True)]  # neutro cortado
    v_ab, v_cb = v[0] - v[1], v[2] - v[1]
    p1h, p2h = (v_ab * i[0].conjugate()).real, (v_cb * i[2].conjugate()).real
    return {
        'P1 sin el banco [kW]': p1 / 1e3,
        'P2 sin el banco [kW]': p2 / 1e3,
        'QT sin el banco [kvar]': qt / 1e3,
        'P1 con el banco [kW]': p1b / 1e3,
        'P2 con el banco [kW]': p2b / 1e3,
        'QT con el banco [kvar]': qtb / 1e3,
        'P1 del motor [kW]': p1m / 1e3,
        'P2 del motor [kW]': p2m / 1e3,
        'QT del motor [kvar]': qtm / 1e3,
        'P1 con neutro [W]': p1h,
        'P2 con neutro [W]': p2h,
        'error de la suma de las dos lecturas [W]': -(v[1] * sum(i).conjugate()).real,
        'Pa con tres wattímetros [W]': (v[0] * i[0].conjugate()).real,
        'Pb con tres wattímetros [W]': (v[1] * i[1].conjugate()).real,
        'Pc con tres wattímetros [W]': (v[2] * i[2].conjugate()).real,
        'P1 con el neutro cortado [W]': (v_ab * ic[0].conjugate()).real,
        'P2 con el neutro cortado [W]': (v_cb * ic[2].conjugate()).real,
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
