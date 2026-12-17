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
Cualquier nodo sirve, pero conviene el que tiene más ramas conectadas o el que comparten más fuentes, porque simplifica las ecuaciones.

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

![Circuito para el análisis nodal: fuente de corriente I1 que inyecta en el nodo 1, fuente I2 que lleva corriente del nodo 1 al nodo 2, R1 del nodo 1 a tierra, R2 entre los nodos 1 y 2 y R3 del nodo 2 a tierra; se marcan las tensiones v1, v2 y las corrientes i1, i2, i3.](img/cap03/fig-3-02.png)

En el circuito de la figura 3.2 hay dos nodos además de la referencia.
Las corrientes de los resistores en función de las tensiones de nodo son $i_1 = G_1 v_1$, $i_2 = G_2(v_1 - v_2)$ e $i_3 = G_3 v_2$ (ecuación 3.4).
La LCK en el nodo 1 iguala lo que entra ($I_1$) con lo que sale ($I_2 + i_1 + i_2$), y en el nodo 2 lo que entra ($I_2 + i_2$) con lo que sale ($i_3$):

$$
I_1 = I_2 + G_1 v_1 + G_2 (v_1 - v_2)
\tag{3.7}
$$

$$
I_2 + G_2 (v_1 - v_2) = G_3 v_2
\tag{3.8}
$$

Ordenadas por incógnita, quedan en forma matricial:

$$
\begin{bmatrix} G_1 + G_2 & -G_2 \\ -G_2 & G_2 + G_3 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
=
\begin{bmatrix} I_1 - I_2 \\ I_2 \end{bmatrix}
\tag{3.9}
$$

La matriz ya muestra la estructura que la sección 3.6 generaliza: en la diagonal, la suma de las conductancias que tocan cada nodo; fuera de ella, la conductancia que une los dos nodos, con signo menos; a la derecha, las corrientes de fuente que entran a cada nodo.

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
En el ejemplo 3.2 del libro la fuente vale $2i_x$ e $i_x$ es la corriente de un resistor de 2 Ω que va del nodo 1 al nodo 2; la fuente extrae del nodo 3 una corriente $2(v_1 - v_2)/2 = v_1 - v_2$, y ese término entra así en la LCK del nodo 3.
Como ese término contiene incógnitas, pasa al lado izquierdo y la matriz deja de ser simétrica.
Ese ejemplo (pp. 86–87) da $v_1 = 4.8\,\text{V}$, $v_2 = 2.4\,\text{V}$ y $v_3 = -2.4\,\text{V}$.

![Circuito del ejemplo 3.2: fuente de 3 A que inyecta en el nodo 1; resistor de 2 Ω del nodo 1 al nodo 2, recorrido por ix hacia el nodo 2; resistor de 8 Ω del nodo 2 al nodo 3 y de 4 Ω del nodo 1 al nodo 3 por arriba; resistor de 4 Ω del nodo 2 a tierra; fuente de corriente controlada 2ix que saca corriente del nodo 3 hacia tierra.](img/cap03/fig-3-05a.png)

??? example "Código del ejemplo 3.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_2.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_2.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_2.m"
        ```

### Cómo resolver el sistema

Con dos incógnitas, la eliminación es el método más rápido.
Con tres, la regla de Cramer da cada incógnita como cociente de determinantes, $v_k = \Delta_k/\Delta$, donde $\Delta_k$ es el determinante de la matriz con la columna $k$ reemplazada por el lado derecho.
Con más, se usa una computadora:

```python
import numpy as np

