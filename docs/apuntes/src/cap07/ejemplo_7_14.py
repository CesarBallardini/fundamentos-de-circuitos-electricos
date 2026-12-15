"""Ejemplo 7.14 (Alexander y Sadiku, 3.ª ed., sección 7.7, pp. 285–286): capacitor en la entrada de un inversor.

Figura 7.55: el capacitor de 5 µF, cargado a 3 V (+ a la izquierda), va del nodo 1, con 20 kΩ a tierra, a la
entrada inversora, que es tierra virtual; 80 kΩ van de esa entrada a la salida. El capacitor se descarga por los
20 kΩ (τ = 20 kΩ·5 µF), y su corriente C dv/dt pasa entera por los 80 kΩ: vo = −Rf·C dv/dt.

Respuesta del libro: vo(t) = 12e^(−10t) V para t > 0 (v = 3e^(−10t) V).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C, v0, R1, Rf = 5e-6, 3.0, 20e3, 80e3  # F, V, Ω, Ω
    tau = R1 * C
    # v = v0·e^(−t/τ): C dv/dt = −(v0/R1)e^(−t/τ) entra a la tierra virtual y sale por Rf.
    vo0 = -Rf * (-v0 / R1)
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'v(t) [V]': f'${v0:.4g}e^{{-{k:.4g}t}}$',
        'vo(t) [V]': f'${vo0:.4g}e^{{-{k:.4g}t}}$',
        'vo(0+) [V]': vo0,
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
