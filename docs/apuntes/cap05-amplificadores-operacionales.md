# Capítulo 5: Amplificadores operacionales

Hasta aquí los circuitos tenían resistores, fuentes independientes y, a lo sumo, una fuente controlada aislada.
Este capítulo presenta el primer elemento **activo** que se usa como un bloque: el amplificador operacional, un circuito integrado que, visto desde sus terminales, es una fuente de tensión controlada por tensión con una ganancia muy grande.
Esa ganancia por sí sola tiene poca utilidad, porque es imprecisa y satura con cualquier señal; lo que la vuelve útil es la **retroalimentación negativa**, que la cambia por una ganancia menor que depende sólo de un par de resistores.
Con esa idea se construyen el amplificador inversor, el no inversor, el seguidor, el sumador y el amplificador de diferencia, y con ellos, conectados en cascada, el amplificador de instrumentación y el convertidor digital-analógico.
Las herramientas de análisis son las del capítulo 3: todo circuito con amplificadores operacionales se resuelve por análisis nodal, con dos reglas adicionales en los terminales de entrada.

En un sistema de potencia los amplificadores operacionales no están en la red, pero sí en todo lo que la observa.
Las corrientes y tensiones de la red llegan a un relé de protección, a un medidor o a una unidad de medición fasorial a través de transformadores de corriente (TC) y de tensión (TT), y de ahí a una cadena electrónica que las convierte en tensiones pequeñas, las amplifica, les resta el ruido de modo común y las entrega a un conversor analógico-digital.
Cada eslabón de esa cadena es un circuito de este capítulo; su precisión y su rango (que no sature durante una falla) son lo que se diseña.
Los datos que usa una optimización de topología (flujos por las líneas, tensiones de barra, estado de los interruptores) pasan todos por ahí.

## Objetivos

Al terminar el capítulo se puede:

- describir el amplificador operacional por su modelo de circuito (resistencia de entrada, resistencia de salida y fuente controlada) y por sus límites de saturación;
- resolver por análisis nodal un circuito con el modelo de ganancia finita y explicar por qué la ganancia de lazo cerrado casi no depende de la ganancia del amplificador;
- aplicar las dos reglas del amplificador ideal (corrientes de entrada nulas, entradas a igual tensión) y saber cuándo valen;
- deducir y usar las relaciones del inversor, el no inversor, el seguidor, el sumador y el amplificador de diferencia;
- separar una señal en modo diferencial y modo común, y estimar cuánto modo común deja pasar un amplificador de diferencia con resistores imperfectos;
- analizar etapas en cascada, verificando en cada una que no se sature;
- describir un amplificador operacional en un netlist de SPICE;
- explicar cómo funcionan un convertidor digital-analógico de resistores ponderados y un amplificador de instrumentación, y dónde aparecen en la medición de una red eléctrica.

## 5.1 Introducción

El nombre viene de las computadoras analógicas de mediados del siglo XX, en las que estos amplificadores realizaban operaciones matemáticas (sumar, restar, multiplicar por una constante, integrar, derivar) sobre tensiones que representaban variables.
Hoy se usan por las mismas razones: son de bajo costo, están disponibles en numerosas variantes y, con retroalimentación, se comportan de forma predecible.

El capítulo sigue este recorrido:

```mermaid
flowchart LR
    M[Modelo con ganancia<br/>finita, Ri y Ro] --> I[Modelo ideal:<br/>i = 0, v+ = v-]
    I --> B[Bloques básicos:<br/>inversor, no inversor,<br/>seguidor, sumador,<br/>diferencia]
    B --> C[Cascada de etapas]
    C --> A[Aplicaciones:<br/>CDA y amplificador<br/>de instrumentación]
    M -.-> S[SPICE: modelos<br/>no ideales]
```

Las integraciones y derivaciones necesitan capacitores e inductores y quedan para el capítulo 6.

*Libro: sección 5.1, p. 176.*

## 5.2 Amplificadores operacionales

### Terminales y alimentación

Un amplificador operacional típico (el 741, en una cápsula de ocho patas) tiene cinco terminales de interés: dos entradas, una salida y dos de alimentación.
Las entradas se marcan con $-$ (**inversora**) y $+$ (**no inversora**): una señal aplicada a la entrada $+$ aparece en la salida con el mismo signo, y una aplicada a la entrada $-$, con el signo cambiado.
De las otras tres patas, la 8 no tiene conexión y la 1 y la 5 sirven para el ajuste de compensación del cero, que no se usa en este capítulo.

El amplificador necesita dos fuentes de cd (corriente directa, también llamada corriente continua), $+V_{CC}$ y $-V_{CC}$ respecto de una referencia común; en los esquemas casi nunca se dibujan, aunque están presentes.
De ellas proviene la energía que el amplificador entrega a la carga: por eso es un elemento activo.
La LCK aplicada al amplificador entero, como si fuera un nodo, muestra que la corriente de salida no proviene de las entradas sino de las fuentes:

$$
i_o = i_1 + i_2 + i_+ + i_-
\tag{5.1}
$$

donde $i_1$ e $i_2$ son las corrientes que entran por las entradas e $i_+$, $i_-$ las que entran por las patas de alimentación.

!!! warning "Errata del libro"
    Figura 5.2b), p. 177, dice «Salida no inversora» en la pata 3; debe decir «Entrada no inversora», porque la única salida es la pata 6, como indica la figura 5.2a).

### El modelo de circuito

![Modelo no ideal del amplificador operacional: entre las entradas v1 (inversora, arriba) y v2 (no inversora, abajo) hay una resistencia Ri sobre la que cae vd, con el + abajo; la salida vo es una fuente de tensión controlada A·vd, referida a tierra, en serie con una resistencia Ro.](img/cap05/fig-5-04.png)

Para el análisis, el circuito integrado se reemplaza por tres elementos lineales (figura 5.4):

- una resistencia $R_i$ entre las dos entradas, que es la resistencia de Thevenin vista desde ellas;
- una fuente de tensión controlada por tensión, que toma la tensión entre las dos entradas y la multiplica por la **ganancia de lazo abierto** $A$;
- una resistencia $R_o$ en serie con esa fuente, que es la resistencia de Thevenin vista desde la salida.

La tensión que gobierna la fuente es la **tensión diferencial de entrada**, con $v_1$ la tensión de la entrada inversora y $v_2$ la de la no inversora, ambas respecto de tierra:

$$
v_d = v_2 - v_1
\tag{5.2}
$$

Sin carga ni retroalimentación, la salida es entonces

$$
v_o = A\,v_d = A\,(v_2 - v_1)
\tag{5.3}
$$

!!! warning "Errata del libro"
    (5.3), p. 177, dice $v_o = Av_o = A(v_2 - v_1)$; debe decir $v_o = Av_d = A(v_2 - v_1)$, porque la fuente multiplica la tensión diferencial de entrada, no la de salida.

Los valores que se encuentran en la práctica (tabla 5.1 del libro):

| Parámetro | Rango típico | Ideal |
|:--|:--|:--|
| Ganancia de lazo abierto $A$ | $10^5$ a $10^8$ | $\infty$ |
| Resistencia de entrada $R_i$ | $10^5$ a $10^{13}\,\Omega$ | $\infty$ |
| Resistencia de salida $R_o$ | 10 a 100 Ω | 0 |
| Tensión de alimentación $V_{CC}$ | 5 a 24 V | |

La ganancia se da a menudo en decibeles, $A_{\text{dB}} = 20\log_{10} A$: $A = 2 \times 10^5$ son 106 dB.

### Saturación

La salida no puede ir más allá de las tensiones de alimentación (en un amplificador real, queda limitada incluso uno o dos voltios antes).
La característica $v_o(v_d)$ tiene tres tramos (figura 5.5): saturación negativa en $-V_{CC}$, un tramo lineal de pendiente $A$ y saturación positiva en $+V_{CC}$.

![Característica de transferencia del amplificador operacional: vo en función de vd; un tramo recto que pasa por el origen y dos tramos horizontales, en VCC (saturación positiva) y en -VCC (saturación negativa).](img/cap05/fig-5-05.png)

En el libro, y en estos apuntes, se supone que el amplificador trabaja en el tramo lineal:

$$
-V_{CC} \le v_o \le V_{CC}
\tag{5.4}
$$

El cálculo que conviene hacer en cada caso: con $A = 2 \times 10^5$ y $V_{CC} = 15\,\text{V}$, el tramo lineal abarca $|v_d| \le 15/(2 \times 10^5) = 75\,\mu\text{V}$.
Una entrada de unos pocos milivoltios aplicada directamente entre los terminales ya satura la salida.
Por eso un amplificador operacional nunca se usa «solo» como amplificador: sin retroalimentación es un comparador, no un amplificador lineal.

### La retroalimentación negativa

Hay retroalimentación negativa cuando una parte de la salida vuelve a la entrada **inversora**.
El mecanismo se entiende sin ecuaciones: si la salida sube en exceso, la entrada inversora sube con ella, $v_d$ baja y la salida se corrige hacia abajo.
El circuito alcanza por sí mismo el punto de equilibrio en el que $v_d$ es la tensión, muy pequeña, necesaria para sostener la salida, $v_d = v_o/A$.

La relación entre la salida y la señal de entrada con el lazo cerrado es la **ganancia de lazo cerrado**.
El libro afirma, sin demostrarlo, que esa ganancia es casi insensible a $A$ (p. 178).
Para ver cuánto depende de $A$, conviene resolver un caso con $R_i = \infty$ y $R_o = 0$ pero $A$ finita.

### Origen de la ganancia de lazo cerrado

En el inversor de la figura 5.6a), con resistor de entrada $R_1$ y de retroalimentación $R_f$, hay dos incógnitas: la tensión $v_1$ de la entrada inversora y la salida $v_o$ (desarrollo propio).

*Primera ecuación: la LCK en la entrada inversora.*
Con $R_i = \infty$ no entra corriente al amplificador, de modo que la corriente que llega por $R_1$ sigue completa por $R_f$:

$$
\frac{v_s - v_1}{R_1} = \frac{v_1 - v_o}{R_f}
$$

*Segunda ecuación: la fuente controlada.*
La entrada no inversora está a tierra, así que $v_d = 0 - v_1$, y con $R_o = 0$ la salida es directamente la fuente:

$$
v_o = A\,v_d = -A\,v_1
\quad\Rightarrow\quad
v_1 = -\frac{v_o}{A}
$$

*Sustitución.*
Al reemplazar $v_1$ en la primera ecuación y reunir los términos con $v_o$:

$$
\frac{v_s}{R_1} = -v_o\left[\frac{1}{R_f} + \frac{1}{A}\left(\frac{1}{R_1} + \frac{1}{R_f}\right)\right]
$$

Se multiplica por $R_f$ y se despeja:

$$
\frac{v_o}{v_s} = -\frac{R_f}{R_1}\;\frac{1}{1 + \dfrac{1}{A}\left(1 + \dfrac{R_f}{R_1}\right)}
$$

El paréntesis del denominador es el inverso de una fracción conocida:

$$
\frac{v_o}{v_s} = -\frac{R_f}{R_1}\;\frac{1}{1 + \dfrac{1}{A\beta}},
\qquad
\beta = \frac{R_1}{R_1 + R_f}
$$

$\beta$ es la fracción de la salida que el divisor $R_f$–$R_1$ devuelve a la entrada inversora (con la fuente $v_s$ anulada, $v_1 = \beta\,v_o$) y $A\beta$ es la **ganancia de lazo**: lo que se amplifica una señal al recorrer una vez el camino amplificador–divisor.
El primer factor, $-R_f/R_1$, es la ganancia que tendría el circuito con $A$ infinita; el segundo, siempre menor que 1, es la corrección por la ganancia finita.

Mientras $A\beta \gg 1$, el segundo factor vale casi 1 y la ganancia queda fijada por el cociente de dos resistores.
Para $R_f/R_1 = 2$ ($\beta = 1/3$), como en el ejemplo 5.1:

| $A$ | $A\beta$ | $v_o/v_s$ | Diferencia con $-2$ |
|:--|:--|:--|:--|
| $10$ | 3.33 | $-1.5385$ | 23 % |
| $10^2$ | 33.3 | $-1.9417$ | 2.9 % |
| $10^3$ | 333 | $-1.99402$ | 0.30 % |
| $10^5$ | 33 333 | $-1.999940$ | 0.0030 % |
| $2 \times 10^5$ | 66 667 | $-1.999970$ | 0.0015 % |

Las dos últimas filas muestran la insensibilidad: $A$ se duplica y la ganancia de lazo cerrado cambia 15 partes por millón.
En general, si $A$ cambia (lo hace con la temperatura, con el lote de fabricación y con la frecuencia), la ganancia de lazo cerrado cambia en una fracción del orden de $1/(A\beta)$.
Esa es la razón de que los amplificadores operacionales se usen siempre con retroalimentación: se cambia ganancia sobrante por precisión.

La misma deducción da la tensión que queda entre las entradas, $v_1 = -v_o/A$: con una salida de 10 V y $A = 2 \times 10^5$ son 50 µV.
La fórmula deja de valer cuando la salida que predice supera $\pm V_{CC}$ (el amplificador se satura y la fuente controlada ya no vale $A\,v_d$) y cuando la retroalimentación llega a la entrada no inversora, caso en el que el signo de $A\beta$ se invierte y el circuito no tiene un punto de equilibrio estable en el tramo lineal.

### Ejemplo 5.1 del libro: inversor con el modelo de ganancia finita

En el ejemplo 5.1 (pp. 178–179), un 741 ($A = 2 \times 10^5$, $R_i = 2\,\text{M}\Omega$, $R_o = 50\,\Omega$) se conecta como inversor con $R_1 = 10\,\text{k}\Omega$ y $R_f = 20\,\text{k}\Omega$; se pide la ganancia de lazo cerrado y la corriente del resistor de 20 kΩ cuando $v_s = 2\,\text{V}$.

![Ejemplo 5.1: a) inversor con un 741, fuente vs, resistor de 10 kΩ a la entrada inversora (nodo 1), resistor de 20 kΩ del nodo 1 a la salida O y entrada no inversora a tierra; b) el mismo circuito con el modelo: Ri = 2 MΩ del nodo 1 a tierra, con vd positiva abajo, y la fuente controlada A·vd en serie con Ro = 50 Ω hasta el nodo O.](img/cap05/fig-5-06.png)

*Planteo.*
Con el modelo de la figura 5.6b) quedan dos incógnitas, la tensión $v_1$ de la entrada inversora y la tensión de salida $v_o$.
La entrada no inversora está a tierra, así que $v_d = 0 - v_1 = -v_1$ y la fuente controlada vale $-A v_1$.
El libro despeja $v_1$ de una ecuación y sustituye; aquí se plantea la matriz nodal completa, con la convención «corrientes que salen del nodo» del capítulo 3.

*Ecuaciones.*
Nodo 1 (salen corrientes hacia la fuente por 10 kΩ, hacia tierra por $R_i$ y hacia la salida por 20 kΩ):

$$
\frac{v_1 - v_s}{10\,\text{k}\Omega} + \frac{v_1}{2\,\text{M}\Omega} + \frac{v_1 - v_o}{20\,\text{k}\Omega} = 0
$$

Nodo O (salen hacia el nodo 1 por 20 kΩ y hacia la fuente controlada por $R_o$):

$$
\frac{v_o - v_1}{20\,\text{k}\Omega} + \frac{v_o - (-A v_1)}{50\,\Omega} = 0
$$

*Solución.*
En forma matricial, con las conductancias en siemens:

$$
\begin{bmatrix}
1.505 \times 10^{-4} & -5 \times 10^{-5} \\
-5 \times 10^{-5} + \tfrac{A}{50} & 5 \times 10^{-5} + \tfrac{1}{50}
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_o \end{bmatrix}
=
\begin{bmatrix} v_s / 10^4 \\ 0 \end{bmatrix}
$$

El término $A/50 = 4000\,\text{S}$ es el que vuelve asimétrica la matriz: es la contribución de la fuente controlada, como en el capítulo 3.
Con $v_s = 2\,\text{V}$ resulta

$$
v_1 = 20.05\,\mu\text{V},
\qquad
v_o = -3.99994\,\text{V},
\qquad
\frac{v_o}{v_s} = -1.999970
$$

y la corriente del resistor de 20 kΩ, del nodo 1 a la salida, es $i = (v_1 - v_o)/20\,\text{k}\Omega = 0.19999\,\text{mA}$.

*Verificación.*
La fórmula de la ganancia de lazo cerrado, con $\beta = 10/30 = 1/3$ y $A\beta = 66\,667$, da $-2/(1 + 1.5 \times 10^{-5}) = -1.999970$: la misma cifra, lo que muestra que $R_i$ y $R_o$ casi no influyen.
El error respecto del ideal ($-2$) es de 15 partes por millón.
La LCK del nodo 1 se comprueba con los valores obtenidos: por el resistor de 10 kΩ llegan $(2 - 0.00002005)/10\,\text{k}\Omega = 0.199998\,\text{mA}$, por $R_i$ se desvían $20.05\,\mu\text{V}/2\,\text{M}\Omega = 10\,\text{pA}$ y el resto, $0.199998\,\text{mA}$ en las cifras que se escriben, sigue por el resistor de 20 kΩ.
La corriente que toma la entrada es veinte millones de veces menor que la de la señal, lo que anticipa la primera regla del modelo ideal.
Además, la entrada inversora queda a sólo 20 µV de tierra: es casi una **tierra virtual**, idea que la sección siguiente lleva al límite.
Una simulación del mismo modelo en ngspice (sección 5.9) da $v(o) = -3.99994\,\text{V}$ y $v(n) = 20.05\,\mu\text{V}$.

??? example "Código del ejemplo 5.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_1.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_1.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_1.m"
        ```

!!! note "Sobre los números del libro"
    El libro obtiene $v_1 = 20.07\,\mu\text{V}$ porque, para despejarla, redondea una de las ecuaciones ($200 v_s = 301 v_1 - 100 v_o$ pasa a $2v_s \simeq 3v_1 - v_o$).
    Con la ecuación sin redondear se obtiene $20.05\,\mu\text{V}$; la ganancia y la corriente no cambian en las cifras que se dan.

!!! warning "Errata del libro"
    Ejemplo 5.1, p. 179, dice $200v_x = 301v_1 - 100v_O$ para el nodo 1; debe decir $200v_s = 301v_1 - 100v_o$, porque el circuito no tiene ninguna $v_x$, y $v_O$, la tensión del nodo $O$, es la salida $v_o$.

#### Problema de práctica 5.1: el no inversor con el modelo del 741

Se pide la ganancia de lazo cerrado $v_o/v_s$ del circuito de la figura 5.7 con el mismo 741 del ejemplo 5.1, y la corriente de salida $i_o$ con $v_s = 1\,\text{V}$ (p. 179).
Respuesta del libro: $v_o/v_s = 9.00041$ e $i_o = 0.657\,\text{mA}$, con una errata que se explica al final.

![Circuito del problema de práctica 5.1: la fuente vs, con el + arriba, va de tierra a la entrada no inversora del 741; la entrada inversora está unida a tierra por 5 kΩ y a la salida por 40 kΩ; la carga de 20 kΩ va de la salida a tierra, con vo positiva arriba, y la corriente io sale del amplificador hacia la derecha.](img/cap05/fig-5-07.png)

*Planteo.*
Es el no inversor que el ejemplo 5.2 resuelve con el modelo ideal, ahora con el modelo de la figura 5.4: $R_i = 2\,\text{M}\Omega$ entre las entradas y la fuente $A\,v_d$, con $A = 2 \times 10^5$, en serie con $R_o = 50\,\Omega$.
La fuente fija la entrada no inversora, $v_2 = v_s$.
Quedan dos incógnitas, la tensión $v_1$ de la entrada inversora y la salida $v_o$, con $v_d = v_s - v_1$; se usa la convención «corrientes que salen del nodo» del ejemplo 5.1.

*Ecuaciones.*
Entrada inversora (salen corrientes a tierra por 5 kΩ, a la salida por 40 kΩ y hacia la entrada no inversora por $R_i$):

$$
\frac{v_1}{5\,\text{k}\Omega} + \frac{v_1 - v_o}{40\,\text{k}\Omega} + \frac{v_1 - v_s}{2\,\text{M}\Omega} = 0
$$

Salida (salen hacia la entrada inversora, hacia la carga y hacia la fuente controlada por $R_o$):

$$
\frac{v_o - v_1}{40\,\text{k}\Omega} + \frac{v_o}{20\,\text{k}\Omega} + \frac{v_o - A\,(v_s - v_1)}{50\,\Omega} = 0
$$

*Solución.*
Con $v_s = 1\,\text{V}$ el sistema de 2 × 2 da

$$
v_1 = 0.9999548\,\text{V},
\qquad
v_o = 8.999593\,\text{V},
\qquad
\frac{v_o}{v_s} = 8.99959
$$

y entre las entradas quedan $v_d = v_s - v_1 = 45.16\,\mu\text{V}$.
La corriente de salida es la que toman el divisor y la carga (la de $R_i$ llega al nodo de la entrada inversora, no al de la salida):

$$
i_o = \frac{v_o - v_1}{40\,\text{k}\Omega} + \frac{v_o}{20\,\text{k}\Omega} = 0.199991 + 0.449980 = 0.649971\,\text{mA}
$$

*Verificación.*
La tensión entre las entradas tiene que bastar para que la fuente controlada sostenga la salida más la caída en $R_o$: $(v_o + R_o\,i_o)/A = (8.999593 + 0.032499)/(2 \times 10^5) = 45.16\,\mu\text{V}$, el mismo valor.
La fórmula del no inversor con ganancia finita (sección 5.5), con $\beta = 5/45 = 1/9$, da $9/(1 + 9/(2 \times 10^5)) = 8.99960$; difiere en la sexta cifra porque no incluye $R_i$ ni $R_o$.
La simulación del mismo modelo en ngspice (código de este problema) da $v_o/v_s = 8.99959$ e $i_o = 0.649971\,\text{mA}$.

??? example "Código del problema de práctica 5.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_1.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_1.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_1.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_1.m"
        ```