G = np.array([[0.75, -0.25], [-0.25, 5 / 12]])
i = np.array([5.0, 5.0])
v = np.linalg.solve(G, i)   # mejor que inv(G) @ i: más rápido y más preciso
```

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

Corrientes en los resistores: por el de 2 Ω bajan $6.667\,\text{A}$, por el de 6 Ω bajan $3.333\,\text{A}$ y por el de 4 Ω circulan $1.667\,\text{A}$ del nodo 2 al nodo 1 (si se había supuesto del 1 al 2, da $-1.667\,\text{A}$).

*Verificación (balance de potencia).*
Los resistores absorben $13.33^2/2 + 6.667^2/4 + 20^2/6 = 88.89 + 11.11 + 66.67 = 166.67\,\text{W}$.
La fuente de 10 A eleva su corriente de 0 a 20 V y entrega $200\,\text{W}$.
La fuente de 5 A lleva corriente del nodo 2 (20 V) al nodo 1 (13.33 V), es decir, de mayor a menor potencial: absorbe $5 \cdot 6.667 = 33.33\,\text{W}$.
Entregado neto: $200 - 33.33 = 166.67\,\text{W}$, igual a lo absorbido.

??? example "Código del ejemplo 3.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_1.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_1.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_1.m"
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

Resolviendo, $v_2 = 9.2\,\text{V}$ y $v_3 = 4.2\,\text{V}$ (cálculo propio; el libro deja planteado el sistema).
Comprobación: entran al supernodo $0.4 + 1.45 = 1.85\,\text{A}$ y salen $1.15 + 0.7 = 1.85\,\text{A}$.

Propiedades que conviene recordar:

- no existe «la tensión del supernodo»: cada uno de sus nodos sigue teniendo la suya, y la fuente fija la diferencia entre ellas;
- al juntar dos LCK en una se pierde una ecuación, y la ecuación de la fuente la repone: el sistema queda cuadrado;
- un elemento conectado en paralelo con la fuente queda dentro del supernodo y no influye en las tensiones de nodo (sí en la corriente de la fuente);
- un supernodo puede abarcar más de dos nodos si hay varias fuentes de tensión encadenadas;
- la fuente puede ser dependiente: la restricción se escribe igual, con la variable de control expresada en tensiones de nodo.

!!! note "Supernodo y análisis nodal modificado"
    Otra forma de tratar la fuente es agregar su corriente $i_V$ como incógnita, escribir la LCK en cada uno de sus dos nodos (con $i_V$ en ambas, con signos opuestos) y sumar la ecuación de la fuente.
    Al sumar las dos LCK, $i_V$ se cancela y queda exactamente la ecuación del supernodo.
    Esa es la formulación que usan los simuladores (análisis nodal modificado) y la de la página de [ejercicios resueltos](../exercises/sadiku-cap03.md), donde el ejemplo 3.3 del libro (p. 90) está resuelto así: $v_1 = -7.333\,\text{V}$, $v_2 = -5.333\,\text{V}$.

![Circuito del ejemplo 3.3: fuente de 2 A que inyecta en el nodo v1 y fuente de 7 A que saca corriente del nodo v2 hacia tierra; resistores de 2 Ω de v1 a tierra y de 4 Ω de v2 a tierra; fuente de 2 V entre v1 y v2 con el terminal + en v2, y un resistor de 10 Ω en paralelo con ella por arriba.](img/cap03/fig-3-09.png)

??? example "Código del ejemplo 3.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_3.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_3.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_3.m"
        ```

!!! warning "Errata del libro"
    (3.3.2), p. 90, dice $-v_1 - 2 + v_2 = 7$; debe decir $-v_1 - 2 + v_2 = 0$, porque ese lazo sólo contiene la fuente de 2 V y las dos tensiones de nodo, y la suma de tensiones en un lazo es cero.

La conclusión que el libro saca de esa línea, $v_2 = v_1 + 2$, ya corresponde a la ecuación correcta.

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

*Verificación.*
La LTK en el lazo que recorre el resistor de 3 Ω, la fuente controlada, el resistor de 6 Ω y la fuente de 20 V (la ecuación 3.4.5 del libro, que no se usó) da $-2v_1 - v_2 + v_3 + 2v_4 = 20$: se cumple.
Balance de potencia, resolviendo además las corrientes de las fuentes de tensión: la fuente de 20 V entrega $755.6\,\text{W}$, la controlada $15\,644\,\text{W}$ y la de 10 A $66.7\,\text{W}$; los cinco resistores absorben $16\,467\,\text{W}$.
Las potencias son grandes porque la fuente controlada tiene ganancia 3 sobre una tensión de 73 V.

