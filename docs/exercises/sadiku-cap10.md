# Capítulo 10: Análisis senoidal en estado estable

Ejemplos y problemas de práctica de las secciones 10.2 y 10.3 de Alexander y Sadiku, *Fundamentos de circuitos
eléctricos*, 3.ª ed., resueltos en **SPICE** (ngspice, en esta misma página), **Python** (NumPy/SciPy) y
**GNU Octave**. Son los métodos del [capítulo 3](sadiku-cap03.md) con fasores: la matriz y las incógnitas pasan a
ser complejas, y el balance de potencia se verifica con la potencia compleja.

## Fasores, MNA y potencia compleja

En estado estable senoidal a la frecuencia $\omega$, cada tensión y corriente se representa por su fasor, con la
convención del libro (referencia coseno): $v(t) = V_m \cos(\omega t + \phi) \leftrightarrow \mathbf{V} = V_m\angle\phi$.
Una fuente en seno se convierte antes: $\operatorname{sen}(\omega t + \phi) = \cos(\omega t + \phi - 90^\circ)$.
Los elementos pasivos se reemplazan por sus admitancias,

$$
Y_R = \frac{1}{R}, \qquad Y_L = \frac{1}{j\omega L}, \qquad Y_C = j\omega C,
$$

y el sistema MNA queda $\mathbf{Y}_{\text{bus}}\,\mathbf{V} = \mathbf{I}$ con la misma estructura que en cd
(corriente continua): una fila de LCK por nodo y una fila más por cada fuente de tensión, con su corriente como
incógnita. El análisis de lazo (también llamado análisis de mallas) da el sistema dual,
$\mathbf{Z}\,\mathbf{I} = \mathbf{V}$.

**Conservación de la potencia.** Con fasores de amplitud (valores pico), la potencia compleja que absorbe un elemento
con la convención pasiva es

$$
\mathbf{S} = \tfrac12\,\mathbf{V}\,\mathbf{I}^{*} = P + jQ ,
$$

y el teorema de Tellegen asegura que la suma sobre todos los elementos del circuito es cero: se conservan a la vez la
potencia activa $P$ y la reactiva $Q$. Cada programa en Python y Octave calcula $\sum \mathbf{S}$ y las pruebas
exigen que su módulo sea menor que $10^{-9}$ VA; los de los ejemplos lo imprimen redondeado a $10^{-9}$ VA, así que
muestran 0.

### Simulación en SPICE

Una fuente de ca se escribe `V1 n+ n- AC <amplitud> <fase en grados>` (o `I1 …` para corriente), y el análisis
`.ac lin 1 f f` resuelve el circuito en un solo punto de frecuencia $f = \omega / 2\pi$. ngspice entrega cada vector
como número complejo; la pestaña **Resultados** lo muestra como fasor, en forma polar y rectangular.

Varios ejercicios del libro dan el circuito directamente con impedancias, sin $\omega$. Para simularlos se elige
$\omega = 1$ rad/s ($f = 1/2\pi \approx 0.159155$ Hz), donde la equivalencia es directa:

| Impedancia en la figura | Elemento en el netlist ($\omega = 1$ rad/s) |
|---|---|
| $jX\ \Omega$ | bobina de $L = X$ H |
| $-jX\ \Omega$ | capacitor de $C = 1/X$ F |

!!! tip "Cómo usar esta página"
    En la pestaña **SPICE (Interactivo)** se puede editar el netlist y pulsar **Simular**. Al elegir una pestaña,
    todos los ejercicios de la página cambian a la misma. Los programas de Python y Octave se pueden descargar desde
    las carpetas de fuentes de los [ejemplos](../apuntes/src/cap10/ejemplo_10_1.py) (que comparten con los apuntes) y
    de los [problemas de práctica](src/cap10/practica_10_1.py). Cada programa de un ejemplo imprime sus resultados,
    los fasores en forma rectangular, y la suma de las potencias complejas absorbidas; en Octave es una función sin
    argumentos (`ejemplo_10_1`). En los problemas de práctica, `r = practica_10_1();` devuelve además una estructura
    con la matriz, la solución y las potencias complejas.

## Ejemplo 10.1: análisis nodal con fuente dependiente

