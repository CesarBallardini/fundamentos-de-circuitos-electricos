"""Problema 14.66 (Alexander y Sadiku, 3.ª ed., sección 14.8): filtro con las dos entradas del amplificador.

R1 de vs a la entrada inversora, R3 y R4 dividen vs en la no inversora y R2 en paralelo con C realimenta. Con
V(+) = k·vs, k = R4/(R3 + R4), el nodo inversor da (vs − V+)/R1 + (vo − V+)(1/R2 + sC) = 0, que lleva a la
expresión del enunciado: H(∞) = k y H(0) = k(1 − R2R3/(R1R4)).
b) Pasaaltas: H(0) = 0, es decir R1R4 = R2R3. c) Pasabajas: H(∞) = 0, es decir k = 0: R4 = 0 (o R3 → ∞); la
entrada no inversora queda a tierra y H = −(R2/R1)/(1 + sR2C). Las respuestas se escriben como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) H(s)': r'$\frac{R_4}{R_3 + R_4}\cdot\frac{s + (1/R_1C)(R_1/R_2 - R_3/R_4)}{s + 1/R_2C}$',
        'b) pasaaltas si': '$R_1R_4 = R_2R_3$',
        'c) pasabajas si': r'$R_4 = 0$ (o $R_3 \to \infty$)',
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
