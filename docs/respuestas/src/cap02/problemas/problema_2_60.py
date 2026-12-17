"""Problema 2.60 (Alexander y Sadiku, 3.ª ed., sección 2.8): las tres lámparas en paralelo.

Las tres lámparas del problema 2.59 en paralelo con 100 V. Sus resistencias se obtienen del problema 2.59: con la
corriente en serie, I = 1.2 A, R = p/I²; en paralelo cada una recibe 100 V e I = 100/R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i_serie = (30.0 + 40.0 + 50.0) / 100.0  # corriente del problema 2.59
    resultado = {}
    for p in (30.0, 40.0, 50.0):
        R = p / i_serie**2
        resultado[f'I {p:g} W [A]'] = 100.0 / R
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
