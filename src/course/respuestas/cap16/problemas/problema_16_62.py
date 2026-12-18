"""Problema 16.62 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): girador con dos amplificadores.

El primer amplificador es un inversor de ganancia −1 (R y R): da −Vi. El segundo es un integrador inversor R–C:
Vo = Vi/(sRC). La corriente de la carga R es Io = Vo/R = Vi/(sR²C), así que Vi/Io = sCR², la impedancia de un
inductor de L = CR².
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Vi/Io [Ω]': '$sCR^{2}$',
        'L [H]': '$CR^{2}$',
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