!!! warning "Errata del libro"
    Problema de práctica 5.1, p. 179, dice que con el modelo no ideal la ganancia es 9.00041 y la corriente 0.657 mA; debe decir 8.99959 y 0.650 mA, porque con $A$ finita la ganancia queda **por debajo** de la ideal: el factor $1/(1 + 1/(A\beta))$ es menor que 1.

Son los valores que da el modelo de la figura 5.4; el ejemplo 5.2 del libro repite los impresos.
Aquí $\beta = 1/9$ y el defecto es $9 \cdot 9/A = 4.1 \times 10^{-4}$, que es la diferencia con 9 que aparece en el libro con el signo cambiado.

*Libro: sección 5.2, ecuaciones (5.1)–(5.4), tabla 5.1, figuras 5.1–5.7, ejemplo 5.1, pp. 176–179.*

## 5.3 Amplificador operacional ideal

### Tres límites y dos reglas

El ejemplo anterior muestra que los parámetros reales están tan lejos de los valores del circuito que conviene llevarlos al límite.
El amplificador **ideal** tiene $A \to \infty$, $R_i \to \infty$ y $R_o \to 0$.
De esos límites se deducen las dos reglas con las que se analiza cualquier circuito de este capítulo (figura 5.8).

![Modelo del amplificador operacional ideal: las corrientes de entrada i1 e i2 valen cero y la tensión de la entrada no inversora es igual a la de la inversora, v2 = v1; la salida vo se mide respecto de tierra.](img/cap05/fig-5-08.png)

**Regla 1: no entra corriente por las entradas.**
Con $R_i$ infinita el par de entradas es un circuito abierto:

$$
i_1 = 0, \qquad i_2 = 0
\tag{5.5}
$$

**Regla 2: las dos entradas están a la misma tensión.**
La salida es finita (está acotada por la alimentación) y vale $A v_d$; si $A \to \infty$, la única forma de que el producto sea finito es que $v_d \to 0$:

$$
v_d = v_2 - v_1 = 0
\tag{5.6}
$$

$$
v_1 = v_2
\tag{5.7}
$$

El libro lo resume en una nota al margen: el par de entradas, «para cálculos de tensión el puerto de entrada se comporta como un cortocircuito y para cálculos de corriente se comporta como un circuito abierto» (p. 180).
Es un cortocircuito por el que no pasa corriente, algo que ningún elemento pasivo hace: por eso se lo llama **cortocircuito virtual**, y cuando una de las entradas está a tierra, la otra es una **tierra virtual**.

Dos puntos que las reglas **no** establecen:

- la corriente de salida no es cero: la salida se comporta como una fuente de tensión ideal que entrega la corriente que requiera el circuito, tomada de las fuentes de alimentación (ecuación 5.1);
- la tensión de salida no queda fijada por el amplificador sino por el resto del circuito, a través de la retroalimentación.

!!! warning "Cuándo vale la regla 2"
    La regla $v_1 = v_2$ no es una propiedad del componente sino del circuito: sólo se cumple si hay retroalimentación negativa (de la salida a la entrada $-$) y la salida resultante está dentro de $\pm V_{CC}$.
    Si el lazo va a la entrada $+$, o no hay lazo, el amplificador se satura y las entradas pueden estar a tensiones muy distintas.
    Después de resolver un circuito con el modelo ideal se debe verificar que $|v_o| < V_{CC}$; en caso contrario, el resultado no es válido.

### Cómo se analiza un circuito con amplificadores ideales

!!! tip "Procedimiento"
    1. Nombrar los nodos. Las entradas $+$ y $-$ de cada amplificador son nodos del circuito; su salida, otro.
    2. Escribir $v_- = v_+$ para cada amplificador. Si la entrada $+$ está a tierra o conectada a una fuente, eso da directamente la tensión de la entrada $-$.
    3. Escribir la LCK en los nodos de entrada, sin ninguna corriente hacia el amplificador.
    4. **No** escribir la LCK en el nodo de salida, salvo para calcular la corriente que entrega el amplificador: esa corriente es una incógnita más, y la ecuación sólo sirve para obtenerla al final.

Con este procedimiento, cada amplificador aporta una incógnita (su tensión de salida) y una ecuación (la igualdad de sus entradas), y el sistema sigue siendo cuadrado.
Es lo mismo que hace un simulador cuando representa el amplificador ideal: la ecuación $v_+ - v_- = 0$ ocupa la fila de la corriente de salida desconocida.

### Ejemplo 5.2 del libro: no inversor con las dos reglas

En el ejemplo 5.2 (pp. 180–181) la fuente $v_s$ va a la entrada $+$ de un amplificador ideal, la salida vuelve a la entrada $-$ por 40 kΩ, esa entrada va a tierra por 5 kΩ y la carga es de 20 kΩ; se piden la ganancia $v_o/v_s$ y la corriente de salida $i_o$ con $v_s = 1\,\text{V}$.
Es el circuito del problema de práctica 5.1, que el libro resuelve allí con el modelo del 741.

![Ejemplo 5.2: la fuente vs, con el + arriba, va de tierra a la entrada no inversora (v2); la entrada inversora (v1) está unida a la salida O por un resistor de 40 kΩ y a tierra por uno de 5 kΩ; la carga de 20 kΩ va de O a tierra, con vo positiva arriba; i1 = i2 = 0 y la corriente i0 sale del amplificador hacia O.](img/cap05/fig-5-09.png)

*Planteo.*
Los nodos son tres: la entrada no inversora ($v_2$), la inversora ($v_1$) y la salida $O$ ($v_o$).
La fuente fija $v_2$; la regla 2 fija $v_1$; queda una sola incógnita, $v_o$, que se obtiene de la LCK en la entrada inversora.
La LCK en el nodo $O$ no interviene en la ganancia: se usa al final para hallar $i_o$, la corriente que el amplificador entrega por su salida.

*Ecuaciones.*
La fuente está conectada directamente a la entrada no inversora, y las entradas están a la misma tensión:

$$
v_2 = v_s, \qquad v_1 = v_2 = v_s
$$

En la entrada inversora no entra corriente al amplificador ($i_1 = 0$), así que la corriente que llega desde la salida por 40 kΩ sigue completa a tierra por 5 kΩ:

$$
\frac{v_o - v_1}{40\,\text{k}\Omega} = \frac{v_1}{5\,\text{k}\Omega}
$$

Es la ecuación de un divisor de tensión: los dos resistores están en serie entre la salida y tierra, y $v_1$ es la tensión del de 5 kΩ, $v_1 = \tfrac{5}{5 + 40}\,v_o = v_o/9$.

*Solución.*
Con $v_1 = v_s$:

$$
v_s = \frac{v_o}{9}
\quad\Rightarrow\quad
\frac{v_o}{v_s} = 9
$$

Con $v_s = 1\,\text{V}$ la salida es $v_o = 9\,\text{V}$.
En el nodo $O$ la corriente del amplificador se reparte entre el divisor (45 kΩ en total) y la carga:

$$
i_o = \frac{9\,\text{V}}{45\,\text{k}\Omega} + \frac{9\,\text{V}}{20\,\text{k}\Omega} = 0.2 + 0.45 = 0.65\,\text{mA}
$$

La carga no modifica la ganancia: sólo aumenta la corriente que debe entregar la salida.

*Verificación.*
Balance de potencia: la fuente $v_s$ no entrega potencia, porque su corriente es $i_2 = 0$.
El amplificador entrega por su salida $9\,\text{V} \cdot 0.65\,\text{mA} = 5.85\,\text{mW}$, tomados de su alimentación.
Los resistores disipan $0.2^2 \cdot 40 = 1.6\,\text{mW}$, $0.2^2 \cdot 5 = 0.2\,\text{mW}$ y $0.45^2 \cdot 20 = 4.05\,\text{mW}$, que suman $5.85\,\text{mW}$.
El análisis nodal del circuito completo, con la corriente de salida como incógnita adicional (procedimiento anterior), da los mismos valores: $v_1 = 1\,\text{V}$, $v_o = 9\,\text{V}$, $i_o = 0.65\,\text{mA}$.

??? example "Código del ejemplo 5.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_2.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_2.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_2.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 5.2, p. 181, dice $i_o = 0.2 + 0.45 + 0.65\,\text{mA}$; debe decir $i_o = 0.2 + 0.45 = 0.65\,\text{mA}$, porque la corriente es la suma de dos términos.

#### Problema de práctica 5.2: el inversor del ejemplo 5.1 con el modelo ideal

Se pide repetir el ejemplo 5.1 (inversor con 10 kΩ de entrada, 20 kΩ de retroalimentación y $v_s = 2\,\text{V}$) con el amplificador ideal: la ganancia de lazo cerrado y la corriente del resistor de 20 kΩ (p. 181).
Respuesta del libro: $-2$ y 0.2 mA.

![Circuito del problema de práctica 5.2, el de la figura 5.6a): la fuente vs alimenta por 10 kΩ la entrada inversora del amplificador (nodo 1); 20 kΩ une el nodo 1 con la salida O; la entrada no inversora va a tierra. La parte b) de la figura, el modelo de ganancia finita, no se usa aquí.](img/cap05/fig-5-06.png)

*Planteo.*
Con el amplificador ideal, la entrada no inversora a tierra hace de la inversora una tierra virtual: $v_1 = 0$.
La corriente del resistor de 10 kΩ depende entonces sólo de la fuente y, como no puede entrar al amplificador, recorre completa el de 20 kΩ.

*Ecuaciones.*

$$
i = \frac{v_s - 0}{10\,\text{k}\Omega},
\qquad
i = \frac{0 - v_o}{20\,\text{k}\Omega}
$$

*Solución.*

$$
i = \frac{2\,\text{V}}{10\,\text{k}\Omega} = 0.2\,\text{mA},
\qquad
v_o = -20\,\text{k}\Omega \cdot 0.2\,\text{mA} = -4\,\text{V},
\qquad
\frac{v_o}{v_s} = -2
$$

Es la ganancia $-R_f/R_1$ de (5.9).

*Verificación.*
Balance de potencia: la fuente entrega $2\,\text{V} \cdot 0.2\,\text{mA} = 0.4\,\text{mW}$ y el amplificador, cuya salida está a $-4\,\text{V}$ y recibe los 0.2 mA, entrega $(-4\,\text{V})(-0.2\,\text{mA}) = 0.8\,\text{mW}$.
Los resistores disipan $0.2^2 \cdot 10 = 0.4\,\text{mW}$ y $0.2^2 \cdot 20 = 0.8\,\text{mW}$: 1.2 mW en total, igual a lo entregado.
El modelo del 741 del ejemplo 5.1 da $-1.999970$ y 0.199998 mA: el modelo ideal se aparta en 15 partes por millón.

??? example "Código del problema de práctica 5.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_2.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_2.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_2.m"
        ```

### El error de idealizar

El mismo circuito, resuelto con el modelo del 741 en el problema de práctica 5.1 (análisis nodal como en el ejemplo 5.1, con $A = 2 \times 10^5$, $R_i = 2\,\text{M}\Omega$ y $R_o = 50\,\Omega$), da:

| Magnitud | Modelo ideal | Modelo del 741 |
|:--|:--|:--|
| $v_1$ con $v_s = 1\,\text{V}$ | 1 V | 0.999955 V |
| $v_d = v_2 - v_1$ | 0 | 45.2 µV |
| $v_o/v_s$ | 9 | 8.99959 |
| $i_o$ | 0.65 mA | 0.650 mA |

La idealización cambia la cuarta cifra decimal de la ganancia.
La tensión entre las entradas, 45.2 µV, es la necesaria para que la fuente controlada sostenga la salida y la caída en $R_o$: $(v_o + R_o i_o)/A = (9.000 + 0.032)/(2 \times 10^5) = 45.2\,\mu\text{V}$.

La sección 5.5 deduce la fórmula del no inversor con $A$ finita, $v_o/v_s = (1/\beta)/(1 + 1/(A\beta))$, que da $9/(1 + 9/(2 \times 10^5)) = 8.99960$; las resistencias $R_i$ y $R_o$ cambian sólo la última cifra.

*Libro: sección 5.3, ecuaciones (5.5)–(5.7), figuras 5.8–5.9, ejemplo 5.2, pp. 179–181.*

## 5.4 Amplificador inversor

### El circuito y su ganancia

![Amplificador inversor: la fuente vi alimenta, a través de R1, la entrada inversora (nodo 1, a 0 V y sin corriente hacia el amplificador); Rf une el nodo 1 con la salida vo; la entrada no inversora va a tierra; corrientes i1 por R1 e i2 por Rf.](img/cap05/fig-5-10.png)

La señal entra por la entrada inversora a través de $R_1$, la salida vuelve a esa misma entrada por $R_f$ y la entrada no inversora va a tierra (figura 5.10).
El razonamiento con las dos reglas es breve:

1. la entrada $+$ está a tierra, así que la entrada $-$ también está a 0 V (tierra virtual);
2. por $R_1$ circula entonces $i_1 = v_i/R_1$, que no depende de nada más;
3. esa corriente no puede entrar al amplificador, así que circula completa por $R_f$, y la salida queda a $R_f i_1$ voltios **por debajo** de la tierra virtual.

En ecuaciones, la LCK en el nodo 1 es

$$
i_1 = i_2
\quad\Rightarrow\quad
\frac{v_i - v_1}{R_1} = \frac{v_1 - v_o}{R_f}
\tag{5.8}
$$

y con $v_1 = 0$:

$$
v_o = -\frac{R_f}{R_1}\,v_i
\tag{5.9}
$$

La ganancia de lazo cerrado es $A_v = v_o/v_i = -R_f/R_1$.
No hay que confundirla con la ganancia de lazo abierto $A$ del componente: $A_v$ la fijan dos resistores externos, $A$ el fabricante.

### Propiedades

- **Invierte el signo** y puede amplificar ($R_f > R_1$) o atenuar ($R_f < R_1$): $|A_v|$ puede ser cualquier número positivo.
- **Resistencia de entrada $R_1$.** La fuente ve $R_1$ conectado a una tierra virtual, así que le entrega $v_i/R_1$. Si la fuente tiene resistencia interna, ésta queda en serie con $R_1$ y modifica la ganancia; ese efecto de carga es la principal limitación del inversor.
- **Resistencia de salida nula** (ideal): la tensión de salida no depende de la carga que se conecte, mientras el amplificador pueda entregar la corriente.

Visto desde afuera, el inversor equivale a un resistor $R_1$ en la entrada y a una fuente de tensión controlada de valor $-(R_f/R_1)v_i$ en la salida (figura 5.11 del libro).

!!! warning "Errata del libro"
    Figura 5.11, p. 182, dice «ñ» en el signo superior de la fuente controlada; debe decir $-$, porque con el $-$ arriba y el $+$ abajo la fuente de valor $(R_f/R_1)v_i$ deja la salida en $-(R_f/R_1)v_i$.

### Ejemplo 5.3 del libro: un inversor de ganancia −2.5

En el ejemplo 5.3 (p. 182), un inversor con 10 kΩ de entrada y 25 kΩ de retroalimentación recibe $v_i = 0.5\,\text{V}$; se piden la salida y la corriente del resistor de 10 kΩ.

![Ejemplo 5.3: la fuente vi, con el + arriba, alimenta por 10 kΩ la entrada inversora; 25 kΩ une esa entrada con la salida vo; la entrada no inversora va a tierra.](img/cap05/fig-5-12.png)

*Planteo.*
La entrada no inversora está a tierra, así que la inversora es una tierra virtual: $v_1 = 0$.
Con esa tensión conocida, la corriente del resistor de 10 kΩ depende sólo de la fuente, y la LCK en la entrada inversora la lleva completa al resistor de 25 kΩ.
El libro aplica (5.9) y calcula después la corriente; aquí se sigue el camino de la corriente, que da las dos respuestas en el orden en que se producen en el circuito.

*Ecuaciones.*
Corriente del resistor de entrada, de la fuente hacia la tierra virtual:

$$
i = \frac{v_i - 0}{R_1}
$$

La misma corriente atraviesa $R_f$, de la tierra virtual hacia la salida:

$$
i = \frac{0 - v_o}{R_f}
\quad\Rightarrow\quad
v_o = -R_f\,i
$$

*Solución.*

$$
i = \frac{0.5\,\text{V}}{10\,\text{k}\Omega} = 50\,\mu\text{A},
\qquad
v_o = -25\,\text{k}\Omega \cdot 50\,\mu\text{A} = -1.25\,\text{V}
$$

La ganancia es $v_o/v_i = -1.25/0.5 = -2.5 = -R_f/R_1$, la de (5.9).

*Verificación.*
Balance de potencia.
La fuente entrega $0.5\,\text{V} \cdot 50\,\mu\text{A} = 25\,\mu\text{W}$, que disipa el resistor de 10 kΩ ($50\,\mu\text{A}$ con 0.5 V entre sus terminales).
El resistor de 25 kΩ tiene $0 - (-1.25) = 1.25\,\text{V}$ y disipa $1.25\,\text{V} \cdot 50\,\mu\text{A} = 62.5\,\mu\text{W}$.
Esa potencia la entrega el amplificador: los 50 µA entran por su terminal de salida, que está a $-1.25\,\text{V}$, de modo que la corriente que sale de él es $-50\,\mu\text{A}$ y la potencia entregada, $(-1.25\,\text{V})(-50\,\mu\text{A}) = 62.5\,\mu\text{W}$.
En total se entregan $25 + 62.5 = 87.5\,\mu\text{W}$ y se disipan $25 + 62.5 = 87.5\,\mu\text{W}$.
La fuente de señal aporta menos de un tercio de la potencia: el resto proviene de la alimentación del amplificador.

??? example "Código del ejemplo 5.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_3.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_3.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_3.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 5.3, p. 182, dice «Si $v_i - 0.5\,\text{V}$»; debe decir $v_i = 0.5\,\text{V}$, porque es el dato que usa la solución.

#### Problema de práctica 5.3: un inversor de ganancia −3

Se pide la salida del circuito de la figura 5.13, un inversor con 5 kΩ de entrada y 15 kΩ de retroalimentación alimentado con 40 mV, y la corriente del resistor de retroalimentación (p. 182).
Respuesta del libro: $v_o = -120\,\text{mV}$ y 8 µA.

![Circuito del problema de práctica 5.3: la fuente de 40 mV, con el + arriba, alimenta por 5 kΩ la entrada inversora; 15 kΩ une esa entrada con la salida vo; la entrada no inversora va a tierra.](img/cap05/fig-5-13.png)

*Planteo.*
Es la misma forma del ejemplo 5.3: la entrada inversora es una tierra virtual, la corriente del resistor de 5 kΩ la fija la fuente y sigue completa por el de 15 kΩ.

*Ecuaciones.*

$$
i = \frac{40\,\text{mV} - 0}{5\,\text{k}\Omega},
\qquad
v_o = 0 - 15\,\text{k}\Omega \cdot i
$$

*Solución.*

$$
i = 8\,\mu\text{A},
\qquad
v_o = -15\,\text{k}\Omega \cdot 8\,\mu\text{A} = -120\,\text{mV}
$$

*Verificación.*
Con (5.9), $v_o = -(15/5) \cdot 40\,\text{mV} = -120\,\text{mV}$.
Balance de potencia: la fuente entrega $40\,\text{mV} \cdot 8\,\mu\text{A} = 0.32\,\mu\text{W}$ y el amplificador $(-0.12\,\text{V})(-8\,\mu\text{A}) = 0.96\,\mu\text{W}$; los resistores disipan $(8\,\mu\text{A})^2 \cdot 5\,\text{k}\Omega = 0.32\,\mu\text{W}$ y $(8\,\mu\text{A})^2 \cdot 15\,\text{k}\Omega = 0.96\,\mu\text{W}$.

??? example "Código del problema de práctica 5.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_3.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_3.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_3.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_3.m"
        ```

### Convertidor de corriente a tensión

Si en lugar de una fuente de tensión con $R_1$ se conecta una fuente de corriente $i_s$ directamente a la entrada inversora, la LCK en ese nodo (tierra virtual, sin corriente hacia el amplificador) obliga a que toda esa corriente atraviese $R_f$:

$$
i_s = \frac{0 - v_o}{R_f}
\quad\Rightarrow\quad
v_o = -R_f\, i_s
$$

Es el **amplificador de transresistencia** del problema de práctica 5.4 del libro: la «ganancia» $v_o/i_s = -R_f$ se mide en ohms.
Su ventaja es que la fuente de corriente queda cargada por una tierra virtual: la tensión en sus terminales es cero, así que no hay error por la resistencia en paralelo de la fuente.
Es el circuito que se usa para leer fotodiodos y, con resistores menores, sensores con salida en corriente.
El inciso b) de ese problema, desarrollado después del ejemplo 5.4, reemplaza $R_f$ por una red en T de tres resistores, con la que se obtiene una transresistencia grande sin resistores de valor alto.

### La entrada no inversora no siempre está a tierra

Si la entrada $+$ está a una tensión $v_b$ en lugar de a tierra, la entrada $-$ también queda a $v_b$ (regla 2) y deja de ser una tierra virtual.
La LCK en el nodo 1 es la misma (5.8), ahora con $v_1 = v_b$:

$$
\frac{v_i - v_b}{R_1} = \frac{v_b - v_o}{R_f}
$$

Se despeja $v_o$ multiplicando por $R_f$:

$$
v_o = v_b - \frac{R_f}{R_1}\,(v_i - v_b)
$$

y se agrupan los términos con $v_b$:

$$
v_o = \left(1 + \frac{R_f}{R_1}\right) v_b - \frac{R_f}{R_1}\,v_i
$$

La primera forma se lee en el circuito: la salida está por debajo de la entrada inversora ($v_b$) en la caída de $R_f$, que es $R_f$ por la corriente $(v_i - v_b)/R_1$.
La segunda muestra una superposición: $v_i$ se amplifica con la ganancia del inversor y $v_b$ con la del no inversor de la sección siguiente.
Es un resultado que conviene tener presente: contiene al inversor ($v_b = 0$), al no inversor ($v_i = 0$, es decir, $R_1$ a tierra) y, con un divisor delante de la entrada $+$, al amplificador de diferencia de la sección 5.7.
Un error típico es aplicar (5.9) a un circuito con esta forma: (5.9) supone $v_1 = 0$ y sólo vale con la entrada no inversora a tierra.

### Ejemplo 5.4 del libro: la entrada no inversora a 2 V

En el ejemplo 5.4 (p. 183), una fuente de 6 V llega por 20 kΩ a la entrada inversora, que tiene 40 kΩ de retroalimentación, y la entrada no inversora está a 2 V; se pide $v_o$.

![Ejemplo 5.4: la fuente de 6 V, con el + arriba, alimenta por 20 kΩ la entrada inversora (nodo a); 40 kΩ une el nodo a con la salida vo; la entrada no inversora (nodo b) está a 2 V por una fuente con el + arriba, referida a tierra.](img/cap05/fig-5-14.png)

*Planteo.*
Nodos: $a$ (entrada inversora), $b$ (entrada no inversora) y la salida.
La fuente de 2 V fija $v_b$ y la regla 2 fija $v_a = v_b$; la única incógnita es $v_o$, y la ecuación es la LCK en el nodo $a$.

*Ecuaciones.*

$$
v_a = v_b = 2\,\text{V},
\qquad
\frac{6 - v_a}{20\,\text{k}\Omega} = \frac{v_a - v_o}{40\,\text{k}\Omega}
$$

*Solución.*
La corriente del resistor de 20 kΩ es $(6 - 2)/20\,\text{k}\Omega = 0.2\,\text{mA}$, de la fuente hacia el nodo $a$.
Esa corriente sigue por el resistor de 40 kΩ y produce en él una caída de $0.2\,\text{mA} \cdot 40\,\text{k}\Omega = 8\,\text{V}$, con el extremo del nodo $a$ a mayor potencial:

$$
v_o = v_a - 8 = 2 - 8 = -6\,\text{V}
$$

Si la entrada no inversora estuviera a tierra, la salida sería $-(40/20) \cdot 6 = -12\,\text{V}$, el valor de (5.9): los 2 V de la entrada $+$ suben la salida 6 V.

*Verificación.*
Con la fórmula general, $v_o = (1 + 40/20) \cdot 2 - (40/20) \cdot 6 = 6 - 12 = -6\,\text{V}$: el aporte de la fuente de 2 V es $+6\,\text{V}$ y el de la de 6 V, $-12\,\text{V}$.
Balance de potencia: la fuente de 6 V entrega $6\,\text{V} \cdot 0.2\,\text{mA} = 1.2\,\text{mW}$; la de 2 V no entrega nada, porque por la entrada no inversora no circula corriente.
El amplificador recibe 0.2 mA por su salida, que está a $-6\,\text{V}$, y entrega $(-6\,\text{V})(-0.2\,\text{mA}) = 1.2\,\text{mW}$.
Los resistores disipan $0.2^2 \cdot 20 = 0.8\,\text{mW}$ y $0.2^2 \cdot 40 = 1.6\,\text{mW}$: en total 2.4 mW, igual a lo entregado.

??? example "Código del ejemplo 5.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_4.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_4.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_4.m"
        ```

#### Problema de práctica 5.4: dos convertidores de corriente a tensión

Se pide demostrar que el convertidor de la figura 5.15a) tiene $v_o/i_s = -R$ y que el de la figura 5.15b) tiene $v_o/i_s = -R_1\,(1 + R_3/R_1 + R_3/R_2)$ (p. 183).
Respuesta del libro: comprobación.

![Circuitos del problema de práctica 5.4: a) la fuente de corriente is, con la flecha hacia arriba, inyecta en la entrada inversora; R une esa entrada con la salida vo; la entrada no inversora y el otro terminal de la fuente van a tierra. b) La misma fuente inyecta en la entrada inversora; R1 va de esa entrada a un nodo intermedio, del que salen R2 hacia tierra y R3 hacia la salida vo.](img/cap05/fig-5-15.png)

*Planteo.*
En los dos circuitos la entrada no inversora está a tierra: la inversora es una tierra virtual y no toma corriente, así que toda $i_s$ recorre el resistor que sale de ella, $R$ en a) y $R_1$ en b).
En b) hay un nodo más, el nodo $x$ donde se unen $R_1$, $R_2$ y $R_3$: su tensión resulta de la caída en $R_1$, y la salida, de la LCK en ese nodo.

*Ecuaciones.*
Circuito a):

$$
i_s = \frac{0 - v_o}{R}
$$

Circuito b): la caída en $R_1$ y la LCK en $x$, donde entra $i_s$ por $R_1$ y sale por $R_2$ hacia tierra y por $R_3$ hacia la salida:

$$
v_x = 0 - R_1\,i_s,
\qquad
i_s = \frac{v_x}{R_2} + \frac{v_x - v_o}{R_3}
$$

*Solución.*
En a), $v_o = -R\,i_s$, es decir, $v_o/i_s = -R$.
En b) se despeja $v_o$ de la LCK y se reemplaza $v_x$:

$$
v_o = v_x\left(1 + \frac{R_3}{R_2}\right) - R_3\,i_s = -i_s\left(R_1 + R_3 + \frac{R_1 R_3}{R_2}\right)
\quad\Rightarrow\quad
\frac{v_o}{i_s} = -R_1\left(1 + \frac{R_3}{R_1} + \frac{R_3}{R_2}\right)
$$

La red en T da una transresistencia grande con resistores moderados: con $R_1 = R_3 = 10\,\text{k}\Omega$ y $R_2 = 1\,\text{k}\Omega$ (datos supuestos) resulta $-10\,\text{k}\Omega \cdot (1 + 1 + 10) = -120\,\text{k}\Omega$, la que en a) requiere un resistor de 120 kΩ.

*Verificación.*
Caso límite: con $R_2 \to \infty$ el nodo $x$ no tiene salida a tierra, $R_1$ y $R_3$ quedan en serie y la fórmula da $-(R_1 + R_3)$, la de a) con $R = R_1 + R_3$.
Con $i_s = 10\,\mu\text{A}$ (datos supuestos), el análisis nodal de los dos circuitos completos da $v_o = -1.2\,\text{V}$ en ambos; en b), $v_x = -0.1\,\text{V}$.
La LCK en $x$ se comprueba con esos valores: por $R_2$ suben $0.1\,\text{V}/1\,\text{k}\Omega = 100\,\mu\text{A}$ desde tierra, por $R_1$ llegan los $10\,\mu\text{A}$ de la fuente, y por $R_3$ salen hacia la salida $(-0.1 + 1.2)/10\,\text{k}\Omega = 110\,\mu\text{A}$, la suma de las dos.

??? example "Código del problema de práctica 5.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_4.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_4.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_4.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_4.m"
        ```

*Libro: sección 5.4, ecuaciones (5.8)–(5.9), figuras 5.10–5.15, ejemplos 5.3–5.4, pp. 181–183.*

## 5.5 Amplificador no inversor

### El circuito y su ganancia

![Amplificador no inversor: la fuente vi va a la entrada no inversora (v2); la entrada inversora (v1) está unida a tierra por R1 y a la salida vo por Rf; corrientes i1 por R1 e i2 por Rf.](img/cap05/fig-5-16.png)

En este circuito la señal va directamente a la entrada $+$, y la entrada $-$ recibe una fracción de la salida a través del divisor $R_f$–$R_1$ (figura 5.16).
El razonamiento:

1. la entrada $-$ sigue a la $+$, así que está a $v_i$;
2. como no entra corriente al amplificador, $R_f$ y $R_1$ están en serie y la entrada $-$ es la toma de un divisor: $v_i = \dfrac{R_1}{R_1 + R_f}\,v_o$;
3. despejando, la salida es la entrada dividida por la fracción del divisor.

La LCK en la entrada inversora es

$$
i_1 = i_2
\quad\Rightarrow\quad
\frac{0 - v_1}{R_1} = \frac{v_1 - v_o}{R_f}
\tag{5.10}
$$

y con $v_1 = v_i$:

$$
v_o = \left(1 + \frac{R_f}{R_1}\right) v_i
\tag{5.11}
$$

La ganancia es $A_v = 1 + R_f/R_1 = 1/\beta$, positiva y nunca menor que 1.

!!! warning "Errata del libro"
    P. 184, después de (5.11), dice $A_v = v_o/v_i = 1 = R_f/R_1$; debe decir $A_v = 1 + R_f/R_1$, porque es lo que da (5.11) al dividir por $v_i$, y el «$= 1 =$» es un signo $+$ mal impreso.

Comparado con el inversor:

| | Inversor | No inversor |
|:--|:--|:--|
| Ganancia | $-R_f/R_1$ | $1 + R_f/R_1$ |
| Rango de la ganancia | cualquier valor negativo | $\ge 1$ |
| Resistencia de entrada (ideal) | $R_1$ | infinita |
| Tensión en las entradas del amplificador | 0 (tierra virtual) | $v_i$ (sigue a la señal) |

La resistencia de entrada infinita es la ventaja principal: la fuente no entrega corriente y su resistencia interna no altera la ganancia.
La contrapartida es que las dos entradas del amplificador suben y bajan con la señal; un amplificador real sólo admite eso dentro de un rango de **tensión de modo común** que da el fabricante, algo que el modelo ideal no muestra.

### No inversor con ganancia finita

La deducción de la sección 5.2 se repite aquí con menos pasos (desarrollo propio), otra vez con $R_i = \infty$, $R_o = 0$ y $A$ finita.
Como no entra corriente al amplificador, la entrada inversora es la toma del divisor $R_f$–$R_1$ y recibe $v_1 = \beta\,v_o$, con $\beta = R_1/(R_1 + R_f)$.
La tensión diferencial es $v_d = v_i - \beta\,v_o$, y la salida, $A$ veces esa tensión:

$$
v_o = A\,(v_i - \beta\,v_o)
\quad\Rightarrow\quad
v_o\,(1 + A\beta) = A\,v_i
$$

$$
\frac{v_o}{v_i} = \frac{A}{1 + A\beta} = \frac{1}{\beta}\;\frac{1}{1 + \dfrac{1}{A\beta}}
$$

La estructura es la misma que en el inversor: la ganancia ideal, $1/\beta = 1 + R_f/R_1$, por el factor de corrección $1/(1 + 1/(A\beta))$.
Con $A \to \infty$ se recupera (5.11).
Para el no inversor del ejemplo 5.2 ($\beta = 1/9$, $A = 2 \times 10^5$) resulta $9/(1 + 9/(2 \times 10^5)) = 8.99960$, y para el seguidor de la subsección siguiente ($\beta = 1$), $A/(1 + A) = 0.999995$.
La ecuación $v_o = A(v_i - \beta v_o)$ describe además el mecanismo de la retroalimentación: el amplificador compara la entrada con una fracción de su propia salida y amplifica la diferencia.

### El seguidor de tensión

![Seguidor de tensión: la fuente vi va a la entrada no inversora y la salida está unida directamente a la entrada inversora; vo = vi.](img/cap05/fig-5-17.png)

Con $R_f = 0$ (cortocircuito), con $R_1 = \infty$ (abierto) o con las dos cosas, la ganancia del no inversor vale 1 y la salida reproduce la entrada (figura 5.17):

$$
v_o = v_i
\tag{5.12}
$$

Un amplificador de ganancia 1 tiene utilidad: su entrada no toma corriente y su salida puede entregar la que sea necesaria.
Sirve como **amplificador de etapa intermedia** (en inglés, *buffer*; también se lo llama separador) entre una etapa que no tolera carga y otra que sí carga.
Un ejemplo de potencia: la tensión de un divisor resistivo de alta impedancia que reduce la tensión de una barra de cd cambia si se le conecta cualquier carga; con un seguidor intercalado, la medición no la perturba.

Con números (datos supuestos): una barra de 125 V de cd se reduce con un divisor de 240 kΩ y 10 kΩ, que sin carga entrega $125 \cdot 10/250 = 5\,\text{V}$.
Si a la toma se conecta directamente un circuito de medición de 10 kΩ, éste queda en paralelo con el resistor inferior ($10 \parallel 10 = 5\,\text{k}\Omega$) y la tensión cae a $125 \cdot 5/245 = 2.55\,\text{V}$, un 49 % menos.
Con un seguidor entre la toma y el circuito de medición, la toma no entrega corriente y conserva sus 5 V; la salida del seguidor reproduce esos 5 V y entrega los $5\,\text{V}/10\,\text{k}\Omega = 0.5\,\text{mA}$ que toma la carga, provenientes de la alimentación del amplificador y no del divisor.
Es lo que el libro llama eliminar la carga entre etapas (figura 5.18).

### Ejemplo 5.5 del libro: una fuente en cada entrada

En el ejemplo 5.5 (pp. 184–185), una fuente de 6 V llega a la entrada $-$ a través de 4 kΩ, una de 4 V está conectada a la entrada $+$ y la retroalimentación es de 10 kΩ; se pide $v_o$.
El libro lo resuelve de dos maneras, por superposición y por análisis nodal; aquí se siguen las dos y se agrega un balance de potencia.

![Ejemplo 5.5: la fuente de 6 V, con el + arriba, alimenta por 4 kΩ la entrada inversora (nodo a); 10 kΩ une el nodo a con la salida vo; la entrada no inversora (nodo b) está a 4 V por una fuente con el + arriba, referida a tierra.](img/cap05/fig-5-19.png)

*Planteo.*
El circuito tiene la forma de la sección 5.4 con la entrada no inversora a una tensión $v_b$: $R_1 = 4\,\text{k}\Omega$, $R_f = 10\,\text{k}\Omega$, $v_i = 6\,\text{V}$ y $v_b = 4\,\text{V}$.
Con amplificadores ideales el circuito es lineal, así que vale la superposición: la salida es la suma de lo que produce cada fuente con la otra anulada.
Una fuente de tensión anulada es un cortocircuito.

*Ecuaciones (superposición).*
Con la fuente de 4 V anulada, la entrada $+$ queda a tierra y el circuito es un inversor, al que se aplica (5.9):

$$
v_{o1} = -\frac{10}{4} \cdot 6 = -15\,\text{V}
$$

Con la fuente de 6 V anulada, el resistor de 4 kΩ queda conectado entre la entrada $-$ y tierra, y el circuito es un no inversor, al que se aplica (5.11):

$$
v_{o2} = \left(1 + \frac{10}{4}\right) \cdot 4 = 14\,\text{V}
$$

*Solución.*

$$
v_o = v_{o1} + v_{o2} = -15 + 14 = -1\,\text{V}
$$

Los dos aportes son grandes y de signo opuesto; cada uno, por separado, podría saturar un amplificador alimentado con ±12 V, pero la condición (5.4) se aplica a la salida real, que es su suma.

*Ecuaciones (LCK directa).*
Con las dos fuentes activas, $v_a = v_b = 4\,\text{V}$ y la LCK en el nodo $a$ es

$$
\frac{6 - 4}{4\,\text{k}\Omega} = \frac{4 - v_o}{10\,\text{k}\Omega}
$$

La corriente del resistor de 4 kΩ es $2\,\text{V}/4\,\text{k}\Omega = 0.5\,\text{mA}$; al seguir por el de 10 kΩ produce una caída de 5 V, y $v_o = 4 - 5 = -1\,\text{V}$, el mismo resultado.

*Verificación.*
La fórmula general de la sección 5.4 da $(1 + 2.5) \cdot 4 - 2.5 \cdot 6 = 14 - 15 = -1\,\text{V}$.
Balance de potencia: la fuente de 6 V entrega $6\,\text{V} \cdot 0.5\,\text{mA} = 3\,\text{mW}$ y la de 4 V no entrega nada (por la entrada $+$ no circula corriente).
El amplificador recibe 0.5 mA por su salida, que está a $-1\,\text{V}$, y entrega $(-1\,\text{V})(-0.5\,\text{mA}) = 0.5\,\text{mW}$.
Los resistores disipan $0.5^2 \cdot 4 = 1\,\text{mW}$ y $0.5^2 \cdot 10 = 2.5\,\text{mW}$: 3.5 mW, igual a lo entregado.

??? example "Código del ejemplo 5.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_5.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_5.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_5.m"
        ```

!!! warning "Errata del libro"
    Pie de la figura 5.19, p. 185, dice «Para el ejemplo 5.9»; debe decir «Para el ejemplo 5.5», porque es el circuito que resuelve ese ejemplo, y el del ejemplo 5.9 es la figura 5.29.

#### Problema de práctica 5.5: un no inversor alimentado por un divisor

Se pide $v_o$ en el circuito de la figura 5.20 (p. 185): una fuente de 3 V con un divisor de 4 kΩ y 8 kΩ alimenta la entrada no inversora de un amplificador que tiene 5 kΩ de la salida a la entrada inversora y 2 kΩ de ésta a tierra.
Respuesta del libro: 7 V.

![Circuito del problema de práctica 5.5: la fuente de 3 V, con el + arriba, alimenta por 4 kΩ la entrada no inversora, que va a tierra por 8 kΩ; la entrada inversora va a tierra por 2 kΩ y a la salida vo por 5 kΩ.](img/cap05/fig-5-20.png)

*Planteo.*
La entrada no inversora no toma corriente, así que los resistores de 4 kΩ y 8 kΩ están en serie y forman un divisor que fija su tensión $v_b$.
El resto es un no inversor, al que se aplica (5.11) con $v_i = v_b$.

*Ecuaciones.*

$$
v_b = \frac{8}{4 + 8} \cdot 3\,\text{V},
\qquad
v_o = \left(1 + \frac{5}{2}\right) v_b
$$

*Solución.*
$v_b = 2\,\text{V}$ y $v_o = 3.5 \cdot 2 = 7\,\text{V}$.

*Verificación.*
LCK en la entrada inversora, que está a $v_a = v_b = 2\,\text{V}$: por el resistor de 5 kΩ llegan desde la salida $(7 - 2)/5\,\text{k}\Omega = 1\,\text{mA}$ y por el de 2 kΩ bajan a tierra $2/2\,\text{k}\Omega = 1\,\text{mA}$.
Balance de potencia del lado de la fuente: entrega $3\,\text{V} \cdot 0.25\,\text{mA} = 0.75\,\text{mW}$, que disipan los resistores de 4 kΩ (0.25 mW) y de 8 kΩ (0.5 mW).
Del lado de la salida, el amplificador entrega $7\,\text{V} \cdot 1\,\text{mA} = 7\,\text{mW}$, que disipan los resistores de 5 kΩ (5 mW) y de 2 kΩ (2 mW).

??? example "Código del problema de práctica 5.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_5.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_5.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_5.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_5.m"
        ```

### Ejemplo propio 5.2: no inversor real con carga

Un no inversor con $R_1 = 10\,\text{k}\Omega$ (de la entrada $-$ a tierra) y $R_f = 90\,\text{k}\Omega$ (de la salida a la entrada $-$) recibe $v_i = 0.5\,\text{V}$ y alimenta una carga $R_L = 2\,\text{k}\Omega$.
Se pide la salida con el modelo ideal y con el del 741 ($A = 2 \times 10^5$, $R_i = 2\,\text{M}\Omega$, $R_o = 50\,\Omega$), la resistencia de entrada y de salida que resultan, y cuánto cambia la ganancia si $A$ cae a la mitad.

