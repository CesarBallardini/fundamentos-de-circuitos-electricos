"""Pruebas de los archivos sueltos de los problemas de práctica y de los ejemplos propios del capítulo 5.

Cada uno tiene su .py, su .m y su .cir, y su caja en los apuntes; las versiones se comparan con la respuesta del
libro (problemas de práctica) o con el resultado de los apuntes (ejemplos propios). En las netlists el amplificador
ideal es una fuente controlada de ganancia 10⁶ (10⁹ en las de ganancia alta), que se aparta del ideal en una parte
en 10⁵ o menos: la tolerancia de SPICE es al menos 1e-4.
"""

import json
import math
import pathlib

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[4]
HERE = RAIZ / 'src' / 'course' / 'apuntes' / 'cap05'
APUNTES = RAIZ / 'docs' / 'apuntes' / 'cap05-amplificadores-operacionales.md'
IDEAL = 1e-4  # tolerancia de las netlists con amplificadores de ganancia finita grande

# Modelo del 741 en el no inversor de la figura 5.7 (problemas de práctica 5.1 y 5.11), resuelto aparte.
VO_VS_741 = 8.99959265268771
IO_741 = 0.649970577962976  # mA

# Archivo → (título de su caja, resultado esperado, tolerancia relativa).
ESPERADO = {
    # El libro imprime 9.00041 y 0.657 mA: errata, ver la nota del problema en los apuntes.
    'problema_de_practica_5_1': (
        'problema de práctica 5.1',
        {'vo/vs': VO_VS_741, 'io [mA]': IO_741, 'vd [µV]': 45.1604559},
        1e-6,
    ),
    'problema_de_practica_5_2': ('problema de práctica 5.2', {'vo [V]': -4.0, 'vo/vs': -2.0, 'i [mA]': 0.2}, 1e-9),
    'problema_de_practica_5_3': ('problema de práctica 5.3', {'vo [mV]': -120.0, 'i [µA]': 8.0}, 1e-9),
    # Datos supuestos: is = 10 µA; a) R = 120 kΩ; b) R1 = R3 = 10 kΩ, R2 = 1 kΩ.
    'problema_de_practica_5_4': (
        'problema de práctica 5.4',
        {
            'a) vo [V]': -1.2,
            'a) vo/is [kΩ]': -120.0,
            'b) vx [V]': -0.1,
            'b) vo [V]': -1.2,
            'b) vo/is [kΩ]': -120.0,
            'b) fórmula [kΩ]': -120.0,
        },
        1e-9,
    ),
    'problema_de_practica_5_5': ('problema de práctica 5.5', {'vb [V]': 2.0, 'vo [V]': 7.0}, 1e-9),
    'problema_de_practica_5_6': ('problema de práctica 5.6', {'vo [V]': -3.8, 'io [mA]': -1.425}, 1e-9),
    # Comprobación del diseño con v1 = 1 V y v2 = 1.5 V, y con las dos entradas a 1 V (datos supuestos).
    'problema_de_practica_5_7': (
        'problema de práctica 5.7',
        {
            'R1 [kΩ]': 10.0,
            'R2 [kΩ]': 40.0,
            'R3 [kΩ]': 10.0,
            'R4 [kΩ]': 40.0,
            'vo con 1 V y 1.5 V [V]': 2.0,
            'vo con 1 V en las dos [V]': 0.0,
        },
        1e-9,
    ),
    'problema_de_practica_5_8': ('problema de práctica 5.8', {'vo [mV]': 20.0, 'io [µA]': 2.0}, 1e-9),
    'problema_de_practica_5_9': ('problema de práctica 5.9', {'vo [V]': 10.0, 'io [mA]': 1.0}, 1e-9),
    'problema_de_practica_5_10': ('problema de práctica 5.10', {'va [V]': 2.0, 'vb [V]': -7.5, 'vo [V]': 9.0}, 1e-9),
    # El libro usa el macromodelo uA741 (9.0027, 0.6502 mA); ngspice no lo trae y se usa el modelo lineal.
    'problema_de_practica_5_11': ('problema de práctica 5.11', {'vo/vs': VO_VS_741, 'io [mA]': IO_741}, 1e-6),
    'problema_de_practica_5_12': (
        'problema de práctica 5.12',
        {
            'a) |Vo| [V]': 0.5,
            'b) |Vo| [V]': 1.5,
            'c) palabra': '101',
            'c) |Vo| con esa palabra [V]': 1.25,
            'd) palabra': '111',
            'd) |Vo| con esa palabra [V]': 1.75,
        },
        1e-9,
    ),
    'problema_de_practica_5_13': ('problema de práctica 5.13', {'RG [Ω]': 50000 / 141, 'Av con ese RG': 142.0}, 1e-9),
    'propio_5_2': (
        'ejemplo propio 5.2',
        {
            'vo ideal [V]': 5.0,
            'io ideal [mA]': 2.55,
            'vo [V]': 4.999742484576025,
            'vd [µV]': 25.636179589338948,
            'vo/vi': 9.99948496915205,
            'Rin [GΩ]': 39.00737223793906,
            'vo sin carga [V]': 4.999748762062238,
            'Rout [mΩ]': 2.511123815672687,
            'vo/vi con A de 1e5': 9.998969991352734,
            'vo/vi con A de 1e3': 9.898038842180869,
        },
        1e-6,
    ),
    'propio_5_3': (
        'ejemplo propio 5.3',
        {'a) vo pico [V]': 0.0, 'b) vo pico [V]': 1.4, 'c) vo pico [mV]': 2 * (1 - 10 / 10.1) * 1e3},
        1e-9,
    ),
    'propio_5_5': (
        'ejemplo propio 5.5',
        {
            'a) vo [V]': 3.0,
            'b) coeficiente de v2': 198 * 205 / (5 * 203),
            'b) Ad': (198 * 205 / (5 * 203) + 40) / 2,
            'b) Acm': 198 * 205 / (5 * 203) - 40,
            'b) CMRR': ((198 * 205 / (5 * 203) + 40) / 2) / (40 - 198 * 205 / (5 * 203)),
            'b) CMRR en dB [dB]': 20 * math.log10(((198 * 205 / (5 * 203) + 40) / 2) / (40 - 198 * 205 / (5 * 203))),
            'b) vo [V]': 2.97955665024632,
            'b) vo por el modo común [mV]': 2 * (198 * 205 / (5 * 203) - 40) * 1e3,
            'c) error [A]': 2 * (198 * 205 / (5 * 203) - 40) * 100 / 3,
        },
        1e-9,
    ),
    'propio_5_7': (
        'ejemplo propio 5.7',
        {
            'vb [V]': 0.70358883700154,
            'protección [V]': -0.35179441850077,
            'medición [V]': 7.0358883700154,
            'vb con 20 veces [V]': 14.0717767400308,
            'protección con 20 veces [V]': -7.0358883700154,
            'medición con 20 veces sin saturar [V]': 140.717767400308,
            'límite del canal de medición': 10 / 7.0358883700154,
            'límite del canal de protección': 10 / 0.35179441850077,
            'medición con el 741 [V]': 7.035092596500721,
        },
        1e-9,
    ),
    'propio_5_8': (
        'ejemplo propio 5.8',
        {
            'a) RG [Ω]': 50000 / 39,
            'a) vo1 [V]': 0.5375,
            'a) vo2 [V]': 3.5375,
            'a) vo [V]': 3.0,
            'b) vo con el 741 [V]': 2.99936716482616,
            'b) vo del diferencial con conductores [V]': 2.9823219371981025,
            'b) modo común del diferencial con conductores [mV]': 11.590272284460402,
            'c) Acm': 0.99 * 2 / 1.99 - 1,
            'c) CMRR [dB]': 20 * math.log10(40 * (0.99 * 2 / 1.99 + 1) / 2 / (1 - 0.99 * 2 / 1.99)),
            'c) modo común [mV]': 2 * (0.99 * 2 / 1.99 - 1) * 1e3,
        },
        1e-9,
    ),
}
# El modelo del 741 y los barridos se resuelven en Python y en Octave con el mismo método; los valores numéricos
# copiados de una resolución aparte se comparan con 1e-9 salvo donde se indica.


