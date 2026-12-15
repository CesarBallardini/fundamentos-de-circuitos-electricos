"""Problema 7.40 (Alexander y Sadiku, 3.ª ed., sección 7.5): otros dos circuitos RC con una llave.

a) Una llave de dos vías pasa el capacitor de 3 F (con 2 Ω en serie) de la rama 12 V–3 Ω a una fuente de 4 V. En
cd no circula corriente: v = 12 V antes y 4 V después, y el capacitor ve 2 Ω (la otra fuente es un
cortocircuito): τ = 2·3 s. b) 6 A en paralelo con 2 Ω, unidos al capacitor de 5 F por 4 Ω, con una llave en
paralelo con los 4 Ω. En cd no circula corriente por 4 Ω, así que v = 6 A·2 Ω con la llave abierta o cerrada.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    va0, va_inf, tau_a = 12.0, 4.0, 2.0 * 3.0
    vb = 6.0 * 2.0
    return {
        'a) v, t < 0 [V]': va0,
        'a) τ [s]': tau_a,
        'a) v(t), t > 0 [V]': f'${va_inf:.4g} + {va0 - va_inf:.4g}e^{{-t/{tau_a:.4g}}}$',
        'b) v, t < 0 [V]': vb,
        'b) v(t), t > 0 [V]': f'${vb:.4g}$',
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
