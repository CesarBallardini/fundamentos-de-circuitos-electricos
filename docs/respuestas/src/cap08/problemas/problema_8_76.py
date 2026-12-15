"""Problema 8.76 (Alexander y Sadiku, 3.ª ed., sección 8.10): dual de un circuito de cuatro mallas.

Cuatro mallas: 10, 20 y 30 Ω arriba (mallas 1 y 2); 60 V y 120 V en el travesaño;
4 H, 1 F y una fuente de 2 A abajo (mallas 3 y 4), la de 2 A contra el sentido horario.

Cada elemento del original se da por las dos mallas que separa, (tipo, valor, malla a, malla b), con las corrientes
de malla en sentido horario y la malla 0 como el exterior. Una fuente de tensión va con la malla que la recorre de
− a + primero; una fuente de corriente, con la malla cuyo sentido coincide con la flecha (valor negativo si va
contra el sentido horario). El dual tiene un nodo por malla, la referencia por el exterior, y cada elemento por su
dual: R → 1/R, L → C y C → L con el mismo número, fuente de tensión → fuente de corriente y al revés.
"""

import sys


def numero(x):
    """Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def dual(mallas):
    """El circuito dual: un nodo por malla (el exterior es la referencia 0) y cada elemento por su dual.

    Cada elemento de la malla es (tipo, valor, malla a, malla b). R → 1/R, L → C y C → L con el mismo número; una
    fuente de tensión que sube en la malla a pasa a ser una fuente de corriente que entra en el nodo a
    ('I', valor, desde, hacia); una fuente de corriente en el sentido de la malla a, una fuente de tensión con + en
    el nodo a ('V', valor, mas, menos).
    """
    pares = {'R': 'R', 'L': 'C', 'C': 'L', 'V': 'I', 'I': 'V'}
    resultado = []
    for clase, valor, a, b in mallas:
        if clase == 'R':
            resultado.append(('R', 1.0 / valor, a, b))
        elif clase == 'V':
            resultado.append(('I', valor, b, a))
        else:
            resultado.append((pares[clase], valor, a, b))
    return resultado


def describir(elementos):
    """Texto con los elementos de un circuito dado por nodos."""
    unidades = {'R': 'Ω', 'L': 'H', 'C': 'F', 'V': 'V', 'I': 'A'}
    partes = []
    for clase, valor, a, b in elementos:
        cantidad = f'{numero(valor).replace("-", "−")} {unidades[clase]}'
        if clase == 'I':
            partes.append(f'{cantidad} del nodo {a} al {b}')
        elif clase == 'V':
            partes.append(f'{cantidad} con + en {a} y − en {b}')
        else:
            partes.append(f'{cantidad} entre {a} y {b}')
    return ', '.join(partes)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    mallas = [
        ('R', 10.0, '1', '0'),
        ('R', 20.0, '1', '2'),
        ('R', 30.0, '2', '0'),
        ('V', 60.0, '1', '3'),
        ('V', 120.0, '4', '2'),
        ('L', 4.0, '3', '0'),
        ('C', 1.0, '3', '4'),
        ('I', -2.0, '4', '0'),
    ]
    return {'dual': describir(dual(mallas))}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