**Referencia:** capítulo 10, sección 10.2 *Análisis nodal*, ejemplo 10.1, figuras 10.1 y 10.2.
**Enunciado:** hallar $i_x$ en el circuito, alimentado por una fuente de $20\cos 4t$ V.

![Circuito del ejemplo 10.1: fuente de 20 cos 4t V, resistor de 10 Ω, capacitor de 0.1 F, bobina de 1 H, fuente dependiente 2i_x y bobina de 0.5 H.](../libro/img/cap10/fig-10-01.png)

**Planteo.** Con $\omega = 4$ rad/s: $0.1$ F $\to -j2.5\ \Omega$, $1$ H $\to j4\ \Omega$, $0.5$ H $\to j2\ \Omega$.
Nodos $s$ (fuente), 1 y 2; $\mathbf{I}_x = j0.4\,\mathbf{V}_1$ es la corriente del capacitor. La fuente dependiente
$2\mathbf{I}_x$ entra al nodo 2, así que su término pasa a la matriz, fuera de la diagonal, y la vuelve asimétrica.
Incógnitas $\mathbf{V}_s$, $\mathbf{V}_1$, $\mathbf{V}_2$ e $\mathbf{I}_V$:

$$
\begin{bmatrix}
0.1 & -0.1 & 0 & 1 \\
-0.1 & 0.1 + j0.15 & j0.25 & 0 \\
0 & -j0.55 & -j0.75 & 0 \\
1 & 0 & 0 & 0
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_s \\ \mathbf{V}_1 \\ \mathbf{V}_2 \\ \mathbf{I}_V \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 0 \\ 20 \end{bmatrix}
$$

**Resultado:** $\mathbf{V}_1 = 18.97\angle 18.43^\circ$ V, $\mathbf{V}_2 = 13.91\angle{-161.57^\circ}$ V e
$\mathbf{I}_x = 7.59\angle 108.43^\circ$ A, es decir $i_x(t) = 7.59\cos(4t + 108.4^\circ)$ A (como en el libro).
El libro da $\mathbf{V}_2 = 13.91\angle 198.3^\circ$ V; el ángulo es $198.43^\circ$, que es el mismo $-161.57^\circ$ de arriba
(errata señalada en los apuntes del capítulo 10).
En SPICE, la fuente de 0 V `Vix` en serie con el capacitor mide $\mathbf{I}_x$, y `F1` es la fuente controlada.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap10/ejemplo_10_1.cir"
    ```

=== "Python"

    ```python title="ejemplo_10_1.py"
    --8<-- "src/course/apuntes/cap10/ejemplo_10_1.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_10_1.m"
    --8<-- "src/course/apuntes/cap10/ejemplo_10_1.m"
    ```

## Problema de práctica 10.1

**Referencia:** capítulo 10, sección 10.2, problema de práctica 10.1, figura 10.3.
**Enunciado:** hallar $v_1$ y $v_2$ con el análisis nodal; la fuente es de $10\operatorname{sen} 2t$ A.

![Circuito del problema de práctica 10.1: fuente de corriente de 10 sen 2t A, 2 Ω, capacitor de 0.2 F, bobina de 2 H, 4 Ω y fuente dependiente de tensión 3v_x.](../libro/img/cap10/fig-10-03.png)

**Planteo.** Con $\omega = 2$ rad/s: $0.2$ F $\to -j2.5\ \Omega$ y $2$ H $\to j4\ \Omega$. La fuente
$10\operatorname{sen} 2t = 10\cos(2t - 90^\circ)$ es el fasor $10\angle{-90^\circ} = -j10$ A. La fuente dependiente
$3v_x$, con $v_x = v_1$, fija el nodo 3 y aporta la fila $\mathbf{V}_3 - 3\mathbf{V}_1 = 0$. Incógnitas
$\mathbf{V}_1$, $\mathbf{V}_2$, $\mathbf{V}_3$ e $\mathbf{I}_E$:

$$
\begin{bmatrix}
0.5 + j0.4 & -j0.4 & 0 & 0 \\
-j0.4 & 0.25 + j0.15 & -0.25 & 0 \\
0 & -0.25 & 0.25 & 1 \\
-3 & 0 & 1 & 0
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \\ \mathbf{V}_3 \\ \mathbf{I}_E \end{bmatrix}
=
\begin{bmatrix} -j10 \\ 0 \\ 0 \\ 0 \end{bmatrix}
$$

**Resultado:** $\mathbf{V}_1 = 11.33\angle{-29.98^\circ}$ V y $\mathbf{V}_2 = 33.02\angle{-32.87^\circ}$ V en referencia
coseno; de vuelta a seno, $v_1(t) = 11.33\operatorname{sen}(2t + 60.02^\circ)$ V y
$v_2(t) = 33.02\operatorname{sen}(2t + 57.13^\circ)$ V. El libro da $60.01^\circ$ y $57.12^\circ$: la diferencia es
de redondeo.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap10/practica_10_1.cir"
    ```

