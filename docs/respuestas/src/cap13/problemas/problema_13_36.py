"""Problema 13.36 (Alexander y Sadiku, 3.ª ed., sección 13.5): relaciones de tensión y corriente según los puntos.

Cuatro transformadores ideales 1:n con I1 entrando por el borne superior del primario y V1, V2 con el +
arriba. Regla 1: si V1 y V2 tienen el + en el punto (o los dos en el borne sin punto), V2 = nV1; si no, −nV1.
Regla 2: con las dos corrientes que entran por los puntos, N1·I1 + N2·I2 = 0. a) puntos arriba y abajo, I2 entra
arriba; b) puntos abajo y arriba, I2 sale arriba; c) los dos abajo, I2 sale arriba; d) los dos abajo, I2 entra
arriba.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    # Caso: (punto del primario, punto del secundario, I2 entra por el borne superior)
    casos = {
        'a': ('arriba', 'abajo', True),
        'b': ('abajo', 'arriba', False),
        'c': ('abajo', 'abajo', False),
        'd': ('abajo', 'abajo', True),
    }
    resultado = {}
    for caso, (punto1, punto2, i2_entra) in casos.items():
        s1 = 1 if punto1 == 'arriba' else -1  # +1 si el + de V1 está en el punto
        s2 = 1 if punto2 == 'arriba' else -1
        e2 = 1 if i2_entra else -1
        # Regla 1: V2/V1 = s1·s2·n. Regla 2 con s1·I1 y e2·s2·I2 entrando por los puntos:
        # N1·s1·I1 + N2·e2·s2·I2 = 0, así que I2/I1 = −s1·s2·e2/n.
        tension = 'V2 = nV1' if s1 * s2 > 0 else 'V2 = −nV1'
        corriente = 'I2 = I1/n' if -s1 * s2 * e2 > 0 else 'I2 = −I1/n'
        resultado[f'{caso})'] = f'{tension}, {corriente}'
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
