"""Problema 18.48 (Alexander y Sadiku, 3.ª ed., sección 18.4): integrador inversor con entrada exponencial.

Integrador inversor de 20 kΩ y 20 µF, entrada 2e^(−t)u(t) V; io es la corriente de la carga de 20 kΩ.

Planteo: Vo = −Vs/(jωRC) + πδ(ω)·(−Vs(0)/RC) (integración), con RC = 0.4 s: vo = −5(1 − e^(−t))u(t) V; io = vo/20
kΩ. Nota: Se supone el capacitor descargado en t = 0. Sin el término de πδ(ω), 1/jω daría ½ sgn(t) y una salida
desplazada 2.5 V, que no corresponde a un integrador que parte del reposo.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'io(t) [mA]': '$-0.25(1 - e^{-t})u(t)$',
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
