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
Para ver cuánto depende de $A$, conviene resolver un caso con $R_i = \infty$ y $R_o = 0$ pero $A$ finita.
En el inversor de la figura 5.6a), con resistor de entrada $R_1$ y de retroalimentación $R_f$, la LCK en la entrada inversora y la ecuación de la fuente, $v_o = -A v_1$, dan (cálculo propio):

$$
\frac{v_o}{v_s} = -\frac{R_f}{R_1}\;\frac{1}{1 + \dfrac{1}{A\beta}},
\qquad
\beta = \frac{R_1}{R_1 + R_f}
$$

$\beta$ es la fracción de la salida que el divisor $R_f$–$R_1$ devuelve a la entrada y $A\beta$ es la **ganancia de lazo**.
Mientras $A\beta \gg 1$, el segundo factor vale casi 1 y la ganancia queda fijada por el cociente de dos resistores.
Si $A$ se duplica o se reduce a la mitad (cambia con la temperatura, con el lote de fabricación y con la frecuencia), la ganancia de lazo cerrado cambia en una fracción del orden de $1/(A\beta)$.
Esa es la razón de que los amplificadores operacionales se usen siempre con retroalimentación: se cambia ganancia sobrante por precisión.

### Ejemplo 5.1 del libro: inversor con el modelo de ganancia finita

En el ejemplo 5.1 (pp. 178–179), un 741 ($A = 2 \times 10^5$, $R_i = 2\,\text{M}\Omega$, $R_o = 50\,\Omega$) se conecta como inversor con $R_1 = 10\,\text{k}\Omega$ y $R_f = 20\,\text{k}\Omega$; se pide la ganancia de lazo cerrado y la corriente del resistor de 20 kΩ cuando $v_s = 2\,\text{V}$.

![Ejemplo 5.1: a) inversor con un 741, fuente vs, resistor de 10 kΩ a la entrada inversora (nodo 1), resistor de 20 kΩ del nodo 1 a la salida O y entrada no inversora a tierra; b) el mismo circuito con el modelo: Ri = 2 MΩ del nodo 1 a tierra, con vd positiva abajo, y la fuente controlada A·vd en serie con Ro = 50 Ω hasta el nodo O.](img/cap05/fig-5-06.png)

*Planteo.*
Con el modelo de la figura 5.6b) quedan dos incógnitas, la tensión $v_1$ de la entrada inversora y la tensión de salida $v_o$.
La entrada no inversora está a tierra, así que $v_d = 0 - v_1 = -v_1$ y la fuente controlada vale $-A v_1$.
El libro despeja $v_1$ de una ecuación y sustituye; aquí se plantea la matriz nodal completa, con la convención «corrientes que salen del nodo» del capítulo 3.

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
Además, la entrada inversora queda a sólo 20 µV de tierra: es casi una **tierra virtual**, idea que la sección siguiente lleva al límite.
Una simulación del mismo modelo en ngspice (sección 5.9) da $v(o) = -3.99994\,\text{V}$ y $v(n) = 20.05\,\mu\text{V}$.

??? example "Código del ejemplo 5.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_1.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_1.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_1.m"
        ```

!!! note "Sobre los números del libro"
    El libro obtiene $v_1 = 20.07\,\mu\text{V}$ porque, para despejarla, redondea una de las ecuaciones ($200 v_s = 301 v_1 - 100 v_o$ pasa a $2v_s \simeq 3v_1 - v_o$).
    Con la ecuación sin redondear se obtiene $20.05\,\mu\text{V}$; la ganancia y la corriente no cambian en las cifras que se dan.

!!! warning "Errata del libro"
    Ejemplo 5.1, p. 179, dice $200v_x = 301v_1 - 100v_O$ para el nodo 1; debe decir $200v_s = 301v_1 - 100v_o$, porque el circuito no tiene ninguna $v_x$, y $v_O$, la tensión del nodo $O$, es la salida $v_o$.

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

### El error de idealizar

El ejemplo 5.2 del libro (pp. 180–181) resuelve con las reglas un amplificador no inversor (la tensión de la fuente va a la entrada $+$; la salida vuelve a la entrada $-$ por 40 kΩ y esa entrada va a tierra por 5 kΩ; la carga es de 20 kΩ).

![Ejemplo 5.2: la fuente vs, con el + arriba, va de tierra a la entrada no inversora (v2); la entrada inversora (v1) está unida a la salida O por un resistor de 40 kΩ y a tierra por uno de 5 kΩ; la carga de 20 kΩ va de O a tierra, con vo positiva arriba; i1 = i2 = 0 y la corriente i0 sale del amplificador hacia O.](img/cap05/fig-5-09.png)

Como no entra corriente al amplificador, los resistores de 40 kΩ y 5 kΩ forman un divisor, y la entrada $-$ recibe $v_o/9$; igualándola con $v_s$ resulta una ganancia de 9.
Con $v_s = 1\,\text{V}$, la corriente que entrega la salida es la del divisor más la de la carga: $9/45 + 9/20 = 0.65\,\text{mA}$.

Resuelto con el modelo del 741 (análisis nodal como en el ejemplo 5.1), el mismo circuito da $v_o/v_s = 8.99959$ e $i_o = 0.650\,\text{mA}$: la idealización cambia la cuarta cifra decimal.

??? example "Código del ejemplo 5.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_2.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_2.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_2.m"
        ```

