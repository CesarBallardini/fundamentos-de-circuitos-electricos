"""Problema 2.22 (Alexander y Sadiku, 3.ª ed., sección 2.4): potencia de una fuente de corriente controlada.

Figura 2.86: un resistor de 6 Ω de TL a la referencia y uno de 4 Ω de TL a M, con Vo (+ en TL); la fuente de
10 A y la controlada 2Vo inyectan en M desde la referencia. La corriente 10 + 2Vo recorre el 4 Ω de M a TL y vuelve
por el 6 Ω, así que Vo = −4(10 + 2Vo). La fuente controlada absorbe −vM·2Vo, con vM = 10(10 + 2Vo).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vo = -40.0 / 9.0  # de Vo = −4(10 + 2Vo)
    i = 10.0 + 2.0 * Vo  # corriente que sube de M a TL y baja por el 6 Ω
    v_M = (4.0 + 6.0) * i
    return {'Vo [V]': Vo, 'p absorbida 2Vo [W]': -v_M * 2.0 * Vo}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
