"""Ejemplo 10.12 (Alexander y Sadiku, 3.ª ed., sección 10.7, p. 432): ganancia y desfase de un inversor.

Circuito de la figura 10.33: inversor con R1 y C1 en serie en la entrada y R2 en paralelo con C2 en la
realimentación; R1 = R2 = 10 kΩ, C1 = 2 µF, C2 = 1 µF, ω = 200 rad/s.

G = Vo/Vs = −Zf/Zi, con Zi = R1 + 1/jωC1 y Zf = R2 ∥ 1/jωC2; su módulo es la ganancia y su ángulo, el desfase.

Respuesta del libro: G = 0.434∠130.6°.
"""

import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 200.0  # rad/s
    R1 = R2 = 10e3
    C1, C2 = 2e-6, 1e-6
    Zi = R1 + 1 / (1j * w * C1)
    Zf = par(R2, 1 / (1j * w * C2))
    G = -Zf / Zi
    return {
        'G': G,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
