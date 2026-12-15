"""Problema 6.27 (Alexander y Sadiku, 3.ª ed., sección 6.3): extremos de las combinaciones de cuatro capacitores.

Cuatro capacitores de 4 µF combinados en serie y en paralelo. Se generan todas las combinaciones serie-paralelo
(una combinación de n capacitores es una de k en serie o en paralelo con una de n − k) y se toman la menor y la
mayor: la serie de los cuatro (C/4) y el paralelo (4C).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""

    def combinaciones(n):
        """Capacitancias (µF) de todas las combinaciones serie-paralelo de n capacitores de 4 µF."""
        if n == 1:
            return {4.0}
        valores = set()
        for k in range(1, n):
            for a in combinaciones(k):
                for b in combinaciones(n - k):
                    valores |= {round(a + b, 12), round(a * b / (a + b), 12)}
        return valores

    todas = combinaciones(4)
    return {'mínimo [µF]': min(todas), 'máximo [µF]': max(todas)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
