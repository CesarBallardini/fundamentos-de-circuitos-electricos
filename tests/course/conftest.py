"""Utilidades de prueba de los ejercicios: correr netlists en ngspice y bloques %!test en Octave.

ngspice: se usa el binario `ngspice` del PATH o, si no está, la imagen Docker `fundamentos/ngspice-cli`
(tools/ngspice-cli/Dockerfile). Octave: `octave-cli` del PATH o la instalación de Chocolatey en Windows.
Si falta la herramienta, la prueba se omite con el motivo; nunca se da por buena sin correr.
"""

import contextlib
import glob
import importlib.util
import io
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import types

import pytest

RAIZ = pathlib.Path(__file__).resolve().parents[2]
# El código del curso no es un paquete: las pruebas importan cada módulo por su nombre (soluciones_cap07,
# practica_1_7), así que cada carpeta src/course/<parte>/<capítulo>/ va al sys.path. Los nombres no se repiten.
for _carpeta in sorted((RAIZ / 'src' / 'course').glob('*/*')):
    if _carpeta.is_dir() and _carpeta.name != '__pycache__':
        sys.path.insert(0, str(_carpeta))
NGSPICE_IMAGE = os.environ.get('NGSPICE_IMAGE', 'fundamentos/ngspice-cli')


# En Windows, ngspice.exe es la versión gráfica y no escribe en stdout; ngspice_con.exe es la de consola.
NGSPICE_NAMES = ('ngspice_con', 'ngspice')


def _ngspice_command():
    for name in NGSPICE_NAMES:
        if shutil.which(name):
            return [name, '-b']
    docker = shutil.which('docker')
    if docker:
        probe = subprocess.run([docker, 'image', 'inspect', NGSPICE_IMAGE], capture_output=True)
        if probe.returncode == 0:
            return [
                docker,
                'run',
                '--rm',
                '-i',
                '--entrypoint',
                'sh',
                NGSPICE_IMAGE,
                '-c',
                'cat > /tmp/c.cir && ngspice -b /tmp/c.cir',
            ]
    return None


def _octave_command():
    found = shutil.which('octave-cli')
    if found:
        return found
    if sys.platform == 'win32':
        candidates = sorted(glob.glob(r'C:\Program Files\GNU Octave\Octave-*\mingw64\bin\octave-cli.exe'))
        if candidates:
            return candidates[-1]
    return None