=== "Python"

    ```python title="practica_10_1.py"
    --8<-- "src/course/exercises/cap10/practica_10_1.py"
    ```

=== "Octave"

    ```matlab title="practica_10_1.m"
    --8<-- "src/course/exercises/cap10/practica_10_1.m"
    ```

## Ejemplo 10.2: supernodo

**Referencia:** capítulo 10, sección 10.2, ejemplo 10.2, figuras 10.4 y 10.5.
**Enunciado:** calcular $\mathbf{V}_1$ y $\mathbf{V}_2$; la fuente de $10\angle 45^\circ$ V entre los nodos 1 y 2
forma un supernodo.

![Circuito del ejemplo 10.2: fuente de 3∠0° A, −j3 Ω, 4 Ω entre los nodos 1 y 2, fuente de 10∠45° V en paralelo con el resistor de 4 Ω, j6 Ω y 12 Ω.](../libro/img/cap10/fig-10-04.png)

**Planteo.** El circuito está dado con impedancias: en SPICE se simula con $\omega = 1$ rad/s ($-j3\ \Omega \to 1/3$ F,
$j6\ \Omega \to 6$ H). El resistor de 4 Ω queda en paralelo con la fuente de tensión, así que no cambia las tensiones
de nodo: en MNA aparece en la matriz y su corriente se cancela al sumar las dos primeras filas, que es la LCK del
supernodo. Incógnitas $\mathbf{V}_1$, $\mathbf{V}_2$ e $\mathbf{I}_V$:

$$
\begin{bmatrix}
\tfrac14 + j\tfrac13 & -\tfrac14 & 1 \\
-\tfrac14 & \tfrac13 - j\tfrac16 & -1 \\
1 & -1 & 0
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \\ \mathbf{I}_V \end{bmatrix}
=
\begin{bmatrix} 3 \\ 0 \\ 10\angle 45^\circ \end{bmatrix}
$$

**Resultado:** $\mathbf{V}_1 = 25.78\angle{-70.48^\circ}$ V y $\mathbf{V}_2 = 31.41\angle{-87.18^\circ}$ V (como en el
libro).

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap10/ejemplo_10_2.cir"
    ```

=== "Python"

    ```python title="ejemplo_10_2.py"
    --8<-- "src/course/apuntes/cap10/ejemplo_10_2.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_10_2.m"
    --8<-- "src/course/apuntes/cap10/ejemplo_10_2.m"
    ```

## Problema de práctica 10.2

**Referencia:** capítulo 10, sección 10.2, problema de práctica 10.2, figura 10.6.
**Enunciado:** calcular $\mathbf{V}_1$ y $\mathbf{V}_2$ con el análisis nodal.

![Circuito del problema de práctica 10.2: fuente de 15∠0° V, 4 Ω, j4 Ω, fuente de 20∠60° V entre V1 y V2, −j1 Ω y 2 Ω.](../libro/img/cap10/fig-10-06.png)

**Planteo.** En SPICE, con $\omega = 1$ rad/s: $j4\ \Omega \to 4$ H y $-j1\ \Omega \to 1$ F. Incógnitas
$\mathbf{V}_s$, $\mathbf{V}_1$, $\mathbf{V}_2$ y las corrientes $\mathbf{I}_{15}$ e $\mathbf{I}_{20}$ de las dos
fuentes de tensión:

$$
\begin{bmatrix}
\tfrac14 & -\tfrac14 & 0 & 1 & 0 \\
-\tfrac14 & \tfrac14 - j\tfrac14 & 0 & 0 & 1 \\
0 & 0 & \tfrac12 + j & 0 & -1 \\
1 & 0 & 0 & 0 & 0 \\
0 & 1 & -1 & 0 & 0
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_s \\ \mathbf{V}_1 \\ \mathbf{V}_2 \\ \mathbf{I}_{15} \\ \mathbf{I}_{20} \end{bmatrix}
=
\begin{bmatrix} 0 \\ 0 \\ 0 \\ 15 \\ 20\angle 60^\circ \end{bmatrix}
$$

**Resultado:** $\mathbf{V}_1 = 19.36\angle 69.67^\circ$ V y $\mathbf{V}_2 = 3.378\angle 165.72^\circ$ V. El libro da
$3.376\angle 165.7^\circ$ V: la diferencia en la cuarta cifra es de redondeo.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap10/practica_10_2.cir"
    ```

