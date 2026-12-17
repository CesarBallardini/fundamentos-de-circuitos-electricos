"""Soluciones de los problemas de fin de capítulo del capítulo 12, «Circuitos trifásicos».

Cada función problema_12_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: n es el
neutro de la fuente, N el de la carga, a, b, c los bornes de la fuente y A, B, C los de la carga.

Convenciones del capítulo: los fasores de tensión y de corriente son valores eficaces (rms), con referencia coseno;
la potencia compleja es S = V·I* (sin el factor 1/2 de los fasores de pico); la secuencia es abc salvo que el
problema diga otra cosa. Una corriente de línea Ia va de la fuente a la carga; una corriente de fase IAB, de A a B
dentro de la carga en delta. Las funciones del tiempo, cuando aparecen, se escriben con su amplitud de pico.

Los circuitos balanceados se resuelven con el equivalente por fase (la delta pasa a estrella con Z/3 y una fuente
en delta, a su estrella equivalente); los desbalanceados, con la fórmula de Millman o con el análisis nodal
modificado de mna(). Las pruebas vuelven a resolver cada circuito completo, las tres fases, en ngspice.
"""

import cmath
import math

import numpy as np

TITULO = 'Circuitos trifásicos'
ARCHIVO = 'cap12-circuitos-trifasicos'
SECCIONES = {
    '12.2': range(1, 6),
    '12.3': range(6, 11),
    '12.4': range(11, 19),
    '12.5': range(19, 25),
    '12.6': range(25, 29),
    '12.7': range(29, 51),
    '12.8': range(51, 58),
    '12.9': range(58, 66),
    '12.10': range(66, 77),
    'Mayor extensión': range(77, 88),
}
PROBLEMAS = range(1, 88)

RAIZ3 = math.sqrt(3.0)
W60 = 2 * math.pi * 60  # pulsación de la red de 60 Hz [rad/s]


# --- Herramientas ---


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def grados(z):
    """Ángulo de un complejo, en grados, en (−180°, 180°]."""
    angulo = math.degrees(cmath.phase(complex(z)))
    return 180.0 if angulo <= -180.0 + 1e-9 else angulo


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1.0 / sum(1.0 / z for z in impedancias)


def terna(va, secuencia='abc'):
    """Las tres tensiones (o corrientes) balanceadas que empiezan en va: (Va, Vb, Vc)."""
    giro = -120.0 if secuencia == 'abc' else 120.0
    return va, va * fasor(1, giro), va * fasor(1, -giro)


def linea_de_fase(van, secuencia='abc'):
    """Tensión de línea Vab de una estrella balanceada: √3·Van adelantada 30° (abc) o atrasada 30° (acb)."""
    return van * fasor(RAIZ3, 30.0 if secuencia == 'abc' else -30.0)


def fase_de_linea(vab, secuencia='abc'):
    """Tensión de fase Van de la estrella equivalente a la tensión de línea Vab."""
    return vab / fasor(RAIZ3, 30.0 if secuencia == 'abc' else -30.0)


def estrella_de_delta(vab, vbc, vca):
    """Fuente en estrella equivalente a una fuente en delta (tensiones que suman cero): (Van, Vbn, Vcn)."""
    return (vab - vca) / 3, (vbc - vab) / 3, (vca - vbc) / 3


def millman(tensiones, impedancias, z_neutro=None):
    """Tensión VNn del neutro de una carga en estrella sin neutro (o con neutro de impedancia z_neutro).

    tensiones: las fuentes Van, Vbn, Vcn respecto de n; impedancias: la impedancia total de cada fase
    (línea más carga).
    """
    numerador = sum(v / z for v, z in zip(tensiones, impedancias, strict=True))
    denominador = sum(1 / z for z in impedancias) + (1 / z_neutro if z_neutro else 0)
    return numerador / denominador


def mna(elementos, referencia='0'):
    """Análisis nodal modificado de una red fasorial: devuelve (tensiones, corrientes).

    elementos: ('Z', a, b, z) para una impedancia y ('V', nombre, mas, menos, v) para una fuente de tensión.
    tensiones: {nodo: fasor}; corrientes: {nombre: corriente que sale del borne + de la fuente hacia el circuito}.
    """
    nodos = sorted({n for e in elementos for n in (e[1:3] if e[0] == 'Z' else e[2:4])} - {referencia})
    fuentes = [e for e in elementos if e[0] == 'V']
    indice = {n: k for k, n in enumerate(nodos)}
    tam = len(nodos) + len(fuentes)
    a = np.zeros((tam, tam), dtype=complex)
    b = np.zeros(tam, dtype=complex)
    for e in elementos:
        if e[0] == 'Z':
            _, n1, n2, z = e
            y = 1 / z
            for p, q in ((n1, n2), (n2, n1)):
                if p != referencia:
                    a[indice[p], indice[p]] += y
                    if q != referencia:
                        a[indice[p], indice[q]] -= y
    for k, (_, _, mas, menos, v) in enumerate(fuentes):
        fila = len(nodos) + k
        for nodo, signo in ((mas, 1), (menos, -1)):
            if nodo != referencia:
                a[indice[nodo], fila] += signo
                a[fila, indice[nodo]] += signo
        b[fila] = v
    x = np.linalg.solve(a, b)
    tensiones = {n: complex(x[indice[n]]) for n in nodos} | {referencia: 0j}
    corrientes = {e[1]: complex(-x[len(nodos) + k]) for k, e in enumerate(fuentes)}
    return tensiones, corrientes


def potencia(v, i):
    """Potencia compleja S = V·I* (fasores rms)."""
    return complex(v) * complex(i).conjugate()


def vatimetro(v, i):
    """Lectura de un wattímetro: Re(V·I*), con V la tensión de su bobina de tensión e I la de la de corriente."""
    return potencia(v, i).real


def _coseno(amplitud, fase):
    r"""Texto KaTeX de amplitud·cos(ωt + fase), por ejemplo «$259.8\cos(\omega t + 62^\circ)$»."""
    fase = (fase + 180.0) % 360.0 - 180.0
    signo = '-' if fase < 0 else '+'
    argumento = r'\omega t' if abs(fase) < 1e-9 else rf'\omega t {signo} {abs(fase):.4g}^\circ'
    return f'${amplitud:.4g}\\cos({argumento})$'


def _limpio(z, escala=1.0):
    """El complejo z, o 0.0 si es un residuo de redondeo frente a la escala (una suma balanceada que da cero)."""
    return 0.0 if abs(z) < 1e-9 * max(1.0, escala) else z


def _estrella_balanceada(van, z_fase, secuencia='abc'):
    """Corrientes de línea (Ia, Ib, Ic) de una fase equivalente: Ia = Van/Z y las otras dos giradas."""
    return terna(van / z_fase, secuencia)


# --- Sección 12.2: tensiones trifásicas balanceadas ---


def problema_12_1():
    """Generador en estrella con tensión de línea Vab de 400 V: tensiones de fase en secuencia abc y en acb.

    Planteo: Van = Vab/(√3∠30°) en abc y Van = Vab/(√3∠−30°) en acb; las otras dos, giradas ±120°.
    """
    vab = fasor(400, 0)
    a = terna(fase_de_linea(vab, 'abc'), 'abc')
    b = terna(fase_de_linea(vab, 'acb'), 'acb')
    return {
        'a) Van [V]': a[0],
        'a) Vbn [V]': a[1],
        'a) Vcn [V]': a[2],
        'b) Van [V]': b[0],
        'b) Vbn [V]': b[1],
        'b) Vcn [V]': b[2],
        'metodo': 'Valores rms. |Vp| = 400/√3; en abc Vab adelanta 30° a Van, en acb la atrasa 30°.',
        'nota': 'Se toma Vab = 400∠0° V como referencia.',
    }


def problema_12_2():
    """Terna balanceada con Van = 160∠30° V y Vcn = 160∠−90° V: secuencia y Vbn.

    Planteo: Vcn atrasa 120° a Van, el lugar que en abc ocupa Vbn; la secuencia es acb y Vbn = Van∠120°.
    """
    van, vcn = fasor(160, 30), fasor(160, -90)
    secuencia = 'abc' if abs(grados(vcn / van) - 120.0) < 1e-6 else 'acb'
    return {
        'secuencia': secuencia,
        'Vbn [V]': terna(van, secuencia)[1],
        'metodo': 'Vcn atrasa 120° a Van, así que después de a pasa por su máximo c: secuencia acb; Vbn = Van∠+120°.',
    }


def problema_12_3():
    """Terna balanceada con Vbn = 208∠130° V y Vcn = 208∠10° V: secuencia y Van.

    Planteo: Vcn atrasa 120° a Vbn, como en abc; entonces Van = Vbn∠120°.
    """
    vbn, vcn = fasor(208, 130), fasor(208, 10)
    secuencia = 'abc' if abs(grados(vcn / vbn) + 120.0) < 1e-6 else 'acb'
    van = vbn * fasor(1, 120 if secuencia == 'abc' else -120)
    return {
        'secuencia': secuencia,
        'Van [V]': van,
        'metodo': 'Vcn atrasa 120° a Vbn: secuencia abc; Van adelanta 120° a Vbn.',
    }


def problema_12_4():
    """Sistema abc con tensión de línea de 200 V y carga en estrella de 40∠30° Ω por fase: corrientes de línea.

    Planteo: Vp = 200/√3 y Ia = Van/Z; Ib e Ic giradas −120° y +120°.
    """
    van = fasor(200 / RAIZ3, 0)
    ia, ib, ic = _estrella_balanceada(van, fasor(40, 30))
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'metodo': 'Valores rms. Equivalente por fase: Ia = (200/√3)/(40∠30°).',
        'nota': 'Se toma Van como referencia (Van = 115.5∠0° V); con otra referencia todos los ángulos se desplazan '
        'lo mismo.',
    }


def problema_12_5():
    """Tensiones línea-neutro de una carga en estrella de 150 V de pico a 32°, −88° y 152°: tensiones de línea.

    Planteo: la terna es abc (−88° = 32° − 120°), así que vAB = √3·150 cos(ωt + 32° + 30°) y las otras se giran.
    """
    van, vbn, vcn = fasor(150, 32), fasor(150, -88), fasor(150, 152)
    vab, vbc, vca = van - vbn, vbn - vcn, vcn - van
    return {
        'vAB(t) [V]': _coseno(abs(vab), grados(vab)),
        'vBC(t) [V]': _coseno(abs(vbc), grados(vbc)),
        'vCA(t) [V]': _coseno(abs(vca), grados(vca)),
        'metodo': 'Fasores de pico: VAB = VAN − VBN = 150√3∠62°; amplitudes de pico de 259.8 V.',
    }


# --- Sección 12.3: conexión estrella-estrella balanceada ---


