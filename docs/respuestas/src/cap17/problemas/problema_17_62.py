"""Problema 17.62 (Alexander y Sadiku, 3.ª ed., sección 17.6): serie a partir de espectros con fases de ±90°.

Las gráficas dan la cd, 12, y An = 10, 8, 5 y 3 en 2ω0, 4ω0, 6ω0 y 8ω0, con fases de 90° y −90° alternadas.
v = A0 + Σ An cos(nω0t + φn), y con cos(x ± 90°) = ∓sen x queda una suma de senos. La parte alterna es impar, pero
la cd rompe la simetría. Las respuestas son expresiones: el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) v(t)': '12 + 10 cos(2ω0t + 90°) + 8 cos(4ω0t − 90°) + 5 cos(6ω0t + 90°) + 3 cos(8ω0t − 90°)',
        'a) en senos': '12 − 10 sen 2ω0t + 8 sen 4ω0t − 5 sen 6ω0t + 3 sen 8ω0t',
        'b)': 'ni par ni impar: la parte alterna es impar, pero la cd de 12 rompe la simetría',
    }


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
