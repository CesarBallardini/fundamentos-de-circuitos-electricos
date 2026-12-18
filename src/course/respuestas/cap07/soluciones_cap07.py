"""Soluciones de los problemas de fin de capítulo del capítulo 7, «Circuitos de primer orden».

Cada función problema_7_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, «X(+a)» indica el terminal positivo de una fuente de tensión y «a→b» una fuente de corriente cuya flecha
va del nodo a al nodo b.

Las respuestas que son funciones del tiempo van como texto entre signos de dólar, con t en segundos. La función
numérica de cada una se obtiene de senales_7_N(), que devuelve {nombre: función de t}; las pruebas la comparan con una
simulación .tran de ngspice y con la integración numérica de la ecuación diferencial del circuito.

Casi todas las respuestas transitorias tienen la forma de la sección 7.6 del libro,
x(t) = x(∞) + [x(0+) − x(∞)]e^(−(t − t0)/τ), que representa la clase Exponencial: valor inicial, valor final,
constante de tiempo y, si la maniobra no ocurre en t = 0, el instante t0.
"""

import math

import numpy as np

TITULO = 'Circuitos de primer orden'
ARCHIVO = 'cap07-circuitos-de-primer-orden'
SECCIONES = {
    '7.2': range(1, 11),
    '7.3': range(11, 24),
    '7.4': range(24, 39),
    '7.5': range(39, 51),
    '7.6': range(51, 66),
    '7.7': range(66, 76),
    '7.8': range(76, 82),
    '7.9': range(82, 88),
    'Mayor extensión': range(88, 93),
}
PROBLEMAS = range(1, 93)


# --- Herramientas ---


