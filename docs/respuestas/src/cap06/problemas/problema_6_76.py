"""Problema 6.76 (Alexander y Sadiku, 3.ª ed., sección 6.6): diferenciador con una entrada de dos pendientes.

Diferenciador con R = 50 kΩ y C = 10 µF (RC = 0.5 s); la entrada sube con pendiente 20 V/s durante 5 ms y baja con
−10 V/s durante 10 ms. vo = −RC dvi/dt en cada tramo.
"""

import sys


def numero(x):
    """Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico."""
    return f'{x:.4g}'.replace('-', '−')


def tramos(limites, valores, unidad_t='ms', escala_t=1e3):
    """Texto de una función constante por tramos: «20 en 0 < t < 2 ms; −20 en 2 < t < 6 ms»."""
    partes = []
    for t0, t1, v in zip(limites[:-1], limites[1:], valores, strict=True):
        partes.append(f'{numero(v)} en {numero(t0 * escala_t)} < t < {numero(t1 * escala_t)} {unidad_t}')
    return '; '.join(partes)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    RC = 50e3 * 10e-6  # s
    return {'vo(t) [V]': tramos([0.0, 5e-3, 15e-3], [-RC * 20, -RC * -10])}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
