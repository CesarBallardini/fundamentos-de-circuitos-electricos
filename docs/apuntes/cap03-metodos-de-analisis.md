# Capítulo 3: Métodos de análisis

El capítulo 2 dejó todas las herramientas para resolver un circuito resistivo: la ley de Ohm en cada elemento y las leyes de Kirchhoff en cada nodo y cada lazo.
El problema es que, aplicadas sin orden, dan muchas ecuaciones y muchas incógnitas: dos por rama.
Este capítulo convierte esas leyes en dos procedimientos sistemáticos que producen el número mínimo de ecuaciones.
El **análisis nodal** toma como incógnitas las tensiones de los nodos y escribe la LCK; el **análisis de lazo** (también llamado análisis de mallas) toma como incógnitas corrientes que circulan por las ventanas del circuito y escribe la LTK.
Los dos llevan a un sistema lineal $\mathbf{A}\,\mathbf{x} = \mathbf{b}$ que se resuelve a mano (eliminación, regla de Cramer) o con una computadora.
El capítulo termina con la simulación en PSpice, que por dentro hace análisis nodal, y con la aplicación a circuitos con transistores bipolares.

Para el análisis de redes de potencia este es el capítulo central.
La matriz de conductancias del análisis nodal es, en corriente continua, la **matriz de admitancias de barra** $\mathbf{Y}_{\text{bus}}$ que usan todos los programas de flujo de carga, de cortocircuito y de estimación de estado.
Abrir o cerrar una línea modifica cuatro elementos de esa matriz; por eso la optimización de topología de una red se formula directamente sobre ella.

## Objetivos

Al terminar el capítulo se puede:

- elegir un nodo de referencia, escribir la LCK en los demás nodos con las corrientes expresadas en tensiones de nodo y resolver el sistema;
- tratar una fuente de tensión dentro del análisis nodal, ya sea conectada a la referencia o formando un supernodo;
- reconocer si un circuito es plano, definir corrientes de lazo y escribir la LTK en cada lazo;
- tratar una fuente de corriente dentro del análisis de lazo, ya sea propia de un lazo o compartida (superlazo);
- escribir por inspección la matriz de conductancias o la de resistencias, y saber cuándo la inspección no vale;
- elegir el método que da menos ecuaciones para un circuito dado y comprobar un resultado con el otro;
- leer un circuito como lo describe un simulador como PSpice;
- analizar en continua un circuito con un transistor bipolar en modo activo, reemplazándolo por su modelo con una fuente controlada.

## 3.1 Introducción

Los dos métodos del capítulo son duales: lo que uno hace con nodos, tensiones y LCK, el otro lo hace con lazos, corrientes y LTK.

```mermaid
flowchart TB
    K[Leyes de Ohm y de Kirchhoff] --> N[Análisis nodal<br/>incógnitas: tensiones de nodo<br/>se escribe la LCK]
    K --> M[Análisis de lazo<br/>incógnitas: corrientes de lazo<br/>se escribe la LTK]
    N --> SN[Fuente de tensión<br/>entre dos nodos:<br/>supernodo]
    M --> SM[Fuente de corriente<br/>entre dos lazos:<br/>superlazo]
    N --> I[Inspección:<br/>G v = i]
    M --> J[Inspección:<br/>R i = v]
    I --> S[PSpice y flujo de carga:<br/>matriz nodal]
```

Los sistemas de ecuaciones que aparecen se resuelven con cualquier método de álgebra lineal.
Para dos o tres incógnitas a mano conviene la eliminación o la regla de Cramer (apéndice A del libro); para más, una computadora (el libro usa MATLAB, apéndice E; aquí se usa Python con NumPy).

### Origen del ahorro de ecuaciones

Un circuito con $b$ ramas y $n$ nodos tiene, planteado sin método, una tensión y una corriente desconocidas por rama: $2b$ incógnitas.
Las ecuaciones disponibles son también $2b$:

| Ley | Ecuaciones independientes |
|:--|:--|
| Relación tensión-corriente de cada elemento (ley de Ohm o valor de la fuente) | $b$ |
| LCK | $n - 1$ |
| LTK | $b - n + 1$ |

La LCK aporta $n - 1$ ecuaciones y no $n$, porque la del último nodo es la suma de las demás con el signo cambiado; la LTK aporta una por cada lazo independiente (ecuación 2.12 del capítulo 2).
Los dos métodos del capítulo eligen las incógnitas de modo que una de las dos leyes de Kirchhoff se cumpla sola y la relación de cada elemento quede incorporada al escribir la otra:

- el análisis nodal trabaja con $n - 1$ tensiones de nodo y escribe sólo la LCK;
- el análisis de lazo trabaja con $b - n + 1$ corrientes de lazo y escribe sólo la LTK.

El circuito de la figura 3.2, con cinco ramas (dos fuentes y tres resistores) y tres nodos, pasa así de diez incógnitas a dos con el análisis nodal.
El mismo recuento sirve en la sección 3.7 para decidir cuál de los dos métodos conviene.

El libro limita el alcance a circuitos **lineales**: sólo en ellos las ecuaciones que resultan son un sistema lineal, y sólo para ese caso valen la regla de Cramer y los demás métodos de la sección 3.2.

*Libro: sección 3.1, p. 82.*

## 3.2 Análisis nodal

### La idea: las tensiones de nodo cumplen solas la LTK

En un circuito con $n$ nodos se elige uno como **referencia** (tierra, potencial cero) y a cada uno de los otros $n-1$ se le asigna una incógnita: su **tensión de nodo**, medida respecto de la referencia.
La tensión de cualquier elemento es la diferencia entre las tensiones de sus dos nodos.

Esa elección tiene una ventaja que conviene entender, porque es el fundamento del método.
Si se recorre un lazo cualquiera sumando diferencias de tensión de nodo, $(v_a - v_b) + (v_b - v_c) + \dots + (v_k - v_a)$, la suma se cancela término a término y da cero.
Es decir, **la LTK se cumple automáticamente** con cualquier valor de las tensiones de nodo.
Sólo falta imponer la LCK, y para eso alcanzan $n-1$ ecuaciones: la del nodo de referencia es la suma de las demás y no aporta nada nuevo.

El nodo de referencia se dibuja con el símbolo de tierra.
La figura 3.1 del libro muestra tres símbolos: dos de tierra física, que se usan cuando la referencia es el potencial del suelo, y el de tierra de chasis, para los equipos en los que la caja metálica hace de punto común; el libro usa siempre el mismo y aquí se sigue ese criterio.
Cualquier nodo sirve, pero conviene el que tiene más ramas conectadas o el que comparten más fuentes, porque simplifica las ecuaciones.

La elección de la referencia no cambia ninguna magnitud física.
Si se toma otro nodo, todas las tensiones de nodo cambian en la misma constante, y las diferencias $v_k - v_j$, que son las tensiones de los elementos y determinan corrientes y potencias, quedan iguales.
Lo que sí cambia es el trabajo: una referencia mal elegida puede convertir una fuente de tensión conectada a tierra (una tensión de nodo conocida) en un supernodo (sección 3.3).

Una tensión de nodo se define como la elevación de tensión desde la referencia hasta el nodo.
Por eso una tensión de nodo negativa no indica un error: indica que el nodo está a menor potencial que la referencia, como $v_3 = -2.4\,\text{V}$ en el ejemplo 3.2.

### El procedimiento

!!! tip "Procedimiento del análisis nodal (circuitos sin fuentes de tensión)"
    1. Marcar la referencia con el símbolo de tierra y poner nombre ($v_1, \dots, v_{n-1}$) a cada uno de los otros nodos.
    2. Para cada nodo $k$ con nombre: sumar $(v_k - v_j)/R$ por cada resistor que llega a $k$ (con $v_j = 0$ si el otro extremo es la referencia) e igualar esa suma a la corriente neta que las fuentes inyectan en $k$.
    3. Ordenar las $n-1$ ecuaciones por incógnita, en la forma $\mathbf{G}\,\mathbf{v} = \mathbf{i}$, y resolver.

La relación que se usa en el paso 2 es la ley de Ohm escrita con tensiones de nodo.
Un resistor $R$ entre los nodos $k$ y $j$ lleva, de $k$ hacia $j$, la corriente

$$
i = \frac{v_k - v_j}{R} = G\,(v_k - v_j)
\tag{3.3}
$$

que es positiva cuando $v_k > v_j$ (es la convención pasiva, con el terminal $+$ de la tensión del resistor en el nodo $k$).
El libro escribe la misma relación como $i = (v_{\text{mayor}} - v_{\text{menor}})/R$: en un resistor, elemento pasivo, la corriente va del potencial mayor al menor.
Esa forma supone saber de antemano cuál de los dos nodos está más alto, algo que antes de resolver no se conoce.
La forma con subíndices $k$ y $j$ no lo necesita: se fija un sentido de referencia, de $k$ hacia $j$, y el signo del resultado dice si la corriente real coincide con él.

### Los tres pasos en un circuito de dos nodos

![Circuito para el análisis nodal: fuente de corriente I1 que inyecta en el nodo 1, fuente I2 que lleva corriente del nodo 1 al nodo 2, R1 del nodo 1 a tierra, R2 entre los nodos 1 y 2 y R3 del nodo 2 a tierra; se marcan las tensiones v1, v2 y las corrientes i1, i2, i3.](img/cap03/fig-3-02.png)

*Paso 1.*
En el circuito de la figura 3.2 la línea inferior es la referencia (nodo 0) y quedan dos nodos con incógnita, $v_1$ y $v_2$.
Habrá entonces dos ecuaciones.

*Paso 2, primera parte: la LCK con corrientes de rama.*
A cada resistor se le asigna una corriente con un sentido supuesto: $i_1$ baja por $R_1$, $i_2$ va del nodo 1 al nodo 2 por $R_2$ e $i_3$ baja por $R_3$.
En cada nodo se iguala lo que entra con lo que sale:

$$
I_1 = I_2 + i_1 + i_2
\tag{3.1}
$$

$$
I_2 + i_2 = i_3
\tag{3.2}
$$

En el nodo 1 entra la fuente $I_1$ y salen la fuente $I_2$ y las corrientes de $R_1$ y $R_2$; en el nodo 2 entran la fuente $I_2$ y la corriente de $R_2$, y sale la de $R_3$.
Hasta aquí hay dos ecuaciones y tres incógnitas.

*Paso 2, segunda parte: la ley de Ohm con tensiones de nodo.*
Cada corriente se escribe con (3.3), en el sentido que se le supuso:

$$
i_1 = \frac{v_1 - 0}{R_1} = G_1 v_1,
\qquad
i_2 = \frac{v_1 - v_2}{R_2} = G_2 (v_1 - v_2),
\qquad
i_3 = \frac{v_2 - 0}{R_3} = G_3 v_2
\tag{3.4}
$$

!!! warning "Errata del libro"
    (3.4), p. 83, dice $i_3 = (v_1 - 0)/R_3$; debe decir $i_3 = (v_2 - 0)/R_3$, porque $R_3$ une el nodo 2 con la referencia, como indica la forma en conductancias de la misma línea, $i_3 = G_3 v_2$.

Al reemplazar (3.4) en (3.1) y (3.2) desaparecen las corrientes de rama y quedan dos ecuaciones con las dos tensiones de nodo, que el libro escribe primero con resistencias (ecuaciones 3.5 y 3.6) y después con conductancias:

$$
I_1 = I_2 + G_1 v_1 + G_2 (v_1 - v_2)
\tag{3.7}
$$

$$
I_2 + G_2 (v_1 - v_2) = G_3 v_2
\tag{3.8}
$$

Las conductancias evitan los denominadores y dejan a la vista la estructura del sistema.

*Paso 3.*
Para resolver por Cramer o con una computadora, las ecuaciones se ordenan con las incógnitas a la izquierda y los datos a la derecha.
En (3.7) se agrupan los términos con $v_1$ y con $v_2$ y la fuente $I_2$ pasa a la derecha; en (3.8) se pasan todos los términos con incógnitas a un mismo lado:

$$
\begin{aligned}
(G_1 + G_2)\,v_1 - G_2\,v_2 &= I_1 - I_2 \\
-G_2\,v_1 + (G_2 + G_3)\,v_2 &= I_2
\end{aligned}
$$

En forma matricial:

$$
\begin{bmatrix} G_1 + G_2 & -G_2 \\ -G_2 & G_2 + G_3 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
=
\begin{bmatrix} I_1 - I_2 \\ I_2 \end{bmatrix}
\tag{3.9}
$$

La matriz ya muestra la estructura que la sección 3.6 generaliza: en la diagonal, la suma de las conductancias que tocan cada nodo; fuera de ella, la conductancia que une los dos nodos, con signo menos; a la derecha, las corrientes de fuente que entran a cada nodo.

La ecuación del nodo de referencia no hace falta, y el propio sistema lo muestra.
Al sumar las dos filas de (3.9) los términos con $G_2$ se cancelan y queda

$$
G_1 v_1 + G_3 v_2 = I_1
$$

que es la LCK de la referencia: por $R_1$ y $R_3$ llega a la línea inferior la misma corriente que la fuente $I_1$ toma de ella.
Esa ecuación es combinación de las otras dos y no agrega información.

El sistema (3.9) se resuelve en forma simbólica con la regla de Cramer.
El determinante es $\Delta = (G_1 + G_2)(G_2 + G_3) - G_2^2 = G_1 G_2 + G_1 G_3 + G_2 G_3$, siempre positivo, y

$$
v_1 = \frac{(G_2 + G_3)(I_1 - I_2) + G_2 I_2}{\Delta},
\qquad
v_2 = \frac{G_2 (I_1 - I_2) + (G_1 + G_2)\,I_2}{\Delta}
$$

Con las tensiones de nodo se calcula cualquier otra magnitud del circuito: las corrientes con (3.4) y las potencias con $p = v\,i$.

### Una convención que evita errores de signo

El sentido de las corrientes de los resistores se puede suponer arbitrariamente, pero una convención evita tener que elegirlo.
En la ecuación del nodo $k$ se escriben **todas** las corrientes de resistores como corrientes que **salen** de $k$, $(v_k - v_j)/R$, y se igualan a las corrientes de fuente que **entran** a $k$:

$$
\sum_{\text{resistores en } k} \frac{v_k - v_j}{R} = \sum_{\text{fuentes en } k} i_{\text{entra}}
$$

En el nodo vecino $j$ el mismo resistor aparece como $(v_j - v_k)/R$, que es la misma corriente vista desde el otro lado.
Si una corriente resulta negativa, circula en sentido contrario al supuesto.
Es la misma convención de la página de [ejercicios resueltos del capítulo](../exercises/sadiku-cap03.md) y la que usan los simuladores como PSpice.

### Fuentes dependientes

Una fuente de corriente controlada no cambia el procedimiento.
Su valor se escribe en función de la variable de control y la variable de control se escribe en función de las tensiones de nodo.
Si la fuente inyecta en el nodo $m$ una corriente $k\,i_x$ e $i_x$ es la corriente de un resistor $R$ que va del nodo $p$ al nodo $q$, el término de la LCK del nodo $m$ es $k\,(v_p - v_q)/R$.
Como ese término contiene incógnitas, pasa al lado izquierdo: en la fila $m$ de la matriz aparecen $-k/R$ en la columna $p$ y $+k/R$ en la columna $q$, sin los términos gemelos en las filas $p$ y $q$ que tendría un resistor, y la matriz deja de ser simétrica.
Si la variable de control es una tensión, se escribe directamente como diferencia de tensiones de nodo.
El ejemplo 3.2, desarrollado al final de la sección, tiene una fuente de este tipo.

!!! warning "Error típico"
    Tratar la fuente controlada como un dato y dejar su valor en el lado derecho.
    Su valor depende de las incógnitas, así que debe quedar expresado con ellas antes de ordenar el sistema.

### Cómo resolver el sistema

El libro nombra cuatro métodos: sustitución, eliminación, regla de Cramer e inversión de matrices.
Los dos primeros trabajan con las ecuaciones tal como se obtienen; los dos últimos necesitan la forma matricial $\mathbf{A}\,\mathbf{x} = \mathbf{b}$.

- **Sustitución:** se despeja una incógnita de una ecuación y se reemplaza en las otras. Conviene cuando una ecuación tiene sólo dos incógnitas, como las restricciones de un supernodo.
- **Eliminación:** se suman o restan ecuaciones, multiplicadas por un factor si hace falta, para cancelar una incógnita. Con dos incógnitas es el método más rápido.
- **Regla de Cramer:** cada incógnita es un cociente de determinantes, $x_k = \Delta_k/\Delta$, donde $\Delta$ es el determinante de $\mathbf{A}$ y $\Delta_k$ el de la matriz que resulta de reemplazar la columna $k$ por $\mathbf{b}$. Sirve si $\Delta \ne 0$, que es la condición para que el circuito tenga solución única.
- **Inversión:** $\mathbf{x} = \mathbf{A}^{-1}\mathbf{b}$. Es lo que escribe el libro en MATLAB, `inv(A)*B`.

Los determinantes que hacen falta a mano son dos.
El de 2 × 2 es el producto de la diagonal principal menos el de la otra diagonal:

$$
\begin{vmatrix} a & b \\ c & d \end{vmatrix} = a\,d - b\,c
$$

El de 3 × 3 se calcula con la regla que usa el libro (apéndice A): se repiten las dos primeras filas debajo de la tercera, se suman los tres productos de las diagonales que bajan hacia la derecha y se restan los tres de las diagonales que suben hacia la derecha:

$$
\begin{vmatrix} a_1 & b_1 & c_1 \\ a_2 & b_2 & c_2 \\ a_3 & b_3 & c_3 \end{vmatrix}
= a_1 b_2 c_3 + a_2 b_3 c_1 + a_3 b_1 c_2 - a_3 b_2 c_1 - a_1 b_3 c_2 - a_2 b_1 c_3
$$

Esa regla vale sólo para matrices de 3 × 3; con cuatro incógnitas o más Cramer exige desarrollar por cofactores y deja de ser práctico.
A partir de ahí se usa una computadora:

```python
import numpy as np

G = np.array([[0.75, -0.25], [-0.25, 5 / 12]])
i = np.array([5.0, 5.0])
v = np.linalg.solve(G, i)   # mejor que inv(G) @ i: más rápido y más preciso
```

`solve` factoriza la matriz y resuelve por sustitución, sin formar la inversa; el resultado es el mismo que da `inv(A)*B` con menos operaciones y menos error de redondeo.

Antes de resolver conviene multiplicar cada ecuación por el mínimo común múltiplo de sus denominadores, como hace el libro en todos sus ejemplos: el sistema queda con coeficientes enteros y los determinantes se calculan sin fracciones.
Esa operación cambia la escala de cada fila, no la solución.

!!! warning "Error típico"
    Mezclar sentidos dentro de una misma ecuación: escribir una corriente como saliente en un término y como entrante en otro sin cambiar el signo.
    Con la convención «resistores salen, fuentes entran» el problema desaparece.

### Ejemplo 3.1 del libro: dos nodos con fuentes de corriente

Un circuito con dos nodos y tres resistores (2 Ω y 6 Ω a tierra, 4 Ω entre los nodos) recibe una fuente de 10 A en el nodo 2 y una de 5 A que pasa corriente del nodo 2 al nodo 1; se buscan las tensiones de nodo (pp. 84–85).

![Circuito del ejemplo 3.1: nodo 1 con un resistor de 2 Ω a tierra, nodo 2 con uno de 6 Ω a tierra, un resistor de 4 Ω entre los nodos 1 y 2, una fuente de 5 A en la rama superior que lleva corriente del nodo 2 al nodo 1 y una fuente de 10 A que inyecta corriente desde tierra en el nodo 2.](img/cap03/fig-3-03.png)

*Planteo.*
El libro escribe la LCK en cada nodo y resuelve por eliminación y por Cramer.
Aquí se forma directamente la forma matricial con la regla de la diagonal y se comprueba con un balance de potencia, que el libro no hace.
Corrientes de fuente que entran: al nodo 1 entran los 5 A; al nodo 2 entran 10 A y salen 5 A, neto 5 A.

*Ecuaciones.*
Con la convención «resistores salen, fuentes entran», la LCK de cada nodo es

$$
\begin{aligned}
\text{nodo 1:}\quad & \frac{v_1}{2} + \frac{v_1 - v_2}{4} = 5 \\
\text{nodo 2:}\quad & \frac{v_2}{6} + \frac{v_2 - v_1}{4} = 10 - 5
\end{aligned}
$$

Multiplicadas por 4 y por 12, quedan con coeficientes enteros: $3v_1 - v_2 = 20$ y $-3v_1 + 5v_2 = 60$, las ecuaciones (3.1.1) y (3.1.2) del libro.
Sin multiplicar, y ordenadas por incógnita, son el sistema matricial que sigue.

*Solución.*

$$
\begin{bmatrix} \tfrac12 + \tfrac14 & -\tfrac14 \\[2pt] -\tfrac14 & \tfrac14 + \tfrac16 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
=
\begin{bmatrix} 5 \\ 5 \end{bmatrix}
$$

El determinante es $\tfrac34 \cdot \tfrac{5}{12} - \tfrac{1}{16} = \tfrac{1}{4}$, y por Cramer

$$
v_1 = \frac{5 \cdot \tfrac{5}{12} + 5 \cdot \tfrac14}{1/4} = 13.33\,\text{V},
\qquad
v_2 = \frac{\tfrac34 \cdot 5 + \tfrac14 \cdot 5}{1/4} = 20\,\text{V}
$$

Por eliminación resulta lo mismo con menos operaciones: al sumar las dos ecuaciones de coeficientes enteros se cancela $v_1$ y queda $4v_2 = 80$, es decir $v_2 = 20\,\text{V}$; entonces $3v_1 = 20 + 20$ y $v_1 = 40/3 = 13.33\,\text{V}$.
Con esos coeficientes, Cramer da $\Delta = 3 \cdot 5 - (-1)(-3) = 12$, $\Delta_1 = 20 \cdot 5 + 60 = 160$ y $\Delta_2 = 3 \cdot 60 + 60 = 240$: los determinantes cambian con la escala de las filas, los cocientes no.

Corrientes en los resistores: por el de 2 Ω bajan $6.667\,\text{A}$ (el libro redondea la última cifra y escribe 6.666 A), por el de 6 Ω bajan $3.333\,\text{A}$ y por el de 4 Ω circulan $1.667\,\text{A}$ del nodo 2 al nodo 1 (si se había supuesto del 1 al 2, da $-1.667\,\text{A}$).
La LCK se cumple en los dos nodos: al nodo 1 llegan $5 + 1.667 = 6.667\,\text{A}$, que bajan por el resistor de 2 Ω; al nodo 2 llegan 10 A y salen $5 + 1.667 + 3.333 = 10\,\text{A}$.

*Verificación (balance de potencia).*
Los resistores absorben $13.33^2/2 + 6.667^2/4 + 20^2/6 = 88.89 + 11.11 + 66.67 = 166.67\,\text{W}$.
La fuente de 10 A eleva su corriente de 0 a 20 V y entrega $200\,\text{W}$.
La fuente de 5 A lleva corriente del nodo 2 (20 V) al nodo 1 (13.33 V), es decir, de mayor a menor potencial: absorbe $5 \cdot 6.667 = 33.33\,\text{W}$.
Entregado neto: $200 - 33.33 = 166.67\,\text{W}$, igual a lo absorbido.

??? example "Código del ejemplo 3.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_1.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_1.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_1.m"
        ```

#### Problema de práctica 3.1: dos nodos con fuentes de corriente opuestas

Se piden las tensiones de nodo de un circuito como el del ejemplo 3.1, con una fuente de 1 A que entra al nodo 1 y una de 4 A que sale del nodo 2 (p. 85).
Respuesta del libro: $v_1 = -2\,\text{V}$, $v_2 = -14\,\text{V}$.

![Circuito del problema de práctica 3.1: fuente de 1 A que inyecta corriente desde tierra en el nodo 1, resistor de 2 Ω del nodo 1 a tierra, resistor de 6 Ω entre los nodos 1 y 2, resistor de 7 Ω del nodo 2 a tierra y fuente de 4 A que saca corriente del nodo 2 hacia tierra.](img/cap03/fig-3-04.png)

*Planteo.*
Los dos nodos superiores, 1 y 2, son las incógnitas; la línea inferior es la referencia.
Al nodo 1 entra 1 A de su fuente; del nodo 2 salen 4 A por la suya, lo que en la convención «resistores salen, fuentes entran» es una corriente de fuente de $-4\,\text{A}$.

*Ecuaciones.*

$$
\begin{aligned}
\text{nodo 1:}\quad & \frac{v_1}{2} + \frac{v_1 - v_2}{6} = 1 \\
\text{nodo 2:}\quad & \frac{v_2 - v_1}{6} + \frac{v_2}{7} = -4
\end{aligned}
$$

Multiplicadas por 6 y por 42 quedan $4v_1 - v_2 = 6$ y $-7v_1 + 13v_2 = -168$.

*Solución.*
De la primera, $v_2 = 4v_1 - 6$; en la segunda, $-7v_1 + 52v_1 - 78 = -168$, es decir $45v_1 = -90$:

$$
v_1 = -2\,\text{V},
\qquad
v_2 = 4(-2) - 6 = -14\,\text{V}
$$

Las dos tensiones son negativas porque la fuente de 4 A saca del nodo 2 más corriente que la que la de 1 A inyecta en el nodo 1: los 3 A de diferencia suben desde tierra por los resistores de 2 Ω y de 7 Ω.

*Verificación (balance de potencia).*
Por el resistor de 2 Ω sube 1 A, por el de 6 Ω pasan $12/6 = 2\,\text{A}$ del nodo 1 al 2 y por el de 7 Ω suben $14/7 = 2\,\text{A}$: al nodo 2 llegan $2 + 2 = 4\,\text{A}$, los que saca la fuente.
Los resistores absorben $2 + 24 + 28 = 54\,\text{W}$.
La fuente de 4 A lleva su corriente de $-14\,\text{V}$ a 0 V y entrega $56\,\text{W}$; la de 1 A lleva la suya de 0 V a $-2\,\text{V}$ y absorbe $2\,\text{W}$.
Entregado neto: $56 - 2 = 54\,\text{W}$.

??? example "Código del problema de práctica 3.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_1.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_1.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_1.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_1.m"
        ```

### Ejemplo 3.2 del libro: tres nodos y una fuente de corriente controlada

Se piden las tensiones de los tres nodos de un circuito alimentado por una fuente de 3 A, en el que una fuente de corriente controlada extrae del nodo 3 el doble de la corriente $i_x$ del resistor de 2 Ω (pp. 86–88).

