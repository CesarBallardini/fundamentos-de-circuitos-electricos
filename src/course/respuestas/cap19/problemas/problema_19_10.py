"""Problema 19.10 (Alexander y Sadiku, 3.ª ed., sección 19.2): redes que realizan dos matrices z dadas.

a) [z] = [25, 20; 5, 10] Ω no es recíproca: una T de resistores con una fuente controlada que aporte la diferencia z12
− z21 = 15 Ω. Con la rama común igual a z21 = 5 Ω, las ramas serie son z11 − z21 = 20 Ω y z22 − z21 = 5 Ω, y la fuente
15·I2 va en serie en la entrada: V1 = 20·I1 + 5·(I1 + I2) + 15·I2.

b) [z] recíproca en s: una T con la rama común z12 = 1/s (1 F), la rama de entrada z11 − z12 = 1 + 2/s (1 Ω y 0.5 F en
serie) y la de salida z22 − z12 = 2s (2 H).

Las respuestas son las redes, en palabras.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) red': (
            'T con 20 Ω en serie en la entrada, 5 Ω en la rama común, 5 Ω en serie en la salida y una '
            'fuente de tensión 15·I2 en serie con el puerto 1 (+ del lado del borne)'
        ),
        'b) red': ('T con 1 Ω y 0.5 F en serie en la entrada, 1 F en la rama común y 2 H en serie en la salida'),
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
