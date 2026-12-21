"""Letra de las gráficas y los esquemas propios en los mazos, en px del portátil (1366×768).

La regla (2026-12-18): todo texto de una imagen propia (grafica-*.png, esquema-*.png) que muestra un mazo mide al
menos 16 px en el portátil. medir_modulo corre coursetools.figures.<modulo> en una carpeta de borrador y anota, en
cada PNG que guarda, los ppp, el tamaño en puntos del texto más chico y el tamaño de la PNG. La caja de cada uso en
los mazos (ancho y alto en pantalla) está en CAJAS, medida con tools/medir_mazos.mjs (make letra-cajas, después de
make slides). letra_px cruza las dos cosas:

    px = pt · ppp / 72 · escala,  escala = min(ancho_caja / ancho_png, alto_caja / alto_png)

(max con object-fit: cover). Si la proporción de la PNG cambió más de 3 % respecto de la medida, la caja también
pudo cambiar y hay que volver a medir los mazos.

Uso (desde la raíz del repo; sin módulos, todos):
uv run --frozen --group graficas python -I -X utf8 -m coursetools.medir_letra [capNN ...]
"""

import contextlib
import io
import json
import re
import runpy
import sys
import tempfile
import warnings
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any, TypedDict

import matplotlib
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.text import Text
from PIL import Image

if TYPE_CHECKING:  # sólo para las anotaciones
    from collections.abc import Iterable

RAIZ = Path(__file__).resolve().parents[2]
CAJAS = RAIZ / 'tests' / 'coursetools' / 'data' / 'cajas_mazos.json'
MAZOS = RAIZ / 'slides'
FIGURAS = RAIZ / 'src' / 'coursetools' / 'figures'
PREFIJOS = ('grafica-', 'esquema-')
MINIMO_PX = 16.0
TOLERANCIA_PROPORCION = 0.03
# Una imagen propia en un mazo: img/<módulo>/<nombre>.png (el módulo de src/coursetools/figures que la dibuja).
REFERENCIA = re.compile(r'img/(\w+)/((?:grafica|esquema)-[\w-]+\.png)')


class Caja(TypedDict):
    """Un uso de una imagen propia en un mazo, como lo mide tools/medir_mazos.mjs a 1366×768."""

    mazo: str  # el HTML del mazo, «cap10-….html»
    diapositiva: int  # contando desde 1
    src: str  # «img/cap10/grafica-….png»
    w: float  # ancho y alto en pantalla, en px
    h: float
    nw: int  # ancho y alto de la PNG cuando se midió
    nh: int
    fit: str  # object-fit
    titulo: str


@dataclass(frozen=True)
class Medida:
    """Lo que hace falta de una PNG propia para pasar su letra a px de pantalla."""

    ppp: float
    min_pt: float
    texto: str  # el texto más chico, para el mensaje
    ancho_px: int
    alto_px: int


def modulos() -> list[str]:
    """Los módulos de src/coursetools/figures que dibujan imágenes (capNN, apX)."""
    return sorted(p.stem for p in FIGURAS.glob('*.py') if re.fullmatch(r'cap\d\d|ap[A-Z]', p.stem))


def cargar_cajas(ruta: Path = CAJAS) -> list[Caja]:
    """Las cajas medidas de cada uso de una imagen propia en los mazos."""
    cajas: list[Caja] = json.loads(ruta.read_text(encoding='utf-8'))
    return cajas


def modulo_de(caja: Caja) -> str:
    """El módulo que dibuja la imagen de la caja: la carpeta de img/."""
    return caja['src'].split('/')[1]


def letra_px(medida: Medida, caja: Caja) -> float:
    """El texto más chico de la imagen, en px de pantalla, sin redondear (15.96 no llega a 16)."""
    escalas = (caja['w'] / medida.ancho_px, caja['h'] / medida.alto_px)
    escala = max(escalas) if caja['fit'] == 'cover' else min(escalas)
    return medida.min_pt * medida.ppp / 72 * escala


def proporcion_cambiada(medida: Medida, caja: Caja) -> bool:
    """Si la PNG cambió de proporción desde que se midió la caja (y la caja pudo cambiar con ella)."""
    ahora = medida.ancho_px / medida.alto_px
    antes = caja['nw'] / caja['nh']
    return abs(ahora / antes - 1) > TOLERANCIA_PROPORCION


def referencias(carpeta: Path = MAZOS) -> Counter[tuple[str, str]]:
    """Cada imagen propia que citan los mazos .qmd, como (mazo HTML, img/<módulo>/<nombre>.png), con repeticiones."""
    usos: Counter[tuple[str, str]] = Counter()
    for qmd in sorted(carpeta.glob('*.qmd')):
        for m in REFERENCIA.finditer(qmd.read_text(encoding='utf-8')):
            usos[(f'{qmd.stem}.html', m.group(0))] += 1
    return usos


