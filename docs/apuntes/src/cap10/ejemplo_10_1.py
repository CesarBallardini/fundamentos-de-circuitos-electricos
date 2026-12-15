"""Ejemplo 10.1 (Alexander y Sadiku, 3.ª ed., sección 10.2, pp. 414–415): análisis nodal con una fuente dependiente.

Circuito de la figura 10.1, con ω = 4 rad/s: fuente de 20 cos 4t V (nodo s), 10 Ω entre s y el nodo 1,
capacitor de 0.1 F del nodo 1 a tierra (su corriente es ix), inductor de 1 H entre los nodos 1 y 2, fuente de
corriente dependiente 2ix que entra en el nodo 2 e inductor de 0.5 H del nodo 2 a tierra.

Planteo nodal modificado con fasores (valores de pico, referencia coseno): incógnitas Vs, V1, V2 y la corriente IV
de la fuente (de + a −, por dentro). La fuente dependiente aporta −2·jωC·V1 a la fila del nodo 2: la matriz deja de
ser simétrica. La suma de las potencias complejas absorbidas por los seis elementos es cero.

Respuesta del libro: V1 = 18.97∠18.43° V, V2 = 13.91∠198.3° V (errata: 13.91∠−161.57° V),
ix = 7.59 cos(4t + 108.4°) A.
"""

import cmath
import math
import sys

import numpy as np


def numero(x):
    """El número x con 4 cifras significativas, como lo escribe KaTeX (una potencia de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return rf'{mantisa}\times 10^{{{int(exponente)}}}'
    return texto


def coseno(fasor, omega):
    """El término |X|cos(ωt + ∠X) del fasor X (valor pico, referencia coseno), en KaTeX."""
    if omega == 1:
        variable = 't'
    elif omega >= 1e4 and math.log10(omega).is_integer():
        variable = f'10^{{{int(math.log10(omega))}}}t'
    else:
        variable = f'{numero(omega)}t'
    fase = math.degrees(cmath.phase(fasor))
    fase = 180.0 if fase <= -180.0 + 1e-9 else round(fase, 10)  # el ángulo en (−180°, 180°]
    if abs(fase) >= 1e-9:
        signo = '-' if fase < 0 else '+'
        variable = rf'{variable} {signo} {numero(abs(fase))}^\circ'
    amplitud = numero(abs(fasor))
    return rf'{"" if amplitud == "1" else amplitud}\cos({variable})'


def senoide(*terminos, constante=0.0):
    """La función del tiempo constante + Σ|X|cos(ωt + ∠X) en KaTeX, entre signos de dólar; terminos: (X, ω)."""
    partes = [numero(constante)] if abs(constante) > 1e-12 else []
    partes += [coseno(x, omega) for x, omega in terminos if abs(x) > 1e-12]
    return '$' + ' + '.join(partes) + '$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 4.0  # rad/s
    y_r = 1 / 10
    y_c = 1j * w * 0.1  # capacitor de 0.1 F: −j2.5 Ω
    y_l1 = 1 / (1j * w * 1.0)  # inductor de 1 H: j4 Ω
    y_l2 = 1 / (1j * w * 0.5)  # inductor de 0.5 H: j2 Ω
    # fmt: off
    #              Vs     V1                    V2            IV
    A = np.array([[y_r,  -y_r,                  0,            1],   # nodo s
                  [-y_r,  y_r + y_c + y_l1,    -y_l1,         0],   # nodo 1
                  [0,    -y_l1 - 2 * y_c,       y_l1 + y_l2,  0],   # nodo 2: entra 2Ix = 2·jωC·V1
                  [1,     0,                    0,            0]])  # fuente: Vs = 20∠0°
    # fmt: on
    Vs, V1, V2, IV = np.linalg.solve(A, np.array([0, 0, 0, 20]))
    Ix = y_c * V1
    # Potencia compleja absorbida, S = ½·V·I* (fasores de pico), con la convención pasiva.
    S = [
        0.5 * (Vs - V1) * np.conj(y_r * (Vs - V1)),  # R 10 Ω
        0.5 * V1 * np.conj(Ix),  # C 0.1 F
        0.5 * (V1 - V2) * np.conj(y_l1 * (V1 - V2)),  # L 1 H
        0.5 * V2 * np.conj(y_l2 * V2),  # L 0.5 H
        0.5 * Vs * np.conj(IV),  # fuente de 20 V: IV entra por su +
        0.5 * (0 - V2) * np.conj(2 * Ix),  # fuente 2Ix: su corriente va de tierra al nodo 2
    ]
    suma = complex(sum(S))
    suma = complex(round(suma.real, 9) + 0.0, round(suma.imag, 9) + 0.0)  # sin el ruido de redondeo (ni −0)
    return {
        'V1 [V]': V1,
        'V2 [V]': V2,
        'Ix [A]': Ix,
        'ix(t) [A]': senoide((Ix, w)),
        'suma de potencias complejas absorbidas [VA]': suma,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
