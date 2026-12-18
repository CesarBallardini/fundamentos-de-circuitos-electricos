"""Problema 1.7 (Alexander y Sadiku, 3.ª ed., sección 1.3): corriente correspondiente a una carga triangular.

Figura 1.24: la carga sube de 0 a 50 C entre 0 y 2 s, baja a −50 C en 6 s y vuelve a 0 en 8 s. La corriente es
la pendiente de cada tramo, constante por tramos: una onda cuadrada. El problema pide el gráfico; se da la corriente
de cada tramo, que lo define.
"""

import sys

T = [0.0, 2.0, 6.0, 8.0]  # quiebres de q(t), s
Q = [0.0, 50.0, -50.0, 0.0]  # carga en cada quiebre, C


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tramos = []
    for k in range(len(T) - 1):
        i = (Q[k + 1] - Q[k]) / (T[k + 1] - T[k])  # pendiente del tramo, A
        tramos.append(f'{i:g} A en {T[k]:g} < t < {T[k + 1]:g} s')
    return {'i(t)': ', '.join(tramos)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
