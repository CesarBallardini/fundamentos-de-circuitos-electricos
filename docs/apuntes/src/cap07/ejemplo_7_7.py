"""Ejemplo 7.7 (Alexander y Sadiku, 3.ª ed., sección 7.4, pp. 270–272): un diente de sierra con rampas y escalones.

Figura 7.35: la tensión sube en línea recta de 0 a 10 V entre t = 0 y t = 2 s (pendiente 5 V/s) y cae a cero en
t = 2. Una rampa 5r(t) arranca la subida, otra −5r(t − 2) anula la pendiente en t = 2 y un escalón −10u(t − 2)
deshace el salto. Se evalúa la expresión en la subida y después del diente.

Respuesta del libro: v(t) = 5r(t) − 5r(t − 2) − 10u(t − 2).
"""

import sys

import numpy as np


def u(t):
    """Escalón unitario: 1 para t ≥ 0 y 0 antes."""
    return np.where(np.asarray(t, dtype=float) >= 0, 1.0, 0.0)


def r(t):
    """Rampa unitaria: t para t ≥ 0 y 0 antes."""
    t = np.asarray(t, dtype=float)
    return t * u(t)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    m, T = 5.0, 2.0  # pendiente [V/s] y duración [s]

    def v(t):
        return m * r(t) - m * r(t - T) - m * T * u(t - T)

    return {
        'v(t) [V]': f'${m:g}r(t) - {m:g}r(t-{T:g}) - {m * T:g}u(t-{T:g})$',
        'v(1) [V]': float(v(1.0)),
        'v(3) [V]': float(v(3.0)),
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