def _par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def _numero(x):
    """Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return f'{mantisa}\\times 10^{{{int(exponente)}}}'
    return texto


def _casi_entero(x):
    """Si x es un entero, salvo el redondeo."""
    return abs(x - round(x)) < 1e-9 * max(1.0, abs(x))


def u(t):
    """Escalón unitario: vale 1 para t ≥ 0 y 0 antes (en t = 0 se toma 1)."""
    return np.where(np.asarray(t, dtype=float) >= 0, 1.0, 0.0)


def r(t):
    """Rampa unitaria: vale t para t ≥ 0 y 0 antes."""
    t = np.asarray(t, dtype=float)
    return t * u(t)


class Exponencial:
    """Respuesta de primer orden x(t) = final + (inicial − final)·e^(−(t − t0)/τ), válida para t > t0."""

    def __init__(self, inicial, final, tau, t0=0.0):
        """Valor en t0+, valor final, constante de tiempo [s] e instante de la maniobra [s]."""
        self.inicial = float(inicial)
        self.final = float(final)
        self.tau = float(tau)
        self.t0 = float(t0)

    def __call__(self, t):
        """Valor de la respuesta en t (escalar o arreglo)."""
        t = np.asarray(t, dtype=float)
        return self.final + (self.inicial - self.final) * np.exp(-(t - self.t0) / self.tau)

    def exponente(self):
        """El exponente de e en KaTeX: «-50t», «-t/24», «-2(t-1)»."""
        k = 1.0 / self.tau
        variable = 't' if self.t0 == 0 else f'(t-{_numero(self.t0)})'
        if _casi_entero(k) and round(k) == 1:
            return f'-{variable}'
        if _casi_entero(k) or not _casi_entero(self.tau):
            return f'-{_numero(k)}{variable}'
        return f'-{variable}/{_numero(self.tau)}'

    def latex(self, escala=1.0):
        """La expresión en KaTeX, sin los signos de dólar; escala cambia la unidad (1e3 para mA)."""
        final = self.final * escala
        salto = (self.inicial - self.final) * escala
        coeficiente = '' if _numero(abs(salto)) == '1' else _numero(abs(salto))
        termino = f'{coeficiente}e^{{{self.exponente()}}}'
        if abs(salto) < 1e-12 * max(1.0, abs(final)):
            return _numero(final)
        if abs(final) < 1e-12 * max(1.0, abs(salto)):
            return termino if salto > 0 else f'-{termino}'
        return f'{_numero(final)} {"+" if salto > 0 else "-"} {termino}'


class Tramos:
    """Función definida por tramos: [(desde, función), …], cada una válida desde su instante hasta el siguiente."""

    def __init__(self, tramos):
        """Lista de (instante de inicio, función), en orden creciente."""
        self.tramos = tramos

    def __call__(self, t):
        """Valor en t: el de la función del último tramo ya iniciado (0 antes del primero)."""
        t = np.asarray(t, dtype=float)
        valor = np.zeros_like(t)
        for desde, f in self.tramos:
            valor = np.where(t >= desde, f(t), valor)
        return valor


def _formula(f, escala=1.0):
    """La expresión KaTeX de una Exponencial, entre signos de dólar."""
    return f'${f.latex(escala)}$'


def _transitorio(nombre, unidad, f, escala=1.0, tau=True):
    """Claves estándar de una respuesta transitoria: τ, valor inicial, valor final y la expresión para t > t0."""
    resultado = {}
    if tau:
        resultado['τ [s]'] = f.tau
    resultado[f'{nombre}(0+) [{unidad}]' if f.t0 == 0 else f'{nombre}({_numero(f.t0)}) [{unidad}]'] = (
        f.inicial * escala
    )
    resultado[f'{nombre}(∞) [{unidad}]'] = f.final * escala
    resultado[f'{nombre}(t) [{unidad}]'] = _formula(f, escala)
    return resultado


# --- Sección 7.2: circuito RC sin fuente ---


def problema_7_1():
    """Resistor y capacitor en paralelo; v(t) = 56e^(−200t) V en el capacitor e i = 8e^(−200t) mA hacia el resistor.

    Planteo: R = v/i; τ = 1/200 s; C = τ/R; la tensión cae a la mitad en τ·ln 2.
    """
    resistencia = 56.0 / 8e-3
    tau = 1.0 / 200.0
    return {
        'a) R [kΩ]': resistencia / 1e3,
        'a) C [µF]': tau / resistencia * 1e6,
        'b) τ [ms]': tau * 1e3,
        'c) t mitad [ms]': tau * math.log(2.0) * 1e3,
        'metodo': 'Cociente v/i para R; la constante de tiempo es la inversa del coeficiente del exponente.',
    }


def problema_7_2():
    """Fuente de 50 V con 120 Ω en serie hasta el nodo b; 80 Ω de b a 0; 12 Ω de b al capacitor de 0.5 mF.

    Planteo: con la fuente en cortocircuito, el capacitor ve 12 + 120∥80 Ω.
    """
    rth = 12.0 + _par(120.0, 80.0)
    return {
        'RTh [Ω]': rth,
        'τ [ms]': rth * 0.5e-3 * 1e3,
        'metodo': 'Resistencia de Thevenin vista por el capacitor con la fuente de tensión en cortocircuito.',
    }


def problema_7_3():
    """Capacitor de 100 pF en paralelo con la red 10 kΩ + 40 kΩ ∥ (20 kΩ + 30 kΩ)."""
    rth = 10e3 + _par(40e3, 20e3 + 30e3)
    return {
        'RTh [kΩ]': rth / 1e3,
        'τ [µs]': rth * 100e-12 * 1e6,
        'metodo': 'τ = RTh·C con la resistencia equivalente vista desde el capacitor.',
    }


def senales_7_4():
    """El capacitor de 10 µF, cargado a 40 V por la fuente (sin corriente en régimen), se descarga en 2 kΩ."""
    return {'v': Exponencial(40.0, 0.0, 2e3 * 10e-6)}


def problema_7_4():
    """Fuente de 40 V y 5 kΩ que cargan un capacitor de 10 µF; en t = 0 la llave lo pasa a un resistor de 2 kΩ."""
    return {
        **_transitorio('v', 'V', senales_7_4()['v']),
        'metodo': 'v(0) = 40 V (capacitor abierto en cd); descarga en 2 kΩ con τ = RC.',
    }


def senales_7_5():
    """Rama de 5 Ω y 1/3 F en paralelo con 4 Ω; antes, el divisor 2 Ω/4 Ω desde 24 V."""
    vc = Exponencial(24.0 * 4.0 / 6.0, 0.0, (5.0 + 4.0) / 3.0)
    return {'vC': vc, 'i': Exponencial(vc.inicial / 9.0, 0.0, vc.tau)}


def problema_7_5():
    """24 V y 2 Ω alimentan, hasta t = 0, el paralelo de 4 Ω (corriente i) y la rama 5 Ω en serie con 1/3 F."""
    s = senales_7_5()
    return {
        'vC(0) [V]': s['vC'].inicial,
        **_transitorio('i', 'A', s['i']),
        'metodo': 'vC(0) por divisor de tensión; al abrirse la llave el capacitor se descarga en 5 + 4 Ω; i = vC/9.',
    }


def senales_7_6():
    """40 µF cargado a 24·2/12 V que se descarga en 2 kΩ."""
    return {'v': Exponencial(24.0 * 2e3 / 12e3, 0.0, 2e3 * 40e-6)}


def problema_7_6():
    """24 V, llave y 10 kΩ hasta el paralelo de 2 kΩ y 40 µF; la llave se abre en t = 0."""
    return {
        **_transitorio('v', 'V', senales_7_6()['v']),
        'metodo': 'v(0) por divisor de tensión; después, descarga en 2 kΩ con τ = RC.',
    }


def senales_7_7():
    """12 V y 20 kΩ fijos hasta el capacitor de 2 mF; la carga pasa de 40 kΩ a 30 kΩ."""
    return {'vo': Exponencial(12.0 * 40.0 / 60.0, 12.0 * 30.0 / 50.0, _par(20e3, 30e3) * 2e-3)}


def problema_7_7():
    """12 V con 20 kΩ hasta el capacitor de 2 mF; la llave, en el nodo del capacitor, pasa de 40 kΩ a 30 kΩ."""
    return {
        **_transitorio('vo', 'V', senales_7_7()['vo']),
        'metodo': 'Divisor de tensión antes y después; τ = (20 kΩ∥30 kΩ)·C.',
        'nota': 'El polo común de la llave está en el cable que une el 20 kΩ con el capacitor, así que la fuente '
        'sigue conectada: no es una descarga pura sino el paso de un divisor (8 V) a otro (7.2 V).',
    }


def problema_7_8():
    """RC en paralelo con v = 10e^(−4t) V e i = 0.2e^(−4t) A en el resistor.

    Planteo: R = v/i; τ = 1/4 s; C = τ/R; w(0) = Cv(0)²/2; la energía decae con e^(−2t/τ).
    """
    resistencia = 10.0 / 0.2
    tau = 0.25
    capacitancia = tau / resistencia
    return {
        'a) R [Ω]': resistencia,
        'a) C [mF]': capacitancia * 1e3,
        'b) τ [s]': tau,
        'c) w(0) [J]': 0.5 * capacitancia * 10.0**2,
        'd) t 50 % [ms]': tau * math.log(2.0) / 2.0 * 1e3,
        'metodo': 'R = v/i, C = τ/R; la energía es proporcional a v², que decae con constante τ/2.',
    }


def senales_7_9():
    """3 mF cargado a 6·4/6 V que se descarga en 4 kΩ."""
    return {'vo': Exponencial(6.0 * 4.0 / 6.0, 0.0, 4e3 * 3e-3)}


def problema_7_9():
    """6 V y 2 kΩ alimentan el paralelo de 4 kΩ y 3 mF hasta que la llave se abre en t = 0."""
    return {
        **_transitorio('vo', 'V', senales_7_9()['vo']),
        'metodo': 'vo(0) por divisor de tensión; descarga en 4 kΩ.',
    }


def senales_7_10():
    """20 µF cargado a 36·3/12 V que se descarga en 3 kΩ."""
    return {'vo': Exponencial(36.0 * 3.0 / 12.0, 0.0, 3e3 * 20e-6)}


def problema_7_10():
    """36 V, llave y 9 kΩ hasta el paralelo de 3 kΩ y 20 µF; la llave se abre en t = 0."""
    f = senales_7_10()['vo']
    return {
        **_transitorio('vo', 'V', f),
        't a un tercio [ms]': f.tau * math.log(3.0) * 1e3,
        'metodo': 'vo(0) por divisor de tensión; descarga en 3 kΩ; e^(−t/τ) = 1/3 da t = τ·ln 3.',
    }


# --- Sección 7.3: circuito RL sin fuente ---


def senales_7_11():
    """4 H con 8 Ω en serie, en paralelo con 4 Ω; antes, 24 V y 3 Ω alimentaban el conjunto."""
    va = 24.0 * _par(4.0, 8.0) / (3.0 + _par(4.0, 8.0))
    return {'io': Exponencial(va / 8.0, 0.0, 4.0 / (4.0 + 8.0))}


def problema_7_11():
    """24 V, 3 Ω y llave hasta el nodo a; 4 Ω de a a 0; 4 H de a a b; 8 Ω de b a 0 (io); la llave se abre."""
    return {
        **_transitorio('io', 'A', senales_7_11()['io']),
        'metodo': 'io(0) con el inductor en cortocircuito; después el inductor ve 4 + 8 Ω, τ = L/R.',
    }


def senales_7_12():
    """2 H que conducía 12/3 A y se descarga en 4 Ω."""
    return {'i': Exponencial(12.0 / 3.0, 0.0, 2.0 / 4.0)}


def problema_7_12():
    """12 V, llave y 3 Ω hasta el paralelo de 4 Ω y 2 H (corriente i); la llave se abre en t = 0."""
    return {
        **_transitorio('i', 'A', senales_7_12()['i']),
        'metodo': 'El inductor en cortocircuito toma toda la corriente de 12 V/3 Ω; después se descarga en 4 Ω.',
    }


def problema_7_13():
    """RL en paralelo con v = 20e^(−1000t) V en el inductor e i = 4e^(−1000t) mA en el resistor.

    Planteo: R = v/i, τ = 1 ms, L = Rτ; energía en el resistor = ∫ v·i dt de 0 a 0.5 ms.
    """
    resistencia = 20.0 / 4e-3
    tau = 1e-3
    energia = 20.0 * 4e-3 * tau / 2.0 * (1.0 - math.exp(-2.0 * 0.5e-3 / tau))
    return {
        'a) R [kΩ]': resistencia / 1e3,
        'a) L [H]': resistencia * tau,
        'a) τ [ms]': tau * 1e3,
        'b) w [µJ]': energia * 1e6,
        'metodo': 'R = v/i, L = Rτ; la potencia v·i = 80e^(−2000t) mW se integra de 0 a 0.5 ms.',
    }


def problema_7_14():
    """Inductor de 5 mH que ve (40 kΩ + 20 kΩ) en paralelo con (10 kΩ + 30 kΩ)."""
    rth = _par(40e3 + 20e3, 10e3 + 30e3)
    return {
        'RTh [kΩ]': rth / 1e3,
        'τ [µs]': 5e-3 / rth * 1e6,
        'metodo': 'τ = L/RTh con la resistencia vista desde el inductor.',
    }


def problema_7_15():
    """a) 5 H en un lazo con 12 Ω y el paralelo 10 Ω∥40 Ω; b) 20 mH en serie con 8 Ω, en paralelo con 40 y 160 Ω."""
    ra = 12.0 + _par(10.0, 40.0)
    rb = 8.0 + _par(40.0, 160.0)
    return {
        'a) τ [s]': 5.0 / ra,
        'b) τ [ms]': 20e-3 / rb * 1e3,
        'metodo': 'τ = L/RTh; en a) los resistores de arriba están en paralelo y forman un lazo con 12 Ω.',
    }


def tau_7_16a(r1, r2, r3, inductancia):
    """Constante de tiempo de la red a) del problema 7.16."""
    return inductancia / (r2 + _par(r1, r3))


def tau_7_16b(r1, r2, r3, l1, l2):
    """Constante de tiempo de la red b) del problema 7.16."""
    return (l1 * l2 / (l1 + l2)) / (r3 + _par(r1, r2))


def problema_7_16():
    """a) R1, la rama R2 + L y R3 en paralelo; b) L1∥L2 en serie con R1∥R2, y R3 cerrando el lazo.

    Las expresiones numéricas son tau_7_16a y tau_7_16b.
    """
    return {
        'a) τ': '$\\dfrac{L}{R_2 + R_1R_3/(R_1+R_3)}$',
        'b) τ': '$\\dfrac{L_1L_2/(L_1+L_2)}{R_3 + R_1R_2/(R_1+R_2)}$',
        'metodo': 'τ = Leq/RTh; en b) L1 y L2 están en paralelo, igual que R1 y R2, y R3 queda en serie con ellos.',
    }


def senales_7_17():
    """3 Ω + 1/4 H con 2 A iniciales; la fuente apagada deja 1 Ω en paralelo: vo = −1 Ω·i."""
    i = Exponencial(2.0, 0.0, 0.25 / (3.0 + 1.0))
    return {'i': i, 'vo': Exponencial(-i.inicial, 0.0, i.tau)}


def problema_7_17():
    """Fuente v(t) con 1 Ω en serie hasta la salida vo, cargada por 3 Ω en serie con 1/4 H; i(0) = 2 A, v = 0."""
    s = senales_7_17()
    return {
        **_transitorio('vo', 'V', s['vo']),
        'i(t) [A]': _formula(s['i']),
        'metodo': 'Con la fuente en cortocircuito el inductor ve 1 + 3 Ω; vo es la caída en el 1 Ω, vo = −i·1 Ω.',
    }


def senales_7_18():
    """0.4 H con 1 A inicial, que ve 2 Ω en paralelo con 3 Ω; vo = 1.2 Ω·i."""
    i = Exponencial(1.0, 0.0, 0.4 / _par(2.0, 3.0))
    return {'i': i, 'vo': Exponencial(_par(2.0, 3.0) * i.inicial, 0.0, i.tau)}


def problema_7_18():
    """Fuente v(t), el paralelo 2 Ω∥0.4 H y 3 Ω a la salida (vo); i(0) = 1 A en el inductor y v = 0."""
    s = senales_7_18()
    return {
        **_transitorio('vo', 'V', s['vo']),
        'i(t) [A]': _formula(s['i']),
        'metodo': 'Con v = 0 el inductor ve 2 Ω∥3 Ω; la corriente del inductor se reparte entre 2 Ω y 3 Ω.',
    }


def senales_7_19():
    """6 H entre 10 Ω y el nodo b; la fuente 0.5i y 40 Ω en b dan vb = 20i; L di/dt = −30i."""
    return {'i': Exponencial(2.0, 0.0, 6.0 / (10.0 + 40.0 * 0.5))}


def problema_7_19():
    """10 Ω, 6 H (corriente i) y, en el otro extremo, una fuente dependiente 0.5i hacia 0 y 40 Ω; i(0) = 2 A."""
    return {
        **_transitorio('i', 'A', senales_7_19()['i']),
        'metodo': 'LCK en b: i = 0.5i + vb/40, vb = 20i; la resistencia equivalente vista por L es 10 + 20 Ω.',
    }


def problema_7_20():
    """RL en paralelo con v = 120e^(−50t) V e i = 30e^(−50t) A.

    Planteo: R = v/i, τ = 1/50 s, L = Rτ; la fracción disipada en t es 1 − e^(−2t/τ).
    """
    resistencia = 120.0 / 30.0
    tau = 1.0 / 50.0
    inductancia = resistencia * tau
    return {
        'a) L [H]': inductancia,
        'a) R [Ω]': resistencia,
        'b) τ [ms]': tau * 1e3,
        'c) w(0) [J]': 0.5 * inductancia * 30.0**2,
        'd) fracción en 10 ms': 1.0 - math.exp(-2.0 * 10e-3 / tau),
        'metodo': 'R = v/i, L = Rτ; la energía del inductor decae con e^(−2t/τ).',
    }


def problema_7_21():
    """60 V, 40 Ω hasta el nodo a, 80 Ω de a a 0, R de a al inductor de 2 H.

    Planteo: 1 J en 2 H exige 1 A en régimen; con el Thevenin en a (40 V, 26.67 Ω), 40/(26.67 + R) = 1.
    """
    corriente = math.sqrt(2.0 * 1.0 / 2.0)
    vth = 60.0 * 80.0 / 120.0
    rth = _par(40.0, 80.0)
    return {
        'R [Ω]': vth / corriente - rth,
        'metodo': 'Energía Li²/2 = 1 J da i = 1 A; Thevenin en a y el inductor en cortocircuito en cd.',
    }


def senales_7_22():
    """2 H + 1 Ω con 10 A iniciales, que ve 5 Ω∥20 Ω; v = −4 Ω·i."""
    i = Exponencial(10.0, 0.0, 2.0 / (1.0 + _par(5.0, 20.0)))
    return {'i': i, 'v': Exponencial(-_par(5.0, 20.0) * i.inicial, 0.0, i.tau)}


def problema_7_22():
    """5 Ω, la rama 2 H + 1 Ω (corriente i hacia abajo) y 20 Ω (tensión v) en paralelo; i(0) = 10 A."""
    s = senales_7_22()
    return {
        **_transitorio('i', 'A', s['i']),
        'v(t) [V]': _formula(s['v']),
        'metodo': 'τ = L/(1 + 5∥20) Ω; la corriente vuelve por 5∥20 Ω, así que v = −4i.',
    }


def senales_7_23():
    """1/3 H en paralelo con 2 Ω y con 3 Ω + 1 Ω; vo(0) = 2 V; vx = vo/4."""
    tau = (1.0 / 3.0) / _par(2.0, 3.0 + 1.0)
    return {'vo': Exponencial(2.0, 0.0, tau), 'vx': Exponencial(0.5, 0.0, tau)}


def problema_7_23():
    """1 Ω (vx) de a a 0, 3 Ω de a a b, 1/3 H y 2 Ω (vo) de b a 0; vo(0) = 2 V."""
    s = senales_7_23()
    return {
        **_transitorio('vo', 'V', s['vo']),
        'vx(t) [V]': _formula(s['vx']),
        'metodo': 'El inductor ve 2 Ω∥(3 + 1) Ω; vx se obtiene del divisor 1/(3 + 1) aplicado a vo.',
    }


# --- Sección 7.4: funciones singulares ---


def senales_7_24():
    """Las cuatro señales por tramos escritas con escalones y rampas."""
    return {
        'a) v': lambda t: -5.0 * u(t),
        'b) i': lambda t: -10.0 * u(t - 1) + 20.0 * u(t - 3) - 10.0 * u(t - 5),
        'c) x': lambda t: r(t - 1) - r(t - 2) - r(t - 3) + r(t - 4),
        'd) y': lambda t: 2.0 * u(-t) - 5.0 * u(t) + 5.0 * u(t - 1),
    }


def problema_7_24():
    """Cuatro señales definidas por tramos, escritas con funciones singulares.

    Son un escalón negativo, dos pulsos de signo opuesto, un trapecio y una señal que vale 2 antes de t = 0, −5
    entre 0 y 1 y 0 después.
    """
    return {
        'a) v(t)': '$-5u(t)$',
        'b) i(t)': '$-10u(t-1) + 20u(t-3) - 10u(t-5)$',
        'c) x(t)': '$r(t-1) - r(t-2) - r(t-3) + r(t-4)$',
        'd) y(t)': '$2u(-t) - 5u(t) + 5u(t-1)$',
        'metodo': 'Cada cambio de valor es un escalón y cada cambio de pendiente una rampa, desplazados al instante '
        'en que ocurren.',
        'nota': 'd) también se escribe 2 − 7u(t) + 5u(t − 1).',
    }


def senales_7_25():
    """Las dos señales del problema 7.25, escritas con escalones y rampas."""
    return {
        'a) i': lambda t: u(t - 2) + u(t + 2),
        'b) v': lambda t: r(t) - r(t - 3) + 4.0 * u(t - 5) - 8.0 * u(t - 8),
    }


def problema_7_25():
    """Gráficas de una suma de dos escalones y de una combinación de rampas y escalones."""
    return {
        'a) i(t)': '0 para t < −2, 1 para −2 < t < 2, 2 para t > 2 (dos saltos de 1)',
        'b) v(t)': 'rampa $t$ para 0 < t < 3, 3 para 3 < t < 5, 7 para 5 < t < 8, −1 para t > 8',
        'metodo': 'Se suman los términos tramo por tramo, en los instantes donde cambia alguno.',
    }


def senales_7_26():
    """Las cuatro formas de onda de la figura 7.104 escritas con escalones y rampas."""
    return {
        'a) v1': lambda t: u(t + 1) - 2.0 * u(t) + u(t - 1),
        'b) v2': lambda t: 2.0 * u(t - 2) - r(t - 2) + r(t - 4),
        'c) v3': lambda t: 2.0 * u(t - 2) + 2.0 * u(t - 4) - 4.0 * u(t - 6),
        'd) v4': lambda t: -u(t - 1) - r(t - 1) + r(t - 2) + 2.0 * u(t - 2),
    }


def problema_7_26():
    """Cuatro formas de onda de la figura 7.104 escritas con escalones y rampas.

    a) 1 entre −1 y 0 y −1 entre 0 y 1; b) salto a 2 en t = 2 y bajada lineal hasta 0 en t = 4; c) escalera 2 (de
    2 a 4) y 4 (de 4 a 6); d) salto a −1 en t = 1 y bajada lineal a −2 en t = 2, donde vuelve a 0.
    """
    return {
        'a) v1(t)': '$u(t+1) - 2u(t) + u(t-1)$',
        'b) v2(t)': '$2u(t-2) - r(t-2) + r(t-4)$',
        'c) v3(t)': '$2u(t-2) + 2u(t-4) - 4u(t-6)$',
        'd) v4(t)': '$-u(t-1) - r(t-1) + r(t-2) + 2u(t-2)$',
        'metodo': 'Saltos con escalones y cambios de pendiente con rampas desplazadas.',
        'nota': 'b) es (4 − t)[u(t − 2) − u(t − 4)] y d) es −t[u(t − 1) − u(t − 2)].',
    }


def senales_7_27():
    """La escalera de la figura 7.105 escrita con escalones."""
    return {'v': lambda t: 5.0 * u(t + 1) + 10.0 * u(t) - 25.0 * u(t - 1) + 15.0 * u(t - 2)}


def problema_7_27():
    """Escalera: 5 entre −1 y 0, 15 entre 0 y 1, −10 entre 1 y 2 y 5 desde t = 2 en adelante."""
    return {
        'v(t) [V]': '$5u(t+1) + 10u(t) - 25u(t-1) + 15u(t-2)$',
        'metodo': 'Cada salto de la escalera es un escalón con la altura del salto.',
    }


def senales_7_28():
    """La señal del problema 7.28."""
    return {'i': lambda t: r(t) - r(t - 1) - u(t - 2) - r(t - 2) + r(t - 3) + u(t - 4)}


def problema_7_28():
    """Suma de rampas y escalones que se dibuja tramo por tramo."""
    return {
        'i(t)': '0 para t < 0, $t$ para 0 < t < 1, 1 para 1 < t < 2, $2-t$ para 2 < t < 3, −1 para 3 < t < 4, '
        '0 para t > 4',
        'metodo': 'Suma de los términos en cada intervalo entre instantes de cambio.',
    }


def senales_7_29():
    """Las partes regulares de x(t) e y(t) del problema 7.29."""
    return {
        'a) x': lambda t: 10.0 * np.exp(-np.asarray(t, dtype=float)) * u(t - 1),
        'b) y': lambda t: 10.0 * np.exp(-(np.asarray(t, dtype=float) - 1.0)) * u(t),
    }


def problema_7_29():
    """Exponenciales encendidas por escalones y un coseno multiplicado por un impulso."""
    return {
        'a) x(t)': '0 para t < 1; en t = 1 salta a $10e^{-1}$ = 3.679 y decae como $10e^{-t}$',
        'b) y(t)': '0 para t < 0; en t = 0 salta a $10e$ = 27.18 y decae como $10e^{-(t-1)}$',
        'c) z(t)': '$\\cos(4)\\,\\delta(t-1) = -0.6536\\,\\delta(t-1)$: un impulso negativo en t = 1',
        'metodo': 'El escalón fija dónde empieza la exponencial; la propiedad f(t)δ(t − a) = f(a)δ(t − a) en c).',
    }


def problema_7_30():
    """Integrales con un impulso desplazado: 4t²δ(t − 1) y 4t²cos(2πt)δ(t − 0.5)."""
    return {
        'a)': 4.0 * 1.0**2,
        'b)': 4.0 * 0.5**2 * math.cos(2.0 * math.pi * 0.5),
        'metodo': 'Propiedad de selección: la integral vale el resto del integrando en el instante del impulso.',
    }


def problema_7_31():
    """Integrales con impulsos: e^(−4t²)δ(t − 2) y una suma de tres términos con δ(t)."""
    return {
        'a)': math.exp(-4.0 * 2.0**2),
        'b)': 5.0 + math.exp(-0.0) + math.cos(0.0),
        'metodo': 'Propiedad de selección del impulso en t = 2 y en t = 0.',
    }


def problema_7_32():
    """Integral de un escalón con límite variable, de una rampa desplazada y de un producto con un impulso."""
    return {
        'a)': '$t-1$ para t > 0 (y −1 para t < 0), es decir $r(t)-1$',
        'b)': (4.0 - 1.0) ** 2 / 2.0,
        'c)': (2.0 - 6.0) ** 2,
        'metodo': 'a) el escalón vale 1 a partir de 0; b) área del triángulo bajo la rampa de 1 a 4; c) selección '
        'en t = 2, dentro del intervalo de integración.',
    }


def senales_7_33():
    """Corriente del inductor de 10 mH con 20δ(t − 2) mV aplicados."""
    return {'i': lambda t: 2.0 * u(t - 2)}


def problema_7_33():
    """Inductor de 10 mH, sin corriente inicial, al que se aplica un impulso de tensión de 20 mV·s en t = 2 s."""
    return {
        'i(t) [A]': '$2u(t-2)$',
        'metodo': 'i = (1/L)∫v dt; la integral de un impulso es un escalón: 20 mV·s/10 mH = 2 A.',
    }


def problema_7_34():
    """Derivadas de productos de escalones, rampas y una función seno."""
    return {
        'a)': '$\\delta(t-1)$',
        'b)': '$u(t-6)$',
        'c)': f'$4\\cos(4t)\\,u(t-3) {_numero(math.sin(12.0))}\\,\\delta(t-3)$',
        'metodo': 'a) u(t − 1)u(t + 1) = u(t − 1); b) r(t − 6)u(t − 2) = r(t − 6); c) regla del producto y '
        'f(t)δ(t − 3) = f(3)δ(t − 3), con sen 12 = −0.5366.',
    }


def senales_7_35():
    """Soluciones de las dos ecuaciones de primer orden del problema 7.35."""
    return {'a) v': Exponencial(-1.0, 0.0, 0.5), 'b) i': lambda t: 2.0 * np.exp(1.5 * np.asarray(t, dtype=float))}


def problema_7_35():
    """dv/dt + 2v = 0 con v(0) = −1 V y 2 di/dt − 3i = 0 con i(0) = 2."""
    return {
        'a) v(t) [V]': _formula(senales_7_35()['a) v']),
        'b) i(t)': '$2e^{1.5t}$',
        'metodo': 'Ecuación homogénea: x = x(0)e^(st), con s = −2 en a) y s = 3/2 en b).',
        'nota': 'b) crece sin límite: el coeficiente positivo corresponde a una resistencia equivalente negativa.',
    }


def senales_7_36():
    """Soluciones del problema 7.36 para t > 0."""
    return {
        'a) v': Exponencial(0.0, 1.0, 1.0),
        'b) v': lambda t: -3.0 - 3.0 * np.exp(np.asarray(t, dtype=float) / 2.0),
    }


def problema_7_36():
    """dv/dt + v = u(t) con v(0) = 0 y 2 dv/dt − v = 3u(t) con v(0) = −6."""
    return {
        'a) v(t)': _formula(senales_7_36()['a) v']),
        'b) v(t)': '$-3 - 3e^{t/2}$',
        'metodo': 'Solución particular constante más la homogénea, con la constante fijada por v(0).',
    }


def senales_7_37():
    """Solución de 4 dv/dt + v = 10 con v(0) = 2."""
    return {'v': Exponencial(2.0, 10.0, 4.0)}


def problema_7_37():
    """Circuito descrito por 4 dv/dt + v = 10, con v(0) = 2."""
    f = senales_7_37()['v']
    return {
        'a) τ [s]': f.tau,
        'b) v(∞) [V]': f.final,
        'c) v(t) [V]': _formula(f),
        'metodo': 'Forma τ dv/dt + v = v(∞): τ = 4 s y v(∞) = 10 V; v(t) = v(∞) + [v(0) − v(∞)]e^(−t/τ).',
    }


def senales_7_38():
    """Solución de di/dt + 3i = 2u(t) con i(0) = 0."""
    return {'i': Exponencial(0.0, 2.0 / 3.0, 1.0 / 3.0)}


def problema_7_38():
    """Circuito descrito por di/dt + 3i = 2u(t), con i(0) = 0."""
    return {
        **_transitorio('i', 'A', senales_7_38()['i']),
        'metodo': 'τ = 1/3 s e i(∞) = 2/3 A; respuesta de escalón desde cero.',
    }


# --- Sección 7.5: respuesta de escalón de un circuito RC ---


def senales_7_39():
    """a) 2 F con 20 V y 4 Ω, cuando se abre la rama de 1 Ω; b) 2 F en el lazo de 12 V y 3 Ω al cerrarse la llave."""
    return {
        'a) v': Exponencial(20.0 * 1.0 / 5.0, 20.0, 4.0 * 2.0),
        'b) v': Exponencial(12.0 - 2.0 * 4.0, 12.0, 3.0 * 2.0),
    }


def problema_7_39():
    """Dos circuitos RC con una llave: tensión del capacitor antes y después.

    a) 20 V, 4 Ω y 2 F, con 1 Ω en serie con una llave en paralelo con el capacitor; b) 12 V, el capacitor de 2 F y
    3 Ω en un lazo que se cierra por una llave, en paralelo con 4 Ω y 2 A.
    """
    s = senales_7_39()
    return {
        'a) v, t < 0 [V]': s['a) v'].inicial,
        'a) τ [s]': s['a) v'].tau,
        'a) v(t), t > 0 [V]': _formula(s['a) v']),
        'b) v, t < 0 [V]': s['b) v'].inicial,
        'b) τ [s]': s['b) v'].tau,
        'b) v(t), t > 0 [V]': _formula(s['b) v']),
        'metodo': 'Valores de cd antes y después de la maniobra (capacitor abierto) y τ = RTh·C.',
        'nota': 'En a) la llave se abre en t = 0 y en b) se cierra, según el sentido de las flechas. En b), antes, '
        'la fuente de 2 A fija 8 V sobre 4 Ω y v = 12 − 8 = 4 V; después la llave pone en cortocircuito 4 Ω y 2 A.',
    }


def senales_7_40():
    """a) 3 F que pasa de cargarse a 12 V a cargarse a 4 V, por 2 Ω; b) 5 F a 12 V antes y después."""
    return {
        'a) v': Exponencial(12.0, 4.0, 2.0 * 3.0),
        'b) v': Exponencial(6.0 * 2.0, 6.0 * 2.0, 2.0 * 5.0),
    }


def problema_7_40():
    """Otros dos circuitos RC con una llave: tensión del capacitor antes y después.

    a) Llave de dos vías que pasa el capacitor de 3 F (con 2 Ω en serie) de la rama 12 V/3 Ω a la fuente de 4 V;
    b) 6 A en 2 Ω, unidos al capacitor de 5 F por 4 Ω, con una llave en paralelo con el 4 Ω.
    """
    s = senales_7_40()
    return {
        'a) v, t < 0 [V]': s['a) v'].inicial,
        'a) τ [s]': s['a) v'].tau,
        'a) v(t), t > 0 [V]': _formula(s['a) v']),
        'b) v, t < 0 [V]': s['b) v'].inicial,
        'b) v(t), t > 0 [V]': _formula(s['b) v']),
        'metodo': 'Capacitor abierto en cd antes y después; τ = RTh·C.',
        'nota': 'a) Se toma que la llave pasa del contacto de 12 V al de 4 V, según la flecha. b) El cruce del '
        'cable del 2 Ω con el del 4 Ω se lee como unión (sin puente); en cd no circula corriente por 4 Ω, así que '
        'v = 6 A·2 Ω = 12 V con la llave abierta o cerrada y no hay transitorio.',
    }


def senales_7_41():
    """1 F descargado que se carga hacia 12·30/36 V con 6 Ω∥30 Ω."""
    return {'v': Exponencial(0.0, 12.0 * 30.0 / 36.0, _par(6.0, 30.0) * 1.0)}


def problema_7_41():
    """12 V, 6 Ω y una llave que se cierra en t = 0 hacia el paralelo de 30 Ω y 1 F."""
    return {
        **_transitorio('v', 'V', senales_7_41()['v']),
        'metodo': 'v(0) = 0 (el capacitor se descargó en 30 Ω); Thevenin de 10 V y 5 Ω después.',
    }


def senales_7_42():
    """a) 3 F que se carga hacia 8 V con 2∥4 Ω; b) 3 F cargado a 8 V que se descarga en 4 Ω."""
    return {
        'a) vo': Exponencial(0.0, 12.0 * 4.0 / 6.0, _par(2.0, 4.0) * 3.0),
        'b) vo': Exponencial(12.0 * 4.0 / 6.0, 0.0, 4.0 * 3.0),
    }


def problema_7_42():
    """12 V, 2 Ω y una llave hacia el paralelo de 4 Ω y 3 F: a) la llave se cierra; b) la llave se abre."""
    s = senales_7_42()
    return {
        'a) τ [s]': s['a) vo'].tau,
        'a) vo(t) [V]': _formula(s['a) vo']),
        'b) τ [s]': s['b) vo'].tau,
        'b) vo(t) [V]': _formula(s['b) vo']),
        'metodo': 'a) carga desde 0 hacia el Thevenin de 8 V y 4/3 Ω; b) descarga de 8 V en 4 Ω.',
    }


def senales_7_43():
    """3 F cargado a 64 V; sin la fuente, C dv/dt = 0.5i − i con i = v/80: τ = 160·3 s."""
    v = Exponencial(64.0, 0.0, 160.0 * 3.0)
    return {'v': v, 'i': Exponencial(v.inicial / 80.0, 0.0, v.tau)}


def problema_7_43():
    """Capacitor de 3 F con una fuente de corriente dependiente, desconectado de 80 V en t = 0.

    80 V, 40 Ω y una llave que se abre, hacia el nodo a con 3 F, una fuente dependiente 0.5i que entra en a, y
    30 Ω + 50 Ω (corriente i) a tierra.
    """
    s = senales_7_43()
    return {
        'i, t < 0 [A]': s['i'].inicial,
        **_transitorio('i', 'A', s['i']),
        'metodo': 'Antes: LCK en a con el capacitor abierto, (80 − v)/40 + 0.5v/80 = v/80, v = 64 V. Después: la '
        'resistencia equivalente vista por C es v/(i − 0.5i) = 160 Ω.',
    }


def senales_7_44():
    """2 F que pasa de 30·3/9 V a 12·3/9 V, con 6∥3 Ω; i = C dv/dt."""
    v = Exponencial(30.0 * 3.0 / 9.0, 12.0 * 3.0 / 9.0, _par(6.0, 3.0) * 2.0)
    return {'v': v, 'i': Exponencial(2.0 * (v.final - v.inicial) / v.tau, 0.0, v.tau)}


def problema_7_44():
    """Llave de dos vías que pasa de 30 V a 12 V; 6 Ω hasta el paralelo de 3 Ω y 2 F (corriente i)."""
    s = senales_7_44()
    return {
        **_transitorio('i', 'A', s['i']),
        'v(t) [V]': _formula(s['v']),
        'metodo': 'v del capacitor de 10 V a 4 V con τ = (6∥3)·2 s; i = C dv/dt.',
    }


def senales_7_45():
    """3 µF con 1 V inicial y el Thevenin de la fuente de 6 V, 20 kΩ, 40 Ω y 10 kΩ."""
    vth = 6.0 * 40.0 / (20e3 + 40.0)
    rth = 10e3 + _par(20e3, 40.0)
    return {'vo': Exponencial(1.0, vth, rth * 3e-6)}


def problema_7_45():
    """Fuente vs = 6u(t), 20 kΩ hasta el nodo a, 40 Ω de a a 0, 10 kΩ de a al capacitor de 3 µF; vo(0) = 1 V."""
    return {
        **_transitorio('vo', 'V', senales_7_45()['vo']),
        'metodo': 'Thevenin visto por el capacitor: 6·40/(20 040) V y 10 kΩ + 20 kΩ∥40 Ω.',
        'nota': 'Se usa el 40 Ω impreso; probablemente es 40 kΩ (errata), con lo que vo = 4 − 3e^(−14.29t) V y '
        'τ = 70 ms.',
    }


def senales_7_46():
    """0.25 F que se carga desde 0 con el Thevenin de 5 A en 6 Ω (30 V) y 6 + 2 Ω."""
    return {'v': Exponencial(0.0, 5.0 * 6.0, (6.0 + 2.0) * 0.25)}


def problema_7_46():
    """Fuente is = 5u(t) en paralelo con 6 Ω, y 2 Ω en serie hasta el capacitor de 0.25 F."""
    return {
        **_transitorio('v', 'V', senales_7_46()['v']),
        'metodo': 'Transformación de fuente: 30 V con 6 Ω; τ = 8 Ω·0.25 F; v(0) = 0 porque is = 0 antes.',
    }


def senales_7_47():
    """Tensión del capacitor de 0.1 F con dos fuentes de corriente que se encienden en t = 0 y en t = 1.

    El capacitor une dos nodos con 2 Ω y 8 Ω a tierra; 3 A salen del nodo derecho desde t = 0 y 3 A entran al
    izquierdo desde t = 1.
    """
    tau = (2.0 + 8.0) * 0.1
    primero = Exponencial(0.0, 3.0 * 8.0, tau)
    segundo = Exponencial(float(primero(1.0)), 3.0 * 2.0 + 3.0 * 8.0, tau, t0=1.0)
    return {'v': Tramos([(0.0, primero), (1.0, segundo)]), 'v1': primero, 'v2': segundo}


def problema_7_47():
    """3u(t − 1) A entra al nodo izquierdo (2 Ω a 0); 3u(t) A sale del nodo derecho (8 Ω a 0); 0.1 F entre ambos."""
    s = senales_7_47()
    return {
        'τ [s]': s['v1'].tau,
        'v(t), 0 < t < 1 [V]': _formula(s['v1']),
        'v(1) [V]': s['v2'].inicial,
        'v(t), t > 1 [V]': _formula(s['v2']),
        'metodo': 'El capacitor ve 2 + 8 Ω; v(∞) = 24 V con la primera fuente y 6 + 24 V con las dos; se encadenan '
        'las dos respuestas de escalón.',
    }


def senales_7_48():
    """0.1 F cargado a 10 V por 1 A en 10 Ω, que se descarga en 10 + 20 Ω."""
    v = Exponencial(10.0, 0.0, (10.0 + 20.0) * 0.1)
    return {'v': v, 'i': Exponencial(-v.inicial / 30.0, 0.0, v.tau)}


def problema_7_48():
    """Fuente u(−t) A en paralelo con 10 Ω, y 20 Ω en serie hasta el capacitor de 0.1 F (v, i)."""
    s = senales_7_48()
    return {
        'v, t < 0 [V]': s['v'].inicial,
        'i, t < 0 [A]': 0.0,
        'v(t), t > 0 [V]': _formula(s['v']),
        'i(t), t > 0 [A]': _formula(s['i']),
        'τ [s]': s['v'].tau,
        'metodo': 'Antes: 1 A en 10 Ω, capacitor abierto. Después la fuente se apaga y C se descarga en 30 Ω; '
        'i = C dv/dt.',
    }


def senales_7_49():
    """0.5 F que se carga con el Thevenin de 2 A en 4 Ω (8 V) y 10 Ω durante 1 s, y luego se descarga."""
    tau = (4.0 + 6.0) * 0.5
    carga = Exponencial(0.0, 2.0 * 4.0, tau)
    descarga = Exponencial(float(carga(1.0)), 0.0, tau, t0=1.0)
    return {'v': Tramos([(0.0, carga), (1.0, descarga)]), 'v1': carga, 'v2': descarga}


def problema_7_49():
    """Pulso de 2 A entre 0 y 1 s en paralelo con 4 Ω, y 6 Ω en serie hasta 0.5 F; v(0) = 0."""
    s = senales_7_49()
    return {
        'τ [s]': s['v1'].tau,
        'v(t), 0 < t < 1 [V]': _formula(s['v1']),
        'v(1) [V]': s['v2'].inicial,
        'v(t), t > 1 [V]': _formula(s['v2']),
        'metodo': 'Pulso = 2u(t) − 2u(t − 1): carga hacia 8 V con τ = 10 Ω·0.5 F y descarga desde v(1).',
    }


def senales_7_50():
    """Corriente ix en R1 = 1 kΩ: 15 mA en t = 0+ (C en cortocircuito), 22.5 mA en régimen; τ = C·R3∥(R1 + R2)."""
    r1, r2, r3, c = 1e3, 1e3, 2e3, 0.25e-3
    return {'ix': Exponencial(30e-3 * r2 / (r1 + r2), 30e-3 * (r2 + r3) / (r1 + r2 + r3), c * _par(r3, r1 + r2))}


def problema_7_50():
    """30 mA y una llave que se cierra hacia el nodo a: R1 de a a 0 (ix), R2 de a a b, C y R3 de b a 0."""
    return {
        **_transitorio('ix', 'mA', senales_7_50()['ix'], escala=1e3),
        'metodo': 'Capacitor descargado al cerrar: cortocircuito en t = 0+ y abierto en régimen; τ = C·[R3∥(R1 + '
        'R2)].',
        'nota': 'La llave se cierra en t = 0 según la flecha; antes, la fuente de corriente quedaría abierta, y se '
        'supone el capacitor descargado.',
    }


# --- Sección 7.6: respuesta de escalón de un circuito RL ---


def senales_7_51():
    """Solución de Ri + L di/dt = Vs con i(0) = I0, para Vs = 10 V, R = 5 Ω, L = 2 H, I0 = 0.5 A (ejemplo numérico)."""
    return {'i': Exponencial(0.5, 10.0 / 5.0, 2.0 / 5.0)}


def problema_7_51():
    """Circuito RL serie con fuente Vs aplicada en t = 0 y corriente inicial I0, resuelto con la LTK.

    Planteo: Vs = Ri + L di/dt. Separando variables, di/(i − Vs/R) = −(R/L) dt; integrando de I0 a i y de 0 a t,
    ln[(i − Vs/R)/(I0 − Vs/R)] = −t/τ con τ = L/R.
    """
    return {
        'i(t)': '$\\dfrac{V_s}{R} + \\left(I_0 - \\dfrac{V_s}{R}\\right)e^{-t/\\tau}$, con $\\tau = L/R$',
        'metodo': 'LTK Vs = Ri + L di/dt, separación de variables e integración entre t = 0 (i = I0) y t.',
    }


def senales_7_52():
    """5 H que conduce 20/10 A antes y después de agregar 40 Ω en paralelo."""
    return {'i': Exponencial(20.0 / 10.0, 20.0 / 10.0, 5.0 / _par(10.0, 40.0))}


def problema_7_52():
    """20 V y 10 Ω hasta el nodo a; de a a 0, una llave que se cierra en serie con 40 Ω, y el inductor de 5 H (i)."""
    i = senales_7_52()['i']
    return {
        'i, t < 0 [A]': i.inicial,
        'i(t), t > 0 [A]': i.final,
        'τ [s]': i.tau,
        'metodo': 'El inductor es un cortocircuito en cd antes y después: la rama de 40 Ω queda en paralelo con un '
        'corto y no cambia nada; i(0) = i(∞) = 2 A.',
        'nota': 'La constante de tiempo existe, pero el salto i(0) − i(∞) es nulo y no hay transitorio.',
    }


def senales_7_53():
    """a) 4 H con 25/5 A que se descarga en 2 Ω; b) 3 H con 6 A que se descarga en 2 Ω."""
    return {'a) i': Exponencial(25.0 / 5.0, 0.0, 4.0 / 2.0), 'b) i': Exponencial(6.0, 0.0, 3.0 / 2.0)}


def problema_7_53():
    """Dos circuitos RL con una llave: corriente del inductor antes y después.

    a) 25 V, 3 Ω, 2 Ω y 4 H en serie, con una llave que pone a tierra el nodo entre 3 Ω y 2 Ω al cerrarse;
    b) 6 A y 4 Ω, y una llave que se abre y separa el paralelo de 2 Ω y 3 H.
    """
    s = senales_7_53()
    return {
        'a) i, t < 0 [A]': s['a) i'].inicial,
        'a) i(t), t > 0 [A]': _formula(s['a) i']),
        'b) i, t < 0 [A]': s['b) i'].inicial,
        'b) i(t), t > 0 [A]': _formula(s['b) i']),
        'metodo': 'Inductor en cortocircuito antes de la maniobra; después, descarga en la resistencia que le queda.',
        'nota': 'Según las flechas, la llave de a) se cierra y la de b) se abre. En b), antes, el inductor pone en '
        'cortocircuito a 4 Ω y 2 Ω y toma los 6 A.',
    }


def senales_7_54():
    """a) 3.5 H + 4 Ω, de 1 A a 6/7 A con τ = 3.5/7 s; b) 2 H + 3 Ω, de 2 A a 3 A con τ = 2/4.5 s."""
    ia_final = 2.0 * _par(4.0, 12.0) / (_par(4.0, 12.0) + 4.0)
    vth = (10.0 / 2.0 + 24.0 / 6.0) / (1.0 / 2.0 + 1.0 / 6.0)
    return {
        'a) i': Exponencial(2.0 * 4.0 / (4.0 + 4.0), ia_final, 3.5 / (4.0 + _par(4.0, 12.0))),
        'b) i': Exponencial(10.0 / (2.0 + 3.0), vth / (_par(2.0, 6.0) + 3.0), 2.0 / (_par(2.0, 6.0) + 3.0)),
    }


def problema_7_54():
    """Otros dos circuitos RL con una llave que se cierra: corriente del inductor antes y después.

    a) 2 A en paralelo con 4 Ω, con una rama 12 Ω + llave y la rama 4 Ω + 3.5 H (i); b) tres ramas en paralelo:
    10 V + 2 Ω, 24 V + llave + 6 Ω, y 2 H + 3 Ω (i).
    """
    s = senales_7_54()
    return {
        'a) i, t < 0 [A]': s['a) i'].inicial,
        'a) τ [s]': s['a) i'].tau,
        'a) i(t), t > 0 [A]': _formula(s['a) i']),
        'b) i, t < 0 [A]': s['b) i'].inicial,
        'b) τ [s]': s['b) i'].tau,
        'b) i(t), t > 0 [A]': _formula(s['b) i']),
        'metodo': 'Divisores de corriente (a) y Millman (b) en cd antes y después; τ = L/RTh.',
        'nota': 'Las dos llaves se cierran en t = 0, según las flechas. En b) el Thevenin después es 13.5 V con '
        '1.5 Ω.',
    }


def senales_7_55():
    """0.5 H y 2 Ω; antes, la fuente 4io fija 96 V en P (io = 24 A); después io = 0 y P queda a tierra."""
    io = 24.0 / (4.0 - 3.0)
    i = Exponencial(4.0 * io / 2.0, 0.0, 0.5 / 2.0)
    return {'i': i, 'v': Exponencial(2.0 * i.inicial, 0.0, i.tau)}


def problema_7_55():
    """Inductor de 0.5 H alimentado por una fuente de tensión dependiente que una llave de dos vías desconecta.

    24 V y 3 Ω llegan por una llave de dos vías al nodo P; el otro contacto lleva a 8 Ω y 20 V. En P, una fuente de
    tensión 4io (io, la corriente de P hacia el 3 Ω) y 0.5 H en serie con 2 Ω (tensión v).
    """
    s = senales_7_55()
    return {
        'v, t < 0 [V]': s['v'].inicial,
        **_transitorio('v', 'V', s['v']),
        'metodo': 'Antes: io = (4io − 24)/3 da io = 24 A y vP = 96 V; i = 48 A en régimen. Después la rama de 3 Ω '
        'queda abierta, io = 0, la fuente dependiente es un cortocircuito y L se descarga en 2 Ω.',
        'nota': 'Se toma que la llave pasa del contacto de la rama de 24 V al de la rama de 20 V, según la flecha; '
        'esta última queda en paralelo con la fuente dependiente y no influye en v.',
    }


def senales_7_56():
    """0.5 H con 6 Ω: antes, i = 12/6 A; después, el Thevenin del nodo b es 16 V con 4 Ω."""
    i = Exponencial(12.0 / 6.0, 16.0 / (4.0 + 6.0), 0.5 / (4.0 + 6.0))
    return {'i': i, 'v': Exponencial(0.5 * (i.final - i.inicial) / i.tau, 0.0, i.tau)}


def problema_7_56():
    """Inductor de 0.5 H cuando una llave separa la fuente de 2 A del resto del circuito.

    2 A y 12 Ω, unidos por una llave que se abre al nodo b; en b, 20 Ω a 0, 6 Ω hasta 0.5 H (v) y 5 Ω hasta una
    fuente de 20 V.
    """
    s = senales_7_56()
    return {
        'i(0) [A]': s['i'].inicial,
        'i(∞) [A]': s['i'].final,
        **_transitorio('v', 'V', s['v']),
        'metodo': 'Antes: nodal en b con L en cortocircuito, vb(1/12 + 1/20 + 1/6 + 1/5) = 2 + 4, vb = 12 V. '
        'Después: Thevenin en b de 16 V y 4 Ω; v = L di/dt.',
        'nota': 'La llave se abre en t = 0, según la flecha.',
    }


def senales_7_57():
    """Cada rama RL se descarga por separado a través de la llave cerrada."""
    v0 = 5.0 / (1.0 / 6.0 + 1.0 / 5.0 + 1.0 / 20.0)
    return {'i1': Exponencial(v0 / 5.0, 0.0, 2.5 / 5.0), 'i2': Exponencial(v0 / 20.0, 0.0, 4.0 / 20.0)}


def problema_7_57():
    """5 A, 6 Ω, una llave que se cierra, y las ramas 5 Ω + 2.5 H (i1) y 20 Ω + 4 H (i2), todo en paralelo."""
    s = senales_7_57()
    return {
        'i1(t) [A]': _formula(s['i1']),
        'i2(t) [A]': _formula(s['i2']),
        'τ1 [s]': s['i1'].tau,
        'τ2 [s]': s['i2'].tau,
        'metodo': 'Antes, inductores en cortocircuito: 12 V sobre el paralelo de 6, 5 y 20 Ω. La llave cerrada '
        'pone las ramas en cortocircuito y cada una decae con su propia constante de tiempo.',
        'nota': 'La llave se cierra en t = 0, según la flecha.',
    }


def senales_7_58():
    """Circuito del 7.17 con 20 V: i va de 10 A a 20/4 A con τ = 1/16 s; vo = 20 − 1 Ω·i."""
    i = Exponencial(10.0, 20.0 / 4.0, 0.25 / 4.0)
    return {'i': i, 'vo': Exponencial(20.0 - i.inicial, 20.0 - i.final, i.tau)}


def problema_7_58():
    """El circuito del problema 7.17 con i(0) = 10 A y v(t) = 20u(t) V."""
    s = senales_7_58()
    return {
        **_transitorio('vo', 'V', s['vo']),
        'i(t) [A]': _formula(s['i']),
        'metodo': 'i(∞) = 20/(1 + 3) A, τ = (1/4)/4 s; vo = v − 1 Ω·i.',
    }


def senales_7_59():
    """1.5 H con el Thevenin de 18 V, 6 Ω y 3 Ω (6 V, 2 Ω) y 4 Ω en serie; vo = L di/dt."""
    i = Exponencial(0.0, 6.0 / (2.0 + 4.0), 1.5 / (2.0 + 4.0))
    return {'i': i, 'vo': Exponencial(1.5 * i.final / i.tau, 0.0, i.tau)}


def problema_7_59():
    """Fuente vs = 18u(t), 6 Ω hasta el nodo a, 3 Ω de a a 0, 4 Ω y 1.5 H (vo) en serie de a a 0."""
    return {
        **_transitorio('vo', 'V', senales_7_59()['vo']),
        'metodo': 'Thevenin en a (6 V, 2 Ω); i del inductor de 0 a 1 A con τ = 1.5/6 s; vo = L di/dt.',
    }


def senales_7_60():
    """8 H con 5∥20 Ω y 4 A; v = L di/dt."""
    i = Exponencial(0.0, 4.0, 8.0 / _par(5.0, 20.0))
    return {'i': i, 'v': Exponencial(8.0 * i.final / i.tau, 0.0, i.tau)}


def problema_7_60():
    """4u(t) A, 5 Ω, 8 H y 20 Ω (v) en paralelo; el inductor parte sin corriente."""
    return {
        **_transitorio('v', 'V', senales_7_60()['v']),
        'metodo': 'τ = L/(5∥20 Ω); la corriente del inductor va de 0 a 4 A y v = L di/dt.',
    }


def senales_7_61():
    """0.5 H en paralelo con 4 Ω; la corriente pasa de 5 A a 10 A."""
    i = Exponencial(5.0, 10.0, 0.5 / 4.0)
    return {'i': i, 'v': Exponencial(0.5 * (i.final - i.inicial) / i.tau, 0.0, i.tau)}


def problema_7_61():
    """Fuente is que pasa de 5 A a 10 A en t = 0, en paralelo con 4 Ω y 0.5 H (i, v)."""
    s = senales_7_61()
    return {
        'i, t < 0 [A]': s['i'].inicial,
        'v, t < 0 [V]': 0.0,
        **_transitorio('i', 'A', s['i']),
        'v(t), t > 0 [V]': _formula(s['v']),
        'metodo': 'τ = L/R = 0.5/4 s; i de 5 A a 10 A; v = L di/dt.',
    }


def senales_7_62():
    """2 H con 3∥6 Ω; la fuente u(t) por 6 Ω aporta 1/6 A y la u(t − 1) por 3 Ω aporta 1/3 A desde t = 1."""
    tau = 2.0 / _par(3.0, 6.0)
    primero = Exponencial(0.0, 1.0 / 6.0, tau)
    segundo = Exponencial(float(primero(1.0)), 1.0 / 6.0 + 1.0 / 3.0, tau, t0=1.0)
    return {'i': Tramos([(0.0, primero), (1.0, segundo)]), 'i1': primero, 'i2': segundo}


def problema_7_62():
    """u(t − 1) V con 3 Ω y u(t) V con 6 Ω, que alimentan desde los dos lados un inductor de 2 H (i); i(0) = 0."""
    s = senales_7_62()
    return {
        'τ [s]': s['i1'].tau,
        'i(t), 0 < t < 1 [A]': _formula(s['i1']),
        'i(1) [A]': s['i2'].inicial,
        'i(t), t > 1 [A]': _formula(s['i2']),
        'metodo': 'Superposición de dos respuestas de escalón con τ = L/(3∥6 Ω) = 1 s: '
        'i = (1/6)(1 − e^(−t))u(t) + (1/3)(1 − e^(−(t − 1)))u(t − 1).',
    }


def senales_7_63():
    """0.5 H con 2 A iniciales que se descarga en 5∥20 Ω."""
    i = Exponencial(10.0 / 5.0, 0.0, 0.5 / _par(5.0, 20.0))
    return {'i': i, 'v': Exponencial(-0.5 * i.inicial / i.tau, 0.0, i.tau)}


def problema_7_63():
    """10u(−t) V, 5 Ω hasta el nodo a, 20 Ω y 0.5 H (i, v) de a a 0."""
    s = senales_7_63()
    return {
        'i, t < 0 [A]': s['i'].inicial,
        'v, t < 0 [V]': 0.0,
        'i(t), t > 0 [A]': _formula(s['i']),
        'v(t), t > 0 [V]': _formula(s['v']),
        'τ [s]': s['i'].tau,
        'metodo': 'Antes: inductor en cortocircuito, i = 10/5 A. Después la fuente vale 0 y L ve 5∥20 Ω.',
    }


def senales_7_64():
    """4 H entre N y tierra: antes, en serie con 2 Ω y en paralelo con 3 Ω; después, en paralelo con 3 Ω."""
    va = 10.0 * _par(3.0, 2.0) / (6.0 + _par(3.0, 2.0))
    i = Exponencial(va / 2.0, (10.0 * 3.0 / 9.0) / _par(6.0, 3.0), 4.0 / _par(6.0, 3.0))
    return {'i': i, 'vo': Exponencial(4.0 * (i.final - i.inicial) / i.tau, 0.0, i.tau)}


def problema_7_64():
    """Tensión en 3 Ω cuando una llave pone en cortocircuito el resistor de 2 Ω.

    10 V (+ arriba) con 6 Ω hasta el nodo N; 3 Ω (vo) de N al borne negativo M de la fuente; 2 Ω de M a tierra, con
    una llave en paralelo que se cierra; 4 H de N a tierra.
    """
    return {
        **_transitorio('vo', 'V', senales_7_64()['vo']),
        'metodo': 'Antes: el inductor en serie con 2 Ω queda en paralelo con 3 Ω, vo = 1.667 V e iL = 0.8333 A. '
        'Después: Thevenin de 3.333 V y 2 Ω sobre el inductor; vo = L di/dt.',
        'nota': 'La llave se cierra en t = 0, según la flecha.',
    }


def senales_7_65():
    """2 H con el Thevenin del pulso de 10 V, 5 Ω y 20 Ω (8 V, 4 Ω)."""
    tau = 2.0 / _par(5.0, 20.0)
    subida = Exponencial(0.0, 8.0 / 4.0, tau)
    bajada = Exponencial(float(subida(1.0)), 0.0, tau, t0=1.0)
    return {'i': Tramos([(0.0, subida), (1.0, bajada)]), 'i1': subida, 'i2': bajada}


def problema_7_65():
    """Pulso de 10 V entre 0 y 1 s, 5 Ω hasta el nodo a, 20 Ω y 2 H (i) de a a 0."""
    s = senales_7_65()
    return {
        'τ [s]': s['i1'].tau,
        'i(t), 0 < t < 1 [A]': _formula(s['i1']),
        'i(1) [A]': s['i2'].inicial,
        'i(t), t > 1 [A]': _formula(s['i2']),
        'metodo': 'Thevenin del lado de la fuente (8 V, 4 Ω): subida hacia 2 A y descarga desde i(1), τ = 0.5 s.',
    }


# --- Sección 7.7: circuitos de amplificadores operacionales de primer orden ---


def senales_7_66():
    """Integrador con pérdidas: vo tiende a −(50/20)·1 V con τ = 50 kΩ·0.5 µF."""
    return {'vo': Exponencial(0.0, -50.0 / 20.0, 50e3 * 0.5e-6)}


def problema_7_66():
    """Amplificador inversor con 20 kΩ de entrada y 50 kΩ ∥ 0.5 µF de realimentación; vs pasa de 0 a 1 V."""
    return {
        **_transitorio('vo', 'V', senales_7_66()['vo']),
        'metodo': 'Tierra virtual: la corriente vs/20 kΩ carga el paralelo RC de realimentación; τ = RfC.',
    }


def senales_7_67():
    """Seguidor con vo = v; LCK en el nodo común de las tres R: vL = 2v/3; C dv/dt = −v/(3R)."""
    return {'vo': Exponencial(5.0, 0.0, 3.0 * 10e3 * 1e-6)}


def problema_7_67():
    """Seguidor de tensión con una red de tres resistores R y un capacitor C; v(0) = 5 V.

    La salida está unida a la entrada inversora; tres resistores R desde un nodo común van a la salida, a la entrada
    no inversora (con C a tierra) y a tierra.
    """
    return {
        **_transitorio('vo', 'V', senales_7_67()['vo']),
        'metodo': 'vo = v (seguidor). En el nodo común, (vL − v)/R + (vL − v)/R + vL/R = 0, vL = 2v/3; en el '
        'capacitor C dv/dt = (vL − v)/R = −v/(3R): τ = 3RC.',
    }


def senales_7_68():
    """Salida del amplificador no inversor de ganancia 2 con 4 V en la entrada, para t > 0."""
    return {'vo': lambda t: 4.0 * (1.0 + 10e3 / 10e3) + 0.0 * np.asarray(t, dtype=float)}


def problema_7_68():
    """4 V aplicados por una llave a un amplificador no inversor de ganancia 1 + 10k/10k; 25 µF a la salida."""
    return {
        'vo(t), t > 0 [V]': float(senales_7_68()['vo'](1.0)),
        'metodo': 'Amplificador no inversor: vo = 2·4 V desde que se cierra la llave.',
        'nota': 'Con el amplificador operacional ideal, la salida es una fuente de tensión: el capacitor de salida '
        'no forma una constante de tiempo y vo salta a 8 V (antes valía 0).',
    }


def senales_7_69():
    """Inversor con 10 kΩ de entrada y 120 kΩ ∥ 25 mF de realimentación, con 4 V desde t = 0."""
    return {'vo': Exponencial(0.0, -120e3 / 10e3 * 4.0, 120e3 * 25e-3)}


def problema_7_69():
    """Amplificador inversor con realimentación RC, al que se conectan 4 V en t = 0.

    4 V, 10 kΩ y una llave que se cierra hacia la entrada inversora; realimentación con 20 kΩ + 100 kΩ en serie, en
    paralelo con 25 mF; entrada no inversora a tierra.
    """
    return {
        **_transitorio('vo', 'V', senales_7_69()['vo']),
        'metodo': 'Tierra virtual: 0.4 mA entran al paralelo RC de realimentación; vo(∞) = −(120/10)·4 V, τ = RfC.',
        'nota': 'Con los 25 mF impresos τ es de 3000 s (50 min); si fueran 25 µF, τ = 3 s. Capacitor descargado '
        'antes de cerrar la llave.',
    }


def senales_7_70():
    """Salida vo = vs + vs·t/(RC) con el capacitor descargado (no hay exponencial: integrador)."""
    return {'vo': lambda t: 20e-3 + 20e-3 * np.asarray(t, dtype=float) / (20e3 * 5e-6)}


def problema_7_70():
    """Fuente vs conectada por una llave a la entrada no inversora; la inversora va a 0 (20 kΩ) y a la salida (5 µF).

    La realimentación es sólo el capacitor, así que el circuito integra la corriente constante del resistor.
    """
    return {
        'vo(t) [V]': '$0.02 + 0.2t$',
        'metodo': 'La entrada inversora sigue a vs; la corriente vs/20 kΩ, constante, sale del capacitor, que se '
        'carga linealmente: vo = vs + vs·t/(RC), RC = 0.1 s.',
        'nota': 'vo crece sin límite en el modelo ideal hasta que el amplificador se satura. Capacitor descargado '
        'en t = 0.',
    }


def senales_7_71():
    """No inversor de ganancia 2 que carga 10 µF a través de 20 kΩ."""
    return {'v': Exponencial(0.0, 2.0 * 3.0, 20e3 * 10e-6)}


def problema_7_71():
    """Fuente vs = 3 V en la entrada no inversora, ganancia 1 + 10k/10k, y la salida carga 10 µF (v) por 20 kΩ."""
    return {
        **_transitorio('v', 'V', senales_7_71()['v']),
        'metodo': 'La salida es una fuente ideal de 6 V; carga RC con τ = 20 kΩ·10 µF.',
        'nota': 'Se lee el dato «v0 = 0» como la tensión inicial del capacitor.',
    }


def senales_7_72():
    """Seguidor de 3u(t) que carga C (v(0) = −2 V) a través de R; io = (3 − v)/R."""
    v = Exponencial(-2.0, 3.0, 10e3 * 10e-6)
    return {'v': v, 'io': Exponencial((3.0 - v.inicial) / 10e3, 0.0, v.tau)}


def problema_7_72():
    """Seguidor de tensión de 3u(t) cuya salida alimenta C (v) en serie con R (io) a tierra; v(0) = −2 V."""
    s = senales_7_72()
    return {
        **_transitorio('io', 'mA', s['io'], escala=1e3),
        'v(t) [V]': _formula(s['v']),
        'metodo': 'La salida del seguidor es 3 V; el capacitor va de −2 V a 3 V con τ = RC = 0.1 s; io = (3 − v)/R.',
    }


def senales_7_73():
    """La rama R1 + C entre 4 V y la tierra virtual: v va de 1 a 4 V; vo = −Rf·(4 − v)/R1."""
    v = Exponencial(1.0, 4.0, 10e3 * 20e-6)
    return {'v': v, 'vo': Exponencial(-20e3 * (4.0 - v.inicial) / 10e3, 0.0, v.tau)}


def problema_7_73():
    """Inversor con R1 en serie con C (v) en la entrada y Rf en la realimentación; entrada 4u(t), v(0) = 1 V."""
    s = senales_7_73()
    return {
        **_transitorio('vo', 'V', s['vo']),
        'v(t) [V]': _formula(s['v']),
        'metodo': 'La entrada inversora es tierra virtual: R1 y C forman un RC serie con τ = R1C; la corriente '
        '(4 − v)/R1 pasa por Rf y vo = −Rf·i.',
    }


def senales_7_74():
    """Salida del inversor de transresistencia 10 kΩ con 10 µA, para t > 0."""
    return {'vo': lambda t: -10e3 * 10e-6 + 0.0 * np.asarray(t, dtype=float)}


def problema_7_74():
    """Fuente is = 10u(t) µA que atraviesa 2 µF ∥ 50 kΩ hasta la entrada inversora; 10 kΩ de realimentación."""
    return {
        'vo(t), t > 0 [V]': float(senales_7_74()['vo'](1.0)),
        'metodo': 'Toda la corriente is llega a la tierra virtual y sale por la realimentación: vo = −10 kΩ·is.',
        'nota': 'El RC en serie con la fuente de corriente sólo cambia la tensión del nodo de la fuente '
        '(τ = 0.1 s), no vo, que salta a −0.1 V.',
    }


def senales_7_75():
    """La corriente vs/20 kΩ sale de la salida por 10 kΩ ∥ 2 µF: v va de 1 V a −2 V; vo = vs − v."""
    v = Exponencial(1.0, -4.0 / 20e3 * 10e3, 10e3 * 2e-6)
    return {'v': v, 'vo': Exponencial(4.0 - v.inicial, 4.0 - v.final, v.tau)}


def problema_7_75():
    """Amplificador no inversor con vs = 4u(t) y un paralelo RC en la realimentación; v(0) = 1 V.

    La entrada inversora tiene 20 kΩ a tierra y 10 kΩ ∥ 2 µF (v, io) hasta la salida.
    """
    s = senales_7_75()
    return {
        **_transitorio('vo', 'V', s['vo']),
        'io(t), t > 0 [mA]': -4.0 / 20e3 * 1e3,
        'v(t) [V]': _formula(s['v']),
        'metodo': 'La entrada inversora sigue a vs = 4 V; por el paralelo RC circula siempre la corriente de 20 kΩ, '
        'io = −0.2 mA; v va de 1 V a −2 V con τ = 10 kΩ·2 µF; vo = vs − v.',
    }


# --- Sección 7.8: análisis transitorio con PSpice ---


def senales_7_76():
    """El circuito del problema 7.49."""
    return senales_7_49()


def problema_7_76():
    """El problema 7.49 resuelto por simulación (netlist problema-7-76.cir)."""
    return {
        **{k: v for k, v in problema_7_49().items() if k not in ('metodo', 'nota')},
        'metodo': 'Simulación .tran en ngspice de problema-7-76.cir (pulso como PWL); coincide con la solución '
        'analítica del 7.49.',
    }


def senales_7_77():
    """100 mF entre b (6 Ω a 0) y c (20 Ω a 0 y 5 Ω a 30 V); antes, b estaba a 12 V por los 5 A en 4∥6 Ω."""
    vc = 30.0 * 20.0 / 25.0
    return {'v': Exponencial(5.0 * _par(4.0, 6.0) - vc, 0.0 - vc, (6.0 + _par(20.0, 5.0)) * 0.1)}


def problema_7_77():
    """Capacitor de 100 mF entre dos partes del circuito, una de las cuales pierde su fuente de 5 A en t = 0.

    5 A y 4 Ω unidos por una llave que se abre al nodo b (6 Ω a 0); 100 mF de b a c (v); en c, 20 Ω a 0 y 5 Ω
    hasta una fuente de 30 V.
    """
    return {
        **_transitorio('v', 'V', senales_7_77()['v']),
        'metodo': 'Simulación .tran de problema-7-77.cir; a mano: v(0) = 12 − 24 V, v(∞) = 0 − 24 V y '
        'τ = (6 + 20∥5) Ω·0.1 F.',
    }


def senales_7_78():
    """2 H con 4 Ω desde el nodo n (6 Ω a 0); la fuente de 108 V pasa de alimentar n por 6 Ω a hacerlo por 3 Ω."""
    vn0 = 108.0 * _par(6.0, 4.0) / (6.0 + _par(6.0, 4.0))
    vth, rth = 108.0 * 6.0 / 9.0, _par(3.0, 6.0)
    return {'i': Exponencial(vn0 / 4.0, vth / (rth + 4.0), 2.0 / (rth + 4.0))}


def problema_7_78():
    """Inductor de 2 H cuando la fuente de 108 V pasa a alimentarlo por otro resistor.

    108 V y una llave de dos vías: por a, 6 Ω hasta el nodo n; por b, 3 Ω hasta n. En n, 6 Ω a 0 y 4 Ω en serie con
    2 H (i).
    """
    return {
        **_transitorio('i', 'A', senales_7_78()['i']),
        'metodo': 'Simulación .tran de problema-7-78.cir; a mano: i(0) por divisores con L en cortocircuito, '
        'Thevenin en n de 72 V y 2 Ω después, τ = 2 H/6 Ω.',
    }


def senales_7_79():
    """0.1 H en paralelo con 4 Ω; antes, 12 V por 3 Ω; después, −4 V por 3 + 5 Ω."""
    rth = _par(3.0 + 5.0, 4.0)
    return {'io': Exponencial(12.0 / 3.0, -4.0 / 8.0, 0.1 / rth)}


def problema_7_79():
    """Inductor de 0.1 H que pasa de una fuente de 12 V a una de 4 V invertida.

    Llave de dos vías con el polo común unido a 3 Ω, que va al nodo n con 0.1 H (io) y 4 Ω a 0. Contacto a: fuente
    de 12 V; contacto b: 5 Ω en serie con una fuente de 4 V con el borne negativo hacia el resistor.
    """
    return {
        **_transitorio('io', 'A', senales_7_79()['io']),
        'metodo': 'Simulación .tran de problema-7-79.cir; a mano: io(0) = 12/3 A (L en cortocircuito), '
        'io(∞) = −4/8 A y τ = L/(8∥4 Ω).',
    }


def senales_7_80():
    """4 H con 3 A iniciales que se descarga en 6∥3 Ω; vo = −2 Ω·iL."""
    il = Exponencial(30.0 / 10.0, 0.0, 4.0 / _par(6.0, 3.0))
    vo = Exponencial(-_par(6.0, 3.0) * il.inicial, 0.0, il.tau)
    return {
        'iL': il,
        'vo': vo,
        'i2': Exponencial(vo.inicial / 6.0, 0.0, il.tau),
        'i1': lambda t: 30.0 / 15.0 + 0.0 * np.asarray(t, dtype=float),
    }


def problema_7_80():
    """Circuito que una llave de dos vías divide en dos mitades en t = 0.

    30 V y 10 Ω hasta el nodo izquierdo (5 Ω, i1), unido por el contacto a de la llave al nodo derecho, donde están
    6 Ω (i2) y 4 H (iL, vo); el contacto b lleva a 3 Ω. La llave pasa de a a b en t = 0.
    """
    s = senales_7_80()
    return {
        'a) i1(0−) [A]': 0.0,
        'a) i2(0−) [A]': 0.0,
        'a) vo(0−) [V]': 0.0,
        'a) i1(0+) [A]': float(s['i1'](0.0)),
        'a) i2(0+) [A]': s['i2'].inicial,
        'a) vo(0+) [V]': s['vo'].inicial,
        'b) τ [s]': s['iL'].tau,
        'b) iL(t) [A]': _formula(s['iL']),
        'c) i1(∞) [A]': float(s['i1'](10.0)),
        'c) i2(∞) [A]': 0.0,
        'c) vo(∞) [V]': 0.0,
        'metodo': 'Antes, el inductor pone en cortocircuito 5 Ω y 6 Ω y toma 30/10 A. Después, la parte izquierda '
        'queda sola (30 V en 10 + 5 Ω) y el inductor se descarga en 6∥3 Ω; simulación de problema-7-80.cir.',
        'nota': 'El enunciado no aclara si a) pide los valores inmediatamente antes o después de la maniobra; se dan '
        'los dos.',
    }


def senales_7_81():
    """El circuito del problema 7.65."""
    return senales_7_65()


def problema_7_81():
    """El problema 7.65 resuelto por simulación (netlist problema-7-81.cir)."""
    return {
        **{k: v for k, v in problema_7_65().items() if k not in ('metodo', 'nota')},
        'metodo': 'Simulación .tran en ngspice de problema-7-81.cir (pulso como PWL); coincide con la solución '
        'analítica del 7.65.',
    }


# --- Sección 7.9: aplicaciones ---


def problema_7_82():
    """Capacitor de 100 µF y constante de tiempo de 3 ms."""
    return {
        'R [Ω]': 3e-3 / 100e-6,
        'metodo': 'R = τ/C.',
    }


def problema_7_83():
    """RC serie de 120 V, 34 MΩ y 15 µF: el tiempo que tarda en cargarse a 85.6 V mide una carrera de 4 km."""
    tau = 34e6 * 15e-6
    tiempo = tau * math.log(120.0 / (120.0 - 85.6))
    return {
        'τ [s]': tau,
        't [s]': tiempo,
        'velocidad [m/s]': 4000.0 / tiempo,
        'velocidad [km/h]': 4000.0 / tiempo * 3.6,
        'metodo': 'v = 120(1 − e^(−t/τ)) = 85.6 V da t = τ·ln[120/(120 − 85.6)]; velocidad = 4 km/t.',
    }


def problema_7_84():
    """Bobina de 160 mH y 8 Ω a la que se aplica una tensión constante."""
    tau = 160e-3 / 8.0
    return {
        'τ [ms]': tau * 1e3,
        't 60 % [ms]': tau * math.log(1.0 / (1.0 - 0.6)) * 1e3,
        'metodo': 'i = I(1 − e^(−t/τ)) = 0.6I da t = τ·ln 2.5, τ = L/R.',
    }


def problema_7_85():
    """Oscilador de relajación con una lámpara de neón.

    120 V y 4 MΩ cargan 6 µF; la lámpara, en paralelo, enciende a 75 V (120 Ω) y se apaga a 30 V (resistencia
    infinita).
    """
    r_lampara = 120.0
    vth = 120.0 * r_lampara / (4e6 + r_lampara)
    tau_encendida = _par(4e6, r_lampara) * 6e-6
    encendida = tau_encendida * math.log((75.0 - vth) / (30.0 - vth))
    apagada = 4e6 * 6e-6 * math.log((120.0 - 30.0) / (120.0 - 75.0))
    return {
        'a) t encendida [ms]': encendida * 1e3,
        'b) t entre destellos [s]': apagada,
        'periodo [s]': apagada + encendida,
        'metodo': 'Encendida: descarga de 75 V a 30 V con τ = (4 MΩ∥120 Ω)·6 µF. Apagada: carga de 30 V a 75 V '
        'hacia 120 V con τ = 4 MΩ·6 µF = 24 s, t = 24·ln 2.',
        'nota': 'b) se toma como el tiempo con la lámpara apagada; el período completo suma el tiempo encendida.',
    }


def problema_7_86():
    """12 V cargan 2 µF a través de una resistencia variable entre 100 kΩ y 1 MΩ, de 0 a 8 V."""
    factor = math.log(12.0 / (12.0 - 8.0))
    return {
        't mínimo [s]': 100e3 * 2e-6 * factor,
        't máximo [s]': 1e6 * 2e-6 * factor,
        'metodo': 'v = 12(1 − e^(−t/RC)) = 8 V da t = RC·ln 3, en los dos extremos de R.',
    }


def problema_7_87():
    """Bobina de un motor que se descarga en un resistor de 400 Ω al desconectarla.

    Motor (50 H, 100 Ω) alimentado con 120 V de cd, con el resistor de descarga en paralelo; al abrirse la llave la
    corriente de la bobina pasa al resistor.
    """
    corriente = 120.0 / 100.0
    tau = 50.0 / (100.0 + 400.0)
    return {
        'τ [s]': tau,
        'i 400 Ω en 100 ms [A]': corriente * math.exp(-0.1 / tau),
        'metodo': 'i(0) = 120/100 A en la bobina; después circula por 100 + 400 Ω con τ = L/R = 0.1 s.',
        'nota': 'Se da el módulo: la corriente en 400 Ω invierte su sentido respecto del que tenía con la fuente '
        'conectada (0.3 A).',
    }


# --- Problemas de mayor extensión ---


def problema_7_88():
    """RC serie de 300 kΩ y 200 pF excitado por un pulso de duración T."""
    tau = 300e3 * 200e-12
    return {
        'τ [µs]': tau * 1e6,
        'a) T mínimo [µs]': tau / 0.1 * 1e6,
        'b) T máximo [µs]': tau / 10.0 * 1e6,
        'metodo': 'Diferenciador si τ < 0.1T, es decir T > 10τ; integrador si τ > 10T, es decir T < τ/10.',
        'nota': 'En a), con la salida en el capacitor no se obtiene un diferenciador: se interpreta la pregunta '
        'como la duración mínima con que el circuito actúa como diferenciador (salida en el resistor).',
    }


def problema_7_89():
    """RL con R = 200 kΩ usado como diferenciador de pulsos de 10 µs."""
    return {
        'L máximo [H]': 0.1 * 10e-6 * 200e3,
        'metodo': 'τ = L/R < 0.1T da L < 0.1·T·R.',
    }


def problema_7_90():
    """Punta atenuadora: Rp = 6 MΩ en serie, y el osciloscopio Rs ∥ Cs; atenuación 10 y τ = 15 µs."""
    rs = 6e6 / 9.0
    return {
        'Rs [kΩ]': rs / 1e3,
        'Cs [pF]': 15e-6 / _par(6e6, rs) * 1e12,
        'metodo': 'Divisor Rs/(Rp + Rs) = 1/10; el capacitor ve Rp∥Rs, τ = (Rp∥Rs)·Cs.',
    }


def problema_7_91():
    """12 V, 50 Ω y una llave alimentan un inductor de 2 H con la rana (resistor R) en paralelo."""
    corriente = 12.0 / 50.0
    return {
        'R [Ω]': 2.0 / 5.0 * math.log(corriente / 10e-3),
        'metodo': 'Con la llave cerrada el inductor lleva 0.24 A; al abrirse, esa corriente decae en R con '
        'τ = L/R y debe valer 10 mA en t = 5 s: R = (L/5 s)·ln(0.24/0.01).',
    }


def senales_7_92():
    """Corriente i = C dv/dt de la diente de sierra (un período, desde t = 0)."""

    def corriente(t):
        t = np.asarray(t, dtype=float)
        return np.where(t < 2e-3, 4e-9 * 10.0 / 2e-3, -4e-9 * 10.0 / 5e-6)

    return {'i': corriente}


def problema_7_92():
    """Placas de 4 nF con una tensión en diente de sierra: sube 10 V en 2 ms y baja a 0 en 5 µs."""
    return {
        'i subida [µA]': 4e-9 * 10.0 / 2e-3 * 1e6,
        'i bajada [mA]': -4e-9 * 10.0 / 5e-6 * 1e3,
        'metodo': 'i = C dv/dt: una onda cuadrada de 20 µA durante 2 ms y −8 mA durante 5 µs, que se repite.',
    }