def correr_spice(netlist, control=()):
    """Corre la netlist con un bloque .control que imprime todos los vectores; devuelve {nombre: valor}.

    La netlist trae su análisis: `.op` (valores reales), `.ac` con un único punto de frecuencia (valores
    complejos, que ngspice imprime como `re,im`) o `.tran`, que devuelve sólo los resultados de las líneas `.meas tran`
    de la netlist (con el nombre de cada medición). Los nodos numéricos, que ngspice escribe `v(1)`, se devuelven por
    su nombre (`1`), igual que los demás nodos. `control`: líneas que se agregan al .control después del análisis
    (las usa respuestas_spice).
    """
    command = _ngspice_command()
    if command is None:
        pytest.skip('ngspice no está disponible (ni en el PATH ni la imagen Docker fundamentos/ngspice-cli)')
    text = pathlib.Path(netlist).read_text(encoding='utf-8')
    analysis = re.search(r'(?im)^\s*\.(op|ac\b.*|tran\b.*)\s*$', text)
    if analysis is None:
        raise AssertionError(f'{netlist}: falta el análisis (.op, .ac o .tran)')
    transitorio = analysis.group(1).lower().startswith('tran')
    if transitorio and not re.search(r'(?im)^\s*\.meas(ure)?\s+tran\b', text):
        raise AssertionError(f'{netlist}: un .tran necesita al menos una línea .meas tran')
    # Un .ac con líneas .meas ac (un barrido) devuelve sólo las mediciones, igual que un .tran.
    medir = transitorio or bool(re.search(r'(?im)^\s*\.meas(ure)?\s+ac\b', text))
    body = re.sub(r'(?im)^\s*\.(op|ac\b.*|tran\b.*|end)\s*$', '', text)
    imprimir = '' if medir else 'print all\n'
    extra = ''.join(f'{linea}\n' for linea in control)
    deck = f'{body.rstrip()}\n.control\nset numdgt=10\n{analysis.group(1)}\n{imprimir}{extra}.endc\n.end\n'
    if command[0] in NGSPICE_NAMES:
        # Un archivo temporal propio por corrida: dos sesiones de pytest a la vez no se pisan la netlist.
        descriptor, nombre = tempfile.mkstemp(suffix='.cir', prefix='ngspice_')
        tmp = pathlib.Path(nombre)
        try:
            with os.fdopen(descriptor, 'w', encoding='utf-8') as archivo:
                archivo.write(deck)
            out = subprocess.run(
                [*command, str(tmp)], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=60
            )
        finally:
            tmp.unlink(missing_ok=True)
    else:
        out = subprocess.run(
            command, input=deck, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120
        )
    number = r'[-+]?[0-9.]+(?:[eE][-+]?[0-9]+)?'
    values = {}
    # Una medición puede terminar con su instante o su frecuencia («at= 1.0e-03»); un vector de .op o .ac, no.
    # Sin saltos de línea dentro de la cola: si no, una medición se come el renglón siguiente.
    cola = r'(?:[ \t]+\S[^\n]*)?' if medir else r'\s*'
    for name, real, imag in re.findall(rf'^\s*(\S+)\s*=\s*({number})(?:,\s*({number}))?{cola}$', out.stdout, re.M):
        if medir and name.lower() == 'stack':  # «Stack = 0 bytes.», el resumen final de ngspice
            continue
        node = re.fullmatch(r'v\((.+)\)', name.lower())
        key = node.group(1) if node else name.lower()
        values[key] = complex(float(real), float(imag)) if imag else float(real)
    if not values:
        raise AssertionError(f'ngspice no devolvió resultados:\n{out.stdout}\n{out.stderr}')
    return values


# --- Octave por lotes: un solo proceso por carpeta ---

# Resultados de cada carpeta ya corrida en esta sesión: {carpeta: {nombre: resultado}} (ver _resultado_vacio).
_LOTES_OCTAVE = {}
_MARCA = '@@lote@@'


def _resultado_vacio():
    """Lo que deja un archivo .m en el lote: su salida impresa, un error, el registro de test() y sus %!test."""
    return types.SimpleNamespace(salida='', error='', registro='', pasados=0, totales=0)


def _script_del_lote(carpeta, nombres, con_test):
    """Script de Octave que llama a cada función sin argumentos (con evalc) y corre sus %!test, entre marcas."""
    lineas = [f"addpath('{carpeta.as_posix()}');"]
    for nombre in nombres:
        lineas += [
            f"printf('{_MARCA} archivo {nombre}\\n');",
            f"try, salida = evalc('{nombre}'); printf('%s', salida);",
            f"catch err, printf('{_MARCA} error %s\\n', err.message); end",
            f"printf('{_MARCA} fin-salida\\n');",
        ]
        if nombre in con_test:
            lineas += [
                f"[pasados, totales] = test('{nombre}', 'quiet', stdout);",
                f"printf('{_MARCA} test %d %d\\n', pasados, totales);",
            ]
    return '\n'.join(lineas) + '\n'


def _leer_lote(texto):
    """{nombre: resultado} a partir de la salida del script del lote."""
    resultados = {}
    actual = None
    zona = 'salida'
    for linea in texto.splitlines(keepends=True):
        if linea.startswith(_MARCA):
            palabras = linea[len(_MARCA) :].split(maxsplit=1)
            if palabras[0] == 'archivo':
                actual = resultados.setdefault(palabras[1].strip(), _resultado_vacio())
                zona = 'salida'
            elif palabras[0] == 'error':
                actual.error = palabras[1].strip()
            elif palabras[0] == 'fin-salida':
                zona = 'registro'
            elif palabras[0] == 'test':
                actual.pasados, actual.totales = map(int, palabras[1].split())
        elif actual is not None:
            setattr(actual, zona, getattr(actual, zona) + linea)
    return resultados


