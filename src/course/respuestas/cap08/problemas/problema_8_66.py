"""Problema 8.66 (Alexander y Sadiku, 3.ª ed., sección 8.8): filtro con seguidor de 60 kΩ, 10 pF y 20 pF.

vs y 60 kΩ llegan al nodo x; 60 kΩ de x a la entrada no inversora de un seguidor; 20 pF de esa entrada a la
referencia; 10 pF de x a la salida vo.

Con las LCK en x y en la entrada no inversora (igual a vo): R²C1C2·vo'' + 2RC2·vo' + vo = vs, con C1 = 10 pF (a la
salida) y C2 = 20 pF (a la referencia). Dividida por R²C1C2 se comparan α y ω0.
"""

import math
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


def suma(terminos, tolerancia=1e-9):
    """Suma KaTeX de términos (coeficiente, factor); el coeficiente 1 se omite delante de un factor.

    Se omiten los términos menores que tolerancia·(el mayor); con tolerancia 0, sólo los nulos.
    """
    mayor = max((abs(c) for c, _ in terminos), default=0.0)
    texto = ''
    for coeficiente, factor in terminos:
        if abs(coeficiente) <= tolerancia * mayor or coeficiente == 0:
            continue
        modulo = numero(abs(coeficiente))
        cuerpo = modulo if not factor else ('' if modulo == '1' else modulo) + factor
        if not texto:
            texto = f'-{cuerpo}' if coeficiente < 0 else cuerpo
        else:
            texto += f' {"-" if coeficiente < 0 else "+"} {cuerpo}'
    return texto or '0'


def tipo(alfa, omega0):
    """Tipo de amortiguamiento a partir de α y ω0."""
    if math.isclose(alfa, omega0, rel_tol=1e-9):
        return 'críticamente amortiguado'
    return 'sobreamortiguado' if alfa > omega0 else 'subamortiguado'


def edo(variable, a1, a0, derecha):
    """Ecuación diferencial d²x/dt² + a1·dx/dt + a0·x = derecha, en KaTeX y entre signos de dólar."""
    terminos = [(1.0, f'\\frac{{d^2{variable}}}{{dt^2}}'), (a1, f'\\frac{{d{variable}}}{{dt}}'), (a0, variable)]
    return f'${suma(terminos, tolerancia=0.0)} = {derecha}$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C1, C2 = 60e3, 10e-12, 20e-12  # Ω, F, F
    a1, a0 = 2 / (R * C1), 1 / (R**2 * C1 * C2)
    return {
        'ecuación': edo('v_o', a1, a0, f'{numero(a0)}v_s'),
        'α [Np/s]': a1 / 2,
        'ω0 [rad/s]': math.sqrt(a0),
        'caso': tipo(a1 / 2, math.sqrt(a0)),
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