!!! warning "Errata del libro"
    Problema de práctica 5.1, p. 179, dice que con el modelo no ideal la ganancia es 9.00041 y la corriente 0.657 mA; debe decir 8.99959 y 0.650 mA, porque con $A$ finita la ganancia queda **por debajo** de la ideal: el factor $1/(1 + 1/(A\beta))$ es menor que 1.

Son los valores que da el modelo de la figura 5.4, y el ejemplo 5.2 repite los impresos.
Aquí $\beta = 1/9$ y el defecto es $9 \cdot 9/A = 4.1 \times 10^{-4}$, que es la diferencia con 9 que aparece en el libro con el signo cambiado.

!!! warning "Errata del libro"
    Ejemplo 5.2, p. 181, dice $i_o = 0.2 + 0.45 + 0.65\,\text{mA}$; debe decir $i_o = 0.2 + 0.45 = 0.65\,\text{mA}$, porque la corriente es la suma de dos términos.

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

### Convertidor de corriente a tensión

Si en lugar de una fuente de tensión con $R_1$ se conecta una fuente de corriente $i_s$ directamente a la entrada inversora, toda esa corriente atraviesa $R_f$ y

$$
v_o = -R_f\, i_s
$$

Es el **amplificador de transresistencia** del problema de práctica 5.4 del libro.
Su ventaja es que la fuente de corriente queda cargada por una tierra virtual: la tensión en sus terminales es cero, así que no hay error por la resistencia en paralelo de la fuente.
Es el circuito que se usa para leer fotodiodos y, con resistores menores, sensores con salida en corriente.

### La entrada no inversora no siempre está a tierra

Si la entrada $+$ está a una tensión $v_b$ en lugar de a tierra, la entrada $-$ también queda a $v_b$ y la LCK en el nodo 1 da

$$
v_o = \left(1 + \frac{R_f}{R_1}\right) v_b - \frac{R_f}{R_1}\,v_i
$$

Es un resultado que conviene tener presente: contiene al inversor ($v_b = 0$), al no inversor de la sección siguiente ($v_i = 0$, es decir, $R_1$ a tierra) y, con un divisor delante de la entrada $+$, al amplificador de diferencia de la sección 5.7.
El ejemplo 5.4 del libro (p. 183) es este caso con $R_1 = 20\,\text{k}\Omega$, $R_f = 40\,\text{k}\Omega$, $v_i = 6\,\text{V}$ y $v_b = 2\,\text{V}$: $v_o = 3 \cdot 2 - 2 \cdot 6 = -6\,\text{V}$.

![Ejemplo 5.4: la fuente de 6 V, con el + arriba, alimenta por 20 kΩ la entrada inversora (nodo a); 40 kΩ une el nodo a con la salida vo; la entrada no inversora (nodo b) está a 2 V por una fuente con el + arriba, referida a tierra.](img/cap05/fig-5-14.png)

