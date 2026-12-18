"""Junta capturas de diapositivas en hojas de contacto, para revisarlas de a muchas.

Uso: python -m coursetools.hoja_de_contacto <carpeta> <patrón> <columnas> <filas> <ancho de celda> <prefijo de salida>
Ejemplo: python -m coursetools.hoja_de_contacto capturas 'cap06-*-tableta-*.png' 4 3 400 hojas/cap06-tableta
escribe hojas/cap06-tableta-01.png, -02.png, … con 12 capturas cada una, rotuladas con su número.
"""

import glob
import pathlib
import sys

from PIL import Image, ImageDraw


def main(carpeta: str, patron: str, columnas: str, filas: str, ancho: str, salida: str) -> None:
    """Escribe una hoja por cada columnas × filas capturas, en el orden de sus nombres."""
    n_columnas, n_filas, ancho_px = int(columnas), int(filas), int(ancho)
    archivos = sorted(glob.glob(f'{carpeta}/{patron}'))
    por_hoja = n_columnas * n_filas
    pathlib.Path(salida).parent.mkdir(parents=True, exist_ok=True)
    for inicio in range(0, len(archivos), por_hoja):
        grupo = archivos[inicio : inicio + por_hoja]
        imagenes = []
        for archivo in grupo:
            with Image.open(archivo) as imagen:
                alto = int(imagen.height * ancho_px / imagen.width)
                imagenes.append(imagen.convert('RGB').resize((ancho_px, alto)))
        alto = max(imagen.height for imagen in imagenes)
        hoja = Image.new('RGB', (n_columnas * (ancho_px + 10), n_filas * (alto + 30)), 'gray')
        dibujo = ImageDraw.Draw(hoja)
        for k, (imagen, archivo) in enumerate(zip(imagenes, grupo, strict=True)):
            x, y = (k % n_columnas) * (ancho_px + 10), (k // n_columnas) * (alto + 30)
            hoja.paste(imagen, (x, y + 25))
            dibujo.text((x + 4, y + 5), archivo.rsplit('-', 1)[-1], fill='yellow')
        nombre = f'{salida}-{inicio // por_hoja + 1:02d}.png'
        hoja.save(nombre)
        print(nombre)


if __name__ == '__main__':
    main(*sys.argv[1:])
