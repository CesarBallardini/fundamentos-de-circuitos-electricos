"""Problema 13.94 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un 440/110 V como autotransformador.

Transformador de 440/110 V conectado como autotransformador: con 440 V en el devanado de 440 V, la salida
es la suma de los dos devanados en serie, 440 + 110 si se suman (polaridad aditiva, conexión correcta) y 440 − 110
si se oponen.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V_alta, V_baja = 440.0, 110.0
    return {'V salida incorrecta [V]': V_alta - V_baja, 'V salida correcta [V]': V_alta + V_baja}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