??? example "Código del ejemplo 3.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_4.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_4.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_4.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 3.4, p. 92, dice $v_2 = v_1$ «con base en la ecuación (3.4.3)»; debe decir $v_2 = v_1 - 20$, porque (3.4.3) es $v_1 - v_2 = 20$, la tensión de la fuente de 20 V.

Las ecuaciones (3.4.6) y (3.4.7) que siguen ya están calculadas con la sustitución correcta.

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

En el ejemplo 3.5 del libro (pp. 95–96), con dos lazos y dos fuentes, resulta $i_1 = i_2 = 1\,\text{A}$, así que la rama compartida (un resistor de 10 Ω en serie con una fuente de 10 V) no lleva corriente: $I_3 = i_1 - i_2 = 0$.

![Circuito del ejemplo 3.5: fuente de 15 V a la izquierda con el terminal + arriba; resistor de 5 Ω arriba a la izquierda, con la corriente I1; rama central con un resistor de 10 Ω y, debajo, una fuente de 10 V con el terminal + arriba, recorrida por I3 hacia abajo; resistor de 6 Ω arriba a la derecha, con I2, y de 4 Ω en la rama derecha; corrientes de lazo i1 e i2 en sentido horario.](img/cap03/fig-3-18.png)

??? example "Código del ejemplo 3.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_5.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_5.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_5.m"
        ```

!!! warning "Error típico"
    Escribir $R\,(i_j - i_k)$ en la ecuación del lazo $k$.
    En el lazo que se está recorriendo, su propia corriente va siempre primero: $R\,(i_k - i_j)$.

### Ejemplo 3.6 del libro: tres lazos con una fuente controlada por corriente

Un circuito de tres lazos, alimentado por una fuente de 24 V, tiene una fuente de tensión controlada de valor $4I_o$, donde $I_o$ es la corriente del resistor de 10 Ω; se busca $I_o$ (pp. 96–97).

![Circuito del ejemplo 3.6: fuente de 24 V a la izquierda; desde el nodo superior A bajan un resistor de 10 Ω (corriente Io) y, por la derecha, uno de 24 Ω; debajo del de 10 Ω hay uno de 12 Ω hasta la línea inferior; un resistor de 4 Ω une el punto entre 10 Ω y 12 Ω con el punto inferior del de 24 Ω, del que baja la fuente controlada 4Io con el terminal + arriba; corrientes de lazo i1, i2, i3 en sentido horario.](img/cap03/fig-3-20.png)

*Planteo por análisis de lazo.*
El lazo 1 contiene la fuente de 24 V y comparte el resistor de 10 Ω con el lazo 2 y el de 12 Ω con el lazo 3.
El lazo 2 tiene el de 24 Ω propio y comparte el de 4 Ω con el lazo 3.
El lazo 3 contiene la fuente controlada, que la corriente $i_3$ atraviesa entrando por su terminal $+$.
La variable de control se escribe con corrientes de lazo: $I_o = i_1 - i_2$.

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
Para este circuito el análisis nodal resultó más corto: una ecuación contra tres.

??? example "Código del ejemplo 3.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_6.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_6.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_6.m"
        ```

*Libro: sección 3.4, ecuaciones (3.13)–(3.16), figuras 3.15–3.21, ejemplos 3.5–3.6, pp. 93–98.*

## 3.5 Análisis de lazo con fuentes de corriente

Una fuente de corriente es para el análisis de lazo lo que una fuente de tensión para el nodal: fija la corriente de su rama pero deja libre su tensión, que no se puede escribir con las corrientes de lazo.
Como allá, aporta en cambio una ecuación, de modo que el sistema final tiene una incógnita menos por cada fuente de corriente.

### Caso 1: la fuente pertenece a un solo lazo

Si la fuente está en una rama del borde exterior, la corriente de ese lazo es dato, con el signo que corresponda a la flecha de la fuente.
En la figura 3.22 del libro la fuente de 5 A apunta hacia arriba en la rama derecha, contra el sentido horario del lazo 2, así que $i_2 = -5\,\text{A}$.
Sólo queda escribir la LTK del otro lazo: $-10 + 4i_1 + 6(i_1 - i_2) = 0$, de donde $i_1 = -2\,\text{A}$ (ecuación 3.17).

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
El resistor de 2 Ω, en serie con la fuente, no aparece en ninguna ecuación: su corriente es la de la fuente, sea cual sea su valor.

