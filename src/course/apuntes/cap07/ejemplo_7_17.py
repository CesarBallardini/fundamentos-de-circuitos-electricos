"""Ejemplo 7.17 (Alexander y Sadiku, 3.ª ed., sección 7.8, pp. 289–290): respuesta de escalón de un RL, simulada.

Figura 7.63: una fuente de 6 A en paralelo con 2 Ω se conecta, al cerrar el interruptor en t = 0, a la serie de
4 Ω y 3 H (i). El inductor parte sin corriente; en régimen el divisor de corriente le da 6·2/(2 + 4) A, y con
la fuente apagada ve 2 + 4 Ω.

Respuesta del libro: i(t) = 2(1 − e^(−2t)) A, la curva de la simulación.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i_inf = 6.0 * 2.0 / (2.0 + 4.0)
    tau = 3.0 / (2.0 + 4.0)
    return {'i(∞) [A]': i_inf, 'τ [s]': tau, 'i(t) [A]': f'${i_inf:.4g}(1 - e^{{-{1 / tau:.4g}t}})$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
