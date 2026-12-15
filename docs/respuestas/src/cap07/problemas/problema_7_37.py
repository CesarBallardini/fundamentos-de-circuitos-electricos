"""Problema 7.37 (Alexander y Sadiku, 3.ª ed., sección 7.4): circuito descrito por su ecuación diferencial.

4 dv/dt + v = 10 con v(0) = 2. Escrita como τ dv/dt + v = v(∞), τ = 4 s y v(∞) = 10 V;
v(t) = v(∞) + [v(0) − v(∞)]e^(−t/τ).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tau, v_inf, v0 = 4.0, 10.0, 2.0
    return {
        'a) τ [s]': tau,
        'b) v(∞) [V]': v_inf,
        'c) v(t) [V]': f'${v_inf:.4g} - {v_inf - v0:.4g}e^{{-t/{tau:.4g}}}$',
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