Cuando un mismo lazo tiene dos fuentes de corriente compartidas, una con cada vecino, los tres lazos forman un solo superlazo con dos restricciones (ejemplo 3.7 del libro, pp. 99–100, con una fuente independiente y otra dependiente).
Ahí la fuente de 5 A separa los lazos 1 y 2 ($i_2 = i_1 + 5$) y la controlada $3I_o$ separa los lazos 2 y 3 ($i_2 = i_3 - 3i_4$, con $I_o = -i_4$); con la LTK del superlazo grande y la del lazo 4 resulta $i_1 = -7.5\,\text{A}$, $i_2 = -2.5\,\text{A}$, $i_3 = 3.929\,\text{A}$ e $i_4 = 2.143\,\text{A}$.

![Circuito del ejemplo 3.7: cuatro lazos; fuente de 5 A en la rama horizontal entre los lazos 1 y 2, apuntando a la derecha desde el nodo P; fuente controlada 3Io, que apunta hacia abajo, entre los lazos 2 y 3 hasta el nodo Q; resistores de 2 Ω arriba, 6 Ω a la izquierda, 4 Ω, 8 Ω y 2 Ω, y fuente de 10 V a la derecha con el terminal + arriba y la corriente Io hacia arriba; una línea de trazos marca el superlazo de los lazos 1, 2 y 3.](img/cap03/fig-3-24.png)

??? example "Código del ejemplo 3.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_7.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_7.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_7.m"
        ```

La dualidad con la sección 3.3 es completa:

| | Supernodo (análisis nodal) | Superlazo (análisis de lazo) |
|:--|:--|:--|
| Lo provoca | fuente de tensión entre dos nodos que no son la referencia | fuente de corriente entre dos lazos |
| Incógnita adicional | corriente de la fuente | tensión de la fuente |
| Ley sobre el contorno | LCK en la superficie que encierra la fuente | LTK en el contorno que la excluye |
| Restricción | $v_a - v_b = V_s$ (LTK) | $i_a - i_b = I_s$ (LCK) |
| Elementos que no influyen | los que están en paralelo con la fuente | los que están en serie con la fuente |
| Caso simple | fuente a la referencia: tensión de nodo conocida | fuente en el borde: corriente de lazo conocida |

### Ejemplo: tres lazos con un superlazo

Ejemplo original.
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

Si alguna corriente de lazo se toma en sentido antihorario, el término compartido con una horaria cambia de signo y la regla simple ya no vale; por eso la convención de sentido horario para todas.
El libro aplica las dos reglas a un circuito de cuatro nodos (ejemplo 3.8, pp. 102–103, matriz $\mathbf{G}$ de 4 × 4) y a uno de cinco lazos (ejemplo 3.9, pp. 103–104, matriz $\mathbf{R}$ de 5 × 5).

![Circuito del ejemplo 3.8: nodos v1 a v4 en fila; fuente de 3 A que inyecta en v1 y resistor de 10 Ω de v1 a tierra; resistor de 5 Ω de v1 a v2; fuente de 1 A que saca corriente de v2 hacia tierra; resistores de 8 Ω de v2 a v3 y de v3 a v4; resistor de 4 Ω de v3 a tierra; por arriba, un resistor de 1 Ω y una fuente de 2 A que lleva corriente de v2 a v4; resistor de 2 Ω de v4 a tierra y fuente de 4 A que inyecta en v4.](img/cap03/fig-3-27.png)

En el ejemplo 3.8 la inspección da, en siemens y amperes,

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

y, resolviendo (cálculo propio; el libro deja el sistema planteado), $v_1 = 13.90\,\text{V}$, $v_2 = 5.845\,\text{V}$, $v_3 = 3.348\,\text{V}$ y $v_4 = 7.547\,\text{V}$.

??? example "Código del ejemplo 3.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_8.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_8.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_8.m"
        ```