def problema_12_6():
    """Estrella-estrella de 220 V por fase (abc, Van a 0°) con 10 + j5 Ω por fase y sin impedancia de línea.

    Planteo: Ia = Van/Z; las tensiones de línea, √3·Vp adelantadas 30°; sin impedancia de línea la carga recibe
    las tensiones de fase de la fuente.
    """
    van = fasor(220, 0)
    z = 10 + 5j
    ia, ib, ic = _estrella_balanceada(van, z)
    vab, vbc, vca = terna(linea_de_fase(van))
    van_c, vbn_c, vcn_c = (i * z for i in (ia, ib, ic))
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'Vab [V]': vab,
        'Vbc [V]': vbc,
        'Vca [V]': vca,
        'VAN [V]': van_c,
        'VBN [V]': vbn_c,
        'VCN [V]': vcn_c,
        'metodo': 'Valores rms. Equivalente por fase: Ia = 220/(10 + j5); Vab = √3·220∠30°; VAN = Ia·Z.',
    }


def problema_12_7():
    """Fuente en estrella de 440 V (abc) con carga en estrella de 6 − j8 Ω por fase, sin neutro.

    Planteo: balanceado; Ia = Van/Z y las otras dos giradas.
    """
    ia, ib, ic = _estrella_balanceada(fasor(440, 0), 6 - 8j)
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'metodo': 'Valores rms. Equivalente por fase: Ia = 440/(6 − j8) = 44∠53.13° A.',
    }


def problema_12_8():
    """Estrella-estrella abc con Van = 100∠20° V, línea de 0.6 + j1.2 Ω y carga de 10 + j14 Ω por fase.

    Planteo: Ia = Van/(Zlínea + Zcarga); la tensión de la carga, VAN = Ia·Zcarga.
    """
    zl, zc = 0.6 + 1.2j, 10 + 14j
    ia, ib, ic = _estrella_balanceada(fasor(100, 20), zl + zc)
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'VAN [V]': ia * zc,
        'VBN [V]': ib * zc,
        'VCN [V]': ic * zc,
        'metodo': 'Valores rms. Equivalente por fase con la línea en serie: Ia = 100∠20°/(10.6 + j15.2).',
    }


def problema_12_9():
    """Estrella-estrella de cuatro hilos de 120 V (abc), carga de 19 + j13 Ω y línea de 1 + j2 Ω por fase.

    Planteo: Ia = Van/(Zl + Z) = 120/(20 + j15); balanceado, la corriente de neutro es cero.
    """
    ia, ib, ic = _estrella_balanceada(fasor(120, 0), (1 + 2j) + (19 + 13j))
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'In [A]': _limpio(ia + ib + ic, abs(ia)),
        'metodo': 'Valores rms. Equivalente por fase: Ia = 120/(20 + j15) = 4.8∠−36.87° A; In = Ia + Ib + Ic = 0.',
    }


def _corrientes_12_10():
    """Corrientes de línea del circuito de cuatro hilos de los problemas 12.10 y 12.58, por fase."""
    va, vb, vc = terna(fasor(220, 0))
    za, zb, zc = 2 + 25 - 10j, 2 + 20, 2 + 10 + 5j
    return va / za, vb / zb, vc / zc


def problema_12_10():
    """Estrella-estrella de cuatro hilos de 220 V (abc) con cargas distintas y neutro sin impedancia.

    Fases: a con 2 Ω de línea y 25 − j10 Ω de carga; b con 2 Ω y 20 Ω; c con 2 Ω y 10 + j5 Ω.
    Planteo: el neutro ideal fija VNn = 0; cada fase es un circuito aparte y la corriente del neutro es la suma.
    """
    ia, ib, ic = _corrientes_12_10()
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'In [A]': ia + ib + ic,
        'metodo': 'Valores rms. Con neutro ideal cada fase es independiente: Ia = 220/(27 − j10), Ib = 220∠−120°/22, '
        'Ic = 220∠120°/(12 + j5); In = Ia + Ib + Ic, de N a n por el neutro.',
    }


# --- Sección 12.4: conexión estrella-delta balanceada ---


def _delta_balanceada(vab, z, secuencia='abc'):
    """Corrientes de fase (IAB, IBC, ICA) y de línea (Ia, Ib, Ic) de una delta balanceada con tensión VAB."""
    iab, ibc, ica = terna(vab / z, secuencia)
    return (iab, ibc, ica), (iab - ica, ibc - iab, ica - ibc)


def problema_12_11():
    """Fuente en estrella abc con Van = 120∠0° V y carga en delta de 2 − j3 Ω por fase, sin impedancia de línea.

    Planteo: VL = √3·120; la corriente de fase de la delta es VL/|Zp| y la de línea, √3 veces mayor.
    """
    van = fasor(120, 0)
    (iab, _, _), (ia, _, _) = _delta_balanceada(linea_de_fase(van), 2 - 3j)
    return {
        'VL [V]': abs(linea_de_fase(van)),
        'IL [A]': abs(ia),
        'Vab [V]': linea_de_fase(van),
        'IAB [A]': iab,
        'Ia [A]': ia,
        'metodo': 'Valores rms. Vab = √3·120∠30°, IAB = Vab/Zp, Ia = √3·IAB∠−30°.',
    }


def problema_12_12():
    """Fuente en estrella de 110 V (abc) con carga en delta de 60∠45° Ω por fase, sin impedancia de línea.

    Planteo: la delta pasa a estrella de 20∠45° Ω; Ia = Van/(ZΔ/3).
    """
    ia, ib, ic = _estrella_balanceada(fasor(110, 0), fasor(60, 45) / 3)
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'metodo': 'Valores rms. Delta a estrella: ZΔ/3 = 20∠45° Ω; Ia = 110/(20∠45°) = 5.5∠−45° A.',
    }


def problema_12_13():
    """Fuente en estrella de 110 V rms (abc), línea de 2 Ω y delta de 9 − j6 Ω: corriente de línea y potencia.

    Planteo: ZΔ/3 = 3 − j2 Ω; por fase la impedancia total es 5 − j2 Ω; la potencia de la carga es 3·|Ia|²·3 Ω.
    """
    z_y = (9 - 6j) / 3
    ia = fasor(110, 0) / (2 + z_y)
    return {
        'IL [A]': abs(ia),
        'Ia [A]': ia,
        'P [W]': 3 * abs(ia) ** 2 * z_y.real,
        'metodo': 'Valores rms. Equivalente por fase: Ia = 110/(5 − j2); P = 3·|Ia|²·Re(ZΔ/3).',
    }


def _circuito_12_14(literal):
    """Elementos del circuito de la figura del problema 12.14, en la lectura literal o en la prevista."""
    zl, zc = 1 + 2j, 12 + 2j
    elementos = [
        ('V', 'Va', 'a', '0', fasor(100, 0)),
        ('V', 'Vc', 'c', '0', fasor(100, 120)),
        ('Z', 'a', 'A', zl),
        ('Z', 'c', 'C', zl),
        ('Z', 'A', 'B', zc),
        ('Z', 'B', 'C', zc),
        ('Z', 'A', 'C', zc),
    ]
    if literal:  # la fuente b, invertida, queda unida al vértice C; su 1 + j2 Ω, entre C y B
        return [*elementos, ('V', 'Vb', 'C', '0', fasor(100, 60)), ('Z', 'C', 'B', zl)]
    return [*elementos, ('V', 'Vb', 'b', '0', fasor(100, -120)), ('Z', 'b', 'B', zl)]


def problema_12_14():
    """Fuente en estrella de 100 V, líneas de 1 + j2 Ω y delta de 12 + j2 Ω por fase.

    Planteo previsto: balanceado, ZΔ/3 = 4 + j0.667 Ω y Ia = Van/(Zl + ZΔ/3). La lectura literal de la figura
    (fuente b invertida y la línea b unida al vértice C) se resuelve por nodos.
    """
    _, literal = mna(_circuito_12_14(True))
    ia, ib, ic = _estrella_balanceada(fasor(100, 0), (1 + 2j) + (12 + 2j) / 3)
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'literal: Ia [A]': literal['Va'],
        'literal: Ib [A]': literal['Vb'],
        'literal: Ic [A]': literal['Vc'],
        'metodo': 'Valores rms. Equivalente por fase: Ia = 100/(5 + j2.667); la lectura literal, por nodos.',
        'nota': 'La figura tiene dos defectos de dibujo: la fuente de 100∠−120° V tiene el + hacia n (literalmente '
        'Vbn = 100∠60°) y la línea b cruza sin puente el conductor que sube de la línea c al vértice C, lo que '
        'por la convención del libro sería una unión (b quedaría unida a C y su 1 + j2 Ω entre C y B). Se informan '
        'las corrientes del circuito Y-Δ balanceado que pide la sección y, como literal, las de la figura tal como '
        'está impresa.',
    }


def problema_12_15():
    """Fuente de 210 V de línea con líneas de 1 + j1 Ω, una delta de 24 − j30 Ω y una estrella de 12 + j5 Ω.

    Planteo: la delta pasa a estrella (8 − j10 Ω) y queda en paralelo con la estrella; por fase,
    Z = Zl + (ZΔ/3 ∥ ZY) e |Ia| = (210/√3)/|Z|.
    """
    z = (1 + 1j) + par((24 - 30j) / 3, 12 + 5j)
    ia = fasor(210 / RAIZ3, 0) / z
    return {
        'IL [A]': abs(ia),
        'Ia [A]': ia,
        'metodo': 'Valores rms. Equivalente por fase: (8 − j10) ∥ (12 + j5) en serie con 1 + j1 Ω.',
        'nota': 'Ia toma Van como referencia (0°).',
    }


def problema_12_16():
    """Delta balanceada con IAC = 10∠−30° A (abc): corrientes de línea, e impedancia si VAB = 110∠0° V.

    Planteo: ICA = −IAC; en abc, IAB = ICA∠−120°; Ia = IAB − ICA, Ib = IBC − IAB, Ic = ICA − IBC; Z = VAB/IAB.
    """
    ica = -fasor(10, -30)
    iab = ica * fasor(1, -120)
    (_, _, _), (ia, ib, ic) = _delta_balanceada(iab, 1.0)
    return {
        'a) Ia [A]': ia,
        'a) Ib [A]': ib,
        'a) Ic [A]': ic,
        'b) Z [Ω]': fasor(110, 0) / iab,
        'metodo': 'Valores rms. ICA = −IAC = 10∠150°, IAB = 10∠30°; cada corriente de línea es √3 veces la de fase, '
        'atrasada 30°.',
    }


def problema_12_17():
    """Delta balanceada (abc) con corriente de línea Ia = 10∠−25° A: corrientes de fase.

    Planteo: Ia = √3·IAB∠−30°, así que IAB = Ia/(√3∠−30°); IBC e ICA giradas.
    """
    iab, ibc, ica = terna(fasor(10, -25) / fasor(RAIZ3, -30))
    return {
        'IAB [A]': iab,
        'IBC [A]': ibc,
        'ICA [A]': ica,
        'metodo': 'Valores rms. IAB = Ia∠30°/√3 = 5.774∠5° A, en secuencia abc.',
    }


