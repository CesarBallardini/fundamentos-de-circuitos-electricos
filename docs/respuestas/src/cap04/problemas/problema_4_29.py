"""Problema 4.29 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de tensión controlada por vo.

Figura 4.97: la fuente de 3 mA entra al nodo t; 4 kΩ de t a r; 2 kΩ de t a m y la fuente dependiente 3vo con el
+ en r y el − en m; 1 kΩ de r a tierra (vo). El 4 kΩ y la rama 2 kΩ + 3vo van los dos de t a r: la fuente de 3 mA
queda en serie con ese paralelo y con el 1 kΩ, así que toda su corriente pasa por el 1 kΩ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'vo [V]': 3e-3 * 1e3}  # toda la corriente de la fuente por el 1 kΩ


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
