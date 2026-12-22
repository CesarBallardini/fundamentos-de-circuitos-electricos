"""Problema de práctica 1.8 (Alexander y Sadiku, 3.ª ed., sección 1.7, p. 18): la potencia del haz de un tubo.

El haz lleva 10¹³ electrones por segundo y los acelera una diferencia de potencial de 30 kV. La corriente del haz es
|i| = |e|·dn/dt y su potencia p = V·|i|; se usa |e| = 1.6×10⁻¹⁹ C, el valor redondeado del ejemplo 1.8.

Respuesta del libro: p = 48 mW.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    e = 1.6e-19  # C, valor absoluto redondeado como en el libro
    dn_dt = 1e13  # electrones por segundo
    v = 30e3  # V
    i = e * dn_dt
    return {'|i| [μA]': i * 1e6, 'p [mW]': v * i * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
