"""Problema 2.77 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): resistencias con resistores normalizados.

Se buscan 5 Ω, 311.8 Ω, 40 kΩ y 52.32 kΩ combinando en serie y en paralelo resistores de 1.8 Ω, 20 Ω,
300 Ω, 24 kΩ y 56 kΩ, con la menor cantidad posible. Una búsqueda exhaustiva forma todas las combinaciones
serie-paralelo de 1, 2, … resistores y se detiene en la menor cantidad que alcanza cada meta; cada respuesta es
una combinación con ese número mínimo. Hay otras con el mismo número.
"""

import itertools
import sys

VALORES = (1.8, 20.0, 300.0, 24e3, 56e3)


def minimo_de_resistores(meta, maximo=5):
    """La menor cantidad de resistores cuya combinación serie-paralelo da la meta (búsqueda exhaustiva)."""
    niveles = {1: {round(v, 9) for v in VALORES}}
    for n in range(1, maximo + 1):
        if n > 1:
            niveles[n] = set()
            for k in range(1, n // 2 + 1):
                for a, b in itertools.product(niveles[k], niveles[n - k]):
                    niveles[n] |= {round(a + b, 9), round(a * b / (a + b), 9)}
        if round(meta, 9) in niveles[n]:
            return n
    return None


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Una combinación con el mínimo de resistores para cada meta, y el valor que da.
    combinaciones = {
        'a) 5 Ω': ('20 ∥ 20 ∥ 20 ∥ 20', par(20.0, 20.0, 20.0, 20.0), 5.0),
        'b) 311.8 Ω': ('300 + 1.8 + 20 ∥ 20', 300.0 + 1.8 + par(20.0, 20.0), 311.8),
        'c) 40 kΩ': ('24k + 24k ∥ (24k + 24k)', 24e3 + par(24e3, 24e3 + 24e3), 40e3),
        'd) 52.32 kΩ': ('56k ∥ 56k + 24k + 300 + 20', par(56e3, 56e3) + 24e3 + 300.0 + 20.0, 52.32e3),
    }
    resultado = {}
    for clave, (texto, valor, meta) in combinaciones.items():
        if abs(valor - meta) > 1e-9 * meta:
            raise ValueError(f'{texto} no da {meta}')
        resultado[clave] = f'{texto} ({minimo_de_resistores(meta)} resistores)'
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
