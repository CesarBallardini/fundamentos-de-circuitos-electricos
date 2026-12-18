"""Problema 3.74 (Alexander y Sadiku, 3.ª ed., sección 3.6): lazos por inspección con valores literales.

Figura 3.118, con valores literales: lazo i1 con R1, R4, R6 y V1 (+ arriba); i2 con R2, R5, V2 (+ arriba) y R4; i3,
abajo, con R6, R8, V3 (+ a la izquierda) y R7; i4 con R3, V4 (+ arriba), R8, V2 y R5. R por inspección, escrita como
texto: en la diagonal, la suma de las resistencias del lazo; fuera, menos la resistencia que comparte con cada
vecino; a la derecha, las fuentes del lazo (suman si la corriente horaria sale por su borne +).
"""

import sys


def ecuacion(k, lazos, fuentes):
    """La LTK del lazo k por inspección, como texto: «(R1 + R4 + R6)i1 − R4i2 − R6i3 = V1»."""
    terminos = []
    for j in sorted(lazos):
        if j == k:
            terminos.append(('+', f'({" + ".join(lazos[k])})i{k}'))
        else:
            terminos += [('−', f'{r}i{j}') for r in lazos[k] if r in lazos[j]]
    signo, texto = terminos[0]
    texto = texto if signo == '+' else '−' + texto
    for signo, termino in terminos[1:]:
        texto += f' {signo} {termino}'
    return f'{texto} = {fuentes[k]}'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    lazos = {1: ['R1', 'R4', 'R6'], 2: ['R2', 'R4', 'R5'], 3: ['R6', 'R7', 'R8'], 4: ['R3', 'R5', 'R8']}
    fuentes = {1: 'V1', 2: '−V2', 3: 'V3', 4: 'V2 − V4'}  # subidas de tensión en el sentido horario de cada lazo
    return {f'lazo {k}': ecuacion(k, lazos, fuentes) for k in lazos}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
