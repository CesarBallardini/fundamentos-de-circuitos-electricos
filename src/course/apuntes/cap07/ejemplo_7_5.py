"""Ejemplo 7.5 (Alexander y Sadiku, 3.ª ed., sección 7.3, pp. 264–265): variables que saltan y variables que no.

Figura 7.19: 10 V y 2 Ω llegan al nodo a, del que baja un interruptor que se cierra en t = 0; de a, 3 Ω (vo, + a
la izquierda) llevan al nodo b, con 6 Ω (io) y el inductor de 2 H (i) a tierra. Antes, el inductor es un
cortocircuito: i(0) = 10/(2 + 3) A, vo = 3i, io = 0. Al cerrar, a queda a tierra y el inductor ve 3 ∥ 6 Ω; su
tensión es vb = L di/dt, vo = −vb e io = vb/6.

Respuesta del libro: i(t) = 2e^(−t) A, vo(t) = 4e^(−t) V, io(t) = −(2/3)e^(−t) A para t > 0; antes, i = 2 A, vo = 6
V, io = 0.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 2.0  # H
    i0 = 10.0 / (2.0 + 3.0)  # antes: inductor en cortocircuito, sin corriente en 6 Ω
    vo_antes, io_antes = 3.0 * i0, 0.0
    tau = L / par(3.0, 6.0)
    vb0 = -par(3.0, 6.0) * i0  # tensión del inductor en 0+: la corriente i vuelve por 3 ∥ 6 Ω
    vo0, io0 = -vb0, vb0 / 6.0
    k = 1.0 / tau
    return {
        'i(0) [A]': i0,
        'vo(0−) [V]': vo_antes,
        'io(0−) [A]': io_antes,
        'τ [s]': tau,
        'i(t) [A]': f'${i0:.4g}e^{{-{k:.4g}t}}$'.replace('e^{-1t}', 'e^{-t}'),
        'vo(t) [V]': f'${vo0:.4g}e^{{-{k:.4g}t}}$'.replace('e^{-1t}', 'e^{-t}'),
        'io(t) [A]': f'${io0:.4g}e^{{-{k:.4g}t}}$'.replace('e^{-1t}', 'e^{-t}'),
        'vo(0+) [V]': vo0,
        'io(0+) [A]': io0,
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
