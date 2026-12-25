"""Ejemplo propio 12.7: las componentes simétricas de la carga de cuatro hilos (datos supuestos).

Las corrientes del ejemplo propio 12.6, con el neutro (Ia = 20∠0°, Ib = 10∠−120°, Ic = 15∠83.13° A) y con el
neutro cortado, se descomponen con la inversa de la matriz de Fortescue, [I0, I1, I2] = A⁻¹ [Ia, Ib, Ic], con
a = 1∠120°. Se comprueba además que A⁻¹A es la identidad y que un conjunto abc de 10 A da (0, 10, 0) y uno acb,
(0, 0, 10).

Resultado de los apuntes: I0 = 5.971∠20.36°, I1 = 14.318∠−12.09°, I2 = 1.006∠66.46° A, desbalance 7.0 %,
3·Van·I1* = 9240 + j1980 VA; con el neutro cortado I1 = 14.474∠−13.65°, I2 = 1.531∠−136.11° A y
V0 = 91.75∠−147.55° V.
"""

import cmath
import math
import sys

import numpy as np


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


VP = 220.0
a = fasor(1, 120)
A = np.array([[1, 1, 1], [1, a**2, a], [1, a, a**2]])  # [Ia, Ib, Ic] = A [I0, I1, I2]
A_INV = np.linalg.inv(A)


def componentes(fases):
    """[I0, I1, I2] de tres fasores de fase."""
    return [complex(x) for x in A_INV @ np.array(fases)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    if not np.allclose(A_INV @ A, np.eye(3)) or not np.allclose(A_INV, A.conj() / 3):
        raise ValueError('la inversa de la matriz de Fortescue no es (1/3)·[1 1 1; 1 a a²; 1 a² a]')
    v = [fasor(VP, 0), fasor(VP, -120), fasor(VP, 120)]
    z = [VP**2 / 4400, VP**2 / 2200, fasor(VP**2 / 3300, math.degrees(math.acos(0.8)))]
    i = [vk / zk for vk, zk in zip(v, z, strict=True)]
    y = [1 / zk for zk in z]
    v_nn = sum(vk * yk for vk, yk in zip(v, y, strict=True)) / sum(y)  # el neutro cortado (Millman)
    vc = [vk - v_nn for vk in v]
    ic = [vk * yk for vk, yk in zip(vc, y, strict=True)]
    i0, i1, i2 = componentes(i)
    if not np.allclose(A @ np.array([i0, i1, i2]), i):
        raise ValueError('la reconstrucción no devuelve las corrientes de fase')
    _, i1c, i2c = componentes(ic)
    v0c, v1c, _ = componentes(vc)
    return {
        'I0 [A]': i0,
        'I1 [A]': i1,
        'I2 [A]': i2,
        'desbalance |I2|/|I1|': abs(i2) / abs(i1),
        'S por secuencia positiva [VA]': 3 * v[0] * i1.conjugate(),
        'I1 con el neutro cortado [A]': i1c,
        'I2 con el neutro cortado [A]': i2c,
        'V0 con el neutro cortado [V]': v0c,
        'V1 con el neutro cortado [V]': v1c,
        'I1 de un conjunto abc de 10 A [A]': componentes([10, 10 * a**2, 10 * a])[1],
        'I2 de un conjunto acb de 10 A [A]': componentes([10, 10 * a, 10 * a**2])[2],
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