def lote_octave(carpeta):
    """Corre todos los .m de la carpeta en un solo proceso de Octave (una vez por sesión) y devuelve sus resultados.

    Arrancar Octave tarda casi un segundo: con un proceso por archivo, los cientos de archivos de los problemas
    sumarían minutos. Cada función se llama sin argumentos, como la llamaría un lector, y su salida queda guardada;
    los archivos con bloques %!test, además, los corren con test().
    """
    carpeta = pathlib.Path(carpeta).resolve()
    if carpeta not in _LOTES_OCTAVE:
        octave = _octave_command()
        if octave is None:
            pytest.skip('Octave no está disponible')
        archivos = sorted(carpeta.glob('*.m'))
        nombres = [a.stem for a in archivos]
        con_test = {a.stem for a in archivos if re.search(r'(?m)^%!test', a.read_text(encoding='utf-8'))}
        with tempfile.TemporaryDirectory() as tmp:
            script = pathlib.Path(tmp) / 'lote_octave.m'
            script.write_text(_script_del_lote(carpeta, nombres, con_test), encoding='utf-8')
            out = subprocess.run(
                [octave, '--no-gui', '--quiet', '--no-init-file', str(script)],
                capture_output=True,
                text=True,
                encoding='utf-8',
                errors='replace',
                timeout=120 + 5 * len(nombres),
                cwd=tmp,
            )
        resultados = _leer_lote(out.stdout)
        faltan = [n for n in nombres if n not in resultados]
        if faltan:
            raise AssertionError(f'Octave no corrió {faltan} en {carpeta}:\n{out.stdout[-2000:]}\n{out.stderr}')
        _LOTES_OCTAVE[carpeta] = resultados
    return _LOTES_OCTAVE[carpeta]


def _resultado_octave(archivo):
    path = pathlib.Path(archivo).resolve()
    resultado = lote_octave(path.parent).get(path.stem)
    if resultado is None:
        pytest.fail(f'Octave: {path} no existe')
    return path, resultado


def correr_octave_tests(archivo):
    """Corre los bloques %!test del archivo .m con Octave (en el lote de su carpeta); falla si alguno no pasa."""
    path, r = _resultado_octave(archivo)
    if r.totales == 0:
        pytest.fail(f'Octave: {path.name} no tiene bloques %!test\n{r.error}')
    if r.pasados != r.totales:
        pytest.fail(f'Octave: fallaron {r.totales - r.pasados} de {r.totales} %!test de {path.name}\n{r.registro}')


def salida_octave(archivo):
    """Lo que imprime la función del archivo .m llamada sin argumentos (en el lote de su carpeta)."""
    path, r = _resultado_octave(archivo)
    if r.error:
        pytest.fail(f'Octave: {path.name} falló: {r.error}\n{r.salida}')
    return r.salida


# --- Archivos sueltos de ejemplos y problemas: «nombre = valor unidad» ---

PREFIJOS_SI = {'p': 1e-12, 'n': 1e-9, 'µ': 1e-6, 'μ': 1e-6, 'u': 1e-6, 'm': 1e-3, 'k': 1e3, 'M': 1e6, 'G': 1e9}
UNIDADES_SI = {'A', 'V', 'W', 'Ω', 'S', 'F', 'H', 's', 'Hz', 'J', 'C', 'Wh', 'VA', 'VAR', 'rad', 'rad/s', '%', '°'}
# Derivadas, tasas y unidades sin dimensión de los capítulos 5, 8, 12, 14, 16 y 19.
UNIDADES_SI |= {'var', '1/s', 'Np/s', 'A/s', 'V/s', 'dB', 'dB/década'}
# Unidades que no son SI ni llevan prefijo: cuánto vale cada una.
UNIDADES_ESPECIALES = {'ppm': 1e-6}