def problema_12_18():
    """Generador en estrella abc con Van = 400∠60° V y delta de 12 + j9 Ω por fase, sin impedancia de línea.

    Planteo: VAB = √3·Van∠30° = 692.8∠90° V e IAB = VAB/(12 + j9).
    """
    (iab, ibc, ica), _ = _delta_balanceada(linea_de_fase(fasor(400, 60)), 12 + 9j)
    return {
        'IAB [A]': iab,
        'IBC [A]': ibc,
        'ICA [A]': ica,
        'metodo': 'Valores rms. VAB = 692.8∠90° V sobre 15∠36.87° Ω.',
    }


# --- Sección 12.5: conexión delta-delta balanceada ---


def problema_12_19():
    """Fuente en delta de 173 V (Vab a 0°, abc) unida sin impedancia de línea a una delta de 30 + j10 Ω.

    Planteo: cada rama de la carga queda en paralelo con una fuente: IAB = Vab/Z; Ia = IAB − ICA.
    """
    (iab, ibc, ica), (ia, ib, ic) = _delta_balanceada(fasor(173, 0), 30 + 10j)
    return {
        'IAB [A]': iab,
        'IBC [A]': ibc,
        'ICA [A]': ica,
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'metodo': 'Valores rms. IAB = 173/(30 + j10); Ia = √3·IAB∠−30°.',
    }


def problema_12_20():
    """Fuente en delta de 210 V (Vab a 0°, abc) con delta de 12 + j9 Ω por fase, sin impedancia de línea.

    Planteo: IAB = Vab/ZL = 14∠−36.87° A y las corrientes de línea, por LCK en los vértices.
    """
    (iab, ibc, ica), (ia, ib, ic) = _delta_balanceada(fasor(210, 0), 12 + 9j)
    return {
        'IAB [A]': iab,
        'IBC [A]': ibc,
        'ICA [A]': ica,
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'metodo': 'Valores rms. IAB = 210/(12 + j9); Ia = IAB − ICA = √3·IAB∠−30°.',
    }


def problema_12_21():
    """Fuente en delta de 230 V (Vab a 0°, abc) con delta de 10 + j8 Ω, sin impedancia de línea: IAC e Ib.

    Planteo: IAC = VAC/ZL con VAC = −Vca; Ib = IBC − IAB.
    """
    (iab, ibc, ica), (_, ib, _) = _delta_balanceada(fasor(230, 0), 10 + 8j)
    return {
        'a) IAC [A]': -ica,
        'b) Ib [A]': ib,
        'metodo': 'Valores rms. VAC = 230∠−60° V; IAC = VAC/(10 + j8); Ib = √3·IBC∠−30°.',
    }


ZY_12_22 = 4 + 6j  # falta en el enunciado impreso; es el de la edición en inglés


def problema_12_22():
    """Fuente en delta de 208 V (abc), líneas de 2 Ω y, en paralelo, una delta de 12 − j15 Ω y una estrella ZY.

    Planteo: la fuente pasa a estrella (Van = 120.1∠−30° V) y la delta a estrella (4 − j5 Ω), en paralelo con ZY;
    Ia = Van/(Zl + ZΔ/3 ∥ ZY).
    """
    van = fase_de_linea(fasor(208, 0))
    ia, ib, ic = _estrella_balanceada(van, 2 + par((12 - 15j) / 3, ZY_12_22))
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'metodo': 'Valores rms. Equivalente por fase: Van = 208∠−30°/√3; Z = 2 + (4 − j5) ∥ (4 + j6) Ω.',
        'nota': 'El enunciado no da ZY y llama ZL = 2 Ω a la impedancia que la figura rotula Zl, la de línea. Se '
        'toma ZY = 4 + j6 Ω, el dato del mismo problema en la edición en inglés; sin la estrella (sólo la delta) '
        'Ia valdría '
        f'{abs(van / (2 + (12 - 15j) / 3)):.4g} A.',
    }


def problema_12_23():
    """Sistema de 202 V rms de línea con una delta de 25∠60° Ω: corriente de línea y potencia con dos wattímetros.

    Planteo: IL = √3·202/25; los wattímetros van en las líneas A y C con la línea B como común:
    W1 = Re(VAB·Ia*) y W2 = Re(VCB·Ic*); su suma es la potencia total.
    """
    vab, vbc, vca = terna(fasor(202, 0))
    _, (ia, _, ic) = _delta_balanceada(vab, fasor(25, 60))
    w1, w2 = vatimetro(vab, ia), vatimetro(-vbc, ic)
    return {
        'a) IL [A]': abs(ia),
        'b) W1 (línea A) [W]': _limpio(w1, w2),
        'b) W2 (línea C) [W]': w2,
        'b) P [W]': w1 + w2,
        'metodo': 'Valores rms. W1 = VL·IL·cos(θ + 30°) = 0 porque θ = 60°; W2 = VL·IL·cos(θ − 30°).',
    }


def problema_12_24():
    """Fuente en delta con Vab = 416∠30° V (abc), línea de 1 + j1 Ω y delta de 60∠30° Ω: corrientes de línea y fase.

    Planteo: estrella equivalente Van = 240.2∠0° V; Ia = Van/(Zl + ZΔ/3); IAB = Ia∠30°/√3.
    """
    van = fase_de_linea(fasor(416, 30))
    ia, ib, ic = _estrella_balanceada(van, (1 + 1j) + fasor(60, 30) / 3)
    iab, ibc, ica = terna(ia * fasor(1 / RAIZ3, 30))
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'IAB [A]': iab,
        'IBC [A]': ibc,
        'ICA [A]': ica,
        'metodo': 'Valores rms. Equivalente por fase: Ia = 240.2/(1 + j1 + 20∠30°); IAB = Ia∠30°/√3.',
        'nota': 'Las corrientes de fase de la fuente en delta son iguales a las de la carga, por simetría.',
    }


# --- Sección 12.6: conexión delta-estrella balanceada ---


def problema_12_25():
    """Fuente en delta (Vab = 440∠10° V, abc), líneas de 3 + j2 Ω y estrella de 10 − j8 Ω: corrientes de línea.

    Planteo: Van = Vab/(√3∠30°) = 254∠−20° V; Ia = Van/(13 − j6).
    """
    ia, ib, ic = _estrella_balanceada(fase_de_linea(fasor(440, 10)), (3 + 2j) + (10 - 8j))
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'metodo': 'Valores rms. Estrella equivalente de la fuente y equivalente por fase con Z = 13 − j6 Ω.',
    }


def problema_12_26():
    """Generador en delta con Vab = 125∠0° V (abc) y estrella de 24 − j15 Ω por fase: corrientes de línea.

    Planteo: Van = 125∠−30°/√3; IaA = Van/(24 − j15).
    """
    ia, ib, ic = _estrella_balanceada(fase_de_linea(fasor(125, 0)), 24 - 15j)
    return {
        'IaA [A]': ia,
        'IbB [A]': ib,
        'IcC [A]': ic,
        'metodo': 'Valores rms. Van = 72.17∠−30° V sobre 28.30∠−32.01° Ω.',
    }


def problema_12_27():
    """Fuente en delta con Vab = 208∠0° V rms, línea de 2 + j1 Ω y estrella de 6 + j4 Ω: tensión de línea en la carga.

    Planteo: Van = 120.1∠−30° V; Ia = Van/(8 + j5); VAN = Ia(6 + j4) y |VAB| = √3·|VAN|.
    """
    van = fase_de_linea(fasor(208, 0))
    ia = van / ((2 + 1j) + (6 + 4j))
    return {
        'VL carga [V]': RAIZ3 * abs(ia * (6 + 4j)),
        'VAB [V]': linea_de_fase(ia * (6 + 4j)),
        'metodo': 'Valores rms. Divisor de tensión por fase: |VAN| = 120.1·|6 + j4|/|8 + j5|; VL = √3·|VAN|.',
    }


def problema_12_28():
    """Carga en estrella de 25∠30° Ω por fase con tensiones de línea de 440 V en secuencia abc.

    Planteo: VAN = VAB/(√3∠30°) e Ia = VAN/Z; las otras se giran ±120°.
    """
    van, vbn, vcn = terna(fase_de_linea(fasor(440, 0)))
    ia, ib, ic = (v / fasor(25, 30) for v in (van, vbn, vcn))
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'VAN [V]': van,
        'VBN [V]': vbn,
        'VCN [V]': vcn,
        'metodo': 'Valores rms. VAN = 254∠−30° V; Ia = VAN/(25∠30°) = 10.16∠−60° A.',
        'nota': 'Se toma VAB = 440∠0° V como referencia.',
    }


# --- Sección 12.7: potencia en un sistema balanceado ---


def problema_12_29():
    """Estrella-delta balanceado: Van = 120∠0° V rms, delta de 51 + j45 Ω y línea de 0.4 + j1.2 Ω.

    Planteo: ZΔ/3 = 17 + j15 Ω; Ia = 120/(17.4 + j16.2); la carga absorbe S = 3·|Ia|²·ZΔ/3.
    """
    z_y = (51 + 45j) / 3
    ia = fasor(120, 0) / ((0.4 + 1.2j) + z_y)
    return {
        'S carga [VA]': 3 * abs(ia) ** 2 * z_y,
        'metodo': 'Valores rms. Equivalente por fase; la potencia de la carga excluye la de la línea.',
    }


def problema_12_30():
    """Estrella-estrella de cuatro hilos con 208 V rms de línea y 30∠45° Ω por fase: potencia promedio.

    Planteo: P = 3·Vp²·cos θ/|Z| = VL²·cos 45°/30.
    """
    vp = 208 / RAIZ3
    s = 3 * vp**2 / fasor(30, 45).conjugate()
    return {
        'P [W]': s.real,
        'metodo': 'Valores rms. P = 3·(208/√3)²·cos 45°/30; el neutro no lleva corriente.',
    }


def problema_12_31():
    """Delta balanceada a 240 V de línea (60 Hz); cada fase toma 6 kW con fp 0.8 en atraso.

    Planteo: Sfase = 7.5 kVA∠36.87°; Zp = VL²/S*; IL = √3·VL/|Zp|; el capacitor por fase anula los 4.5 kvar
    de la fase: C = Q/(ω·VL²).
    """
    s_fase = 6000 / 0.8 * fasor(1, math.degrees(math.acos(0.8)))
    zp = 240**2 / s_fase.conjugate()
    return {
        'a) Zp [Ω]': zp,
        'b) IL [A]': RAIZ3 * 240 / abs(zp),
        'c) C [F]': s_fase.imag / (W60 * 240**2),
        'metodo': 'Valores rms. Zp = VL²/conj(S) por fase; la corriente mínima se logra con fp unitario.',
        'nota': 'El capacitor va en paralelo con cada rama de la delta, a la tensión de línea.',
    }


