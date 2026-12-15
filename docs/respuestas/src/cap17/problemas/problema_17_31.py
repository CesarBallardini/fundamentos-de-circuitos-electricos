"""Problema 17.31 (Alexander y Sadiku, 3.ª ed., sección 17.3): escalamiento en el tiempo h(t) = f(αt).

f(αt) = a0 + Σ[an cos(nω0αt) + bn sen(nω0αt)]: los coeficientes no cambian y la frecuencia fundamental se
multiplica por α (el período se divide por α). Vale para α > 0. Las respuestas son expresiones: el programa las
escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {"a'n": 'an', "b'n": 'bn', "ω'0": 'α·ω0'}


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
