"""Problema 19.69 (Alexander y Sadiku, 3.ª ed., sección 19.7): parámetros y en s de dos redes en paralelo.

Figura 19.116: dos redes en paralelo con la línea inferior común. Arriba: 2 Ω, un transformador ideal 2:1 y 1 F en
serie con el secundario; con Vp = 2·Vs e Is = −2·Ip, V1 = 2·I1 + 2·(V2 − I2/s) con I2 = −2·I1, y queda I1 = k·(V1 −
2·V2) con k = s/(2s + 4): y = k·[1, −2; −2, 4]. Abajo: 2 Ω entre los puertos y 1 H del puerto 2 a tierra: y = [0.5,
−0.5; −0.5, 0.5 + 1/s]. En paralelo se suman, con el denominador común 2s + 4 (y s·(2s + 4) para y22).
"""

import sys

import numpy as np


def poli_tex(c):
    """Texto KaTeX de un polinomio de coeficientes en potencias decrecientes: [1, 4, 13] → «s^{2} + 4s + 13»."""
    grado, mayor, texto = len(c) - 1, max(abs(x) for x in c), ''
    for k, x in enumerate(c):
        if abs(x) <= 1e-10 * mayor:
            continue
        potencia = '' if k == grado else ('s' if k == grado - 1 else f's^{{{grado - k}}}')
        modulo = f'{abs(x):.4g}'
        cuerpo = modulo + potencia if modulo != '1' or not potencia else potencia
        texto += ('-' if x < 0 else '') + cuerpo if not texto else f' {"-" if x < 0 else "+"} {cuerpo}'
    return texto or '0'


def frac_tex(num, den):
    """Texto KaTeX de num/den, con el denominador mónico (los dos divididos por su primer coeficiente)."""
    num, den = np.asarray(num, dtype=float) / den[0], np.asarray(den, dtype=float) / den[0]
    if len(den) == 1:
        return f'${poli_tex(num)}$'
    return rf'$\frac{{{poli_tex(num)}}}{{{poli_tex(den)}}}$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    k, kd = [1, 0], [2, 4]  # k = s/(2s + 4)
    y11 = np.polyadd(k, np.polymul([0.5], kd))  # k + 0.5, sobre 2s + 4
    y12 = np.polyadd(np.polymul([-2], k), np.polymul([-0.5], kd))  # −2k − 0.5, sobre 2s + 4
    y22 = np.polyadd(np.polymul(np.polyadd(np.polymul([4], k), np.polymul([0.5], kd)), [1, 0]), kd)  # sobre s(2s + 4)
    return {
        'y11(s) [S]': frac_tex(y11, kd),
        'y12(s) [S]': frac_tex(y12, kd),
        'y21(s) [S]': frac_tex(y12, kd),
        'y22(s) [S]': frac_tex(y22, np.polymul(kd, [1, 0])),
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