??? example "Código del ejemplo 5.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_4.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_4.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_4.m"
        ```

En el ejemplo 5.3 del libro (p. 182), un inversor de 10 kΩ y 25 kΩ con $v_i = 0.5\,\text{V}$ da $v_o = -2.5 \cdot 0.5 = -1.25\,\text{V}$, y la fuente entrega $0.5/10\,\text{k}\Omega = 50\,\mu\text{A}$, la misma corriente que atraviesa el resistor de 25 kΩ (que tiene $0 - (-1.25) = 1.25\,\text{V}$ entre sus terminales).

![Ejemplo 5.3: la fuente vi, con el + arriba, alimenta por 10 kΩ la entrada inversora; 25 kΩ une esa entrada con la salida vo; la entrada no inversora va a tierra.](img/cap05/fig-5-12.png)

??? example "Código del ejemplo 5.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_3.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_3.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_3.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 5.3, p. 182, dice «Si $v_i - 0.5\,\text{V}$»; debe decir $v_i = 0.5\,\text{V}$, porque es el dato que usa la solución.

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

### Superposición con las dos entradas

Cuando hay señales en las dos entradas, la linealidad permite resolver por partes, como en el ejemplo 5.5 del libro (pp. 184–185): una fuente de 6 V a la entrada $-$ a través de 4 kΩ, una de 4 V en la entrada $+$ y retroalimentación de 10 kΩ.

![Ejemplo 5.5: la fuente de 6 V, con el + arriba, alimenta por 4 kΩ la entrada inversora (nodo a); 10 kΩ une el nodo a con la salida vo; la entrada no inversora (nodo b) está a 4 V por una fuente con el + arriba, referida a tierra.](img/cap05/fig-5-19.png)

Anulando la de 4 V queda un inversor, que aporta $-(10/4) \cdot 6 = -15\,\text{V}$; anulando la de 6 V (el resistor de 4 kΩ pasa a ir a tierra) queda un no inversor, que aporta $(1 + 10/4) \cdot 4 = 14\,\text{V}$.
La suma, $-1\,\text{V}$, coincide con la fórmula general de la sección 5.4.

??? example "Código del ejemplo 5.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_5.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_5.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_5.m"
        ```

!!! warning "Errata del libro"
    Pie de la figura 5.19, p. 185, dice «Para el ejemplo 5.9»; debe decir «Para el ejemplo 5.5», porque es el circuito que resuelve ese ejemplo, y el del ejemplo 5.9 es la figura 5.29.

### Ejemplo: no inversor real con carga

Ejemplo original.
Un no inversor con $R_1 = 10\,\text{k}\Omega$ (de la entrada $-$ a tierra) y $R_f = 90\,\text{k}\Omega$ (de la salida a la entrada $-$) recibe $v_i = 0.5\,\text{V}$ y alimenta una carga $R_L = 2\,\text{k}\Omega$.
Se pide la salida con el modelo ideal y con el del 741 ($A = 2 \times 10^5$, $R_i = 2\,\text{M}\Omega$, $R_o = 50\,\Omega$), la resistencia de entrada y de salida que resultan, y cuánto cambia la ganancia si $A$ cae a la mitad.

![Esquema propio del ejemplo: la fuente vi = 0.5 V, con el + arriba, va de tierra a la entrada no inversora; la entrada inversora (nodo vn) está unida a tierra por R1 = 10 kΩ y a la salida vo por Rf = 90 kΩ; la carga RL = 2 kΩ va de vo a tierra. Al pie, el modelo del 741: A = 2 × 10^5, Ri = 2 MΩ, Ro = 50 Ω.](img/cap05/esquema-no-inversor-carga.png)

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
El resultado se obtuvo también con un programa de análisis nodal modificado independiente del planteo a mano.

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

y con $v_a = 0$ resulta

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

Casos particulares:

- todos los $R_k$ iguales a $R_f$: $v_o = -(v_1 + v_2 + v_3)$;
- $n$ entradas con $R_k = R$ y $R_f = R/n$: el **promediador**, $v_o = -(v_1 + \dots + v_n)/n$;
- pesos en potencias de 2: el convertidor digital-analógico de la sección 5.10.

En el ejemplo 5.6 del libro (p. 186), dos entradas de 2 V por 5 kΩ y 1 V por 2.5 kΩ, con $R_f = 10\,\text{k}\Omega$, dan $v_o = -(2 \cdot 2 + 4 \cdot 1) = -8\,\text{V}$.
La salida entrega corriente a la carga de 2 kΩ y a $R_f$ (los dos tienen $-8\,\text{V}$ en un extremo y 0 V en el otro): $i_o = -8/10 - 8/2 = -4.8\,\text{mA}$, es decir, 4.8 mA que **entran** al amplificador por la salida.

