"""Ejemplo 13.15 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 593): el transformador no deja pasar la cd.

Figura 13.62: una fuente de 120 V de ca y una batería de 12 V de cd, con Rs, alimentan un transformador
3:1 cargado con 5 kΩ. Por superposición: la cd no induce tensión en el secundario (hace falta un flujo que varíe),
y la ca llega dividida por 3 (el libro toma los 120 V sobre el primario, sin caída en Rs).

Respuesta del libro: vL1 = 0 (cd) y VL2 = 40 V (ca).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = 1 / 3
    vL1 = 0.0  # cd: sin flujo variable no hay tensión inducida
    return {'vL1 (cd) [V]': vL1, 'VL2 (ca) [V]': n * 120}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
