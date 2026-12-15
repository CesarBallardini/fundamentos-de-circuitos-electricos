"""Ejemplo 7.16 (Alexander y Sadiku, 3.ª ed., sección 7.7, p. 288): capacitor en la salida de un amplificador inversor.

Figura 7.59: un inversor con R1 = 20 kΩ y Rf = 50 kΩ recibe vi = 2u(t) V; su salida alimenta, por R2 = 10 kΩ, el
nodo vo, con R3 = 10 kΩ y C = 2 µF a tierra. La salida ideal es una fuente de −(50/20)·vi; visto desde el
capacitor, V_Th es el divisor R3/(R2 + R3) de esa tensión y R_Th = R2 ∥ R3 (la salida es un cortocircuito para
la Thevenin). El capacitor parte descargado: vo = V_Th(1 − e^(−t/τ)).

Respuesta del libro: vo(t) = 2.5(e^(−100t) − 1)u(t) V.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v_salida = -50e3 / 20e3 * 2.0  # salida del inversor para t > 0
    V_Th = v_salida * 10e3 / (10e3 + 10e3)
    R_Th = par(10e3, 10e3)
    tau = R_Th * 2e-6
    return {
        'V_Th [V]': V_Th,
        'R_Th [kΩ]': R_Th / 1e3,
        'τ [s]': tau,
        'vo(t) [V]': f'${-V_Th:.4g}(e^{{-{1 / tau:.4g}t}} - 1)u(t)$',
        'vo(∞) [V]': V_Th,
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