def problema_12_32():
    """Estrella balanceada a 60 Hz con Vab = 240∠0° V; cada fase toma 5 kW con fp 0.5 en atraso.

    Planteo: Vp = 240/√3; Sfase = 10 kVA∠60°; ZY = Vp²/S*; Ia = Van/ZY con Van = Vab∠−30°/√3.
    """
    van = fase_de_linea(fasor(240, 0))
    s_fase = 5000 / 0.5 * fasor(1, 60)
    z = abs(van) ** 2 / s_fase.conjugate()
    ia, ib, ic = _estrella_balanceada(van, z)
    return {
        'a) ZY [Ω]': z,
        'b) Ia [A]': ia,
        'b) Ib [A]': ib,
        'b) Ic [A]': ic,
        'metodo': 'Valores rms. ZY = Vp²/conj(Sfase) = 1.92∠60° Ω; Ia = 138.6∠−30°/ZY.',
    }


def problema_12_33():
    """Carga en estrella de 4800 VA con 208 V de fase y fp 0.9 en atraso: corriente y tensión de línea.

    Planteo: |S| = 3·Vp·IL, así que IL = 4800/(3·208); VL = √3·208.
    """
    return {
        'IL [A]': 4800 / (3 * 208),
        'VL [V]': RAIZ3 * 208,
        'metodo': 'Valores rms. En estrella la corriente de línea es la de fase: IL = |S|/(3·Vp).',
    }


def problema_12_34():
    """Estrella balanceada de 10 − j16 Ω por fase con 220 V de línea: corriente de línea y potencia compleja.

    Planteo: Vp = 127 V, IL = Vp/|Z|, S = 3·Vp²/Z*.
    """
    vp = 220 / RAIZ3
    z = 10 - 16j
    return {
        'IL [A]': vp / abs(z),
        'S [VA]': 3 * vp**2 / z.conjugate(),
        'metodo': 'Valores rms. S = 3·|Ia|²·Z: la carga es capacitiva (Q < 0).',
    }


def problema_12_35():
    """Una delta de 60 + j30 Ω y una estrella de 40 + j10 Ω en paralelo, en una red de 230 V rms de línea.

    Planteo: la delta pasa a estrella (20 + j10 Ω) en paralelo con la otra; Ia = Vp/Zeq; S = 3·Vp²/Zeq*.
    """
    zeq = par((60 + 30j) / 3, 40 + 10j)
    vp = 230 / RAIZ3
    s = 3 * vp**2 / zeq.conjugate()
    return {
        'a) IL [A]': vp / abs(zeq),
        'b) S [VA]': s,
        'c) fp': s.real / abs(s),
        'metodo': 'Valores rms. Equivalente por fase con las dos cargas en paralelo; fp = P/|S| (en atraso).',
    }


def problema_12_36():
    """Línea de 4 + j1 Ω por fase que entrega 1 MVA con fp 0.75 en atraso a una carga a 4200 V de línea.

    Planteo: Sc = 1 MVA∠41.41°; IL = |S|/(√3·4200); pérdida 3·IL²·4 Ω; Vs = Vp + Ia(4 + j1) por fase.
    """
    vp = fasor(4200 / RAIZ3, 0)
    s_carga = 1e6 * fasor(1, math.degrees(math.acos(0.75)))
    ia = (s_carga / 3 / vp).conjugate()
    zl = 4 + 1j
    vs = vp + ia * zl
    return {
        'a) S carga [VA]': s_carga,
        'a) S fuente [VA]': s_carga + 3 * abs(ia) ** 2 * zl,
        'b) P línea [W]': 3 * abs(ia) ** 2 * zl.real,
        'c) VL fuente [V]': RAIZ3 * abs(vs),
        'metodo': 'Valores rms. Equivalente por fase con Van de la carga como referencia.',
        'nota': 'Se toma 4200 V como la tensión de línea en la carga.',
    }


def problema_12_37():
    """Carga en estrella balanceada de 12 kW con fp 0.6 en adelanto a 208 V de línea: IL y ZL.

    Planteo: |S| = 12/0.6 = 20 kVA; IL = |S|/(√3·208); ZL = (Vp/IL)∠−53.13°.
    """
    s = 12e3 / 0.6
    il = s / (RAIZ3 * 208)
    return {
        'IL [A]': il,
        'ZL [Ω]': fasor(208 / RAIZ3 / il, -math.degrees(math.acos(0.6))),
        'metodo': 'Valores rms. Fp en adelanto: el ángulo de la impedancia es negativo (carga capacitiva).',
    }


def problema_12_38():
    """Estrella de 110 V (abc) con líneas de 1 + j2 Ω, carga de 9 + j12 Ω por fase y neutro de 1 + j2 Ω.

    Planteo: balanceado, el neutro no lleva corriente; Ia = 110/(10 + j14) y S = 3·|Ia|²·(9 + j12).
    """
    ia = fasor(110, 0) / ((1 + 2j) + (9 + 12j))
    return {
        'S carga [VA]': 3 * abs(ia) ** 2 * (9 + 12j),
        'metodo': 'Valores rms. Equivalente por fase: la impedancia del neutro no interviene porque In = 0.',
        'nota': 'La fuente de 110∠240° V es la de −120°: la terna es abc.',
    }


def _circuito_12_39():
    """Circuito de los problemas 12.39 y 12.64, con la fuente en delta reemplazada por su estrella equivalente."""
    van, vbn, vcn = estrella_de_delta(fasor(100, 0), fasor(100, -120), fasor(100, 120))
    return [
        ('V', 'Va', 'a', '0', van),
        ('V', 'Vb', 'b', '0', vbn),
        ('V', 'Vc', 'c', '0', vcn),
        ('Z', 'a', 'A', 5),
        ('Z', 'b', 'B', 5),
        ('Z', 'c', 'C', 5),
        ('Z', 'A', 'B', 8 - 6j),
        ('Z', 'B', 'C', 10),
        ('Z', 'A', 'C', 4 + 3j),
    ]


ZAB_39, ZBC_39, ZCA_39 = 8 - 6j, 10, 4 + 3j


def _corrientes_12_39():
    """Corrientes de línea (IaA, IbB, IcC) y de fase (IAB, IBC, ICA) del circuito de 12.39 y 12.64."""
    v, i = mna(_circuito_12_39())
    lineas = (i['Va'], i['Vb'], i['Vc'])
    fases = ((v['A'] - v['B']) / ZAB_39, (v['B'] - v['C']) / ZBC_39, (v['C'] - v['A']) / ZCA_39)
    return lineas, fases


def problema_12_39():
    """Fuente en delta de 100 V (abc), líneas de 5 Ω y delta desbalanceada: AB 8 − j6, AC 4 + j3, BC 10 Ω.

    Planteo: la fuente pasa a su estrella equivalente; con las tensiones de nodo de la carga se calculan las
    corrientes de fase y P = Σ|I|²·R.
    """
    _, fases = _corrientes_12_39()
    p = sum(abs(i) ** 2 * complex(z).real for i, z in zip(fases, (ZAB_39, ZBC_39, ZCA_39), strict=True))
    return {
        'P carga [W]': p,
        'metodo': 'Valores rms. Análisis nodal con la estrella equivalente de la fuente; P = Σ|Ifase|²·Rfase.',
    }


def problema_12_40():
    """Estrella de 100 V rms (abc), líneas de 1 + j0.5 Ω y delta de 21 + j24 Ω: potencia de la carga.

    Planteo: ZΔ/3 = 7 + j8 Ω; Ia = 100/(8 + j8.5); P = 3·|Ia|²·7 Ω.
    """
    z_y = (21 + 24j) / 3
    ia = 100 / ((1 + 0.5j) + z_y)
    return {
        'P [W]': 3 * abs(ia) ** 2 * z_y.real,
        'metodo': 'Valores rms. Equivalente por fase con la delta pasada a estrella.',
    }


def problema_12_41():
    """Delta balanceada de 5 kW con fp 0.8 en atraso a 400 V eficaces de línea: corriente de línea.

    Planteo: P = √3·VL·IL·fp.
    """
    return {
        'IL [A]': 5000 / (RAIZ3 * 400 * 0.8),
        'metodo': 'Valores rms. IL = P/(√3·VL·fp).',
    }


def problema_12_42():
    """Estrella de 30 − j40 Ω por fase que absorbe 7.2 kW: corriente y tensión de línea.

    Planteo: cada fase disipa 2.4 kW en 30 Ω, así que IL = √(2400/30); Vp = IL·50 Ω y VL = √3·Vp.
    """
    il = math.sqrt(7200 / 3 / 30)
    return {
        'IL [A]': il,
        'VL [V]': RAIZ3 * il * abs(30 - 40j),
        'metodo': 'Valores rms. Sólo la parte resistiva absorbe potencia: P = 3·IL²·R.',
    }


def _s_12_15():
    """Potencia compleja de las dos cargas del circuito de los problemas 12.15 y 12.43."""
    zc = par((24 - 30j) / 3, 12 + 5j)
    ia = fasor(210 / RAIZ3, 0) / ((1 + 1j) + zc)
    return 3 * abs(ia) ** 2 * zc


def problema_12_43():
    """Circuito del problema 12.15: potencia compleja que absorben la delta y la estrella juntas.

    Planteo: con Ia del equivalente por fase, S = 3·|Ia|²·(ZΔ/3 ∥ ZY), sin la potencia de las líneas.
    """
    return {
        'S cargas [VA]': _s_12_15(),
        'metodo': 'Valores rms. Equivalente por fase de 12.15; S = 3·|Ia|²·Zcargas.',
    }


def problema_12_44():
    """Línea de 1 + j3 Ω que alimenta una delta de 12 + j5 kVA con 240 V de línea en la carga.

    Planteo: por fase, VAN = 138.6∠0° V, Ia = (S/3/VAN)*, Van = VAN + Ia(1 + j3); VL = √3·|Van|; el fp de la
    fuente es el coseno del ángulo entre Van e Ia.
    """
    vcarga = fasor(240 / RAIZ3, 0)
    s = 12e3 + 5e3j
    ia = (s / 3 / vcarga).conjugate()
    vs = vcarga + ia * (1 + 3j)
    s_fuente = 3 * potencia(vs, ia)
    return {
        'VL fuente [V]': RAIZ3 * abs(vs),
        'fp fuente': s_fuente.real / abs(s_fuente),
        'metodo': 'Valores rms. Equivalente por fase; fp en atraso (la fuente entrega Q > 0).',
    }


