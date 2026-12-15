"""Problema 6.49 (Alexander y Sadiku, 3.ª ed., sección 6.5): red de inductores de 10 mH.

Figura 6.72, todos de 10 mH. Entre el terminal T y la referencia B: T–M, M–B y otra M–T (la rama horizontal
llega a la bajada que sale de T), y dos inductores T–B. M–B en serie con (T–M ∥ M–T) da 5 + 10 = 15 mH, en
paralelo con los dos de T a B.
"""

import sys


def paralelo(*inductancias):
    """Inductancia equivalente de inductores en paralelo."""
    return 1.0 / sum(1.0 / x for x in inductancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    lado = paralelo(10.0, 10.0) + 10.0  # mH
    return {'Leq [mH]': paralelo(lado, 10.0, 10.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