![Ejemplo 5.6: una fuente de 2 V por 5 kΩ y una de 1 V por 2.5 kΩ, ambas con el + arriba y referidas a tierra, llegan a la entrada inversora (nodo a); 10 kΩ une el nodo a con la salida; la entrada no inversora (nodo b) va a tierra; la carga de 2 kΩ va de la salida a tierra, con vo positiva arriba, y la corriente io sale del amplificador.](img/cap05/fig-5-22.png)

??? example "Código del ejemplo 5.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_6.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_6.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_6.m"
        ```

!!! warning "Errata del libro"
    Recuadro del problema de práctica, p. 187, dice «Problema de práctica 5.5»; debe decir 5.6, porque así lo numera el pie de la figura 5.23.

### Ejemplo: tensión residual en un relé de protección

Ejemplo original.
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

*Libro: sección 5.6, ecuaciones (5.13)–(5.15), figuras 5.21–5.23, ejemplo 5.6, pp. 185–187.*

## 5.7 Amplificador diferencial

### Derivación

![Amplificador de diferencia: v1 llega a la entrada inversora (va) por R1 y R2 une esa entrada con la salida; v2 llega a la entrada no inversora (vb) por R3 y R4 une esa entrada con tierra; no entra corriente al amplificador.](img/cap05/fig-5-24.png)

El amplificador de diferencia (figura 5.24) combina las dos configuraciones: $v_1$ entra como en un inversor y $v_2$ llega a la entrada $+$ a través de un divisor.
Se resuelve en tres pasos, con el resultado general de la sección 5.4.

LCK en la entrada inversora:

$$
v_o = \left(1 + \frac{R_2}{R_1}\right) v_a - \frac{R_2}{R_1}\,v_1
\tag{5.16}
$$

Divisor en la entrada no inversora (no entra corriente al amplificador):

$$
v_b = \frac{R_4}{R_3 + R_4}\,v_2
\tag{5.17}
$$

Con $v_a = v_b$:

$$
v_o = \frac{R_2\,(1 + R_1/R_2)}{R_1\,(1 + R_3/R_4)}\,v_2 - \frac{R_2}{R_1}\,v_1
\tag{5.18}
$$

En general los dos coeficientes son distintos y el circuito hace una resta **ponderada**.
Para que amplifique sólo la diferencia, la salida tiene que ser nula cuando $v_1 = v_2$, lo que exige igualar los dos coeficientes:

$$
\frac{R_1}{R_2} = \frac{R_3}{R_4}
\tag{5.19}
$$

y entonces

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

(desarrollo propio; el libro no trata la CMRR).
Con resistores de 1 % el peor caso suma los errores de los cuatro y $\delta$ puede llegar a 4 %; por eso los amplificadores de diferencia integrados usan resistores ajustados en fábrica.

Otra limitación: las dos entradas no ven la misma resistencia.
La fuente $v_2$ ve $R_3 + R_4$ hacia tierra, mientras que la corriente que toma $v_1$, $(v_1 - v_b)/R_1$, depende también de $v_2$.
Si las fuentes tienen resistencia interna, ésta se suma a $R_1$ o a $R_3$ y altera la igualdad (5.19).
El amplificador de instrumentación de la sección 5.10 resuelve las dos limitaciones.

### Ejemplo 5.7 del libro: una combinación lineal con signos distintos

En el ejemplo 5.7 (pp. 188–189) se pide un circuito con entradas $v_1$, $v_2$ y salida $v_o = -5v_1 + 3v_2$.

*Diseño con un amplificador (el circuito de la figura 5.24).*
Aquí se razona con la fórmula general de la sección 5.4 en lugar de (5.18).
El coeficiente de $v_1$ sólo puede provenir del camino inversor, así que $R_2/R_1 = 5$.
El camino no inversor amplifica la tensión de la entrada $+$ por $1 + R_2/R_1 = 6$; para obtener $3v_2$ la entrada $+$ debe recibir $v_2/2$, lo que se logra con un divisor de dos resistores iguales, $R_3 = R_4$.
Con $R_1 = 10\,\text{k}\Omega$, $R_2 = 50\,\text{k}\Omega$ y $R_3 = R_4 = 20\,\text{k}\Omega$ (los valores del libro):

$$
v_o = 6 \cdot \frac{v_2}{2} - 5\,v_1 = 3v_2 - 5v_1
$$

*Verificación con valores de prueba* (análisis nodal del circuito completo, distinto de la deducción):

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
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_7.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_7.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_7.m"
        ```