![Circuito del ejemplo 3.2: fuente de 3 A que inyecta en el nodo 1; resistor de 2 Ω del nodo 1 al nodo 2, recorrido por ix hacia el nodo 2; resistor de 8 Ω del nodo 2 al nodo 3 y de 4 Ω del nodo 1 al nodo 3 por arriba; resistor de 4 Ω del nodo 2 a tierra; fuente de corriente controlada 2ix que saca corriente del nodo 3 hacia tierra.](img/cap03/fig-3-05a.png)

*Planteo.*
Hay tres nodos además de la referencia, así que hay tres incógnitas, $v_1$, $v_2$ y $v_3$, y tres LCK.
La variable de control es la corriente del resistor de 2 Ω en el sentido del nodo 1 al nodo 2:

$$
i_x = \frac{v_1 - v_2}{2}
$$

La fuente controlada lleva $2i_x = v_1 - v_2$ del nodo 3 a la referencia.
No hay fuentes de tensión, de modo que el procedimiento de la sección se aplica sin cambios.

*Ecuaciones.*
En cada nodo, las corrientes de los resistores se escriben como salientes y se igualan a la corriente de fuente que entra; en el nodo 3 la fuente controlada saca corriente, así que entra con signo menos:

$$
\begin{aligned}
\text{nodo 1:}\quad & \frac{v_1 - v_2}{2} + \frac{v_1 - v_3}{4} = 3 \\
\text{nodo 2:}\quad & \frac{v_2 - v_1}{2} + \frac{v_2 - v_3}{8} + \frac{v_2}{4} = 0 \\
\text{nodo 3:}\quad & \frac{v_3 - v_1}{4} + \frac{v_3 - v_2}{8} = -(v_1 - v_2)
\end{aligned}
$$

Se multiplica la primera por 4 y las otras dos por 8, y se pasan las incógnitas a la izquierda.
La tercera queda $6v_1 - 9v_2 + 3v_3 = 0$ y se divide por 3:

$$
\begin{bmatrix} 3 & -2 & -1 \\ -4 & 7 & -1 \\ 2 & -3 & 1 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}
=
\begin{bmatrix} 12 \\ 0 \\ 0 \end{bmatrix}
$$

Es la ecuación (3.2.6) del libro, que llega a ella igualando corrientes entrantes y salientes con un sentido supuesto para cada una.
La matriz no es simétrica: en la tercera fila, los coeficientes de $v_1$ y $v_2$ incluyen el aporte de la fuente controlada, que no tiene contraparte en la tercera columna.

*Solución.*
Por eliminación, la suma de la primera y la tercera ecuación cancela $v_3$ y da $5v_1 - 5v_2 = 12$, es decir $v_1 - v_2 = 2.4$.
La suma de la segunda y la tercera da $-2v_1 + 4v_2 = 0$, es decir $v_1 = 2v_2$.
De las dos, $v_2 = 2.4\,\text{V}$ y $v_1 = 4.8\,\text{V}$; la tercera ecuación da $v_3 = 3v_2 - 2v_1 = -2.4\,\text{V}$.

Por Cramer, con la regla del determinante de 3 × 3:

$$
\begin{aligned}
\Delta &= 21 + 4 - 12 + 14 - 9 - 8 = 10 \\
\Delta_1 &= 12\,(7 \cdot 1 - (-1)(-3)) = 48, \qquad \Delta_2 = 24, \qquad \Delta_3 = -24
\end{aligned}
$$

$$
v_1 = \frac{48}{10} = 4.8\,\text{V},
\qquad
v_2 = \frac{24}{10} = 2.4\,\text{V},
\qquad
v_3 = \frac{-24}{10} = -2.4\,\text{V}
$$

En $\Delta_1$ la primera columna tiene un solo elemento distinto de cero, y el determinante se reduce a ese elemento por el menor de 2 × 2 que lo acompaña; lo mismo ocurre en $\Delta_2$ y $\Delta_3$.
El libro agrega un tercer camino, la inversión de la matriz con MATLAB, con el mismo resultado.

*Verificación.*
La variable de control vale $i_x = (4.8 - 2.4)/2 = 1.2\,\text{A}$ y la fuente controlada lleva $2.4\,\text{A}$.
Las demás corrientes son $1.8\,\text{A}$ del nodo 1 al nodo 3 por el resistor de 4 Ω, $0.6\,\text{A}$ del nodo 2 al nodo 3 por el de 8 Ω y $0.6\,\text{A}$ del nodo 2 a la referencia.
La LCK se cumple en los tres nodos: en el nodo 1 entran 3 A y salen $1.2 + 1.8\,\text{A}$; en el nodo 2 entran $1.2\,\text{A}$ y salen $0.6 + 0.6\,\text{A}$; en el nodo 3 entran $1.8 + 0.6\,\text{A}$ y la fuente controlada retira $2.4\,\text{A}$.

Balance de potencia: la fuente de 3 A eleva su corriente de 0 a 4.8 V y entrega $14.4\,\text{W}$.
La fuente controlada lleva $2.4\,\text{A}$ del nodo 3, a $-2.4\,\text{V}$, a la referencia, es decir, de menor a mayor potencial: entrega $2.4 \cdot 2.4 = 5.76\,\text{W}$.
Los resistores absorben $2.88 + 12.96 + 2.88 + 1.44 = 20.16\,\text{W}$ (2 Ω, 4 Ω entre los nodos 1 y 3, 8 Ω y 4 Ω a la referencia), igual a los $14.4 + 5.76\,\text{W}$ entregados.
La tensión negativa del nodo 3 tiene esa explicación: la fuente controlada retira de ese nodo más corriente de la que los resistores le llevarían si el nodo estuviera a potencial positivo, y el nodo baja hasta que las corrientes se equilibran.

??? example "Código del ejemplo 3.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_2.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_2.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_2.m"
        ```

#### Problema de práctica 3.2: tres nodos y una fuente controlada entre dos de ellos

Se piden las tres tensiones de nodo de un circuito con una fuente de 10 A y una fuente de corriente controlada $4i_x$, donde $i_x$ es la corriente del resistor de 4 Ω (p. 88).
Respuesta del libro: $v_1 = 80\,\text{V}$, $v_2 = -64\,\text{V}$, $v_3 = 156\,\text{V}$.

![Circuito del problema de práctica 3.2: fuente de 10 A que inyecta corriente desde tierra en el nodo 1; resistor de 3 Ω entre los nodos 1 y 2 y de 2 Ω entre los nodos 1 y 3; resistor de 4 Ω del nodo 2 a tierra, con la corriente ix hacia abajo; resistor de 6 Ω del nodo 3 a tierra; fuente controlada 4ix que lleva corriente del nodo 3 al nodo 2.](img/cap03/fig-3-06.png)

*Planteo.*
Las incógnitas son $v_1$, $v_2$ y $v_3$.
La fuente controlada saca $4i_x$ del nodo 3 y la entrega al nodo 2.
Su corriente se expresa con las tensiones de nodo: $i_x = v_2/4$, así que $4i_x = v_2$.

*Ecuaciones.*
LCK en cada nodo, con lo que sale a la izquierda y lo que entra a la derecha:

$$
\begin{aligned}
\text{nodo 1:}\quad & \frac{v_1 - v_2}{3} + \frac{v_1 - v_3}{2} = 10 \\
\text{nodo 2:}\quad & \frac{v_2}{4} = \frac{v_1 - v_2}{3} + v_2 \\
\text{nodo 3:}\quad & \frac{v_3}{6} + v_2 = \frac{v_1 - v_3}{2}
\end{aligned}
$$

Multiplicadas por 6, 12 y 6 y ordenadas: $5v_1 - 2v_2 - 3v_3 = 60$, $4v_1 + 5v_2 = 0$ y $3v_1 - 6v_2 - 4v_3 = 0$.

*Solución.*
La segunda da $v_2 = -0.8\,v_1$.
En la tercera, $3v_1 + 4.8v_1 = 4v_3$, es decir $v_3 = 1.95\,v_1$.
En la primera, $5v_1 + 1.6v_1 - 5.85v_1 = 60$, es decir $0.75\,v_1 = 60$:

$$
v_1 = 80\,\text{V},
\qquad
v_2 = -64\,\text{V},
\qquad
v_3 = 156\,\text{V}
$$

De ahí $i_x = -64/4 = -16\,\text{A}$: la corriente del resistor de 4 Ω sube, y la fuente controlada vale $4i_x = -64\,\text{A}$, es decir, lleva 64 A del nodo 2 al nodo 3.

*Verificación (balance de potencia).*
Los resistores absorben $144^2/3 + 76^2/2 + 64^2/4 + 156^2/6 = 6912 + 2888 + 1024 + 4056 = 14\,880\,\text{W}$.
La fuente de 10 A entrega $10 \cdot 80 = 800\,\text{W}$.
La fuente controlada lleva $4i_x$ de $v_3$ a $v_2$ y entrega $(v_2 - v_3) \cdot 4i_x = (-220)(-64) = 14\,080\,\text{W}$.
Entregado: $800 + 14\,080 = 14\,880\,\text{W}$, igual a lo absorbido.

??? example "Código del problema de práctica 3.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_2.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_2.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_2.m"
        ```

*Libro: sección 3.2, ecuaciones (3.1)–(3.9), figuras 3.1–3.6, ejemplos 3.1–3.2, pp. 82–88.*

## 3.3 Análisis nodal con fuentes de tensión

### Por qué una fuente de tensión requiere un tratamiento aparte

El análisis nodal necesita escribir la corriente de cada rama en función de las tensiones de nodo.
Para un resistor eso es la ley de Ohm; para una fuente de corriente, su valor.
Una fuente de tensión ideal, en cambio, fija la diferencia de tensión entre sus terminales pero deja libre su corriente: la corriente queda determinada por el resto del circuito.
No hay forma de escribirla con las tensiones de nodo, así que la fuente se trata aparte.
En cambio, su tensión aporta una ecuación sin cálculo adicional.
Hay dos casos.

### Caso 1: la fuente toca la referencia

Si la fuente de tensión va de un nodo a la referencia, la tensión de ese nodo es dato: en la figura 3.7, $v_1 = 10\,\text{V}$ (ecuación 3.10).
Ese nodo deja de ser incógnita y **no** se escribe su LCK, que sólo serviría para calcular después la corriente de la fuente.

### Caso 2: la fuente une dos nodos que no son la referencia

Los dos nodos y la fuente se encierran en una superficie, el **supernodo**.
La LCK vale para cualquier superficie cerrada (capítulo 2), y en la frontera del supernodo la corriente desconocida de la fuente no aparece, porque queda toda adentro.
El supernodo da entonces dos ecuaciones en lugar de las dos LCK de sus nodos:

- la LCK sobre la frontera del supernodo;
- la ecuación de restricción de la fuente, $v_a - v_b = V_s$, que se obtiene de la LTK en el lazo formado por la fuente y las dos tensiones de nodo.

El libro lo resume así: un supernodo puede verse como «una superficie cerrada que incluye a la fuente de tensión y sus dos nodos» (p. 89).

![Circuito con un supernodo: fuente de 10 V de tierra al nodo v1; resistor de 2 Ω de v1 a v2 y de 4 Ω de v1 a v3; fuente de 5 V entre v2 (terminal +) y v3; resistor de 8 Ω de v2 a tierra y de 6 Ω de v3 a tierra; una línea de trazos encierra v2, la fuente y v3.](img/cap03/fig-3-07.png)

En la figura 3.7, con $v_1 = 10\,\text{V}$ conocida, el supernodo $\{2, 3\}$ da:

$$
\frac{v_1 - v_2}{2} + \frac{v_1 - v_3}{4} = \frac{v_2}{8} + \frac{v_3}{6}
\tag{3.11b}
$$

$$
v_2 - v_3 = 5
\tag{3.12}
$$

La ecuación (3.11b) es la LCK sobre la línea de trazos: a la izquierda, las corrientes que entran al supernodo por los resistores de 2 Ω y 4 Ω desde el nodo 1; a la derecha, las que salen hacia la referencia por los de 8 Ω y 6 Ω.
La corriente de la fuente de 5 V no figura porque no cruza la línea de trazos.
La ecuación (3.12) es la LTK en el lazo que forman la tensión $v_2$, la fuente y la tensión $v_3$ (figura 3.8 del libro): recorrido en sentido horario desde la referencia, se sube $v_2$, se bajan 5 V en la fuente, cuyo terminal $+$ está en el nodo 2, y se baja $v_3$, de modo que $-v_2 + 5 + v_3 = 0$.

Resolviendo, $v_2 = 9.2\,\text{V}$ y $v_3 = 4.2\,\text{V}$ (cálculo propio; el libro deja planteado el sistema).
Los pasos son: se reemplaza $v_1 = 10$ en (3.11b) y se multiplica por 24, lo que da $12(10 - v_2) + 6(10 - v_3) = 3v_2 + 4v_3$, es decir $15v_2 + 10v_3 = 180$; con $v_3 = v_2 - 5$ queda $25v_2 = 230$.
Comprobación: entran al supernodo $0.4 + 1.45 = 1.85\,\text{A}$ y salen $1.15 + 0.7 = 1.85\,\text{A}$.

La corriente de la fuente de 5 V, que el método dejó de lado, se calcula al final con la LCK de uno solo de sus nodos.
En el nodo 2 entran $0.4\,\text{A}$ por el resistor de 2 Ω y salen $1.15\,\text{A}$ por el de 8 Ω; la diferencia, $0.75\,\text{A}$, llega por la fuente desde el nodo 3.
El nodo 3 lo confirma: recibe $1.45\,\text{A}$, entrega $0.7\,\text{A}$ al resistor de 6 Ω y los $0.75\,\text{A}$ restantes van a la fuente.
Esa corriente sale por el terminal $+$ de la fuente de 5 V, que entrega $3.75\,\text{W}$; la de 10 V entrega $10 \cdot 1.85 = 18.5\,\text{W}$, y los resistores absorben $0.32 + 8.41 + 10.58 + 2.94 = 22.25\,\text{W}$ (2 Ω, 4 Ω, 8 Ω y 6 Ω).

El recuento de ecuaciones explica por qué el sistema queda determinado.
El circuito tiene tres nodos con incógnita y, sin fuentes de tensión, pediría tres LCK.
La fuente de 10 V reemplaza la LCK del nodo 1 por $v_1 = 10$; la de 5 V reemplaza las LCK de los nodos 2 y 3 por una LCK de supernodo y una restricción.
Siguen siendo tres ecuaciones para tres incógnitas, pero sólo una de ellas es una LCK con varios términos.

El libro resume el supernodo en tres propiedades (p. 89): la fuente aporta la ecuación de restricción, el supernodo no tiene tensión propia y hacen falta las dos leyes, la LCK sobre el contorno y la LTK para la restricción.
Con más detalle, conviene recordar:

- no existe «la tensión del supernodo»: cada uno de sus nodos sigue teniendo la suya, y la fuente fija la diferencia entre ellas;
- al juntar dos LCK en una se pierde una ecuación, y la ecuación de la fuente la repone: el sistema queda cuadrado;
- un elemento conectado en paralelo con la fuente queda dentro del supernodo y no influye en las tensiones de nodo (sí en la corriente de la fuente);
- un supernodo puede abarcar más de dos nodos si hay varias fuentes de tensión encadenadas;
- la fuente puede ser dependiente: la restricción se escribe igual, con la variable de control expresada en tensiones de nodo.

!!! note "Supernodo y análisis nodal modificado"
    Otra forma de tratar la fuente es agregar su corriente $i_V$ como incógnita, escribir la LCK en cada uno de sus dos nodos (con $i_V$ en ambas, con signos opuestos) y sumar la ecuación de la fuente.
    Al sumar las dos LCK, $i_V$ se cancela y queda exactamente la ecuación del supernodo.
    Esa es la formulación que usan los simuladores (análisis nodal modificado) y la de la página de [ejercicios resueltos](../exercises/sadiku-cap03.md), donde el ejemplo 3.3 del libro (p. 90) está resuelto así: $v_1 = -7.333\,\text{V}$, $v_2 = -5.333\,\text{V}$.

### Ejemplo 3.3 del libro: un supernodo con un resistor en paralelo

Se piden las dos tensiones de nodo de un circuito con dos fuentes de corriente, de 2 A y 7 A, y una fuente de 2 V que une los dos nodos, con un resistor de 10 Ω en paralelo con ella (p. 90).

![Circuito del ejemplo 3.3: fuente de 2 A que inyecta en el nodo v1 y fuente de 7 A que saca corriente del nodo v2 hacia tierra; resistores de 2 Ω de v1 a tierra y de 4 Ω de v2 a tierra; fuente de 2 V entre v1 y v2 con el terminal + en v2, y un resistor de 10 Ω en paralelo con ella por arriba.](img/cap03/fig-3-09.png)

*Planteo.*
La fuente de 2 V une dos nodos que no son la referencia: los nodos 1 y 2, la fuente y el resistor de 10 Ω forman un supernodo.
El resistor de 10 Ω queda dentro del contorno, porque sus dos extremos están en nodos del supernodo, y su corriente no cruza la frontera.
Hay dos incógnitas, $v_1$ y $v_2$, y dos ecuaciones: la LCK del supernodo y la restricción de la fuente.

*Ecuaciones.*
Por la frontera del supernodo entran los 2 A de la primera fuente y salen los 7 A de la segunda y las corrientes de los resistores de 2 Ω y 4 Ω hacia la referencia:

$$
2 = \frac{v_1}{2} + \frac{v_2}{4} + 7
\quad\Rightarrow\quad
2v_1 + v_2 = -20
$$

El terminal $+$ de la fuente está en el nodo 2, así que la restricción es

$$
v_2 - v_1 = 2
$$

*Solución.*
Al reemplazar $v_2 = v_1 + 2$ en la LCK queda $3v_1 + 2 = -20$:

$$
v_1 = -\frac{22}{3} = -7.333\,\text{V},
\qquad
v_2 = v_1 + 2 = -5.333\,\text{V}
$$

Las dos tensiones resultan negativas porque las fuentes de corriente retiran del supernodo, en total, 5 A, que llegan desde la referencia por los resistores de 2 Ω y 4 Ω.

*Verificación.*
Por el resistor de 2 Ω suben $3.667\,\text{A}$ desde la referencia y por el de 4 Ω suben $1.333\,\text{A}$: en total 5 A, los que el supernodo pierde por las fuentes ($7 - 2$).
Las corrientes internas del supernodo se obtienen con la LCK de un nodo.
Por el resistor de 10 Ω circulan $2/10 = 0.2\,\text{A}$ del nodo 2 al nodo 1.
Al nodo 1 llegan entonces $2 + 0.2 + 3.667 = 5.867\,\text{A}$, que sólo pueden salir por la fuente de 2 V hacia el nodo 2; en el nodo 2 esos $5.867\,\text{A}$ más los $1.333\,\text{A}$ del resistor de 4 Ω igualan los $7 + 0.2\,\text{A}$ que salen.

Balance de potencia: la fuente de 2 V, con $5.867\,\text{A}$ saliendo por su terminal $+$, entrega $11.73\,\text{W}$.
La fuente de 7 A lleva su corriente del nodo 2, a $-5.333\,\text{V}$, a la referencia, de menor a mayor potencial, y entrega $37.33\,\text{W}$.
La de 2 A lleva su corriente de la referencia al nodo 1, a $-7.333\,\text{V}$, de mayor a menor potencial, y absorbe $14.67\,\text{W}$.
Los resistores absorben $26.89 + 7.11 + 0.4 = 34.4\,\text{W}$ (2 Ω, 4 Ω y 10 Ω), igual a $11.73 + 37.33 - 14.67\,\text{W}$.

Si el resistor de 10 Ω se cambia por otro, o se retira, $v_1$ y $v_2$ no se modifican: cambia sólo el reparto de corriente entre el resistor y la fuente dentro del supernodo.
Con el análisis nodal modificado de la nota anterior, la corriente de la fuente resulta directamente como tercera incógnita; así lo resuelve el código que sigue.

??? example "Código del ejemplo 3.3"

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

!!! warning "Errata del libro"
    (3.3.2), p. 90, dice $-v_1 - 2 + v_2 = 7$; debe decir $-v_1 - 2 + v_2 = 0$, porque ese lazo sólo contiene la fuente de 2 V y las dos tensiones de nodo, y la suma de tensiones en un lazo es cero.

La conclusión que el libro saca de esa línea, $v_2 = v_1 + 2$, ya corresponde a la ecuación correcta.

#### Problema de práctica 3.3: un supernodo entre dos ramas a tierra

Se piden la tensión $v$ del resistor de 3 Ω y la corriente $i$ del resistor de 2 Ω en un circuito con una fuente de 7 V y una fuente de 3 V entre dos nodos (p. 90).
Respuesta del libro: $v = -0.2\,\text{V}$, $i = 1.4\,\text{A}$.

![Circuito del problema de práctica 3.3: fuente de 7 V a la izquierda, con el terminal + arriba, y resistor de 4 Ω hasta un nodo con un resistor de 3 Ω a tierra, cuya tensión es v; de ese nodo, una fuente de 3 V con el terminal + a la derecha hasta otro nodo, del que bajan un resistor de 2 Ω, con la corriente i hacia abajo, y uno de 6 Ω.](img/cap03/fig-3-11.png)

*Planteo.*
Con la referencia en la línea inferior, el terminal $+$ de la fuente de 7 V está a 7 V.
Sean $v_a = v$ la tensión del nodo del resistor de 3 Ω y $v_b$ la del nodo de los resistores de 2 Ω y 6 Ω.
La fuente de 3 V une $a$ y $b$, ninguno en la referencia: forman un supernodo, con el terminal $+$ en $b$.
Quedan dos incógnitas, $v_a$ y $v_b$, con la LCK del supernodo y la restricción de la fuente.

*Ecuaciones.*
Por la frontera del supernodo salen las corrientes de los cuatro resistores; no entra ninguna fuente de corriente:

$$
\frac{v_a - 7}{4} + \frac{v_a}{3} + \frac{v_b}{2} + \frac{v_b}{6} = 0,
\qquad
v_b - v_a = 3
$$

Multiplicada por 12, la primera queda $7v_a + 8v_b = 21$.

*Solución.*
Con $v_b = v_a + 3$: $7v_a + 8v_a + 24 = 21$, es decir $15v_a = -3$:

$$
v = v_a = -0.2\,\text{V},
\qquad
v_b = 2.8\,\text{V},
\qquad
i = \frac{v_b}{2} = 1.4\,\text{A}
$$

*Verificación (análisis de lazo y balance de potencia).*
Con tres lazos horarios, $i_1$ (fuente de 7 V, 4 Ω, 3 Ω), $i_2$ (3 Ω, fuente de 3 V, 2 Ω) e $i_3$ (2 Ω, 6 Ω), y la fuente de 3 V recorrida de $-$ a $+$ en el lazo 2:

$$
\begin{bmatrix} 7 & -3 & 0 \\ -3 & 5 & -2 \\ 0 & -2 & 8 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 7 \\ 3 \\ 0 \end{bmatrix}
\quad\Rightarrow\quad
i_1 = 1.8\,\text{A},\;\; i_2 = 1.8667\,\text{A},\;\; i_3 = 0.4667\,\text{A}
$$

De ahí $v = 3(i_1 - i_2) = -0.2\,\text{V}$ e $i = i_2 - i_3 = 1.4\,\text{A}$, como por el método nodal.
La fuente de 7 V entrega $7 \cdot 1.8 = 12.6\,\text{W}$ y la de 3 V, con $i_2 = 1.8667\,\text{A}$ saliendo por su terminal $+$, $5.6\,\text{W}$.
Los resistores absorben $12.96 + 0.0133 + 3.92 + 1.3067 = 18.2\,\text{W}$ (4 Ω, 3 Ω, 2 Ω y 6 Ω), igual a $12.6 + 5.6\,\text{W}$.

