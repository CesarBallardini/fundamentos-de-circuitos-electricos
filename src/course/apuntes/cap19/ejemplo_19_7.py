"""Ejemplo 19.7 (Alexander y Sadiku, 3.ª ed., sección 19.4, p. 862): parámetros g en s de una T.

Figura 19.28: una T de 1 H (serie, puerto 1), 1 F (serie, puerto 2) y 1 Ω en la rama común. Con la salida abierta, I1 =
V1/(s + 1) y V2 = I1·1 Ω; con la entrada en corto, la salida ve 1/s + s ∥ 1 y el divisor de corriente da I1 = −I2/(s +
1). g22 = 1/s + s/(s + 1) = (s² + s + 1)/[s(s + 1)].

 Respuesta del libro: g11 = 1/(s + 1), g12 = −1/(s + 1), g21 = 1/(s + 1), g22 = (s² + s + 1)/[s(s + 1)] Ω.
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
    d = [1, 1]  # s + 1
    g22 = np.polyadd(d, np.polymul([1, 0], [1, 0]))  # 1/s + s/(s + 1), sobre s(s + 1)
    return {
        'g11(s) [S]': frac_tex([1], d),
        'g12(s)': frac_tex([-1], d),
        'g21(s)': frac_tex([1], d),
        'g22(s) [Ω]': frac_tex(g22, np.polymul([1, 0], d)),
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
