"""Ejemplo 10.15 (Alexander y Sadiku, 3.ª ed., sección 10.9, p. 438): multiplicador de capacitancia.

El circuito de la figura 10.41: un seguidor copia Vi, un inversor de ganancia −R2/R1 da Vo, y el
capacitor C une la entrada con Vo. Con R1 = 10 kΩ, R2 = 1 MΩ y C = 1 nF, Ceq = (1 + R2/R1)C.

Respuesta del libro: Ceq = 101 nF.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1, R2, C = 10e3, 1e6, 1e-9
    Ceq_nF = (1 + R2 / R1) * C * 1e9
    return {
        'Ceq [nF]': Ceq_nF,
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