def separar_clave(clave):
    """'a) i [mA]' da ('a) i', 'mA'); una clave sin unidad da (clave, '')."""
    if clave.endswith(']') and ' [' in clave:
        nombre, unidad = clave[:-1].rsplit(' [', 1)
        return nombre, unidad
    return clave, ''


def factor_si(unidad):
    """Cuánto vale una unidad de la clave en unidades SI: 'mA' da 1e-3, 'kΩ' da 1e3, 'ppm' da 1e-6, 'V' y '' dan 1."""
    if unidad in UNIDADES_SI or not unidad:
        return 1.0
    if unidad in UNIDADES_ESPECIALES:
        return UNIDADES_ESPECIALES[unidad]
    if unidad[0] in PREFIJOS_SI and unidad[1:] in UNIDADES_SI:
        return PREFIJOS_SI[unidad[0]]
    raise ValueError(f'unidad desconocida: {unidad!r} (agregarla a UNIDADES_SI o a PREFIJOS_SI)')


def _numero(texto):
    """Un número impreso por Python o por Octave: real, complejo (3+4j o 3+4i) o lista separada por comas."""
    partes = [p.strip() for p in texto.split(',')]
    valores = []
    for parte in partes:
        try:
            valores.append(float(parte))
        except ValueError:
            valores.append(complex(parte.replace('i', 'j')))
    return valores[0] if len(valores) == 1 else valores


def leer_salida(texto, claves):
    """{clave: texto del valor} de las líneas «nombre = valor unidad» que imprime un archivo suelto.

    Se buscan los nombres de las claves esperadas (un nombre puede contener « = »); falta una línea → error.
    Si la clave tiene unidad, se prefiere la línea que además termina en esa unidad: así se distinguen las
    claves del mismo nombre en varias unidades ('t [s]', 't [h]').
    """
    lineas = [x.rstrip() for x in texto.splitlines()]
    valores = {}
    for clave in claves:
        nombre, unidad = separar_clave(clave)
        prefijo = f'{nombre} = '
        candidatas = [x for x in lineas if x.startswith(prefijo)]
        con_unidad = [x for x in candidatas if unidad and x.endswith(f' {unidad}')]
        linea = (con_unidad or candidatas or [None])[0]
        if linea is None:
            raise AssertionError(f'falta la línea «{prefijo}…» en la salida:\n{texto}')
        valor = linea[len(prefijo) :].strip()
        if unidad and valor.endswith(unidad):
            valor = valor[: -len(unidad)].strip()
        valores[clave] = valor
    return valores


def comparar(obtenido, esperado, rel, origen):
    """Compara cada clave esperada con la obtenida: números con tolerancia relativa, textos iguales."""
    for clave, valor in esperado.items():
        assert clave in obtenido, f'{origen}: falta {clave!r}'
        recibido = obtenido[clave]
        if isinstance(valor, str):
            assert recibido == valor, (origen, clave)
        else:
            if isinstance(recibido, str):
                recibido = _numero(recibido)
            assert recibido == pytest.approx(valor, rel=rel, abs=1e-12), (origen, clave)