![Circuito del ejemplo 3.9: cinco lazos con corrientes horarias i1 a i5; lazo 1 arriba, con un resistor de 5 Ω; fila media con un resistor de 2 Ω, una fuente de 4 V con el terminal + a la izquierda y otro resistor de 2 Ω; rama izquierda con 2 Ω y una fuente de 10 V con el + arriba; resistor de 4 Ω vertical entre los lazos 2 y 3; rama derecha con 3 Ω y una fuente de 12 V con el + arriba; abajo, los lazos 4 y 5 con resistores de 1 Ω, 1 Ω, 4 Ω y 3 Ω y una fuente de 6 V con el + arriba.](img/cap03/fig-3-29.png)

En el ejemplo 3.9, en ohms y volts,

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

de donde (cálculo propio) $i_1 = 0.3829\,\text{A}$, $i_2 = 0.2110\,\text{A}$, $i_3 = -0.4878\,\text{A}$, $i_4 = -0.7184\,\text{A}$ e $i_5 = -1.986\,\text{A}$.

??? example "Código del ejemplo 3.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_9.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_9.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_9.m"
        ```

!!! warning "Errata del libro"
    (3.24), p. 101, dice que el circuito de la figura 3.26b tiene «dos nodos no de referencia» y habla de «ecuaciones de nodo»; debe decir dos lazos y ecuaciones de lazo, porque (3.24) es la LTK de los dos lazos de la figura 3.17, escrita con las corrientes de lazo.

!!! warning "Errata del libro"
    (3.24), p. 101, dice $v_1$ y $-v_2$ en el lado derecho; debe decir $V_1$ y $-V_2$, porque son las fuentes de la figura, como en (3.15).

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

### Ejemplo: red de tres barras armada por inspección

Ejemplo original.
Una red de continua tiene tres barras (1, 2 y 3) y el nodo de referencia 0.
Tres líneas unen las barras: 1-2 de $2\,\Omega$, 1-3 de $4\,\Omega$ y 2-3 de $5\,\Omega$.
En la barra 2 hay una carga de $10\,\Omega$ y en la barra 3 una de $5\,\Omega$, ambas a la referencia.
Un generador en la barra 1 se modela por su equivalente de Norton: $10\,\text{A}$ en paralelo con $20\,\Omega$ a la referencia; un generador pequeño en la barra 3 inyecta $2\,\text{A}$.
Se piden las tensiones de barra, la corriente en cada línea y las pérdidas; luego, el efecto de abrir la línea 1-3.

![Red original de tres barras: barras 1, 2 y 3 en fila, unidas por las líneas 1-2 de 2 Ω y 2-3 de 5 Ω, y por arriba la línea 1-3 de 4 Ω; en la barra 1, el generador como fuente de 10 A que inyecta desde tierra en paralelo con 20 Ω; cargas de 10 Ω en la barra 2 y de 5 Ω en la barra 3 a tierra; en la barra 3, un generador de 2 A que inyecta desde tierra.](img/cap03/esquema-red-tres-barras.png)

*Planteo.*
Conductancias en siemens: líneas $0.5$, $0.25$ y $0.2$; cargas $0.1$ y $0.2$; resistencia interna del generador $0.05$.
Por inspección:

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

$$
v_1 = 44.44\,\text{V},
\qquad
v_2 = 35.56\,\text{V},
\qquad
v_3 = 31.11\,\text{V}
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

El ejemplo de la sección 3.9 de estos apuntes muestra que, con el modelo del transistor, el nodal resulta incluso directo.
Lo que sí hace falta, con cualquiera de los dos, es reemplazar antes el transistor por su modelo con fuente controlada (p. 109).

### Ejemplo: el mismo circuito por los dos métodos

Ejemplo original.
Una escalera de resistores se alimenta con una fuente de 30 V entre el nodo 0 (referencia) y el nodo $a$.
De $a$ al nodo 1 hay $2\,\Omega$; del nodo 1 a la referencia, $4\,\Omega$; del nodo 1 al nodo 2, $8\,\Omega$; del nodo 2 a la referencia, dos resistores en paralelo de $6\,\Omega$ y $12\,\Omega$.
Se pide resolverla por los dos métodos y comparar el trabajo.

![Escalera original: fuente de 30 V de tierra (nodo 0) al nodo a, con el terminal + en a; resistor de 2 Ω de a al nodo 1; resistor de 4 Ω del nodo 1 a tierra; resistor de 8 Ω del nodo 1 al nodo 2; resistores de 6 Ω y 12 Ω en paralelo del nodo 2 a tierra; corrientes de lazo i1, i2, i3 en sentido horario.](img/cap03/esquema-escalera.png)

*Cálculo previo.*
Hay $b = 6$ ramas y $n = 4$ nodos, así que $l = 3$ lazos.
Nodal: $3 - 1 = 2$ ecuaciones (la fuente fija $v_a = 30\,\text{V}$).
Lazos: $3 - 0 = 3$ ecuaciones.
Conviene el nodal.

*Por análisis nodal.*

$$
\begin{bmatrix} \tfrac12 + \tfrac14 + \tfrac18 & -\tfrac18 \\[2pt] -\tfrac18 & \tfrac18 + \tfrac16 + \tfrac1{12} \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
=
\begin{bmatrix} 30/2 \\ 0 \end{bmatrix}
\quad\Rightarrow\quad
v_1 = 18\,\text{V},\;\; v_2 = 6\,\text{V}
$$

(La fuente de tensión con su resistor de 2 Ω en serie entra como una corriente $30/2$ hacia el nodo 1 más una conductancia $1/2$ en la diagonal.)

*Por análisis de lazo.*
Lazo 1: fuente, 2 Ω y 4 Ω; lazo 2: 4 Ω, 8 Ω y 6 Ω; lazo 3: 6 Ω y 12 Ω.

$$
\begin{bmatrix} 6 & -4 & 0 \\ -4 & 18 & -6 \\ 0 & -6 & 18 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
=
\begin{bmatrix} 30 \\ 0 \\ 0 \end{bmatrix}
\quad\Rightarrow\quad
i_1 = 6\,\text{A},\;\; i_2 = 1.5\,\text{A},\;\; i_3 = 0.5\,\text{A}
$$

*Comparación.*
Las dos soluciones coinciden: $v_1 = 4(i_1 - i_2) = 18\,\text{V}$ y $v_2 = 12\,i_3 = 6\,\text{V}$.
Corrientes de rama: 6 A en el de 2 Ω, 4.5 A en el de 4 Ω, 1.5 A en el de 8 Ω, 1 A en el de 6 Ω y 0.5 A en el de 12 Ω.
La fuente entrega $30 \cdot 6 = 180\,\text{W}$ y los resistores absorben $72 + 81 + 18 + 6 + 3 = 180\,\text{W}$.
El lazo 3 existe sólo porque hay dos resistores en paralelo; reemplazándolos por su equivalente de 4 Ω, el análisis de lazo también bajaría a dos ecuaciones.
Simplificar antes de plantear es parte de la elección.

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

### Los ejemplos del libro

El ejemplo 3.10 del libro (pp. 105–106) calcula con PSpice las tensiones de un circuito de tres nodos con una fuente de 120 V y una de 3 A ($V_2 = 81.29\,\text{V}$, $V_3 = 89.03\,\text{V}$); el 3.11 (pp. 106–107) resuelve un circuito con una fuente de tensión controlada por tensión, $3v_o$, y mide tres corrientes con IPROBE ($i_1 = i_2 = 1.333\,\text{A}$, $i_3 = 2.667\,\text{A}$).

![Circuito del ejemplo 3.10: fuente de 120 V del nodo 0 al nodo 1, con el terminal + en 1; resistor de 20 Ω de 1 a 2; resistor de 30 Ω de 2 a 0; resistor de 10 Ω de 2 a 3; resistor de 40 Ω de 3 a 0 y fuente de 3 A que inyecta en el nodo 3.](img/cap03/fig-3-31.png)

??? example "Código del ejemplo 3.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_10.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_10.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_10.m"
        ```