??? example "Código del problema de práctica 3.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_3.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_3.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_3.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_3.m"
        ```

### Ejemplo 3.4 del libro: dos supernodos y una fuente controlada

Cuatro nodos, una fuente de 20 V entre los nodos 1 y 2 y una fuente controlada de valor $3v_x$ entre los nodos 3 y 4, donde $v_x$ es la tensión del resistor de 3 Ω que une los nodos 1 y 4; se piden las cuatro tensiones de nodo (pp. 91–92).

![Circuito del ejemplo 3.4: fuente de 20 V entre los nodos 1 (terminal +) y 2; fuente controlada 3vx entre los nodos 3 (terminal +) y 4; resistor de 3 Ω entre los nodos 1 y 4 con tensión vx positiva en el nodo 1; resistor de 6 Ω entre los nodos 2 y 3; fuente de 10 A que inyecta en el nodo 2; resistores a tierra de 2 Ω en el nodo 1, 4 Ω en el nodo 3 y 1 Ω en el nodo 4; líneas de trazos encierran los supernodos 1-2 y 3-4.](img/cap03/fig-3-12.png)

*Planteo.*
El libro escribe las dos LCK de supernodo y las restricciones, y resuelve un sistema de tres incógnitas por Cramer.
Aquí se usa otra estrategia: las dos restricciones permiten escribir $v_2$ y $v_3$ en función de $v_1$ y $v_4$, y el problema queda con dos incógnitas.

- Fuente de 20 V: $v_1 - v_2 = 20$, es decir $v_2 = v_1 - 20$.
- Fuente controlada: $v_3 - v_4 = 3v_x = 3(v_1 - v_4)$, es decir $v_3 = 3v_1 - 2v_4$.

Con esto, la tensión del resistor de 6 Ω es $v_3 - v_2 = 2(v_1 - v_4) + 20$, y su corriente del nodo 3 al nodo 2 es $\dfrac{v_1 - v_4}{3} + \dfrac{10}{3}$.

*Solución.*
LCK en el supernodo $\{1, 2\}$: entran la fuente de 10 A y la corriente del resistor de 6 Ω; salen la del resistor de 3 Ω y la del de 2 Ω.

$$
\frac{v_1 - v_4}{3} + \frac{10}{3} + 10 = \frac{v_1 - v_4}{3} + \frac{v_1}{2}
\quad\Rightarrow\quad
\frac{v_1}{2} = \frac{40}{3}
\quad\Rightarrow\quad
v_1 = 26.67\,\text{V}
$$

El término del resistor de 3 Ω se cancela, y $v_1$ se obtiene sin resolver ningún sistema.
LCK en el supernodo $\{3, 4\}$: entra la corriente del resistor de 3 Ω; salen la del de 6 Ω, la del de 4 Ω y la del de 1 Ω.

$$
\frac{v_1 - v_4}{3} = \frac{v_1 - v_4}{3} + \frac{10}{3} + \frac{3v_1 - 2v_4}{4} + v_4
\quad\Rightarrow\quad
\frac{v_4}{2} = -\frac{10}{3} - \frac{3v_1}{4}
\quad\Rightarrow\quad
v_4 = -46.67\,\text{V}
$$

Entonces $v_2 = v_1 - 20 = 6.667\,\text{V}$, $v_x = v_1 - v_4 = 73.33\,\text{V}$ y $v_3 = 3v_1 - 2v_4 = 173.33\,\text{V}$, como en el libro.

*El camino del libro.*
El libro conserva las cuatro tensiones como incógnitas hasta el final.
Las dos LCK de supernodo, sin reemplazar nada, son $5v_1 + v_2 - v_3 - 2v_4 = 60$ y $4v_1 + 2v_2 - 5v_3 - 16v_4 = 0$ (ecuaciones 3.4.1 y 3.4.2); las restricciones, $v_1 - v_2 = 20$ y $3v_1 - v_3 - 2v_4 = 0$ (3.4.3 y 3.4.4).
Después elimina $v_2$ con la primera restricción y resuelve por Cramer el sistema de 3 × 3 que queda:

$$
\begin{bmatrix} 3 & -1 & -2 \\ 6 & -1 & -2 \\ 6 & -5 & -16 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_3 \\ v_4 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 80 \\ 40 \end{bmatrix},
\qquad
\Delta = -18,\;\; \Delta_1 = -480,\;\; \Delta_3 = -3120,\;\; \Delta_4 = 840
$$

Los cocientes dan los mismos valores: $-480/(-18) = 26.67$, $-3120/(-18) = 173.33$ y $840/(-18) = -46.67$.
Los dos caminos usan las mismas cuatro ecuaciones; la diferencia está en el orden: aplicar las restricciones antes de escribir las LCK reduce el sistema de 3 × 3 a dos ecuaciones que se resuelven una después de la otra.

*Verificación.*
La LTK en el lazo que recorre el resistor de 3 Ω, la fuente controlada, el resistor de 6 Ω y la fuente de 20 V (la ecuación 3.4.5 del libro, que no se usó) da $-2v_1 - v_2 + v_3 + 2v_4 = 20$: se cumple.
El libro señala que esa quinta ecuación es redundante: con dos supernodos alcanzan dos LCK y dos restricciones, y cualquier otra LTK entre los mismos nodos se cumple sola, porque las tensiones de nodo satisfacen la LTK en todo lazo.

Para el balance de potencia hacen falta las corrientes.
Por el resistor de 3 Ω circulan $73.33/3 = 24.44\,\text{A}$ del nodo 1 al nodo 4; por el de 6 Ω, $(173.33 - 6.667)/6 = 27.78\,\text{A}$ del nodo 3 al nodo 2; por los de 2 Ω y 4 Ω bajan $13.33\,\text{A}$ y $43.33\,\text{A}$, y por el de 1 Ω suben $46.67\,\text{A}$ desde la referencia.
La LCK del nodo 1 da la corriente de la fuente de 20 V: $24.44 + 13.33 = 37.78\,\text{A}$ salen por su terminal $+$.
La del nodo 3 da la de la fuente controlada: $27.78 + 43.33 = 71.11\,\text{A}$ salen por su terminal $+$, con una tensión de $3v_x = 220\,\text{V}$.
Balance de potencia: la fuente de 20 V entrega $755.6\,\text{W}$, la controlada $15\,644\,\text{W}$ y la de 10 A $66.7\,\text{W}$; los cinco resistores absorben $16\,467\,\text{W}$.
Las potencias son grandes porque la fuente controlada tiene ganancia 3 sobre una tensión de 73 V.

??? example "Código del ejemplo 3.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_4.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_4.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_4.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 3.4, p. 92, dice $v_2 = v_1$ «con base en la ecuación (3.4.3)»; debe decir $v_2 = v_1 - 20$, porque (3.4.3) es $v_1 - v_2 = 20$, la tensión de la fuente de 20 V.

Las ecuaciones (3.4.6) y (3.4.7) que siguen ya están calculadas con la sustitución correcta.

#### Problema de práctica 3.4: un supernodo de tres nodos

Se piden las tres tensiones de nodo, por análisis nodal, de un circuito con una fuente de 10 V entre los nodos 1 y 2 y una fuente de tensión controlada $5i$ entre los nodos 2 y 3, donde $i$ es la corriente del resistor de 2 Ω (p. 93).
Respuesta del libro: $v_1 = 3.043\,\text{V}$, $v_2 = -6.956\,\text{V}$, $v_3 = 0.6522\,\text{V}$.

![Circuito del problema de práctica 3.4: fuente de 10 V del nodo v1 (terminal +) al nodo v2; fuente controlada 5i del nodo v2 (terminal −) al nodo v3 (terminal +); resistor de 6 Ω entre v1 y v3 por arriba; a tierra, 2 Ω en v1 con la corriente i hacia abajo, 4 Ω en v2 y 3 Ω en v3.](img/cap03/fig-3-14.png)

*Planteo.*
Las dos fuentes de tensión están encadenadas: la de 10 V une los nodos 1 y 2, y la controlada, los nodos 2 y 3.
Los tres nodos forman un único supernodo (el libro cita este circuito como ejemplo de ese caso, p. 89), con una LCK y dos restricciones.
El resistor de 6 Ω une dos nodos del supernodo: queda dentro del contorno y no aparece en la LCK.
La variable de control es $i = v_1/2$, la corriente que baja por el resistor de 2 Ω.

*Ecuaciones.*

$$
\begin{aligned}
\text{supernodo:}\quad & \frac{v_1}{2} + \frac{v_2}{4} + \frac{v_3}{3} = 0 \\
\text{fuente de 10 V:}\quad & v_1 - v_2 = 10 \\
\text{fuente controlada:}\quad & v_3 - v_2 = 5i = 2.5\,v_1
\end{aligned}
$$

*Solución.*
Las restricciones dan $v_2 = v_1 - 10$ y $v_3 = v_2 + 2.5v_1 = 3.5v_1 - 10$.
En la LCK multiplicada por 12, $6v_1 + 3(v_1 - 10) + 4(3.5v_1 - 10) = 0$, es decir $23v_1 = 70$:

$$
v_1 = \frac{70}{23} = 3.0435\,\text{V},
\qquad
v_2 = -6.9565\,\text{V},
\qquad
v_3 = 0.6522\,\text{V}
$$

Redondeado a cuatro cifras, $v_2 = -6.957\,\text{V}$; el libro escribe $-6.956$, con la última cifra truncada.

*Verificación (corrientes y balance de potencia).*
La corriente de control es $i = 1.5217\,\text{A}$, y la fuente controlada vale $5i = 7.6087\,\text{V} = v_3 - v_2$.
Por el resistor de 6 Ω circulan $(v_1 - v_3)/6 = 0.3986\,\text{A}$ del nodo 1 al nodo 3; por el de 4 Ω suben $1.7391\,\text{A}$ y por el de 3 Ω bajan $0.2174\,\text{A}$.
La LCK del nodo 1 da la corriente de la fuente de 10 V: salen por su terminal $+$ $1.5217 + 0.3986 = 1.9203\,\text{A}$, que entrega $19.2029\,\text{W}$.
La del nodo 3 da la de la fuente controlada: llegan $0.3986\,\text{A}$ por el resistor de 6 Ω y bajan $0.2174\,\text{A}$, de modo que $0.1812\,\text{A}$ entran por su terminal $+$ y la fuente absorbe $7.6087 \cdot 0.18116 = 1.3784\,\text{W}$.
En el nodo 2 se cumple la LCK: llegan $1.7391\,\text{A}$ desde la referencia y $0.1812\,\text{A}$ de la fuente controlada, y los $1.9203\,\text{A}$ salen por la fuente de 10 V.
Los resistores absorben $4.6314 + 12.0983 + 0.1418 + 0.9531 = 17.825\,\text{W}$ (2 Ω, 4 Ω, 3 Ω y 6 Ω), igual a $19.2029 - 1.3784\,\text{W}$.

??? example "Código del problema de práctica 3.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_4.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_4.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_4.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_4.m"
        ```

*Libro: sección 3.3, ecuaciones (3.10)–(3.12), figuras 3.7–3.14, ejemplos 3.3–3.4, pp. 88–93.*

## 3.4 Análisis de lazo

### Circuitos planos y mallas

El análisis de lazo es el dual del nodal: usa corrientes como incógnitas y escribe la LTK.
Tiene una restricción que el nodal no tiene: sólo sirve para circuitos **planos**, los que admiten algún dibujo sin ramas que se crucen.
Un dibujo con cruces puede corresponder a un circuito plano si existe otro dibujo sin cruces (figura 3.15 del libro); pero hay circuitos en los que ningún dibujo evita los cruces.

![Circuito no plano: trece resistores dispuestos como las aristas de un cubo con diagonales, alimentados por una fuente de 5 A; no hay forma de dibujarlo sin ramas que se crucen.](img/cap03/fig-3-16.png)

En un circuito plano dibujado sin cruces, las ramas dividen el plano en ventanas.
Cada ventana es una **malla**: un lazo en cuyo interior no queda ninguna rama.
El número de mallas es el de lazos independientes del capítulo 2, $l = b - n + 1$.
El libro usa «lazo» y «malla» casi como sinónimos (lo explica una nota al margen de la p. 94): llama al método análisis de lazo y numera las mallas como lazo 1, lazo 2, etc.; estos apuntes hacen lo mismo.

### Corrientes de lazo

A cada malla se le asigna una **corriente de lazo** que circula por todo su borde, por convención en sentido horario.
Las corrientes de rama se obtienen de ellas:

- una rama que pertenece a un solo lazo (en el borde exterior) lleva la corriente de ese lazo;
- una rama compartida por dos lazos lleva la diferencia de las dos corrientes de lazo.

Es el razonamiento dual del de la sección 3.2.
Cada corriente de lazo entra a cada nodo que atraviesa y sale de él, así que **la LCK se cumple automáticamente**.
Sólo falta imponer la LTK, una ecuación por lazo.

!!! tip "Procedimiento del análisis de lazo (circuitos sin fuentes de corriente)"
    1. Dibujar una corriente horaria en cada ventana: $i_1, \dots, i_l$.
    2. Para cada lazo $k$: sumar $R\,i_k$ por cada resistor que es sólo de $k$ y $R\,(i_k - i_j)$ por cada resistor que comparte con el lazo $j$, e igualar esa suma a la subida neta de tensión de las fuentes al dar la vuelta al lazo.
    3. Ordenar las $l$ ecuaciones por incógnita, en la forma $\mathbf{R}\,\mathbf{i} = \mathbf{v}$, y resolver.

![Circuito con dos mallas: fuente V1 a la izquierda, R1 arriba a la izquierda, R3 en la rama central compartida, R2 arriba a la derecha y fuente V2 a la derecha; corrientes de lazo i1 e i2 en sentido horario y corrientes de rama I1, I2, I3; nodos a a f.](img/cap03/fig-3-17.png)

En la figura 3.17, recorriendo cada lazo en sentido horario:

$$
-V_1 + R_1 i_1 + R_3 (i_1 - i_2) = 0
\quad\Rightarrow\quad
(R_1 + R_3)\,i_1 - R_3\,i_2 = V_1
\tag{3.13}
$$

$$
R_2 i_2 + V_2 + R_3 (i_2 - i_1) = 0
\quad\Rightarrow\quad
-R_3\,i_1 + (R_2 + R_3)\,i_2 = -V_2
\tag{3.14}
$$

$$
\begin{bmatrix} R_1 + R_3 & -R_3 \\ -R_3 & R_2 + R_3 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
=
\begin{bmatrix} V_1 \\ -V_2 \end{bmatrix}
\tag{3.15}
$$

Las corrientes de rama son $I_1 = i_1$, $I_2 = i_2$ e $I_3 = i_1 - i_2$ (ecuación 3.16).
El libro reserva la minúscula $i$ para corrientes de lazo y la mayúscula $I$ para corrientes de rama; conviene mantener esa distinción, porque una corriente de lazo en una rama compartida no es una corriente que se pueda medir.

La matriz (3.15) tiene la estructura dual de (3.9): en la diagonal, la resistencia total de cada lazo; fuera de ella, la resistencia compartida con signo menos; a la derecha, las subidas de tensión de las fuentes en el sentido del lazo.
En el lazo 2 la fuente $V_2$ aparece con signo menos porque la corriente horaria entra por su terminal $+$: es una caída, no una subida.

### Cómo se escribe cada término de la LTK

Las ecuaciones (3.13) y (3.14) siguen una regla de signos única: al recorrer el lazo en el sentido de su corriente, cada tensión se anota con el signo del terminal por el que se entra al elemento.

- Un resistor propio del lazo $k$ se recorre en el sentido de $i_k$: por la convención pasiva se entra por su terminal $+$ y aporta $+R\,i_k$.
- Un resistor compartido con el lazo $j$ lleva, en el sentido del recorrido, la corriente neta $i_k - i_j$, porque las dos corrientes horarias pasan por la rama común en sentidos opuestos: aporta $+R\,(i_k - i_j)$.
- Una fuente de tensión aporta su valor con signo $+$ si se entra por su terminal $+$ (caída) y con signo $-$ si se entra por el $-$ (subida).

En la figura 3.17, el lazo 1 se recorre de $f$ a $a$ por la fuente $V_1$, entrando por su terminal $-$: de ahí el término $-V_1$.
El resistor $R_3$ aparece en las dos ecuaciones, como $R_3 (i_1 - i_2)$ en el lazo 1 y como $R_3 (i_2 - i_1)$ en el lazo 2: es la misma tensión con los signos que corresponden a cada sentido de recorrido.

### Lazos que no son mallas y sentido de las corrientes

En la figura 3.17 los recorridos $abefa$ y $bcdeb$ son mallas; el contorno exterior $abcdefa$ es un lazo, pero no una malla, porque encierra la rama central.
La LTK vale igual en ese lazo, y su ecuación no es nueva: es la suma de (3.13) y (3.14), en la que los términos de $R_3$ se cancelan,

$$
-V_1 + R_1 i_1 + R_2 i_2 + V_2 = 0
$$

Por eso alcanza con las mallas: son $l = b - n + 1$ lazos independientes, y cualquier otro lazo del circuito es combinación de ellas.
En la figura 3.17 hay cinco ramas (dos fuentes y tres resistores) y cuatro nodos (la unión de $V_1$ con $R_1$, el nodo $b$, la unión de $R_2$ con $V_2$ y la línea inferior), así que $l = 5 - 4 + 1 = 2$.

El sentido horario es una convención, no una condición del método.
Si la corriente del lazo 2 se dibuja antihoraria, y se la llama $j_2$, en la rama central las dos corrientes bajan juntas y la LTK de cada lazo, recorrido en el sentido de su corriente, es

$$
(R_1 + R_3)\,i_1 + R_3\,j_2 = V_1,
\qquad
R_3\,i_1 + (R_2 + R_3)\,j_2 = V_2
$$

La solución describe las mismas corrientes de rama, con $j_2 = -i_2$, pero los términos fuera de la diagonal cambiaron de signo.
La regla «la resistencia compartida va con signo menos» depende entonces de que las dos corrientes tengan el mismo sentido de giro; ese es el motivo de tomar todas horarias.

El sistema (3.15) se resuelve en forma simbólica con Cramer.
Con $\Delta = (R_1 + R_3)(R_2 + R_3) - R_3^2 = R_1 R_2 + R_1 R_3 + R_2 R_3$,

$$
i_1 = \frac{(R_2 + R_3)\,V_1 - R_3\,V_2}{\Delta},
\qquad
i_2 = \frac{R_3\,V_1 - (R_1 + R_3)\,V_2}{\Delta}
$$

Las fórmulas muestran dos casos límite.
Con $R_3 \to \infty$ (rama central abierta) las dos corrientes tienden a $(V_1 - V_2)/(R_1 + R_2)$, la de un único lazo.
Con $R_3 = 0$ (rama central en cortocircuito) quedan $i_1 = V_1/R_1$ e $i_2 = -V_2/R_2$: cada fuente alimenta su resistor sin influir en la otra.

### Ejemplo 3.5 del libro: dos lazos y una fuente en la rama compartida

Se piden las tres corrientes de rama de un circuito de dos lazos con una fuente de 15 V en la rama izquierda y una de 10 V, en serie con un resistor de 10 Ω, en la rama central (pp. 95–96).

![Circuito del ejemplo 3.5: fuente de 15 V a la izquierda con el terminal + arriba; resistor de 5 Ω arriba a la izquierda, con la corriente I1; rama central con un resistor de 10 Ω y, debajo, una fuente de 10 V con el terminal + arriba, recorrida por I3 hacia abajo; resistor de 6 Ω arriba a la derecha, con I2, y de 4 Ω en la rama derecha; corrientes de lazo i1 e i2 en sentido horario.](img/cap03/fig-3-18.png)

*Planteo.*
El circuito es plano y tiene dos ventanas, con corrientes de lazo $i_1$ e $i_2$ en sentido horario.
No hay fuentes de corriente, de modo que se escribe una LTK por lazo.
Las corrientes pedidas se obtienen después con (3.16): $I_1 = i_1$ por el resistor de 5 Ω, $I_2 = i_2$ por el de 6 Ω e $I_3 = i_1 - i_2$ hacia abajo por la rama central.

*Ecuaciones.*
El lazo 1 sube por la fuente de 15 V (se entra por su terminal $-$), pasa por el resistor de 5 Ω y baja por la rama central, donde atraviesa el resistor de 10 Ω con la corriente $i_1 - i_2$ y entra a la fuente de 10 V por su terminal $+$:

$$
-15 + 5\,i_1 + 10\,(i_1 - i_2) + 10 = 0
\quad\Rightarrow\quad
15\,i_1 - 10\,i_2 = 5
$$

El lazo 2 pasa por los resistores de 6 Ω y 4 Ω y sube por la rama central, donde entra a la fuente de 10 V por su terminal $-$ y atraviesa el resistor de 10 Ω con la corriente $i_2 - i_1$:

$$
6\,i_2 + 4\,i_2 + 10\,(i_2 - i_1) - 10 = 0
\quad\Rightarrow\quad
-10\,i_1 + 20\,i_2 = 10
$$

Divididas por 5 y por 10 son las ecuaciones (3.5.1) y (3.5.2) del libro, $3i_1 - 2i_2 = 1$ e $i_1 = 2i_2 - 1$.
La fuente de 10 V figura en las dos ecuaciones, con signos opuestos, porque cada lazo la recorre en un sentido distinto.

*Solución.*
Por sustitución, $3(2i_2 - 1) - 2i_2 = 1$ da $4i_2 = 4$:

$$
i_2 = 1\,\text{A},
\qquad
i_1 = 2i_2 - 1 = 1\,\text{A}
$$

Por Cramer, con el sistema $3i_1 - 2i_2 = 1$, $-i_1 + 2i_2 = 1$: $\Delta = 6 - 2 = 4$, $\Delta_1 = 2 + 2 = 4$ y $\Delta_2 = 3 + 1 = 4$, y los dos cocientes valen 1.
Las corrientes de rama son

$$
I_1 = 1\,\text{A},
\qquad
I_2 = 1\,\text{A},
\qquad
I_3 = i_1 - i_2 = 0
$$

*Verificación.*
Por análisis nodal alcanza una ecuación.
Con la referencia en la línea inferior, sea $v$ la tensión del nodo superior central, donde se unen los resistores de 5 Ω, 10 Ω y 6 Ω.
El extremo izquierdo del resistor de 5 Ω está a 15 V, el extremo inferior del de 10 Ω está a 10 V, y los resistores de 6 Ω y 4 Ω, en serie, unen el nodo con la referencia:

$$
\frac{v - 15}{5} + \frac{v - 10}{10} + \frac{v}{6 + 4} = 0
\quad\Rightarrow\quad
0.4\,v = 4
\quad\Rightarrow\quad
v = 10\,\text{V}
$$

Entonces $I_1 = (15 - 10)/5 = 1\,\text{A}$, $I_2 = 10/10 = 1\,\text{A}$ e $I_3 = (10 - 10)/10 = 0$: coincide.
El resultado $I_3 = 0$ tiene una lectura directa: el nodo central queda a 10 V, la misma tensión de la fuente de la rama central, y sin diferencia de tensión el resistor de 10 Ω no conduce.
Balance de potencia: la fuente de 15 V entrega $15 \cdot 1 = 15\,\text{W}$ y la de 10 V, sin corriente, no entrega ni absorbe; los resistores de 5 Ω, 6 Ω y 4 Ω absorben $5 + 6 + 4 = 15\,\text{W}$.

??? example "Código del ejemplo 3.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_5.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_5.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_5.m"
        ```

!!! warning "Error típico"
    Escribir $R\,(i_j - i_k)$ en la ecuación del lazo $k$.
    En el lazo que se está recorriendo, su propia corriente va siempre primero: $R\,(i_k - i_j)$.

#### Problema de práctica 3.5: dos mallas con una fuente en cada una

Se piden las corrientes de malla $i_1$ e $i_2$ de un circuito de dos mallas con una fuente de 12 V en la izquierda, una de 8 V en la derecha y un resistor de 12 Ω en la rama común (p. 96).
Respuesta del libro: $i_1 = \tfrac{2}{3}\,\text{A}$, $i_2 = 0\,\text{A}$.

![Circuito del problema de práctica 3.5: malla izquierda con la fuente de 12 V (terminal + arriba), un resistor de 2 Ω arriba y uno de 4 Ω abajo; malla derecha con un resistor de 9 Ω arriba, la fuente de 8 V (terminal + arriba) a la derecha y un resistor de 3 Ω abajo; resistor de 12 Ω en la rama común; corrientes de malla i1 e i2 en sentido horario.](img/cap03/fig-3-19.png)

*Planteo.*
Dos mallas, dos incógnitas; las dos corrientes son horarias.
En la rama común, el resistor de 12 Ω, $i_1$ baja e $i_2$ sube.
La malla 1 recorre la fuente de 12 V de $-$ a $+$ (una subida); la malla 2 recorre la de 8 V de $+$ a $-$ (una caída).

*Ecuaciones.*

$$
\begin{aligned}
\text{malla 1:}\quad & -12 + 2i_1 + 12(i_1 - i_2) + 4i_1 = 0 \\
\text{malla 2:}\quad & 9i_2 + 8 + 3i_2 + 12(i_2 - i_1) = 0
\end{aligned}
$$

Ordenadas: $18i_1 - 12i_2 = 12$ y $-12i_1 + 24i_2 = -8$, o, divididas por 2 y por 4, $3i_1 - 2i_2 = 2$ y $-3i_1 + 6i_2 = -2$.

*Solución.*
La suma de las dos últimas cancela $i_1$ y deja $4i_2 = 0$:

$$
i_2 = 0\,\text{A},
\qquad
i_1 = \frac{2}{3} = 0.6667\,\text{A}
$$

La malla 2 queda sin corriente porque la tensión del resistor de 12 Ω, $12 \cdot \tfrac23 = 8\,\text{V}$, es igual a la de la fuente de 8 V: los resistores de 9 Ω y 3 Ω no tienen tensión.

*Verificación (análisis nodal).*
Con la referencia en el pie del resistor de 12 Ω, el nodo superior $v$ se une a la referencia por tres ramas: la de la fuente de 12 V con 6 Ω en serie, el resistor de 12 Ω y la de la fuente de 8 V con 12 Ω en serie.
La LCK de ese nodo es

$$
\frac{v - 12}{6} + \frac{v}{12} + \frac{v - 8}{12} = 0
\quad\Rightarrow\quad
\frac{v}{3} = \frac{8}{3}
\quad\Rightarrow\quad
v = 8\,\text{V}
$$

La rama de la derecha lleva $(8 - 8)/12 = 0\,\text{A}$, es decir $i_2 = 0$, y la de la izquierda, $(12 - 8)/6 = 0.6667\,\text{A} = i_1$.
Balance de potencia: la fuente de 12 V entrega $12 \cdot \tfrac23 = 8\,\text{W}$, la de 8 V no entrega ni absorbe, y los resistores de 2 Ω, 12 Ω y 4 Ω absorben $\left(\tfrac23\right)^2 \cdot 18 = 8\,\text{W}$.

??? example "Código del problema de práctica 3.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_5.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_5.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_5.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_5.m"
        ```

### Ejemplo 3.6 del libro: tres lazos con una fuente controlada por corriente

Un circuito de tres lazos, alimentado por una fuente de 24 V, tiene una fuente de tensión controlada de valor $4I_o$, donde $I_o$ es la corriente del resistor de 10 Ω; se busca $I_o$ (pp. 96–97).

![Circuito del ejemplo 3.6: fuente de 24 V a la izquierda; desde el nodo superior A bajan un resistor de 10 Ω (corriente Io) y, por la derecha, uno de 24 Ω; debajo del de 10 Ω hay uno de 12 Ω hasta la línea inferior; un resistor de 4 Ω une el punto entre 10 Ω y 12 Ω con el punto inferior del de 24 Ω, del que baja la fuente controlada 4Io con el terminal + arriba; corrientes de lazo i1, i2, i3 en sentido horario.](img/cap03/fig-3-20.png)

*Planteo por análisis de lazo.*
El lazo 1 contiene la fuente de 24 V y comparte el resistor de 10 Ω con el lazo 2 y el de 12 Ω con el lazo 3.
El lazo 2 tiene el de 24 Ω propio y comparte el de 4 Ω con el lazo 3.
El lazo 3 contiene la fuente controlada, que la corriente $i_3$ atraviesa entrando por su terminal $+$.
La variable de control se escribe con corrientes de lazo: $I_o = i_1 - i_2$.
$I_o$ baja por el resistor de 10 Ω, que es la rama común de los lazos 1 y 2; en esa rama $i_1$ baja e $i_2$ sube, y la corriente neta hacia abajo es la diferencia.

Las LTK, término a término, son $-24 + 10(i_1 - i_2) + 12(i_1 - i_3) = 0$ en el lazo 1, $24\,i_2 + 4(i_2 - i_3) + 10(i_2 - i_1) = 0$ en el lazo 2 y $4I_o + 12(i_3 - i_1) + 4(i_3 - i_2) = 0$ en el lazo 3.
En esta última, $4I_o$ lleva signo $+$ porque la corriente $i_3$ entra a la fuente controlada por su terminal $+$.
Con $I_o = i_1 - i_2$ y los términos agrupados por incógnita:

$$
\begin{aligned}
\text{lazo 1:}\quad & 22\,i_1 - 10\,i_2 - 12\,i_3 = 24 \\
\text{lazo 2:}\quad & -10\,i_1 + 38\,i_2 - 4\,i_3 = 0 \\
\text{lazo 3:}\quad & 4(i_1 - i_2) - 12\,i_1 - 4\,i_2 + 16\,i_3 = 0
\end{aligned}
$$

La tercera, simplificada, es $-i_1 - i_2 + 2i_3 = 0$; las dos primeras, divididas por 2, son las ecuaciones (3.6.1) y (3.6.2) del libro.

*Solución.*

$$
\begin{bmatrix} 11 & -5 & -6 \\ -5 & 19 & -2 \\ -1 & -1 & 2 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 12 \\ 0 \\ 0 \end{bmatrix}
\quad\Rightarrow\quad
i_1 = 2.25\,\text{A},\;\; i_2 = 0.75\,\text{A},\;\; i_3 = 1.5\,\text{A}
$$

El determinante vale 192.
Los de Cramer son $\Delta_1 = 12\,(19 \cdot 2 - (-2)(-1)) = 432$, $\Delta_2 = 144$ y $\Delta_3 = 288$; en los tres, la columna del lado derecho tiene un solo elemento distinto de cero y el cálculo se reduce a un menor de 2 × 2.
Los cocientes son $432/192 = 2.25$, $144/192 = 0.75$ y $288/192 = 1.5$.
Entonces $I_o = i_1 - i_2 = 1.5\,\text{A}$.
La matriz no es simétrica (la tercera fila no coincide con la tercera columna): es el efecto de la fuente controlada.

*Verificación por análisis nodal.*
Con la referencia en la línea inferior, el nodo $A$ está a 24 V por la fuente.
Sea $v_M$ la tensión del punto entre los resistores de 10 Ω y 12 Ω, y $v_R$ la del punto entre el de 24 Ω y la fuente controlada.
La fuente controlada fija $v_R = 4I_o = 4\,(24 - v_M)/10$, así que sólo queda una incógnita, $v_M$, y una LCK:

$$
\frac{24 - v_M}{10} = \frac{v_M}{12} + \frac{v_M - 0.4\,(24 - v_M)}{4}
\quad\Rightarrow\quad
v_M = 9\,\text{V},\;\; v_R = 6\,\text{V}
$$

De ahí $I_o = (24 - 9)/10 = 1.5\,\text{A}$: coincide.
Por el resistor de 12 Ω bajan $9/12 = 0.75\,\text{A} = i_1 - i_3$, y por el de 24 Ω, $(24 - 6)/24 = 0.75\,\text{A} = i_2$.
Balance: la fuente de 24 V entrega $24 \cdot 2.25 = 54\,\text{W}$; la controlada absorbe $6 \cdot 1.5 = 9\,\text{W}$ y los resistores $45\,\text{W}$.
El detalle de los resistores es $22.5\,\text{W}$ en el de 10 Ω ($1.5\,\text{A}$), $6.75\,\text{W}$ en el de 12 Ω ($0.75\,\text{A}$), $13.5\,\text{W}$ en el de 24 Ω ($0.75\,\text{A}$) y $2.25\,\text{W}$ en el de 4 Ω, por el que circulan $i_3 - i_2 = 0.75\,\text{A}$.
La fuente controlada absorbe potencia porque la corriente $i_3$ entra por su terminal $+$: una fuente dependiente, como una independiente, puede entregar o absorber según el circuito.
Para este circuito el análisis nodal resultó más corto: una ecuación contra tres.

??? example "Código del ejemplo 3.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_6.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_6.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_6.m"
        ```

#### Problema de práctica 3.6: tres lazos y una fuente controlada por la corriente de un lazo

Se pide, por análisis de lazo, la corriente $I_o$ de un circuito de tres lazos con una fuente de 20 V y una fuente de tensión controlada de valor $10I_o$ (p. 98).
Respuesta del libro: $I_o = -5\,\text{A}$.

![Circuito del problema de práctica 3.6: lazo inferior izquierdo con la fuente de 20 V (terminal + arriba), un resistor de 4 Ω arriba y uno de 2 Ω a la derecha; lazo inferior derecho con el resistor de 2 Ω, uno de 8 Ω arriba y la fuente controlada 10io a la derecha, con el terminal − arriba; lazo superior con un resistor de 6 Ω arriba y los de 4 Ω y 8 Ω abajo; la corriente Io sube por el lado izquierdo del lazo superior; corrientes i1, i2 e i3 en sentido horario.](img/cap03/fig-3-21.png)

*Planteo.*
Las corrientes de lazo son horarias: $i_1$ abajo a la izquierda, $i_2$ abajo a la derecha e $i_3$ arriba.
La flecha de $I_o$ está en el lado izquierdo del lazo 3, que sólo recorre $i_3$, y apunta hacia arriba, el sentido horario de ese lazo: $I_o = i_3$.
La figura rotula la fuente controlada $10i_o$, con minúscula; se trata de la misma corriente $I_o$.
El lazo 2 recorre la fuente controlada hacia abajo, de $-$ a $+$: es una subida de $10I_o = 10i_3$.

*Ecuaciones.*

$$
\begin{aligned}
\text{lazo 1:}\quad & -20 + 4(i_1 - i_3) + 2(i_1 - i_2) = 0 \\
\text{lazo 2:}\quad & 2(i_2 - i_1) + 8(i_2 - i_3) - 10i_3 = 0 \\
\text{lazo 3:}\quad & 6i_3 + 8(i_3 - i_2) + 4(i_3 - i_1) = 0
\end{aligned}
$$

$$
\begin{bmatrix} 6 & -2 & -4 \\ -2 & 10 & -18 \\ -4 & -8 & 18 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 20 \\ 0 \\ 0 \end{bmatrix}
$$

La matriz no es simétrica: el $-18$ de la segunda fila incluye el aporte de la fuente controlada.

*Solución.*
El determinante vale $\Delta = -224$.
Por eliminación: la suma de la segunda y la tercera ecuación da $-6i_1 + 2i_2 = 0$, es decir $i_2 = 3i_1$.
Con eso, la primera queda $6i_1 - 6i_1 - 4i_3 = 20$: el término de $i_1$ se cancela y $i_3 = -5$.
Entonces la tercera da $-4i_1 - 24i_1 - 90 = 0$, es decir $i_1 = -90/28 = -3.2143\,\text{A}$:

$$
I_o = i_3 = -5\,\text{A},
\qquad
i_1 = -3.2143\,\text{A},
\qquad
i_2 = 3i_1 = -9.6429\,\text{A}
$$

El signo de $I_o$ indica que la corriente del resistor de 6 Ω circula hacia la izquierda y baja por el lado izquierdo.

*Verificación (análisis nodal).*
Con la referencia en la línea inferior, el nodo $A$ de la izquierda (terminal $+$ de la fuente de 20 V) está a 20 V, y el nodo $C$ de la derecha es el terminal $-$ de la fuente controlada, cuyo terminal $+$ está en la referencia: $0 - v_C = 10I_o$.
El resistor de 6 Ω une directamente $A$ y $C$, así que $I_o = (20 - v_C)/6$.
Las dos relaciones dan $v_C = -10(20 - v_C)/6$, es decir $4v_C = 200$:

$$
v_C = 50\,\text{V},
\qquad
I_o = \frac{20 - 50}{6} = -5\,\text{A}
$$

Este camino obtiene $I_o$ sin resolver ningún sistema.
La LCK del nodo central, $(v_B - 20)/4 + v_B/2 + (v_B - 50)/8 = 0$, da $v_B = 90/7 = 12.857\,\text{V}$, y la corriente que baja por el resistor de 2 Ω, $6.4286\,\text{A}$, es $i_1 - i_2$.
Balance de potencia: la fuente de 20 V tiene $i_1 = -3.2143\,\text{A}$ saliendo por su terminal $+$ y absorbe $64.286\,\text{W}$; la controlada, con $10I_o = -50\,\text{V}$ y $i_2 = -9.6429\,\text{A}$ saliendo por su terminal $+$, entrega $482.143\,\text{W}$.
Los resistores absorben $12.755 + 82.653 + 172.449 + 150 = 417.857\,\text{W}$ (4 Ω, 2 Ω, 8 Ω y 6 Ω), igual a $482.143 - 64.286\,\text{W}$.

??? example "Código del problema de práctica 3.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_6.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_6.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_6.m"
        ```

*Libro: sección 3.4, ecuaciones (3.13)–(3.16), figuras 3.15–3.21, ejemplos 3.5–3.6, pp. 93–98.*

## 3.5 Análisis de lazo con fuentes de corriente

Una fuente de corriente es para el análisis de lazo lo que una fuente de tensión para el nodal: fija la corriente de su rama pero deja libre su tensión, que no se puede escribir con las corrientes de lazo.
Como allá, aporta en cambio una ecuación, de modo que el sistema final tiene una incógnita menos por cada fuente de corriente.

### Caso 1: la fuente pertenece a un solo lazo

Si la fuente está en una rama del borde exterior, la corriente de ese lazo es dato, con el signo que corresponda a la flecha de la fuente.
En la figura 3.22 del libro la fuente de 5 A apunta hacia arriba en la rama derecha, contra el sentido horario del lazo 2, así que $i_2 = -5\,\text{A}$.
Sólo queda escribir la LTK del otro lazo: $-10 + 4i_1 + 6(i_1 - i_2) = 0$, de donde $i_1 = -2\,\text{A}$ (ecuación 3.17).
El paso intermedio es reemplazar $i_2 = -5$: $-10 + 4i_1 + 6(i_1 + 5) = 0$ da $10\,i_1 = -20$.

El circuito de esa figura tiene una fuente de 10 V y un resistor de 4 Ω en el lazo 1, un resistor de 6 Ω en la rama central y, en el lazo 2, un resistor de 3 Ω en serie con la fuente de 5 A.
El resultado se interpreta con las corrientes de rama: por el resistor de 6 Ω bajan $i_1 - i_2 = 3\,\text{A}$, y de los 5 A que la fuente lleva al nodo central, los 2 A restantes vuelven por el resistor de 4 Ω y entran a la fuente de 10 V por su terminal $+$.
El resistor de 3 Ω no figura en la ecuación: está en serie con la fuente de corriente, que fija su corriente en 5 A cualquiera sea su valor.
Sólo influye en la tensión de la fuente, la incógnita que el método dejó de lado: el nodo central queda a $6 \cdot 3 = 18\,\text{V}$ y la fuente, a $18 + 3 \cdot 5 = 33\,\text{V}$.
Balance de potencia: la fuente de 5 A entrega $5 \cdot 33 = 165\,\text{W}$; la de 10 V absorbe $10 \cdot 2 = 20\,\text{W}$ y los resistores $16 + 54 + 75 = 145\,\text{W}$ (4 Ω, 6 Ω y 3 Ω).

El signo de la corriente de lazo conocida es la parte delicada de este caso.
La regla es comparar la flecha de la fuente con el sentido en que la corriente de lazo recorre esa rama: si coinciden, la corriente de lazo es $+I_s$; si se oponen, $-I_s$.

### Caso 2: la fuente está entre dos lazos (superlazo)

Si la fuente está en una rama compartida, no se puede escribir la LTK de ninguno de los dos lazos, porque los dos pasan por la fuente y su tensión es desconocida.
La solución es la dual del supernodo: los dos lazos se fusionan en un **superlazo** (también llamado supermalla, el nombre que usa el resumen del libro) cuyo contorno es el borde exterior de ambos; la rama de la fuente, con lo que tenga en serie, queda adentro y no se recorre.
Se obtienen dos ecuaciones:

- la LTK a lo largo del contorno del superlazo, que no pasa por la fuente;
- la ecuación de restricción de la fuente: la diferencia de las dos corrientes de lazo en la rama compartida es igual a la corriente de la fuente (es la LCK en un nodo de esa rama).

![Superlazo: a) circuito de dos lazos alimentado por una fuente de 20 V a la izquierda, resistores de 6 Ω y 10 Ω arriba, uno de 4 Ω a la derecha y, en la rama central compartida, un resistor de 2 Ω en serie con una fuente de 6 A que apunta hacia arriba; una línea de trazos marca los elementos que se excluyen. b) El superlazo resultante, que recorre la fuente de 20 V y los resistores de 6, 10 y 4 Ω.](img/cap03/fig-3-23.png)

En la figura 3.23, el contorno exterior da $-20 + 6i_1 + 10i_2 + 4i_2 = 0$, es decir

$$
6 i_1 + 14 i_2 = 20
\tag{3.18}
$$

La fuente de 6 A apunta hacia arriba; en la rama central el lazo 2 sube y el lazo 1 baja, así que

$$
i_2 = i_1 + 6
\tag{3.19}
$$

y resulta $i_1 = -3.2\,\text{A}$, $i_2 = 2.8\,\text{A}$ (ecuación 3.20).
El paso intermedio es reemplazar (3.19) en (3.18): $6i_1 + 14(i_1 + 6) = 20$ da $20\,i_1 = -64$.
El resistor de 2 Ω, en serie con la fuente, no aparece en ninguna ecuación: su corriente es la de la fuente, sea cual sea su valor.

La restricción (3.19) es la LCK del nodo inferior de la rama central, que el libro llama nodo 0.
A ese nodo llega $i_2$ por la línea inferior desde la derecha, y de él salen $i_1$ por la línea inferior hacia la izquierda y los 6 A que suben por la fuente: $i_2 = i_1 + 6$.
Las dos corrientes de lazo conservan su significado en las ramas exteriores, y el superlazo, como dice el libro, no tiene corriente propia.

Como en el supernodo, la magnitud que el método evita se calcula al final.
El nodo superior de la rama central está a $20 - 6\,i_1 = 39.2\,\text{V}$ respecto de la línea inferior, y por el otro lado a $(10 + 4)\,i_2 = 39.2\,\text{V}$: las dos mitades del superlazo coinciden.
La fuente de 6 A hace circular su corriente hacia arriba por el resistor de 2 Ω, así que su tensión es $39.2 + 2 \cdot 6 = 51.2\,\text{V}$.
Balance de potencia: la fuente de 6 A entrega $6 \cdot 51.2 = 307.2\,\text{W}$; la de 20 V, con $3.2\,\text{A}$ entrando por su terminal $+$, absorbe $64\,\text{W}$; los resistores absorben $61.44 + 72 + 78.4 + 31.36 = 243.2\,\text{W}$ (6 Ω, 2 Ω, 10 Ω y 4 Ω).

El recuento de ecuaciones es el dual del de la sección 3.3.
Dos lazos pedirían dos LTK; la fuente de corriente las reemplaza por una LTK de superlazo y una restricción.
Siguen siendo dos ecuaciones, pero una de ellas tiene sólo dos términos.
El libro resume el superlazo en tres propiedades (p. 99): la fuente aporta la ecuación de restricción, el superlazo no tiene corriente propia y hacen falta las dos leyes, la LTK sobre el contorno y la LCK para la restricción.

Cuando un mismo lazo tiene dos fuentes de corriente compartidas, una con cada vecino, los dos superlazos se cortan y los tres lazos forman un solo superlazo con dos restricciones.
Es el caso del ejemplo 3.7, desarrollado más abajo.

La dualidad con la sección 3.3 es completa:

| | Supernodo (análisis nodal) | Superlazo (análisis de lazo) |
|:--|:--|:--|
| Lo provoca | fuente de tensión entre dos nodos que no son la referencia | fuente de corriente entre dos lazos |
| Incógnita adicional | corriente de la fuente | tensión de la fuente |
| Ley sobre el contorno | LCK en la superficie que encierra la fuente | LTK en el contorno que la excluye |
| Restricción | $v_a - v_b = V_s$ (LTK) | $i_a - i_b = I_s$ (LCK) |
| Elementos que no influyen | los que están en paralelo con la fuente | los que están en serie con la fuente |
| Caso simple | fuente a la referencia: tensión de nodo conocida | fuente en el borde: corriente de lazo conocida |

### Ejemplo 3.7 del libro: dos superlazos que se unen

Se piden las cuatro corrientes de lazo de un circuito con una fuente de 5 A entre los lazos 1 y 2, una fuente de corriente controlada $3I_o$ entre los lazos 2 y 3 y una fuente de 10 V en el lazo 4, cuya corriente es la variable de control $I_o$ (pp. 99–100).

![Circuito del ejemplo 3.7: cuatro lazos; fuente de 5 A en la rama horizontal entre los lazos 1 y 2, apuntando a la derecha desde el nodo P; fuente controlada 3Io, que apunta hacia abajo, entre los lazos 2 y 3 hasta el nodo Q; resistores de 2 Ω arriba, 6 Ω a la izquierda, 4 Ω, 8 Ω y 2 Ω, y fuente de 10 V a la derecha con el terminal + arriba y la corriente Io hacia arriba; una línea de trazos marca el superlazo de los lazos 1, 2 y 3.](img/cap03/fig-3-24.png)

*Planteo.*
La fuente de 5 A está en la rama común de los lazos 1 y 2, y la controlada en la rama común de los lazos 2 y 3.
Cada una daría un superlazo; como los dos comparten el lazo 2, se funden en uno solo que abarca los lazos 1, 2 y 3 y cuyo contorno, marcado con trazos en la figura, no pasa por ninguna de las dos fuentes.
El lazo 4 no tiene fuentes de corriente y se trata de la manera habitual.
Hay cuatro incógnitas y cuatro ecuaciones: dos LTK (superlazo y lazo 4) y dos restricciones.
La variable de control sube por la fuente de 10 V, mientras que la corriente horaria del lazo 4 baja por esa rama: $I_o = -i_4$.

*Ecuaciones.*
El contorno del superlazo recorre el resistor de 2 Ω de arriba con $i_1$, el de 4 Ω con $i_3$, el de 8 Ω, compartido con el lazo 4, con $i_3 - i_4$, y el de 6 Ω con $i_2$:

$$
2\,i_1 + 4\,i_3 + 8\,(i_3 - i_4) + 6\,i_2 = 0
\quad\Rightarrow\quad
i_1 + 3\,i_2 + 6\,i_3 - 4\,i_4 = 0
$$

La LCK en el nodo $P$, donde nace la fuente de 5 A, y en el nodo $Q$, donde termina la controlada, da las restricciones:

$$
i_2 = i_1 + 5,
\qquad
i_2 = i_3 + 3I_o = i_3 - 3\,i_4
$$

En el lazo 4 la corriente pasa por el resistor de 2 Ω, entra a la fuente de 10 V por su terminal $+$ y vuelve por el de 8 Ω:

$$
2\,i_4 + 10 + 8\,(i_4 - i_3) = 0
\quad\Rightarrow\quad
-4\,i_3 + 5\,i_4 = -5
$$

Son las ecuaciones (3.7.1) a (3.7.4) del libro, que da el resultado sin mostrar la resolución.

*Solución.*
Las restricciones permiten escribir todo con $i_2$ e $i_4$: $i_1 = i_2 - 5$ e $i_3 = i_2 + 3\,i_4$.
Al reemplazar en las dos LTK:

$$
\begin{aligned}
(i_2 - 5) + 3\,i_2 + 6\,(i_2 + 3\,i_4) - 4\,i_4 = 0 \quad&\Rightarrow\quad 10\,i_2 + 14\,i_4 = 5 \\
-4\,(i_2 + 3\,i_4) + 5\,i_4 = -5 \quad&\Rightarrow\quad 4\,i_2 + 7\,i_4 = 5
\end{aligned}
$$

Al restar de la primera el doble de la segunda queda $2\,i_2 = -5$:

$$
i_2 = -2.5\,\text{A},
\qquad
i_4 = \frac{5 - 4\,i_2}{7} = \frac{15}{7} = 2.143\,\text{A}
$$

$$
i_1 = i_2 - 5 = -7.5\,\text{A},
\qquad
i_3 = i_2 + 3\,i_4 = 3.929\,\text{A}
$$

(el libro redondea $i_3$ a 3.93 A).
La variable de control vale $I_o = -2.143\,\text{A}$: la corriente de la fuente de 10 V circula hacia abajo, al revés de la flecha de la figura, y la fuente controlada, de valor $3I_o = -6.429\,\text{A}$, lleva en realidad $6.429\,\text{A}$ hacia arriba.

*Verificación.*
Las tensiones de nodo se obtienen de las corrientes, con la línea inferior como referencia.
El nodo $P$ está a $-6\,i_2 = 15\,\text{V}$; el nodo donde se unen la fuente de 5 A, la controlada y el resistor de 4 Ω, a $15 - 2\,i_1 = 30\,\text{V}$; el nodo superior del resistor de 8 Ω, a $30 - 4\,i_3 = 14.29\,\text{V}$, y el terminal $+$ de la fuente de 10 V, a $14.29 - 2\,i_4 = 10\,\text{V}$, como debe ser.
La ley de Ohm en el resistor de 8 Ω da $14.29/8 = 1.786\,\text{A}$, igual a $i_3 - i_4$.
La LCK en el nodo de 30 V también se cumple: entran los 5 A de la fuente independiente y los $6.429\,\text{A}$ de la controlada, y salen $7.5\,\text{A}$ por el resistor de 2 Ω y $3.929\,\text{A}$ por el de 4 Ω.

Balance de potencia: la fuente de 5 A eleva su corriente de 15 V a 30 V y entrega $75\,\text{W}$; la controlada eleva $6.429\,\text{A}$ de 0 a 30 V y entrega $192.86\,\text{W}$; la de 10 V recibe $2.143\,\text{A}$ por su terminal $+$ y absorbe $21.43\,\text{W}$.
Los resistores absorben $112.5 + 37.5 + 61.73 + 25.51 + 9.18 = 246.43\,\text{W}$ (2 Ω de arriba, 6 Ω, 4 Ω, 8 Ω y 2 Ω de la derecha), igual a $75 + 192.86 - 21.43\,\text{W}$.

Con el análisis nodal este circuito pediría tres ecuaciones (cuatro nodos menos la fuente de 10 V); con el de lazo, las dos fuentes de corriente dejan dos.

??? example "Código del ejemplo 3.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_7.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_7.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_7.m"
        ```

#### Problema de práctica 3.7: un superlazo con un resistor en serie con la fuente

Se piden, por análisis de lazo, las corrientes $i_1$, $i_2$ e $i_3$ de un circuito con una fuente de 6 V y una fuente de 3 A en la rama central, en serie con un resistor de 1 Ω (p. 100).
Respuesta del libro: $i_1 = 3.474\,\text{A}$, $i_2 = 0.4737\,\text{A}$, $i_3 = 1.1052\,\text{A}$.

![Circuito del problema de práctica 3.7: fuente de 6 V a la izquierda (terminal + arriba) unida a la línea superior; en la rama central, de arriba abajo, un resistor de 2 Ω, la fuente de 3 A con la flecha hacia abajo y un resistor de 1 Ω; a la derecha, un resistor de 2 Ω desde la línea superior y uno de 8 Ω hasta la línea inferior; un resistor de 4 Ω une la rama central, entre el resistor de 2 Ω y la fuente de 3 A, con la rama de la derecha; corrientes i1 a la izquierda, i2 abajo a la derecha e i3 arriba a la derecha, en sentido horario.](img/cap03/fig-3-25.png)

*Planteo.*
La fuente de 3 A está en la rama que comparten los lazos 1 y 2.
En esa rama $i_1$ baja, $i_2$ sube y la flecha apunta hacia abajo, de modo que la restricción es

$$
i_1 - i_2 = 3
$$

Los lazos 1 y 2 forman un superlazo, que excluye la fuente y el resistor de 1 Ω en serie con ella: su corriente queda fijada por la fuente y su tensión no hace falta.
El contorno del superlazo recorre la fuente de 6 V, el resistor de 2 Ω central (compartido con el lazo 3), el de 4 Ω (también compartido con el lazo 3) y el de 8 Ω.

*Ecuaciones.*

$$
\begin{aligned}
\text{superlazo:}\quad & -6 + 2(i_1 - i_3) + 4(i_2 - i_3) + 8i_2 = 0 \\
\text{lazo 3:}\quad & 2(i_3 - i_1) + 2i_3 + 4(i_3 - i_2) = 0
\end{aligned}
$$

*Solución.*
El lazo 3 da $8i_3 = 2i_1 + 4i_2$, y con $i_1 = i_2 + 3$, $i_3 = 0.75\,i_2 + 0.75$.
En el superlazo, $2i_1 + 12i_2 - 6i_3 = 6$ queda $2i_2 + 6 + 12i_2 - 4.5i_2 - 4.5 = 6$, es decir $9.5\,i_2 = 4.5$:

$$
i_2 = \frac{9}{19} = 0.47368\,\text{A},
\qquad
i_1 = \frac{66}{19} = 3.47368\,\text{A},
\qquad
i_3 = \frac{21}{19} = 1.10526\,\text{A}
$$

Redondeado a cinco cifras, $i_3 = 1.1053\,\text{A}$; el libro escribe 1.1052, con la última cifra truncada.

*Verificación (análisis nodal).*
Con la referencia en la línea inferior, la línea superior está a 6 V.
Sean $v_M$ el nodo de la rama central donde se une el resistor de 4 Ω y $v_R$ el nodo de la derecha donde se unen los resistores de 2 Ω, 4 Ω y 8 Ω.
La fuente de 3 A saca 3 A del nodo $M$; el resistor de 1 Ω no interviene en ninguna LCK de esos nodos:

$$
\begin{aligned}
\text{nodo } M\text{:}\quad & \frac{v_M - 6}{2} + \frac{v_M - v_R}{4} + 3 = 0 \\
\text{nodo } R\text{:}\quad & \frac{v_R - 6}{2} + \frac{v_R - v_M}{4} + \frac{v_R}{8} = 0
\end{aligned}
$$

Multiplicadas por 4 y por 8 quedan $3v_M - v_R = 0$ y $-2v_M + 7v_R = 24$, de donde $v_M = 24/19 = 1.2632\,\text{V}$ y $v_R = 72/19 = 3.7895\,\text{V}$.
Por el resistor de 8 Ω bajan $v_R/8 = 0.47368\,\text{A} = i_2$; por el de 2 Ω de la derecha, $(6 - v_R)/2 = 1.10526\,\text{A} = i_3$; por el de 2 Ω central, $(6 - v_M)/2 = 2.36842\,\text{A} = i_1 - i_3$.
Balance de potencia: el resistor de 1 Ω lleva los 3 A y su extremo superior está a 3 V, así que la fuente de 3 A lleva su corriente de $v_M = 1.2632\,\text{V}$ a 3 V y entrega $3 \cdot 1.7368 = 5.2105\,\text{W}$; la de 6 V entrega $6 \cdot i_1 = 20.8421\,\text{W}$.
Los resistores absorben $11.2188 + 2.4432 + 1.5956 + 1.7950 + 9 = 26.0526\,\text{W}$ (2 Ω central, 2 Ω de la derecha, 4 Ω, 8 Ω y 1 Ω), igual a $20.8421 + 5.2105\,\text{W}$.

??? example "Código del problema de práctica 3.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_7.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_7.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_7.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_7.m"
        ```