=== "Python"

    ```python title="practica_10_2.py"
    --8<-- "src/course/exercises/cap10/practica_10_2.py"
    ```

=== "Octave"

    ```matlab title="practica_10_2.m"
    --8<-- "src/course/exercises/cap10/practica_10_2.m"
    ```

## Ejemplo 10.3: análisis de lazo

**Referencia:** capítulo 10, sección 10.3 *Análisis de lazo*, ejemplo 10.3, figura 10.7.
**Enunciado:** hallar $\mathbf{I}_o$ con el análisis de lazo.

![Circuito del ejemplo 10.3 con tres lazos: fuente de 5∠0° A, j10 Ω, 8 Ω, dos capacitores de −j2 Ω, 4 Ω y fuente de 20∠90° V; corrientes de lazo I1, I2, I3 e I_o.](../libro/img/cap10/fig-10-07.png)

**Planteo.** Tres lazos en sentido horario. La fuente de corriente sólo pertenece al lazo 3, así que su ecuación es
$\mathbf{I}_3 = 5$; las de los lazos 1 y 2 son la LTK de cada uno. Como $\mathbf{I}_o$ circula en sentido contrario a
$\mathbf{I}_2$, $\mathbf{I}_o = -\mathbf{I}_2$:

$$
\begin{bmatrix}
8 + j8 & j2 & -j10 \\
j2 & 4 - j4 & j2 \\
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} 0 \\ -j20 \\ 5 \end{bmatrix}
$$

**Resultado:** $\mathbf{I}_1 = 3.590\angle 55.01^\circ$ A, $\mathbf{I}_2 = 6.120\angle{-35.22^\circ}$ A e
$\mathbf{I}_o = 6.12\angle 144.78^\circ$ A (como en el libro). Para el balance de potencia se requiere la tensión sobre
la fuente de corriente, que se obtiene de las tensiones de nodo reconstruidas a partir de las corrientes de lazo.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap10/ejemplo_10_3.cir"
    ```

=== "Python"

    ```python title="ejemplo_10_3.py"
    --8<-- "src/course/apuntes/cap10/ejemplo_10_3.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_10_3.m"
    --8<-- "src/course/apuntes/cap10/ejemplo_10_3.m"
    ```

## Problema de práctica 10.3

**Referencia:** capítulo 10, sección 10.3, problema de práctica 10.3, figura 10.8.
**Enunciado:** calcular $\mathbf{I}_o$ con el análisis de lazo.

![Circuito del problema de práctica 10.3: fuente de 2∠0° A, −j2 Ω, 6 Ω, j4 Ω, 8 Ω y fuente de 10∠30° V; corriente I_o en el resistor de 8 Ω.](../libro/img/cap10/fig-10-08.png)

**Planteo.** Tres lazos en sentido horario. La fuente de 2 A se opone al sentido del lazo 3, así que
$\mathbf{I}_3 = -2$; $\mathbf{I}_o$ baja por el resistor de 8 Ω, en sentido contrario a $\mathbf{I}_1$:

$$
\begin{bmatrix}
8 + j2 & -j4 & 0 \\
-j4 & 6 + j4 & -6 \\
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} 0 \\ -10\angle 30^\circ \\ -2 \end{bmatrix}
$$

**Resultado:** $\mathbf{I}_o = -\mathbf{I}_1 = 1.194\angle 65.45^\circ$ A (como en el libro). En SPICE, la fuente de
0 V `Vio` en serie con el resistor de 8 Ω mide $\mathbf{I}_o$.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap10/practica_10_3.cir"
    ```