def problema_12_45():
    """Estrella de 450 kW, fp 0.708 en atraso, a 440 V de línea, con línea de 0.5 + j2 Ω: tensión en el generador.

    Planteo: IL = P/(√3·VL·fp) en atraso de acos 0.708; Van = VAN + Ia(0.5 + j2); VL = √3·|Van|.
    """
    vcarga = fasor(440 / RAIZ3, 0)
    il = 450e3 / (RAIZ3 * 440 * 0.708)
    ia = fasor(il, -math.degrees(math.acos(0.708)))
    vs = vcarga + ia * (0.5 + 2j)
    return {
        'IL [A]': il,
        'VL generador [V]': RAIZ3 * abs(vs),
        'metodo': 'Valores rms. Equivalente por fase con VAN de la carga como referencia.',
        'nota': 'Con 834 A la caída en la línea es mayor que la tensión de la carga; el resultado es correcto '
        'para los datos, aunque no sería un sistema realista.',
    }


def problema_12_46():
    """Tres resistencias de 100 Ω en estrella o en delta a 110 V de línea: cuál absorbe más potencia.

    Planteo: en estrella cada resistencia recibe VL/√3 y en delta VL: P = 3·V²/R.
    """
    p_y = 3 * (110 / RAIZ3) ** 2 / 100
    p_d = 3 * 110**2 / 100
    return {
        'P estrella [W]': p_y,
        'P delta [W]': p_d,
        'mayor': 'delta (3 veces la de la estrella)' if p_d > p_y else 'estrella',
        'metodo': 'Valores rms. P = 3·V²/R con la tensión aplicada a cada resistencia.',
    }


def problema_12_47():
    """Tres cargas en paralelo a 13.8 kV: 250 kVA fp 0.8 atraso, 300 kVA fp 0.95 adelanto, 450 kVA fp 1.

    Planteo: se suman las potencias complejas; IL = |S|/(√3·VL) y fp = P/|S|.
    """
    s = 250e3 * fasor(1, math.degrees(math.acos(0.8))) + 300e3 * fasor(1, -math.degrees(math.acos(0.95))) + 450e3
    return {
        'S [VA]': s,
        'IL [A]': abs(s) / (RAIZ3 * 13.8e3),
        'fp': s.real / abs(s),
        'metodo': 'Valores rms. Suma de potencias complejas; el fp resulta en atraso (Q > 0).',
    }


def _circuito_12_48():
    """Elementos del problema 12.48: estrella de 240 V, líneas de 2 + j3 Ω y delta desbalanceada."""
    va, vb, vc = terna(fasor(240, 0))
    zl = 2 + 3j
    return [
        ('V', 'Va', 'a', '0', va),
        ('V', 'Vb', 'b', '0', vb),
        ('V', 'Vc', 'c', '0', vc),
        ('Z', 'a', 'A', zl),
        ('Z', 'b', 'B', zl),
        ('Z', 'c', 'C', zl),
        ('Z', 'A', 'B', 40 + 15j),
        ('Z', 'B', 'C', 60),
        ('Z', 'C', 'A', 18 - 12j),
    ]


def problema_12_48():
    """Estrella de 240 V rms (abc) que alimenta, por líneas de 2 + j3 Ω, una delta de 40 + j15, 60 y 18 − j12 Ω.

    Planteo: análisis nodal con los vértices A, B, C como incógnitas; la potencia de la fuente es Σ Vfase·I*.
    """
    elementos = _circuito_12_48()
    _, i = mna(elementos)
    fuentes = [e for e in elementos if e[0] == 'V']
    return {
        'a) IaA [A]': i['Va'],
        'a) IbB [A]': i['Vb'],
        'a) IcC [A]': i['Vc'],
        'b) S fuente [VA]': sum(potencia(e[4], i[e[1]]) for e in fuentes),
        'metodo': 'Valores rms. Análisis nodal (las impedancias de línea en serie con la delta desbalanceada).',
    }


def problema_12_49():
    """Tres ramas de 20 + j10 Ω a 220 V rms de línea, en delta o en estrella: potencia promedio.

    Planteo: P = 3·V²·R/|Z|² con V = VL en delta y VL/√3 en estrella.
    """
    z = 20 + 10j
    return {
        'a) P delta [W]': 3 * 220**2 * z.real / abs(z) ** 2,
        'b) P estrella [W]': 3 * (220 / RAIZ3) ** 2 * z.real / abs(z) ** 2,
        'metodo': 'Valores rms. Potencia de cada rama |V/Z|²·R; la delta absorbe el triple.',
    }


def problema_12_50():
    """Dos estrellas en paralelo que toman 8 kVA con fp 0.6 en atraso a 240 V rms; una toma 3 kW con fp 1.

    Planteo: S2 = S − S1 = 1.8 + j6.4 kVA; por fase, Z2 = Vp²/(S2/3)*.
    """
    s = 8e3 * fasor(1, math.degrees(math.acos(0.6)))
    s2 = s - 3e3
    return {
        'S2 [VA]': s2,
        'Z2 [Ω]': (240 / RAIZ3) ** 2 / (s2 / 3).conjugate(),
        'metodo': 'Valores rms. Diferencia de potencias complejas; Z = Vp²/conj(S) por fase.',
    }


# --- Sección 12.8: sistemas trifásicos desbalanceados ---

Z1_51, Z2_51, Z3_51 = 8 + 6j, 4.2 - 2.2j, 10.0
V_51 = (fasor(240, 0), fasor(240, 120), fasor(240, -120))  # Vab, Vbc, Vca según las polaridades de la figura


def problema_12_51():
    """Fuente en delta de 240 V unida sin línea a una delta con Z1 (AB) = 8 + j6, Z2 (BC) = 4.2 − j2.2, Z3 (CA) = 10 Ω.

    Planteo: cada rama de la carga está en paralelo con una fuente: IAB = Vab/Z1, IBC = Vbc/Z2, ICA = Vca/Z3; las
    corrientes de línea se obtienen de la LCK en los vértices.
    """
    vab, vbc, vca = V_51
    iab, ibc, ica = vab / Z1_51, vbc / Z2_51, vca / Z3_51
    return {
        'a) IAB [A]': iab,
        'a) IBC [A]': ibc,
        'a) ICA [A]': ica,
        'b) IaA [A]': iab - ica,
        'b) IbB [A]': ibc - iab,
        'b) IcC [A]': ica - ibc,
        'metodo': 'Valores rms. Ley de Ohm en cada rama de la delta y LCK en A, B y C.',
        'nota': 'Por las polaridades de la figura, Vbc = 240∠120° V y Vca = 240∠−120° V: la fuente está en '
        'secuencia acb.',
    }


def problema_12_52():
    """Estrella de cuatro hilos con Van = 120∠120°, Vbn = 120∠0°, Vcn = 120∠−120° V y cargas 20∠60°, 30∠0°, 40∠30° Ω.

    Planteo: el neutro ideal hace independiente cada fase; In = Ia + Ib + Ic.
    """
    corrientes = [fasor(120, a) / z for a, z in ((120, fasor(20, 60)), (0, fasor(30, 0)), (-120, fasor(40, 30)))]
    return {
        'Ia [A]': corrientes[0],
        'Ib [A]': corrientes[1],
        'Ic [A]': corrientes[2],
        'In [A]': sum(corrientes),
        'metodo': 'Valores rms. Ia = Van/ZAN, etc.; In = Ia + Ib + Ic, de N a n por el neutro.',
    }


Z_53 = (100j, 60.0, 80.0)
Z_53_RESISTIVA = (100.0, 60.0, 80.0)


def _estrella_flotante_53(impedancias):
    """Corrientes de línea, potencia compleja y VNn de la estrella sin neutro de 12.53 con esas impedancias."""
    v = terna(fasor(240, 0))
    vnn = millman(v, impedancias)
    corrientes = tuple((vf - vnn) / z for vf, z in zip(v, impedancias, strict=True))
    s = sum(abs(i) ** 2 * z for i, z in zip(corrientes, impedancias, strict=True))
    return corrientes, s, vnn


def problema_12_53():
    """Estrella de 240 V rms (abc) sin neutro, con j100 Ω en la fase a, 60 Ω en la b y 80 Ω en la c.

    Planteo: Millman da la tensión del neutro de la carga, VNn = Σ(V/Z)/Σ(1/Z); Ia = (Van − VNn)/ZA, etc.;
    sólo las resistencias absorben potencia.
    """
    (ia, ib, ic), s, vnn = _estrella_flotante_53(Z_53)
    (ra, rb, rc), sr, _ = _estrella_flotante_53(Z_53_RESISTIVA)
    otra = 'con 100 Ω resistivo: '
    return {
        'a) Ia [A]': ia,
        'a) Ib [A]': ib,
        'a) Ic [A]': ic,
        'b) P [W]': s.real,
        'b) S [VA]': s,
        'VNn [V]': vnn,
        otra + 'a) Ia [A]': ra,
        otra + 'a) Ib [A]': rb,
        otra + 'a) Ic [A]': rc,
        otra + 'b) P [W]': sr.real,
        'metodo': 'Valores rms. Millman para el neutro flotante de la carga; S = Σ|I|²·Z.',
        'nota': 'La rama de la fase a está dibujada como una bobina pero rotulada 100 Ω, sin j, así que admite dos '
        'lecturas. La respuesta principal sigue el símbolo y la toma como una reactancia inductiva j100 Ω; los '
        'valores marcados «con 100 Ω resistivo» siguen el rótulo y la toman como un resistor de 100 Ω.',
    }


Z_54 = (80.0, 60 + 90j, 80j)


def problema_12_54():
    """Estrella de 210 V rms (abc) con neutros unidos y cargas de 80, 60 + j90 y j80 Ω.

    Planteo: con el neutro, Ia = Van/ZA, etc.; S = Σ V·I*.
    """
    v = terna(fasor(210, 0))
    i = [vf / z for vf, z in zip(v, Z_54, strict=True)]
    return {
        'Ia [A]': i[0],
        'Ib [A]': i[1],
        'Ic [A]': i[2],
        'S [VA]': sum(potencia(vf, x) for vf, x in zip(v, i, strict=True)),
        'metodo': 'Valores rms. Cada fase con su tensión de fase; S = Σ Vfase·conj(I).',
    }


def problema_12_55():
    """Delta desbalanceada (AB j25 Ω, BC 30∠30° Ω, CA 40 Ω) a 240 V rms de línea en secuencia abc.

    Planteo: IAB = VAB/ZAB, IBC = VBC/ZBC, ICA = VCA/ZCA; S = Σ V·I*.
    """
    vab, vbc, vca = terna(fasor(240, 0))
    i = (vab / 25j, vbc / fasor(30, 30), vca / 40)
    return {
        'IAB [A]': i[0],
        'IBC [A]': i[1],
        'ICA [A]': i[2],
        'S [VA]': sum(potencia(v, x) for v, x in zip((vab, vbc, vca), i, strict=True)),
        'metodo': 'Valores rms. Ley de Ohm en cada rama de la delta.',
        'nota': 'Se toma VAB = 240∠0° V como referencia; S no depende de esa elección.',
    }


