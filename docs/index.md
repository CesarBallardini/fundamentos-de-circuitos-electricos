# Fundamentos de circuitos eléctricos

Este sitio ayuda a estudiar circuitos eléctricos con el libro de Alexander y Sadiku, *Fundamentos de circuitos
eléctricos*, 3.ª edición en español. Acompaña la lectura de cada capítulo con un resumen, diapositivas para repasar,
la solución de los problemas y ejemplos que se pueden simular. Cubre los capítulos 1 a 19 y los apéndices A y B, y
sirve de preparación para el curso *Power Grid Topology Optimization*.

## Qué hay en este sitio

| Sección | Para qué sirve |
|:--|:--|
| **[Apuntes](apuntes/cap01-conceptos-basicos.md)** | Un resumen de cada capítulo y apéndice para leer junto al libro: las ideas, las fórmulas y las figuras. Incluye todos los ejemplos del libro, con su resultado, su página y el dibujo de cada circuito, y ejemplos propios, la mitad de ellos aplicados a redes de potencia. Cada ejemplo del libro tiene una caja «Código del ejemplo» con su solución en Python y Octave, y en SPICE cuando tiene un circuito. En los capítulos 1 a 14, cada ejemplo del libro va seguido de su problema de práctica, desarrollado paso a paso y con su propia caja de código, y los ejemplos propios también tienen la suya. |
| **[Diapositivas](https://cesarballardini.github.io/fundamentos-de-circuitos-electricos/diapositivas/)** | Un mazo por capítulo para repasar o exponer, en el teléfono, la tableta o la portátil, con notas del presentador (tecla <kbd>S</kbd>). Cada ejemplo del libro tiene su diapositiva, y al final del mazo de cada capítulo, en «Para practicar», están las figuras de los problemas, cada una enlazada a su respuesta. |
| **[Respuestas](respuestas/cap01-conceptos-basicos.md)** | La respuesta de todos los problemas de fin de capítulo, pares e impares, con el método que la da y la figura del libro cuando el problema tiene una. Cada problema tiene una caja «Código del problema» con su solución en Python y Octave, y en SPICE cuando tiene un circuito; las pruebas comparan esos programas con la respuesta publicada. Los problemas desarrollados tienen además una caja «Desarrollo del problema», con el planteo, las ecuaciones, la solución y su verificación. Las respuestas impresas en el apéndice G que no coinciden con las de este sitio están reunidas en las [erratas del apéndice G](respuestas/erratas-del-apendice-g.md). |
| **[Ejercicios resueltos](exercises/sadiku-cap01.md)** | Ejemplos de los capítulos 1, 2, 3 y 10 resueltos en SPICE, Python y Octave; los circuitos se simulan en la misma página. |

El código de las cajas se ejecuta en el navegador, sin instalación: los circuitos SPICE se simulan con ngspice, y los
programas de Python y Octave tienen los botones «Ejecutar» y «Editar». La primera vez se descargan unos 6 MB para
Python y unos 75 MB para Octave. El [Simulador SPICE](simulador.md) muestra cómo editar y simular un circuito.

En una pantalla ancha, dos botones del encabezado ocultan el índice del curso (a la izquierda) y el índice de la
página (a la derecha), para que el texto ocupe todo el ancho; la elección se mantiene al pasar a otra página.

## Convenciones

- Las páginas del libro se citan con su número impreso; las de los apéndices, como las imprime el libro (A-1, A-9).
- Cada errata del libro que se encontró está señalada en un recuadro, con el valor correcto y el motivo.
- Los valores inventados para un ejemplo original llevan la marca «datos supuestos»: no corresponden a ninguna red
  real.
- En las respuestas, los fasores son valores pico hasta el capítulo 10 y las secciones 11.2 y 11.3, y eficaces
  desde la sección 11.4, como en el libro.
- Cuando el enunciado de un problema es ambiguo o parece errado, la respuesta indica la lectura adoptada; las
  [erratas probables de los enunciados](respuestas/erratas-de-enunciados.md) están reunidas en una página. Si el
  enunciado admite dos lecturas, la respuesta da las dos, y la principal sigue al libro.
