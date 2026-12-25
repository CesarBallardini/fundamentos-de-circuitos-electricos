"""Problema de práctica 13.17 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 596): otra carga para el ejemplo 13.17.

Figura 13.68 con doce lámparas de 60 W (en la mitad del secundario donde estaban las ocho de 100 W), el televisor de
350 W y un acondicionador de aire de 4.5 kW en lugar de la cocina, a 240 V; transformador de 2 400/240 V con toma
central. Cargas resistivas: S = P, e Ip = S/Vp. Comprobación: los amperes-vuelta de las dos mitades del secundario
(36 vueltas cada una, como en el ejemplo) igualan los del primario (720 vueltas).

Respuesta del libro: a) 5.57 kW, b) Ip = 2.321 A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vp, Vm = 2400.0, 120.0  # V: primario y cada mitad del secundario
    Plamparas, Ptv, Paire = 12 * 60.0, 350.0, 4500.0  # W
    S = Plamparas + Ptv + Paire
    Ip = S / Vp
    Iaire = Paire / (2 * Vm)
    mitad_tv = Ptv / Vm + Iaire
    mitad_lamparas = Plamparas / Vm + Iaire
    return {
        'P total [kW]': S / 1000,
        'Ip [A]': Ip,
        'I mitad del televisor [A]': mitad_tv,
        'I mitad de las lámparas [A]': mitad_lamparas,
        'I conductor central [A]': mitad_lamparas - mitad_tv,
        'amperes-vuelta del secundario': 36 * (mitad_tv + mitad_lamparas),
        'amperes-vuelta del primario': 720 * Ip,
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
