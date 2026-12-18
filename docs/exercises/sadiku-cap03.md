# Capítulo 3: Métodos de análisis

Ejemplos y problemas de práctica de Alexander y Sadiku, *Fundamentos de circuitos eléctricos*, 3.ª ed., resueltos
en tres entornos que deben coincidir: **SPICE** (ngspice, en esta misma página), **Python** (NumPy/SciPy) y
**GNU Octave**. Cada solución plantea el mismo sistema matricial y verifica la conservación de la potencia: la suma de
las potencias absorbidas por todos los elementos, con la convención pasiva de signos, es cero.

## Análisis nodal modificado (MNA)

El análisis nodal escribe la LCK en cada nodo que no es la referencia, $\mathbf{Y}\,\mathbf{v} = \mathbf{i}$: la
matriz de admitancias nodales $\mathbf{Y}$ (en cd, también llamada corriente continua, de conductancias
$\mathbf{G}$) multiplica las tensiones de nodo y el lado derecho reúne las corrientes de las fuentes de corriente. Una
fuente de tensión no tiene conductancia y su corriente no se conoce de antemano, así que el **análisis nodal
modificado** agrega como incógnita la corriente de cada fuente de tensión y una fila con su ecuación:

$$
\begin{bmatrix} \mathbf{G} & \mathbf{B} \\ \mathbf{C} & \mathbf{D} \end{bmatrix}
\begin{bmatrix} \mathbf{v} \\ \mathbf{i}_V \end{bmatrix}
=
\begin{bmatrix} \mathbf{i}_s \\ \mathbf{e} \end{bmatrix}
$$

Es la matriz que forma SPICE. Por eso las corrientes de las fuentes que reporta ngspice (`v1#branch`) son las
mismas incógnitas $i_V$ de los programas en Python y Octave: la corriente que entra a la fuente por su terminal $+$
y sale por el $-$. Una fuente que entrega potencia tiene $i_V < 0$.

En las filas de nodo, cada término es una corriente que **sale** del nodo; el lado derecho lleva las corrientes que
las fuentes de corriente **inyectan** en él. Una fuente dependiente agrega a la matriz coeficientes que no están en
la diagonal simétrica: por eso, a diferencia de $\mathbf{G}$ en un circuito pasivo, la matriz del ejemplo 3.11 no es
simétrica.

!!! tip "Cómo usar esta página"
    En la pestaña **SPICE (Interactivo)** se puede editar el netlist y pulsar **Simular**. Al elegir una pestaña,
    todos los ejercicios de la página cambian a la misma. Los programas de Python y Octave se pueden descargar desde
    las carpetas de fuentes de los [ejemplos](../apuntes/src/cap03/ejemplo_3_3.py) (que comparten con los apuntes) y de
    los [problemas de práctica](src/cap03/practica_3_3.py). Cada programa de un ejemplo imprime sus resultados y la
    suma de las potencias absorbidas; en Octave es una función sin argumentos (`ejemplo_3_3`). En los problemas de
    práctica, `r = practica_3_3();` devuelve además una estructura con la matriz, la solución y las potencias.

## Ejemplo 3.3: supernodo

**Referencia:** capítulo 3, sección 3.3 *Análisis nodal con fuentes de tensión*, ejemplo 3.3, figura 3.9.
**Enunciado:** hallar las tensiones de nodo $v_1$ y $v_2$ del circuito. La fuente de 2 V entre los nodos 1 y 2 forma
un supernodo.

![Circuito del ejemplo 3.3: fuentes de 2 A y 7 A, resistores de 2, 10 y 4 ohm y fuente de 2 V entre los nodos 1 y 2.](../libro/img/cap03/fig-3-09.png)

**Planteo.** Incógnitas $v_1$, $v_2$ e $i_V$ (corriente por la fuente de 2 V, de su $+$ en el nodo 2 a su $-$ en el
nodo 1):

