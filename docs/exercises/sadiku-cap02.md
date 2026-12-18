# Capítulo 2: Leyes básicas

Ejemplos y problemas de práctica de Alexander y Sadiku, *Fundamentos de circuitos eléctricos*, 3.ª ed., resueltos
en tres entornos que deben coincidir: **SPICE** (ngspice, en esta misma página), **Python** (NumPy/SciPy) y
**GNU Octave**. Cada solución plantea un sistema matricial con las leyes de Kirchhoff y la de Ohm, y verifica la
conservación de la potencia: la suma de las potencias absorbidas por todos los elementos, con la convención pasiva
de signos, es cero.

| Ejercicio | Sección | Tema |
|---|---|---|
| Ejemplo 2.6 | 2.4 | LTK en un lazo con una fuente de tensión dependiente |
| Problema de práctica 2.6 | 2.4 | Lo mismo, con otra variable de control |
| Ejemplo 2.7 | 2.4 | LCK en un nodo con una fuente de corriente dependiente |
| Ejemplo 2.8 | 2.4 | Ley de Ohm y leyes de Kirchhoff en un circuito de dos lazos |
| Ejemplo 2.12 | 2.6 | Serie y paralelo, divisor de tensión y divisor de corriente |
| Ejemplo 2.13 | 2.6 | Divisor de corriente y balance de potencia |
| Ejemplo 2.15 | 2.7 | Transformación estrella-delta |
| Problema de práctica 2.15 | 2.7 | Transformación delta-estrella en una red puente |

## Las leyes de Kirchhoff como sistema lineal

El libro resuelve estos circuitos escribiendo a mano la ley de tensiones de Kirchhoff (LTK) en los lazos, la de
corrientes (LCK) en los nodos y la ley de Ohm en cada resistor. Los programas escriben esas mismas ecuaciones como un
sistema $\mathbf{A}\,\mathbf{x} = \mathbf{b}$ y lo resuelven con `scipy.linalg.solve` o con `A \ b` en Octave. Hay
dos formas ordenadas de elegir las incógnitas, que el capítulo 3 desarrolla:

- **Lazos** (análisis de lazo, también llamado análisis de mallas): una corriente de lazo por lazo y una fila de LTK
  por lazo. Conviene en los circuitos de un solo lazo o de pocos lazos (ejemplos 2.6 y 2.8).
- **Nodos (análisis nodal modificado, MNA):** una tensión por nodo y una fila de LCK por nodo; cada fuente de tensión
  agrega su corriente como incógnita y una fila con su ecuación. Es el sistema que forma SPICE, así que la corriente
  `v1#branch` de ngspice es la incógnita $i_V$ de los programas: la que entra a la fuente por su terminal $+$. Una
  fuente que entrega potencia tiene $i_V < 0$.

**Fuentes dependientes.** La variable de la que depende la fuente ($v_o$, $v_x$, $i_o$) se agrega como una incógnita
más, con una fila que la define (casi siempre la ley de Ohm de un resistor). La fuente dependiente pone su ganancia
fuera de la diagonal, y la matriz deja de ser simétrica. En SPICE, una fuente controlada por corriente necesita una
fuente de 0 V en serie que mida esa corriente.

**Reducciones.** En las secciones 2.5 a 2.7 el libro simplifica el circuito antes de resolverlo: resistores en serie
($R_1 + R_2$) y en paralelo ($R_1 R_2 / (R_1 + R_2)$), divisores de tensión y de corriente y transformaciones
estrella-delta. Los programas de esos ejercicios resuelven el circuito **original** con el sistema completo, calculan
aparte la reducción del libro y las pruebas exigen que las dos den el mismo resultado.

Con la notación del libro (sección 2.7): la estrella tiene ramas $R_1$, $R_2$ y $R_3$, y la delta equivalente,
lados $R_a$, $R_b$ y $R_c$, donde $R_a$ es el lado opuesto a la rama $R_1$ (y lo mismo con 2 y $b$, 3 y $c$):

$$
R_1 = \frac{R_b R_c}{R_a + R_b + R_c},
\qquad
R_a = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_1} ,
$$

y las demás se obtienen rotando los índices: una rama de la estrella es el producto de los dos lados de la delta que
llegan a su nodo sobre la suma de los tres, y un lado de la delta es la suma de los productos de las ramas dividida
por la rama opuesta. Los programas nombran cada rama o lado por sus nodos, que en cada circuito es lo más claro.