### Ejemplo propio 3.4: tres lazos con un superlazo

Un circuito plano tiene una línea inferior (nodo 0) y cuatro nodos superiores $a$, $b$, $c$, $d$ unidos en fila.
Sus elementos son:

| Elemento | Entre nodos | Valor |
|:--|:--|:--|
| Fuente de tensión | 0 y $a$ (terminal $+$ en $a$) | $36\,\text{V}$ |
| Resistor | $a$ y $b$ | $2\,\Omega$ |
| Fuente de corriente | de 0 hacia $b$ | $2\,\text{A}$ |
| Resistor | $b$ y $c$ | $4\,\Omega$ |
| Resistor | $c$ y 0 | $6\,\Omega$ |
| Resistor | $c$ y $d$ | $4\,\Omega$ |
| Resistor | $d$ y 0 | $8\,\Omega$ |

Las cuatro ramas verticales (fuente de 36 V, fuente de 2 A, 6 Ω, 8 Ω) separan tres lazos: el 1 entre la fuente de tensión y la de corriente, el 2 entre la fuente de corriente y el resistor de 6 Ω, y el 3 entre los resistores de 6 Ω y 8 Ω.
Se piden las corrientes de lazo, las tensiones de nodo y el balance de potencia.

![Circuito del ejemplo original de tres lazos: línea inferior a tierra (nodo 0) y nodos superiores a, b, c, d en fila; resistores de 2 Ω entre a y b, 4 Ω entre b y c y 4 Ω entre c y d; ramas verticales con la fuente de 36 V (terminal + en a), la fuente de 2 A que sube de 0 hacia b, el resistor de 6 Ω de c a 0 y el de 8 Ω de d a 0; corrientes de lazo i1, i2, i3 en sentido horario.](img/cap03/esquema-superlazo-tres-lazos.png)

*Planteo.*
La fuente de 2 A está en la rama compartida por los lazos 1 y 2: forman un superlazo.
Con corrientes horarias, en esa rama el lazo 2 sube y el lazo 1 baja, y la fuente apunta hacia arriba:

$$
i_2 - i_1 = 2
$$

*Ecuaciones.*
LTK en el superlazo (fuente de 36 V, 2 Ω, 4 Ω, 6 Ω) y en el lazo 3 (6 Ω, 4 Ω, 8 Ω):

$$
-36 + 2 i_1 + 4 i_2 + 6 (i_2 - i_3) = 0,
\qquad
6 (i_3 - i_2) + 4 i_3 + 8 i_3 = 0
$$

*Solución.*
El lazo 3 da $18 i_3 = 6 i_2$, es decir $i_3 = i_2/3$.
Reemplazando eso y $i_1 = i_2 - 2$ en el superlazo: $2(i_2 - 2) + 10 i_2 - 2 i_2 = 36$, de donde $10 i_2 = 40$.

$$
i_1 = 2\,\text{A},
\qquad
i_2 = 4\,\text{A},
\qquad
i_3 = 1.333\,\text{A}
$$

Tensiones de nodo: $v_a = 36\,\text{V}$, $v_b = 36 - 2 i_1 = 32\,\text{V}$, $v_c = 6 (i_2 - i_3) = 16\,\text{V}$ y $v_d = 8 i_3 = 10.67\,\text{V}$.

*Verificación.*
Por análisis nodal, con $v_a = 36\,\text{V}$ conocida y la convención «resistores salen, fuentes entran»:

$$
\begin{bmatrix} \tfrac12 + \tfrac14 & -\tfrac14 & 0 \\[2pt] -\tfrac14 & \tfrac14 + \tfrac16 + \tfrac14 & -\tfrac14 \\[2pt] 0 & -\tfrac14 & \tfrac14 + \tfrac18 \end{bmatrix}
\begin{bmatrix} v_b \\ v_c \\ v_d \end{bmatrix}
=
\begin{bmatrix} 36/2 + 2 \\ 0 \\ 0 \end{bmatrix}
$$

da otra vez $v_b = 32\,\text{V}$, $v_c = 16\,\text{V}$ y $v_d = 10.67\,\text{V}$.
Potencias: la fuente de 36 V entrega $36 \cdot 2 = 72\,\text{W}$ y la de 2 A, que eleva su corriente de 0 a 32 V, entrega $64\,\text{W}$.
Los resistores absorben $8 + 64 + 42.67 + 7.11 + 14.22 = 136\,\text{W}$ (2 Ω, 4 Ω entre $b$ y $c$, 6 Ω, 4 Ω entre $c$ y $d$, 8 Ω), igual a lo entregado.

??? example "Código del ejemplo propio 3.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/propio_3_4.cir"
        ```

    === "Python"

        ```python title="propio_3_4.py"
        --8<-- "src/course/apuntes/cap03/propio_3_4.py"
        ```

    === "Octave"

        ```matlab title="propio_3_4.m"
        --8<-- "src/course/apuntes/cap03/propio_3_4.m"
        ```

*Libro: sección 3.5, ecuaciones (3.17)–(3.20), figuras 3.22–3.25, ejemplo 3.7, pp. 98–100.*

## 3.6 Análisis nodal y de lazo por inspección

### La matriz de conductancias

No era necesario deducir la matriz (3.9): se puede escribir por inspección siempre que el circuito tenga sólo resistores lineales y fuentes de corriente **independientes**.
En forma general, con $N$ nodos además de la referencia,

$$
\begin{bmatrix}
G_{11} & G_{12} & \cdots & G_{1N} \\
G_{21} & G_{22} & \cdots & G_{2N} \\
\vdots & \vdots & \ddots & \vdots \\
G_{N1} & G_{N2} & \cdots & G_{NN}
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ \vdots \\ v_N \end{bmatrix}
=
\begin{bmatrix} i_1 \\ i_2 \\ \vdots \\ i_N \end{bmatrix}
\tag{3.22}
$$

o, en forma compacta,

$$
\mathbf{G}\,\mathbf{v} = \mathbf{i}
\tag{3.23}
$$

con estas reglas:

- $G_{kk}$: la conductancia total de los resistores que llegan al nodo $k$, cualquiera sea su otro extremo;
- $G_{kj} = G_{jk}$ ($k \ne j$): la conductancia total de los resistores tendidos entre $k$ y $j$, con signo cambiado (cero si no hay ninguno);
- $i_k$: la corriente neta que las fuentes inyectan en el nodo $k$ (lo que entra menos lo que sale).

Es exactamente lo que da la convención de la sección 3.2: cada resistor entre $k$ y $j$ aporta $G$ a la diagonal en las filas $k$ y $j$, y $-G$ en las posiciones $(k,j)$ y $(j,k)$.
Un resistor entre $k$ y la referencia aporta sólo $G$ en $(k,k)$.
Formar $\mathbf{G}$ es, entonces, recorrer la lista de resistores y «estampar» cada uno; así lo hace un simulador.

El libro llama a $\mathbf{G}$ matriz de las conductancias, a $\mathbf{i}$ vector de entrada (los datos: las fuentes) y a $\mathbf{v}$ vector de salida (las incógnitas).

### Origen de las reglas de inspección

Las reglas no son una observación sobre el caso de dos nodos: se obtienen de escribir la LCK de un nodo cualquiera.
Sea $g_{kj}$ la conductancia total entre los nodos $k$ y $j$, $g_{k0}$ la que une el nodo $k$ con la referencia e $i_k$ la corriente neta de fuentes que entra al nodo.
Con la convención «resistores salen, fuentes entran»,

$$
g_{k0}\,v_k + \sum_{j \ne k} g_{kj}\,(v_k - v_j) = i_k
$$

Al agrupar los términos por incógnita,

$$
\Big(g_{k0} + \sum_{j \ne k} g_{kj}\Big)\,v_k - \sum_{j \ne k} g_{kj}\,v_j = i_k
$$

El coeficiente de $v_k$ es la suma de todas las conductancias conectadas al nodo $k$: es $G_{kk}$.
El coeficiente de cada $v_j$ es $-g_{kj}$: es $G_{kj}$.
La simetría se obtiene de que $g_{kj}$ y $g_{jk}$ son el mismo resistor visto desde sus dos extremos.

La deducción muestra también los límites de la regla.
Cada término de la suma supone que la corriente de la rama es una conductancia por una diferencia de tensiones de nodo; una fuente de tensión no cumple eso, y una fuente dependiente agrega al lado derecho un término que contiene incógnitas.
Con fuentes de corriente independientes, en cambio, $i_k$ es un dato y la ecuación queda en la forma de la regla.

Propiedades que se deducen de esa construcción:

- $\mathbf{G}$ es **simétrica**;
- la suma de cada fila es la conductancia que une ese nodo con la referencia (los términos de los resistores entre nodos se cancelan en la fila);
- si ningún resistor llega a la referencia, las filas suman cero y $\mathbf{G}$ es singular: las tensiones quedan indeterminadas a menos de una constante, porque faltaría fijar a qué potencial está el circuito;
- en un circuito real casi todos los $G_{kj}$ son cero: cada nodo se conecta con pocos vecinos, y la matriz es **rala**.

!!! warning "Cuándo no vale la inspección"
    Con fuentes de tensión (supernodos) o fuentes dependientes la matriz deja de seguir esas reglas: aparecen filas de restricción y coeficientes no simétricos.
    El sistema se escribe igual, pero con la LCK paso a paso, o con el análisis nodal modificado que agrega las corrientes de las fuentes de tensión como incógnitas (ver los [ejercicios resueltos](../exercises/sadiku-cap03.md)).

### La matriz de resistencias

Dualmente, cuando un circuito plano tiene sólo resistores lineales y fuentes de tensión independientes, y todas las corrientes de lazo van en sentido horario:

$$
\mathbf{R}\,\mathbf{i} = \mathbf{v}
\tag{3.26}
$$

- $R_{kk}$: la resistencia total que recorre la corriente del lazo $k$;
- $R_{kj} = R_{jk}$ ($k \ne j$): la resistencia de las ramas que comparten los lazos $k$ y $j$, con signo cambiado;
- $v_k$: la subida neta de tensión que producen las fuentes al dar la vuelta horaria al lazo $k$ (una fuente que se atraviesa de $-$ a $+$ suma; de $+$ a $-$, resta).

Si alguna corriente de lazo se toma en sentido antihorario, el término compartido con una horaria cambia de signo y la regla simple ya no vale; por eso la convención de sentido horario para todas (la deducción está en la sección 3.4).
El libro llama a $\mathbf{R}$ matriz de resistencia, a $\mathbf{v}$ vector de entrada y a $\mathbf{i}$ vector de salida.

El origen de estas reglas es el dual del anterior.
En la LTK del lazo $k$, recorrido en sentido horario, cada resistor propio aporta $r\,i_k$ y cada resistencia $r_{kj}$ compartida con el lazo $j$ aporta $r_{kj}\,(i_k - i_j)$; al agrupar, el coeficiente de $i_k$ es la suma de todas las resistencias del lazo y el de $i_j$ es $-r_{kj}$.
La regla supone que la tensión de cada rama es una resistencia por una corriente, lo que no vale para una fuente de corriente.

!!! warning "Errata del libro"
    (3.24), p. 101, dice que el circuito de la figura 3.26b tiene «dos nodos no de referencia» y habla de «ecuaciones de nodo»; debe decir dos lazos y ecuaciones de lazo, porque (3.24) es la LTK de los dos lazos de la figura 3.17, escrita con las corrientes de lazo.

!!! warning "Errata del libro"
    (3.24), p. 101, dice $v_1$ y $-v_2$ en el lado derecho; debe decir $V_1$ y $-V_2$, porque son las fuentes de la figura, como en (3.15).

Las propiedades de $\mathbf{R}$ son las duales de las de $\mathbf{G}$: es simétrica, y la suma de cada fila es la resistencia del lazo que no se comparte con ningún otro, es decir, la que está sobre el contorno exterior del circuito.
La suma de todas las ecuaciones es por eso la LTK del contorno exterior, una comprobación que se usa en el ejemplo 3.9.

El libro aplica las dos reglas a un circuito de cuatro nodos (ejemplo 3.8, matriz $\mathbf{G}$ de 4 × 4) y a uno de cinco lazos (ejemplo 3.9, matriz $\mathbf{R}$ de 5 × 5).

### Ejemplo 3.8 del libro: la matriz de conductancias por inspección

Se pide escribir por inspección las ecuaciones de nodo de un circuito con cuatro nodos, siete resistores y cuatro fuentes de corriente (pp. 102–103).

![Circuito del ejemplo 3.8: nodos v1 a v4 en fila; fuente de 3 A que inyecta en v1 y resistor de 10 Ω de v1 a tierra; resistor de 5 Ω de v1 a v2; fuente de 1 A que saca corriente de v2 hacia tierra; resistores de 8 Ω de v2 a v3 y de v3 a v4; resistor de 4 Ω de v3 a tierra; por arriba, un resistor de 1 Ω y una fuente de 2 A que lleva corriente de v2 a v4; resistor de 2 Ω de v4 a tierra y fuente de 4 A que inyecta en v4.](img/cap03/fig-3-27.png)

*Planteo.*
El circuito sólo tiene resistores y fuentes de corriente independientes: vale la inspección.
Hay cuatro nodos además de la referencia, así que $\mathbf{G}$ es de 4 × 4.
Conviene empezar por una lista de los resistores con sus dos nodos, porque cada uno se estampa por separado:

| Resistor | Entre | Conductancia |
|:--|:--|:--|
| 10 Ω | nodo 1 y referencia | $0.1\,\text{S}$ |
| 5 Ω | nodos 1 y 2 | $0.2\,\text{S}$ |
| 8 Ω | nodos 2 y 3 | $0.125\,\text{S}$ |
| 1 Ω | nodos 2 y 4 | $1\,\text{S}$ |
| 4 Ω | nodo 3 y referencia | $0.25\,\text{S}$ |
| 8 Ω | nodos 3 y 4 | $0.125\,\text{S}$ |
| 2 Ω | nodo 4 y referencia | $0.5\,\text{S}$ |

*Ecuaciones.*
La diagonal suma las conductancias que llegan a cada nodo:

$$
\begin{aligned}
G_{11} &= 0.1 + 0.2 = 0.3, & G_{22} &= 0.2 + 0.125 + 1 = 1.325, \\
G_{33} &= 0.125 + 0.125 + 0.25 = 0.5, & G_{44} &= 0.125 + 0.5 + 1 = 1.625
\end{aligned}
$$

Fuera de la diagonal va cada resistor tendido entre dos nodos, con signo menos: $G_{12} = -0.2$, $G_{23} = -0.125$, $G_{24} = -1$ y $G_{34} = -0.125$; los nodos 1 y 3 y los nodos 1 y 4 no están unidos por ningún resistor, y $G_{13} = G_{14} = 0$.
El lado derecho es la corriente neta de fuentes que entra a cada nodo: al nodo 1 entran 3 A; del nodo 2 salen 1 A hacia la referencia y 2 A hacia el nodo 4; el nodo 3 no tiene fuentes; al nodo 4 entran esos 2 A y otros 4 A.
En siemens y amperes:

$$
\begin{bmatrix}
0.3 & -0.2 & 0 & 0 \\
-0.2 & 1.325 & -0.125 & -1 \\
0 & -0.125 & 0.5 & -0.125 \\
0 & -1 & -0.125 & 1.625
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \\ v_4 \end{bmatrix}
=
\begin{bmatrix} 3 \\ -3 \\ 0 \\ 6 \end{bmatrix}
$$

La fuente de 2 A, tendida entre dos nodos, figura dos veces: resta en el nodo del que sale y suma en el nodo al que llega.
El resistor de 1 Ω en paralelo con ella se estampa como cualquier otro.

*Solución.*
El libro deja el sistema planteado.
Resuelto con `numpy.linalg.solve` (cálculo propio):

$$
v_1 = 13.90\,\text{V},
\qquad
v_2 = 5.845\,\text{V},
\qquad
v_3 = 3.348\,\text{V},
\qquad
v_4 = 7.547\,\text{V}
$$

*Verificación.*
Las sumas de las filas de $\mathbf{G}$ son $0.1$, $0$, $0.25$ y $0.5\,\text{S}$: las conductancias a la referencia de cada nodo (el nodo 2 no tiene ninguna).
La suma de las cuatro ecuaciones es entonces la LCK de la referencia: $0.1\,v_1 + 0.25\,v_3 + 0.5\,v_4 = 1.390 + 0.837 + 3.773 = 6\,\text{A}$, igual a la corriente neta que las fuentes toman de ella, $3 - 3 + 0 + 6$.
La LCK del nodo 2, con los valores obtenidos: salen $(5.845 - 13.90)/5 + (5.845 - 3.348)/8 + (5.845 - 7.547)/1 = -1.610 + 0.312 - 1.702 = -3\,\text{A}$ por los resistores, igual a los $-3\,\text{A}$ de fuentes.

Balance de potencia: la fuente de 3 A entrega $41.69\,\text{W}$ y la de 4 A, $30.19\,\text{W}$; la de 2 A lleva su corriente del nodo 2 al nodo 4, de menor a mayor potencial, y entrega $2 \cdot (7.547 - 5.845) = 3.40\,\text{W}$; la de 1 A lleva la suya del nodo 2 a la referencia, de mayor a menor potencial, y absorbe $5.84\,\text{W}$.
El neto entregado es $69.44\,\text{W}$, igual a lo que absorben los siete resistores: $19.31 + 12.97 + 0.78 + 2.90 + 2.80 + 2.20 + 28.48\,\text{W}$, en el orden de la tabla.

??? example "Código del ejemplo 3.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_8.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_8.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_8.m"
        ```

#### Problema de práctica 3.8: otra matriz de conductancias por inspección

Se pide escribir por inspección las ecuaciones de tensión de nodo de un circuito con cuatro nodos, cinco resistores y tres fuentes de corriente (p. 103).
Respuesta del libro: el sistema $\mathbf{G}\mathbf{v} = \mathbf{i}$ con las matrices de la *Solución*; el libro no lo resuelve.

![Circuito del problema de práctica 3.8: nodos v1 a la izquierda, v2 en el centro, v3 arriba al centro y v4 arriba a la derecha; resistor de 10 Ω de v1 a tierra, de 5 Ω de v1 a v2, de 1 Ω de v1 a v3 y de 4 Ω de v3 a v4; fuente de 1 A de v3 hacia v2; fuente de 2 A de tierra hacia v2; resistor de 2 Ω de v4 a tierra y fuente de 3 A de tierra hacia v4.](img/cap03/fig-3-28.png)

*Planteo.*
Sólo hay resistores y fuentes de corriente independientes: el sistema se escribe por inspección.
Conductancias en siemens: $0.1$ (10 Ω), $0.2$ (5 Ω), $1$ (1 Ω), $0.25$ (4 Ω) y $0.5$ (2 Ω).
Corrientes de fuente que entran a cada nodo: al nodo 1, ninguna; al nodo 2, los 2 A desde la referencia y el 1 A que llega del nodo 3; del nodo 3 sale ese 1 A; al nodo 4 entran 3 A.

*Ecuaciones.*
En la diagonal, la suma de las conductancias de cada nodo; fuera de ella, menos la conductancia que une cada par:

$$
\begin{aligned}
G_{11} &= 0.1 + 0.2 + 1 = 1.3, & G_{22} &= 0.2, & G_{33} &= 1 + 0.25 = 1.25, & G_{44} &= 0.25 + 0.5 = 0.75 \\
G_{12} &= -0.2, & G_{13} &= -1, & G_{34} &= -0.25, & G_{14} &= G_{23} = G_{24} = 0
\end{aligned}
$$

*Solución.*

$$
\begin{bmatrix} 1.3 & -0.2 & -1 & 0 \\ -0.2 & 0.2 & 0 & 0 \\ -1 & 0 & 1.25 & -0.25 \\ 0 & 0 & -0.25 & 0.75 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \\ v_4 \end{bmatrix}
=
\begin{bmatrix} 0 \\ 3 \\ -1 \\ 3 \end{bmatrix}
$$

Es el sistema del libro.
El nodo 2 sólo tiene el resistor de 5 Ω: la fuente de 1 A entre los nodos 3 y 2 no agrega conductancia, y por eso $G_{23} = 0$.
Resuelto, aunque el libro no lo pide: la segunda fila da $v_2 = v_1 + 15$, la cuarta $v_3 = 3v_4 - 12$, y al reemplazar en las otras dos resulta $34\,v_3 = 360$:

$$
v_1 = \frac{210}{17} = 12.353\,\text{V},
\qquad
v_2 = \frac{465}{17} = 27.353\,\text{V},
\qquad
v_3 = \frac{180}{17} = 10.588\,\text{V},
\qquad
v_4 = \frac{128}{17} = 7.529\,\text{V}
$$

*Verificación.*
Las sumas de fila son $0.1$, $0$, $0$ y $0.5\,\text{S}$, las conductancias a la referencia de cada nodo (10 Ω en el nodo 1, 2 Ω en el nodo 4): la matriz está bien leída.
Balance de potencia con las tensiones obtenidas: la fuente de 2 A eleva su corriente de 0 a 27.353 V y entrega $54.706\,\text{W}$; la de 3 A, de 0 a 7.529 V, entrega $22.588\,\text{W}$; la de 1 A lleva su corriente del nodo 3 al nodo 2, de menor a mayor potencial, y entrega $16.765\,\text{W}$.
Los resistores absorben $15.260 + 45.000 + 3.114 + 2.339 + 28.346 = 94.059\,\text{W}$ (10 Ω, 5 Ω, 1 Ω, 4 Ω y 2 Ω), igual a $54.706 + 22.588 + 16.765\,\text{W}$.

??? example "Código del problema de práctica 3.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_8.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_8.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_8.m"
        ```

### Ejemplo 3.9 del libro: la matriz de resistencias por inspección

Se pide escribir por inspección las ecuaciones de lazo de un circuito plano con cinco lazos, diez resistores y cuatro fuentes de tensión (pp. 103–104).

![Circuito del ejemplo 3.9: cinco lazos con corrientes horarias i1 a i5; lazo 1 arriba, con un resistor de 5 Ω; fila media con un resistor de 2 Ω, una fuente de 4 V con el terminal + a la izquierda y otro resistor de 2 Ω; rama izquierda con 2 Ω y una fuente de 10 V con el + arriba; resistor de 4 Ω vertical entre los lazos 2 y 3; rama derecha con 3 Ω y una fuente de 12 V con el + arriba; abajo, los lazos 4 y 5 con resistores de 1 Ω, 1 Ω, 4 Ω y 3 Ω y una fuente de 6 V con el + arriba.](img/cap03/fig-3-29.png)

*Planteo.*
El circuito sólo tiene resistores y fuentes de tensión independientes, y las cinco corrientes de lazo son horarias: vale la inspección, y $\mathbf{R}$ es de 5 × 5.
El lazo 1 es la ventana superior; los lazos 2 y 3, las ventanas del medio, a izquierda y derecha del resistor de 4 Ω; los lazos 4 y 5, las dos ventanas inferiores de la izquierda.
La fuente de 4 V está en la rama común de los lazos 1 y 2, y la de 6 V en la rama común de los lazos 5 y 3; las de 10 V y 12 V están en el contorno exterior.

*Ecuaciones.*
La diagonal suma las resistencias que recorre cada lazo:

$$
\begin{aligned}
R_{11} &= 5 + 2 + 2 = 9, & R_{22} &= 2 + 4 + 1 + 1 + 2 = 10, & R_{33} &= 2 + 3 + 4 = 9, \\
R_{44} &= 1 + 3 + 4 = 8, & R_{55} &= 1 + 3 = 4
\end{aligned}
$$

Fuera de la diagonal va, con signo menos, la resistencia de cada rama compartida: los dos resistores de 2 Ω de la fila media separan el lazo 1 de los lazos 2 y 3 ($R_{12} = R_{13} = -2$); el de 4 Ω vertical separa los lazos 2 y 3 ($R_{23} = -4$); los dos de 1 Ω separan el lazo 2 de los lazos 4 y 5 ($R_{24} = R_{25} = -1$), y el de 3 Ω inferior separa los lazos 4 y 5 ($R_{45} = -3$).
Los demás pares de lazos no tienen resistencias en común; los lazos 3 y 5 comparten sólo la fuente de 6 V, y $R_{35} = 0$.

El lado derecho es la subida neta de las fuentes al dar la vuelta horaria a cada lazo.
El lazo 1 recorre la fuente de 4 V de derecha a izquierda, de $-$ a $+$: $v_1 = 4$.
El lazo 2 sube por la fuente de 10 V y recorre la de 4 V de izquierda a derecha, de $+$ a $-$: $v_2 = 10 - 4 = 6$.
El lazo 3 baja por la fuente de 12 V y sube por la de 6 V: $v_3 = -12 + 6 = -6$.
El lazo 4 no tiene fuentes, y el lazo 5 baja por la de 6 V: $v_4 = 0$ y $v_5 = -6$.
En ohms y volts:

$$
\begin{bmatrix}
9 & -2 & -2 & 0 & 0 \\
-2 & 10 & -4 & -1 & -1 \\
-2 & -4 & 9 & 0 & 0 \\
0 & -1 & 0 & 8 & -3 \\
0 & -1 & 0 & -3 & 4
\end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \\ i_4 \\ i_5 \end{bmatrix}
=
\begin{bmatrix} 4 \\ 6 \\ -6 \\ 0 \\ -6 \end{bmatrix}
$$

Una fuente situada en una rama compartida figura en las dos ecuaciones con signos opuestos, como la de 4 V y la de 6 V; una fuente del contorno figura una sola vez.

*Solución.*
El libro deja el sistema planteado.
Resuelto con `numpy.linalg.solve` (cálculo propio):

$$
i_1 = 0.3829\,\text{A},\;\;
i_2 = 0.2110\,\text{A},\;\;
i_3 = -0.4878\,\text{A},\;\;
i_4 = -0.7184\,\text{A},\;\;
i_5 = -1.986\,\text{A}
$$

Las corrientes negativas indican que en los lazos 3, 4 y 5 la circulación real es antihoraria.

*Verificación.*
La suma de las cinco ecuaciones cancela todos los términos de las ramas compartidas y deja la LTK del contorno exterior.
Las sumas de las columnas de $\mathbf{R}$ son 5, 2, 3, 4 y 0 Ω, que son los resistores del contorno (5 Ω arriba, 2 Ω a la izquierda, 3 Ω a la derecha y 4 Ω abajo a la izquierda; el lazo 5 no tiene ninguno), y la suma del lado derecho es $-2\,\text{V}$, la subida de la fuente de 10 V menos la caída de la de 12 V:

$$
5\,i_1 + 2\,i_2 + 3\,i_3 + 4\,i_4 = 1.915 + 0.422 - 1.463 - 2.874 = -2.000\,\text{V}
$$

Balance de potencia, con las corrientes de rama que resultan de las de lazo.
La fuente de 10 V entrega $10\,i_2 = 2.110\,\text{W}$; la de 12 V, recorrida por $i_3$ hacia abajo, entrega $-12\,i_3 = 5.853\,\text{W}$; la de 6 V, por la que suben $i_3 - i_5 = 1.498\,\text{A}$, entrega $8.990\,\text{W}$; la de 4 V, por la que salen $i_1 - i_2 = 0.1719\,\text{A}$ de su terminal $+$, entrega $0.688\,\text{W}$.
El total, $17.64\,\text{W}$, es lo que absorben los diez resistores:

| Resistor | Corriente | Potencia |
|:--|:--|:--|
| 5 Ω, arriba | $i_1 = 0.3829\,\text{A}$ | $0.733\,\text{W}$ |
| 2 Ω, fila media, izquierda | $i_1 - i_2 = 0.1719\,\text{A}$ | $0.059\,\text{W}$ |
| 2 Ω, fila media, derecha | $i_1 - i_3 = 0.8707\,\text{A}$ | $1.516\,\text{W}$ |
| 2 Ω, rama izquierda | $i_2 = 0.2110\,\text{A}$ | $0.089\,\text{W}$ |
| 4 Ω, vertical central | $i_2 - i_3 = 0.6988\,\text{A}$ | $1.953\,\text{W}$ |
| 3 Ω, rama derecha | $-i_3 = 0.4878\,\text{A}$ | $0.714\,\text{W}$ |
| 1 Ω, izquierda | $i_2 - i_4 = 0.9294\,\text{A}$ | $0.864\,\text{W}$ |
| 1 Ω, derecha | $i_2 - i_5 = 2.197\,\text{A}$ | $4.827\,\text{W}$ |
| 4 Ω, abajo a la izquierda | $-i_4 = 0.7184\,\text{A}$ | $2.064\,\text{W}$ |
| 3 Ω, abajo | $i_4 - i_5 = 1.268\,\text{A}$ | $4.821\,\text{W}$ |

??? example "Código del ejemplo 3.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_9.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_9.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_9.m"
        ```

