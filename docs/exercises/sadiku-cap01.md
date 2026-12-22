# Capítulo 1: Conceptos básicos

Ejemplos y problemas de práctica de Alexander y Sadiku, *Fundamentos de circuitos eléctricos*, 3.ª ed., resueltos
en tres entornos que deben coincidir: **SPICE** (ngspice, en esta misma página), **Python** (NumPy/SciPy) y
**GNU Octave**, con el mismo formato que los del [capítulo 3](sadiku-cap03.md).

## Los ejercicios del capítulo

Los [apuntes del capítulo 1](../apuntes/cap01-conceptos-basicos.md) desarrollan paso a paso los diez ejemplos del
libro y sus diez problemas de práctica: planteo, ecuaciones, solución, comprobación contra la respuesta del libro y
el código en Python y Octave que hace las cuentas. La mayoría son cálculos con una sola fórmula (la carga que pasa a
partir de una corriente, la corriente como derivada de la carga, la energía que consume un aparato o su costo en la
factura), sin un circuito que simular. Esta página resuelve además, con SPICE y como sistema matricial, los tres que
son circuitos con varios elementos, donde se comprueba la idea central del capítulo: **la potencia se conserva**.

| Ejercicio | Sección | Qué se calcula | En esta página |
|---|---|---|---|
| [Ejemplo 1.1][ap#e11] | 1.3 | La carga de 4600 electrones | |
| [Problema de práctica 1.1][ap#p11] | 1.3 | La carga de dos millones de protones | |
| [Ejemplo 1.2][ap#e12] | 1.3 | La corriente a partir de la carga | |
| [Problema de práctica 1.2][ap#p12] | 1.3 | La corriente de una carga exponencial | |
| [Ejemplo 1.3][ap#e13] | 1.3 | La carga a partir de la corriente | |
| [Problema de práctica 1.3][ap#p13] | 1.3 | La carga de una corriente por tramos | |
| [Ejemplo 1.4][ap#e14] | 1.4 | La tensión de una lámpara | |
| [Problema de práctica 1.4][ap#p14] | 1.4 | La tensión a partir de la energía | |
| [Ejemplo 1.5][ap#e15] | 1.5 | La potencia con dos leyes del elemento | |
| [Problema de práctica 1.5][ap#p15] | 1.5 | Otras dos leyes del elemento | |
| [Ejemplo 1.6][ap#e16] | 1.5 | La energía de una lámpara | |
| [Problema de práctica 1.6][ap#p16] | 1.5 | El tiempo en que una estufa consume 30 kJ | |
| [Ejemplo 1.7][ap#e17] | 1.6 | La potencia de cada elemento, con una fuente de corriente dependiente | [Ejemplo 1.7](#ejemplo-17-potencia-de-cada-elemento) |
| [Problema de práctica 1.7][ap#p17] | 1.6 | Lo mismo con una fuente de tensión dependiente | [Problema de práctica 1.7](#problema-de-practica-17) |
| [Ejemplo 1.8][ap#e18] | 1.7 | La tensión que acelera el haz de un tubo de imagen | |
| [Problema de práctica 1.8][ap#p18] | 1.7 | La potencia del haz | |
| [Ejemplo 1.9][ap#e19] | 1.7 | Una factura de 700 kWh | |
| [Problema de práctica 1.9][ap#p19] | 1.7 | El costo medio de un mes de 400 kWh | |
| [Ejemplo 1.10][ap#e110] | 1.8 | La corriente por un resistor, con el método de seis pasos | [Ejemplo 1.10](#ejemplo-110-corriente-por-un-resistor) |
| [Problema de práctica 1.10][ap#p110] | 1.8 | El método aplicado a un problema del capítulo | |

[ap#e11]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-11-del-libro-la-carga-de-4600-electrones
[ap#p11]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-11-la-carga-de-dos-millones-de-protones
[ap#e12]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-12-del-libro-de-la-carga-a-la-corriente
[ap#p12]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-12-de-una-carga-exponencial-a-la-corriente
[ap#e13]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-13-del-libro-de-la-corriente-a-la-carga
[ap#p13]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-13-la-carga-de-una-corriente-por-tramos
[ap#e14]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-14-del-libro-la-tension-de-una-lampara
[ap#p14]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-14-la-tension-a-partir-de-la-energia
[ap#e15]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-15-del-libro-la-misma-corriente-con-dos-leyes
[ap#p15]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-15-otras-dos-leyes-del-elemento
[ap#e16]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-16-del-libro-la-energia-de-una-lampara
[ap#p16]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-16-el-tiempo-que-tarda-una-estufa-en-consumir-30-kj
[ap#e17]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-17-del-libro-balance-de-potencia-con-una-fuente-controlada
[ap#p17]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-17-balance-con-una-fuente-de-tension-controlada
[ap#e18]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-18-del-libro-la-tension-que-acelera-el-haz
[ap#p18]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-18-la-potencia-del-haz-de-un-tubo-de-imagen
[ap#e19]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-19-del-libro-una-factura-de-700-kwh
[ap#p19]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-19-el-costo-medio-de-un-mes-de-400-kwh
[ap#e110]: ../apuntes/cap01-conceptos-basicos.md#ejemplo-110-del-libro-el-metodo-aplicado
[ap#p110]: ../apuntes/cap01-conceptos-basicos.md#problema-de-practica-110-el-metodo-aplicado-a-un-problema-del-capitulo

## Convención pasiva y conservación de la potencia

Un elemento **absorbe** la potencia $p = v\,i$ cuando la corriente $i$ entra por el terminal marcado $+$ de su
tensión $v$ (convención pasiva de signos). Si la corriente sale por el $+$, el producto es negativo: el elemento
**entrega** potencia. En todo circuito la suma de las potencias absorbidas por todos los elementos es cero:

$$
\sum_k p_k = 0 .
$$

Cada programa en Python y Octave calcula la potencia de cada elemento con esta convención, y las pruebas exigen que
la suma sea cero (con una tolerancia de $10^{-9}$ W).

### Cómo se resuelve cada circuito

El libro razona con las leyes de Kirchhoff y la de Ohm. Aquí esas mismas leyes se escriben como un sistema lineal
$\mathbf{A}\,\mathbf{x} = \mathbf{b}$, con dos planteos que se estudian en el capítulo 3:

- **Análisis nodal modificado (MNA):** una fila de LCK por nodo (corrientes que salen = corrientes que inyectan las
  fuentes) y una fila por cada fuente de tensión, cuya corriente es una incógnita más. Es lo que usa SPICE, así que
  la corriente `v1#branch` de ngspice es la incógnita $i_V$ de los programas: entra a la fuente por su terminal $+$.
- **Análisis de lazo** (también llamado análisis de mallas): una fila de LTK por lazo, con las corrientes de lazo
  como incógnitas.

Una fuente dependiente se trata como una fuente más, y su variable de control se agrega como incógnita con su propia
fila. En SPICE, una fuente de 0 V en serie mide la corriente de control.

!!! note "Elementos dados sólo por su tensión y su corriente"
    En el ejemplo 1.7 y en su problema de práctica, algunos elementos son cajas de las que sólo se conocen $v$ e $i$.
    Para simularlos se debe elegir un modelo que reproduzca ese punto de trabajo y deje el sistema con solución
    única. Un elemento que absorbe potencia puede ser un resistor $R = v/i$; uno que la entrega debe ser una
    fuente. Cada ejercicio explica su elección.

!!! tip "Cómo usar esta página"
    En la pestaña **SPICE (Interactivo)** se puede editar el netlist y pulsar **Simular**. Al elegir una pestaña,
    todos los ejercicios de la página cambian a la misma. Los programas de Python y Octave se pueden descargar desde
    las carpetas de fuentes de los [ejemplos](../apuntes/src/cap01/ejemplo_1_7.py) (que comparten con los apuntes) y
    del [problema de práctica](src/cap01/practica_1_7.py). Cada programa de un ejemplo imprime sus resultados y la
    suma de las potencias absorbidas; en Octave es una función sin argumentos (`ejemplo_1_7`). En el problema de
    práctica, `r = practica_1_7();` devuelve además una estructura con la matriz, la solución y las potencias.

## Ejemplo 1.7: potencia de cada elemento

**Referencia:** capítulo 1, sección 1.6 *Elementos de circuitos*, ejemplo 1.7, figura 1.15.
**Enunciado:** calcular la potencia que entrega o absorbe cada uno de los cuatro elementos. La fuente dependiente
de la derecha entrega $0.2I$, con $I = 5\,\text{A}$ la corriente del elemento 2.

![Circuito del ejemplo 1.7: fuente de 20 V, elemento 2 con 12 V y 5 A, elemento 3 con 8 V y 6 A y fuente de corriente dependiente 0.2I.](../libro/img/cap01/fig-1-15.png)

En la figura del PDF faltan dos rótulos: el elemento 2 aparece como "2" (es $p_2$) y la fuente dependiente como
"0.2" (es $0.2I$, como dice el texto del ejemplo).

**Planteo.** Los elementos 2 y 3 absorben potencia, así que se modelan con resistores: $R_2 = 12/5 = 2.4\,\Omega$
y $R_3 = 8/6 = 4/3\,\Omega$. Nodos $a$ (terminal $+$ de la fuente de 20 V) y $b$; incógnitas $v_a$, $v_b$, la
corriente de control $I$ (de $a$ a $b$ por $R_2$) e $i_V$. La fuente dependiente inyecta $0.2I$ en el nodo $b$,
por eso la fila del nodo $b$ lleva $-1 - 0.2$ en la columna de $I$:

$$
\begin{bmatrix}
0 & 0 & 1 & 1 \\
0 & \tfrac34 & -1.2 & 0 \\
1 & -1 & -2.4 & 0 \\
1 & 0 & 0 & 0
\end{bmatrix}
\begin{bmatrix} v_a \\ v_b \\ I \\ i_V \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 0 \\ 20 \end{bmatrix}
$$

Las filas son la LCK en $a$, la LCK en $b$, la ley de Ohm de $R_2$ y la ecuación de la fuente.
**Resultado:** $I = 5\,\text{A}$, $v_b = 8\,\text{V}$, $i_V = -5\,\text{A}$, y las potencias
$p_1 = -100\,\text{W}$, $p_2 = 60\,\text{W}$, $p_3 = 48\,\text{W}$ y $p_4 = -8\,\text{W}$ (como en el libro). Las
dos fuentes entregan 108 W y los dos elementos pasivos absorben lo mismo.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap01/ejemplo_1_7.cir"
    ```

=== "Python"

    ```python title="ejemplo_1_7.py"
    --8<-- "src/course/apuntes/cap01/ejemplo_1_7.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_1_7.m"
    --8<-- "src/course/apuntes/cap01/ejemplo_1_7.m"
    ```

## Problema de práctica 1.7

**Referencia:** capítulo 1, sección 1.6, problema de práctica 1.7, figura 1.16.
**Enunciado:** calcular la potencia que absorbe o entrega cada componente. La fuente dependiente vale $0.6I$, con
$I = 5\,\text{A}$ la corriente del elemento 4.

![Circuito del problema de práctica 1.7: elemento 1 con 5 V, fuente de 2 V, fuente de tensión dependiente 0.6I y elemento 4 con 3 V.](../libro/img/cap01/fig-1-16.png)

**Planteo.** El elemento 1 entrega 8 A por su terminal $+$, así que se modela con una fuente de corriente de 8 A; el
elemento 4 se modela con una fuente de corriente de 5 A hacia abajo. Nodos $l$ (arriba a la izquierda) y $m$ (arriba
a la derecha de la fuente de 2 V); incógnitas $v_l$, $v_m$, $I$, la corriente $i_V$ de la fuente de 2 V y la
corriente $i_H$ de la fuente dependiente, las dos de $+$ a $-$ por dentro:

$$
\begin{bmatrix}
0 & 0 & 0 & 1 & 0 \\
0 & 0 & 1 & -1 & 1 \\
1 & -1 & 0 & 0 & 0 \\
0 & 1 & -0.6 & 0 & 0 \\
0 & 0 & 1 & 0 & 0
\end{bmatrix}
\begin{bmatrix} v_l \\ v_m \\ I \\ i_V \\ i_H \end{bmatrix}
=
\begin{bmatrix} 8 \\ 0 \\ 2 \\ 0 \\ 5 \end{bmatrix}
$$

**Resultado:** $v_l = 5\,\text{V}$, $v_m = 3\,\text{V}$, $i_H = 3\,\text{A}$, y $p_1 = -40\,\text{W}$,
$p_2 = 16\,\text{W}$, $p_3 = 9\,\text{W}$, $p_4 = 15\,\text{W}$ (como en el libro).

!!! note "Por qué el elemento 4 no es un resistor"
    Un resistor de $3/5 = 0.6\,\Omega$ reproduce los 3 V y los 5 A del elemento 4, pero en paralelo con la fuente
    $0.6I$ impone la misma ecuación, $v_m = 0.6\,I$, dos veces. Falta entonces una ecuación independiente y la matriz
    es singular: el circuito no fija ni $v_m$ ni la corriente de la fuente dependiente. Con una fuente de corriente
    de 5 A el sistema tiene solución única.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap01/practica_1_7.cir"
    ```

=== "Python"

    ```python title="practica_1_7.py"
    --8<-- "src/course/exercises/cap01/practica_1_7.py"
    ```

=== "Octave"

    ```matlab title="practica_1_7.m"
    --8<-- "src/course/exercises/cap01/practica_1_7.m"
    ```

## Ejemplo 1.10: corriente por un resistor

**Referencia:** capítulo 1, sección 1.8 *Solución de problemas*, ejemplo 1.10, figuras 1.19 y 1.20.
**Enunciado:** hallar la corriente por el resistor de 8 Ω. La figura 1.19 no indica la polaridad de la fuente de
3 V; el libro la fija con el $+$ abajo (figura 1.20).

![Circuito del ejemplo 1.10: fuente de 5 V, resistores de 2, 8 y 4 ohm y fuente de 3 V con su + abajo.](../libro/img/cap01/fig-1-20.png)

**Planteo.** El libro usa el análisis nodal con una sola incógnita, la tensión $v_1$ del nodo central:
$\frac{v_1 - 5}{2} + \frac{v_1}{8} + \frac{v_1 + 3}{4} = 0$. Aquí se resuelve por análisis de lazo, la alternativa
que el libro menciona: $i_A$ en el lazo izquierdo e $i_B$ en el derecho, los dos en sentido horario.

$$
\begin{bmatrix} 2 + 8 & -8 \\ -8 & 8 + 4 \end{bmatrix}
\begin{bmatrix} i_A \\ i_B \end{bmatrix}
=
\begin{bmatrix} 5 \\ 3 \end{bmatrix}
$$

**Resultado:** $i_A = 1.5\,\text{A}$, $i_B = 1.25\,\text{A}$, así que por el resistor de 8 Ω baja
$i_A - i_B = 0.25\,\text{A}$ y $v_1 = 2\,\text{V}$ (como en el libro). Las corrientes de la verificación del libro
son $i_1 = -i_A = -1.5\,\text{A}$ e $i_3 = i_B = 1.25\,\text{A}$. Las dos fuentes entregan 7.5 W y 3.75 W; los
resistores absorben 4.5 W, 0.5 W y 6.25 W. El mismo circuito reaparece en el problema de práctica 2.8.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap01/ejemplo_1_10.cir"
    ```

=== "Python"

    ```python title="ejemplo_1_10.py"
    --8<-- "src/course/apuntes/cap01/ejemplo_1_10.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_1_10.m"
    --8<-- "src/course/apuntes/cap01/ejemplo_1_10.m"
    ```