!!! tip "Cómo usar esta página"
    En la pestaña **SPICE (Interactivo)** se puede editar el netlist y pulsar **Simular**. Al elegir una pestaña,
    todos los ejercicios de la página cambian a la misma. Los programas de Python y Octave se pueden descargar desde
    las carpetas de fuentes de los [ejemplos](../apuntes/src/cap02/ejemplo_2_6.py) (que comparten con los apuntes) y de
    los [problemas de práctica](src/cap02/practica_2_6.py). Cada programa de un ejemplo imprime sus resultados, la
    suma de las potencias absorbidas y, si el libro reduce el circuito, el resultado de la reducción; en Octave es una
    función sin argumentos (`ejemplo_2_6`). En los problemas de práctica, `r = practica_2_6();` devuelve además una
    estructura con la matriz, la solución y las potencias.

## Ejemplo 2.6: LTK con una fuente dependiente

**Referencia:** capítulo 2, sección 2.4 *Leyes de Kirchhoff*, ejemplo 2.6, figura 2.23.
**Enunciado:** hallar $v_o$ e $i$ en un lazo con fuentes de 12 V y 4 V, resistores de 4 Ω y 6 Ω y una fuente de
tensión controlada por tensión que vale $2v_o$, con $v_o$ la tensión del resistor de 6 Ω.

![Circuito del ejemplo 2.6: fuente de 12 V, resistor de 4 ohm, fuente dependiente 2vo, fuente de 4 V y resistor de 6 ohm, con la corriente de lazo i.](../libro/img/cap02/fig-2-23.png)

**Planteo.** Incógnitas $i$ (horaria) y $v_o$. La primera fila es la LTK del lazo,
$-12 + 4i + 2v_o - 4 + 6i = 0$; la segunda, la ley de Ohm del resistor de 6 Ω con el signo de la figura,
$v_o = -6i$:

$$
\begin{bmatrix} 4 + 6 & 2 \\ 6 & 1 \end{bmatrix}
\begin{bmatrix} i \\ v_o \end{bmatrix}
=
\begin{bmatrix} 16 \\ 0 \end{bmatrix}
$$

**Resultado:** $i = -8\,\text{A}$ y $v_o = 48\,\text{V}$ (como en el libro). Como $i$ es negativa, la corriente
circula en sentido antihorario y entra por el terminal $+$ de las dos fuentes independientes: con la convención
pasiva, las dos **absorben** potencia (96 W y 32 W). La única que entrega es la fuente dependiente, 768 W.
En SPICE la referencia está en el extremo derecho del resistor de 6 Ω, así que el nodo `o` tiene la tensión $v_o$.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap02/ejemplo_2_6.cir"
    ```

=== "Python"

    ```python title="ejemplo_2_6.py"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_6.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_2_6.m"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_6.m"
    ```

## Problema de práctica 2.6

**Referencia:** capítulo 2, sección 2.4, problema de práctica 2.6, figura 2.24.
**Enunciado:** hallar $v_x$ y $v_o$ en un lazo con una fuente de 35 V, resistores de 10 Ω y 5 Ω y una fuente
controlada que vale $2v_x$, con $v_x$ la tensión del resistor de 10 Ω.

![Circuito del problema de práctica 2.6: fuente de 35 V, resistor de 10 ohm con vx, fuente dependiente 2vx y resistor de 5 ohm con vo.](../libro/img/cap02/fig-2-24.png)

**Planteo.** Incógnitas $i$ (horaria) y la variable de control $v_x$. LTK: $-35 + 10i + 2v_x + 5i = 0$; ley de Ohm
del resistor de 10 Ω: $v_x = 10i$. Después, $v_o = -5i$:

$$
\begin{bmatrix} 10 + 5 & 2 \\ -10 & 1 \end{bmatrix}
\begin{bmatrix} i \\ v_x \end{bmatrix}
=
\begin{bmatrix} 35 \\ 0 \end{bmatrix}
$$

**Resultado:** $i = 1\,\text{A}$, $v_x = 10\,\text{V}$ y $v_o = -5\,\text{V}$ (como en el libro). Aquí la fuente
dependiente absorbe 20 W; la de 35 V entrega 35 W.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap02/practica_2_6.cir"
    ```

=== "Python"

    ```python title="practica_2_6.py"
    --8<-- "src/course/exercises/cap02/practica_2_6.py"
    ```

=== "Octave"

    ```matlab title="practica_2_6.m"
    --8<-- "src/course/exercises/cap02/practica_2_6.m"
    ```

