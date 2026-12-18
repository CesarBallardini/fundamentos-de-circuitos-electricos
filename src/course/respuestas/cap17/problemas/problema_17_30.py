"""Problema 17.30 (Alexander y Sadiku, 3.ª ed., sección 17.3): los cn de las funciones pares e impares.

cn = (1/T)∫f(cos nω0t − j sen nω0t)dt sobre un período centrado en el origen. Si f es par, f·sen es impar y
su integral se anula, y f·cos es par (el doble de la integral sobre medio intervalo); si f es impar, al revés. Las
respuestas son fórmulas: el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) f par': r'$c_n = \dfrac1T\displaystyle\int_{-T/2}^{T/2} f\cos n\omega_0t\,dt = \dfrac2T\int_0^{T/2}'
        r' f\cos n\omega_0t\,dt$',
        'b) f impar': r'$c_n = -\dfrac{j}{T}\displaystyle\int_{-T/2}^{T/2} f\,\text{sen}\,n\omega_0t\,dt = '
        r'-\dfrac{j2}{T}\int_0^{T/2} f\,\text{sen}\,n\omega_0t\,dt$',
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
