"""Ejemplo 10.10 (Alexander y Sadiku, 3.ª ed., sección 10.6, pp. 429–430): Norton con una fuente en el medio.

Circuito de la figura 10.28: fuente de 40∠90° V; de su borne superior S, 5 Ω hasta la línea superior
(terminal a) y 8 − j2 Ω hasta un nodo central N; de N sube una fuente de 3∠0° A hasta la línea superior y baja
10 + j4 Ω hasta la línea inferior (terminal b); entre a y b, la rama de 20 + j15 Ω, por la que baja Io.

Con las fuentes anuladas, las ramas 8 − j2 y 10 + j4 forman un lazo que no toca a a: ZN = 5 Ω. Con a y b en corto,
el resistor de 5 Ω tiene la tensión de la fuente y la fuente de corriente entrega sus 3 A: IN = j40/5 + 3. La rama
de 20 + j15 Ω toma su parte por división de corriente.

Respuesta del libro: ZN = 5 Ω, IN = 3 + j8 A, Io = 1.465∠38.48° A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    ZN = 5.0  # las ramas 8 − j2 y 10 + j4 forman un lazo que no toca al terminal a
    IN = 40j / 5 + 3  # el corto: los 5 Ω con la tensión de la fuente y la fuente de 3 A
    Io = IN * ZN / (ZN + 20 + 15j)
    return {
        'ZN [Ω]': ZN,
        'IN [A]': IN,
        'Io [A]': Io,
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