## Ejemplo 2.7: LCK con una fuente dependiente

**Referencia:** capítulo 2, sección 2.4, ejemplo 2.7, figura 2.25.
**Enunciado:** hallar $i_o$ y $v_o$. Entre el nodo $a$ y la referencia están en paralelo una fuente de corriente
controlada que vale $0.5i_o$, el resistor de 4 Ω (por el que baja $i_o$) y una fuente de 3 A.

![Circuito del ejemplo 2.7: fuente de corriente dependiente 0.5io, resistor de 4 ohm y fuente de 3 A en paralelo.](../libro/img/cap02/fig-2-25.png)

**Planteo.** Incógnitas $v_o$ (la tensión del nodo $a$) e $i_o$. LCK en $a$: lo que sale por el resistor iguala lo
que inyectan las dos fuentes, $v_o/4 = 3 + 0.5i_o$; ley de Ohm: $i_o = v_o/4$:

$$
\begin{bmatrix} \tfrac14 & -\tfrac12 \\ \tfrac14 & -1 \end{bmatrix}
\begin{bmatrix} v_o \\ i_o \end{bmatrix}
=
\begin{bmatrix} 3 \\ 0 \end{bmatrix}
$$

**Resultado:** $i_o = 6\,\text{A}$ y $v_o = 24\,\text{V}$ (como en el libro). Cada fuente entrega 72 W y el
resistor absorbe 144 W. En SPICE, `Vi` (0 V) mide $i_o$ y la fuente `F1` la copia con ganancia 0.5.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap02/ejemplo_2_7.cir"
    ```

=== "Python"

    ```python title="ejemplo_2_7.py"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_7.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_2_7.m"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_7.m"
    ```

## Ejemplo 2.8: ley de Ohm y leyes de Kirchhoff

**Referencia:** capítulo 2, sección 2.4, ejemplo 2.8, figura 2.27.
**Enunciado:** hallar las corrientes y tensiones de un circuito con una fuente de 30 V, un resistor de 8 Ω en serie
y dos resistores de 3 Ω y 6 Ω en paralelo.

![Circuito del ejemplo 2.8: fuente de 30 V, resistor de 8 ohm y resistores de 3 y 6 ohm en paralelo, con los lazos 1 y 2.](../libro/img/cap02/fig-2-27.png)

**Planteo.** El libro combina la LCK en el nodo $a$ con la LTK en los dos lazos. Por lazos, con $i_A$ en el lazo 1
e $i_B$ en el lazo 2 (las dos horarias), $i_1 = i_A$, $i_2 = i_A - i_B$ e $i_3 = i_B$, y la LCK del nodo $a$ se
cumple automáticamente:

$$
\begin{bmatrix} 8 + 3 & -3 \\ -3 & 3 + 6 \end{bmatrix}
\begin{bmatrix} i_A \\ i_B \end{bmatrix}
=
\begin{bmatrix} 30 \\ 0 \end{bmatrix}
$$

**Resultado:** $i_1 = 3\,\text{A}$, $i_2 = 2\,\text{A}$, $i_3 = 1\,\text{A}$, $v_1 = 24\,\text{V}$ y
$v_2 = v_3 = 6\,\text{V}$. La fuente entrega 90 W; los resistores absorben 72 W, 12 W y 6 W.

!!! warning "Errata del libro"
    La edición en español imprime $v_2 = 6\,\text{A}$ y $v_3 = 6\,\text{A}$. Son tensiones:
    $v_2 = 3 \times 2 = 6\,\text{V}$ y $v_3 = 6 \times 1 = 6\,\text{V}$. El valor es correcto; la unidad no.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap02/ejemplo_2_8.cir"
    ```

=== "Python"

    ```python title="ejemplo_2_8.py"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_8.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_2_8.m"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_8.m"
    ```

## Ejemplo 2.12: serie, paralelo y divisores

**Referencia:** capítulo 2, sección 2.6 *Resistores en paralelo y división de corriente*, ejemplo 2.12, figura 2.42.
**Enunciado:** hallar $i_o$ y $v_o$ y la potencia del resistor de 3 Ω en un circuito con una fuente de 12 V, un
resistor de 4 Ω en serie y dos resistores de 6 Ω y 3 Ω en paralelo.

![Circuito del ejemplo 2.12: a) fuente de 12 V, resistor de 4 ohm y resistores de 6 y 3 ohm en paralelo; b) el circuito con el paralelo reducido a 2 ohm.](../libro/img/cap02/fig-2-42.png)