![Esquema propio del ejemplo: la fuente vi = 0.5 V, con el + arriba, va de tierra a la entrada no inversora; la entrada inversora (nodo vn) está unida a tierra por R1 = 10 kΩ y a la salida vo por Rf = 90 kΩ; la carga RL = 2 kΩ va de vo a tierra. Al pie, el modelo del 741: A = 2 × 10^5, Ri = 2 MΩ, Ro = 50 Ω.](img/cap05/esquema-no-inversor-carga.png)

*Planteo.*
El circuito se resuelve dos veces: con el modelo ideal, que da la referencia, y con el modelo de la figura 5.4, que agrega $R_i$ entre las entradas y la fuente $A\,v_d$ detrás de $R_o$.
Las resistencias de entrada y de salida se obtienen de las mismas soluciones: la primera, de la corriente que toma la entrada; la segunda, de cuánto cambia la salida al quitar la carga.

*Ideal.*
$A_v = 1 + 90/10 = 10$, así que $v_o = 5\,\text{V}$.
La carga toma $5/2\,\text{k}\Omega = 2.5\,\text{mA}$ y el divisor $5/100\,\text{k}\Omega = 0.05\,\text{mA}$: la salida entrega $2.55\,\text{mA}$.

*Modelo de ganancia finita.*
Incógnitas: la tensión $v_n$ de la entrada inversora y $v_o$.
La entrada $+$ está a $v_i$ (la fuente es ideal), $v_d = v_i - v_n$ y $R_i$ une las dos entradas.
LCK con corrientes que salen de cada nodo:

$$
\frac{v_n}{R_1} + \frac{v_n - v_o}{R_f} + \frac{v_n - v_i}{R_i} = 0,
\qquad
\frac{v_o - v_n}{R_f} + \frac{v_o}{R_L} + \frac{v_o - A(v_i - v_n)}{R_o} = 0
$$

Resolviendo el sistema de 2 × 2:

$$
v_o = 4.999742\,\text{V},
\qquad
v_d = v_i - v_n = 25.6\,\mu\text{V},
\qquad
\frac{v_o}{v_i} = 9.999485
$$

El error de ganancia es de $-51$ partes por millón, y coincide con la fórmula de la sección 5.2: $\beta = 0.1$, $A\beta = 20\,000$ y $10/(1 + 1/20\,000) = 9.99950$.
La carga de 2 kΩ apenas influye, porque la salida está retroalimentada.

*Resistencias que ve el resto del circuito.*

- Por la entrada circula $v_d/R_i = 25.6\,\mu\text{V}/2\,\text{M}\Omega = 12.8\,\text{pA}$; la fuente ve entonces una resistencia de entrada $v_i/(12.8\,\text{pA}) \approx 39\,\text{G}\Omega$, unas $A\beta$ veces más que $R_i$.
- Repitiendo el cálculo sin carga, la salida sube a $4.999749\,\text{V}$. La diferencia, $6.3\,\mu\text{V}$ para $2.5\,\text{mA}$, equivale a una resistencia de salida de $2.5\,\text{m}\Omega$, unas $A\beta$ veces menos que $R_o$: $50/(1 + 20\,000) = 2.5\,\text{m}\Omega$.

*Sensibilidad a $A$.*
Con $A = 10^5$ la ganancia baja a 9.998970: un cambio de 50 % en el componente produce uno de 0.005 % en el circuito.
Sólo con $A = 10^3$ el defecto es apreciable: la ganancia es 9.898.

*Verificación.*
Las corrientes cumplen la LCK en la salida: la carga toma $4.99974/2000 = 2.49987\,\text{mA}$ y el divisor $(4.99974 - 0.49997)/90\,\text{k}\Omega = 0.04999\,\text{mA}$, en total $2.54987\,\text{mA}$, que es lo que sale de $R_o$.
El resultado se obtuvo también con un programa de análisis nodal modificado independiente del planteo a mano, y la simulación en ngspice con el subcircuito de la sección 5.9 da las mismas cifras (código de este ejemplo).

??? example "Código del ejemplo propio 5.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/propio_5_2.cir"
        ```

    === "Python"

        ```python title="propio_5_2.py"
        --8<-- "src/course/apuntes/cap05/propio_5_2.py"
        ```

    === "Octave"

        ```matlab title="propio_5_2.m"
        --8<-- "src/course/apuntes/cap05/propio_5_2.m"
        ```


*Libro: sección 5.5, ecuaciones (5.10)–(5.12), figuras 5.16–5.20, ejemplo 5.5, pp. 183–185.*

## 5.6 Amplificador sumador

### Varias corrientes hacia una tierra virtual

![Amplificador sumador: tres entradas v1, v2 y v3 llegan por R1, R2 y R3 al nodo a, la entrada inversora; Rf une el nodo a con la salida vo; la entrada no inversora va a tierra; las corrientes i1, i2 e i3 se suman en i, que sigue por Rf.](img/cap05/fig-5-21.png)

El sumador es un inversor con varias resistencias de entrada que llegan al mismo nodo (figura 5.21).
Como ese nodo es una tierra virtual, cada entrada inyecta una corriente que depende sólo de su propia tensión, $v_k/R_k$; las corrientes se suman en el nodo y, como no pueden entrar al amplificador, pasan todas por $R_f$.
La LCK en el nodo $a$ es

$$
i = i_1 + i_2 + i_3
\tag{5.13}
$$

con

$$
i_1 = \frac{v_1 - v_a}{R_1}, \qquad
i_2 = \frac{v_2 - v_a}{R_2}, \qquad
i_3 = \frac{v_3 - v_a}{R_3}, \qquad
i = \frac{v_a - v_o}{R_f}
\tag{5.14}
$$

Las tres primeras son las corrientes de las entradas hacia el nodo $a$ y la cuarta, la del resistor de retroalimentación, del nodo $a$ hacia la salida.
Con $v_a = 0$ (la entrada no inversora está a tierra), al sustituir (5.14) en (5.13) queda

$$
-\frac{v_o}{R_f} = \frac{v_1}{R_1} + \frac{v_2}{R_2} + \frac{v_3}{R_3}
$$

y, multiplicando por $-R_f$,

$$
v_o = -\left(\frac{R_f}{R_1}\,v_1 + \frac{R_f}{R_2}\,v_2 + \frac{R_f}{R_3}\,v_3\right)
\tag{5.15}
$$

Una suma ponderada, con signo cambiado, de cualquier número de entradas.

!!! warning "Errata del libro"
    P. 186, entre (5.14) y (5.15), dice «Nótese que $v_o = 0$»; debe decir $v_a = 0$, porque la que vale cero es la tensión de la tierra virtual, no la salida.

Lo que hace útil al sumador es que **las entradas no se afectan entre sí**.
Si las tres señales se unieran directamente con resistores en un nodo común (sin amplificador), la tensión de ese nodo dependería de todas ellas y cada fuente cargaría a las demás.
Con la tierra virtual, cada fuente ve sólo su $R_k$ hacia 0 V.

La diferencia se aprecia con los valores del ejemplo 5.6, que se desarrolla más abajo: 2 V por 5 kΩ y 1 V por 2.5 kΩ.
Sin amplificador, con los dos resistores unidos en un nodo que va a tierra por 10 kΩ, la LCK de ese nodo da (cálculo propio)

$$
v = \frac{2/5 + 1/2.5}{1/5 + 1/2.5 + 1/10} = \frac{0.8}{0.7} = 1.143\,\text{V}
$$

La fuente de 2 V entrega $(2 - 1.143)/5\,\text{k}\Omega = 0.171\,\text{mA}$ y la de 1 V, que queda por debajo de la tensión del nodo, recibe 0.057 mA.
Si la segunda fuente baja a cero, el nodo pasa a 0.571 V y la corriente de la primera sube a 0.286 mA, aunque su tensión no cambió.
Con el sumador, la primera fuente entrega $2\,\text{V}/5\,\text{k}\Omega = 0.4\,\text{mA}$ cualquiera sea el valor de la segunda.

Casos particulares:

- todos los $R_k$ iguales a $R_f$: $v_o = -(v_1 + v_2 + v_3)$;
- $n$ entradas con $R_k = R$ y $R_f = R/n$: el **promediador**, $v_o = -(v_1 + \dots + v_n)/n$;
- pesos en potencias de 2: el convertidor digital-analógico de la sección 5.10.

### Ejemplo 5.6 del libro: sumador de dos entradas con carga

En el ejemplo 5.6 (p. 186), dos fuentes, de 2 V por 5 kΩ y de 1 V por 2.5 kΩ, llegan a la entrada inversora de un amplificador con $R_f = 10\,\text{k}\Omega$ y una carga de 2 kΩ en la salida; se piden $v_o$ e $i_o$, la corriente que sale del amplificador.

![Ejemplo 5.6: una fuente de 2 V por 5 kΩ y una de 1 V por 2.5 kΩ, ambas con el + arriba y referidas a tierra, llegan a la entrada inversora (nodo a); 10 kΩ une el nodo a con la salida; la entrada no inversora (nodo b) va a tierra; la carga de 2 kΩ va de la salida a tierra, con vo positiva arriba, y la corriente io sale del amplificador.](img/cap05/fig-5-22.png)

*Planteo.*
La entrada no inversora (nodo $b$) está a tierra, así que el nodo $a$ es una tierra virtual: $v_a = v_b = 0$.
La LCK en el nodo $a$ da $v_o$; la LCK en el nodo de salida, que no se usa para hallar tensiones, da después $i_o$.
El libro aplica directamente (5.15); aquí se calculan primero las corrientes, que hacen falta para la verificación.

*Ecuaciones.*
Corrientes de las dos entradas hacia el nodo $a$ y corriente del resistor de retroalimentación, del nodo $a$ hacia la salida:

$$
i_1 = \frac{2 - 0}{5\,\text{k}\Omega},
\qquad
i_2 = \frac{1 - 0}{2.5\,\text{k}\Omega},
\qquad
i_1 + i_2 = \frac{0 - v_o}{10\,\text{k}\Omega}
$$

En el nodo de salida, $i_o$ se reparte entre el resistor de retroalimentación (hacia el nodo $a$) y la carga (hacia tierra):

$$
i_o = \frac{v_o - 0}{10\,\text{k}\Omega} + \frac{v_o - 0}{2\,\text{k}\Omega}
$$

*Solución.*

$$
i_1 = 0.4\,\text{mA},
\qquad
i_2 = 0.4\,\text{mA},
\qquad
v_o = -10\,\text{k}\Omega \cdot 0.8\,\text{mA} = -8\,\text{V}
$$

Es lo que da (5.15) con los pesos $10/5 = 2$ y $10/2.5 = 4$: $v_o = -(2 \cdot 2 + 4 \cdot 1) = -8\,\text{V}$.
Las dos entradas aportan lo mismo, 4 V cada una, aunque una fuente es el doble de la otra: el peso lo fija el resistor de entrada.

$$
i_o = \frac{-8}{10} + \frac{-8}{2} = -0.8 - 4 = -4.8\,\text{mA}
$$

El signo negativo indica que 4.8 mA **entran** al amplificador por la salida: 0.8 mA llegan por $R_f$ (son $i_1 + i_2$) y 4 mA suben desde tierra por la carga, cuyo otro extremo está a $-8\,\text{V}$.

*Verificación.*
Balance de potencia.
Las fuentes entregan $2\,\text{V} \cdot 0.4\,\text{mA} + 1\,\text{V} \cdot 0.4\,\text{mA} = 1.2\,\text{mW}$ y el amplificador, $(-8\,\text{V})(-4.8\,\text{mA}) = 38.4\,\text{mW}$: en total 39.6 mW.
Los resistores disipan $0.4^2 \cdot 5 = 0.8\,\text{mW}$, $0.4^2 \cdot 2.5 = 0.4\,\text{mW}$, $0.8^2 \cdot 10 = 6.4\,\text{mW}$ y $8^2/2 = 32\,\text{mW}$, que suman 39.6 mW.
El análisis nodal del circuito completo da $v_a = 0$, $v_o = -8\,\text{V}$ e $i_o = -4.8\,\text{mA}$.

??? example "Código del ejemplo 5.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_6.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_6.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_6.m"
        ```

#### Problema de práctica 5.6: sumador de tres entradas con carga

Se piden $v_o$ e $i_o$ en el circuito de la figura 5.23 (p. 187): fuentes de 1.5 V por 20 kΩ, de 2 V por 10 kΩ y de 1.2 V por 6 kΩ llegan a la entrada inversora de un amplificador con 8 kΩ de retroalimentación y una carga de 4 kΩ.
Respuesta del libro: $v_o = -3.8\,\text{V}$ e $i_o = -1.425\,\text{mA}$.

![Circuito del problema de práctica 5.6: tres fuentes con el + arriba y el − a tierra, de 1.5 V, 2 V y 1.2 V, llegan por resistores de 20 kΩ, 10 kΩ y 6 kΩ a la entrada inversora; la línea que une los resistores de 20 kΩ y 6 kΩ cruza la del de 10 kΩ y se une con ella (el cruce sin salto es una unión); 8 kΩ une la entrada inversora con la salida; la entrada no inversora va a tierra; la carga de 4 kΩ va de la salida a tierra, con vo positiva arriba, y la corriente io sale del amplificador.](img/cap05/fig-5-23.png)

*Planteo.*
Es un sumador inversor como el del ejemplo 5.6: la entrada inversora es una tierra virtual, cada fuente inyecta en ella una corriente que depende sólo de su tensión y su resistor, y la suma recorre el resistor de 8 kΩ.
La LCK en el nodo de salida da después $i_o$.

*Ecuaciones.*

$$
v_o = -\left(\frac{8}{20} \cdot 1.5 + \frac{8}{10} \cdot 2 + \frac{8}{6} \cdot 1.2\right),
\qquad
i_o = \frac{v_o - 0}{8\,\text{k}\Omega} + \frac{v_o - 0}{4\,\text{k}\Omega}
$$

*Solución.*
Las tres corrientes de entrada son $1.5/20 = 0.075\,\text{mA}$, $2/10 = 0.2\,\text{mA}$ y $1.2/6 = 0.2\,\text{mA}$; suman 0.475 mA, de modo que

$$
v_o = -8\,\text{k}\Omega \cdot 0.475\,\text{mA} = -(0.6 + 1.6 + 1.6) = -3.8\,\text{V}
$$

$$
i_o = -0.475 - 0.95 = -1.425\,\text{mA}
$$

El signo indica que 1.425 mA entran al amplificador por su salida: 0.475 mA llegan por el resistor de 8 kΩ y 0.95 mA suben desde tierra por la carga.

*Verificación.*
Balance de potencia: las fuentes entregan $1.5 \cdot 0.075 + 2 \cdot 0.2 + 1.2 \cdot 0.2 = 0.7525\,\text{mW}$ y el amplificador $(-3.8\,\text{V})(-1.425\,\text{mA}) = 5.415\,\text{mW}$: 6.1675 mW.
Los resistores disipan $0.075^2 \cdot 20 = 0.1125$, $0.2^2 \cdot 10 = 0.4$, $0.2^2 \cdot 6 = 0.24$, $0.475^2 \cdot 8 = 1.805$ y $3.8^2/4 = 3.61\,\text{mW}$, que suman 6.1675 mW.

??? example "Código del problema de práctica 5.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_6.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_6.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_6.m"
        ```

!!! warning "Errata del libro"
    Recuadro del problema de práctica, p. 187, dice «Problema de práctica 5.5»; debe decir 5.6, porque así lo numera el pie de la figura 5.23.

### Ejemplo propio 5.3: tensión residual en un relé de protección

Un relé de protección de tierra necesita la **tensión residual**, la suma de las tres tensiones de fase, que es nula en un sistema equilibrado y aparece cuando hay una falla a tierra.
Las tres tensiones llegan desde los transformadores de tensión, reducidas por los transformadores de entrada del relé a señales de 2 V de pico.
Se las suma con un sumador de $R_1 = R_2 = R_3 = R_f = 10\,\text{k}\Omega$.

- a) Calcular la salida con el sistema equilibrado.
- b) Calcular la salida si una falla reduce la tensión de la fase $a$ al 30 %.
- c) Calcular la salida falsa en el caso equilibrado si $R_2$ (el de la fase $b$) vale 10.1 kΩ (1 % alto).

![Esquema propio del ejemplo: tres fuentes va, vb y vc, cada una con el + arriba y el − a tierra, llegan por R1, R2 y R3, de 10 kΩ, a un mismo punto unido a la entrada inversora (nodo a); Rf = 10 kΩ une el nodo a con la salida vo, que va al relé; la entrada no inversora va a tierra.](img/cap05/esquema-tension-residual.png)

*Planteo.*
El circuito es resistivo, no tiene memoria: la relación (5.15) vale instante por instante, aunque las tensiones sean senoidales.
Basta entonces trabajar con valores instantáneos; el capítulo 9 escribe lo mismo con fasores.
Con los pesos iguales, $v_o = -(v_a + v_b + v_c)$.

*a) Equilibrado.*
Con $v_a = 2\cos\omega t$, $v_b = 2\cos(\omega t - 120°)$ y $v_c = 2\cos(\omega t + 120°)$, en $\omega t = 0$ los valores son $2$, $-1$ y $-1\,\text{V}$, y la suma es 0.
En $\omega t = 90°$ son $0$, $1.732$ y $-1.732\,\text{V}$: otra vez 0.
Tres senoides de igual amplitud desfasadas 120° suman cero en todo instante, así que $v_o = 0$.

*b) Falla en la fase a.*
Como $v_b + v_c = -v_a^{\text{(sana)}} = -2\cos\omega t$ en todo instante,

$$
v_o = -\left(0.6\cos\omega t - 2\cos\omega t\right) = 1.4\cos\omega t\;\text{V}
$$

La suma de las tres fases vale $-1.4\cos\omega t$ y el sumador le cambia el signo: la residual es una senoide de 1.4 V de pico, en fase con la tensión que perdió la fase $a$.

*c) Un resistor 1 % alto.*
El peso de la fase $b$ pasa a ser $10/10.1 = 0.9901$, así que

$$
v_o = -(v_a + v_b + v_c) + (1 - 0.9901)\,v_b = 0.0099\,v_b
$$

Con el sistema equilibrado aparece una residual falsa de $0.0099 \cdot 2 = 19.8\,\text{mV}$ de pico, el 1.4 % de la que produce la falla del punto b).
El umbral de un relé de tierra se ajusta por encima de esa residual de error; con resistores de 0.1 % la residual falsa baja diez veces.

*Verificación.*
Los tres casos se resolvieron también con análisis nodal modificado sobre el circuito completo (tres fuentes, cuatro resistores y el amplificador ideal), barriendo $\omega t$ en una vuelta completa: la salida máxima es 0 en a), 1.400 V en b) y 19.80 mV en c).
La simulación en ngspice de cada caso en el instante de su pico ($\omega t = 0$ en a) y b), $\omega t = 120°$ en c)) da los mismos valores.

??? example "Código del ejemplo propio 5.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/propio_5_3.cir"
        ```

    === "Python"

        ```python title="propio_5_3.py"
        --8<-- "src/course/apuntes/cap05/propio_5_3.py"
        ```

    === "Octave"

        ```matlab title="propio_5_3.m"
        --8<-- "src/course/apuntes/cap05/propio_5_3.m"
        ```


*Libro: sección 5.6, ecuaciones (5.13)–(5.15), figuras 5.21–5.23, ejemplo 5.6, pp. 185–187.*

## 5.7 Amplificador diferencial

### Derivación

![Amplificador de diferencia: v1 llega a la entrada inversora (va) por R1 y R2 une esa entrada con la salida; v2 llega a la entrada no inversora (vb) por R3 y R4 une esa entrada con tierra; no entra corriente al amplificador.](img/cap05/fig-5-24.png)

El amplificador de diferencia (figura 5.24) combina las dos configuraciones: $v_1$ entra como en un inversor y $v_2$ llega a la entrada $+$ a través de un divisor.
Se resuelve en tres pasos, con el resultado general de la sección 5.4.

LCK en la entrada inversora (nodo $a$): la corriente que llega desde $v_1$ por $R_1$ sigue completa por $R_2$ hacia la salida,

$$
\frac{v_1 - v_a}{R_1} = \frac{v_a - v_o}{R_2}
$$

y al despejar $v_o$ (se multiplica por $R_2$ y se agrupan los términos con $v_a$) queda la fórmula general de la sección 5.4, con $R_2$ en el lugar de $R_f$:

$$
v_o = \left(1 + \frac{R_2}{R_1}\right) v_a - \frac{R_2}{R_1}\,v_1
\tag{5.16}
$$

LCK en la entrada no inversora (nodo $b$): como no entra corriente al amplificador, $R_3$ y $R_4$ están en serie entre $v_2$ y tierra y forman un divisor,

$$
\frac{v_2 - v_b}{R_3} = \frac{v_b - 0}{R_4}
\quad\Rightarrow\quad
v_b = \frac{R_4}{R_3 + R_4}\,v_2
\tag{5.17}
$$

