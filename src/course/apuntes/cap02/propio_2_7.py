"""Ejemplo propio 2.7 (apuntes del capítulo 2, sección 2.8): caída de tensión en un alimentador.

Diez lámparas de 100 W para 220 V, cada una un resistor RL = 220²/100 Ω, se conectan en paralelo al final de un
alimentador de 1 Ω (ida y vuelta) alimentado con 220 V; después, las mismas diez en serie con el mismo alimentador.

Resultado de los apuntes: I = 4.453 A, VL = 215.55 V, 95.99 W por lámpara, 19.83 W en el alimentador; en serie,
45.45 mA, 22.0 V y 1.0 W por lámpara.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v, r_alim, n = 220.0, 1.0, 10  # V, Ω, lámparas
    r_l = 220.0**2 / 100.0
    r_par = r_l / n
    corriente = v / (r_par + r_alim)
    v_l = corriente * r_par
    i_serie = v / (n * r_l + r_alim)
    return {
        'RL [Ω]': r_l,
        'I [A]': corriente,
        'VL [V]': v_l,
        'p por lámpara [W]': v_l**2 / r_l,
        'pérdida en el alimentador [W]': corriente**2 * r_alim,
        'I en serie [mA]': i_serie * 1e3,
        'V por lámpara en serie [V]': i_serie * r_l,
        'p por lámpara en serie [W]': i_serie**2 * r_l,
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