**Planteo.** MNA del circuito original, con los nodos $s$ (fuente) y $a$ (tensión $v_o$) e $i_V$:

$$
\begin{bmatrix}
\tfrac14 & -\tfrac14 & 1 \\
-\tfrac14 & \tfrac14 + \tfrac16 + \tfrac13 & 0 \\
1 & 0 & 0
\end{bmatrix}
\begin{bmatrix} v_s \\ v_a \\ i_V \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 12 \end{bmatrix}
$$

La reducción del libro da el mismo resultado: $6 \parallel 3 = 2\,\Omega$, el divisor de tensión
$v_o = \frac{2}{2 + 4}\,12 = 4\,\text{V}$ y, con $i = 12/(4 + 2) = 2\,\text{A}$, el divisor de corriente
$i_o = \frac{6}{6 + 3}\,i = \tfrac43\,\text{A}$.
**Resultado:** $v_o = 4\,\text{V}$, $i_o = 1.333\,\text{A}$ y $p_o = v_o i_o = 5.333\,\text{W}$ (como en el libro).
La fuente entrega 24 W.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap02/ejemplo_2_12.cir"
    ```

=== "Python"

    ```python title="ejemplo_2_12.py"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_12.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_2_12.m"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_12.m"
    ```

## Ejemplo 2.13: divisor de corriente y balance de potencia

**Referencia:** capítulo 2, sección 2.6, ejemplo 2.13, figura 2.44.
**Enunciado:** con una fuente de 30 mA que alimenta un resistor de 9 kΩ en paralelo con la rama serie de 6 kΩ y
12 kΩ, hallar $v_o$, la potencia que entrega la fuente y la que absorbe cada resistor.

![Circuito del ejemplo 2.13: a) fuente de 30 mA, resistor de 9 kilohm y rama serie de 6 y 12 kilohm; b) el circuito con la rama serie reducida a 18 kilohm.](../libro/img/cap02/fig-2-44.png)

**Planteo.** Análisis nodal con los nodos $t$ (arriba, tensión $v_o$) y $m$ (entre los resistores de 6 kΩ y
12 kΩ). Con las conductancias en mS y las corrientes en mA, las tensiones resultan en volts (los programas usan las
unidades del SI):

$$
\begin{bmatrix}
\tfrac19 + \tfrac16 & -\tfrac16 \\
-\tfrac16 & \tfrac16 + \tfrac1{12}
\end{bmatrix}
\begin{bmatrix} v_t \\ v_m \end{bmatrix}
=
\begin{bmatrix} 30 \\ 0 \end{bmatrix}
$$

El libro suma $6 + 12 = 18\,\text{k}\Omega$ y divide la corriente: $i_1 = \frac{18}{9 + 18}\,30 = 20\,\text{mA}$ por
el resistor de 9 kΩ e $i_2 = 10\,\text{mA}$ por la rama serie.
**Resultado:** $v_o = 180\,\text{V}$; la fuente entrega 5.4 W y los resistores de 12 kΩ, 6 kΩ y 9 kΩ absorben 1.2 W,
0.6 W y 3.6 W (como en el libro). Es la misma comprobación de balance que hacen las pruebas de todos los ejercicios.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap02/ejemplo_2_13.cir"
    ```

=== "Python"

    ```python title="ejemplo_2_13.py"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_13.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_2_13.m"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_13.m"
    ```

## Ejemplo 2.15: transformación estrella-delta

**Referencia:** capítulo 2, sección 2.7 *Transformaciones estrella-delta*, ejemplo 2.15, figuras 2.52 y 2.53.
**Enunciado:** hallar la resistencia equivalente $R_{ab}$ de una red de seis resistores que no se reduce sólo con
serie y paralelo, y con ella la corriente $i$ que entrega la fuente de 120 V.

![Circuito del ejemplo 2.15: fuente de 120 V entre a y b y red de resistores de 12.5, 10, 5, 15, 20 y 30 ohm con los nodos c y n.](../libro/img/cap02/fig-2-52.png)

**Planteo.** MNA de la red completa, con $b$ como referencia: incógnitas $v_a$, $v_c$, $v_n$ e $i_V$, y entonces
$i = -i_V$ y $R_{ab} = 120/i$:

