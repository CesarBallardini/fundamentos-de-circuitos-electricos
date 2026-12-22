"""Problema de práctica 6.6 (Alexander y Sadiku, 3.ª ed., sección 6.3, p. 225): capacitancia equivalente.

Figura 6.17: desde el terminal superior, 50 µF en paralelo con 70 µF llevan a un nodo m; de m bajan 20 µF al
conductor inferior y sale una rama de 60 µF en serie con 120 µF que también cierra contra él.

Respuesta del libro: 40 µF.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""

    def serie(a, b):
        return a * b / (a + b)

    Cp1 = 50.0 + 70.0  # µF, paralelo de la entrada
    Cs = serie(60.0, 120.0)  # µF, rama lateral
    Cp2 = 20.0 + Cs  # µF
    return {'Cp1 [µF]': Cp1, 'Cs [µF]': Cs, 'Cp2 [µF]': Cp2, 'Ceq [µF]': serie(Cp1, Cp2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
