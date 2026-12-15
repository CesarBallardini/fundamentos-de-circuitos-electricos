"""Problema 12.35 (Alexander y Sadiku, 3.ª ed., sección 12.7): una delta y una estrella en paralelo a 230 V.

Una delta de 60 + j30 Ω y una estrella de 40 + j10 Ω en paralelo, en una red de 230 V rms de línea. La delta
pasa a estrella (20 + j10 Ω) en paralelo con la otra: Ia = Vp/Zeq; S = 3·Vp²/Zeq*; fp = P/|S| (en atraso).
"""

import math
import sys


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    zeq = par((60 + 30j) / 3, 40 + 10j)
    vp = 230 / math.sqrt(3)
    s = 3 * vp**2 / zeq.conjugate()
    return {'a) IL [A]': vp / abs(zeq), 'b) S [VA]': s, 'c) fp': s.real / abs(s)}


def main():
    """Imprime cada magnitud, «nombre = valor unidad»; un fasor, además, con su módulo y su ángulo."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω, ∠ y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: se imprime 0.
            real, imag = (x if abs(x) > 1e-9 * abs(valor) else 0.0 for x in (valor.real, valor.imag))
            modulo = f'{abs(valor):.6g} {unidad}'.rstrip()
            print(f'{nombre} = {real:.6g}{imag:+.6g}j {unidad}'.rstrip())
            print(f'{" " * len(nombre)} = {modulo} ∠ {math.degrees(math.atan2(imag, real)):.6g}°')
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
