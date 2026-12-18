"""Problema 7.61 (Alexander y Sadiku, 3.ª ed., sección 7.6): una fuente de corriente que cambia de valor.

La fuente is pasa de 5 A a 10 A en t = 0; está en paralelo con 4 Ω y con el inductor de 0.5 H (corriente i,
tensión v). Antes, el inductor en cortocircuito toma los 5 A y v = 0; después la corriente va hacia 10 A con
τ = L/R = 0.5/4 s, y v = L di/dt.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0, i_inf = 5.0, 10.0
    tau = 0.5 / 4.0
    v0 = 0.5 * (i_inf - i0) / tau  # L di/dt en 0+
    k = 1.0 / tau
    return {
        'i, t < 0 [A]': i0,
        'v, t < 0 [V]': 0.0,
        'τ [s]': tau,
        'i(0+) [A]': i0,
        'i(∞) [A]': i_inf,
        'i(t) [A]': f'${i_inf:.4g} - {i_inf - i0:.4g}e^{{-{k:.4g}t}}$',
        'v(t), t > 0 [V]': f'${v0:.4g}e^{{-{k:.4g}t}}$',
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