def problema_12_56():
    """Estrella de 440 V (abc) unida sin línea a una delta: AB j10 Ω, BC 20 Ω, CA −j5 Ω.

    Planteo: las tensiones de línea quedan aplicadas a cada rama; Ia = IAB − ICA, etc.; P se obtiene del resistor y
    S de la fuente es Σ Vfase·I*.
    """
    vf = terna(fasor(440, 0))
    vab, vbc, vca = terna(linea_de_fase(vf[0]))
    iab, ibc, ica = vab / 10j, vbc / 20, vca / -5j
    ia, ib, ic = iab - ica, ibc - iab, ica - ibc
    return {
        'a) Ia [A]': ia,
        'a) Ib [A]': ib,
        'a) Ic [A]': ic,
        'b) P [W]': abs(ibc) ** 2 * 20,
        'c) S fuente [VA]': sum(potencia(v, i) for v, i in zip(vf, (ia, ib, ic), strict=True)),
        'metodo': 'Valores rms. Vab = 762.1∠30° V; corrientes de fase por ley de Ohm y de línea por LCK.',
    }


Z_57 = (80 + 50j, 20 + 30j, 60 - 40j)


def problema_12_57():
    """Estrella de 110 V (abc) con carga en estrella desbalanceada sin neutro: 80 + j50, 20 + j30 y 60 − j40 Ω.

    Planteo: Millman, VNn = Σ(V/Z)/Σ(1/Z); Ia = (Va − VNn)/ZA, etc.
    """
    v = terna(fasor(110, 0))
    vnn = millman(v, Z_57)
    ia, ib, ic = ((vf - vnn) / z for vf, z in zip(v, Z_57, strict=True))
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'VNn [V]': vnn,
        'metodo': 'Valores rms. Millman para el neutro flotante; las tres corrientes suman cero.',
    }


# --- Sección 12.9: PSpice para circuitos trifásicos (resueltos con ngspice) ---


def problema_12_58():
    """El circuito de cuatro hilos del problema 12.10, resuelto ahora como red completa (análisis nodal).

    Planteo: las tres fuentes, las líneas de 2 Ω, las cargas y el neutro ideal en una sola red; la corriente del
    neutro es la que vuelve de N a n.
    """
    va, vb, vc = terna(fasor(220, 0))
    elementos = [
        ('V', 'Va', 'a', '0', va),
        ('V', 'Vb', 'b', '0', vb),
        ('V', 'Vc', 'c', '0', vc),
        ('Z', 'a', 'A', 2),
        ('Z', 'b', 'B', 2),
        ('Z', 'c', 'C', 2),
        ('Z', 'A', 'N', 25 - 10j),
        ('Z', 'B', 'N', 20),
        ('Z', 'C', 'N', 10 + 5j),
        ('V', 'Vneutro', 'N', '0', 0),
    ]
    _, i = mna(elementos)
    return {
        'Ia [A]': i['Va'],
        'Ib [A]': i['Vb'],
        'Ic [A]': i['Vc'],
        'In [A]': -i['Vneutro'],
        'metodo': 'Valores rms. Red completa por análisis nodal y simulación .ac de ngspice (en las pruebas); '
        'coincide con la solución por fases de 12.10.',
    }


def _cargas_12_59(c_en_c=False):
    """Impedancias de la estrella del problema 12.59 a 60 Hz; c_en_c=True toma la rama C como capacitor de 10 mF."""
    zc = 1 / (1j * W60 * 10e-3) if c_en_c else 1j * W60 * 10e-3
    return 1 / (1j * W60 * 0.2e-3), 40.0, zc


def _tensiones_12_59(c_en_c=False):
    """Tensiones de fase de la carga (VAN, VBN, VCN) del problema 12.59, por Millman."""
    v = terna(fasor(100, 0))
    z = _cargas_12_59(c_en_c)
    vnn = millman(v, z)
    return tuple(vf - vnn for vf in v)


def problema_12_59():
    """Estrella de 100 V (abc) a 60 Hz con carga en estrella sin neutro: A 0.2 mF, B 40 Ω, C una bobina de 10 mH.

    Planteo: Millman da VNn; VAN = Van − VNn, etc.
    """
    van, vbn, vcn = _tensiones_12_59()
    alternativa = _tensiones_12_59(c_en_c=True)
    return {
        'VAN [V]': van,
        'VBN [V]': vbn,
        'VCN [V]': vcn,
        'metodo': 'Valores rms. ZA = −j13.26 Ω, ZB = 40 Ω, ZC = j3.770 Ω; Millman y simulación .ac a 60 Hz.',
        'nota': 'La rama C está dibujada como bobina pero rotulada 10 mF; se toma 10 mH. Si fuera un capacitor de '
        f'10 mF, |VAN|, |VBN| y |VCN| valdrían {abs(alternativa[0]):.4g}, {abs(alternativa[1]):.4g} y '
        f'{abs(alternativa[2]):.4g} V.',
    }


Z_60 = (15 - 10j, 30 + 20j, 12 + 5j)


def problema_12_60():
    """Sistema monofásico de tres hilos: dos fuentes de 220∠0° V en serie con el punto medio a tierra.

    Hilos de 4 Ω; Z1 = 15 − j10 Ω entre el hilo superior y el neutro, Z2 = 30 + j20 Ω entre el neutro y el
    inferior, Z3 = 12 + j5 Ω entre los hilos extremos. Planteo: análisis nodal; Io baja por Z3.
    """
    z1, z2, z3 = Z_60
    elementos = [
        ('V', 'V1', 's1', '0', 220),
        ('V', 'V2', '0', 's2', 220),
        ('Z', 's1', 'x', 4),
        ('Z', '0', 'm', 4),
        ('Z', 's2', 'y', 4),
        ('Z', 'x', 'm', z1),
        ('Z', 'm', 'y', z2),
        ('Z', 'x', 'y', z3),
    ]
    v, _ = mna(elementos)
    return {
        'Io [A]': (v['x'] - v['y']) / z3,
        'metodo': 'Valores rms. Análisis nodal y simulación .ac de ngspice (en las pruebas).',
    }


def problema_12_61():
    """Estrella de 240 V (abc), líneas de 4 + j3 Ω, una delta de capacitores de −j36 Ω y una estrella de 10 + j15 Ω.

    Planteo: balanceado; la delta pasa a −j12 Ω por fase, en paralelo con 10 + j15 Ω; Ia = Van/(Zl + Zp) y VBN es
    la tensión de fase de la carga en la fase b.
    """
    zp = par(-36j / 3, 10 + 15j)
    ia, _, _ = _estrella_balanceada(fasor(240, 0), (4 + 3j) + zp)
    return {
        'IaA [A]': ia,
        'VBN [V]': ia * zp * fasor(1, -120),
        'metodo': 'Valores rms. Equivalente por fase: −j12 ∥ (10 + j15) en serie con 4 + j3 Ω.',
    }


def _circuito_12_62():
    """Elementos del problema 12.62 a 60 Hz, con la fuente en delta reemplazada por su estrella equivalente."""
    van, vbn, vcn = estrella_de_delta(fasor(110, 0), fasor(110, -120), fasor(110, 120))
    zl = 1 + 1j * W60 * 2e-3
    return [
        ('V', 'Va', 'a', '0', van),
        ('V', 'Vb', 'b', '0', vbn),
        ('V', 'Vc', 'c', '0', vcn),
        ('Z', 'a', 'A', zl),
        ('Z', 'b', 'B', zl),
        ('Z', 'c', 'C', zl),
        ('Z', 'A', 'N', 16),
        ('Z', 'B', 'N', 1 / (1j * W60 * 133e-6)),
        ('Z', 'C', 'N', 1j * W60 * 27e-3),
    ]


def problema_12_62():
    """Fuente en delta de 110 V (abc) a 60 Hz, líneas de 1 Ω y 2 mH, estrella de 16 Ω, 133 µF y 27 mH sin neutro.

    Planteo: las corrientes de línea se obtienen de la estrella equivalente de la fuente; dentro de la delta, con las
    tres fuentes iguales, la corriente que circula es nula y Iab = (IbB − IaA)/3.
    """
    _, i = mna(_circuito_12_62())
    return {
        'Iab [A]': (i['Vb'] - i['Va']) / 3,
        'IbB [A]': i['Vb'],
        'metodo': 'Valores rms. Análisis nodal con la estrella equivalente y simulación .ac de la delta a 60 Hz.',
        'nota': 'Iab es la corriente que recorre la fuente Vab de a hacia b; con fuentes ideales sólo queda fijada '
        'si las tres fuentes tienen la misma impedancia interna (en la simulación, 1 µΩ cada una).',
    }


def _circuito_12_63():
    """Elementos del problema 12.63: estrella de 220 V, líneas de 2 + j Ω y delta desbalanceada."""
    va, vb, vc = terna(fasor(220, 0))
    zl = 2 + 1j
    return [
        ('V', 'Va', 'a', '0', va),
        ('V', 'Vb', 'b', '0', vb),
        ('V', 'Vc', 'c', '0', vc),
        ('Z', 'a', 'A', zl),
        ('Z', 'b', 'B', zl),
        ('Z', 'c', 'C', zl),
        ('Z', 'A', 'B', 40 + 20j),
        ('Z', 'B', 'C', 50 - 30j),
        ('Z', 'A', 'C', 25),
    ]


def problema_12_63():
    """Estrella de 220 V (abc), líneas de 2 + j1 Ω y delta desbalanceada: AB 40 + j20, BC 50 − j30, AC 25 Ω.

    Planteo: análisis nodal; IAC = (VA − VC)/25 Ω.
    """
    v, i = mna(_circuito_12_63())
    return {
        'IaA [A]': i['Va'],
        'IAC [A]': (v['A'] - v['C']) / 25,
        'metodo': 'Valores rms. Análisis nodal y simulación .ac de ngspice (en las pruebas).',
        'nota': 'La figura rotula Z1 a las impedancias de línea; se leen como Zl = 2 + j1 Ω, el dato del '
        'enunciado, y Z1 = 40 + j20 Ω es sólo la rama AB.',
    }


def problema_12_64():
    """El circuito del problema 12.39: corrientes de línea y de fase de la delta desbalanceada.

    Planteo: el mismo análisis nodal de 12.39.
    """
    (ia, ib, ic), (iab, ibc, ica) = _corrientes_12_39()
    return {
        'IaA [A]': ia,
        'IbB [A]': ib,
        'IcC [A]': ic,
        'IAB [A]': iab,
        'IBC [A]': ibc,
        'ICA [A]': ica,
        'metodo': 'Valores rms. Análisis nodal con la estrella equivalente; la simulación usa la delta de fuentes.',
    }


