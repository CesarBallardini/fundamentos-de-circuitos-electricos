"""Problema de práctica 7.22 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 299): la bobina de encendido.

La bobina de un sistema de encendido (figura 7.78) tiene 20 mH y 5 Ω y se alimenta con 12 V; el interruptor se abre en
2 µs.

Planteo: respuesta escalón RL; la carga se da por completa en 5τ, con τ = L/R; la energía es LI²/2 con I = V/R; en la
apertura la corriente cae linealmente de I a cero y v = L ΔI/Δt.

Respuesta del libro: 20 ms, 57.6 mJ y 24 kV.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L, R, V, dt = 20e-3, 5.0, 12.0, 2e-6
    i_final = V / R
    tau = L / R
    return {
        'I [A]': i_final,
        'τ [ms]': tau * 1e3,
        't carga [ms]': 5.0 * tau * 1e3,
        'w [mJ]': 0.5 * L * i_final**2 * 1e3,
        'v [kV]': L * i_final / dt / 1e3,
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