=== "Python"

    ```python title="practica_10_3.py"
    --8<-- "src/course/exercises/cap10/practica_10_3.py"
    ```

=== "Octave"

    ```matlab title="practica_10_3.m"
    --8<-- "src/course/exercises/cap10/practica_10_3.m"
    ```

## Ejemplo 10.4: superlazo

**Referencia:** capítulo 10, sección 10.3, ejemplo 10.4, figuras 10.9 y 10.10.
**Enunciado:** resolver $\mathbf{V}_o$ con el análisis de lazo; el libro lo resuelve con MATLAB.

![Circuito del ejemplo 10.4: fuente de 10∠0° V, −j4 Ω, 8 Ω, −j2 Ω, fuente de 4∠0° A, j5 Ω, 6 Ω y fuente de 3∠0° A; tensión V_o en el capacitor de −j2 Ω.](../libro/img/cap10/fig-10-09.png)

**Planteo.** Cuatro lazos (figura 10.10). La fuente de 3 A fija $\mathbf{I}_2 = -3$; la de 4 A queda entre los lazos 3
y 4, que forman un superlazo con la restricción $\mathbf{I}_4 - \mathbf{I}_3 = 4$. Es el sistema (10.4.7a) del libro:

$$
\begin{bmatrix}
8 - j2 & j2 & -8 & 0 \\
0 & 1 & 0 & 0 \\
-8 & -j5 & 8 - j4 & 6 + j5 \\
0 & 0 & -1 & 1
\end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \\ \mathbf{I}_4 \end{bmatrix}
=
\begin{bmatrix} 10 \\ -3 \\ 0 \\ 4 \end{bmatrix},
\qquad
\mathbf{V}_o = -j2\,(\mathbf{I}_1 - \mathbf{I}_2)
$$

**Resultado:** $\mathbf{V}_o = -7.2138 - j6.5655$ V $= 9.754\angle 222.31^\circ$ V, igual a la salida de MATLAB que
muestra el libro. El libro redondea el módulo a $9.756$ V. En SPICE, $\mathbf{V}_o$ es la tensión del nodo `mm`.

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/apuntes/cap10/ejemplo_10_4.cir"
    ```

=== "Python"

    ```python title="ejemplo_10_4.py"
    --8<-- "src/course/apuntes/cap10/ejemplo_10_4.py"
    ```

=== "Octave"

    ```matlab title="ejemplo_10_4.m"
    --8<-- "src/course/apuntes/cap10/ejemplo_10_4.m"
    ```

## Problema de práctica 10.4

**Referencia:** capítulo 10, sección 10.3, problema de práctica 10.4, figura 10.11.
**Enunciado:** calcular $\mathbf{I}_o$ con el análisis de lazo.

![Circuito del problema de práctica 10.4: fuente de 50∠0° V, 10 Ω, puente con −j4 Ω, j8 Ω, 5 Ω y −j6 Ω, y fuente de corriente de 2∠0° A en la diagonal; corriente I_o en el resistor de 10 Ω.](../libro/img/cap10/fig-10-11.png)

**Planteo.** Tres lazos en sentido horario: el de la fuente de 50 V y los dos del puente. La fuente de 2 A está en la
diagonal del puente, entre los lazos 2 y 3, que forman un superlazo con $\mathbf{I}_3 - \mathbf{I}_2 = 2$:

$$
\begin{bmatrix}
15 - j4 & j4 & -5 \\
-5 + j4 & j4 & 5 - j6 \\
0 & -1 & 1
\end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} 50 \\ 0 \\ 2 \end{bmatrix}
$$

**Resultado:** $\mathbf{I}_o = \mathbf{I}_1 = 5.075\angle 5.94^\circ$ A (como en el libro).

=== "SPICE (Interactivo)"

    ```spice
    --8<-- "src/course/exercises/cap10/practica_10_4.cir"
    ```

=== "Python"

    ```python title="practica_10_4.py"
    --8<-- "src/course/exercises/cap10/practica_10_4.py"
    ```

=== "Octave"

    ```matlab title="practica_10_4.m"
    --8<-- "src/course/exercises/cap10/practica_10_4.m"
    ```