def referencias_medidas(cajas: Iterable[Caja]) -> Counter[tuple[str, str]]:
    """Lo mismo que referencias, según las cajas medidas."""
    return Counter((c['mazo'], c['src']) for c in cajas)


def medir_modulo(modulo: str, carpeta: Path, paquete: str = 'coursetools.figures') -> dict[str, Medida]:
    """Corre <paquete>.<modulo> como programa con carpeta de salida y mide cada imagen propia que guarda.

    Cada módulo corre aparte en producción y algunos cambian rcParams al importarse: aquí se ejecuta de nuevo con
    runpy dentro de un rc_context, para que no herede la configuración de otro.
    """
    matplotlib.use('Agg')
    medidas: dict[str, Medida] = {}
    original = Figure.savefig

    def medir(self: Figure, fname: Any, *args: Any, **kwargs: Any) -> None:
        original(self, fname, *args, **kwargs)
        ruta = Path(fname)
        if not ruta.name.startswith(PREFIJOS) or ruta.name in medidas:
            return
        textos = [
            (t.get_fontsize(), t.get_text())
            for t in self.findobj(Text)
            if isinstance(t, Text) and t.get_visible() and t.get_text().strip()
        ]
        if not textos:
            return
        min_pt, texto = min(textos)
        ppp = kwargs.get('dpi')
        with Image.open(ruta) as imagen:
            ancho_px, alto_px = imagen.size
        medidas[ruta.name] = Medida(
            ppp=float(ppp) if isinstance(ppp, int | float) else self.dpi,
            min_pt=float(min_pt),
            texto=texto,
            ancho_px=ancho_px,
            alto_px=alto_px,
        )

    argv = sys.argv
    Figure.savefig = medir
    try:
        sys.argv = [modulo, str(carpeta)]
        # Lo que imprime el módulo (picos, cruces) no interesa aquí. apA importa cap10, y runpy avisa al correr un
        # módulo que ya está importado: se vuelve a ejecutar igual, que es lo que se busca.
        with matplotlib.rc_context(), contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
            warnings.filterwarnings('ignore', r'.*found in sys\.modules after import of package', RuntimeWarning)
            runpy.run_module(f'{paquete}.{modulo}', run_name='__main__')
    finally:
        Figure.savefig = original
        sys.argv = argv
        plt.close('all')
    return medidas


@dataclass(frozen=True)
class Uso:
    """El resultado de un uso de una imagen en un mazo."""

    caja: Caja
    medida: Medida | None  # None: el módulo ya no la dibuja
    px: float | None

    @property
    def problema(self) -> str:
        """Por qué el uso no cumple la regla; vacío si la cumple."""
        if self.medida is None or self.px is None:
            return 'el módulo no la dibuja'
        if proporcion_cambiada(self.medida, self.caja):
            return (
                f'la PNG pasó de {self.caja["nw"]}×{self.caja["nh"]} a {self.medida.ancho_px}×{self.medida.alto_px}: '
                'volver a medir los mazos (make slides letra-cajas)'
            )
        if self.px < MINIMO_PX:
            return f'{self.px:.2f} px, «{self.medida.texto}» a {self.medida.min_pt:g} pt'
        return ''

    def __str__(self) -> str:
        """Una línea legible: estado, imagen, mazo y diapositiva, px."""
        marca = 'BAJO' if self.problema else 'OK  '
        px = f'{self.px:6.2f} px' if self.px is not None else '     — px'
        lugar = f'{self.caja["mazo"].split("-")[0]} d{self.caja["diapositiva"]}'
        texto = f'  {self.problema}' if self.problema else ''
        return f'{marca} {self.caja["src"]:<55} {lugar:<9} {px}{texto}'


def revisar_modulo(modulo: str, cajas: Iterable[Caja], carpeta: Path) -> list[Uso]:
    """Mide el módulo y evalúa cada uso de sus imágenes en los mazos."""
    medidas = medir_modulo(modulo, carpeta)
    usos: list[Uso] = []
    for caja in cajas:
        if modulo_de(caja) != modulo:
            continue
        medida = medidas.get(caja['src'].rsplit('/', 1)[1])
        usos.append(Uso(caja, medida, letra_px(medida, caja) if medida else None))
    return usos


def main(argv: list[str] | None = None) -> int:
    """Imprime la letra de cada uso de las imágenes de los módulos pedidos; 1 si alguno no cumple."""
    pedidos = argv if argv is not None else sys.argv[1:]
    cajas = cargar_cajas()
    errores = 0
    if referencias() != referencias_medidas(cajas):
        print('Los mazos citan imágenes propias que no están en', CAJAS.relative_to(RAIZ), '(o al revés):')
        print('  volver a medir (make slides letra-cajas).')
        errores += 1
    for modulo in pedidos or modulos():
        with tempfile.TemporaryDirectory() as tmp:
            for uso in revisar_modulo(modulo, cajas, Path(tmp)):
                print(uso)
                errores += bool(uso.problema)
    return 1 if errores else 0


if __name__ == '__main__':
    sys.exit(main())
