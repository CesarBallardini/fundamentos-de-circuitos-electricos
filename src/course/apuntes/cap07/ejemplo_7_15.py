"""Ejemplo 7.15 (Alexander y Sadiku, 3.ª ed., sección 7.7, pp. 286–287): capacitor en la realimentación.

Figura 7.57: al cerrar el interruptor en t = 0, 3 V y 10 kΩ alimentan el nodo v1 (20 kΩ a tierra), que va a la
entrada no inversora: v1 = 2 V. La entrada inversora tiene 20 kΩ a tierra y el paralelo de 50 kΩ y 1 µF hasta la
salida. En 0+ el capacitor descargado es un cortocircuito y el circuito es un seguidor; en régimen es un no
inversor de ganancia 1 + 50/20. El capacitor ve sólo los 50 kΩ: τ = 50 kΩ·1 µF.

Respuesta del libro: vo(t) = 7 − 5e^(−20t) V para t > 0.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v1 = 3.0 * 20e3 / (10e3 + 20e3)  # divisor de la entrada
    vo0 = v1  # capacitor descargado: seguidor
    vo_inf = v1 * (1.0 + 50e3 / 20e3)  # capacitor abierto: no inversor
    tau = 50e3 * 1e-6
    return {
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': vo_inf,
        'τ [s]': tau,
        'vo(t) [V]': f'${vo_inf:.4g} - {vo_inf - vo0:.4g}e^{{-{1 / tau:.4g}t}}$',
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
