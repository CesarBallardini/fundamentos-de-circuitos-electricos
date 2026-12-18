"""Problema 8.15 (Alexander y Sadiku, 3.ª ed., sección 8.3): R, L y C a partir de las respuestas.

En un RLC serie, vC = 30 − 10e^(−20t) + 30e^(−10t) V e iL = 40e^(−20t) − 60e^(−10t) mA. Como iL = C·dvC/dt, cada
exponencial da C: 40 mA = C·(−20)·(−10 V). Las raíces −20 y −10 cumplen s1 + s2 = −R/L y s1·s2 = 1/(LC).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s1, s2 = -20.0, -10.0  # 1/s
    C = 40e-3 / (-10.0 * s1)  # F: 40e^(−20t) mA = C·d(−10e^(−20t))/dt
    L = 1 / (s1 * s2 * C)  # H
    R = -(s1 + s2) * L  # Ω
    return {'R [Ω]': R, 'L [H]': L, 'C [µF]': C * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
