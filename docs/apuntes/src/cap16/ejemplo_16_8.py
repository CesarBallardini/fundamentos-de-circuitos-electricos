"""Ejemplo 16.8 (Alexander y Sadiku, 3.ª ed., sección 16.4, p. 728): transferencia por el método de la escalera.

La fuente entrega Io por 1 Ω a un nodo del que bajan dos ramas: s y 4 Ω en serie (I1), y un capacitor 1/(2s) con
2 Ω (I2), sobre el que se mide Vo. Se pide H = Vo/Io. Por el método de la escalera, con Vo = 1 V:

    I2 = 0.5,   V = I2·(2 + 1/(2s)) = (4s + 1)/(4s),   I1 = V/(s + 4),   Io = I1 + I2,   H = 1/Io

Cada cantidad se representa como un cociente de polinomios.

Respuesta del libro: H(s) = 4s(s + 4)/(2s² + 12s + 1) = (4s² + 16s)/(2s² + 12s + 1).
"""

import sys

import numpy as np


def poli_texto(c):
    """Texto de un polinomio (coeficientes en potencias decrecientes de s): [2, 12, 1] da «2s^2 + 12s + 1»."""
    grado = len(c) - 1
    texto = ''
    for k, x in enumerate(c):
        x = round(float(x), 9) + 0.0
        if x == 0:
            continue
        p = grado - k
        modulo = f'{abs(x):g}'
        cuerpo = modulo if p == 0 else ('' if modulo == '1' else modulo) + ('s' if p == 1 else f's^{p}')
        if not texto:
            texto = '-' + cuerpo if x < 0 else cuerpo
        else:
            texto += (' - ' if x < 0 else ' + ') + cuerpo
    return texto or '0'


def cociente_texto(num, den):
    """«N/D», con paréntesis en los polinomios de más de un término."""
    partes = [poli_texto(c) for c in (num, den)]
    return '/'.join(f'({t})' if ' ' in t else t for t in partes)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i2 = 0.5  # Vo = 1 V sobre 2 Ω
    v_n, v_d = [4.0, 1.0], [4.0, 0.0]  # V = I2·(2 + 1/(2s)) = (4s + 1)/(4s)
    i1_n, i1_d = v_n, np.polymul(v_d, [1.0, 4.0])  # I1 = V/(s + 4)
    io_n, io_d = np.polyadd(i1_n, i2 * i1_d), i1_d  # Io = I1 + I2
    num, den = io_d, io_n  # H = Vo/Io = 1/Io
    return {
        'H(s) [Ω]': cociente_texto(num, den),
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