Con $v_a = v_b$ (regla 2) se sustituye (5.17) en (5.16):

$$
v_o = \left(1 + \frac{R_2}{R_1}\right)\frac{R_4}{R_3 + R_4}\,v_2 - \frac{R_2}{R_1}\,v_1
$$

El libro reescribe el coeficiente de $v_2$ sacando $R_2/R_1$ del primer factor y dividiendo el segundo por $R_4$:

$$
v_o = \frac{R_2\,(1 + R_1/R_2)}{R_1\,(1 + R_3/R_4)}\,v_2 - \frac{R_2}{R_1}\,v_1
\tag{5.18}
$$

En general los dos coeficientes son distintos y el circuito hace una resta **ponderada**.
Para que amplifique sólo la diferencia, la salida tiene que ser nula cuando $v_1 = v_2$, lo que exige que los dos coeficientes sean iguales.
En (5.18) el coeficiente de $v_2$ es el de $v_1$, $R_2/R_1$, multiplicado por el cociente $(1 + R_1/R_2)/(1 + R_3/R_4)$; los dos coinciden cuando ese cociente vale 1:

$$
\frac{R_1}{R_2} = \frac{R_3}{R_4}
\tag{5.19}
$$

La condición tiene una lectura en el circuito: el divisor $R_3$–$R_4$ de la entrada $+$ debe atenuar en la misma proporción que el divisor $R_1$–$R_2$ del lado inversor.
Con ella

$$
v_o = \frac{R_2}{R_1}\,(v_2 - v_1)
\tag{5.20}
$$

Con los cuatro resistores iguales (o $R_1 = R_2$ y $R_3 = R_4$) el circuito es un **restador**:

$$
v_o = v_2 - v_1
\tag{5.21}
$$

### Modo diferencial y modo común

Dos tensiones cualesquiera se pueden escribir como una parte común más una diferencia:

$$
v_{\text{cm}} = \frac{v_1 + v_2}{2},
\qquad
v_{\text{dm}} = v_2 - v_1,
\qquad
v_1 = v_{\text{cm}} - \frac{v_{\text{dm}}}{2},
\quad
v_2 = v_{\text{cm}} + \frac{v_{\text{dm}}}{2}
$$

y la salida de un circuito lineal de dos entradas, como

$$
v_o = A_d\,v_{\text{dm}} + A_{\text{cm}}\,v_{\text{cm}}
$$

La información útil suele estar en $v_{\text{dm}}$ (la caída en un sensor, la tensión de un puente) y la parte común es una perturbación: la tensión a la que está el sensor respecto de la tierra de la electrónica, o el ruido que se induce igual en los dos conductores de un cable.
La calidad de un amplificador de diferencia se mide con la **relación de rechazo de modo común**,

$$
\text{CMRR} = \left|\frac{A_d}{A_{\text{cm}}}\right|,
\qquad
\text{CMRR}_{\text{dB}} = 20\log_{10}\text{CMRR}
$$

Si se cumple (5.19), $A_{\text{cm}} = 0$ y la CMRR es infinita.
Con resistores reales (5.19) se cumple sólo aproximadamente y una fracción del modo común pasa a la salida.
Si la ganancia nominal es $G = R_2/R_1$ y uno de los cocientes se aparta en una fracción $\delta$, un cálculo a primer orden con (5.18) da $|A_{\text{cm}}| \approx \delta\,G/(1+G)$ y

$$
\text{CMRR} \approx \frac{1 + G}{\delta}
$$

(desarrollo propio, deducido al final de esta subsección; el libro no trata la CMRR).
Con resistores de 1 % el peor caso suma los errores de los cuatro y $\delta$ puede llegar a 4 %; por eso los amplificadores de diferencia integrados usan resistores ajustados en fábrica.

Otra limitación: las dos entradas no ven la misma resistencia.
La fuente $v_2$ ve $R_3 + R_4$ hacia tierra, mientras que la corriente que toma $v_1$, $(v_1 - v_b)/R_1$, depende también de $v_2$.
Si las fuentes tienen resistencia interna, ésta se suma a $R_1$ o a $R_3$ y altera la igualdad (5.19).
El amplificador de instrumentación de la sección 5.10 resuelve las dos limitaciones.

### Origen de la aproximación de la CMRR

*Ganancias de cada modo.*
La salida del circuito de la figura 5.24 tiene la forma $v_o = c_2\,v_2 - G\,v_1$, donde $G = R_2/R_1$ y $c_2$ es el coeficiente de $v_2$ en (5.18).
Al reemplazar $v_1 = v_{\text{cm}} - v_{\text{dm}}/2$ y $v_2 = v_{\text{cm}} + v_{\text{dm}}/2$ y agrupar:

$$
v_o = \frac{c_2 + G}{2}\,v_{\text{dm}} + (c_2 - G)\,v_{\text{cm}}
\quad\Rightarrow\quad
A_d = \frac{c_2 + G}{2},
\qquad
A_{\text{cm}} = c_2 - G
$$

La ganancia diferencial es el promedio de los dos coeficientes y la de modo común, su diferencia.

*Un cociente desviado.*
Con $k = R_4/(R_3 + R_4) = 1/(1 + R_3/R_4)$, el coeficiente es $c_2 = (1 + G)\,k$.
Si se cumple (5.19), $R_3/R_4 = 1/G$, $k = G/(1 + G)$ y $c_2 = G$: no pasa modo común.
Si el cociente del lado no inversor se aparta en una fracción $\delta$, $R_3/R_4 = (1 + \delta)/G$:

$$
k = \frac{1}{1 + (1 + \delta)/G} = \frac{G}{1 + G + \delta},
\qquad
c_2 = \frac{G\,(1 + G)}{1 + G + \delta}
$$

$$
A_{\text{cm}} = c_2 - G = -\frac{G\,\delta}{1 + G + \delta} \approx -\frac{G\,\delta}{1 + G}
$$

La aproximación desprecia $\delta$ frente a $1 + G$ en el denominador, lo que es válido para tolerancias de unos pocos por ciento.
Como $A_d \approx G$, el cociente de las dos ganancias es $(1 + G)/\delta$.
El resultado indica además que, con el mismo apareamiento, una ganancia mayor mejora el rechazo: con $G = 1$ la CMRR es $2/\delta$ y con $G = 40$, $41/\delta$.
### Ejemplo 5.7 del libro: una combinación lineal con signos distintos

En el ejemplo 5.7 (pp. 188–189) se pide un circuito con entradas $v_1$, $v_2$ y salida $v_o = -5v_1 + 3v_2$.

*Planteo.*
Es un problema de diseño: se eligen un circuito y sus resistores.
Los dos coeficientes tienen signos distintos, así que $v_1$ debe pasar por un camino inversor y $v_2$ por uno no inversor.
El libro da dos soluciones: un solo amplificador con la forma de la figura 5.24, o dos amplificadores, un inversor seguido de un sumador.

*Diseño con un amplificador (el circuito de la figura 5.24).*
Aquí se razona con la fórmula general de la sección 5.4 en lugar de (5.18).
El coeficiente de $v_1$ sólo puede provenir del camino inversor, así que $R_2/R_1 = 5$.
El camino no inversor amplifica la tensión de la entrada $+$ por $1 + R_2/R_1 = 6$; para obtener $3v_2$ la entrada $+$ debe recibir $v_2/2$, lo que se logra con un divisor de dos resistores iguales, $R_3 = R_4$.
Con $R_1 = 10\,\text{k}\Omega$, $R_2 = 50\,\text{k}\Omega$ y $R_3 = R_4 = 20\,\text{k}\Omega$ (los valores del libro):

$$
v_o = 6 \cdot \frac{v_2}{2} - 5\,v_1 = 3v_2 - 5v_1
$$

El libro llega a las mismas relaciones comparando la salida pedida con (5.18): el coeficiente de $v_1$ da $R_2/R_1 = 5$, y el de $v_2$,

$$
5\,\frac{1 + 1/5}{1 + R_3/R_4} = 3
\quad\Rightarrow\quad
\frac{6}{1 + R_3/R_4} = 3
\quad\Rightarrow\quad
R_3 = R_4
$$

El diseño fija sólo dos cocientes; los valores absolutos se eligen por otros criterios: ni tan bajos que carguen a las fuentes o exijan demasiada corriente a la salida, ni tan altos que las corrientes de entrada del amplificador real dejen de ser despreciables.
Las decenas de kilohms son el rango usual.

*Verificación con valores de prueba.*
El análisis nodal del circuito completo, distinto de la deducción, da:

| $v_1$ (V) | $v_2$ (V) | $v_b$ (V) | $v_o$ (V) | $-5v_1 + 3v_2$ |
|:--|:--|:--|:--|:--|
| 1 | 2 | 1 | 1 | 1 |
| 1 | 1 | 0.5 | $-2$ | $-2$ |
| 0 | 1 | 0.5 | 3 | 3 |
| 2 | $-1$ | $-0.5$ | $-13$ | $-13$ |

La segunda fila muestra que este circuito **no** rechaza el modo común: no es un amplificador de diferencia en el sentido de (5.19), sino un restador ponderado.
Con el modelo del 741 la primera fila da 0.99997 V.

*Diseño con dos amplificadores (figura 5.25).*

![Ejemplo 5.7, diseño con dos amplificadores: v2 entra a un inversor de resistores R3 y 3R3, cuya salida va; va entra por 5R1 y v1 por R1 a un sumador con retroalimentación 5R1, cuya salida es vo.](img/cap05/fig-5-25.png)

Un inversor de ganancia $-3$ convierte $v_2$ en $v_a = -3v_2$, y un sumador con pesos 1 (para $v_a$) y 5 (para $v_1$) da $v_o = -(v_a + 5v_1) = 3v_2 - 5v_1$.
Con $v_1 = 1\,\text{V}$ y $v_2 = 2\,\text{V}$: $v_a = -6\,\text{V}$ y $v_o = 1\,\text{V}$, como antes.
Requiere un amplificador más, pero cada fuente ve una resistencia fija hacia una tierra virtual ($R_3$ y $R_1$), sin interacción entre entradas.

??? example "Código del ejemplo 5.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_7.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_7.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_7.m"
        ```

!!! warning "Errata del libro"
    (5.7.1), p. 188, dice $v_o = 3v_2 - 3v_1$; debe decir $v_o = 3v_2 - 5v_1$, porque es lo que pide el enunciado del ejemplo 5.7 y lo que usa la resolución.

#### Problema de práctica 5.7: un amplificador de diferencia de ganancia 4

Se pide diseñar un amplificador de diferencia con ganancia 4 (p. 189).
Respuesta del libro: como solución usual, $R_1 = R_3 = 10\,\text{k}\Omega$ y $R_2 = R_4 = 40\,\text{k}\Omega$.

![Amplificador de diferencia de la figura 5.24, el circuito del problema de práctica 5.7: v1 llega a la entrada inversora (va) por R1 y R2 une esa entrada con la salida; v2 llega a la entrada no inversora (vb) por R3 y R4 une esa entrada con tierra.](img/cap05/fig-5-24.png)

*Planteo.*
Es un problema de diseño con el circuito de la figura 5.24.
Ganancia 4 de un amplificador de diferencia quiere decir $v_o = 4\,(v_2 - v_1)$ para cualquier par de entradas, lo que exige dos condiciones: la ganancia (5.20) y la igualdad de cocientes (5.19), sin la cual pasa modo común.

*Ecuaciones.*

$$
\frac{R_2}{R_1} = 4,
\qquad
\frac{R_1}{R_2} = \frac{R_3}{R_4}
$$

*Solución.*
Las dos condiciones fijan sólo cocientes.
Con $R_1 = 10\,\text{k}\Omega$, en el rango usual de decenas de kilohms, resulta $R_2 = 40\,\text{k}\Omega$, y el par más simple que cumple (5.19) repite los valores: $R_3 = 10\,\text{k}\Omega$ y $R_4 = 40\,\text{k}\Omega$.
Cualquier par con $R_3/R_4 = 1/4$ sirve igual, por ejemplo 20 kΩ y 80 kΩ.

*Verificación.*
Análisis nodal del circuito diseñado con valores de prueba (datos supuestos).
Con $v_1 = 1\,\text{V}$ y $v_2 = 1.5\,\text{V}$, el divisor da $v_b = 1.5 \cdot 40/50 = 1.2\,\text{V}$ y $v_a = 1.2\,\text{V}$; por $R_1$ circulan $(1.2 - 1)/10\,\text{k}\Omega = 20\,\mu\text{A}$ hacia la fuente $v_1$, que llegan por $R_2$ desde la salida, así que $v_o = 1.2 + 40\,\text{k}\Omega \cdot 20\,\mu\text{A} = 2\,\text{V} = 4 \cdot 0.5\,\text{V}$.
Con $v_1 = v_2 = 1\,\text{V}$, $v_a = v_b = 0.8\,\text{V}$ y $v_o = 0.8 - 40\,\text{k}\Omega \cdot 20\,\mu\text{A} = 0$: el modo común no pasa.

??? example "Código del problema de práctica 5.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_7.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_7.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_7.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_7.m"
        ```

### Ejemplo propio 5.5: medición de corriente con un shunt y modo común

La corriente de un circuito de cd de una subestación se mide con un shunt de 100 A / 75 mV (es decir, $0.75\,\text{m}\Omega$).
Los dos terminales del shunt están a unos 2 V de la tierra de la electrónica de medición, por la caída en los conductores de retorno.
Se usa un amplificador de diferencia con $R_1 = R_3 = 5\,\text{k}\Omega$ y $R_2 = R_4 = 200\,\text{k}\Omega$, con $v_1$ en el terminal de menor potencial.

- a) Calcular la salida a corriente nominal con resistores exactos.
- b) Repetir con $R_4 = 198\,\text{k}\Omega$ (1 % bajo) y calcular $A_d$, $A_{\text{cm}}$ y la CMRR.
- c) Expresar el error en amperes.

![Esquema propio del ejemplo: el shunt de 0.75 mΩ, vertical, recibe por abajo la corriente de 100 A desde el circuito de cd; su terminal de abajo es v2 y el de arriba v1; una fuente de 2 V, con el + hacia v1 y el − a tierra, representa la caída en el retorno. v1 llega por R1 = 5 kΩ a la entrada inversora (nodo va), unida a la salida vo por R2 = 200 kΩ; v2 llega por R3 = 5 kΩ a la entrada no inversora (nodo vb), unida a tierra por R4 = 200 kΩ.](img/cap05/esquema-shunt-diferencial.png)

*Planteo.*
La señal útil es la caída en el shunt, $v_2 - v_1 = 75\,\text{mV}$ a corriente nominal, y la perturbación, los 2 V de modo común.
Con (5.18) se obtienen los dos coeficientes del circuito; sus semisuma y diferencia son $A_d$ y $A_{\text{cm}}$ (subsección «Origen de la aproximación de la CMRR»).

*a) Resistores exactos.*
Se cumple (5.19), $G = 200/5 = 40$, y a corriente nominal $v_1 = 2\,\text{V}$, $v_2 = 2.075\,\text{V}$:

$$
v_o = 40 \cdot 0.075 = 3.000\,\text{V}
$$

Los 2 V de modo común no aparecen en la salida.

*b) $R_4$ 1 % bajo.*
El coeficiente de $v_2$ en (5.18) pasa a ser

$$
\frac{R_4\,(R_1 + R_2)}{R_1\,(R_3 + R_4)} = \frac{198 \cdot 205}{5 \cdot 203} = 39.9901
$$

mientras que el de $v_1$ sigue siendo $-40$.
Entonces $v_o = 39.9901\,v_2 - 40\,v_1$, y reemplazando $v_1$ y $v_2$ por sus partes común y diferencial:

$$
A_d = \frac{39.9901 + 40}{2} = 39.995,
\qquad
A_{\text{cm}} = 39.9901 - 40 = -0.00985
$$

$$
\text{CMRR} = \frac{39.995}{0.00985} = 4060 \;\;(72.2\,\text{dB})
$$

La aproximación $(1 + G)/\delta = 41/0.01 = 4100$ difiere en 1 %.
La salida a corriente nominal es $39.995 \cdot 0.075 - 0.00985 \cdot 2.0375 = 2.9796\,\text{V}$: el modo común aporta $-20\,\text{mV}$.

*c) Error en amperes.*
La escala es $3\,\text{V} \leftrightarrow 100\,\text{A}$, así que el término de modo común solo ($-19.7\,\text{mV}$ con 2 V) equivale a $-0.66\,\text{A}$, presente aunque por el shunt no circule corriente.
Si la diferencia de potencial de tierra cambia con la carga de la instalación, el error cambia con ella y no se puede compensar con un ajuste de cero.

*Verificación.*
El análisis nodal del circuito completo con $R_4 = 198\,\text{k}\Omega$ da $v_o = 2.97956\,\text{V}$ con la señal y $-19.70\,\text{mV}$ sólo con el modo común, iguales a los anteriores.
La entrada $+$ queda a $2.0239\,\text{V}$; las corrientes que toman las entradas, $-4.8\,\mu\text{A}$ y $10.2\,\mu\text{A}$, son distintas, como se anticipó, aunque frente a un shunt de $0.75\,\text{m}\Omega$ no producen error.
La simulación en ngspice de los tres casos da 3.000 V, 2.97956 V y $-19.70\,\text{mV}$.

??? example "Código del ejemplo propio 5.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/propio_5_5.cir"
        ```

    === "Python"

        ```python title="propio_5_5.py"
        --8<-- "src/course/apuntes/cap05/propio_5_5.py"
        ```

    === "Octave"

        ```matlab title="propio_5_5.m"
        --8<-- "src/course/apuntes/cap05/propio_5_5.m"
        ```


*Libro: sección 5.7, ecuaciones (5.16)–(5.21), figuras 5.24–5.27, ejemplos 5.7–5.8, pp. 187–190.*

## 5.8 Circuitos de amplificadores operacionales en cascada

### Etapas que no se cargan entre sí

Los circuitos de las secciones anteriores son bloques: se conectan uno detrás de otro, la salida de cada uno como entrada del siguiente, y cada bloque se llama **etapa**.
La propiedad que simplifica esta conexión es que una etapa con amplificador ideal tiene resistencia de salida nula: su tensión de salida no cambia cuando se le conecta la etapa siguiente, por mucha corriente que ésta tome.
Cada etapa se analiza entonces por separado, y la ganancia total se obtiene multiplicando las de las etapas:

$$
A = A_1 A_2 A_3
\tag{5.22}
$$

(el libro escribe $A$ para la ganancia de la cascada; no es la ganancia de lazo abierto de la sección 5.2).

El producto se obtiene al encadenar las relaciones de cada etapa.
Si la primera recibe $v_i$ y entrega $v_a = A_1 v_i$, la segunda recibe $v_a$ y entrega $v_b = A_2 v_a$, y la tercera entrega $v_o = A_3 v_b$, entonces

$$
v_o = A_3\,(A_2\,(A_1\,v_i)) = A_1 A_2 A_3\,v_i
$$

El paso que requiere justificación es escribir $v_a = A_1 v_i$ con la segunda etapa ya conectada: vale porque la salida de la primera es una fuente de tensión ideal.
Entre dos circuitos pasivos no vale: dos divisores de tensión iguales conectados uno tras otro no dividen por el producto de sus relaciones, porque el segundo carga al primero (es el efecto del divisor con carga de la sección 5.5).
Con signos, el producto conserva la regla habitual: un número par de etapas inversoras da una ganancia total positiva.

Lo que la cascada **no** garantiza:

- que el primer eslabón no cargue a la fuente: la resistencia de entrada de la primera etapa (infinita en un no inversor, $R_1$ en un inversor) sí interviene;
- que ninguna etapa se sature: hay que revisar la tensión en la salida de **cada** etapa, no sólo en la final, porque una etapa intermedia saturada invalida todo lo que sigue aunque la ganancia total parezca razonable;
- que cada amplificador pueda entregar la corriente que requieren su retroalimentación y la entrada de la etapa siguiente.

### Ejemplo 5.9 del libro: dos no inversores en cascada

En el ejemplo 5.9 (pp. 191–192), una fuente de 20 mV alimenta dos amplificadores no inversores en cascada, el primero con 12 kΩ y 3 kΩ y el segundo con 10 kΩ y 4 kΩ; se piden la salida $v_o$ y la corriente $i_o$ del resistor de 10 kΩ.

![Ejemplo 5.9: la fuente de 20 mV, con el + arriba, va a la entrada no inversora del primer amplificador, que tiene 12 kΩ de su salida (nodo a) a su entrada inversora y 3 kΩ de ésta a tierra; el nodo a va a la entrada no inversora del segundo, que tiene 10 kΩ de su salida a su entrada inversora (nodo b) y 4 kΩ del nodo b a tierra; la salida es vo y la corriente io baja desde la salida hacia el resistor de 10 kΩ.](img/cap05/fig-5-29.png)

*Planteo.*
Cada etapa es un no inversor y se analiza por separado con (5.11): la primera va de la fuente al nodo $a$ y la segunda, del nodo $a$ a la salida.
La segunda etapa recibe $v_a$ en su entrada $+$, que no toma corriente, de modo que no carga a la primera ni siquiera con un amplificador real.
La corriente pedida no se obtiene de la ganancia: hace falta la tensión del nodo $b$, la entrada inversora del segundo amplificador.

*Ecuaciones.*

$$
v_a = \left(1 + \frac{12}{3}\right) v_s,
\qquad
v_o = \left(1 + \frac{10}{4}\right) v_a,
\qquad
v_b = v_a,
\qquad
i_o = \frac{v_o - v_b}{10\,\text{k}\Omega}
$$

La tercera igualdad es la regla 2 aplicada al segundo amplificador, cuya entrada $+$ es el nodo $a$.

*Solución.*

$$
v_a = 5 \cdot 20\,\text{mV} = 100\,\text{mV},
\qquad
v_o = 3.5 \cdot 100\,\text{mV} = 350\,\text{mV}
$$

$$
i_o = \frac{(350 - 100)\,\text{mV}}{10\,\text{k}\Omega} = 25\,\mu\text{A}
$$

La ganancia total es $A_1 A_2 = 5 \cdot 3.5 = 17.5$, y $17.5 \cdot 20\,\text{mV} = 350\,\text{mV}$.
El error típico en la corriente es dividir los 350 mV por 10 kΩ, como si el nodo $b$ estuviera a tierra: en un no inversor la entrada inversora sigue a la señal, y aquí está a 100 mV.

*Verificación.*
La corriente del resistor de 10 kΩ sigue completa por el de 4 kΩ, porque la entrada inversora no toma corriente: $v_b/4\,\text{k}\Omega = 100\,\text{mV}/4\,\text{k}\Omega = 25\,\mu\text{A}$, el mismo valor obtenido por el otro resistor.
En la primera etapa ocurre lo mismo: $(100 - 20)\,\text{mV}/12\,\text{k}\Omega = 6.67\,\mu\text{A}$ por el resistor de 12 kΩ y $20\,\text{mV}/3\,\text{k}\Omega = 6.67\,\mu\text{A}$ por el de 3 kΩ.
El análisis nodal del circuito completo, con los dos amplificadores a la vez, da $v_a = v_b = 100\,\text{mV}$ y $v_o = 350\,\text{mV}$; las salidas entregan $6.67\,\mu\text{A}$ y $25\,\mu\text{A}$.
Ninguna de las dos salidas se acerca a la alimentación.

??? example "Código del ejemplo 5.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_9.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_9.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_9.m"
        ```