![Circuito del ejemplo 3.11: fuente de 24 V a la izquierda con el + arriba; resistor de 4 Ω hasta un nodo con un resistor de 2 Ω a tierra (corriente i1); de ahí, un resistor de 2 Ω y la fuente controlada 3vo, con el + a la derecha, hasta otro nodo con un resistor de 8 Ω a tierra (corriente i2); un resistor de 1 Ω une por arriba los dos nodos; a la derecha, un resistor de 4 Ω a tierra con la corriente i3 y la tensión vo.](img/cap03/fig-3-34.png)
Los dos, con sus problemas de práctica, están resueltos en ngspice, Python y Octave en la página de [ejercicios resueltos del capítulo](../exercises/sadiku-cap03.md), donde además el netlist se puede editar y simular en el navegador.

??? example "Código del ejemplo 3.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_11.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_11.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_11.m"
        ```

!!! warning "Errata del libro"
    Problema de práctica 3.10, p. 106, dice $V_1 = 240\,\text{V}$; debe decir $V_1 = -40\,\text{V}$, porque la fuente de 2 A saca su corriente del nodo 1 por los resistores de 30 Ω y 60 Ω a tierra: $V_1/30 + V_1/60 = -2$.

Todo indica que el signo menos se imprimió como un 2; $V_2$ y $V_3$ están bien (ver la página de ejercicios).

*Libro: sección 3.8, figuras 3.31–3.36, ejemplos 3.10–3.11, pp. 105–107; apéndice D.*

## 3.9 Aplicaciones: circuitos de continua con transistores

### El transistor bipolar y sus relaciones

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

Con $\alpha = 0.99$, por ejemplo, $\beta = 99$: una corriente de base cien veces menor gobierna la de colector.
Esa es la ganancia que hace del transistor un amplificador.

### El modelo de continua

![Transistor npn y su modelo de continua: a) símbolo con la corriente de base IB y las tensiones VBE y VCE; b) modelo con una fuente de tensión VBE entre base y emisor y una fuente de corriente controlada βIB entre colector y emisor.](img/cap03/fig-3-40.png)

Las relaciones del modo activo dicen que, entre sus terminales, el transistor se puede reemplazar por dos elementos ya conocidos (figura 3.40):

- entre base y emisor, una fuente de tensión independiente de $0.7\,\text{V}$;
- entre colector y emisor, una fuente de corriente controlada por corriente, de valor $\beta I_B$.

Con el transistor reemplazado, el circuito es lineal y se resuelve con cualquiera de los dos métodos del capítulo.
La fuente de 0.7 V entre base y emisor forma un supernodo si ninguno de los dos terminales está en la referencia; la fuente controlada forma un superlazo si está entre dos lazos.
Este modelo justifica las fuentes dependientes de la sección 1.6: casi cualquier dispositivo activo se describe, en su zona lineal, con alguna de ellas.

!!! tip "Procedimiento para un circuito con BJT"
    1. Suponer que el transistor está en modo activo y reemplazarlo por su modelo.
    2. Resolver el circuito lineal (análisis de lazo o nodal).
    3. Comprobar la suposición: $I_B > 0$ y $V_{CE}$ por encima de unos $0.2\,\text{V}$.
       Si $V_{CE}$ da menor, el transistor está saturado y el modelo no vale.

El paso 3 no aparece en el libro, pero es el que separa un resultado correcto de uno que sólo es aritméticamente consistente.

En el ejemplo 3.12 del libro (p. 110) el emisor está en la referencia, así que basta la LTK en el lazo de entrada ($I_B = 3.3\,\text{V}/20\,\text{k}\Omega = 165\,\mu\text{A}$), la ganancia ($I_C = 8.25\,\text{mA}$) y la LTK en el de salida ($v_o = V_{CE} = 5.175\,\text{V}$).

![Circuito del ejemplo 3.12: lazo de entrada con una fuente de 4 V (terminal + arriba) y un resistor de 20 kΩ hasta la base, con IB entrando y VBE entre base y emisor; lazo de salida con un resistor de 100 Ω del colector a una fuente de 6 V (terminal + arriba), con IC hacia el colector y la salida vo entre colector y emisor; el emisor está en la referencia.](img/cap03/fig-3-41.png)

??? example "Código del ejemplo 3.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_12.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_12.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_12.m"
        ```

