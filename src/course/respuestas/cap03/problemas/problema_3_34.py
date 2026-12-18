"""Problema 3.34 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): otros dos circuitos con cruces.

Figura 3.83, otros dos circuitos con cruces. a) Nodos A (arriba a la izquierda, con el arranque de la diagonal),
E (entre el 1 Ω y la fuente), B (esquina superior derecha), C (conductor inferior izquierdo) y D (esquina inferior
derecha): 1 Ω A–E, 10 V E–C, 2 Ω A–B, 3 Ω B–D, 4 Ω C–D, 7 Ω E–B, 5 Ω B–C y 6 Ω A–D. b) Nodos A (lado izquierdo,
sobre el 1 Ω), B (lado derecho, con el 8 Ω, el 3 Ω y la fuente), M (unión 5 Ω–4 Ω–7 Ω), C (abajo a la izquierda)
y D (abajo a la derecha): 8 Ω A–B, 5 Ω A–M, 4 Ω M–B, 7 Ω M–C, 6 Ω A–D, 1 Ω A–C, 2 Ω C–D, 3 Ω B–D y 4 A de C a B.

a) es una rueda: B al centro y A–E–C–D en el contorno. b) es un K5 sin la rama M–D: triángulo A–B–C con M adentro
y D afuera. Con 5 nodos, sólo el K5 completo no es plano. Cada redibujo se da por sus caras y se comprueba con la
fórmula de Euler.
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
        '1 Ω': ('A', 'E'), '10 V': ('E', 'C'), '2 Ω': ('A', 'B'), '3 Ω': ('B', 'D'), '4 Ω': ('C', 'D'),
        '7 Ω': ('E', 'B'), '5 Ω': ('B', 'C'), '6 Ω': ('A', 'D'),
    }  # fmt: skip
    caras_a = [
        ['1 Ω', '7 Ω', '2 Ω'], ['10 V', '5 Ω', '7 Ω'], ['4 Ω', '3 Ω', '5 Ω'], ['6 Ω', '2 Ω', '3 Ω'],
        ['1 Ω', '10 V', '4 Ω', '6 Ω'],
    ]  # fmt: skip
    ramas_b = {
        '8 Ω': ('A', 'B'), '5 Ω': ('A', 'M'), '4 Ω': ('M', 'B'), '7 Ω': ('M', 'C'), '6 Ω': ('A', 'D'),
        '1 Ω': ('A', 'C'), '2 Ω': ('C', 'D'), '3 Ω': ('B', 'D'), '4 A': ('C', 'B'),
    }  # fmt: skip
    caras_b = [
        ['8 Ω', '4 Ω', '5 Ω'], ['4 A', '7 Ω', '4 Ω'], ['1 Ω', '5 Ω', '7 Ω'], ['8 Ω', '3 Ω', '6 Ω'],
        ['4 A', '2 Ω', '3 Ω'], ['1 Ω', '6 Ω', '2 Ω'],
    ]  # fmt: skip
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
