"""Ejemplo 2.17 (Alexander y Sadiku, 3.ª ed., sección 2.8, p. 64): un voltímetro de cuatro rangos.

Un mecanismo de 100 µA a plena escala y 2 kΩ de resistencia interna se convierte en un voltímetro de 0–1 V, 0–5 V,
0–50 V y 0–100 V con un resistor multiplicador en serie para cada rango: por la ecuación (2.60), Rn = Vfs/Ifs − Rm.
La sensibilidad, (Rn + Rm)/Vfs = 1/Ifs, es la misma en todos los rangos.

Respuesta del libro: R1 = 8 kΩ, R2 = 48 kΩ, R3 = 498 kΩ, R4 = 998 kΩ; sensibilidad de 10 kΩ/V.
"""

import sys


def resolver():
    """Los multiplicadores y la sensibilidad, con la unidad en la clave."""
    I_fs = 100e-6  # A
    R_m = 2e3  # Ω
    resultado = {}
    for k, V_fs in enumerate((1.0, 5.0, 50.0, 100.0), start=1):
        resultado[f'R{k} [kΩ]'] = (V_fs / I_fs - R_m) / 1e3
    resultado['sensibilidad [kΩ/V]'] = 1 / I_fs / 1e3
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