En el ejemplo 3.13 (pp. 111–112) la base está alimentada por un divisor y el libro resuelve por análisis de lazo, por nodal con el modelo y por simulación; los tres dan $v_o = 14.575\,\text{V}$.

![Circuito del ejemplo 3.13: fuente de 2 V (terminal + arriba) con un resistor de 100 kΩ hasta la base y uno de 200 kΩ de la base a la referencia; resistor de 1 kΩ del colector a una fuente de 16 V (terminal + arriba); emisor a la referencia y salida vo entre colector y emisor.](img/cap03/fig-3-43.png)

??? example "Código del ejemplo 3.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_3_13.py"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_3_13.m"
        --8<-- "docs/apuntes/src/cap03/ejemplo_3_13.m"
        ```

### Ejemplo: amplificador con resistor de emisor, por los dos métodos

Ejemplo original.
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

*Por análisis de lazo.*
Con el modelo, el lazo de entrada recorre $V_{BB}$, $R_B$, la fuente de 0.7 V y $R_E$; por $R_E$ circula $I_E = (1 + \beta) I_B$:

$$
-V_{BB} + R_B I_B + V_{BE} + R_E (1 + \beta) I_B = 0
\quad\Rightarrow\quad
I_B = \frac{V_{BB} - V_{BE}}{R_B + (1 + \beta) R_E} = \frac{4.3}{201\,\text{k}\Omega} = 21.39\,\mu\text{A}
$$

Entonces $I_C = 2.139\,\text{mA}$ e $I_E = 2.161\,\text{mA}$.

*Por análisis nodal.*
La fuente de 0.7 V une base y emisor, ninguno en la referencia: es un supernodo $\{B, E\}$ con la restricción $V_B = V_E + 0.7$.
Al supernodo entran $I_B = (V_{BB} - V_B)/R_B$ por $R_B$ y $\beta I_B$ por la fuente controlada; sale $V_E/R_E$ por $R_E$:

$$
(1 + \beta)\,\frac{V_{BB} - 0.7 - V_E}{R_B} = \frac{V_E}{R_E}
\quad\Rightarrow\quad
V_E = \frac{(1 + \beta) R_E\,(V_{BB} - 0.7)}{R_B + (1 + \beta) R_E} = \frac{101 \cdot 4.3}{201} = 2.161\,\text{V}
$$

En el colector, $V_C = V_{CC} - R_C\,\beta I_B = 12 - 2\,\text{k}\Omega \cdot 2.139\,\text{mA} = 7.721\,\text{V}$.
Las dos vías coinciden: $V_E = R_E I_E$.

*Resultados y comprobación del modo.*
$V_B = 2.861\,\text{V}$, $V_E = 2.161\,\text{V}$, $V_C = 7.721\,\text{V}$, y $V_{CE} = 5.561\,\text{V}$, superior a 0.2 V con amplio margen: el transistor está en modo activo y el modelo era válido.

*Balance de potencia.*
Las fuentes entregan $5 \cdot 21.39\,\mu\text{A} + 12 \cdot 2.139\,\text{mA} = 0.107 + 25.672 = 25.779\,\text{mW}$.
Los resistores absorben $0.046 + 4.669 + 9.153 = 13.868\,\text{mW}$ ($R_B$, $R_E$, $R_C$) y el transistor $V_{BE} I_B + V_{CE} I_C = 0.015 + 11.896 = 11.911\,\text{mW}$; la suma es $25.779\,\text{mW}$.

*Efecto del resistor de emisor.*
Desde la base, $R_E$ «se ve» multiplicado por $1 + \beta$: el denominador de $I_B$ es $R_B + 101\,\text{k}\Omega$.
Eso estabiliza el punto de operación frente a la dispersión de $\beta$: con $\beta = 200$ la corriente de colector sube a $2.857\,\text{mA}$ (un 34 % más), mientras que sin $R_E$ pasaría de $4.3$ a $8.6\,\text{mA}$ y el transistor se saturaría (la fórmula daría $V_C$ negativa).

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
