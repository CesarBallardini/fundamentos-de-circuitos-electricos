"""Problema de práctica 8.15 (Alexander y Sadiku, 3.ª ed., sección 8.10, p. 352): el dual de tres mallas.

Figura 8.50 (malla 1 abajo a la izquierda, malla 2 arriba, malla 3 abajo a la derecha): la fuente de 2 A en la
malla 1; el capacitor de 0.2 F entre las mallas 1 y 2; el resistor de 5 Ω sólo en la malla 2; el inductor de 4 H
entre las mallas 2 y 3; el resistor de 3 Ω entre las mallas 1 y 3; la fuente de tensión de 20 V (la figura imprime
«2») sólo en la malla 3. El dual (figura 8.51): 2 V en el nodo 1; 0.2 H entre 1 y 2; 1/5 Ω del nodo 2 a tierra;
4 F entre 2 y 3; 1/3 Ω entre 1 y 3; 20 A del nodo 3 a tierra.
Con las fuentes apagadas, el determinante de las mallas 2 y 3 del original, (5 + 1/(0.2s) + 4s)(3 + 4s) − (4s)², y
el de los nodos 2 y 3 del dual, (5 + 1/(0.2s) + 4s)(3 + 4s) − (4s)², multiplicados por s, dan el mismo polinomio.

Respuesta del libro: el circuito de la figura 8.51.
"""

import math
import sys


def polinomio(r_sola, c_compartido, l_compartido, r_compartido):
    """Coeficientes (a, b, c) de s·det = a·s² + b·s + c para dos lazos (o dos nodos) con una rama común.

    Lazo 2: r_sola + 1/(c_compartido·s) + l_compartido·s; lazo 3: r_compartido + l_compartido·s;
    término común: l_compartido·s. En el dual se leen admitancias en lugar de impedancias.
    """
    # (R + 1/(Cs) + Ls)(R3 + Ls) − (Ls)², multiplicado por s
    a = r_sola * l_compartido + l_compartido * r_compartido
    b = r_sola * r_compartido + l_compartido / c_compartido
    c = r_compartido / c_compartido
    return a, b, c


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is, C02, R5, L4, R3, Vs = 2.0, 0.2, 5.0, 4.0, 3.0, 20.0  # A, F, Ω, H, Ω, V: el original
    # El dual: fuente de tensión de Is volts; inductor de C02 henrys; conductancia de R5 siemens;
    # capacitor de L4 faradios; conductancia de R3 siemens; fuente de corriente de Vs amperes.
    dual = {'V': Is, 'L': C02, 'G2': R5, 'C': L4, 'G13': R3, 'I': Vs}
    a, b, c = polinomio(R5, C02, L4, R3)  # mallas 2 y 3 del original (impedancias)
    ad, bd, cd = polinomio(dual['G2'], dual['L'], dual['C'], dual['G13'])  # nodos 2 y 3 del dual (admitancias)
    return {
        'fuente de tensión [V]': dual['V'],
        'inductor [H]': dual['L'],
        'resistor del nodo 2 [Ω]': 1 / dual['G2'],
        'capacitor [F]': dual['C'],
        'resistor entre los nodos 1 y 3 [Ω]': 1 / dual['G13'],
        'fuente de corriente [A]': dual['I'],
        'α del original [Np/s]': b / (2 * a),
        'α del dual [Np/s]': bd / (2 * ad),
        'ω0 del original [rad/s]': math.sqrt(c / a),
        'ω0 del dual [rad/s]': math.sqrt(cd / ad),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