!!! warning "Errata del libro"
    (5.7.1), p. 188, dice $v_o = 3v_2 - 3v_1$; debe decir $v_o = 3v_2 - 5v_1$, porque es lo que pide el enunciado del ejemplo 5.7 y lo que usa la resolución.

### Ejemplo: medición de corriente con un shunt y modo común

Ejemplo original.
La corriente de un circuito de cd de una subestación se mide con un shunt de 100 A / 75 mV (es decir, $0.75\,\text{m}\Omega$).
Los dos terminales del shunt están a unos 2 V de la tierra de la electrónica de medición, por la caída en los conductores de retorno.
Se usa un amplificador de diferencia con $R_1 = R_3 = 5\,\text{k}\Omega$ y $R_2 = R_4 = 200\,\text{k}\Omega$, con $v_1$ en el terminal de menor potencial.

- a) Calcular la salida a corriente nominal con resistores exactos.
- b) Repetir con $R_4 = 198\,\text{k}\Omega$ (1 % bajo) y calcular $A_d$, $A_{\text{cm}}$ y la CMRR.
- c) Expresar el error en amperes.

![Esquema propio del ejemplo: el shunt de 0.75 mΩ, vertical, recibe por abajo la corriente de 100 A desde el circuito de cd; su terminal de abajo es v2 y el de arriba v1; una fuente de 2 V, con el + hacia v1 y el − a tierra, representa la caída en el retorno. v1 llega por R1 = 5 kΩ a la entrada inversora (nodo va), unida a la salida vo por R2 = 200 kΩ; v2 llega por R3 = 5 kΩ a la entrada no inversora (nodo vb), unida a tierra por R4 = 200 kΩ.](img/cap05/esquema-shunt-diferencial.png)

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

Lo que la cascada **no** garantiza:

- que el primer eslabón no cargue a la fuente: la resistencia de entrada de la primera etapa (infinita en un no inversor, $R_1$ en un inversor) sí interviene;
- que ninguna etapa se sature: hay que revisar la tensión en la salida de **cada** etapa, no sólo en la final, porque una etapa intermedia saturada invalida todo lo que sigue aunque la ganancia total parezca razonable;
- que cada amplificador pueda entregar la corriente que requieren su retroalimentación y la entrada de la etapa siguiente.

El ejemplo 5.9 del libro (p. 191) encadena dos no inversores: 20 mV pasan a $(1 + 12/3) \cdot 20 = 100\,\text{mV}$ y luego a $(1 + 10/4) \cdot 100 = 350\,\text{mV}$; la corriente del resistor de 10 kΩ de la segunda etapa es $(350 - 100)\,\text{mV}/10\,\text{k}\Omega = 25\,\mu\text{A}$, porque su entrada inversora está a 100 mV.

![Ejemplo 5.9: la fuente de 20 mV, con el + arriba, va a la entrada no inversora del primer amplificador, que tiene 12 kΩ de su salida (nodo a) a su entrada inversora y 3 kΩ de ésta a tierra; el nodo a va a la entrada no inversora del segundo, que tiene 10 kΩ de su salida a su entrada inversora (nodo b) y 4 kΩ del nodo b a tierra; la salida es vo y la corriente io baja desde la salida hacia el resistor de 10 kΩ.](img/cap05/fig-5-29.png)

??? example "Código del ejemplo 5.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_9.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_9.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_9.m"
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
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_10.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_10.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_10.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 5.10, p. 193, dice $-(10\,\text{k}\Omega/5\,\text{k}\Omega)\,v_{22}$ en el segundo término de la salida del sumador; debe decir $-(10\,\text{k}\Omega/15\,\text{k}\Omega)\,v_{22}$, porque $v_{22}$ entra por 15 kΩ, como usa la línea siguiente con el factor $2/3$.

El resultado del ejemplo, 8.667 V, es correcto.

### Ejemplo: cadena de medición de corriente de un relé

Ejemplo original.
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
Las dos primeras representaciones, en cambio, no saturan nunca: una simulación con ellas puede dar 140 V en la salida de un amplificador alimentado con ±12 V, como el canal de medición del ejemplo de la sección 5.8, sin ningún aviso.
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

### Los ejemplos del libro

El ejemplo 5.11 del libro (p. 195) simula el mismo inversor con el macromodelo `uA741` de PSpice, alimentado con ±15 V, y mide la salida con el seudocomponente VIEWPOINT y la corriente con IPROBE.