def problema_12_65():
    """Fuente en delta de 240 V (Vab a 10°, abc) con 0.2 + j1 Ω internos, líneas de 0.6 + j0.5 Ω y delta de 30 − j20 Ω.

    Planteo: la fuente con su impedancia interna pasa a estrella (Van = 138.6∠−20° V, Zs/3) y la carga a
    estrella (Z/3); Ia = Van/(Zs/3 + Zl + Z/3).
    """
    van = fase_de_linea(fasor(240, 10))
    ia, ib, ic = _estrella_balanceada(van, (0.2 + 1j) / 3 + (0.6 + 0.5j) + (30 - 20j) / 3)
    return {
        'IaA [A]': ia,
        'IbB [A]': ib,
        'IcC [A]': ic,
        'metodo': 'Valores rms. Equivalente por fase con la fuente y la carga en estrella.',
    }


# --- Sección 12.10: aplicaciones ---

R_66 = (48.0, 40.0, 60.0)


def problema_12_66():
    """Red de cuatro hilos de 208 V de línea con una estrella resistiva (48, 40 y 60 Ω) y tres wattímetros.

    Planteo: con neutro ideal cada resistencia recibe Vp = 208/√3; cada wattímetro lee V²/R de su fase.
    """
    vp = 208 / RAIZ3
    v = terna(fasor(vp, 0))
    i1, i2, i3 = (vf / r for vf, r in zip(v, R_66, strict=True))
    w = [vatimetro(vf, i) for vf, i in zip(v, (i1, i2, i3), strict=True)]
    return {
        'a) Vp [V]': vp,
        'b) I1 [A]': i1,
        'b) I2 [A]': i2,
        'b) I3 [A]': i3,
        'b) In [A]': -(i1 + i2 + i3),
        'c) W1 [W]': w[0],
        'c) W2 [W]': w[1],
        'c) W3 [W]': w[2],
        'd) P [W]': sum(w),
        'metodo': 'Valores rms. Ley de Ohm por fase con V1n = 120.1∠0° V (abc); cada lectura es Vp²/R.',
        'nota': 'In se cuenta en el sentido de su flecha, hacia la carga: In = −(I1 + I2 + I3).',
    }


def problema_12_67():
    """Cuatro hilos a 120 V de fase: motor balanceado de 260 kVA (fp 0.85 atraso) y focos de 24, 15 y 9 kW.

    Planteo: cada wattímetro (bobina de tensión a neutro) lee el tercio de la potencia activa del motor más los
    focos de su fase; por el neutro sólo vuelve la suma de las corrientes de los focos, porque las del motor suman
    cero.
    """
    p_motor = 260e3 * 0.85 / 3
    focos = (24e3, 15e3, 9e3)
    v = terna(fasor(120, 0))
    i_n = sum((p / vf).conjugate() for p, vf in zip(focos, v, strict=True))
    return {
        'a) Wa [W]': p_motor + focos[0],
        'a) Wb [W]': p_motor + focos[1],
        'a) Wc [W]': p_motor + focos[2],
        'b) In [A]': i_n,
        'metodo': 'Valores rms. Motor: 221 kW repartidos en tres; In = Σ P/Vfase de los focos (fp 1), de la carga a '
        'la fuente.',
    }


def problema_12_68():
    """Alternador en estrella con 330 V de línea, 8.4 A de línea y 4.5 kW: S, fp, corriente y tensión de fase.

    Planteo: |S| = √3·VL·IL; fp = P/|S|; en estrella la corriente de fase es la de línea y Vp = VL/√3.
    """
    s = RAIZ3 * 330 * 8.4
    return {
        'a) |S| [VA]': s,
        'b) fp': 4500 / s,
        'c) Ip [A]': 8.4,
        'd) Vp [V]': 330 / RAIZ3,
        'metodo': 'Valores rms. Relaciones de la conexión en estrella.',
    }


def problema_12_69():
    """Tres cargas balanceadas: 16 kVA fp 0.85 atraso, 12 kVA fp 0.6 atraso y 8 kW con fp 1, a 208 V de línea.

    Planteo: se suman las potencias complejas; IL = |S|/(√3·208). La línea de 0.4 − j0.8 Ω agrega 3·IL²·Zl a lo
    que entrega la fuente.
    """
    s = 16e3 * fasor(1, math.degrees(math.acos(0.85))) + 12e3 * fasor(1, math.degrees(math.acos(0.6))) + 8e3
    il = abs(s) / (RAIZ3 * 208)
    return {
        'IL [A]': il,
        'S cargas [VA]': s,
        'S fuente [VA]': s + 3 * il**2 * (0.4 - 0.8j),
        'metodo': 'Valores rms. Suma de potencias complejas; la de la fuente incluye la línea.',
    }


def problema_12_70():
    """Motor en estrella a 240 V de línea y 6 A, medido con dos wattímetros que leen 1200 W y −400 W.

    Planteo: tan θ = √3·(P2 − P1)/(P1 + P2) da el ángulo de la carga; |Zp| = Vp/IL.
    """
    p1, p2 = 1200.0, -400.0
    theta = math.degrees(math.atan(RAIZ3 * (p2 - p1) / (p1 + p2)))
    return {
        'P [W]': p1 + p2,
        'Q [var]': RAIZ3 * (p2 - p1),
        'fp': math.cos(math.radians(theta)),
        'Zp [Ω]': fasor(240 / RAIZ3 / 6, theta),
        'metodo': 'Valores rms. Método de los dos wattímetros: P = P1 + P2, Q = √3(P2 − P1); Zp = (240/√3)/6∠θ.',
        'nota': 'El enunciado da P1 = 1200 Ω; un wattímetro mide potencia, así que se lee 1200 W. Con P1 > P2 la '
        'fórmula da θ = −73.90°, una carga capacitiva (fp en adelanto); un motor es inductivo, así que '
        'probablemente las lecturas están intercambiadas y la impedancia sería 23.09∠73.90° Ω con fp 0.2774 en '
        'atraso. Los datos no son del todo coherentes: P/(√3·VL·IL) = 0.3208, no 0.2774.',
    }


def _delta_12_71():
    """Corrientes de línea Ia, Ib, Ic del problema 12.71 y las tensiones de línea usadas."""
    vab, vbc, vca = terna(fasor(208, 0))
    iab, ibc, ica = vab / 20, vbc / (10 - 10j), vca / (12 + 5j)
    return (vab, vbc, vca), (iab, ibc, ica), (iab - ica, ibc - iab, ica - ibc)


def problema_12_71():
    """Delta desbalanceada (AB 20 Ω, BC 10 − j10 Ω, CA 12 + j5 Ω) con Vab = 208∠0° V, abc, y dos wattímetros.

    W1 en la línea a y W2 en la línea c, con sus bobinas de tensión a la línea b. Planteo: W1 = Re(Vab·Ia*),
    W2 = Re(Vcb·Ic*); la potencia aparente total es |Σ Vfase·Ifase*|.
    """
    (vab, vbc, vca), fases, (ia, _, ic) = _delta_12_71()
    s = sum(potencia(v, i) for v, i in zip((vab, vbc, vca), fases, strict=True))
    return {
        'a) W1 [W]': vatimetro(vab, ia),
        'a) W2 [W]': vatimetro(-vbc, ic),
        'b) |S| [VA]': abs(s),
        'S [VA]': s,
        'metodo': 'Valores rms. Ley de Ohm en la delta, LCK en los vértices; W1 + W2 = P total aunque la carga esté '
        'desbalanceada.',
    }


def problema_12_72():
    """La delta de 2 − j3 Ω del problema 12.11 (Van = 120∠0°) medida con dos wattímetros en las líneas a y c.

    Planteo: W1 = Re(Vab·Ia*) y W2 = Re(Vcb·Ic*); en una carga balanceada valen VL·IL·cos(θ ± 30°).
    """
    vab, vbc, _ = terna(linea_de_fase(fasor(120, 0)))
    _, (ia, _, ic) = _delta_balanceada(vab, 2 - 3j)
    w1, w2 = vatimetro(vab, ia), vatimetro(-vbc, ic)
    return {
        'W1 [W]': w1,
        'W2 [W]': w2,
        'P [W]': w1 + w2,
        'metodo': 'Valores rms. θ = −56.31° (capacitiva): W1 = VL·IL·cos(θ + 30°), W2 = VL·IL·cos(θ − 30°).',
        'nota': 'W1 tiene la bobina de corriente en la línea a y la de tensión entre a y b; W2, la de corriente en c '
        'y la de tensión entre c y b.',
    }


def problema_12_73():
    """Dos fuentes de 240 V (−60° y −120°) contra una línea común a tierra alimentan una delta de 10 + j30 Ω.

    Las tensiones de las líneas exteriores respecto de la común son Vt = 240∠−60° y Vb = 240∠−120° V; los
    wattímetros miden la corriente de cada línea exterior y la tensión respecto de la común.
    Planteo: W = Re(V·I*) de cada línea exterior; la suma es la potencia de la delta.
    """
    z = 10 + 30j
    vt, vb = fasor(240, -60), fasor(240, -120)
    it, ib = vt / z + (vt - vb) / z, vb / z + (vb - vt) / z
    return {
        'W1 [W]': vatimetro(vt, it),
        'W2 [W]': vatimetro(vb, ib),
        'P [W]': vatimetro(vt, it) + vatimetro(vb, ib),
        'metodo': 'Valores rms. Las tres tensiones de línea valen 240 V (la delta está balanceada); corrientes de '
        'línea por LCK.',
        'nota': 'El conductor de las bobinas de tensión cruza sin puente la línea común: por la convención del '
        'libro es una unión, y cada bobina queda entre su línea y la común.',
    }


def problema_12_74():
    """Dos fuentes de 208 V (0° y −60°) contra una línea común alimentan una estrella de 60 − j30 Ω sin neutro.

    Las líneas exteriores están a Vt = 208∠0° y Vb = 208∠−60° V respecto de la común. Planteo: el centro de la
    estrella queda en (Vt + 0 + Vb)/3 (Millman con ramas iguales); W = Re(V·I*) de cada línea exterior.
    """
    z = 60 - 30j
    vt, vb = fasor(208, 0), fasor(208, -60)
    vs = millman((vt, 0, vb), (z, z, z))
    it, ib = (vt - vs) / z, (vb - vs) / z
    return {
        'W1 [W]': vatimetro(vt, it),
        'W2 [W]': vatimetro(vb, ib),
        'P [W]': vatimetro(vt, it) + vatimetro(vb, ib),
        'metodo': 'Valores rms. Millman para el centro de la estrella; las lecturas suman 3·Vp²·R/|Z|².',
        'nota': 'Como en 12.73, el cruce sin puente une las bobinas de tensión a la línea común.',
    }


def problema_12_75():
    """Corriente por un cuerpo de 600 Ω entre los bornes de una batería de 12 V y los de un tomacorriente de 120 V.

    Planteo: ley de Ohm, I = V/R (en el tomacorriente, corriente eficaz).
    """
    return {
        'a) I [A]': 12 / 600,
        'b) I [A]': 120 / 600,
        'metodo': 'I = V/R; la de b) es un valor rms.',
    }


