"""Ejemplo 4.6 (Alexander y Sadiku, 3.ª ed., sección 4.4, p. 137): reducción por transformación de fuentes.

Figura 4.17: a la izquierda, un resistor de 4 Ω y una fuente de 3 A que apunta hacia abajo, en paralelo; un
resistor de 2 Ω los une con el nodo de vo, del que baja un resistor de 8 Ω; un resistor de 3 Ω llega a la fuente de
12 V (+ arriba). Transformaciones: 3 A ∥ 4 Ω pasa a 12 V (+ abajo) en serie con 4 Ω, que con el 2 Ω es −12 V en serie
con 6 Ω, es decir −2 A ∥ 6 Ω; la fuente de 12 V con 3 Ω pasa a 4 A ∥ 3 Ω. Queda 2 A sobre 6 ∥ 3 ∥ 8 Ω.

Respuesta del libro: i = 0.4 A por el resistor de 8 Ω, vo = 3.2 V.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    i_izquierda = -12.0 / (4.0 + 2.0)  # 3 A ∥ 4 Ω → 12 V (+ abajo) con 4 Ω; más 2 Ω → −2 A ∥ 6 Ω
    i_derecha = 12.0 / 3.0  # 12 V con 3 Ω → 4 A ∥ 3 Ω
    r = 1.0 / (1.0 / 6.0 + 1.0 / 3.0)  # 6 ∥ 3 = 2 Ω
    i = (i_izquierda + i_derecha) * r / (r + 8.0)  # divisor de corriente entre 2 Ω y 8 Ω
    return {'i [A]': i, 'vo [V]': 8.0 * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