$$
\begin{bmatrix}
\tfrac{1}{2} + \tfrac{1}{10} & -\tfrac{1}{10} & -1 \\
-\tfrac{1}{10} & \tfrac{1}{4} + \tfrac{1}{10} & 1 \\
-1 & 1 & 0
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ i_V \end{bmatrix}
=
\begin{bmatrix} 2 \\ -7 \\ 2 \end{bmatrix}
$$

Sumar las dos primeras filas elimina $i_V$ y da la LCK del supernodo, $2 = v_1/2 + v_2/4 + 7$; la tercera es
$v_2 - v_1 = 2$. **Resultado:** $v_1 = -7.333\,\text{V}$, $v_2 = -5.333\,\text{V}$ (como en el libro).

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap03/ejemplo_3_3.cir"
    ```

=== "Python"

    ```python title="ejemplo_3_3.py"
    --8<-- "src/course/apuntes/cap03/ejemplo_3_3.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_3_3.m"
    --8<-- "src/course/apuntes/cap03/ejemplo_3_3.m"
    ```

## Problema de práctica 3.3

**Referencia:** capítulo 3, sección 3.3, problema de práctica 3.3, figura 3.11.
**Enunciado:** hallar $v$ e $i$ en el circuito.

![Circuito del problema de práctica 3.3: fuente de 7 V, fuente de 3 V entre dos nodos y resistores de 4, 3, 2 y 6 ohm.](../libro/img/cap03/fig-3-11.png)

**Planteo.** Nodos $s$ (fuente de 7 V), $a$ (tensión $v$) y $b$; la fuente de 3 V va de $a$ ($-$) a $b$ ($+$) y
forma el supernodo $\{a, b\}$. Incógnitas $v_s$, $v_a$, $v_b$, $i_7$, $i_3$:

$$
\begin{bmatrix}
\tfrac14 & -\tfrac14 & 0 & 1 & 0 \\
-\tfrac14 & \tfrac14 + \tfrac13 & 0 & 0 & -1 \\
0 & 0 & \tfrac12 + \tfrac16 & 0 & 1 \\
1 & 0 & 0 & 0 & 0 \\
0 & -1 & 1 & 0 & 0
\end{bmatrix}
\begin{bmatrix} v_s \\ v_a \\ v_b \\ i_7 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 0 \\ 7 \\ 3 \end{bmatrix}
$$

**Resultado:** $v = v_a = -0.2\,\text{V}$, $i = v_b/2 = 1.4\,\text{A}$ (como en el libro). En SPICE, `Vi` (0 V) en
serie con el resistor de 2 Ω mide $i$.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap03/practica_3_3.cir"
    ```

=== "Python"

    ```python title="practica_3_3.py"
    --8<-- "src/course/exercises/cap03/practica_3_3.py"
    ```

=== "Octave"

    ```matlab title="practica_3_3.m"
    --8<-- "src/course/exercises/cap03/practica_3_3.m"
    ```

## Ejemplo 3.10: tensiones de nodo con PSpice

**Referencia:** capítulo 3, sección 3.8 *Análisis de circuitos con PSpice*, ejemplo 3.10, figuras 3.31 y 3.32.
**Enunciado:** usar PSpice para hallar las tensiones de nodo.

![Circuito del ejemplo 3.10: fuente de 120 V, resistores de 20, 30, 10 y 40 ohm y fuente de 3 A.](../libro/img/cap03/fig-3-31.png)

**Planteo.** Incógnitas $v_1$, $v_2$, $v_3$ e $i_V$ (la corriente `v1#branch` de SPICE):

$$
\begin{bmatrix}
\tfrac{1}{20} & -\tfrac{1}{20} & 0 & 1 \\
-\tfrac{1}{20} & \tfrac{1}{20} + \tfrac{1}{30} + \tfrac{1}{10} & -\tfrac{1}{10} & 0 \\
0 & -\tfrac{1}{10} & \tfrac{1}{10} + \tfrac{1}{40} & 0 \\
1 & 0 & 0 & 0
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \\ i_V \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 3 \\ 120 \end{bmatrix}
$$