#### Problema de práctica 3.9: otra matriz de resistencias por inspección

Se pide escribir por inspección las ecuaciones de corriente de lazo de un circuito plano con cinco lazos, siete resistores y tres fuentes de tensión (p. 104).
Respuesta del libro: el sistema $\mathbf{R}\mathbf{i} = \mathbf{v}$ de la *Solución*; el libro no lo resuelve.

![Circuito del problema de práctica 3.9: a la izquierda, la fuente de 24 V (terminal + arriba) y un resistor de 50 Ω por arriba hasta el vértice superior de un rombo; lados izquierdos del rombo con resistores de 40 Ω y 80 Ω; lados derechos con la fuente de 12 V (terminal + arriba) y un resistor de 60 Ω; el vértice superior se une con el centro por 30 Ω y el centro con el vértice inferior por la fuente de 10 V, con el terminal − arriba; el vértice izquierdo se une con el centro por 10 Ω y el centro con el vértice derecho por 20 Ω; el vértice inferior se une con la fuente de 24 V por la línea inferior; corrientes i1 en el lazo exterior izquierdo e i2 a i5 en los cuatro triángulos del rombo, en sentido horario.](img/cap03/fig-3-30.png)

*Planteo.*
El cruce del centro del rombo es un nodo: allí se unen los resistores de 30 Ω, 10 Ω y 20 Ω y la fuente de 10 V.
Los cinco lazos son el exterior izquierdo ($i_1$: fuente de 24 V, 50 Ω, 40 Ω y 80 Ω) y los cuatro triángulos del rombo: arriba a la izquierda ($i_2$: 40 Ω, 30 Ω y 10 Ω), arriba a la derecha ($i_3$: 30 Ω, fuente de 12 V y 20 Ω), abajo a la izquierda ($i_4$: 10 Ω, 80 Ω y fuente de 10 V) y abajo a la derecha ($i_5$: 20 Ω, 60 Ω y fuente de 10 V).
Sólo hay resistores y fuentes de tensión independientes: el sistema se escribe por inspección.

*Ecuaciones.*
En la diagonal, la suma de las resistencias de cada lazo; fuera de ella, menos la resistencia que comparten dos lazos:

$$
\begin{gathered}
R_{11} = 50 + 40 + 80 = 170, \qquad R_{22} = 40 + 30 + 10 = 80, \qquad R_{33} = 30 + 20 = 50, \\
R_{44} = 10 + 80 = 90, \qquad R_{55} = 20 + 60 = 80, \\
R_{12} = -40, \qquad R_{14} = -80, \qquad R_{23} = -30, \qquad R_{24} = -10, \qquad R_{35} = -20
\end{gathered}
$$

Los lazos 4 y 5 comparten sólo la fuente de 10 V, sin resistor: $R_{45} = 0$.
A la derecha va la suma de las subidas de tensión de las fuentes en el sentido horario de cada lazo: el lazo 1 sube 24 V; el lazo 3 recorre la fuente de 12 V de $+$ a $-$ y baja 12 V; el lazo 4 recorre la de 10 V hacia abajo, de $-$ a $+$, y sube 10 V; el lazo 5 la recorre hacia arriba y baja 10 V.

*Solución.*

$$
\begin{bmatrix}
170 & -40 & 0 & -80 & 0 \\
-40 & 80 & -30 & -10 & 0 \\
0 & -30 & 50 & 0 & -20 \\
-80 & -10 & 0 & 90 & 0 \\
0 & 0 & -20 & 0 & 80
\end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \\ i_4 \\ i_5 \end{bmatrix}
=
\begin{bmatrix} 24 \\ 0 \\ -12 \\ 10 \\ -10 \end{bmatrix}
$$

Es el sistema del libro.
Resuelto, aunque el libro no lo pide:

$$
i_1 = 0.44229\,\text{A},
\quad
i_2 = 0.22190\,\text{A},
\quad
i_3 = -0.17429\,\text{A},
\quad
i_4 = 0.52891\,\text{A},
\quad
i_5 = -0.16857\,\text{A}
$$

*Verificación (análisis nodal y balance de potencia).*
Con la referencia en la línea inferior, el centro del rombo está a $-10\,\text{V}$ y el terminal $+$ de la fuente de 24 V, a 24 V.
Las incógnitas son el vértice izquierdo $v_L$ y el derecho $v_R$; el superior está a $v_R + 12$ por la fuente de 12 V, que forma un supernodo con esos dos vértices.
La LCK del vértice izquierdo y la del supernodo, multiplicadas por 80 y por 600, son

$$
11\,v_L - 2\,v_R = -56,
\qquad
-15\,v_L + 87\,v_R = -776
$$

y dan $v_L = -6.9299\,\text{V}$ y $v_R = -10.1143\,\text{V}$, con el vértice superior a $1.8857\,\text{V}$.
De ahí $i_1 = (24 - 1.8857)/50 = 0.44229\,\text{A}$ e $i_5 = v_R/60 = -0.16857\,\text{A}$, como por el análisis de lazo.
Balance de potencia: la fuente de 24 V entrega $24\,i_1 = 10.6149\,\text{W}$, la de 12 V entrega $-12\,i_3 = 2.0915\,\text{W}$ y la de 10 V, recorrida hacia abajo por $i_4 - i_5 = 0.69748\,\text{A}$, entrega $6.9748\,\text{W}$.
Los resistores absorben $9.7809 + 1.9428 + 0.6003 + 4.7090 + 0.9426 + 0.0007 + 1.7050 = 19.681\,\text{W}$ (50, 40, 80, 30, 10, 20 y 60 Ω), igual a $10.6149 + 2.0915 + 6.9748\,\text{W}$.
La matriz es simétrica, como corresponde a un circuito sin fuentes dependientes.

??? example "Código del problema de práctica 3.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_9.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_9.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_9.m"
        ```

### De la matriz de conductancias a la matriz de admitancias de barra

En una red de potencia los nodos se llaman **barras**.
Con corriente alterna en régimen permanente (capítulo 10) cada línea se representa por una **admitancia** compleja $y = g + jb$ en lugar de una conductancia, pero las reglas de inspección son idénticas.
El resultado es la matriz de admitancias de barra:

$$
\mathbf{I}_{\text{bus}} = \mathbf{Y}_{\text{bus}}\,\mathbf{V}_{\text{bus}}
$$

donde $\mathbf{V}_{\text{bus}}$ y $\mathbf{I}_{\text{bus}}$ son los fasores de tensión de barra y de corriente inyectada en cada barra.
Todo lo dicho para $\mathbf{G}$ vale para $\mathbf{Y}_{\text{bus}}$: es simétrica (sin transformadores desfasadores), es rala, y la suma de cada fila es la admitancia en derivación de la barra.

Las diferencias con este capítulo están en las fuentes y las cargas, no en la red.
En un flujo de carga no se conocen las corrientes inyectadas sino las potencias, $S_k = V_k I_k^{*}$, que dependen del producto de incógnitas; el sistema deja de ser lineal y se resuelve por iteraciones (Newton-Raphson), que en cada paso usan $\mathbf{Y}_{\text{bus}}$.
La aproximación de **flujo de carga de continua** vuelve a un sistema lineal con la misma estructura, $\mathbf{B}'\,\boldsymbol{\theta} = \mathbf{P}$: la matriz se forma por inspección con las susceptancias de las líneas y las incógnitas son los ángulos de las tensiones.

### Ejemplo propio 3.5: red de tres barras armada por inspección

Una red de continua tiene tres barras (1, 2 y 3) y el nodo de referencia 0.
Tres líneas unen las barras: 1-2 de $2\,\Omega$, 1-3 de $4\,\Omega$ y 2-3 de $5\,\Omega$.
En la barra 2 hay una carga de $10\,\Omega$ y en la barra 3 una de $5\,\Omega$, ambas a la referencia.
Un generador en la barra 1 se modela por su equivalente de Norton: $10\,\text{A}$ en paralelo con $20\,\Omega$ a la referencia; un generador pequeño en la barra 3 inyecta $2\,\text{A}$.
Se piden las tensiones de barra, la corriente en cada línea y las pérdidas; luego, el efecto de abrir la línea 1-3.

![Red original de tres barras: barras 1, 2 y 3 en fila, unidas por las líneas 1-2 de 2 Ω y 2-3 de 5 Ω, y por arriba la línea 1-3 de 4 Ω; en la barra 1, el generador como fuente de 10 A que inyecta desde tierra en paralelo con 20 Ω; cargas de 10 Ω en la barra 2 y de 5 Ω en la barra 3 a tierra; en la barra 3, un generador de 2 A que inyecta desde tierra.](img/cap03/esquema-red-tres-barras.png)

*Planteo.*
Con el generador de la barra 1 representado por su equivalente de Norton, la red tiene sólo resistores y fuentes de corriente independientes: la matriz nodal se escribe por inspección, con las tres tensiones de barra como incógnitas.
Conductancias en siemens: líneas $0.5$, $0.25$ y $0.2$; cargas $0.1$ y $0.2$; resistencia interna del generador $0.05$.

*Ecuaciones.*
En la diagonal, la suma de las conductancias de cada barra; fuera de ella, menos la de la línea que une cada par; a la derecha, las corrientes inyectadas:

$$
\mathbf{G} =
\begin{bmatrix}
0.5 + 0.25 + 0.05 & -0.5 & -0.25 \\
-0.5 & 0.5 + 0.2 + 0.1 & -0.2 \\
-0.25 & -0.2 & 0.25 + 0.2 + 0.2
\end{bmatrix}
=
\begin{bmatrix}
0.8 & -0.5 & -0.25 \\
-0.5 & 0.8 & -0.2 \\
-0.25 & -0.2 & 0.65
\end{bmatrix},
\qquad
\mathbf{i} =
\begin{bmatrix} 10 \\ 0 \\ 2 \end{bmatrix}
$$

Las sumas de fila, $0.05$, $0.1$ y $0.2$, son las conductancias a la referencia de cada barra.

*Solución.*
Por Cramer, con $\Delta = 0.1215$, $\Delta_1 = 5.4$, $\Delta_2 = 4.32$ y $\Delta_3 = 3.78$, las tensiones resultan múltiplos exactos de $1/9$:

$$
v_1 = \frac{400}{9} = 44.44\,\text{V},
\qquad
v_2 = \frac{320}{9} = 35.56\,\text{V},
\qquad
v_3 = \frac{280}{9} = 31.11\,\text{V}
$$

Corrientes en las líneas, $g\,(v_k - v_j)$: $4.444\,\text{A}$ de 1 a 2, $3.333\,\text{A}$ de 1 a 3 y $0.889\,\text{A}$ de 2 a 3.
Pérdidas en las líneas: $0.5 \cdot 8.889^2 + 0.25 \cdot 13.33^2 + 0.2 \cdot 4.444^2 = 87.90\,\text{W}$.

*Verificación.*
LCK en la barra 2: llegan $4.444\,\text{A}$ y salen $0.889\,\text{A}$ por la línea y $3.556\,\text{A}$ por la carga.
LCK en la barra 3: llegan $3.333 + 0.889 + 2 = 6.222\,\text{A}$ y la carga toma $0.2 \cdot 31.11 = 6.222\,\text{A}$.
Las fuentes entregan $10 \cdot 44.44 + 2 \cdot 31.11 = 506.7\,\text{W}$; la resistencia interna del generador absorbe $98.8\,\text{W}$, las cargas $126.4 + 193.6\,\text{W}$ y las líneas $87.9\,\text{W}$, que suman lo mismo.

*Abrir la línea 1-3.*
Retirar una línea de conductancia $g$ entre las barras $k$ y $j$ resta $g$ en $G_{kk}$ y $G_{jj}$ y suma $g$ en $G_{kj}$ y $G_{jk}$; ningún otro elemento cambia.
En forma matricial es una corrección de rango uno, $\mathbf{G}' = \mathbf{G} - g\,\mathbf{e}\,\mathbf{e}^{\mathsf T}$, con $\mathbf{e}$ el vector que tiene $+1$ en la barra $k$, $-1$ en la $j$ y ceros en las demás.
Aquí $g = 0.25\,\text{S}$ y $\mathbf{e} = (1, 0, -1)$:

$$
\mathbf{G}' =
\begin{bmatrix}
0.55 & -0.5 & 0 \\
-0.5 & 0.8 & -0.2 \\
0 & -0.2 & 0.4
\end{bmatrix}
\quad\Rightarrow\quad
v_1 = 55.56\,\text{V},\;\; v_2 = 41.11\,\text{V},\;\; v_3 = 25.56\,\text{V}
$$

Toda la potencia hacia la barra 3 pasa ahora por la barra 2: la línea 1-2 lleva $7.222\,\text{A}$ (antes $4.444\,\text{A}$), la 2-3 lleva $3.111\,\text{A}$, la tensión de la barra 3 cae de 31.1 V a 25.6 V y las pérdidas en las líneas suben a $152.7\,\text{W}$.
Ese es el tipo de compromiso que evalúa una optimización de topología: cada línea que se abre o se cierra es un cambio de rango uno en la matriz nodal, de bajo costo de recálculo, cuyo efecto sobre cargas de líneas, tensiones y pérdidas hay que medir.

??? example "Código del ejemplo propio 3.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/propio_3_5.cir"
        ```

    === "Python"

        ```python title="propio_3_5.py"
        --8<-- "src/course/apuntes/cap03/propio_3_5.py"
        ```

    === "Octave"

        ```matlab title="propio_3_5.m"
        --8<-- "src/course/apuntes/cap03/propio_3_5.m"
        ```

*Libro: sección 3.6, ecuaciones (3.21)–(3.26), figuras 3.26–3.30, ejemplos 3.8–3.9, pp. 100–104.*

## 3.7 Comparación del análisis nodal con el de lazo

Los dos métodos resuelven cualquier circuito plano, así que la elección es de economía.
Dos criterios deciden.

**Cuántas ecuaciones da cada uno.**
Cada fuente de tensión ahorra una ecuación nodal (fija una tensión o una restricción de supernodo) y cada fuente de corriente ahorra una de lazo.
Un cálculo rápido antes de empezar:

$$
N_{\text{nodal}} = (n - 1) - (\text{fuentes de tensión}),
\qquad
N_{\text{lazo}} = (b - n + 1) - (\text{fuentes de corriente})
$$

La fórmula explica la regla práctica.
Un elemento en paralelo agrega una rama sin agregar nodos: sube el número de lazos.
Un elemento en serie agrega una rama y un nodo: sube el número de nodos.
Además, cada fuente descuenta del método en el que se trata aparte.
El libro lo enuncia como regla: las redes con muchos elementos en serie, fuentes de tensión o superlazos favorecen el análisis de lazo; las que tienen muchos elementos en paralelo, fuentes de corriente o supernodos, el nodal.

El origen de las dos fórmulas está en las secciones anteriores.
En el nodal hay $n - 1$ tensiones de nodo; una fuente de tensión a la referencia fija una de ellas, y una entre dos nodos reemplaza dos LCK por una LCK de supernodo, de modo que cada fuente de tensión quita una ecuación con varios términos.
En el de lazo hay $b - n + 1$ corrientes; una fuente de corriente en el borde fija una, y una compartida reemplaza dos LTK por una de superlazo.
Las restricciones no se cuentan porque se usan por sustitución, antes de resolver.

El recuento aplicado a los ejemplos del capítulo:

| Circuito | $b$ | $n$ | Fuentes de tensión | Fuentes de corriente | $N_{\text{nodal}}$ | $N_{\text{lazo}}$ |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|
| Ejemplo 3.1 | 5 | 3 | 0 | 2 | 2 | 1 |
| Ejemplo 3.4 | 8 | 5 | 2 | 1 | 2 | 3 |
| Ejemplo 3.5 | 6 | 5 | 2 | 0 | 2 | 2 |
| Ejemplo 3.6 | 6 | 4 | 2 | 0 | 1 | 3 |
| Ejemplo 3.7 | 8 | 5 | 1 | 2 | 3 | 2 |
| Ejemplo 3.10 | 6 | 4 | 1 | 1 | 2 | 2 |

Las fuentes dependientes cuentan como las independientes del mismo tipo: la fuente de tensión controlada del ejemplo 3.6 fija una tensión de nodo, y la de corriente controlada del ejemplo 3.7 forma un superlazo.
La tabla confirma lo observado al resolverlos: el ejemplo 3.6 se reduce a una ecuación por análisis nodal y el 3.7 a dos por análisis de lazo.
En el ejemplo 3.1 el análisis de lazo daría una sola ecuación, porque las dos fuentes de corriente quitan dos de las tres ecuaciones de lazo.
El recuento es una cota, no un valor exacto: en el ejemplo 3.5, combinar antes los resistores de 6 Ω y 4 Ω en serie elimina un nodo y deja una sola ecuación nodal, que es la que se usó para verificarlo.

**Qué se quiere calcular.**
El nodal da como resultado tensiones y el de lazo corrientes; elegir el que da directamente la respuesta pedida ahorra cálculos al final.

Hay además razones de alcance:

| | Análisis nodal | Análisis de lazo |
|:--|:--|:--|
| Circuitos no planos | sí | no |
| Fuente que se trata aparte | de tensión (supernodo) | de corriente (superlazo) |
| Programación | directa: se estampa elemento por elemento | requiere encontrar las mallas del dibujo |
| Uso en simuladores y en redes de potencia | PSpice, ngspice, $\mathbf{Y}_{\text{bus}}$ | poco usado |
| Amplificadores operacionales (cap. 5) | natural | poco conveniente: las condiciones del amplificador (corriente de entrada nula, entradas a igual tensión) son condiciones sobre nodos |

Saber los dos sirve también para comprobar: resolver por un método y verificar por el otro es la mejor forma de detectar un error de signo.

!!! warning "Errata del libro"
    Sección 3.7, p. 105, dice que para circuitos con transistores no hay otro método que el análisis de lazo; debe decir que sirven los dos métodos, porque el propio ejemplo 3.13 del libro resuelve un circuito con transistor también por análisis nodal.

El ejemplo propio 3.7, en la sección 3.9, muestra que, con el modelo del transistor, el nodal resulta incluso directo.
Lo que sí hace falta, con cualquiera de los dos, es reemplazar antes el transistor por su modelo con fuente controlada (p. 109).

### Ejemplo propio 3.6: el mismo circuito por los dos métodos

Una escalera de resistores se alimenta con una fuente de 30 V entre el nodo 0 (referencia) y el nodo $a$.
De $a$ al nodo 1 hay $2\,\Omega$; del nodo 1 a la referencia, $4\,\Omega$; del nodo 1 al nodo 2, $8\,\Omega$; del nodo 2 a la referencia, dos resistores en paralelo de $6\,\Omega$ y $12\,\Omega$.
Se pide resolverla por los dos métodos y comparar el trabajo.

![Escalera original: fuente de 30 V de tierra (nodo 0) al nodo a, con el terminal + en a; resistor de 2 Ω de a al nodo 1; resistor de 4 Ω del nodo 1 a tierra; resistor de 8 Ω del nodo 1 al nodo 2; resistores de 6 Ω y 12 Ω en paralelo del nodo 2 a tierra; corrientes de lazo i1, i2, i3 en sentido horario.](img/cap03/esquema-escalera.png)

*Planteo.*
Antes de escribir ecuaciones se cuentan las de cada método.
Hay $b = 6$ ramas y $n = 4$ nodos, así que $l = 3$ lazos.
Nodal: $3 - 1 = 2$ ecuaciones (la fuente fija $v_a = 30\,\text{V}$).
Lazos: $3 - 0 = 3$ ecuaciones.
Conviene el nodal; aquí se hacen los dos para comparar.

*Ecuaciones.*
Por análisis nodal, con $v_1$ y $v_2$ como incógnitas:

$$
\begin{bmatrix} \tfrac12 + \tfrac14 + \tfrac18 & -\tfrac18 \\[2pt] -\tfrac18 & \tfrac18 + \tfrac16 + \tfrac1{12} \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
=
\begin{bmatrix} 30/2 \\ 0 \end{bmatrix}
$$

La fuente de tensión con su resistor de 2 Ω en serie entra como una corriente $30/2$ hacia el nodo 1 más una conductancia $1/2$ en la diagonal.
Por análisis de lazo, con el lazo 1 en la fuente, el resistor de 2 Ω y el de 4 Ω, el lazo 2 en los de 4 Ω, 8 Ω y 6 Ω, y el lazo 3 en los de 6 Ω y 12 Ω:

$$
\begin{bmatrix} 6 & -4 & 0 \\ -4 & 18 & -6 \\ 0 & -6 & 18 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 30 \\ 0 \\ 0 \end{bmatrix}
$$

*Solución.*
Nodal: la segunda fila, $-\tfrac18 v_1 + \tfrac38 v_2 = 0$, da $v_1 = 3v_2$; en la primera, $\tfrac78 \cdot 3v_2 - \tfrac18 v_2 = \tfrac{20}{8} v_2 = 15$:

$$
v_2 = 6\,\text{V},
\qquad
v_1 = 18\,\text{V}
$$

De lazo: la tercera fila da $i_3 = i_2/3$; la segunda, $-4i_1 + 16i_2 = 0$, es decir $i_2 = i_1/4$; la primera, $6i_1 - i_1 = 30$:

$$
i_1 = 6\,\text{A},
\qquad
i_2 = 1.5\,\text{A},
\qquad
i_3 = 0.5\,\text{A}
$$

*Verificación (comparación de los dos métodos y balance de potencia).*
Las dos soluciones coinciden: $v_1 = 4(i_1 - i_2) = 18\,\text{V}$ y $v_2 = 12\,i_3 = 6\,\text{V}$.
Corrientes de rama: 6 A en el de 2 Ω, 4.5 A en el de 4 Ω, 1.5 A en el de 8 Ω, 1 A en el de 6 Ω y 0.5 A en el de 12 Ω.
La fuente entrega $30 \cdot 6 = 180\,\text{W}$ y los resistores absorben $72 + 81 + 18 + 6 + 3 = 180\,\text{W}$.
El lazo 3 existe sólo porque hay dos resistores en paralelo; reemplazándolos por su equivalente de 4 Ω, el análisis de lazo también bajaría a dos ecuaciones.
Simplificar antes de plantear es parte de la elección.

??? example "Código del ejemplo propio 3.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/propio_3_6.cir"
        ```

    === "Python"

        ```python title="propio_3_6.py"
        --8<-- "src/course/apuntes/cap03/propio_3_6.py"
        ```

    === "Octave"

        ```matlab title="propio_3_6.m"
        --8<-- "src/course/apuntes/cap03/propio_3_6.m"
        ```

*Libro: sección 3.7, pp. 104–105.*

## 3.8 Análisis de circuitos con PSpice

PSpice, el simulador que usa el libro, es una versión comercial con editor de esquemas (apéndice D del libro) de SPICE, la familia de simuladores de circuitos que se originó en Berkeley en los años setenta.
Aquí se usa ngspice, libre, que lee el mismo formato de texto.
Para un circuito de continua el simulador aplica el procedimiento de este capítulo: forma la matriz nodal estampando cada elemento, agrega una fila por cada fuente de tensión (análisis nodal modificado) y resuelve el sistema.

### El archivo de circuito (netlist)

Un circuito se describe con una línea por elemento: nombre, nodo positivo, nodo negativo y valor.
La primera letra del nombre indica el tipo de elemento: `R` resistor, `V` fuente de tensión, `I` fuente de corriente, `E` fuente de tensión controlada por tensión, `F` fuente de corriente controlada por corriente.
El nodo `0` es siempre la referencia.
La primera línea del archivo es un título y la orden `.op` pide el punto de operación en continua.

Convenciones que conviene conocer:

- en una fuente de corriente `I nA nB valor`, la corriente circula dentro de la fuente de `nA` a `nB`, es decir, se inyecta en `nB`;
- de una fuente de tensión el simulador informa la corriente que entra por su terminal positivo (`v1#branch` en ngspice): si la fuente entrega potencia, esa corriente es negativa;
- para medir una corriente se intercala una fuente de tensión de 0 V, que hace de amperímetro ideal (en PSpice se usa el seudocomponente IPROBE).