def problema_12_76():
    """Pérdidas por efecto Joule de un aparato de 120 V frente a uno de 240 V de la misma potencia.

    Planteo: con la misma potencia, I = P/V; las pérdidas I²R en un mismo conductor son proporcionales a 1/V².
    """
    return {
        'pérdidas (120 V)/(240 V)': (240 / 120) ** 2,
        'metodo': 'I = P/V, así que I²R = P²R/V²: a la mitad de tensión, el doble de corriente y cuatro veces las '
        'pérdidas.',
        'nota': 'Se supone la misma resistencia R del cableado y del aparato en los dos casos.',
    }


# --- Problemas de mayor extensión ---


def problema_12_77():
    """Generador que entrega 3.6 kVA con fp 0.85 en atraso; la carga recibe 2.5 kW y cada línea pierde 80 W.

    Planteo: la potencia activa del generador es 3.6·0.85 = 3.06 kW; lo que no llega a la carga ni se pierde en
    las líneas se atribuye al generador.
    """
    p_gen = 3600 * 0.85
    return {
        'P generador [W]': p_gen,
        'pérdidas generador [W]': p_gen - 2500 - 3 * 80,
        'metodo': 'Balance de potencia activa: 3060 W = 2500 W + 240 W + pérdidas.',
    }


def problema_12_78():
    """Carga inductiva en estrella de 51 kW y 60 kVA a 440 V, 60 Hz: capacitor por fase para fp 0.95 en atraso.

    Planteo: Q = √(60² − 51²) kvar; la nueva Q es P·tan(acos 0.95); cada capacitor aporta un tercio de la
    diferencia a la tensión de fase: C = Qc/(ω·Vp²).
    """
    p, s = 51e3, 60e3
    q1 = math.sqrt(s**2 - p**2)
    q2 = p * math.tan(math.acos(0.95))
    qc = (q1 - q2) / 3
    return {
        'Qc por fase [var]': qc,
        'C [F]': qc / (W60 * (440 / RAIZ3) ** 2),
        'metodo': 'Valores rms. Corrección del fp por fase, con el capacitor a Vp = 254 V.',
    }


def problema_12_79():
    """Generador abc con Van = 255∠0° V, líneas de 2 Ω y motor en estrella de 12 + j5 Ω por fase.

    Planteo: Ia = Van/(14 + j5); VAN = Ia·(12 + j5).
    """
    zc = 12 + 5j
    ia, ib, ic = _estrella_balanceada(fasor(255, 0), 2 + zc)
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'VAN [V]': ia * zc,
        'VBN [V]': ib * zc,
        'VCN [V]': ic * zc,
        'metodo': 'Valores rms. Equivalente por fase.',
    }


def problema_12_80():
    """Tres cargas: 6 kVA fp 0.83 atraso, una desconocida y 8 kW fp 0.7071 adelanto; total 84.6 A a 208 V, fp 0.8.

    Planteo: Stotal = √3·208·84.6∠36.87°; la carga desconocida es Stotal − S1 − S3.
    """
    s_total = RAIZ3 * 208 * 84.6 * fasor(1, math.degrees(math.acos(0.8)))
    s1 = 6e3 * fasor(1, math.degrees(math.acos(0.83)))
    s3 = 8e3 / 0.7071 * fasor(1, -math.degrees(math.acos(0.7071)))
    s2 = s_total - s1 - s3
    return {
        'S2 [VA]': s2,
        '|S2| [VA]': abs(s2),
        'fp2': s2.real / abs(s2),
        'metodo': 'Valores rms. Diferencia de potencias complejas; fp2 en atraso (Q2 > 0).',
    }


def problema_12_81():
    """Cuatro cargas balanceadas (150 kVA fp 0.8 adelanto, 100 kW, 200 kVA fp 0.6 atraso, 80 kW + 95 kvar) a 480 V.

    Línea de 0.02 + j0.05 Ω por fase. Planteo: Stotal; por fase Ia = (S/3/VAN)* y Van = VAN + Ia·Zl.
    """
    s = 150e3 * fasor(1, -math.degrees(math.acos(0.8))) + 100e3 + 200e3 * fasor(1, math.degrees(math.acos(0.6)))
    s += 80e3 + 95e3j
    vcarga = fasor(480 / RAIZ3, 0)
    ia = (s / 3 / vcarga).conjugate()
    return {
        'S cargas [VA]': s,
        'VL fuente [V]': RAIZ3 * abs(vcarga + ia * (0.02 + 0.05j)),
        'metodo': 'Valores rms. Equivalente por fase con VAN de las cargas como referencia.',
    }


def problema_12_82():
    """Línea de 2 + j6 Ω que alimenta una estrella de 400 kVA fp 0.8 atraso y una delta de 10 + j8 Ω a 2400 V.

    Planteo: S2 = 3·VL²/ZΔ*; por fase Ia = (S/3/VAN)* y Van = VAN + Ia·Zl.
    """
    s = 400e3 * fasor(1, math.degrees(math.acos(0.8))) + 3 * 2400**2 / (10 + 8j).conjugate()
    vcarga = fasor(2400 / RAIZ3, 0)
    ia = (s / 3 / vcarga).conjugate()
    return {
        'VL fuente [V]': RAIZ3 * abs(vcarga + ia * (2 + 6j)),
        'S cargas [VA]': s,
        'metodo': 'Valores rms. Suma de las potencias de las dos cargas y equivalente por fase de la línea.',
    }


def problema_12_83():
    """Motor de 120 hp, rendimiento 95 % y fp 0.707 en atraso, en paralelo con un calefactor de 80 kW, a 480 V.

    Planteo: el motor toma 120·746/0.95 W y Q = P·tan(acos 0.707); IL = |S|/(√3·480).
    """
    p_motor = 120 * 746 / 0.95
    s = p_motor * (1 + 1j * math.tan(math.acos(0.707))) + 80e3
    return {
        'S [VA]': s,
        'IL [A]': abs(s) / (RAIZ3 * 480),
        'metodo': 'Valores rms. La potencia de entrada del motor es la de salida sobre el rendimiento.',
    }


def _corrientes_12_84():
    """Corrientes Ia, Ib, Ic, In del problema 12.84 y las componentes del motor, del capacitor y de los focos."""
    van, vbn, vcn = terna(fasor(440 / RAIZ3, 0))
    s_motor = 4e3 * fasor(1, math.degrees(math.acos(0.72)))
    ia_m, ib_m, ic_m = ((s_motor / 3 / v).conjugate() for v in (van, vbn, vcn))
    i_cap = (-1.8e3j / (van - vbn)).conjugate()  # de a hacia b por el capacitor
    i_luz = (800 / vcn).conjugate()  # de c al neutro por los focos
    return ia_m + i_cap, ib_m - i_cap, ic_m + i_luz, -i_luz


def problema_12_84():
    """Motor en delta de 4 kVA (fp 0.72 atraso) a 440 V, capacitor de 1.8 kvar entre a y b y 800 W entre c y neutro.

    Planteo: con Van = 254∠0° V, el motor toma Ia = (S/3/Van)* en cada fase; el capacitor lleva
    (−j1800/Vab)* de a a b; los focos, (800/Vcn)* de c al neutro.
    """
    ia, ib, ic, i_n = _corrientes_12_84()
    return {
        'Ia [A]': ia,
        'Ib [A]': ib,
        'Ic [A]': ic,
        'In [A]': i_n,
        'metodo': 'Valores rms. Superposición de las corrientes de cada carga a partir de su potencia compleja.',
        'nota': 'In se cuenta en el sentido de su flecha, hacia las cargas: es la corriente de los focos cambiada '
        'de signo.',
    }


def problema_12_85():
    """Calefactor trifásico resistivo en estrella de 27 kW a 240 V de línea: diseño.

    Planteo: cada fase disipa 9 kW con Vp = 240/√3; R = Vp²/P.
    """
    vp = 240 / RAIZ3
    r = vp**2 / 9e3
    return {
        'R por fase [Ω]': r,
        'IL [A]': vp / r,
        'metodo': 'Valores rms. Tres resistencias iguales en estrella, 9 kW cada una.',
        'nota': 'Es un diseño posible: también sirven varios elementos por fase siempre que cada fase sume la misma '
        'resistencia.',
    }


def _circuito_12_86():
    """Elementos del sistema monofásico de tres hilos del problema 12.86."""
    return [
        ('V', 'V1', 'a', '0', 120),
        ('V', 'V2', '0', 'b', 120),
        ('Z', 'a', 'A', 1),
        ('Z', '0', 'N', 1),
        ('Z', 'b', 'B', 1),
        ('Z', 'A', 'N', 24 - 2j),
        ('Z', 'N', 'B', 15 + 4j),
    ]


def problema_12_86():
    """Sistema monofásico de tres hilos: dos fuentes de 120 V rms, hilos de 1 Ω, cargas de 24 − j2 y 15 + j4 Ω.

    Planteo: análisis nodal; cada corriente es la caída en su hilo de 1 Ω.
    """
    v, _ = mna(_circuito_12_86())
    return {
        'IaA [A]': v['a'] - v['A'],
        'IbB [A]': v['b'] - v['B'],
        'InN [A]': -v['N'],
        'metodo': 'Valores rms. Análisis nodal; las tres corrientes suman cero.',
    }


def _circuito_12_87():
    """Elementos del sistema monofásico de tres hilos del problema 12.87 a 60 Hz."""
    return [
        ('V', 'V1', 's1', '0', 115),
        ('V', 'V2', '0', 's2', 115),
        ('Z', 's1', 'T', 1),
        ('Z', '0', 'M', 2),
        ('Z', 's2', 'B', 1),
        ('Z', 'T', 'M', 20),
        ('Z', 'M', 'B', 30),
        ('Z', 'T', 'B', 15 + 1j * W60 * 50e-3),
    ]


def problema_12_87():
    """Monofásico de tres hilos con dos fuentes de 115∠0° V a 60 Hz: hilos de 1 Ω, neutro de 2 Ω.

    Cargas: 20 Ω entre el hilo superior y el neutro, 30 Ω entre el neutro y el inferior, 15 Ω con 50 mH entre
    los extremos. Planteo: análisis nodal; S = V·I* de cada fuente, con la corriente que sale de su borne +.
    """
    v, i = mna(_circuito_12_87())
    return {
        'In [A]': -v['M'] / 2,
        'S1 [VA]': potencia(115, i['V1']),
        'S2 [VA]': potencia(115, i['V2']),
        'metodo': 'Valores rms. Análisis nodal y simulación .ac de ngspice (en las pruebas).',
        'nota': 'In va del punto medio de las fuentes hacia las cargas por el neutro.',
    }
