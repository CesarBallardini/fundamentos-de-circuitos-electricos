"""Problema de práctica 4.13 (Alexander y Sadiku, 3.ª ed., sección 4.8, p. 152): máxima transferencia de potencia.

Circuito de la figura 4.52: fuente de 9 V y 2 Ω (con vx, + del lado de la fuente) hasta el nodo m; de m baja 1 Ω en
serie con la fuente controlada 3vx (+ arriba); 4 Ω de m al terminal de la carga RL.

Planteo: con vx = 9 − vm, la LCK en m con los terminales abiertos da VTh = vm; con los terminales en corto se agrega
vm/4 y resulta isc = vm/4. RTh = VTh/isc, RL = RTh y p máx = VTh²/(4RTh).

Respuesta del libro: RL = 4.22 Ω, p máx = 2.901 W.
"""

import sys


def resolver():
    """VTh, RTh, la carga óptima y su potencia, con la unidad en la clave."""
    # LCK en m: (9 − vm)/2 = vm − 3(9 − vm) [+ vm/4 en corto], es decir (0.5 + 1 + 3)·vm = 4.5 + 27
    v_th = (4.5 + 27) / (0.5 + 1 + 3)
    vm_cc = (4.5 + 27) / (0.5 + 1 + 3 + 1 / 4)
    r_th = v_th / (vm_cc / 4)
    return {
        'VTh [V]': v_th,
        'RTh [Ω]': r_th,
        'RL [Ω]': r_th,
        'p máx [W]': v_th**2 / (4 * r_th),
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