El ejemplo de la red de tres barras de la sección 3.6 queda así:

```spice
Red de tres barras (apuntes, seccion 3.6)
Ig  0 1 DC 10
Rg  1 0 20
I3  0 3 DC 2
R12 1 2 2
R13 1 3 4
R23 2 3 5
Rc2 2 0 10
Rc3 3 0 5
.op
.end
```

La salida da $v(1) = 44.44$, $v(2) = 35.56$ y $v(3) = 31.11$, los mismos valores de la solución por inspección.

Las fuentes controladas llevan, además de sus dos nodos, la descripción de la variable de control:

- `E nombre n+ n- c+ c- ganancia` es una fuente de tensión cuyo valor es la ganancia por la tensión entre los nodos `c+` y `c-`;
- `F nombre n+ n- Vcontrol ganancia` es una fuente de corriente cuyo valor es la ganancia por la corriente de la fuente de tensión `Vcontrol`; si la rama de control no tiene una fuente de tensión, se intercala una de 0 V.

### Qué hace el simulador con el archivo

El libro presenta PSpice a través de su editor de esquemas: se dibuja el circuito con las piezas VDC e IDC para las fuentes de cd, se agregan los seudocomponentes VIEWPOINT, que muestra la tensión de un nodo, e IPROBE, que muestra la corriente de una rama, y se ejecuta la simulación.
El editor traduce el dibujo a un archivo de texto como el anterior, y es ese archivo lo que el programa resuelve.

Con el archivo, el simulador forma el sistema del análisis nodal modificado:

1. numera los nodos y reserva una incógnita por cada tensión de nodo y otra por la corriente de cada fuente de tensión;
2. estampa cada resistor en la matriz, como en la sección 3.6, y cada fuente de corriente en el lado derecho;
3. agrega por cada fuente de tensión una fila con su restricción ($v_a - v_b = V_s$, o la relación de control si es dependiente) y una columna que lleva su corriente a las LCK de sus dos nodos;
4. resuelve el sistema lineal por eliminación.

No forma supernodos: conservar la corriente de cada fuente de tensión como incógnita resulta más sencillo de programar que fusionar ecuaciones, y además entrega esas corrientes como resultado.
El libro advierte una limitación que es consecuencia de este modo de trabajo: el simulador sólo calcula con valores numéricos de todos los componentes, y no entrega fórmulas.
Por eso no reemplaza el análisis a mano, que muestra de qué depende cada resultado; lo comprueba.

### Ejemplo 3.10 del libro: tensiones de nodo con el simulador

Se piden las tensiones de nodo de un circuito con una fuente de 120 V, cuatro resistores y una fuente de 3 A, calculadas con PSpice (pp. 105–106).

![Circuito del ejemplo 3.10: fuente de 120 V del nodo 0 al nodo 1, con el terminal + en 1; resistor de 20 Ω de 1 a 2; resistor de 30 Ω de 2 a 0; resistor de 10 Ω de 2 a 3; resistor de 40 Ω de 3 a 0 y fuente de 3 A que inyecta en el nodo 3.](img/cap03/fig-3-31.png)

*Planteo.*
El libro dibuja el circuito en el editor de esquemas y lee las tensiones en la salida del programa.
Aquí se plantea a mano el mismo análisis nodal que el simulador resuelve, para comparar.
La fuente de 120 V va de la referencia al nodo 1, así que $V_1 = 120\,\text{V}$ es dato (caso 1 de la sección 3.3) y quedan dos incógnitas, $V_2$ y $V_3$.

*Ecuaciones.*
Con la convención «resistores salen, fuentes entran»:

$$
\begin{aligned}
\text{nodo 2:}\quad & \frac{V_2 - 120}{20} + \frac{V_2}{30} + \frac{V_2 - V_3}{10} = 0 \\
\text{nodo 3:}\quad & \frac{V_3 - V_2}{10} + \frac{V_3}{40} = 3
\end{aligned}
$$

Multiplicadas por 60 y por 40:

$$
\begin{bmatrix} 11 & -6 \\ -4 & 5 \end{bmatrix}
\begin{bmatrix} V_2 \\ V_3 \end{bmatrix}
=
\begin{bmatrix} 360 \\ 120 \end{bmatrix}
$$

El término 360 es el aporte de la fuente de tensión: la corriente $120/20 = 6\,\text{A}$ que el resistor de 20 Ω llevaría al nodo 2 si este estuviera a 0 V, multiplicada por 60.

*Solución.*
Por Cramer, $\Delta = 55 - 24 = 31$, $\Delta_2 = 360 \cdot 5 + 6 \cdot 120 = 2520$ y $\Delta_3 = 11 \cdot 120 + 4 \cdot 360 = 2760$:

$$
V_2 = \frac{2520}{31} = 81.29\,\text{V},
\qquad
V_3 = \frac{2760}{31} = 89.03\,\text{V}
$$

Son los valores que informa el simulador (el libro copia de la salida 81.2900 y 89.0320).
En el netlist de la caja de código, el circuito ocupa seis líneas, una por elemento, y la orden `.op`.

*Verificación.*
El nodo 3 queda a mayor tensión que el nodo 2: la fuente de 3 A inyecta en el nodo 3 y parte de esa corriente, $(89.03 - 81.29)/10 = 0.774\,\text{A}$, va hacia el nodo 2 por el resistor de 10 Ω; el resto, $89.03/40 = 2.226\,\text{A}$, baja por el de 40 Ω.
La fuente de 120 V aporta $(120 - 81.29)/20 = 1.935\,\text{A}$, y por el resistor de 30 Ω bajan $1.935 + 0.774 = 2.710\,\text{A}$, igual a $81.29/30$.
Balance de potencia: la fuente de 120 V entrega $120 \cdot 1.935 = 232.3\,\text{W}$ y la de 3 A, $3 \cdot 89.03 = 267.1\,\text{W}$, en total $499.4\,\text{W}$; los resistores absorben $74.9 + 220.3 + 6.0 + 198.2 = 499.4\,\text{W}$ (20 Ω, 30 Ω, 10 Ω y 40 Ω).

??? example "Código del ejemplo 3.10"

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

#### Problema de práctica 3.10: una fuente de corriente entre dos nodos

Se piden, con el simulador, las tensiones de nodo de un circuito con una fuente de 2 A entre los nodos 1 y 2, cinco resistores y una fuente de 200 V en el nodo 3 (p. 106).
Respuesta del libro: $V_1 = 240\,\text{V}$, $V_2 = 57.14\,\text{V}$, $V_3 = 200\,\text{V}$; el valor de $V_1$ es una errata.

!!! warning "Errata del libro"
    Problema de práctica 3.10, p. 106, dice $V_1 = 240\,\text{V}$; debe decir $V_1 = -40\,\text{V}$, porque la fuente de 2 A saca su corriente del nodo 1 por los resistores de 30 Ω y 60 Ω a tierra: $V_1/30 + V_1/60 = -2$.

Todo indica que el signo menos se imprimió como un 2; $V_2$ y $V_3$ están bien.

![Circuito del problema de práctica 3.10: fuente de 2 A en la rama superior, que lleva corriente del nodo 1 al nodo 2; del nodo 1 bajan a la referencia un resistor de 30 Ω y, en diagonal, uno de 60 Ω; del nodo 2 bajan, en diagonal, uno de 50 Ω y uno de 25 Ω; un resistor de 100 Ω une el nodo 2 con el nodo 3, y del nodo 3 baja a la referencia (nodo 0) la fuente de 200 V, con el terminal + arriba.](img/cap03/fig-3-33.png)

*Planteo.*
El libro dibuja el circuito en el editor de esquemas; aquí se plantea a mano el análisis nodal que el simulador resuelve.
La fuente de 200 V va de la referencia al nodo 3: $V_3 = 200\,\text{V}$ es dato y quedan dos incógnitas, $V_1$ y $V_2$.
La fuente de 2 A es la única conexión entre el nodo 1 y el resto del circuito, fuera de la referencia: el nodo 1 no comparte ningún resistor con el nodo 2, y su ecuación queda desacoplada.

*Ecuaciones.*
Con la convención «resistores salen, fuentes entran», del nodo 1 sale la corriente de la fuente y al nodo 2 entra:

$$
\begin{aligned}
\text{nodo 1:}\quad & \frac{V_1}{30} + \frac{V_1}{60} = -2 \\
\text{nodo 2:}\quad & \frac{V_2}{50} + \frac{V_2}{25} + \frac{V_2 - 200}{100} = 2
\end{aligned}
$$

Multiplicadas por 60 y por 100: $3V_1 = -120$ y $7V_2 - 200 = 200$.

*Solución.*

$$
V_1 = -40\,\text{V},
\qquad
V_2 = \frac{400}{7} = 57.143\,\text{V},
\qquad
V_3 = 200\,\text{V}
$$

La matriz nodal es diagonal: cada tensión sale de su propia ecuación.
$V_1$ es negativa porque los 2 A que la fuente retira del nodo 1 sólo pueden llegar desde la referencia, subiendo por los resistores de 30 Ω y 60 Ω.

*Verificación (balance de potencia).*
La fuente de 200 V entrega $(200 - 57.143)/100 = 1.4286\,\text{A}$ por su terminal $+$, es decir $285.714\,\text{W}$.
La de 2 A lleva su corriente del nodo 1 ($-40\,\text{V}$) al nodo 2 ($57.143\,\text{V}$), de menor a mayor potencial, y entrega $2 \cdot 97.143 = 194.286\,\text{W}$.
Los resistores absorben $53.333 + 26.667 + 65.306 + 130.612 + 204.082 = 480.000\,\text{W}$ (30, 60, 50, 25 y 100 Ω), igual a $285.714 + 194.286\,\text{W}$.
Con $V_1 = 240\,\text{V}$ el balance no cerraría: los resistores del nodo 1 absorberían $2880\,\text{W}$ y la fuente de 2 A tomaría potencia en lugar de entregarla.

??? example "Código del problema de práctica 3.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_10.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_10.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_10.m"
        ```

### Ejemplo 3.11 del libro: fuente de tensión controlada por tensión

Se piden tres corrientes de un circuito alimentado con 24 V que tiene una fuente de tensión controlada de valor $3v_o$, donde $v_o$ es la tensión del resistor de 4 Ω de la derecha; el libro las obtiene con PSpice (pp. 106–107).

![Circuito del ejemplo 3.11: fuente de 24 V a la izquierda con el + arriba; resistor de 4 Ω hasta un nodo con un resistor de 2 Ω a tierra (corriente i1); de ahí, un resistor de 2 Ω y la fuente controlada 3vo, con el + a la derecha, hasta otro nodo con un resistor de 8 Ω a tierra (corriente i2); un resistor de 1 Ω une por arriba los dos nodos; a la derecha, un resistor de 4 Ω a tierra con la corriente i3 y la tensión vo.](img/cap03/fig-3-34.png)

*Planteo.*
El libro conecta en el esquema una fuente E con ganancia 3, cuya entrada es la tensión del resistor de 4 Ω, e intercala tres IPROBE en las ramas de $i_1$, $i_2$ e $i_3$.
Aquí se resuelve a mano por análisis nodal, lo que permite ver por qué resultan esos valores.
Con la referencia en la línea inferior, sean $v_a$ la tensión del nodo de la izquierda (donde se unen los resistores de 4 Ω, 2 Ω a tierra, 2 Ω y 1 Ω), $v_x$ la del punto entre el resistor de 2 Ω y la fuente controlada, y $v_b$ la del nodo de la derecha, que es también $v_o$.
El extremo de la fuente de 24 V está a 24 V.
La fuente controlada une $x$ y $b$, ninguno en la referencia: forman un supernodo, con el terminal $+$ en $b$.

*Ecuaciones.*
La restricción del supernodo es $v_b - v_x = 3v_o = 3v_b$, es decir

$$
v_x = -2\,v_b
$$

LCK en el nodo $a$ y en el supernodo $\{x, b\}$, con las corrientes de los resistores como salientes:

$$
\begin{aligned}
\text{nodo } a\text{:}\quad & \frac{v_a - 24}{4} + \frac{v_a}{2} + \frac{v_a - v_b}{1} + \frac{v_a - v_x}{2} = 0 \\
\text{supernodo:}\quad & \frac{v_x - v_a}{2} + \frac{v_b - v_a}{1} + \frac{v_b}{8} + \frac{v_b}{4} = 0
\end{aligned}
$$

*Solución.*
Con $v_x = -2v_b$, el último término de la primera ecuación es $(v_a + 2v_b)/2 = v_a/2 + v_b$, que cancela el $-v_b$ del término anterior:

$$
2.25\,v_a = 6
\quad\Rightarrow\quad
v_a = 2.667\,\text{V}
$$

En la segunda, $(v_x - v_a)/2 = -v_b - v_a/2$ cancela el $v_b$ del segundo término y queda $0.375\,v_b = 1.5\,v_a$:

$$
v_b = 4\,v_a = 10.67\,\text{V},
\qquad
v_x = -21.33\,\text{V}
$$

Las corrientes pedidas son

$$
i_1 = \frac{v_a}{2} = 1.333\,\text{A},
\qquad
i_2 = \frac{v_b}{8} = 1.333\,\text{A},
\qquad
i_3 = \frac{v_b}{4} = 2.667\,\text{A}
$$

(el libro escribe $i_3 = 2.67\,\text{A}$, con una cifra menos).
La igualdad de $i_1$ e $i_2$ es una coincidencia de los valores: $v_b = 4v_a$ y el resistor de 8 Ω tiene cuatro veces la resistencia del de 2 Ω.

*Verificación.*
LCK en el nodo $b$, que el supernodo no usó por separado: por el resistor de 1 Ω circulan $v_b - v_a = 8\,\text{A}$ de $b$ hacia $a$, y por la fuente controlada llegan a $b$ los $(v_a - v_x)/2 = 12\,\text{A}$ del resistor de 2 Ω; la diferencia, $4\,\text{A}$, es $i_2 + i_3$.
Balance de potencia: la fuente de 24 V entrega $24 \cdot (24 - 2.667)/4 = 24 \cdot 5.333 = 128\,\text{W}$.
La fuente controlada tiene $3v_o = 32\,\text{V}$ entre sus terminales y $12\,\text{A}$ que salen por el $+$: entrega $384\,\text{W}$.
Los resistores absorben $113.78 + 3.56 + 64 + 288 + 14.22 + 28.44 = 512\,\text{W}$ (4 Ω de la fuente, 2 Ω a tierra, 1 Ω, 2 Ω en serie con la fuente controlada, 8 Ω y 4 Ω), igual a $128 + 384\,\text{W}$.
La fuente controlada entrega tres veces más potencia que la independiente: es un elemento activo, y la energía proviene de la alimentación del dispositivo que el modelo representa.

El netlist de la caja de código usa el elemento `E1 b x b 0 3` para la fuente controlada y tres fuentes de 0 V como amperímetros.
Este ejemplo y el anterior, con sus problemas de práctica, están resueltos en ngspice, Python y Octave en la página de [ejercicios resueltos del capítulo](../exercises/sadiku-cap03.md), donde además el netlist se puede editar y simular en el navegador.
El problema 3.93 del libro pide este mismo cálculo a mano.

??? example "Código del ejemplo 3.11"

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

#### Problema de práctica 3.11: fuente de corriente controlada por corriente

Se piden, con el simulador, las corrientes $i_1$, $i_2$ e $i_3$ de un circuito con una fuente de 10 V, una fuente de 2 A y una fuente de corriente controlada que copia la corriente $i_1$ del resistor de 4 Ω (p. 107).
Respuesta del libro: $i_1 = -0.4286\,\text{A}$, $i_2 = 2.286\,\text{A}$, $i_3 = 2\,\text{A}$.

![Circuito del problema de práctica 3.11: a la izquierda, un resistor de 2 Ω en serie con la fuente de 10 V (terminal + arriba) baja de un nodo a la referencia; del mismo nodo bajan un resistor de 1 Ω, con la corriente i2, y sale hacia la derecha la fuente de 2 A; por arriba, un resistor de 4 Ω con la corriente i1 hacia la derecha une ese nodo con el de la derecha; del nodo de la derecha bajan la fuente controlada i1, con la flecha hacia abajo, y un resistor de 2 Ω con la corriente i3.](img/cap03/fig-3-36.png)

*Planteo.*
El circuito tiene dos nodos además de la referencia: $L$, a la izquierda, y $R$, a la derecha.
La fuente de 2 A y el resistor de 4 Ω están en paralelo entre $L$ y $R$; la variable de control es $i_1 = (v_L - v_R)/4$.
En SPICE, una fuente controlada por corriente (elemento F) toma la corriente de control de una fuente de tensión: el netlist de la caja de código intercala para eso una fuente de 0 V en serie con el resistor de 4 Ω.

*Ecuaciones.*
Con la convención «resistores salen, fuentes entran»:

$$
\begin{aligned}
\text{nodo } L\text{:}\quad & \frac{v_L - 10}{2} + \frac{v_L}{1} + \frac{v_L - v_R}{4} = -2 \\
\text{nodo } R\text{:}\quad & \frac{v_R - v_L}{4} + \frac{v_R}{2} = 2 - i_1
\end{aligned}
$$

*Solución.*
En el nodo $R$, el primer término es $-i_1$ y se cancela con el $-i_1$ de la derecha: $v_R/2 = 2$, es decir $v_R = 4\,\text{V}$ e $i_3 = 2\,\text{A}$.
La fuente controlada retira de $R$ exactamente la corriente que llega por el resistor de 4 Ω, y el resistor de 2 Ω recibe sólo los 2 A de la fuente independiente.
La ecuación del nodo $L$, multiplicada por 4, queda $7v_L - v_R = 12$, de donde $v_L = 16/7 = 2.2857\,\text{V}$:

$$
i_1 = \frac{2.2857 - 4}{4} = -0.42857\,\text{A},
\qquad
i_2 = \frac{v_L}{1} = 2.2857\,\text{A},
\qquad
i_3 = 2\,\text{A}
$$

El signo de $i_1$ indica que la corriente del resistor de 4 Ω circula de derecha a izquierda.

*Verificación (LCK y balance de potencia).*
Por la rama de la fuente de 10 V suben $(10 - 2.2857)/2 = 3.8571\,\text{A}$ hacia $L$; de $L$ salen $2.2857\,\text{A}$ por el resistor de 1 Ω, 2 A por la fuente y $-0.4286\,\text{A}$ por el de 4 Ω, que suman $3.8571\,\text{A}$.
La fuente de 10 V entrega $38.571\,\text{W}$; la de 2 A lleva su corriente de 2.2857 V a 4 V y entrega $3.429\,\text{W}$; la controlada lleva $0.4286\,\text{A}$ de la referencia a 4 V y entrega $1.714\,\text{W}$.
Los resistores absorben $29.755 + 5.224 + 0.735 + 8 = 43.714\,\text{W}$ (2 Ω de la izquierda, 1 Ω, 4 Ω y 2 Ω de la derecha), igual a $38.571 + 3.429 + 1.714\,\text{W}$.

??? example "Código del problema de práctica 3.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_11.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_11.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_11.m"
        ```

*Libro: sección 3.8, figuras 3.31–3.36, ejemplos 3.10–3.11, pp. 105–107; apéndice D.*

## 3.9 Aplicaciones: circuitos de continua con transistores

### El transistor bipolar y sus relaciones

El transistor es el dispositivo activo de tres terminales con el que se construyen los circuitos electrónicos.
Hay dos familias, los transistores de unión bipolar (BJT) y los de efecto de campo (FET); el libro trata sólo los primeros, y con el detalle necesario para aplicarles los métodos del capítulo.
El transistor bipolar de unión (BJT) es un dispositivo de tres terminales: emisor (E), base (B) y colector (C).
Hay dos tipos, npn y pnp; aquí se usa el npn, con las corrientes de base y de colector entrando y la de emisor saliendo.
Visto como un nodo generalizado, cumple la LCK y la LTK como cualquier otra parte del circuito:

$$
I_E = I_B + I_C
\tag{3.27}
$$

$$
V_{CE} + V_{EB} + V_{BC} = 0
\tag{3.28}
$$

En (3.28) los subíndices indican el orden de los terminales: $V_{CE}$ es la tensión del colector respecto del emisor, y $V_{EB} = -V_{BE}$.
La ecuación dice que, de las tres tensiones entre terminales, sólo dos son independientes: $V_{CE} = V_{CB} + V_{BE}$.
Lo mismo ocurre con las corrientes en (3.27).

El transistor tiene tres modos de operación: corte, saturación y activo.
El modo **activo** es el de los amplificadores, y en él valen relaciones lineales sencillas:

- la juntura base-emisor se comporta como un diodo en conducción, con $V_{BE} \approx 0.7\,\text{V}$;
- la corriente de colector es proporcional a la de emisor y a la de base:

$$
I_C = \alpha\, I_E
\tag{3.29}
$$

$$
I_C = \beta\, I_B
\tag{3.30}
$$

$\alpha$ (ganancia de corriente en base común) está entre 0.98 y 0.999 y $\beta$ (ganancia en emisor común) entre 50 y 1000.
Combinando con (3.27):

$$
I_E = (1 + \beta)\, I_B
\tag{3.31}
$$

$$
\beta = \frac{\alpha}{1 - \alpha}
\tag{3.32}
$$

Las dos últimas se obtienen de las anteriores.
Al reemplazar (3.30) en (3.27), $I_E = I_B + \beta I_B$, que es (3.31).
Al dividir (3.30) por (3.31),

$$
\alpha = \frac{I_C}{I_E} = \frac{\beta I_B}{(1 + \beta) I_B} = \frac{\beta}{1 + \beta}
$$

y al despejar $\beta$ de esa relación, $\alpha + \alpha\beta = \beta$, resulta (3.32).
El libro interpreta $\alpha$ como la fracción de los electrones inyectados por el emisor que llega al colector; la fracción restante, $1 - \alpha$, es la corriente de base.
Como $\alpha$ es cercano a 1, el denominador de (3.32) es pequeño y $\beta$ es grande y sensible a $\alpha$:

| $\alpha$ | $1 - \alpha$ | $\beta = \alpha/(1 - \alpha)$ |
|:-:|:-:|:-:|
| 0.98 | 0.02 | 49 |
| 0.99 | 0.01 | 99 |
| 0.999 | 0.001 | 999 |

Los extremos de la tabla coinciden con los rangos que da el libro para los dos parámetros.
Una variación de 2 % en $\alpha$ multiplica $\beta$ por veinte: por eso $\beta$ varía mucho de un transistor a otro del mismo tipo, y un circuito bien diseñado no debe depender de su valor exacto (el último ejemplo de la sección lo muestra).

Con $\alpha = 0.99$, por ejemplo, $\beta = 99$: una corriente de base cien veces menor gobierna la de colector.
Esa es la ganancia que hace del transistor un amplificador.
Los amplificadores con transistores entregan así potencia apreciable a un altavoz o a un motor a partir de una señal débil; la potencia no la crea el transistor, la toma de la fuente de alimentación del colector.

### El modelo de continua

![Transistor npn y su modelo de continua: a) símbolo con la corriente de base IB y las tensiones VBE y VCE; b) modelo con una fuente de tensión VBE entre base y emisor y una fuente de corriente controlada βIB entre colector y emisor.](img/cap03/fig-3-40.png)

Las relaciones del modo activo dicen que, entre sus terminales, el transistor se puede reemplazar por dos elementos ya conocidos (figura 3.40):

- entre base y emisor, una fuente de tensión independiente de $0.7\,\text{V}$;
- entre colector y emisor, una fuente de corriente controlada por corriente, de valor $\beta I_B$.

Con el transistor reemplazado, el circuito es lineal y se resuelve con cualquiera de los dos métodos del capítulo.
La fuente de 0.7 V entre base y emisor forma un supernodo si ninguno de los dos terminales está en la referencia; la fuente controlada forma un superlazo si está entre dos lazos.
Este modelo justifica las fuentes dependientes de la sección 1.6: casi cualquier dispositivo activo se describe, en su zona lineal, con alguna de ellas.

El libro advierte que un circuito con el símbolo del transistor no se puede resolver directamente por análisis nodal: entre sus terminales no hay una relación del tipo «conductancia por diferencia de tensiones», que es lo que el método necesita de cada rama.
Una vez puesto el modelo, sus dos elementos son fuentes como las de las secciones anteriores y el análisis nodal se aplica como en la sección 3.3.
El análisis de lazo con el símbolo del transistor, como lo usa el libro, aplica en realidad las mismas relaciones: escribe $V_{BE} = 0.7\,\text{V}$ en el lazo de entrada e $I_C = \beta I_B$ en el de salida.

!!! tip "Procedimiento para un circuito con BJT"
    1. Suponer que el transistor está en modo activo y reemplazarlo por su modelo.
    2. Resolver el circuito lineal (análisis de lazo o nodal).
    3. Comprobar la suposición: $I_B > 0$ y $V_{CE}$ por encima de unos $0.2\,\text{V}$.
       Si $V_{CE}$ da menor, el transistor está saturado y el modelo no vale.

El paso 3 no aparece en el libro, pero es el que separa un resultado correcto de uno que sólo es aritméticamente consistente.

### Ejemplo 3.12 del libro: transistor con el emisor en la referencia

Se piden $I_B$, $I_C$ y $v_o$ en un circuito con un transistor en modo activo, $\beta = 50$, alimentado por una fuente de 4 V en la base a través de 20 kΩ y una de 6 V en el colector a través de 100 Ω (p. 110).

![Circuito del ejemplo 3.12: lazo de entrada con una fuente de 4 V (terminal + arriba) y un resistor de 20 kΩ hasta la base, con IB entrando y VBE entre base y emisor; lazo de salida con un resistor de 100 Ω del colector a una fuente de 6 V (terminal + arriba), con IC hacia el colector y la salida vo entre colector y emisor; el emisor está en la referencia.](img/cap03/fig-3-41.png)

*Planteo.*
El emisor está en la referencia, de modo que el circuito se separa en dos lazos que sólo se vinculan por la relación $I_C = \beta I_B$.
El lazo de entrada contiene la fuente de 4 V, el resistor de 20 kΩ y la juntura base-emisor; el de salida, la fuente de 6 V, el resistor de 100 Ω y los terminales colector-emisor.
Se resuelve primero la entrada, que no depende de la salida, y después la salida.

*Ecuaciones.*
LTK en el lazo de entrada, recorrido en el sentido de $I_B$, con $V_{BE} = 0.7\,\text{V}$:

$$
-4 + (20 \times 10^3)\,I_B + V_{BE} = 0
$$

LTK en el lazo de salida, recorrido desde el emisor hacia el colector por el transistor y de vuelta por el resistor y la fuente:

$$
-v_o - 100\,I_C + 6 = 0
$$

*Solución.*

$$
I_B = \frac{4 - 0.7}{20\,\text{k}\Omega} = 165\,\mu\text{A},
\qquad
I_C = \beta I_B = 50 \cdot 165\,\mu\text{A} = 8.25\,\text{mA}
$$

$$
v_o = 6 - 100\,I_C = 6 - 0.825 = 5.175\,\text{V}
$$

La salida es la tensión colector-emisor, $v_o = V_{CE}$, porque el emisor está en la referencia.
La corriente de emisor es $I_E = I_B + I_C = 8.415\,\text{mA}$.

*Verificación.*
El modo activo, que el enunciado da por supuesto, se confirma: $I_B > 0$ y $V_{CE} = 5.175\,\text{V}$, superior a $0.2\,\text{V}$ con amplio margen.
Con el modelo de la figura 3.40, el análisis nodal da el mismo resultado en dos líneas: la base queda a $0.7\,\text{V}$ por la fuente del modelo, la LCK de la base da $I_B = (4 - 0.7)/20\,\text{k}\Omega$, y la LCK del colector, $(6 - v_o)/100 = \beta I_B$.
Balance de potencia: las fuentes entregan $4 \cdot 165\,\mu\text{A} + 6 \cdot 8.25\,\text{mA} = 0.66 + 49.5 = 50.16\,\text{mW}$.
Los resistores absorben $0.5445 + 6.806\,\text{mW}$ (20 kΩ y 100 Ω) y el transistor $V_{BE} I_B + V_{CE} I_C = 0.1155 + 42.694\,\text{mW}$; la suma es $50.16\,\text{mW}$.
Casi toda la potencia se disipa en el transistor, porque la mayor parte de los 6 V queda entre colector y emisor.

El resultado depende directamente de $\beta$: con $\beta = 100$ la corriente de colector se duplicaría, a $16.5\,\text{mA}$, y $v_o$ bajaría a $4.35\,\text{V}$.
El ejemplo propio 3.7, al final de la sección, muestra cómo un resistor en el emisor reduce esa dependencia.

??? example "Código del ejemplo 3.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_12.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_12.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_12.m"
        ```

#### Problema de práctica 3.12: transistor con un resistor en el emisor

Se piden la tensión de salida $v_o$ y la tensión colector-emisor $V_{CE}$ de un transistor con $\beta = 100$ y $V_{BE} = 0.7\,\text{V}$, cuya base recibe una fuente de 5 V a través de 10 kΩ, con 500 Ω del colector a una fuente de 12 V y 200 Ω del emisor a la referencia (p. 110).
Respuesta del libro: $v_o = 2.876\,\text{V}$, $V_{CE} = 1.984\,\text{V}$; el valor de $V_{CE}$ es una errata.

!!! warning "Errata del libro"
    Problema de práctica 3.12, p. 110, dice $V_{CE} = 1.984\,\text{V}$; debe decir $V_{CE} = 2.005\,\text{V}$, porque la LTK del lazo de colector da $V_{CE} = 12 - 500\,I_C - v_o = 12 - 7.119 - 2.876$.

![Circuito del problema de práctica 3.12: fuente de 5 V (terminal + arriba) y resistor de 10 kΩ hasta la base de un transistor npn, con VBE entre base y emisor; resistor de 500 Ω del colector a una fuente de 12 V (terminal + arriba), con VCE entre colector y emisor; resistor de 200 Ω del emisor a la referencia, con la salida vo en sus extremos.](img/cap03/fig-3-42.png)

*Planteo.*
A diferencia del ejemplo 3.12, el emisor no está en la referencia: por el resistor de 200 Ω circula $I_E = I_B + I_C = (1 + \beta) I_B$, y los dos lazos comparten ese resistor.
El lazo de entrada recorre la fuente de 5 V, el resistor de 10 kΩ, la juntura base-emisor y el resistor de 200 Ω; el de salida, la fuente de 12 V, el resistor de 500 Ω, los terminales colector-emisor y el mismo resistor de 200 Ω.
Se supone el modo activo y se comprueba al final.

*Ecuaciones.*

$$
\begin{aligned}
\text{lazo de entrada:}\quad & -5 + 10\,\text{k}\Omega \cdot I_B + 0.7 + 200\,(1 + \beta)\,I_B = 0 \\
\text{lazo de salida:}\quad & -12 + 500\,I_C + V_{CE} + v_o = 0, \qquad v_o = 200\,I_E
\end{aligned}
$$

*Solución.*
Desde la base, el resistor de emisor se ve multiplicado por $1 + \beta = 101$:

$$
I_B = \frac{5 - 0.7}{10\,\text{k}\Omega + 101 \cdot 200\,\Omega} = \frac{4.3}{30.2\,\text{k}\Omega} = 142.38\,\mu\text{A}
$$

Entonces $I_C = 100\,I_B = 14.238\,\text{mA}$ e $I_E = 101\,I_B = 14.381\,\text{mA}$:

$$
v_o = 200\,I_E = 2.8762\,\text{V},
\qquad
V_{CE} = 12 - 500 \cdot 14.238\,\text{mA} - 2.8762 = 12 - 7.1192 - 2.8762 = 2.0046\,\text{V}
$$

*Verificación (análisis nodal y balance de potencia).*
Con el modelo del transistor, la fuente de 0.7 V une base y emisor: forman un supernodo con $V_B = V_E + 0.7$.
Al supernodo entran $I_B = (5 - V_B)/10\,\text{k}\Omega$ y $\beta I_B$ por la fuente controlada; sale $V_E/200$:

$$
(1 + \beta)\,\frac{4.3 - V_E}{10\,\text{k}\Omega} = \frac{V_E}{200\,\Omega}
\quad\Rightarrow\quad
V_E = \frac{101 \cdot 200 \cdot 4.3}{30.2\,\text{k}\Omega} = 2.8762\,\text{V} = v_o
$$

En el colector, $V_C = 12 - 500\,\beta I_B = 4.8808\,\text{V}$, y $V_{CE} = V_C - V_E = 2.0046\,\text{V}$: mayor que 0.2 V, de modo que el modo activo supuesto es válido.
Balance de potencia: las fuentes entregan $5 \cdot 142.38\,\mu\text{A} + 12 \cdot 14.238\,\text{mA} = 0.712 + 170.861 = 171.573\,\text{mW}$.
Los resistores absorben $0.203 + 101.366 + 41.361\,\text{mW}$ (10 kΩ, 500 Ω y 200 Ω) y el transistor $V_{BE} I_B + V_{CE} I_C = 0.100 + 28.543\,\text{mW}$; la suma es $171.573\,\text{mW}$.

??? example "Código del problema de práctica 3.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_12.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_12.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_12.m"
        ```

### Ejemplo 3.13 del libro: base alimentada por un divisor

Se pide $v_o$ en un circuito con un transistor de $\beta = 150$ y $V_{BE} = 0.7\,\text{V}$, cuya base recibe corriente de una fuente de 2 V a través de 100 kΩ y tiene además 200 kΩ a la referencia; el colector va a 16 V a través de 1 kΩ (pp. 111–112).

![Circuito del ejemplo 3.13: fuente de 2 V (terminal + arriba) con un resistor de 100 kΩ hasta la base y uno de 200 kΩ de la base a la referencia; resistor de 1 kΩ del colector a una fuente de 16 V (terminal + arriba); emisor a la referencia y salida vo entre colector y emisor.](img/cap03/fig-3-43.png)

*Planteo.*
El libro resuelve el ejemplo con el esquema de seis pasos del capítulo 1 y por tres caminos: análisis de lazo, análisis nodal con el modelo y simulación.
Aquí se desarrollan los dos primeros y se comparan.
Como el emisor está en la referencia, la base queda a $V_{BE} = 0.7\,\text{V}$, y eso determina las corrientes de los dos resistores de la entrada sin resolver ningún sistema.
Antes conviene confirmar que la juntura conduce: sin el transistor, el divisor dejaría la base a $2 \cdot 200/300 = 1.333\,\text{V}$, más que los $0.7\,\text{V}$ necesarios.

*Ecuaciones, por análisis de lazo.*
El libro define tres corrientes horarias: $I_1$ en el lazo de la fuente de 2 V y los dos resistores, $I_2$ en el lazo que forman el resistor de 200 kΩ y la juntura base-emisor, e $I_3$ en el lazo de salida.

$$
\begin{aligned}
\text{lazo 1:}\quad & -2 + 100\,\text{k}\Omega \cdot I_1 + 200\,\text{k}\Omega \cdot (I_1 - I_2) = 0 \\
\text{lazo 2:}\quad & 200\,\text{k}\Omega \cdot (I_2 - I_1) + V_{BE} = 0
\end{aligned}
$$

La corriente $I_2$ es la que entra a la base, $I_B = I_2$, y la del lazo de salida recorre el colector en sentido contrario a $I_C$: $I_3 = -\beta I_2$.

*Solución.*
La suma de las dos ecuaciones cancela el término del resistor de 200 kΩ y deja $-2 + 100\,\text{k}\Omega \cdot I_1 + 0.7 = 0$:

$$
I_1 = \frac{2 - 0.7}{100\,\text{k}\Omega} = 13\,\mu\text{A}
$$

De la segunda, $I_1 - I_2 = 0.7/200\,\text{k}\Omega = 3.5\,\mu\text{A}$:

$$
I_B = I_2 = 13 - 3.5 = 9.5\,\mu\text{A},
\qquad
I_C = 150 \cdot 9.5\,\mu\text{A} = 1.425\,\text{mA}
$$

En el lazo de salida, $-v_o + 1\,\text{k}\Omega \cdot I_3 + 16 = 0$ con $I_3 = -1.425\,\text{mA}$:

$$
v_o = 16 - 1\,\text{k}\Omega \cdot 1.425\,\text{mA} = 14.575\,\text{V}
$$

*Verificación por análisis nodal.*
Con el transistor reemplazado por su modelo, el nodo de la base está a $0.7\,\text{V}$ y su LCK reparte la corriente que llega por el resistor de 100 kΩ entre el de 200 kΩ y la base:

$$
\frac{2 - 0.7}{100\,\text{k}\Omega} = \frac{0.7}{200\,\text{k}\Omega} + I_B
\quad\Rightarrow\quad
I_B = 13 - 3.5 = 9.5\,\mu\text{A}
$$

En el nodo del colector, la fuente controlada extrae $\beta I_B$, que llega por el resistor de 1 kΩ: $(16 - v_o)/1\,\text{k}\Omega = 150\,I_B$, de donde $v_o = 14.575\,\text{V}$.
Los dos métodos usan las mismas tres relaciones, y la simulación del libro (un tercer camino) da el mismo valor.

Modo de operación: $V_{CE} = v_o = 14.575\,\text{V}$, superior a $0.2\,\text{V}$ con amplio margen; el transistor está en modo activo.
Balance de potencia: las fuentes entregan $2 \cdot 13\,\mu\text{A} + 16 \cdot 1.425\,\text{mA} = 0.026 + 22.8 = 22.826\,\text{mW}$.
Los resistores absorben $0.0169 + 0.00245 + 2.0306\,\text{mW}$ (100 kΩ, 200 kΩ y 1 kΩ) y el transistor $0.7 \cdot 9.5\,\mu\text{A} + 14.575 \cdot 1.425\,\text{mA} = 0.00665 + 20.7694\,\text{mW}$; la suma es $22.826\,\text{mW}$.

??? example "Código del ejemplo 3.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/ejemplo_3_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_13.py"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_13.m"
        --8<-- "src/course/apuntes/cap03/ejemplo_3_13.m"
        ```

#### Problema de práctica 3.13: una carga en el colector

Se piden la tensión de salida $v_o$ y la corriente $I_o$ de la carga de 20 kΩ en un circuito con un transistor de $\beta = 80$ y $V_{BE} = 0.7\,\text{V}$, cuya base recibe una fuente de 1 V a través de 120 kΩ y cuyo colector va a una fuente de 10 V a través de 20 kΩ (p. 112).
Respuesta del libro: $v_o = 3\,\text{V}$, $I_o = 150\,\mu\text{A}$.

![Circuito del problema de práctica 3.13: fuente de 1 V (terminal + arriba) y resistor de 120 kΩ hasta la base de un transistor npn, con VBE entre base y emisor y el emisor en la referencia; el colector es el nodo de salida, unido por un resistor de 20 kΩ a una fuente de 10 V (terminal + arriba) y por un resistor de carga de 20 kΩ a la referencia, con la corriente Io hacia abajo y la tensión vo.](img/cap03/fig-3-45.png)

*Planteo.*
El emisor está en la referencia: la base queda a 0.7 V y el lazo de entrada da $I_B$ sin depender de la salida.
En el colector se unen tres ramas: el resistor de 20 kΩ que viene de la fuente de 10 V, la carga de 20 kΩ y el transistor, que extrae $I_C = \beta I_B$.
Se supone el modo activo y se comprueba al final.

*Ecuaciones.*

$$
\begin{aligned}
\text{lazo de entrada:}\quad & -1 + 120\,\text{k}\Omega \cdot I_B + 0.7 = 0 \\
\text{nodo del colector:}\quad & \frac{10 - v_o}{20\,\text{k}\Omega} = \beta I_B + \frac{v_o}{20\,\text{k}\Omega}
\end{aligned}
$$

*Solución.*

$$
I_B = \frac{0.3}{120\,\text{k}\Omega} = 2.5\,\mu\text{A},
\qquad
I_C = 80 \cdot 2.5\,\mu\text{A} = 200\,\mu\text{A}
$$

Multiplicada por 20 kΩ, la LCK del colector queda $10 - v_o = 4 + v_o$:

$$
v_o = 3\,\text{V},
\qquad
I_o = \frac{3\,\text{V}}{20\,\text{k}\Omega} = 150\,\mu\text{A}
$$

Por el resistor que viene de la fuente llegan $(10 - 3)/20\,\text{k}\Omega = 350\,\mu\text{A}$: 200 μA entran al colector y 150 μA a la carga.

*Verificación (equivalente de Thévenin y balance de potencia).*
Vistos desde el colector, la fuente de 10 V y los dos resistores de 20 kΩ forman un divisor: equivalen a 5 V detrás de 10 kΩ.
El transistor extrae 200 μA de ese equivalente, y la tensión cae a $5 - 10\,\text{k}\Omega \cdot 200\,\mu\text{A} = 3\,\text{V}$, el mismo $v_o$.
Modo de operación: $V_{CE} = v_o = 3\,\text{V}$, mayor que 0.2 V; el modo activo supuesto es válido.
Balance de potencia: las fuentes entregan $1 \cdot 2.5\,\mu\text{A} + 10 \cdot 350\,\mu\text{A} = 0.0025 + 3.5 = 3.5025\,\text{mW}$.
Los resistores absorben $0.00075 + 2.45 + 0.45\,\text{mW}$ (120 kΩ, 20 kΩ de la fuente y 20 kΩ de la carga) y el transistor $0.7 \cdot 2.5\,\mu\text{A} + 3 \cdot 200\,\mu\text{A} = 0.00175 + 0.6\,\text{mW}$; la suma es $3.5025\,\text{mW}$.

??? example "Código del problema de práctica 3.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_3_13.py"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_3_13.m"
        --8<-- "src/course/apuntes/cap03/problema_de_practica_3_13.m"
        ```

### Ejemplo propio 3.7: amplificador con resistor de emisor, por los dos métodos

Un transistor npn con $\beta = 100$ y $V_{BE} = 0.7\,\text{V}$ se polariza así:

| Elemento | Entre nodos | Valor |
|:--|:--|:--|
| Fuente de base $V_{BB}$ | 0 y $s$ (terminal $+$ en $s$) | $5\,\text{V}$ |
| $R_B$ | $s$ y la base B | $100\,\text{k}\Omega$ |
| $R_E$ | emisor E y 0 | $1\,\text{k}\Omega$ |
| $R_C$ | colector C y $x$ | $2\,\text{k}\Omega$ |
| Fuente de colector $V_{CC}$ | 0 y $x$ (terminal $+$ en $x$) | $12\,\text{V}$ |

Se piden las corrientes del transistor, las tensiones de sus terminales y el balance de potencia, y verificar que opera en modo activo.

![Amplificador original con resistor de emisor: transistor npn con β = 100 y VBE = 0.7 V; fuente VBB de 5 V de tierra al nodo s (terminal + en s); RB de 100 kΩ de s a la base, con IB entrando a la base; RC de 2 kΩ del colector al nodo x, con IC bajando hacia el colector; fuente VCC de 12 V de tierra a x (terminal + en x); RE de 1 kΩ del emisor a tierra, con IE saliendo del emisor.](img/cap03/esquema-amplificador-resistor-emisor.png)

*Planteo.*
El transistor se reemplaza por su modelo de continua: una fuente de 0.7 V entre base y emisor y una fuente controlada $\beta I_B$ del colector al emisor.
Se supone el modo activo y se comprueba al final.
El circuito se resuelve por análisis de lazo y se verifica por análisis nodal.
Por $R_E$ circulan las corrientes de base y de colector: $I_E = I_B + \beta I_B = (1 + \beta) I_B$.

*Ecuaciones.*
El lazo de entrada recorre $V_{BB}$, $R_B$, la fuente de 0.7 V del modelo y $R_E$; el de salida, $V_{CC}$, $R_C$ y el colector:

$$
-V_{BB} + R_B I_B + V_{BE} + R_E (1 + \beta) I_B = 0,
\qquad
V_C = V_{CC} - R_C\,\beta I_B
$$

*Solución.*

$$
I_B = \frac{V_{BB} - V_{BE}}{R_B + (1 + \beta) R_E} = \frac{4.3}{201\,\text{k}\Omega} = 21.39\,\mu\text{A}
$$

Entonces $I_C = 2.139\,\text{mA}$ e $I_E = 2.161\,\text{mA}$; $V_E = R_E I_E = 2.161\,\text{V}$, $V_B = V_E + 0.7 = 2.861\,\text{V}$ y $V_C = 12 - 2\,\text{k}\Omega \cdot 2.139\,\text{mA} = 7.721\,\text{V}$.
$V_{CE} = V_C - V_E = 5.561\,\text{V}$, superior a 0.2 V con amplio margen: el transistor está en modo activo y el modelo era válido.

*Verificación (análisis nodal y balance de potencia).*
La fuente de 0.7 V une base y emisor, ninguno en la referencia: es un supernodo $\{B, E\}$ con la restricción $V_B = V_E + 0.7$.
Al supernodo entran $I_B = (V_{BB} - V_B)/R_B$ por $R_B$ y $\beta I_B$ por la fuente controlada; sale $V_E/R_E$ por $R_E$:

$$
(1 + \beta)\,\frac{V_{BB} - 0.7 - V_E}{R_B} = \frac{V_E}{R_E}
\quad\Rightarrow\quad
V_E = \frac{(1 + \beta) R_E\,(V_{BB} - 0.7)}{R_B + (1 + \beta) R_E} = \frac{101 \cdot 4.3}{201} = 2.161\,\text{V}
$$

Las dos vías coinciden: $V_E = R_E I_E$.
Las fuentes entregan $5 \cdot 21.39\,\mu\text{A} + 12 \cdot 2.139\,\text{mA} = 0.107 + 25.672 = 25.779\,\text{mW}$.
Los resistores absorben $0.046 + 4.669 + 9.153 = 13.868\,\text{mW}$ ($R_B$, $R_E$, $R_C$) y el transistor $V_{BE} I_B + V_{CE} I_C = 0.015 + 11.896 = 11.911\,\text{mW}$; la suma es $25.779\,\text{mW}$.

*Efecto del resistor de emisor.*
Desde la base, $R_E$ «se ve» multiplicado por $1 + \beta$: el denominador de $I_B$ es $R_B + 101\,\text{k}\Omega$.
Eso estabiliza el punto de operación frente a la dispersión de $\beta$: con $\beta = 200$ la corriente de colector sube a $2.857\,\text{mA}$ (un 34 % más), mientras que sin $R_E$ pasaría de $4.3$ a $8.6\,\text{mA}$ y el transistor se saturaría (la fórmula daría $V_C$ negativa).

??? example "Código del ejemplo propio 3.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap03/propio_3_7.cir"
        ```

    === "Python"

        ```python title="propio_3_7.py"
        --8<-- "src/course/apuntes/cap03/propio_3_7.py"
        ```

    === "Octave"

        ```matlab title="propio_3_7.m"
        --8<-- "src/course/apuntes/cap03/propio_3_7.m"
        ```

*Libro: sección 3.9, ecuaciones (3.27)–(3.32), figuras 3.37–3.45, ejemplos 3.12–3.13, pp. 107–112.*

## 3.10 Resumen

| Tema | Idea o fórmula | Libro |
|:--|:--|:--|
| Análisis nodal | incógnitas: $n - 1$ tensiones de nodo; LCK en cada nodo; la LTK se cumple sola | 3.2 |
| Corriente en un resistor | $i = (v_k - v_j)/R = G(v_k - v_j)$ | (3.3) |
| Fuente de tensión a la referencia | tensión de nodo conocida, no se escribe su LCK | (3.10) |
| Supernodo | LCK en la superficie que encierra la fuente $+$ restricción $v_a - v_b = V_s$ | (3.11), (3.12) |
| Análisis de lazo | sólo circuitos planos; incógnitas: $b - n + 1$ corrientes de lazo horarias; LTK en cada lazo | (3.13)–(3.15) |
| Corriente de rama | la del lazo, o la diferencia de los dos lazos que comparten la rama | (3.16) |
| Fuente de corriente en el borde | corriente de lazo conocida | (3.17) |
| Superlazo | LTK en el contorno que excluye la fuente $+$ restricción $i_a - i_b = I_s$ | (3.18), (3.19) |
| Inspección nodal | $\mathbf{G}\mathbf{v} = \mathbf{i}$; $G_{kk} = \sum G$ en $k$, $G_{kj} = -\sum G$ entre $k$ y $j$ | (3.22), (3.23) |
| Inspección de lazo | $\mathbf{R}\mathbf{i} = \mathbf{v}$; $R_{kk} = \sum R$ del lazo, $R_{kj} = -R$ compartida | (3.25), (3.26) |
| Elección del método | $N_{\text{nodal}} = n - 1 - \#V$, $\;N_{\text{lazo}} = b - n + 1 - \#I$ | 3.7 |
| BJT en modo activo | $I_E = I_B + I_C$, $I_C = \beta I_B$, $I_E = (1+\beta)I_B$, $\beta = \alpha/(1-\alpha)$, $V_{BE} \approx 0.7\,\text{V}$ | (3.27)–(3.32) |

Ideas que conviene retener:

- El análisis nodal y el de lazo son duales: tensión y corriente, LCK y LTK, supernodo y superlazo, paralelo y serie.
- Cada fuente que un método trata aparte (tensión en el nodal, corriente en el de lazo) no agrega ecuaciones: cambia una ley por una restricción.
- La matriz nodal de un circuito con resistores y fuentes de corriente es simétrica, rala y se forma estampando elemento por elemento; es la $\mathbf{Y}_{\text{bus}}$ de una red de potencia, y abrir o cerrar una línea es un cambio de rango uno.
- Las fuentes dependientes rompen la simetría de la matriz, pero no el método: la variable de control se escribe con las incógnitas.
- Todo resultado se comprueba con el otro método o con un balance de potencia.

## Para practicar

Problemas del libro (pp. 114–126), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 3.2 y 3.3 Análisis nodal | [3.1](../respuestas/cap03-metodos-de-analisis.md#p3-1), [3.5](../respuestas/cap03-metodos-de-analisis.md#p3-5), [3.6](../respuestas/cap03-metodos-de-analisis.md#p3-6), [3.8](../respuestas/cap03-metodos-de-analisis.md#p3-8), [3.11](../respuestas/cap03-metodos-de-analisis.md#p3-11), [3.15](../respuestas/cap03-metodos-de-analisis.md#p3-15), [3.19](../respuestas/cap03-metodos-de-analisis.md#p3-19), [3.22](../respuestas/cap03-metodos-de-analisis.md#p3-22) | 3.1 a 3.32 |
| 3.4 y 3.5 Análisis de lazo | [3.33](../respuestas/cap03-metodos-de-analisis.md#p3-33), [3.35](../respuestas/cap03-metodos-de-analisis.md#p3-35), [3.36](../respuestas/cap03-metodos-de-analisis.md#p3-36), [3.37](../respuestas/cap03-metodos-de-analisis.md#p3-37), [3.40](../respuestas/cap03-metodos-de-analisis.md#p3-40), [3.45](../respuestas/cap03-metodos-de-analisis.md#p3-45), [3.52](../respuestas/cap03-metodos-de-analisis.md#p3-52) | 3.33 a 3.66 |
| 3.6 Inspección | [3.67](../respuestas/cap03-metodos-de-analisis.md#p3-67), [3.70](../respuestas/cap03-metodos-de-analisis.md#p3-70), [3.72](../respuestas/cap03-metodos-de-analisis.md#p3-72) | 3.67 a 3.74 |
| 3.8 PSpice | [3.75](../respuestas/cap03-metodos-de-analisis.md#p3-75), [3.77](../respuestas/cap03-metodos-de-analisis.md#p3-77), [3.80](../respuestas/cap03-metodos-de-analisis.md#p3-80) | 3.75 a 3.83 |
| 3.9 Transistores | [3.84](../respuestas/cap03-metodos-de-analisis.md#p3-84), [3.86](../respuestas/cap03-metodos-de-analisis.md#p3-86), [3.89](../respuestas/cap03-metodos-de-analisis.md#p3-89) | 3.84 a 3.92 |
| Problema de mayor extensión | [3.93](../respuestas/cap03-metodos-de-analisis.md#p3-93) | 3.93 |

Los problemas 3.35 a 3.37 piden resolver por análisis de lazo circuitos que los problemas 3.5, 3.6 y 3.8 resuelven por nodal: son adecuados para comparar los dos métodos.
Los problemas marcados con asterisco (3.27, 3.28, 3.32, 3.55, 3.88 y 3.93) son los que el libro señala como de mayor dificultad.
Las preguntas de repaso de las pp. 113–114 sirven como autoevaluación rápida.

Ejercicios resueltos del capítulo (ejemplos 3.3, 3.10 y 3.11 y sus problemas de práctica, en ngspice, Python y Octave): [Sadiku, capítulo 3](../exercises/sadiku-cap03.md).