#### Problema de práctica 5.9: un seguidor y un no inversor en cascada

Se piden $v_o$ e $i_o$ en el circuito de la figura 5.30 (p. 192): una fuente de 4 V alimenta un seguidor, cuya salida va a la entrada no inversora de un amplificador con 6 kΩ de retroalimentación y 4 kΩ a tierra.
Respuesta del libro: 10 V y 1 mA.

![Circuito del problema de práctica 5.9: la fuente de 4 V, con el + arriba, va a la entrada no inversora del primer amplificador, cuya salida está unida a su entrada inversora (seguidor); esa salida va a la entrada no inversora del segundo, que tiene 6 kΩ de su salida vo a su entrada inversora y 4 kΩ de ésta a tierra; la corriente io baja por el resistor de 4 kΩ.](img/cap05/fig-5-30.png)

*Planteo.*
Dos etapas en cascada que se analizan por separado: un seguidor de ganancia 1 y un no inversor, al que se aplica (5.11).
La corriente pedida requiere la tensión de la entrada inversora del segundo amplificador, que por la regla 2 sigue a su entrada no inversora.

*Ecuaciones.*

$$
v_a = 4\,\text{V},
\qquad
v_o = \left(1 + \frac{6}{4}\right) v_a,
\qquad
i_o = \frac{v_a - 0}{4\,\text{k}\Omega}
$$

*Solución.*
$v_o = 2.5 \cdot 4 = 10\,\text{V}$ e $i_o = 4\,\text{V}/4\,\text{k}\Omega = 1\,\text{mA}$.

*Verificación.*
La misma corriente llega desde la salida por el resistor de 6 kΩ: $(10 - 4)/6\,\text{k}\Omega = 1\,\text{mA}$, y no entra al amplificador.
El seguidor no entrega corriente, porque alimenta una entrada no inversora; la fuente de 4 V tampoco.
La simulación del circuito completo da $v_o = 10\,\text{V}$ e $i_o = 1\,\text{mA}$.

??? example "Código del problema de práctica 5.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_9.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_9.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_9.m"
        ```

### Ejemplo 5.10 del libro: dos inversores y un sumador

En el ejemplo 5.10 (pp. 192–193), con $v_1 = 1\,\text{V}$ y $v_2 = 2\,\text{V}$, se pide la salida de un circuito de tres etapas: dos inversores, uno por entrada, cuyas salidas $a$ y $b$ alimentan un sumador inversor.

![Ejemplo 5.10: bloque A, inversor de v1 con 2 kΩ y 6 kΩ, salida a; bloque B, inversor de v2 con 4 kΩ y 8 kΩ, salida b; bloque C, sumador con entradas a por 5 kΩ y b por 15 kΩ, retroalimentación de 10 kΩ y salida vo.](img/cap05/fig-5-31.png)

*Planteo.*
El libro calcula etapa por etapa con números.
Aquí se obtiene primero la relación general entre $v_o$ y las entradas, que muestra qué hace el circuito.

*Solución.*
Etapa A: $v_a = -(6/2)\,v_1 = -3v_1$.
Etapa B: $v_b = -(8/4)\,v_2 = -2v_2$.
Etapa C, con (5.15): $v_o = -\left(\tfrac{10}{5}\,v_a + \tfrac{10}{15}\,v_b\right)$.
Encadenando,

$$
v_o = -\left(2(-3v_1) + \tfrac{2}{3}(-2v_2)\right) = 6\,v_1 + \tfrac{4}{3}\,v_2
$$

Las dos inversiones se cancelan y el circuito resulta un sumador **no inversor** con pesos 6 y 4/3.
Con los valores dados, $v_a = -3\,\text{V}$, $v_b = -4\,\text{V}$ y

$$
v_o = 6 + 2.667 = 8.667\,\text{V}
$$

Ninguna etapa se acerca a una alimentación típica de ±15 V.

*Verificación con el modelo de ganancia finita.*
El libro comprueba con PSpice usando amplificadores ideales.
Aquí se resolvió el circuito completo por análisis nodal modificado, reemplazando cada uno de los tres amplificadores por el modelo del 741: once nodos y un sistema lineal.
Resulta $v_a = -2.99994\,\text{V}$, $v_b = -3.99994\,\text{V}$ y $v_o = 8.66634\,\text{V}$, 37 partes por millón por debajo del ideal.
La etapa A entrega $3/6 + 3/5 = 1.1\,\text{mA}$ (a su retroalimentación y a la entrada de 5 kΩ del sumador) sin que su salida cambie: es la propiedad de la cascada.

??? example "Código del ejemplo 5.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_10.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_10.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_10.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 5.10, p. 193, dice $-(10\,\text{k}\Omega/5\,\text{k}\Omega)\,v_{22}$ en el segundo término de la salida del sumador; debe decir $-(10\,\text{k}\Omega/15\,\text{k}\Omega)\,v_{22}$, porque $v_{22}$ entra por 15 kΩ, como usa la línea siguiente con el factor $2/3$.

El resultado del ejemplo, 8.667 V, es correcto.

#### Problema de práctica 5.10: seguidor, inversor y sumador

Se pide $v_o$ en el circuito de la figura 5.33 con $v_1 = 2\,\text{V}$ y $v_2 = 1.5\,\text{V}$ (p. 194).
Respuesta del libro: 9 V.

![Circuito del problema de práctica 5.10: v1 va a la entrada no inversora de un seguidor; v2 llega por 10 kΩ a la entrada inversora de un inversor con 50 kΩ de retroalimentación y la entrada no inversora a tierra; la salida del seguidor por 20 kΩ y la del inversor por 30 kΩ llegan a la entrada inversora de un sumador con 60 kΩ de retroalimentación y la entrada no inversora a tierra, cuya salida es vo.](img/cap05/fig-5-33.png)

*Planteo.*
Tres etapas en cascada con amplificadores ideales: un seguidor para $v_1$ (salida $v_a$), un inversor para $v_2$ (salida $v_b$) y un sumador inversor que combina $v_a$ y $v_b$ con (5.15).
Como en el ejemplo 5.10, conviene obtener primero la relación general.

*Ecuaciones.*

$$
v_a = v_1,
\qquad
v_b = -\frac{50}{10}\,v_2,
\qquad
v_o = -\left(\frac{60}{20}\,v_a + \frac{60}{30}\,v_b\right)
$$

Encadenando, $v_o = -3\,v_1 + 10\,v_2$.

*Solución.*
$v_a = 2\,\text{V}$, $v_b = -7.5\,\text{V}$ y

$$
v_o = -(3 \cdot 2 + 2 \cdot (-7.5)) = -(6 - 15) = 9\,\text{V}
$$

*Verificación.*
Corrientes hacia la entrada del sumador: $2\,\text{V}/20\,\text{k}\Omega = 0.1\,\text{mA}$ y $-7.5\,\text{V}/30\,\text{k}\Omega = -0.25\,\text{mA}$, en total $-0.15\,\text{mA}$; al recorrer los 60 kΩ dejan la salida en $0 - 60\,\text{k}\Omega \cdot (-0.15\,\text{mA}) = 9\,\text{V}$.
La relación general da $-3 \cdot 2 + 10 \cdot 1.5 = 9\,\text{V}$, y ninguna etapa se acerca a una alimentación de ±15 V.

??? example "Código del problema de práctica 5.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_10.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_10.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_10.m"
        ```

### Ejemplo propio 5.7: cadena de medición de corriente de un relé

La corriente de una línea llega a un relé de protección desde un TC de relación 600/5 A.
Dentro del relé, un transformador auxiliar de relación 1000:1 reduce los 5 A nominales del secundario a 5 mA eficaces, es decir, $5\sqrt2 = 7.071\,\text{mA}$ de pico.
Esa corriente pasa por un **resistor de carga** $R_b = 100\,\Omega$, que la convierte en tensión.
Siguen dos etapas inversoras en cascada:

- etapa 1: $R_1 = 20\,\text{k}\Omega$ desde el resistor de carga hasta la entrada inversora, $R_f = 10\,\text{k}\Omega$; su salida es el **canal de protección**;
- etapa 2: alimentada por la salida de la etapa 1, con $10\,\text{k}\Omega$ de entrada y $200\,\text{k}\Omega$ de retroalimentación; su salida es el **canal de medición**.

Los amplificadores, alimentados con $\pm 12\,\text{V}$, son lineales hasta $\pm 10\,\text{V}$.
La relación del transformador auxiliar, el resistor de carga y el rango de los amplificadores son valores ilustrativos: realistas, pero no tomados de un equipo concreto.
Se piden las tensiones de pico de los dos canales a corriente nominal y con una falla de 20 veces la nominal, y hasta qué múltiplo de la nominal es lineal cada canal.

![Esquema propio del ejemplo: el transformador auxiliar, una fuente de corriente de 7.071 mA de pico con la flecha hacia arriba, en paralelo con el resistor de carga Rb = 100 Ω; el nodo de arriba es vb. Etapa 1: R1 = 20 kΩ desde vb hasta la entrada inversora, Rf = 10 kΩ de ésta a la salida, entrada no inversora a tierra; su salida es el canal de protección. Etapa 2: 10 kΩ desde la salida de la etapa 1 y 200 kΩ de retroalimentación, entrada no inversora a tierra; su salida es el canal de medición. Al pie: amplificadores alimentados con ±12 V, lineales hasta ±10 V.](img/cap05/esquema-cadena-rele.png)

*Planteo.*
Las ganancias son $-10/20 = -0.5$ para la etapa 1 y $-200/10 = -20$ para la etapa 2: el canal de medición tiene ganancia total $+10$ respecto de la tensión del resistor de carga.
La primera conexión requiere atención: el transformador auxiliar se comporta como una fuente de corriente, y la etapa 1 conecta $R_1$ desde el resistor de carga hasta una tierra virtual, es decir, **en paralelo** con $R_b$.
Parte de la corriente se desvía por $R_1$: un divisor de corriente.

*Solución.*
La fracción que pasa por $R_b$ es $R_1/(R_1 + R_b) = 20\,000/20\,100 = 0.99502$, así que la tensión de carga a corriente nominal es

$$
v_b = 0.99502 \cdot 7.071\,\text{mA} \cdot 100\,\Omega = 0.7036\,\text{V}
$$

en lugar de los 0.7071 V que daría $R_b$ sola: un error de $-0.50\,\%$, fijo y conocido, que se corrige en la calibración.
Las salidas son

| Corriente | $v_b$ | Protección ($-0.5\,v_b$) | Medición ($+10\,v_b$) |
|:--|:--|:--|:--|
| nominal | 0.7036 V | $-0.352\,\text{V}$ | 7.036 V |
| 20 × nominal | 14.07 V | $-7.036\,\text{V}$ | 140.7 V: **satura** en 10 V |

El canal de medición satura a partir de $10/7.036 = 1.42$ veces la nominal; el de protección sigue siendo lineal hasta $10/0.352 = 28.4$ veces.
Por eso un relé tiene dos canales: uno con ganancia alta para medir con precisión la corriente de carga y otro con ganancia baja para no saturar con la corriente de falla, que es la que determina el disparo.
El múltiplo 20 no es arbitrario: un TC de protección de clase 5P20 garantiza su precisión hasta 20 veces la corriente nominal, y la electrónica no debe ser el eslabón que satura primero.

Otra observación: con 20 veces la nominal, el resistor de carga tiene 14 V entre sus extremos.
La etapa inversora no los lleva a las entradas del amplificador, que están en una tierra virtual; una etapa no inversora en ese lugar aplicaría 14 V a su entrada $+$, fuera del rango de modo común de un amplificador alimentado con ±12 V.

*Verificación.*
El circuito completo (fuente de corriente, $R_b$, las dos etapas) se resolvió por análisis nodal modificado: con amplificadores ideales da exactamente las cifras de la tabla, y con el modelo del 741 en las dos etapas el canal de medición da 7.0351 V a corriente nominal, $-0.01\,\%$ respecto del ideal.
La segunda etapa toma corriente de la salida de la primera a través de su resistor de entrada de 10 kΩ, y aun así la salida de la primera no cambia más que en la quinta cifra.
La simulación en ngspice da las mismas tensiones, también la del canal de medición con 20 veces la nominal (140.7 V), porque los modelos lineales no saturan.

??? example "Código del ejemplo propio 5.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/propio_5_7.cir"
        ```

    === "Python"

        ```python title="propio_5_7.py"
        --8<-- "src/course/apuntes/cap05/propio_5_7.py"
        ```

    === "Octave"

        ```matlab title="propio_5_7.m"
        --8<-- "src/course/apuntes/cap05/propio_5_7.m"
        ```


*Libro: sección 5.8, ecuación (5.22), figuras 5.28–5.33, ejemplos 5.9–5.10, pp. 191–194.*

## 5.9 Análisis de circuitos de amplificadores operacionales con PSpice

El libro usa PSpice; estos apuntes usan ngspice, un simulador libre de la misma familia SPICE en el que el circuito se escribe como netlist.
Ninguno de los dos incluye un elemento «amplificador operacional ideal».
Hay tres formas de representarlo, de menor a mayor realismo:

| Representación | Cómo se escribe | Qué reproduce | Qué no reproduce |
|:--|:--|:--|:--|
| Fuente controlada de ganancia muy alta | una línea `E` con ganancia $10^6$ o más | las reglas del amplificador ideal | saturación, corrientes de entrada, $R_o$ |
| Modelo de la figura 5.4 | subcircuito con $R_i$, una `E` y $R_o$ | ganancia finita, carga de entrada y de salida | saturación y efectos de cd |
| Macromodelo del fabricante | subcircuito provisto (en PSpice, `uA741`, `LF411`, `LM324`, `LM111`) | además: saturación, corrientes de polarización, tensión de desplazamiento | según el modelo |

Los macromodelos necesitan que se conecten las fuentes de alimentación a sus patas $V^+$ y $V^-$, como en la figura 5.3; sin ellas el amplificador no funciona.
Las dos primeras representaciones, en cambio, no saturan nunca: una simulación con ellas puede dar 140 V en la salida de un amplificador alimentado con ±12 V, como el canal de medición del ejemplo propio 5.7, sin ningún aviso.
El resultado se debe verificar con la regla (5.4).

### El modelo de la figura 5.4 como subcircuito

Un subcircuito se define una vez, con sus nodos externos y parámetros, y se usa con una línea que empieza con `X`.
El ejemplo 5.1 del libro se escribe así (en ngspice):

```spice
Ejemplo 5.1 del libro con un subcircuito de amplificador
.subckt opamp inp inn out A=2e5 Rin=2Meg Rout=50
Ri  inp inn {Rin}
E1  x 0 inp inn {A}
Ro  x out {Rout}
.ends opamp
Vs  s 0 DC 2
R1  s n 10k
Rf  n o 20k
X1  0 n o opamp
.op
.end
```

La línea `E1 x 0 inp inn {A}` es la fuente de la figura 5.4: entre `x` y tierra aplica $A$ veces la tensión de `inp` respecto de `inn`.
El amplificador `X1` tiene la entrada no inversora a tierra (`0`), la inversora en `n` y la salida en `o`.
La simulación da $v(o) = -3.99994\,\text{V}$ y $v(n) = 20.05\,\mu\text{V}$, lo mismo que el análisis nodal de la sección 5.2.
Para aproximar el amplificador ideal basta llamar al mismo subcircuito con `A=1e9`.

### Ejemplo 5.11 del libro: el inversor del ejemplo 5.1 en PSpice

En el ejemplo 5.11 (p. 195) se simula el inversor del ejemplo 5.1 (2 V, 10 kΩ y 20 kΩ) con el macromodelo `uA741` de PSpice, y se piden otra vez la ganancia de lazo cerrado y la corriente del resistor de 20 kΩ.

![Ejemplo 5.11, esquema de PSpice: la fuente VS de 2 V va por R1 = 10 kΩ a la terminal 2 (inversora) del uA741 U1, cuya terminal 3 (no inversora) va a tierra; R2 = 20 kΩ une la terminal 2 con la salida, terminal 6, donde VIEWPOINT marca −3.9983; IPROBE, en serie con R2, marca 1.999E−04; V2 y V3, de 15 V, alimentan las terminales 7 (V+) y 4 (V−).](img/cap05/fig-5-35.png)

*Planteo.*
El esquema de la figura 5.35 es el circuito de la figura 5.6a) con tres agregados que el análisis a mano no necesita.
El macromodelo requiere sus fuentes de alimentación: V2 y V3, de 15 V, conectadas a las terminales 7 ($V^+$) y 4 ($V^-$).
Las terminales 1 y 5, de ajuste del cero, quedan sin conexión.
Las dos magnitudes pedidas se leen con seudocomponentes: VIEWPOINT, apoyado en la terminal 6, muestra la tensión de salida, e IPROBE, intercalado en serie con el resistor de 20 kΩ, muestra su corriente.
La fuente de 2 V llega por R1 a la terminal 2 (inversora) y la terminal 3 (no inversora) va a tierra.

*Ecuaciones.*
El simulador plantea y resuelve las ecuaciones nodales del circuito con el macromodelo; no se escriben a mano.
La ganancia se calcula con la lectura de VIEWPOINT:

$$
\frac{v_o}{v_s} = \frac{-3.9983}{2}
$$

*Solución.*
El libro obtiene $v_o = -3.9983\,\text{V}$, es decir, una ganancia de $-1.99915$, e $i = 0.1999\,\text{mA}$ (IPROBE marca 1.999E−04).

*Verificación.*
El mismo inversor, con tres representaciones del amplificador:

| Representación | $v_o$ (V) | $v_o/v_s$ | $i$ (mA) |
|:--|:--|:--|:--|
| Ideal (dos reglas) | $-4$ | $-2$ | 0.2 |
| Modelo de la figura 5.4 (ejemplo 5.1 y código de este ejemplo) | $-3.99994$ | $-1.999970$ | 0.199998 |
| Macromodelo `uA741` de PSpice (libro) | $-3.9983$ | $-1.99915$ | 0.1999 |

Las tres coinciden en las tres primeras cifras.
La salida del macromodelo difiere de la del modelo simple en la cuarta cifra, 1.6 mV, porque incluye efectos de cd que la figura 5.4 no tiene, como la corriente de polarización de las entradas.
Esa diferencia equivale a una corriente de $1.64\,\text{mV}/20\,\text{k}\Omega = 82\,\text{nA}$ en el resistor de retroalimentación.
ngspice no incluye ese macromodelo, de modo que el código de este ejemplo usa el modelo de la figura 5.4 y reproduce la segunda fila.
La diferencia no es relevante en la práctica: la tolerancia de los resistores (1 % o 0.1 %) tiene un efecto mucho mayor.

??? example "Código del ejemplo 5.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_11.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_11.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_11.m"
        ```

