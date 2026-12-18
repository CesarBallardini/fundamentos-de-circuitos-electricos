"""Problema 8.30 (Alexander y Sadiku, 3.ª ed., sección 8.5): capacitancia y tipo de respuesta a partir de vC e iL.

La respuesta escalón de un RLC serie es vC = 40 − 10e^(−2000t) − 10e^(−4000t) V e
iL = 3e^(−2000t) + 6e^(−4000t) mA. En serie iL = C·dvC/dt: el término en e^(−2000t) da
3 mA = C·(2000·10 V). Las raíces son reales y distintas: sobreamortiguado.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s1, s2 = -2000.0, -4000.0  # 1/s
    C = 3e-3 / (-s1 * 10.0)  # F: 3e^(−2000t) mA = C·d(−10e^(−2000t))/dt
    caso = 'sobreamortiguado' if s1 != s2 else 'críticamente amortiguado'  # dos raíces reales
    return {'a) C [µF]': C * 1e6, 'b) caso': caso}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
