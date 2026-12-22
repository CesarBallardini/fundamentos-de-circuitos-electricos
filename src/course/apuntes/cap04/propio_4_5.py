"""Ejemplo propio 4.5 (apuntes del capítulo 4, sección 4.6): equivalente de una red vista desde una barra.

Generador A (250 V, 0.5 Ω) en la barra 1 y generador B (240 V, 1 Ω) en la barra 2; líneas 1-3 de 0.5 Ω y 2-3 de
1 Ω; carga RL = 10 Ω en la barra 3.

Planteo: desde la barra 3, dos fuentes reales en paralelo (250 V con 1 Ω y 240 V con 2 Ω): IN por superposición,
RTh = 1 ∥ 2, VTh = IN·RTh; con la carga, (4.8); con la línea 1-3 abierta, sólo la rama de B.

Resultado de los apuntes: IN = 370 A, RTh = 0.6667 Ω, VTh = 246.67 V, Scc = 91.27 kW, V3 = 231.25 V,
IL = 23.125 A, PL = 5.348 kW; sin la línea 1-3, RTh = 2 Ω, VTh = 240 V, IN = 120 A, V3 = 200 V.
"""

import sys

import numpy as np


def resolver():
    """Los equivalentes en la barra 3, con la carga y sin la línea 1-3, con la unidad en la clave."""
    i_n = 250 / (0.5 + 0.5) + 240 / (1 + 1)  # A, cada rama descarga su fuente sobre el corto
    r_th = 1 / (1 / 1 + 1 / 2)  # Ω
    v_th = i_n * r_th
    v3 = v_th * 10 / (r_th + 10)
    # Comprobación con la red completa: barras 1, 2 y 3.
    # fmt: off
    G = np.array([[1/0.5 + 1/0.5, 0,         -1/0.5],
                  [0,             1/1 + 1/1, -1/1],
                  [-1/0.5,       -1/1,        1/0.5 + 1/1 + 1/10]])
    # fmt: on
    v1, v2, v3_nodal = np.linalg.solve(G, np.array([250 / 0.5, 240 / 1, 0.0]))
    return {
        'IN [A]': i_n,
        'RTh [Ω]': r_th,
        'VTh [V]': v_th,
        'Scc [kW]': v_th * i_n / 1e3,
        'V3 [V]': v3,
        'IL [A]': v3 / 10,
        'PL [kW]': v3**2 / 10 / 1e3,
        'v1 [V]': v1,
        'v2 [V]': v2,
        'V3 nodal [V]': v3_nodal,
        'RTh sin 1-3 [Ω]': 1 + 1,
        'VTh sin 1-3 [V]': 240.0,
        'IN sin 1-3 [A]': 240 / (1 + 1),
        'V3 sin 1-3 [V]': 240 * 10 / (2 + 10),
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
