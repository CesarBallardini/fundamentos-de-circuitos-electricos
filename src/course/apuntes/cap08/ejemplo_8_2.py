"""Ejemplo 8.2 (Alexander y Sadiku, 3.ª ed., sección 8.2, pp. 317–319): tres variables y sus derivadas.

Una fuente 3u(t) A entra al nodo a, con 2 Ω a tierra (tensión vR); 4 Ω de a a b; de b a tierra, el capacitor de
1/2 F (tensión vC) en serie con una fuente de 20 V, y el inductor de 0.6 H (corriente iL). Antes, el inductor pone
b a tierra y el capacitor compensa la fuente de 20 V. En 0+, vb = vC + 20 = 0 y los 3 A se reparten entre los
dos resistores; la corriente que llega a b entra al capacitor. La LCK en a da vR = (3 + vb/4)/(3/4), de donde resulta
dvR/dt. Al final, el inductor vuelve a poner b a tierra.

Respuesta del libro: iL(0+) = 0, vC(0+) = −20 V, vR(0+) = 4 V; diL/dt = 0, dvC/dt = 2 V/s, dvR/dt = 2/3 V/s;
iL(∞) = 1 A, vC(∞) = −20 V, vR(∞) = 4 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i_s, R1, R2, C, L, Vf = 3.0, 2.0, 4.0, 0.5, 0.6, 20.0  # A, Ω (vR), Ω, F, H, V
    # t < 0: la fuente de corriente vale cero y el inductor pone b a tierra.
    il0, vc0 = 0.0, -Vf
    # t = 0+: vb = vC + 20 y la LCK en a da vR = (3 + vb/4)/(1/2 + 1/4).
    vb0 = vc0 + Vf
    vr0 = (i_s + vb0 / R2) / (1 / R1 + 1 / R2)
    ic0 = (vr0 - vb0) / R2 - il0  # lo que llega a b y no toma el inductor
    dil0 = vb0 / L
    dvc0 = ic0 / C
    dvr0 = (dvc0 / R2) / (1 / R1 + 1 / R2)  # dvb/dt = dvC/dt, porque la fuente de 20 V es constante
    # t → ∞: b otra vez a tierra; divisor de corriente entre 2 Ω y 4 Ω.
    vr_inf = i_s * R1 * R2 / (R1 + R2)
    return {
        'iL(0+) [A]': il0,
        'vC(0+) [V]': vc0,
        'vR(0+) [V]': vr0,
        'diL/dt(0+) [A/s]': dil0,
        'dvC/dt(0+) [V/s]': dvc0,
        'dvR/dt(0+) [V/s]': dvr0,
        'iL(∞) [A]': vr_inf / R2,
        'vC(∞) [V]': -Vf,
        'vR(∞) [V]': vr_inf,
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
