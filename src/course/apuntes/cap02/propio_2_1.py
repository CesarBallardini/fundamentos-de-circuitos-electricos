"""Ejemplo propio 2.1 (apuntes del capítulo 2, sección 2.2): un calentador y su cable.

Un calentador de 1500 W para 220 V se conecta con un alargue de cobre de 25 m y dos conductores de 1.5 mm². El
calentador se modela como un resistor (R = v²/p); el alargue, ida y vuelta, como un resistor Rc = ρℓ/A con ℓ = 50 m.
Primero se toma la corriente nominal del calentador; después se resuelve la serie de la fuente, el alargue y el
calentador.

Resultado de los apuntes: R = 32.27 Ω, i = 6.818 A, G = 30.99 mS, Rc = 0.5733 Ω, caída 3.909 V, pérdida 26.65 W;
en serie, i = 6.699 A, pérdida 25.73 W, 216.2 V y 1448 W en el calentador.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v, p = 220.0, 1500.0  # V, W: datos nominales del calentador
    rho, largo, seccion = 1.72e-8, 2 * 25.0, 1.5e-6  # Ω·m, m (ida y vuelta), m²
    r = v**2 / p
    i = p / v
    r_c = rho * largo / seccion
    i_serie = v / (r + r_c)
    return {
        'R [Ω]': r,
        'i [A]': i,
        'G [mS]': 1 / r * 1e3,
        'Rc [Ω]': r_c,
        'caída aproximada [V]': i * r_c,
        'pérdida aproximada [W]': i**2 * r_c,
        'i en serie [A]': i_serie,
        'pérdida en serie [W]': i_serie**2 * r_c,
        'v del calentador [V]': i_serie * r,
        'p del calentador [W]': i_serie**2 * r,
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
