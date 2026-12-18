"""Problema 7.53 (Alexander y Sadiku, 3.ª ed., sección 7.6): corriente del inductor antes y después de la llave.

a) 25 V, 3 Ω, 2 Ω y 4 H en serie; una llave que se cierra en t = 0 pone a tierra el nodo entre 3 Ω y 2 Ω. Antes,
i = 25/5 A; después el inductor se descarga en 2 Ω, τ = 4/2 s. b) 6 A en paralelo con 4 Ω, y una llave que se abre
en t = 0 y separa el paralelo de 2 Ω y 3 H. Antes, el inductor pone en cortocircuito a 4 Ω y 2 Ω y toma los 6 A;
después se descarga en 2 Ω, τ = 3/2 s.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ia0, tau_a = 25.0 / (3.0 + 2.0), 4.0 / 2.0
    ib0, tau_b = 6.0, 3.0 / 2.0
    return {
        'a) i, t < 0 [A]': ia0,
        'a) i(t), t > 0 [A]': f'${ia0:.4g}e^{{-t/{tau_a:.4g}}}$',
        'b) i, t < 0 [A]': ib0,
        'b) i(t), t > 0 [A]': f'${ib0:.4g}e^{{-{1 / tau_b:.4g}t}}$',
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