$$
\begin{bmatrix}
\tfrac{1}{12.5} + \tfrac{1}{10} + \tfrac{1}{30} & -\tfrac{1}{12.5} & -\tfrac{1}{10} & 1 \\
-\tfrac{1}{12.5} & \tfrac{1}{12.5} + \tfrac15 + \tfrac{1}{15} & -\tfrac15 & 0 \\
-\tfrac{1}{10} & -\tfrac15 & \tfrac{1}{10} + \tfrac15 + \tfrac{1}{20} & 0 \\
1 & 0 & 0 & 0
\end{bmatrix}
\begin{bmatrix} v_a \\ v_c \\ v_n \\ i_V \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 0 \\ 120 \end{bmatrix}
$$

El libro convierte la estrella del nodo $n$ (10 Ω hacia $a$, 20 Ω hacia $b$, 5 Ω hacia $c$) en una delta. La suma de
productos es $350\,\Omega^2$, y los lados de la delta quedan $R'_{ab} = 350/5 = 70\,\Omega$,
$R'_{ca} = 350/20 = 17.5\,\Omega$ y $R'_{bc} = 350/10 = 35\,\Omega$. Cada lado queda en paralelo con un resistor de
la red:

$$
R_{ab} = \bigl[(12.5 \parallel 17.5) + (15 \parallel 35)\bigr] \parallel (30 \parallel 70)
= (7.292 + 10.5) \parallel 21 = 9.632\,\Omega .
$$

**Resultado:** $R_{ab} = 183/19 = 9.632\,\Omega$ e $i = 12.459\,\text{A}$. El libro da 12.458 A y, en la
comprobación con la transformación delta-estrella, 9.631 Ω y 12.46 A: las diferencias son de redondeo. La fuente
entrega 1495 W.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap02/ejemplo_2_15.cir"
    ```

=== "Python"

    ```python title="ejemplo_2_15.py"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_15.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_2_15.m"
    --8<-- "src/course/apuntes/cap02/ejemplo_2_15.m"
    ```

## Problema de práctica 2.15

**Referencia:** capítulo 2, sección 2.7, problema de práctica 2.15, figura 2.54.
**Enunciado:** hallar $R_{ab}$ e $i$ en una red puente alimentada por una fuente de 100 V a través de un resistor de
13 Ω.

![Circuito del problema de práctica 2.15: fuente de 100 V, resistor de 13 ohm y red puente de 24, 10, 20, 30 y 50 ohm.](../libro/img/cap02/fig-2-54.png)

**Planteo.** Nodos $a$ (fuente), $t$ (después del resistor de 13 Ω), $c$ (izquierda del puente) y $r$ (derecha),
con $b$ como referencia; incógnitas $v_a$, $v_t$, $v_c$, $v_r$ e $i_V$:

$$
\begin{bmatrix}
\tfrac{1}{13} & -\tfrac{1}{13} & 0 & 0 & 1 \\
-\tfrac{1}{13} & \tfrac{1}{13} + \tfrac{1}{24} + \tfrac{1}{10} & -\tfrac{1}{24} & -\tfrac{1}{10} & 0 \\
0 & -\tfrac{1}{24} & \tfrac{1}{24} + \tfrac{1}{20} + \tfrac{1}{30} & -\tfrac{1}{20} & 0 \\
0 & -\tfrac{1}{10} & -\tfrac{1}{20} & \tfrac{1}{10} + \tfrac{1}{20} + \tfrac{1}{50} & 0 \\
1 & 0 & 0 & 0 & 0
\end{bmatrix}
\begin{bmatrix} v_a \\ v_t \\ v_c \\ v_r \\ i_V \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 0 \\ 0 \\ 100 \end{bmatrix}
$$

Con la reducción: la delta $t$-$c$-$r$ (24, 10 y 20 Ω, suma 54 Ω) pasa a una estrella con una rama
hacia cada nodo: $240/54 = 4.444\,\Omega$ hacia $t$, $480/54 = 8.889\,\Omega$ hacia $c$ y $200/54 = 3.704\,\Omega$
hacia $r$, y

$$
R_{ab} = 13 + 4.444 + (8.889 + 30) \parallel (3.704 + 50) = 13 + 4.444 + 22.556 = 40\,\Omega .
$$

**Resultado:** $R_{ab} = 40\,\Omega$ e $i = 2.5\,\text{A}$ (como en el libro). La fuente entrega 250 W.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap02/practica_2_15.cir"
    ```

=== "Python"

    ```python title="practica_2_15.py"
    --8<-- "src/course/exercises/cap02/practica_2_15.py"
    ```

=== "Octave"

    ```matlab title="practica_2_15.m"
    --8<-- "src/course/exercises/cap02/practica_2_15.m"
    ```