![Ejemplo 5.11, esquema de PSpice: la fuente VS de 2 V va por R1 = 10 kΩ a la terminal 2 (inversora) del uA741 U1, cuya terminal 3 (no inversora) va a tierra; R2 = 20 kΩ une la terminal 2 con la salida, terminal 6, donde VIEWPOINT marca −3.9983; IPROBE, en serie con R2, marca 1.999E−04; V2 y V3, de 15 V, alimentan las terminales 7 (V+) y 4 (V−).](img/cap05/fig-5-35.png)

Obtiene $v_o = -3.9983\,\text{V}$ (ganancia $-1.99915$) e $i = 0.1999\,\text{mA}$.
La salida difiere de la del modelo simple en la cuarta cifra porque el macromodelo incluye efectos de cd que la figura 5.4 no tiene, como la corriente de polarización de las entradas.
Para el no inversor del problema de práctica 5.1 el libro informa 9.0027 y 0.6502 mA con el mismo macromodelo.
Ninguna de las dos diferencias es relevante en la práctica: la tolerancia de los resistores (1 % o 0.1 %) tiene un efecto mucho mayor.

??? example "Código del ejemplo 5.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_11.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_11.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_11.m"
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

En el ejemplo 5.12 del libro (pp. 196–197), $R_f = R_1 = 10\,\text{k}\Omega$, $R_2 = 20\,\text{k}\Omega$, $R_3 = 40\,\text{k}\Omega$ y $R_4 = 80\,\text{k}\Omega$, así que $-V_o = V_1 + 0.5V_2 + 0.25V_3 + 0.125V_4$.
La salida sube en escalones de 0.125 V, desde 0 (palabra 0000) hasta $1 + 0.5 + 0.25 + 0.125 = 1.875\,\text{V}$ (palabra 1111); en general $-V_o = 0.125\,\text{V} \times N$, con $N$ el número que representa la palabra.
Ninguna tensión entre dos escalones se puede representar: esa **resolución** finita es el límite de toda conversión, y se mejora sólo agregando bits.

??? example "Código del ejemplo 5.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_12.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_12.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_12.m"
        ```

!!! warning "Errata del libro"
    P. 196, dice «Ejemplo 4.12» en el rótulo del ejemplo del CDA; debe decir «Ejemplo 5.12», porque sigue al ejemplo 5.11 del mismo capítulo.

!!! warning "Errata del libro"
    P. 196, dice que «la entrada $V_1$ es el bit menos significativo»; debe decir $V_4$, porque así lo marca la figura 5.36b), donde $V_1$ es el MSB y $V_4$ el LSB.

La escalera ponderada tiene un problema de fabricación: con $n$ bits, los resistores van de $R$ a $2^{n-1}R$ (2048 a 1 para 12 bits), y el del MSB debe ser tan preciso que su error no supere medio escalón.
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

El ejemplo 5.8 del libro (pp. 189–190) hace la misma deducción con resistores distintos en cada lugar (figura 5.26) y llega a $v_o = \dfrac{R_2}{R_1}\left(1 + \dfrac{2R_3}{R_4}\right)(v_2 - v_1)$, donde $R_4$ es el resistor central y $R_2/R_1$ la ganancia de la etapa de diferencia.

![Amplificador de instrumentación del ejemplo 5.8: amplificadores A1 y A2 con entradas v1 y v2; entre sus salidas vo1 y vo2, la serie R3, R4, R3, con las entradas inversoras de A1 y A2 en los nodos va y vb; la corriente i recorre la serie; A3 es un amplificador de diferencia con resistores R1 y R2.](img/cap05/fig-5-26.png)

??? example "Código del ejemplo 5.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_8.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_8.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_8.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 5.8, p. 190, dice «y $v_o = v_1$, $v_b = v_2$»; debe decir $v_a = v_1$, $v_b = v_2$, porque son las entradas inversoras de A1 y A2 las que siguen a las tensiones de entrada.

Las tres propiedades por las que el AI se usa en las mediciones:

1. la ganancia se ajusta con **un solo resistor**, $R_G$, sin modificar los resistores apareados;
2. cada señal llega a la entrada $+$ de un amplificador no inversor, así que la fuente ve una resistencia muy grande, la misma de los dos lados, y elegir otro $R_G$ no la modifica;
3. rechaza el modo común, y mejor que un amplificador de diferencia con los mismos resistores, porque la ganancia está en la primera etapa, que no amplifica el modo común.

Se fabrica en una sola cápsula con los resistores internos ajustados; el libro cita el LH0036, cuya ganancia va de 1 a 1000 con $R_G$ entre 100 Ω y 10 kΩ.
En el ejemplo 5.13 del libro (p. 199), con $R = 10\,\text{k}\Omega$ y $R_G = 500\,\Omega$, la ganancia es $1 + 20\,000/500 = 41$ y las entradas de 2.011 V y 2.017 V dan $41 \cdot 6\,\text{mV} = 246\,\text{mV}$: los 2 V comunes no aparecen en la salida.
Para obtener una ganancia de 142 con $R = 25\,\text{k}\Omega$ (problema de práctica 5.13) hace falta $R_G = 50\,000/141 = 354.6\,\Omega$.

??? example "Código del ejemplo 5.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_5_13.py"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_5_13.m"
        --8<-- "docs/apuntes/src/cap05/ejemplo_5_13.m"
        ```

