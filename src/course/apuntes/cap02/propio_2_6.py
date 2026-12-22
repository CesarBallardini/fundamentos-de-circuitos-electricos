"""Ejemplo propio 2.6 (apuntes del capítulo 2, sección 2.7): un puente con una delta.

Una fuente de 100 V entre a (+) y b; Rac = 20 Ω, Rad = 50 Ω, Rcd = 30 Ω, Rcb = 14 Ω, Rdb = 5 Ω. La delta a-c-d se
transforma en una estrella de centro n; de n a b quedan dos caminos en paralelo. Las tensiones de c y d, iguales en
el circuito original, dan la corriente de Rcd.

Resultado de los apuntes: Ran = 10 Ω, Rcn = 6 Ω, Rdn = 15 Ω, Rab = 20 Ω, i = 5 A, icd = 0.75 A (de c hacia d).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    r_ac, r_ad, r_cd, r_cb, r_db = 20.0, 50.0, 30.0, 14.0, 5.0
    suma = r_ac + r_ad + r_cd
    r_an = r_ac * r_ad / suma
    r_cn = r_ac * r_cd / suma
    r_dn = r_ad * r_cd / suma
    por_c, por_d = r_cn + r_cb, r_dn + r_db
    rab = r_an + por_c * por_d / (por_c + por_d)
    i = 100 / rab
    i_c = i * por_d / (por_c + por_d)  # divisor de corriente en n
    vc, vd = i_c * r_cb, (i - i_c) * r_db  # tensiones respecto de b
    return {
        'Ran [Ω]': r_an,
        'Rcn [Ω]': r_cn,
        'Rdn [Ω]': r_dn,
        'Rab [Ω]': rab,
        'i [A]': i,
        'icd [A]': (vc - vd) / r_cd,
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
