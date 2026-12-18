"""Ejemplo 7.6 (Alexander y Sadiku, 3.ª ed., sección 7.4, p. 269): un pulso escrito con escalones y su derivada.

Figura 7.31: un pulso de 10 V que empieza en t = 2 s y termina en t = 5 s. Cada flanco es un escalón con la
altura del salto, y la derivada de un escalón es un impulso del mismo peso. Se comprueba la expresión
evaluándola en un instante dentro del pulso y en otro fuera.

Respuesta del libro: v(t) = 10[u(t − 2) − u(t − 5)] y dv/dt = 10[δ(t − 2) − δ(t − 5)].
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
    A, t1, t2 = 10.0, 2.0, 5.0  # altura [V], subida y bajada [s]

    def v(t):
        return A * (u(t - t1) - u(t - t2))

    return {
        'v(t) [V]': f'${A:g}[u(t-{t1:g}) - u(t-{t2:g})]$',
        'dv/dt [V/s]': rf'${A:g}[\delta(t-{t1:g}) - \delta(t-{t2:g})]$',
        'v(3.5) [V]': float(v(3.5)),
        'v(6) [V]': float(v(6.0)),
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