#### Problema de práctica 5.11: el no inversor del problema de práctica 5.1 en un simulador

Se pide repetir con PSpice el problema de práctica 5.1: la ganancia de lazo cerrado del no inversor de la figura 5.7 con el 741 y su corriente de salida con $v_s = 1\,\text{V}$ (p. 196).
Respuesta del libro: 9.0027 y 0.6502 mA, con el macromodelo `uA741`.

![Circuito del problema de práctica 5.11, el de la figura 5.7: la fuente vs va a la entrada no inversora del 741; la entrada inversora va a tierra por 5 kΩ y a la salida por 40 kΩ; la carga de 20 kΩ va de la salida a tierra y la corriente io sale del amplificador.](img/cap05/fig-5-07.png)

*Planteo.*
ngspice no trae el macromodelo `uA741`; como en el ejemplo 5.11, el amplificador se representa con el subcircuito de la sección 5.9, el modelo de la figura 5.4 con $A = 2 \times 10^5$, $R_i = 2\,\text{M}\Omega$ y $R_o = 50\,\Omega$.
La netlist conecta la salida del subcircuito al nodo $o$ a través de una fuente de 0 V, que mide $i_o$ como la sonda IPROBE de PSpice.

*Ecuaciones.*
El simulador plantea y resuelve las ecuaciones nodales del circuito con el subcircuito, que son las dos LCK del problema de práctica 5.1.
Las magnitudes pedidas se calculan con los resultados: $v_o/v_s = v(o)/v(p)$ y la corriente de la fuente de 0 V.

*Solución.*
La simulación da $v_o/v_s = 8.99959$ e $i_o = 0.649971\,\text{mA}$.

*Verificación.*
El mismo no inversor con tres representaciones del amplificador:

| Representación | $v_o/v_s$ | $i_o$ (mA) |
|:--|:--|:--|
| Ideal (ejemplo 5.2) | 9 | 0.65 |
| Modelo de la figura 5.4 (problema de práctica 5.1 a mano y esta simulación) | 8.99959 | 0.649971 |
| Macromodelo `uA741` de PSpice (libro) | 9.0027 | 0.6502 |

La simulación coincide en todas las cifras con el análisis nodal a mano del problema de práctica 5.1.
El macromodelo da 2.7 mV más en la salida que el ideal; como en el ejemplo 5.11, la diferencia proviene de los efectos de cd que el macromodelo incluye y la figura 5.4 no.
Las tres filas difieren en menos de 0.04 %, menos que la tolerancia de un resistor de 0.1 %.

??? example "Código del problema de práctica 5.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_11.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_11.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_11.m"
        ```

*Libro: sección 5.9, figuras 5.34–5.35, ejemplo 5.11, pp. 194–195.*

## 5.10 Aplicaciones

### 5.10.1 Convertidor digital-analógico

Un convertidor digital-analógico (CDA) recibe una palabra de $n$ bits y entrega una tensión proporcional al número que representa.
La forma más directa de construirlo es un sumador inversor cuyos pesos son potencias de 2: la **escalera de resistores ponderados** de la figura 5.36b).

![Convertidor digital-analógico de cuatro bits: a) esquema de bloques con cuatro entradas digitales y una salida analógica; b) realización con un sumador inversor: las tensiones de bit V1 a V4 llegan por R1 a R4 a la entrada inversora, con retroalimentación Rf y salida Vo; V1 es el bit más significativo (MSB) y V4 el menos significativo (LSB).](img/cap05/fig-5-36.png)

Con la relación (5.15) aplicada a cuatro entradas:

$$
-V_o = \frac{R_f}{R_1}\,V_1 + \frac{R_f}{R_2}\,V_2 + \frac{R_f}{R_3}\,V_3 + \frac{R_f}{R_4}\,V_4
\tag{5.23}
$$

Cada entrada vale 0 o 1 V según su bit.
Si $R_2 = 2R_1$, $R_3 = 4R_1$ y $R_4 = 8R_1$, cada bit pesa la mitad que el anterior: $V_1$ es el **bit más significativo** (MSB) y $V_4$ el **menos significativo** (LSB).

En general, con $n$ bits, resistores $R_k = 2^{k-1} R_1$ y entradas $V_k = b_k V_{\text{ref}}$ (el bit $b_k$ vale 0 o 1 y $V_{\text{ref}}$ es la tensión del nivel alto), (5.23) queda

$$
-V_o = \frac{R_f}{R_1}\,V_{\text{ref}} \sum_{k=1}^{n} \frac{b_k}{2^{k-1}}
= \frac{R_f}{R_n}\,V_{\text{ref}} \sum_{k=1}^{n} b_k\,2^{n-k}
= \frac{R_f}{R_n}\,V_{\text{ref}}\;N
$$

La segunda forma se obtiene sacando el factor $1/2^{n-1}$, que convierte $R_1$ en $R_n = 2^{n-1}R_1$; la suma que queda es el número entero $N$ que la palabra representa en binario.
La salida es entonces proporcional a $N$: cada unidad vale un **escalón** $(R_f/R_n)\,V_{\text{ref}}$, el aporte del LSB, y el valor máximo, con todos los bits en 1, es $2^n - 1$ escalones.

### Ejemplo 5.12 del libro: un CDA de cuatro bits

En el ejemplo 5.12 (pp. 196–197), el circuito de la figura 5.36b) tiene $R_f = R_1 = 10\,\text{k}\Omega$, $R_2 = 20\,\text{k}\Omega$, $R_3 = 40\,\text{k}\Omega$ y $R_4 = 80\,\text{k}\Omega$, con niveles de 0 y 1 V; se pide la salida analógica de las dieciséis palabras, de 0000 a 1111.

![Figura 5.36 para el ejemplo 5.12: a) bloque de un CDA de cuatro bits; b) las tensiones de bit V1 (MSB) a V4 (LSB) llegan por R1 a R4 a la entrada inversora de un amplificador con retroalimentación Rf, entrada no inversora a tierra y salida Vo.](img/cap05/fig-5-36.png)

*Planteo.*
El circuito es un sumador inversor de cuatro entradas: la entrada inversora es una tierra virtual y cada bit en 1 inyecta en ella una corriente $1\,\text{V}/R_k$ que no depende de los demás bits.
Basta calcular el peso de cada bit y sumar los de los bits que valen 1; no hace falta resolver dieciséis circuitos.

*Ecuaciones.*
Pesos $R_f/R_k$ en (5.23):

$$
\frac{10}{10} = 1, \qquad \frac{10}{20} = 0.5, \qquad \frac{10}{40} = 0.25, \qquad \frac{10}{80} = 0.125
$$

$$
-V_o = V_1 + 0.5\,V_2 + 0.25\,V_3 + 0.125\,V_4
$$

Con la forma general, el escalón es $(R_f/R_4) \cdot 1\,\text{V} = 0.125\,\text{V}$ y $-V_o = 0.125\,\text{V} \times N$.

*Solución.*

| Palabra $[V_1V_2V_3V_4]$ | $N$ | $-V_o$ (V) | Palabra $[V_1V_2V_3V_4]$ | $N$ | $-V_o$ (V) |
|:--|:--|:--|:--|:--|:--|
| 0000 | 0 | 0 | 1000 | 8 | 1.0 |
| 0001 | 1 | 0.125 | 1001 | 9 | 1.125 |
| 0010 | 2 | 0.25 | 1010 | 10 | 1.25 |
| 0011 | 3 | 0.375 | 1011 | 11 | 1.375 |
| 0100 | 4 | 0.5 | 1100 | 12 | 1.5 |
| 0101 | 5 | 0.625 | 1101 | 13 | 1.625 |
| 0110 | 6 | 0.75 | 1110 | 14 | 1.75 |
| 0111 | 7 | 0.875 | 1111 | 15 | 1.875 |

La salida sube en escalones de 0.125 V, desde 0 hasta $1 + 0.5 + 0.25 + 0.125 = 1.875\,\text{V}$, que son $2^4 - 1 = 15$ escalones.
El libro tabula $-V_o$: la salida real es negativa, porque el sumador invierte.

*Verificación.*
Una palabra, por las corrientes: en 1011 los bits 1, 3 y 4 valen 1 e inyectan $1\,\text{V}/10\,\text{k}\Omega = 100\,\mu\text{A}$, $1\,\text{V}/40\,\text{k}\Omega = 25\,\mu\text{A}$ y $1\,\text{V}/80\,\text{k}\Omega = 12.5\,\mu\text{A}$.
La suma, $137.5\,\mu\text{A}$, atraviesa $R_f$ y deja la salida en $-10\,\text{k}\Omega \cdot 137.5\,\mu\text{A} = -1.375\,\text{V}$, que es $0.125 \cdot 11$.
El análisis nodal del circuito completo, repetido para las dieciséis palabras, da en todas $-V_o = 0.125\,N$.

??? example "Código del ejemplo 5.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_12.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_12.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_12.m"
        ```

!!! warning "Errata del libro"
    P. 196, dice «Ejemplo 4.12» en el rótulo del ejemplo del CDA; debe decir «Ejemplo 5.12», porque sigue al ejemplo 5.11 del mismo capítulo.

!!! warning "Errata del libro"
    P. 196, dice que «la entrada $V_1$ es el bit menos significativo»; debe decir $V_4$, porque así lo marca la figura 5.36b), donde $V_1$ es el MSB y $V_4$ el LSB.

#### Problema de práctica 5.12: un CDA de tres bits

Para el CDA de tres bits de la figura 5.37 (p. 198) se pide $|V_o|$ con las palabras $[V_1V_2V_3] = [010]$ y $[110]$, y las palabras que dan $|V_o| = 1.25\,\text{V}$ y $|V_o| = 1.75\,\text{V}$.
Respuesta del libro: 0.5 V, 1.5 V, [101] y [111].

![Circuito del problema de práctica 5.12: las entradas v1, v2 y v3 llegan por 10 kΩ, 20 kΩ y 40 kΩ a la entrada inversora de un amplificador con 10 kΩ de retroalimentación y la entrada no inversora a tierra; la salida es vo.](img/cap05/fig-5-37.png)

*Planteo.*
Es un sumador inversor de tres entradas con pesos en potencias de 2, como el del ejemplo 5.12.
El enunciado no da el nivel de un bit en 1; se toma 1 V, el del ejemplo 5.12, que es el que reproducen las respuestas del libro.
Las dos últimas preguntas recorren la conversión en el otro sentido: de la tensión a la palabra.

*Ecuaciones.*
Pesos $R_f/R_k$ en (5.23): $10/10 = 1$, $10/20 = 0.5$ y $10/40 = 0.25$, de modo que

$$
|V_o| = V_1 + 0.5\,V_2 + 0.25\,V_3 = 0.25\,\text{V} \times N
$$

donde $N$ es el número que la palabra representa en binario.

*Solución.*
a) $[010]$: $N = 2$ y $|V_o| = 0.5\,\text{V}$.
b) $[110]$: $N = 6$ y $|V_o| = 1.5\,\text{V}$.
c) $1.25/0.25 = 5$, que en binario es $[101]$.
d) $1.75/0.25 = 7$, que es $[111]$, la palabra de salida máxima.

*Verificación.*
Por las corrientes, con la palabra $[101]$: los bits 1 y 3 inyectan $1\,\text{V}/10\,\text{k}\Omega = 100\,\mu\text{A}$ y $1\,\text{V}/40\,\text{k}\Omega = 25\,\mu\text{A}$, que recorren los 10 kΩ de retroalimentación y dejan la salida en $-10\,\text{k}\Omega \cdot 125\,\mu\text{A} = -1.25\,\text{V}$.
La simulación de las cuatro palabras da 0.5, 1.5, 1.25 y 1.75 V.
Con tres bits sólo hay ocho salidas, de 0 a 1.75 V en escalones de 0.25 V: una tensión de 1.3 V no tiene palabra exacta.

??? example "Código del problema de práctica 5.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_12.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_12.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_12.m"
        ```

### Resolución y tolerancia de la escalera ponderada

Ninguna tensión entre dos escalones se puede representar: con el convertidor del ejemplo, una tensión de 1.06 V sólo se aproxima con 1.000 V o con 1.125 V.
Esa **resolución** finita es el límite de toda conversión, y se mejora sólo agregando bits: cada bit más divide el escalón por dos.

La escalera ponderada tiene un problema de fabricación: con $n$ bits, los resistores van de $R$ a $2^{n-1}R$ (2048 a 1 para 12 bits), y el del MSB debe ser tan preciso que su error no supere medio escalón.
El aporte del MSB es de $2^{n-1}$ escalones; si su resistor tiene un error relativo $\varepsilon$, ese aporte se desvía en $\varepsilon\,2^{n-1}$ escalones, y la condición de medio escalón es

$$
\varepsilon\,2^{n-1} < \frac{1}{2}
\quad\Rightarrow\quad
\varepsilon < \frac{1}{2^{n}}
$$

Para 4 bits basta un resistor de 6.25 %; para 8 bits hace falta 0.39 %, y para 12 bits, 0.024 % (cálculo propio).
Por eso los convertidores reales usan la escalera **R-2R**, que tiene sólo dos valores de resistencia (problema 5.84 del libro).

### 5.10.2 Amplificadores para instrumentación

El amplificador de diferencia de la sección 5.7 tiene tres defectos: resistencias de entrada finitas y distintas, una ganancia que exige cambiar dos resistores apareados a la vez, y un rechazo de modo común limitado por el apareamiento.
El **amplificador para instrumentación** (AI; el libro también lo llama amplificador para instrumentos o de instrumentación, el nombre más común) los corrige anteponiendo dos amplificadores no inversores.

![Amplificador de instrumentación: a) las entradas v1 (inversora) y v2 (no inversora) van a las entradas + de los amplificadores 1 y 2; cada uno tiene un resistor R de su salida a su entrada inversora, y entre las dos entradas inversoras se conecta un resistor externo RG de ajuste de ganancia; las salidas alimentan un amplificador de diferencia (amplificador 3) de cuatro resistores R, cuya salida es vo; b) símbolo esquemático con RG entre dos terminales.](img/cap05/fig-5-38.png)

*Funcionamiento (figura 5.38a).*
Las entradas inversoras de los amplificadores 1 y 2 siguen a $v_1$ y $v_2$, así que el resistor $R_G$ tiene $v_1 - v_2$ entre sus extremos y lleva la corriente $(v_1 - v_2)/R_G$.
Esa corriente no puede entrar a los amplificadores: recorre en serie el resistor $R$ de arriba, $R_G$ y el $R$ de abajo, de modo que entre las dos salidas hay

$$
v_{o1} - v_{o2} = \left(1 + \frac{2R}{R_G}\right)(v_1 - v_2)
$$

Si en cambio $v_1 = v_2 = v_{\text{cm}}$, por $R_G$ no circula corriente y las dos salidas reproducen $v_{\text{cm}}$: la primera etapa amplifica la diferencia y deja pasar el modo común con ganancia 1.
La etapa final, un restador de cuatro resistores iguales, quita el modo común y entrega

$$
v_o = A_v\,(v_2 - v_1)
\tag{5.24}
$$

$$
A_v = 1 + \frac{2R}{R_G}
\tag{5.25}
$$

Las tres propiedades por las que el AI se usa en las mediciones:

1. la ganancia se ajusta con **un solo resistor**, $R_G$, sin modificar los resistores apareados;
2. cada señal llega a la entrada $+$ de un amplificador no inversor, así que la fuente ve una resistencia muy grande, la misma de los dos lados, y elegir otro $R_G$ no la modifica;
3. rechaza el modo común, y mejor que un amplificador de diferencia con los mismos resistores, porque la ganancia está en la primera etapa, que no amplifica el modo común.

Se fabrica en una sola cápsula con los resistores internos ajustados; el libro cita el LH0036, cuya ganancia va de 1 a 1000 con $R_G$ entre 100 Ω y 10 kΩ.
Los dos extremos de (5.25) ayudan a recordarla: sin resistor externo ($R_G = \infty$) no circula corriente por los resistores $R$, los dos amplificadores de entrada son seguidores y la ganancia es 1; cuanto menor es $R_G$, mayor es la corriente que la diferencia de entrada hace circular y mayor la ganancia.

### Ejemplo 5.8 del libro: la ganancia del amplificador de instrumentación

En el ejemplo 5.8 (pp. 189–190) se pide demostrar que la salida del circuito de tres amplificadores de la figura 5.26 es $v_o = \dfrac{R_2}{R_1}\left(1 + \dfrac{2R_3}{R_4}\right)(v_2 - v_1)$.
Es el amplificador de la figura 5.38 con un resistor distinto en cada lugar: $R_4$ es el resistor central, que allí se llama $R_G$.

![Amplificador de instrumentación del ejemplo 5.8: amplificadores A1 y A2 con entradas v1 y v2; entre sus salidas vo1 y vo2, la serie R3, R4, R3, con las entradas inversoras de A1 y A2 en los nodos va y vb; la corriente i recorre la serie; A3 es un amplificador de diferencia con resistores R1 y R2.](img/cap05/fig-5-26.png)

*Planteo.*
El circuito se separa en dos etapas en cascada.
La segunda, A3, es un amplificador de diferencia cuyos resistores cumplen (5.19), porque usa el mismo par $R_1$, $R_2$ en los dos lados: su salida depende sólo de $v_{o2} - v_{o1}$.
La primera, A1 y A2, se resuelve con las dos reglas: las incógnitas son las salidas $v_{o1}$ y $v_{o2}$ y la corriente $i$ de la serie $R_3$–$R_4$–$R_3$, tomada de arriba hacia abajo, del nodo $a$ al nodo $b$.
Los resistores $R_1$ de A3 toman corriente de las salidas de A1 y A2, pero una salida ideal entrega la corriente necesaria sin cambiar su tensión: la segunda etapa no altera la primera.

*Ecuaciones.*
Regla 2 en A1 y A2, cuyas entradas $+$ reciben $v_1$ y $v_2$:

$$
v_a = v_1, \qquad v_b = v_2
$$

Corriente del resistor central:

$$
i = \frac{v_a - v_b}{R_4} = \frac{v_1 - v_2}{R_4}
$$

Por la regla 1 las entradas inversoras no toman corriente, de modo que la misma $i$ recorre el $R_3$ de arriba (de $v_{o1}$ al nodo $a$) y el de abajo (del nodo $b$ a $v_{o2}$):

$$
v_{o1} = v_a + R_3\,i, \qquad v_{o2} = v_b - R_3\,i
$$

Etapa de diferencia, con (5.20):

$$
v_o = \frac{R_2}{R_1}\,(v_{o2} - v_{o1})
$$

*Solución.*
Al restar las dos salidas de la primera etapa y reemplazar $i$:

$$
v_{o1} - v_{o2} = (v_1 - v_2) + 2R_3\,i = \left(1 + \frac{2R_3}{R_4}\right)(v_1 - v_2)
$$

Es la tensión de la serie completa, $i\,(2R_3 + R_4)$, como escribe el libro.
Al sustituir en la ecuación de A3, el cambio de signo pasa a la diferencia de entradas:

$$
v_o = \frac{R_2}{R_1}\left(1 + \frac{2R_3}{R_4}\right)(v_2 - v_1)
$$

Con $R_1 = R_2$, $R_3 = R$ y $R_4 = R_G$ se obtienen (5.24) y (5.25).

*Verificación.*
Con valores (datos supuestos, los del código de este ejemplo): $R_1 = 10\,\text{k}\Omega$, $R_2 = 20\,\text{k}\Omega$, $R_3 = 10\,\text{k}\Omega$, $R_4 = 2\,\text{k}\Omega$, $v_1 = 1\,\text{V}$ y $v_2 = 1.1\,\text{V}$.
La fórmula da $2 \cdot 11 \cdot 0.1 = 2.2\,\text{V}$.
Paso a paso: $i = (1 - 1.1)/2\,\text{k}\Omega = -50\,\mu\text{A}$ (la corriente va de abajo hacia arriba), $v_{o1} = 1 - 0.5 = 0.5\,\text{V}$, $v_{o2} = 1.1 + 0.5 = 1.6\,\text{V}$ y $v_o = 2\,(1.6 - 0.5) = 2.2\,\text{V}$.
El análisis nodal del circuito completo, con los tres amplificadores a la vez, da las mismas tres tensiones.
Con las dos entradas a 1 V, las salidas intermedias quedan en 1 V y $v_o = 0$; con 3 V y 3.1 V, $v_{o1} = 2.5\,\text{V}$, $v_{o2} = 3.6\,\text{V}$ y otra vez $v_o = 2.2\,\text{V}$: el modo común pasa por la primera etapa con ganancia 1 y la segunda lo quita.

??? example "Código del ejemplo 5.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_8.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_8.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_8.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 5.8, p. 190, dice «y $v_o = v_1$, $v_b = v_2$»; debe decir $v_a = v_1$, $v_b = v_2$, porque son las entradas inversoras de A1 y A2 las que siguen a las tensiones de entrada.

#### Problema de práctica 5.8: un amplificador para instrumentos con seguidores

Se pide $i_o$ en el circuito de la figura 5.27 (p. 190): dos seguidores toman 8.00 V y 8.01 V, y un amplificador de diferencia con 20 kΩ y 40 kΩ en cada lado alimenta una carga de 10 kΩ.
Respuesta del libro: 2 µA.

![Circuito del problema de práctica 5.8: la entrada de 8.00 V va a la entrada no inversora de un seguidor y la de 8.01 V a la de otro; la salida del primero llega por 20 kΩ a la entrada inversora de un tercer amplificador, que tiene 40 kΩ de esa entrada a su salida; la salida del segundo llega por 20 kΩ a la entrada no inversora, que va a tierra por 40 kΩ; la carga de 10 kΩ va de la salida a tierra y la corriente io baja por ella.](img/cap05/fig-5-27.png)

*Planteo.*
Los seguidores reproducen las dos tensiones sin tomar corriente de las fuentes.
La etapa final es un amplificador de diferencia que cumple (5.19), porque los dos lados tienen el mismo par de 20 kΩ y 40 kΩ; su ganancia es $40/20 = 2$.
La corriente pedida es la de la carga.

*Ecuaciones.*

$$
v_o = \frac{40}{20}\,(8.01 - 8.00),
\qquad
i_o = \frac{v_o}{10\,\text{k}\Omega}
$$

*Solución.*
$v_o = 2 \cdot 10\,\text{mV} = 20\,\text{mV}$ e $i_o = 20\,\text{mV}/10\,\text{k}\Omega = 2\,\mu\text{A}$.
Los 8 V comunes a las dos entradas no aparecen en la salida.

*Verificación.*
Las tensiones internas del análisis nodal: la entrada no inversora del tercer amplificador queda en $8.01 \cdot 40/60 = 5.34\,\text{V}$, y la inversora también.
Por el resistor de 20 kΩ del lado inversor llegan $(8 - 5.34)/20\,\text{k}\Omega = 133\,\mu\text{A}$, que siguen por el de 40 kΩ y lo dejan con $40\,\text{k}\Omega \cdot 133\,\mu\text{A} = 5.32\,\text{V}$: $v_o = 5.34 - 5.32 = 0.02\,\text{V}$, el valor anterior.
El resultado es la diferencia de dos tensiones de unos 5 V: si (5.19) se apartara en 0.1 %, $|A_{\text{cm}}| \approx 2 \cdot 0.001/3$ y los 8 V de modo común moverían la salida unos 5 mV, la cuarta parte de la señal (sección 5.7).

??? example "Código del problema de práctica 5.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_8.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_8.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_8.m"
        ```