def test_cada_item_del_inventario_tiene_sus_archivos():
    inventario = json.loads((HERE / 'inventario.json').read_text(encoding='utf-8'))
    for clave, v in inventario.items():
        clase, numero = clave.split(' ')
        if clase == 'ejemplo':
            continue
        archivo = ('problema_de_practica_' if clase == 'práctica' else 'propio_') + numero.replace('.', '_')
        assert archivo in ESPERADO, clave
        assert (HERE / f'{archivo}.cir').exists() == bool(v['spice']), clave


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_tiene_sus_archivos_y_su_caja(archivo):
    titulo = ESPERADO[archivo][0]
    for extension in ('py', 'm', 'cir'):
        assert (HERE / f'{archivo}.{extension}').exists(), extension
    assert APUNTES.read_text(encoding='utf-8').count(f'??? example "Código del {titulo}"') == 1


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_python(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.python(HERE / f'{archivo}.py', esperado, rel=rel)


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_octave(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.octave(HERE / f'{archivo}.m', esperado, rel=max(rel, 1e-5))


@pytest.mark.parametrize('archivo', list(ESPERADO))
def test_spice(archivo, cajas):
    _, esperado, rel = ESPERADO[archivo]
    cajas.spice(HERE / f'{archivo}.cir', esperado, rel=max(rel, IDEAL))