def respuestas_spice(netlist):
    """{nombre: valor en SI} de las líneas `* respuesta: <nombre> = <expresión>` de la netlist.

    La expresión es de ngspice (v(a), i(v1), abs(…), + − * /) y la calcula el propio ngspice después del análisis
    (`let`). En un .tran o un barrido .ac, la expresión es el nombre de una línea .meas: los resultados de .meas no
    son vectores que `let` pueda usar. El nombre es el de la clave de la respuesta sin la unidad:
    `* respuesta: a) i = -i(v1)` para 'a) i [mA]'.
    """
    texto = pathlib.Path(netlist).read_text(encoding='utf-8')
    respuestas = [m.rsplit(' = ', 1) for m in re.findall(r'(?m)^\*\s*respuesta:\s*(.+?)\s*$', texto)]
    if not respuestas or any(len(r) != 2 for r in respuestas):
        raise AssertionError(f'{netlist}: hace falta al menos una línea «* respuesta: nombre = expresión»')
    medicion = re.compile(r'[A-Za-z_]\w*')
    calculadas = [(k, e) for k, (_, e) in enumerate(respuestas) if not medicion.fullmatch(e)]
    control = [f'let resp_{k} = {expresion}' for k, expresion in calculadas]
    control += [f'print resp_{k}' for k, _ in calculadas]
    vectores = correr_spice(netlist, control)
    valores = {}
    for k, (nombre, expresion) in enumerate(respuestas):
        vector = expresion.lower() if medicion.fullmatch(expresion) else f'resp_{k}'
        if vector not in vectores:
            raise AssertionError(f'{netlist}: ngspice no calculó «{expresion}» ({nombre})')
        valores[nombre.strip()] = vectores[vector]
    return valores


def _cargar_modulo(ruta):
    """Importa un archivo .py suelto por su ruta, con un nombre propio que no choca con otros módulos."""
    spec = importlib.util.spec_from_file_location(f'suelto_{ruta.parent.name}_{ruta.stem}', ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def comprobar_python(ruta, esperado, rel=1e-9, exacto=True):
    """resolver() del archivo da los valores esperados, y main() los imprime («nombre = valor unidad»).

    exacto: resolver() devuelve exactamente las claves esperadas (los problemas); si no, puede devolver más.
    """
    ruta = pathlib.Path(ruta)
    resultado = _cargar_modulo(ruta).resolver()
    if exacto:
        assert set(resultado) == set(esperado), f'{ruta.name}: claves distintas de las de la solución'
    comparar(resultado, esperado, rel, ruta.name)
    salida = io.TextIOWrapper(io.BytesIO(), encoding='utf-8')  # main() puede llamar a sys.stdout.reconfigure
    with contextlib.redirect_stdout(salida):
        _cargar_modulo(ruta).main()
    salida.flush()
    texto = salida.buffer.getvalue().decode('utf-8')
    comparar(leer_salida(texto, esperado), esperado, max(rel, 1e-5), f'{ruta.name} (salida)')


def comprobar_octave(ruta, esperado, rel=1e-5):
    """La función del .m, llamada sin argumentos, imprime los valores esperados («nombre = valor unidad»)."""
    ruta = pathlib.Path(ruta)
    texto = salida_octave(ruta)
    comparar(leer_salida(texto, esperado), esperado, rel, ruta.name)


def comprobar_spice(ruta, esperado, rel=1e-6):
    """Cada `* respuesta:` de la netlist coincide con la clave esperada del mismo nombre (pasada a SI)."""
    ruta = pathlib.Path(ruta)
    por_nombre = {separar_clave(clave)[0]: clave for clave in esperado}
    for nombre, valor in respuestas_spice(ruta).items():
        assert nombre in por_nombre, f'{ruta.name}: «{nombre}» no es una de las respuestas: {list(por_nombre)}'
        clave = por_nombre[nombre]
        si = esperado[clave] * factor_si(separar_clave(clave)[1])
        assert valor == pytest.approx(si, rel=rel, abs=1e-12), (ruta.name, clave)


@pytest.fixture
def spice():
    """Fixture: la función correr_spice(netlist)."""
    return correr_spice


@pytest.fixture
def octave_tests():
    """Fixture: la función correr_octave_tests(archivo.m), que corre en el lote Octave de su carpeta."""
    return correr_octave_tests


@pytest.fixture
def cajas():
    """Fixture: las comprobaciones de los archivos sueltos (.py, .m, .cir) de las cajas de código."""
    return types.SimpleNamespace(
        python=comprobar_python,
        octave=comprobar_octave,
        spice=comprobar_spice,
        respuestas_spice=respuestas_spice,
        salida_octave=salida_octave,
    )