### Ejemplo: el shunt medido con un amplificador de instrumentación

Ejemplo original.
Se repite la medición del shunt de la sección 5.7 (75 mV a 100 A, terminales a 2 V de la tierra de la electrónica), ahora con un AI de resistores internos $R = 25\,\text{k}\Omega$.
Además, los conductores que llevan la señal desde el shunt, con sus resistores de protección de entrada, suman 50 Ω en un lado y 20 Ω en el otro.

- a) Elegir $R_G$ para una ganancia de 40 y calcular las salidas de las tres etapas a corriente nominal.
- b) Calcular el efecto de los conductores, con el AI y con el amplificador de diferencia de la sección 5.7.
- c) Comparar el rechazo de modo común si la etapa final tiene uno de sus resistores 1 % bajo.

![Esquema propio del ejemplo: el mismo shunt de 0.75 mΩ, con la corriente de 100 A que sube de v2 a v1 y la fuente de 2 V entre tierra y v1 (el + hacia v1). v1 llega por el conductor de 50 Ω a la entrada no inversora del amplificador 1; v2, por el de 20 Ω, a la del amplificador 2. Cada uno tiene un resistor R de su salida (vo1 y vo2) a su entrada inversora, y RG = 1282 Ω une las dos entradas inversoras. La etapa final, el amplificador 3, es un restador de cuatro resistores R: vo1 entra por la entrada inversora, vo2 por la no inversora, y la salida es vo. Al pie: R = 25 kΩ, resistores internos del AI.](img/cap05/esquema-shunt-ai.png)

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

En el amplificador de diferencia de la sección 5.7, en cambio, los conductores quedan en serie con los resistores de entrada: $R_1$ pasa a 5050 Ω y $R_3$ a 5020 Ω.
La ganancia baja y (5.19) deja de cumplirse: la salida cae a 2.9823 V ($-0.59\,\%$) y el modo común solo produce 11.6 mV, unos 0.39 A de error.

*c) Un resistor 1 % bajo en la etapa final.*
La etapa final tiene ganancia 1, así que el mismo desapareamiento produce $\lvert A_{\text{cm}}\rvert \approx 0.01/2 = 0.005$ (calculado: $-0.00503$), la mitad que en el amplificador de diferencia de ganancia 40, mientras que la ganancia diferencial sigue siendo 40.
La CMRR sube de 72.2 dB a 78.0 dB, y el error por los 2 V de modo común baja de 19.7 mV a 10.1 mV.

*Verificación.*
Los tres casos se resolvieron por análisis nodal modificado con el circuito completo (dos fuentes, conductores, siete resistores y tres amplificadores), con amplificadores ideales y con el modelo del 741.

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
- Los **transformadores auxiliares y los resistores de carga** convierten esas señales en tensiones de pocos voltios, como en el ejemplo de la sección 5.8.
- Los **amplificadores** (de diferencia o de instrumentación) restan el modo común que traen los cables desde el patio de la subestación, y dan dos rangos: uno preciso para la carga normal y otro amplio para las fallas.
- Las **sumas** de fases (tensión y corriente residual) se hacen con sumadores analógicos, como en el ejemplo de la sección 5.6, o numéricamente después del conversor.
- En los sistemas de cd de las subestaciones (baterías, cargadores) las corrientes se miden con **shunts y amplificadores de instrumentación**, como en los ejemplos de las secciones 5.7 y 5.10.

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