**Resultado:** $V_1 = 120\,\text{V}$, $V_2 = 81.29\,\text{V}$, $V_3 = 89.032\,\text{V}$, como en la salida de PSpice
del libro. La fuente entrega $120 \times 1.9355 = 232.26\,\text{W}$ y la de corriente $267.10\,\text{W}$; los
resistores absorben la suma, $499.35\,\text{W}$.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap03/ejemplo_3_10.cir"
    ```

=== "Python"

    ```python title="ejemplo_3_10.py"
    --8<-- "src/course/apuntes/cap03/ejemplo_3_10.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_3_10.m"
    --8<-- "src/course/apuntes/cap03/ejemplo_3_10.m"
    ```

## Problema de práctica 3.10

**Referencia:** capítulo 3, sección 3.8, problema de práctica 3.10, figura 3.33.
**Enunciado:** usar PSpice para hallar las tensiones de nodo.

![Circuito del problema de práctica 3.10: fuente de 2 A entre los nodos 1 y 2, resistores de 30, 60, 50, 25 y 100 ohm y fuente de 200 V.](../libro/img/cap03/fig-3-33.png)

**Planteo.** Incógnitas $v_1$, $v_2$, $v_3$ e $i_V$. La fuente de 2 A extrae corriente del nodo 1 y la inyecta en el
nodo 2:

$$
\begin{bmatrix}
\tfrac{1}{30} + \tfrac{1}{60} & 0 & 0 & 0 \\
0 & \tfrac{1}{50} + \tfrac{1}{25} + \tfrac{1}{100} & -\tfrac{1}{100} & 0 \\
0 & -\tfrac{1}{100} & \tfrac{1}{100} & 1 \\
0 & 0 & 1 & 0
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \\ i_V \end{bmatrix}
=
\begin{bmatrix} -2 \\ 2 \\ 0 \\ 200 \end{bmatrix}
$$

**Resultado:** $V_1 = -40\,\text{V}$, $V_2 = 57.14\,\text{V}$, $V_3 = 200\,\text{V}$.

!!! warning "Errata del libro"
    La edición en español imprime $V_1 = 240\,\text{V}$. La primera fila es la LCK del nodo 1,
    $V_1/30 + V_1/60 + 2 = 0$, que da $V_1 = -40\,\text{V}$: el signo menos se imprimió como un 2. Los tres
    entornos coinciden en $-40\,\text{V}$; $V_2$ y $V_3$ coinciden con el libro.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap03/practica_3_10.cir"
    ```

=== "Python"

    ```python title="practica_3_10.py"
    --8<-- "src/course/exercises/cap03/practica_3_10.py"
    ```

=== "Octave"

    ```matlab title="practica_3_10.m"
    --8<-- "src/course/exercises/cap03/practica_3_10.m"
    ```

## Ejemplo 3.11: fuente de tensión controlada por tensión

**Referencia:** capítulo 3, sección 3.8, ejemplo 3.11, figuras 3.34 y 3.35.
**Enunciado:** determinar las corrientes $i_1$, $i_2$ e $i_3$. La fuente controlada vale $3v_o$, con $v_o$ la tensión
sobre el resistor de 4 Ω.

![Circuito del ejemplo 3.11: fuente de 24 V, fuente de tensión controlada 3 vo y resistores de 4, 2, 2, 1, 8 y 4 ohm.](../libro/img/cap03/fig-3-34.png)

**Planteo.** Nodos $s$ (fuente de 24 V), $a$, $x$ (entre el resistor de 2 Ω y el terminal $-$ de la fuente
controlada) y $b$ (donde están el terminal $+$ de la fuente controlada y los resistores de 8 Ω y 4 Ω, así que
$v_o = v_b$). La fuente controlada impone $v_b - v_x = 3v_o = 3v_b$, una fila que hace no simétrica la matriz:

