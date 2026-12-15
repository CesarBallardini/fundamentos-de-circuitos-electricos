"""Problema 3.33 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos circuitos dibujados con un cruce.

Figura 3.82, dos circuitos dibujados con un cruce. a) Nodos A (esquina superior izquierda), B (conductor superior a
la derecha del 1 Ω, con el lateral derecho), C (conductor inferior izquierdo) y D (pie del 5 Ω): 1 Ω A–B, 3 Ω A–D,
2 Ω A–C, 4 Ω B–C, 5 Ω B–D, 6 Ω C–D y la fuente de 2 A entre C y B. b) Cuatro esquinas a, b, c, d (en sentido
horario desde arriba a la izquierda): 12 V a–d, 3 Ω a–b, 2 Ω b–c, 1 Ω d–c y las diagonales 4 Ω a–c y 5 Ω b–d.

Todo grafo de 4 nodos es plano: basta llevar una rama fuera del contorno para quitar el cruce. El redibujo se da
por sus caras (cada una, con los elementos de su contorno); se comprueba con la fórmula de Euler.
"""

import sys


def texto_caras(caras):
    """Caras de un dibujo plano como texto: «{1 Ω, 5 Ω, 3 Ω}, {…}», cada una con los elementos de su contorno."""
    return ', '.join('{' + ', '.join(cara) + '}' for cara in caras)


def dibujo_plano(inciso, ramas, caras):
    """Respuesta de un inciso: si el redibujo es plano, cuántos lazos tiene, sus lazos y su contorno exterior.

    ramas: {elemento: (nodo, nodo)}; caras: las caras del redibujo sin cruces, la última es el contorno exterior.
    Un dibujo plano cumple la fórmula de Euler, nodos − ramas + caras = 2, y sus lazos son ramas − nodos + 1.
    """
    nodos = {n for par in ramas.values() for n in par}
    euler = len(nodos) - len(ramas) + len(caras)
    return {
        f'{inciso}) plano': 'sí' if euler == 2 else 'no',
        f'{inciso}) lazos': len(ramas) - len(nodos) + 1,
        f'{inciso}) lazos del redibujo': texto_caras(caras[:-1]),
        f'{inciso}) contorno exterior': texto_caras(caras[-1:]),
    }


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ramas_a = {
        '1 Ω': ('A', 'B'), '3 Ω': ('A', 'D'), '2 Ω': ('A', 'C'), '4 Ω': ('B', 'C'), '5 Ω': ('B', 'D'),
        '6 Ω': ('C', 'D'), '2 A': ('C', 'B'),
    }  # fmt: skip
    caras_a = [
        ['1 Ω', '5 Ω', '3 Ω'], ['4 Ω', '6 Ω', '5 Ω'], ['2 Ω', '3 Ω', '6 Ω'], ['4 Ω', '2 A'], ['1 Ω', '2 A', '2 Ω'],
    ]  # fmt: skip
    ramas_b = {
        '12 V': ('a', 'd'), '3 Ω': ('a', 'b'), '2 Ω': ('b', 'c'), '1 Ω': ('d', 'c'), '4 Ω': ('a', 'c'),
        '5 Ω': ('b', 'd'),
    }  # fmt: skip
    caras_b = [['3 Ω', '5 Ω', '12 V'], ['2 Ω', '1 Ω', '5 Ω'], ['4 Ω', '12 V', '1 Ω'], ['3 Ω', '2 Ω', '4 Ω']]
    return {**dibujo_plano('a', ramas_a, caras_a), **dibujo_plano('b', ramas_b, caras_b)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
