"""Problema 7.64 (Alexander y Sadiku, 3.ª ed., sección 7.6): tensión en 3 Ω cuando una llave puentea 2 Ω.

10 V (+ arriba) con 6 Ω llegan al nodo N; 3 Ω (vo) van de N al borne negativo M de la fuente; 2 Ω van de M a
tierra, con una llave en paralelo que se cierra en t = 0; 4 H van de N a tierra. Antes, el inductor en serie con
2 Ω queda en paralelo con 3 Ω: la tensión de ese paralelo es 10·(3 ∥ 2)/(6 + 3 ∥ 2) e iL = esa tensión/2. Después
M queda a tierra: el Thevenin visto por el inductor es 10·3/9 V con 6 ∥ 3 Ω, y vo = L di/dt.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v_par = 10.0 * par(3.0, 2.0) / (6.0 + par(3.0, 2.0))
    i0 = v_par / 2.0
    VTh, RTh = 10.0 * 3.0 / 9.0, par(6.0, 3.0)
    i_inf = VTh / RTh
    tau = 4.0 / RTh
    vo0 = 4.0 * (i_inf - i0) / tau  # L di/dt en 0+
    return {'τ [s]': tau, 'vo(0+) [V]': vo0, 'vo(∞) [V]': 0.0, 'vo(t) [V]': f'${vo0:.4g}e^{{-t/{tau:.4g}}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
