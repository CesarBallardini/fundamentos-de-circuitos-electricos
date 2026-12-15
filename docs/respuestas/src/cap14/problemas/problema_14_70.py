"""Problema 14.70 (Alexander y Sadiku, 3.ª ed., sección 14.8): pasabajas Sallen-Key de ganancia unitaria.

R1 de la entrada al nodo a; R2 de a a b; C2 de b a tierra; C1 de a a la salida, y un seguidor en b (Vo = Vb). En
b: Va = Vb(1 + sR2C2); en a: (Vi − Va)/R1 = (Va − Vb)/R2 + sC1(Va − Vo). Despejando,
H = 1/(s²R1R2C1C2 + s(R1 + R2)C2 + 1), que se escribe como texto; H(0) es el cociente de los términos
independientes y H(∞) = 0 porque el numerador tiene menor grado: un pasabajas de segundo orden.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) H(s)': r'$\frac{1}{s^{2}R_1R_2C_1C_2 + s(R_1 + R_2)C_2 + 1}$',
        'b) H(0) y H(∞)': [1 / 1, 0.0],
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()