$$
\begin{bmatrix}
\tfrac14 & -\tfrac14 & 0 & 0 & 1 & 0 \\
-\tfrac14 & \tfrac14 + \tfrac12 + 1 + \tfrac12 & -\tfrac12 & -1 & 0 & 0 \\
0 & -\tfrac12 & \tfrac12 & 0 & 0 & -1 \\
0 & -1 & 0 & 1 + \tfrac18 + \tfrac14 & 0 & 1 \\
1 & 0 & 0 & 0 & 0 & 0 \\
0 & 0 & -1 & 1 - 3 & 0 & 0
\end{bmatrix}
\begin{bmatrix} v_s \\ v_a \\ v_x \\ v_b \\ i_V \\ i_E \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 0 \\ 0 \\ 24 \\ 0 \end{bmatrix}
$$

**Resultado:** $i_1 = v_a/2 = 1.333\,\text{A}$, $i_2 = v_b/8 = 1.333\,\text{A}$, $i_3 = v_b/4 = 2.667\,\text{A}$ (como
en el libro). La fuente controlada entrega $384\,\text{W}$, tres veces lo que entrega la de 24 V ($128\,\text{W}$).
En SPICE, las fuentes de 0 V `Vi1`, `Vi2` y `Vi3` cumplen el papel de los IPROBE de PSpice.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap03/ejemplo_3_11.cir"
    ```

=== "Python"

    ```python title="ejemplo_3_11.py"
    --8<-- "src/course/apuntes/cap03/ejemplo_3_11.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_3_11.m"
    --8<-- "src/course/apuntes/cap03/ejemplo_3_11.m"
    ```

## Problema de práctica 3.11: fuente de corriente controlada por corriente

**Referencia:** capítulo 3, sección 3.8, problema de práctica 3.11, figura 3.36.
**Enunciado:** usar PSpice para determinar $i_1$, $i_2$ e $i_3$. La fuente controlada entrega la corriente $i_1$.

![Circuito del problema de práctica 3.11: fuente de 10 V, fuente de 2 A, fuente de corriente controlada i1 y resistores de 2, 1, 4 y 2 ohm.](../libro/img/cap03/fig-3-36.png)

**Planteo.** SPICE mide una corriente con una fuente de tensión de 0 V: `Vs`, entre el nodo $L$ y el nodo $L_x$,
lleva $i_1$ hacia el resistor de 4 Ω, y la fuente controlada `F1` copia esa corriente. Incógnitas $v_L$, $v_{L_x}$,
$v_R$, $v_s$, $i_{10}$ e $i_1$:

$$
\begin{bmatrix}
\tfrac12 + 1 & 0 & 0 & -\tfrac12 & 0 & 1 \\
0 & \tfrac14 & -\tfrac14 & 0 & 0 & -1 \\
0 & -\tfrac14 & \tfrac14 + \tfrac12 & 0 & 0 & 1 \\
-\tfrac12 & 0 & 0 & \tfrac12 & 1 & 0 \\
0 & 0 & 0 & 1 & 0 & 0 \\
1 & -1 & 0 & 0 & 0 & 0
\end{bmatrix}
\begin{bmatrix} v_L \\ v_{L_x} \\ v_R \\ v_s \\ i_{10} \\ i_1 \end{bmatrix}
=
\begin{bmatrix} -2 \\ 0 \\ 2 \\ 0 \\ 10 \\ 0 \end{bmatrix}
$$

**Resultado:** $i_1 = -0.4286\,\text{A}$, $i_2 = 2.286\,\text{A}$, $i_3 = 2\,\text{A}$ (como en el libro).

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap03/practica_3_11.cir"
    ```

=== "Python"

    ```python title="practica_3_11.py"
    --8<-- "src/course/exercises/cap03/practica_3_11.py"
    ```

=== "Octave"

    ```matlab title="practica_3_11.m"
    --8<-- "src/course/exercises/cap03/practica_3_11.m"
    ```