### Ejemplo 5.13 del libro: un AI con ganancia 41

En el ejemplo 5.13 (p. 199), el amplificador de instrumentación de la figura 5.38 tiene $R = 10\,\text{k}\Omega$ y $R_G = 500\,\Omega$, y recibe $v_1 = 2.011\,\text{V}$ y $v_2 = 2.017\,\text{V}$; se piden la ganancia y la salida.

![Figura 5.38 para el ejemplo 5.13: a) las entradas v1 y v2 van a las entradas + de los amplificadores 1 y 2, cada uno con un resistor R de su salida a su entrada inversora y RG entre las dos entradas inversoras; el amplificador 3, con cuatro resistores R, entrega vo; b) símbolo esquemático.](img/cap05/fig-5-38.png)

*Planteo.*
Las dos entradas tienen una parte común grande, $v_{\text{cm}} = (2.011 + 2.017)/2 = 2.014\,\text{V}$, y una diferencia pequeña, $v_2 - v_1 = 6\,\text{mV}$.
La ganancia se obtiene de (5.25) y la salida de (5.24); las tensiones internas, que el libro no calcula, se obtienen como en el ejemplo 5.8 y sirven para verificar el resultado y la saturación.

*Ecuaciones.*

$$
A_v = 1 + \frac{2R}{R_G},
\qquad
v_o = A_v\,(v_2 - v_1)
$$

$$
i = \frac{v_1 - v_2}{R_G},
\qquad
v_{o1} = v_1 + R\,i,
\qquad
v_{o2} = v_2 - R\,i
$$

*Solución.*

$$
A_v = 1 + \frac{2 \cdot 10\,000}{500} = 41,
\qquad
v_o = 41 \cdot 6\,\text{mV} = 246\,\text{mV}
$$

Los 2 V comunes a las dos entradas no aparecen en la salida.

*Verificación.*
Por $R_G$ circula $i = -6\,\text{mV}/500\,\Omega = -12\,\mu\text{A}$, que produce $10\,\text{k}\Omega \cdot 12\,\mu\text{A} = 0.12\,\text{V}$ en cada resistor $R$ de la primera etapa:

$$
v_{o1} = 2.011 - 0.12 = 1.891\,\text{V},
\qquad
v_{o2} = 2.017 + 0.12 = 2.137\,\text{V}
$$

La etapa final, de ganancia 1, entrega $v_{o2} - v_{o1} = 0.246\,\text{V}$.
El promedio de las dos salidas intermedias es $2.014\,\text{V}$, el modo común de entrada sin amplificar, y ninguna se acerca a la alimentación.
El análisis nodal del circuito completo da los mismos valores, y con las entradas en 0.011 V y 0.017 V (la misma diferencia, sin la parte común) la salida sigue siendo 246 mV.

??? example "Código del ejemplo 5.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/ejemplo_5_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_13.py"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_13.m"
        --8<-- "src/course/apuntes/cap05/ejemplo_5_13.m"
        ```

#### Problema de práctica 5.13: la resistencia de ajuste para una ganancia de 142

Se pide el valor de $R_G$ que da una ganancia de 142 en el amplificador de instrumentación de la figura 5.38 con $R = 25\,\text{k}\Omega$ (p. 199).
Respuesta del libro: 354.6 Ω.

![Amplificador de instrumentación de la figura 5.38, el del problema de práctica 5.13: las entradas v1 y v2 van a las entradas + de los amplificadores 1 y 2, cada uno con un resistor R de su salida a su entrada inversora y RG entre las dos entradas inversoras; el amplificador 3, con cuatro resistores R, entrega vo; b) símbolo esquemático.](img/cap05/fig-5-38.png)

*Planteo.*
Es el problema inverso del ejemplo 5.13: se conoce la ganancia y se despeja de (5.25) el resistor de ajuste.

*Ecuaciones.*

$$
A_v = 1 + \frac{2R}{R_G}
\quad\Rightarrow\quad
R_G = \frac{2R}{A_v - 1}
$$

*Solución.*

$$
R_G = \frac{2 \cdot 25\,000}{142 - 1} = \frac{50\,000}{141} = 354.61\,\Omega
$$

*Verificación.*
Se resuelve el circuito completo con ese $R_G$ y entradas de prueba $v_1 = 1\,\text{V}$ y $v_2 = 1.001\,\text{V}$ (datos supuestos).
Por $R_G$ circulan $1\,\text{mV}/354.61\,\Omega = 2.82\,\mu\text{A}$, que producen $25\,\text{k}\Omega \cdot 2.82\,\mu\text{A} = 70.5\,\text{mV}$ en cada resistor $R$: $v_{o1} = 1 - 0.0705 = 0.9295\,\text{V}$ y $v_{o2} = 1.001 + 0.0705 = 1.0715\,\text{V}$.
La etapa final entrega $v_{o2} - v_{o1} = 0.142\,\text{V}$, es decir, $A_v = 0.142/0.001 = 142$; la simulación da el mismo valor.

??? example "Código del problema de práctica 5.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_5_13.py"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_5_13.m"
        --8<-- "src/course/apuntes/cap05/problema_de_practica_5_13.m"
        ```

### Ejemplo propio 5.8: el shunt medido con un amplificador de instrumentación

Se repite la medición del shunt del ejemplo propio 5.5 (75 mV a 100 A, terminales a 2 V de la tierra de la electrónica), ahora con un AI de resistores internos $R = 25\,\text{k}\Omega$.
Además, los conductores que llevan la señal desde el shunt, con sus resistores de protección de entrada, suman 50 Ω en un lado y 20 Ω en el otro.

- a) Elegir $R_G$ para una ganancia de 40 y calcular las salidas de las tres etapas a corriente nominal.
- b) Calcular el efecto de los conductores, con el AI y con el amplificador de diferencia del ejemplo propio 5.5.
- c) Comparar el rechazo de modo común si la etapa final tiene uno de sus resistores 1 % bajo.

![Esquema propio del ejemplo: el mismo shunt de 0.75 mΩ, con la corriente de 100 A que sube de v2 a v1 y la fuente de 2 V entre tierra y v1 (el + hacia v1). v1 llega por el conductor de 50 Ω a la entrada no inversora del amplificador 1; v2, por el de 20 Ω, a la del amplificador 2. Cada uno tiene un resistor R de su salida (vo1 y vo2) a su entrada inversora, y RG = 1282 Ω une las dos entradas inversoras. La etapa final, el amplificador 3, es un restador de cuatro resistores R: vo1 entra por la entrada inversora, vo2 por la no inversora, y la salida es vo. Al pie: R = 25 kΩ, resistores internos del AI.](img/cap05/esquema-shunt-ai.png)

*Planteo.*
$R_G$ se despeja de (5.25), y las tensiones internas se obtienen como en el ejemplo 5.13.
Para los conductores importa una sola propiedad: si por ellos circula corriente o no.
El desapareamiento de la etapa final se trata como en el ejemplo propio 5.5, ahora con ganancia 1 en esa etapa.

*a) Ganancia y tensiones internas.*
De (5.25), $R_G = 2R/(A_v - 1) = 50\,000/39 = 1282\,\Omega$.
Por $R_G$ circula $(v_1 - v_2)/R_G = -0.075/1282 = -58.5\,\mu\text{A}$, y cada resistor $R$ tiene $25\,\text{k}\Omega \cdot 58.5\,\mu\text{A} = 1.4625\,\text{V}$:

$$
v_{o1} = 2 - 1.4625 = 0.5375\,\text{V},
\qquad
v_{o2} = 2.075 + 1.4625 = 3.5375\,\text{V},
\qquad
v_o = v_{o2} - v_{o1} = 3.000\,\text{V}
$$

Las salidas intermedias llevan el modo común **más** la diferencia amplificada; son las que se deben verificar para evitar la saturación, y aquí están lejos del límite.

*b) Resistencia de los conductores.*
Las entradas del AI no toman corriente, así que por los conductores no circula corriente y no hay caída en ellos: la salida sigue siendo 3.000 V con 50 Ω, con 20 Ω o con cualquier otro valor.
Con el modelo del 741 en los tres amplificadores la salida es 2.99937 V, con o sin conductores (el $-0.02\,\%$ es el efecto de la ganancia finita en la primera etapa, cuya ganancia de lazo es $A/40 = 5000$).

En el amplificador de diferencia del ejemplo propio 5.5, en cambio, los conductores quedan en serie con los resistores de entrada: $R_1$ pasa a 5050 Ω y $R_3$ a 5020 Ω.
La ganancia baja y (5.19) deja de cumplirse: la salida cae a 2.9823 V ($-0.59\,\%$) y el modo común solo produce 11.6 mV, unos 0.39 A de error.

*c) Un resistor 1 % bajo en la etapa final.*
La etapa final tiene ganancia 1, así que el mismo desapareamiento produce $\lvert A_{\text{cm}}\rvert \approx 0.01/2 = 0.005$ (calculado: $-0.00503$), la mitad que en el amplificador de diferencia de ganancia 40, mientras que la ganancia diferencial sigue siendo 40.
La CMRR sube de 72.2 dB a 78.0 dB, y el error por los 2 V de modo común baja de 19.7 mV a 10.1 mV.

*Verificación.*
Los tres casos se resolvieron por análisis nodal modificado con el circuito completo (dos fuentes, conductores, siete resistores y tres amplificadores), con amplificadores ideales y con el modelo del 741.
La simulación en ngspice da $v_{o1} = 0.5375\,\text{V}$, $v_{o2} = 3.5375\,\text{V}$ y $v_o = 3.000\,\text{V}$; 2.99937 V con el 741; 2.9823 V y 11.59 mV en el amplificador de diferencia con conductores; y $-10.05\,\text{mV}$ de modo común con el resistor 1 % bajo.

??? example "Código del ejemplo propio 5.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap05/propio_5_8.cir"
        ```

    === "Python"

        ```python title="propio_5_8.py"
        --8<-- "src/course/apuntes/cap05/propio_5_8.py"
        ```

    === "Octave"

        ```matlab title="propio_5_8.m"
        --8<-- "src/course/apuntes/cap05/propio_5_8.m"
        ```


### Dónde está todo esto en una red eléctrica

La entrada analógica de un relé de protección, de un medidor de energía o de una unidad de medición fasorial encadena casi todos los bloques del capítulo:

```mermaid
flowchart LR
    R[Red de potencia:<br/>kA y kV] --> T[TC y TT:<br/>5 A, 110 V]
    T --> X[Transformadores<br/>auxiliares del equipo:<br/>mA y V]
    X --> B[Resistor de carga<br/>o divisor]
    B --> A[Amplificadores:<br/>diferencia o AI,<br/>dos ganancias]
    A --> F[Filtro<br/>antisolapamiento<br/>capítulo 6]
    F --> D[Conversor<br/>analógico-digital]
    D --> P[Algoritmos de<br/>protección y medición]
```

- Los **TC y TT** llevan las magnitudes de la red a valores normalizados y separan galvánicamente la alta tensión de la electrónica.
- Los **transformadores auxiliares y los resistores de carga** convierten esas señales en tensiones de pocos voltios, como en el ejemplo propio 5.7.
- Los **amplificadores** (de diferencia o de instrumentación) restan el modo común que traen los cables desde el patio de la subestación, y dan dos rangos: uno preciso para la carga normal y otro amplio para las fallas.
- Las **sumas** de fases (tensión y corriente residual) se hacen con sumadores analógicos, como en el ejemplo propio 5.3, o numéricamente después del conversor.
- En los sistemas de cd de las subestaciones (baterías, cargadores) las corrientes se miden con **shunts y amplificadores de instrumentación**, como en los ejemplos propios 5.5 y 5.8.

Cuando la diferencia de potencial entre el sensor y la electrónica es de cientos de voltios, el AI no es suficiente: se requieren **amplificadores de aislamiento**, que transmiten la señal a través de una barrera (óptica, magnética o capacitiva).
El libro los menciona entre las aplicaciones de los AI.

*Libro: sección 5.10, ecuaciones (5.23)–(5.25), tabla 5.2, figuras 5.36–5.39, ejemplos 5.8, 5.12 y 5.13, pp. 189–190 y 196–199.*

## 5.11 Resumen

| Circuito o idea | Relación | Libro |
|:--|:--|:--|
| Modelo del amplificador | $R_i$ entre entradas, fuente $A\,v_d$ en serie con $R_o$; $v_d = v_2 - v_1$ | (5.2), (5.3) |
| Límite lineal | $-V_{CC} \le v_o \le V_{CC}$ | (5.4) |
| Ganancia de lazo cerrado con $A$ finita | ideal $\times\,1/(1 + 1/(A\beta))$, $\beta$ = fracción de la salida que vuelve a la entrada $-$ | 5.2 |
| Amplificador ideal | $i_1 = i_2 = 0$; $v_1 = v_2$ (sólo con retroalimentación negativa) | (5.5)–(5.7) |
| Inversor | $v_o = -(R_f/R_1)\,v_i$; resistencia de entrada $R_1$ | (5.9) |
| Transresistencia | $v_o = -R_f\,i_s$ | 5.4 |
| No inversor | $v_o = (1 + R_f/R_1)\,v_i$; resistencia de entrada infinita | (5.11) |
| Seguidor | $v_o = v_i$ | (5.12) |
| Sumador | $v_o = -\sum_k (R_f/R_k)\,v_k$ | (5.15) |
| Diferencia | $v_o = (R_2/R_1)(v_2 - v_1)$ si $R_1/R_2 = R_3/R_4$ | (5.18)–(5.20) |
| Rechazo de modo común | $\text{CMRR} = \lvert A_d/A_{\text{cm}}\rvert \approx (1 + G)/\delta$ | 5.7 |
| Cascada | $A = A_1 A_2 A_3$; revisar la saturación en cada etapa | (5.22) |
| CDA ponderado | $-V_o = \sum_k (R_f/R_k)\,V_k$, $R_k = 2^{k-1}R_1$ | (5.23) |
| Amplificador de instrumentación | $v_o = (1 + 2R/R_G)(v_2 - v_1)$ | (5.24), (5.25) |

Ideas que conviene retener:

- Visto desde sus terminales, el componente equivale a una fuente controlada de ganancia muy grande; sin lazo de retroalimentación, unos microvoltios de entrada lo saturan.
- La retroalimentación negativa cambia esa ganancia imprecisa por otra fijada por resistores, con un error del orden de $1/(A\beta)$ (partes por millón con un 741).
- Con el modelo ideal, todo circuito se resuelve con análisis nodal más dos reglas: no entra corriente por las entradas y las entradas están a la misma tensión. La corriente de salida es una incógnita más.
- Cada configuración se elige por su resistencia de entrada tanto como por su ganancia: el inversor carga a la fuente con $R_1$; el no inversor, el seguidor y el amplificador de instrumentación no la cargan.
- En una medición real, la señal útil es diferencial y está superpuesta a un modo común; el apareamiento de los resistores y la resistencia de los conductores determinan qué parte de ese modo común pasa a la salida.
- Toda solución con amplificadores ideales se completa comprobando que ninguna salida, intermedia o final, supere la alimentación.

## Para practicar

Problemas del libro (pp. 202–213), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 5.2 Amplificadores operacionales | [5.2](../respuestas/cap05-amplificadores-operacionales.md#p5-2), [5.5](../respuestas/cap05-amplificadores-operacionales.md#p5-5), [5.7](../respuestas/cap05-amplificadores-operacionales.md#p5-7) | 5.1 a 5.7 |
| 5.3 Amplificador ideal | [5.8](../respuestas/cap05-amplificadores-operacionales.md#p5-8), [5.10](../respuestas/cap05-amplificadores-operacionales.md#p5-10), [5.13](../respuestas/cap05-amplificadores-operacionales.md#p5-13) | 5.8 a 5.14 |
| 5.4 Amplificador inversor | [5.15](../respuestas/cap05-amplificadores-operacionales.md#p5-15), [5.17](../respuestas/cap05-amplificadores-operacionales.md#p5-17), [5.22](../respuestas/cap05-amplificadores-operacionales.md#p5-22) | 5.15 a 5.24 |
| 5.5 Amplificador no inversor | [5.25](../respuestas/cap05-amplificadores-operacionales.md#p5-25), [5.28](../respuestas/cap05-amplificadores-operacionales.md#p5-28), [5.30](../respuestas/cap05-amplificadores-operacionales.md#p5-30), [5.35](../respuestas/cap05-amplificadores-operacionales.md#p5-35) | 5.25 a 5.36 |
| 5.6 Amplificador sumador | [5.37](../respuestas/cap05-amplificadores-operacionales.md#p5-37), [5.39](../respuestas/cap05-amplificadores-operacionales.md#p5-39), [5.41](../respuestas/cap05-amplificadores-operacionales.md#p5-41) | 5.37 a 5.46 |
| 5.7 Amplificador diferencial | [5.47](../respuestas/cap05-amplificadores-operacionales.md#p5-47), [5.48](../respuestas/cap05-amplificadores-operacionales.md#p5-48), [5.49](../respuestas/cap05-amplificadores-operacionales.md#p5-49) | 5.47 a 5.53 |
| 5.8 Cascada | [5.54](../respuestas/cap05-amplificadores-operacionales.md#p5-54), [5.57](../respuestas/cap05-amplificadores-operacionales.md#p5-57), [5.61](../respuestas/cap05-amplificadores-operacionales.md#p5-61) | 5.54 a 5.74 |
| 5.9 PSpice | [5.75](../respuestas/cap05-amplificadores-operacionales.md#p5-75), [5.78](../respuestas/cap05-amplificadores-operacionales.md#p5-78) | 5.75 a 5.81 |
| 5.10 Aplicaciones | [5.82](../respuestas/cap05-amplificadores-operacionales.md#p5-82), [5.86](../respuestas/cap05-amplificadores-operacionales.md#p5-86), [5.87](../respuestas/cap05-amplificadores-operacionales.md#p5-87) | 5.82 a 5.88 |
| Problemas de mayor extensión | [5.89](../respuestas/cap05-amplificadores-operacionales.md#p5-89), [5.91](../respuestas/cap05-amplificadores-operacionales.md#p5-91) | 5.89 a 5.93 |

Los problemas 5.5 a 5.7 piden el modelo de ganancia finita: conviene resolverlos con la matriz nodal del ejemplo 5.1 y comparar con el resultado ideal.
Los problemas de la sección 5.9 se pueden hacer en ngspice con el subcircuito de estos apuntes en lugar de los macromodelos de PSpice.
Los problemas con asterisco (5.18, 5.52, 5.53, 5.84, 5.88, 5.93) son los que el libro señala como de mayor dificultad; el 5.84 es la escalera R-2R y el 5.88, un amplificador de instrumentación alimentado por un puente.
Las preguntas de repaso de la p. 201 sirven como autoevaluación rápida.
