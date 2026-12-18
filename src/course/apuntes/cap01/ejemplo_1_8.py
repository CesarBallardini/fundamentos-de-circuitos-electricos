"""Ejemplo 1.8 (Alexander y Sadiku, 3.ª ed., sección 1.7, p. 18): la tensión que acelera el haz de un tubo de imagen.

El haz de electrones de un tubo de televisor lleva 10¹⁵ electrones por segundo y debe recibir 4 W. La corriente es
i = e·dn/dt, con la carga del electrón redondeada como en el libro (−1.6×10⁻¹⁹ C); el signo negativo indica que la
corriente tiene sentido opuesto al movimiento de los electrones. La tensión de aceleración se obtiene de p = Vo·|i|.

Respuesta del libro: i = −1.6×10⁻⁴ A, Vo = 25 000 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    e = -1.6e-19  # carga del electrón, C (redondeada como en el libro)
    dn_dt = 1e15  # electrones por segundo
    p = 4.0  # W
    i = e * dn_dt  # A
    return {'i [mA]': i * 1e3, 'Vo [kV]': p / abs(i) / 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
