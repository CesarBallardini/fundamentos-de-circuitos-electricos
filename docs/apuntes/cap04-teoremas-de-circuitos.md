# Capítulo 4: Teoremas de circuitos

El capítulo 3 dejó dos métodos que resuelven cualquier circuito lineal, pero que lo resuelven entero: cada vez que cambia un elemento hay que volver a plantear y resolver el sistema completo.
Este capítulo aprovecha una sola propiedad, la **linealidad**, para obtener métodos abreviados.
De ella se deducen la **superposición** (la respuesta a varias fuentes es la suma de las respuestas a cada una), la **transformación de fuentes** (una fuente de tensión con un resistor en serie equivale a una de corriente con el mismo resistor en paralelo) y los teoremas de **Thevenin** y **Norton**, que reemplazan todo un circuito, visto desde dos terminales, por una fuente y un resistor.
Con ese equivalente se determina de inmediato el efecto de un cambio de la carga y cuánta potencia se le puede entregar como máximo.
El capítulo cierra con la comprobación de los teoremas con PSpice y con dos aplicaciones: el modelado de fuentes reales y la medición de resistencias con el puente de Wheatstone.

En redes de potencia estas ideas son de uso habitual, con otros nombres.
El equivalente de Thevenin de la red vista desde una barra es lo que se calcula en un estudio de cortocircuito: su corriente de Norton es la **corriente de cortocircuito** de la barra y su resistencia (impedancia, en ca o corriente alterna) mide la **fortaleza** de la red en ese punto.
La superposición es la base de los **factores de sensibilidad** del flujo de carga de cd (corriente directa, también llamada corriente continua): cuánto cambia la corriente de una línea por cada unidad que se inyecta en una barra.
La máxima transferencia de potencia sirve, sobre todo, para entender por qué una red eléctrica **no** se opera en ese punto.

## Objetivos

Al terminar el capítulo se puede:

- decidir si un circuito es lineal y usar la proporcionalidad para escalar una respuesta conocida;
- calcular una tensión o una corriente por superposición, apagando las fuentes independientes de a una y dejando activas las dependientes;
- explicar por qué la potencia no se puede calcular por superposición;
- simplificar un circuito con transformaciones de fuente, también con fuentes dependientes;
- obtener los equivalentes de Thevenin y de Norton de un circuito con fuentes independientes, con fuentes dependientes o con ambas, eligiendo entre tensión de circuito abierto, corriente de cortocircuito, resistencia equivalente y fuente de prueba;
- deducir los dos teoremas a partir de la superposición;
- hallar la carga que recibe la máxima potencia, calcular esa potencia y el rendimiento que la acompaña;
- leer el equivalente de Thevenin de una barra de una red como nivel de cortocircuito y fortaleza de la red;
- obtener los equivalentes con un barrido de cd en PSpice o en ngspice;
- modelar una fuente real a partir de dos mediciones y analizar un puente de Wheatstone equilibrado o desequilibrado.

## 4.1 Introducción

El análisis nodal y el análisis de lazo (también llamado análisis de mallas) tienen una virtud: trabajan sobre el circuito tal como está dibujado.
Su defecto es el costo: para un circuito grande el sistema es grande, y si interesa una sola rama hay que calcularlas todas.
Los teoremas de este capítulo cambian la estrategia: en lugar de resolver todo, se reemplaza la parte del circuito que no interesa por algo más simple que se comporte igual en los terminales que sí interesan.

```mermaid
flowchart TB
    L[Linealidad:<br/>homogeneidad + aditividad] --> S[Superposición]
    L --> T[Transformación de fuentes]
    S --> D[Derivación de Thevenin y Norton]
    T --> TN[Equivalentes de Thevenin y Norton]
    D --> TN
    TN --> P[Máxima transferencia de potencia]
    TN --> A[Aplicaciones:<br/>modelo de fuentes,<br/>puente de Wheatstone]
    TN --> R[Redes de potencia:<br/>nivel de cortocircuito]
    S --> F[Redes de potencia:<br/>factores de sensibilidad]
```

Todo el capítulo exige que el circuito sea lineal; por eso empieza por precisar qué significa eso.

*Libro: sección 4.1, p. 128.*

## 4.2 Propiedad de linealidad

### Homogeneidad y aditividad

Un elemento es **lineal** si su relación entre causa y efecto cumple dos propiedades:

- **homogeneidad** (o escalamiento): escalar la excitación por un factor $k$ escala la respuesta por ese mismo factor;
- **aditividad**: excitar con $x_1 + x_2$ produce $y_1 + y_2$, donde $y_1$ e $y_2$ son lo que producen $x_1$ y $x_2$ cada una por su cuenta.

El resistor las cumple porque la ley de Ohm es una recta que pasa por el origen:

$$
v = iR
\tag{4.1}
$$

En (4.1), $i$ es la corriente del resistor (la excitación), $v$ su tensión (la respuesta) y $R$ su resistencia, una constante que no depende de $i$ ni de $v$.
Si la corriente pasa a $ki$, la tensión pasa a $kiR = kv$ (ecuación 4.2).
Si $i_1$ produce $v_1 = i_1 R$ e $i_2$ produce $v_2 = i_2 R$ (ecuaciones 4.3a y 4.3b), la suma de corrientes produce

$$
v = (i_1 + i_2)R = i_1 R + i_2 R = v_1 + v_2
\tag{4.4}
$$

Las dos propiedades juntas se pueden escribir en una sola: la respuesta a $a\,x_1 + b\,x_2$ es $a\,y_1 + b\,y_2$ para cualquier par de constantes.

Las dos propiedades son independientes y hacen falta las dos.
Una relación con ordenada al origen, $v = iR + V_0$ con $V_0 \ne 0$, tiene por gráfica una recta, pero no es lineal en este sentido: con $i = 0$ la respuesta no es cero, y duplicar $i$ no duplica $v$.
Tampoco es lineal un elemento cuya resistencia depende de la corriente que lo recorre, como un diodo o una lámpara de filamento: en él, $R$ deja de ser una constante y (4.2) no se cumple.
La recta de un elemento lineal pasa por el origen y tiene pendiente fija.

### Circuito lineal

Un **circuito lineal** es el que se forma sólo con elementos lineales, fuentes independientes y fuentes dependientes lineales (cuyo valor es una constante por una tensión o una corriente del circuito, como $3v_x$ o $0.5\,i_y$).
En un circuito así, cada tensión y cada corriente es una combinación lineal de los valores de las fuentes independientes.
La razón es la del capítulo 3: el análisis nodal o el de lazo da un sistema $\mathbf{A}\,\mathbf{x} = \mathbf{b}$ en el que la matriz $\mathbf{A}$ depende sólo de los resistores y de las ganancias de las fuentes dependientes, y las fuentes independientes aparecen sólo en $\mathbf{b}$.
La solución $\mathbf{x} = \mathbf{A}^{-1}\mathbf{b}$ es lineal en $\mathbf{b}$.

Ese argumento también dice por qué las fuentes **dependientes** no son entradas: su valor no está fijado desde afuera, sino que forma parte de $\mathbf{A}$.
Es la regla que va a aparecer en la superposición y en el cálculo de $R_{\text{Th}}$: las fuentes dependientes nunca se apagan.

!!! note "Un circuito lineal sin fuentes internas"
    Si un circuito lineal no tiene fuentes independientes adentro y se lo excita con una sola fuente $v_s$, cualquier salida es $y = K\,v_s$, con $K$ una constante que depende sólo del circuito.
    Una sola medición basta para conocer $K$, y con ella la respuesta a cualquier otro valor de $v_s$, incluso negativo.
    Con fuentes internas la relación pasa a ser $y = K\,v_s + C$: sigue siendo lineal como función de las fuentes, pero ya no es proporcional a $v_s$.

La figura 4.1 del libro (p. 129) da los números de ese caso: un circuito lineal sin fuentes internas, excitado por $v_s$, cuya salida es la corriente $i$ de la carga.
Si $v_s = 10\,\text{V}$ produce $i = 2\,\text{A}$, la constante es $K = 2/10 = 0.2\,\text{S}$.
Entonces $v_s = 1\,\text{V}$ produce $0.2\,\text{A}$, y la relación también se lee al revés: una corriente de $1\,\text{mA}$ corresponde a $v_s = 1\,\text{mA}/0.2\,\text{S} = 5\,\text{mV}$.
La constante $K$ tiene unidades (aquí, de conductancia) porque relaciona una tensión con una corriente; si la salida fuera una tensión, sería un número sin unidades.

### La potencia no es lineal

La potencia en un resistor es $p = i^2 R = v^2/R$, una función cuadrática.
Con las corrientes $i_1$ e $i_2$ por separado, las potencias son $R i_1^2$ y $R i_2^2$; con las dos a la vez es $R(i_1 + i_2)^2 = R i_1^2 + R i_2^2 + 2R\,i_1 i_2$.
El término cruzado $2R\,i_1 i_2$ es el que impide sumar potencias: puede ser positivo o negativo y no pertenece a ninguna de las dos fuentes.
Por eso los teoremas del capítulo se aplican a tensiones y corrientes; la potencia se calcula al final, con la tensión o la corriente total.

!!! warning "Errata del libro"
    Fórmula de la potencia, p. 129, dice $p = i^2 R = v^1/R$; debe decir $v^2/R$, porque el argumento del párrafo es que la potencia es cuadrática.

### Usar la proporcionalidad

La homogeneidad da un método práctico para circuitos en escalera con una sola fuente.
En lugar de partir de la fuente y repartir corrientes hacia la carga, se **supone** un valor conveniente para la salida (por ejemplo 1 A o 1 V), se recorre el circuito hacia atrás con la ley de Ohm y las leyes de Kirchhoff hasta llegar a la fuente, y se obtiene qué valor de fuente produciría esa salida.
Como todo es proporcional, la salida real es la supuesta multiplicada por el cociente entre la fuente real y la calculada.
El recorrido hacia atrás no exige resolver ningún sistema: cada paso usa valores ya conocidos.

El método tiene tres condiciones.
El circuito debe tener una sola fuente independiente, porque con dos la salida ya no es proporcional a ninguna de ellas.
La salida supuesta debe estar en el extremo opuesto a la fuente, para que cada paso hacia atrás tenga un solo valor desconocido.
Y el valor supuesto es arbitrario: con $2\,\text{A}$ en lugar de $1\,\text{A}$ todas las tensiones y corrientes intermedias se duplican, la fuente calculada también, y el cociente final no cambia.

El ejemplo 4.1 comprueba la proporcionalidad en un circuito con una fuente controlada, y el 4.2 aplica el recorrido hacia atrás.

### Ejemplo 4.1 del libro: proporcionalidad con una fuente controlada

Se pide la corriente $I_o$ de la rama derecha del circuito de la figura 4.2 para dos valores de la fuente, $v_s = 12\,\text{V}$ y $v_s = 24\,\text{V}$; el circuito incluye una fuente de tensión controlada, $3v_x$ (p. 129).

![Circuito del ejemplo 4.1: dos mallas con corrientes i1 e i2 en sentido horario. A la izquierda baja un resistor de 6 Ω; arriba, un resistor de 2 Ω con la tensión vx (+ a la izquierda) y uno de 8 Ω; en la rama central, un resistor de 4 Ω en serie con la fuente vs (+ arriba); en la rama derecha la corriente Io baja por un resistor de 4 Ω y por la fuente controlada 3vx, con el + abajo.](img/cap04/fig-4-02.png)

*Planteo.*
La única fuente independiente es $v_s$; la fuente $3v_x$ depende de la tensión $v_x$ del resistor de 2 Ω y forma parte del circuito.
El circuito tiene dos mallas, con las corrientes $i_1$ (izquierda) e $i_2$ (derecha) en sentido horario, y la corriente pedida es $I_o = i_2$.
La variable de control se escribe con las incógnitas: $i_1$ recorre el resistor de 2 Ω de izquierda a derecha y entra por el terminal marcado $+$, así que $v_x = 2i_1$.

*Ecuaciones.*
En la malla 1, la corriente sube por el resistor de 6 Ω, pasa por el de 2 Ω y baja por la rama central, donde recorre el resistor de 4 Ω (compartido con la malla 2) y entra a $v_s$ por el terminal $+$, una caída de $v_s$:

$$
12i_1 - 4i_2 + v_s = 0
\tag{4.1.1}
$$

En la malla 2, la corriente sube por la rama central, donde sale de $v_s$ por el terminal $+$ (una subida de $v_s$), recorre los resistores de 8 Ω y de 4 Ω y atraviesa la fuente controlada del terminal $-$ al $+$, otra subida, de $3v_x$:

$$
-4i_1 + 16i_2 - 3v_x - v_s = 0
\tag{4.1.2}
$$

Con $v_x = 2i_1$, el término $-3v_x = -6i_1$ se agrega al coeficiente de $i_1$:

$$
-10i_1 + 16i_2 - v_s = 0
\tag{4.1.3}
$$

En forma matricial,

$$
\begin{bmatrix} 12 & -4 \\ -10 & 16 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
=
\begin{bmatrix} -1 \\ 1 \end{bmatrix} v_s
$$

La fuente controlada cambió un coeficiente de la matriz, de $-4$ a $-10$, y por eso la matriz ya no es simétrica; el lado derecho, en cambio, sigue siendo $v_s$ por un vector constante.
Ahí está la proporcionalidad: la solución es ese mismo vector, multiplicado por la inversa de la matriz y por $v_s$.

*Solución.*
Con la regla de Cramer,

$$
\begin{aligned}
\Delta &= 12 \cdot 16 - (-4)(-10) = 152 \\
\Delta_1 &= (-v_s)(16) - (-4)(v_s) = -12v_s \\
\Delta_2 &= 12\,v_s - (-10)(-v_s) = 2v_s
\end{aligned}
$$

$$
i_1 = \frac{-12v_s}{152} = -\frac{6v_s}{76},
\qquad
I_o = i_2 = \frac{2v_s}{152} = \frac{v_s}{76}
$$

La constante de proporcionalidad entre la fuente y la salida es $K = 1/76\,\text{S} = 0.01316\,\text{S}$.
Con $v_s = 12\,\text{V}$, $I_o = 12/76 = 0.1579\,\text{A}$; con $v_s = 24\,\text{V}$, $I_o = 24/76 = 0.3158\,\text{A}$, el doble.

*Verificación.*
Con $v_s = 12\,\text{V}$ las corrientes son $i_1 = -18/19 = -0.9474\,\text{A}$ e $i_2 = 3/19 = 0.1579\,\text{A}$, y $v_x = 2i_1 = -1.895\,\text{V}$.
Por la rama central circula $i_2 - i_1 = 21/19 = 1.1053\,\text{A}$ hacia arriba, que sale de $v_s$ por el terminal $+$: la fuente entrega $12 \cdot 21/19 = 4788/361 = 13.263\,\text{W}$.
La fuente controlada vale $3v_x = -5.684\,\text{V}$ y es recorrida por $i_2$ del terminal $-$ al $+$: entrega $3v_x\,i_2 = -324/361\,\text{W}$, es decir, absorbe $0.898\,\text{W}$.
Los resistores absorben, en el orden 6 Ω, 2 Ω, 4 Ω de la rama central, 8 Ω y 4 Ω de la rama derecha,

$$
\frac{1944 + 648 + 1764 + 72 + 36}{361} = \frac{4464}{361} = 12.366\,\text{W}
$$

y $4464 + 324 = 4788$: lo que absorben los resistores y la fuente controlada es lo que entrega $v_s$.
Con $v_s = 24\,\text{V}$ todas las corrientes se duplican y todas las potencias se cuadruplican ($v_s$ entrega $53.05\,\text{W}$): la corriente es proporcional a la fuente y la potencia no.

??? example "Código del ejemplo 4.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_1.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_1.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_1.m"
        ```

!!! warning "Errata del libro"
    (4.1.2), p. 129, dice $-4i_1 + 16i_2 - 3v_s - v_s = 0$; debe decir $-3v_x$, el valor de la fuente controlada, porque sólo así, con $v_x = 2i_1$, se llega a la (4.1.3), $-10i_1 + 16i_2 - v_s = 0$.

!!! warning "Errata del libro"
    Ejemplo 4.1, p. 129, dice $I_o = 12/16\,\text{A}$ para $v_s = 12\,\text{V}$; debe decir $12/76\,\text{A} = 0.158\,\text{A}$, porque la línea anterior da $i_2 = v_s/76$.

El resultado del ejemplo 4.1 para 24 V, $24/76\,\text{A}$, está bien.

#### Problema de práctica 4.1: proporcionalidad en un divisor de corriente

Se pide la tensión $v_o$ del resistor de 4 Ω de la figura 4.3 para dos valores de la fuente de corriente, $i_s = 15\,\text{A}$ e $i_s = 30\,\text{A}$ (p. 129).
Respuesta del libro: $v_o = 10\,\text{V}$ y $v_o = 20\,\text{V}$.

![Circuito del problema de práctica 4.1: una fuente de corriente is inyecta hacia arriba en el nodo izquierdo, del que baja un resistor de 2 Ω; un resistor de 6 Ω en la rama superior lo une con el nodo derecho, del que baja un resistor de 4 Ω con la tensión vo (+ arriba).](img/cap04/fig-4-03.png)

*Planteo.*
La única fuente independiente es $i_s$, así que $v_o = K\,i_s$, con una constante $K$ que sólo depende de los resistores.
La fuente ve dos ramas en paralelo: el resistor de 2 Ω y la serie de los de 6 Ω y 4 Ω, que suma 10 Ω.

*Ecuaciones.*
Un divisor de corriente da la corriente $i_4$ de la rama de la derecha, y la ley de Ohm, su tensión:

$$
i_4 = \frac{2}{2 + 10}\, i_s = \frac{i_s}{6},
\qquad
v_o = 4\, i_4 = \frac{2}{3}\, i_s
$$

*Solución.*
La constante es $K = 2/3\,\Omega$; tiene unidades de resistencia porque relaciona una corriente con una tensión.
Con $i_s = 15\,\text{A}$ resulta $v_o = 10\,\text{V}$, y con $i_s = 30\,\text{A}$, $v_o = 20\,\text{V}$: al duplicar la fuente se duplica la salida.

*Verificación.*
Por análisis nodal con $i_s = 15\,\text{A}$, con $v_1$ la tensión del nodo izquierdo:

$$
\frac{v_1}{2} + \frac{v_1 - v_o}{6} = 15,
\qquad
\frac{v_o - v_1}{6} + \frac{v_o}{4} = 0
$$

La segunda ecuación da $v_1 = 2.5\,v_o$, y la primera queda $1.25\,v_o + 0.25\,v_o = 15$: $v_o = 10\,\text{V}$ y $v_1 = 25\,\text{V}$.
Balance de potencia: la fuente entrega $15 \cdot 25 = 375\,\text{W}$; el resistor de 2 Ω absorbe $25^2/2 = 312.5\,\text{W}$, y por la serie circulan $2.5\,\text{A}$, que disipan $37.5\,\text{W}$ en el de 6 Ω y $25\,\text{W}$ en el de 4 Ω, en total 375 W.
Con $i_s = 30\,\text{A}$ todas las potencias se multiplican por 4, no por 2.

??? example "Código del problema de práctica 4.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_1.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_1.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_1.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_1.m"
        ```

### Ejemplo 4.2 del libro: escalera resuelta hacia atrás

En el ejemplo 4.2 (p. 130), una escalera alimentada por una fuente de 15 A termina en un resistor de 5 Ω; se pide la corriente $I_o$ de ese resistor suponiendo primero $I_o = 1\,\text{A}$.

![Escalera del ejemplo 4.2: fuente de corriente Is = 15 A en serie con un resistor de 6 Ω hacia el nodo 2 (tensión V2); del nodo 2 baja un resistor de 7 Ω; un resistor de 2 Ω une el nodo 2 con el nodo 1 (tensión V1); del nodo 1 baja uno de 4 Ω; del nodo 1 sale un resistor de 3 Ω en serie con uno de 5 Ω que baja a tierra y lleva la corriente Io.](img/cap04/fig-4-04.png)

*Planteo.*
Con $I_o = 1\,\text{A}$ se recorre la escalera desde la derecha.
Para verificar se resuelve después hacia adelante, con divisores de corriente, que es lo que el libro no hace.

*Solución hacia atrás.*

- La rama de la derecha tiene $3 + 5 = 8\,\Omega$, así que $V_1 = 8\,\text{V}$.
- Por el resistor de 4 Ω baja $I_1 = 8/4 = 2\,\text{A}$, y la LCK en el nodo 1 da $I_2 = I_1 + I_o = 3\,\text{A}$.
- Por el resistor de 2 Ω cae $2 \cdot 3 = 6\,\text{V}$: $V_2 = 14\,\text{V}$, y por el de 7 Ω baja $I_3 = 2\,\text{A}$.
- La LCK en el nodo 2 pide $I_4 = I_2 + I_3 = 5\,\text{A}$ desde la fuente.

Una fuente de 5 A produce $I_o = 1\,\text{A}$; la real es de 15 A, tres veces más:

$$
I_o = \frac{15}{5} \cdot 1\,\text{A} = 3\,\text{A}
$$

*Verificación hacia adelante.*
Desde el nodo 2 hacia la derecha se ven $2 + (4 \parallel 8) = 2 + 2.667 = 4.667\,\Omega$, en paralelo con los 7 Ω.
El divisor de corriente reparte los 15 A: hacia la derecha van $15 \cdot 7/(7 + 4.667) = 9\,\text{A}$, y de ellos la rama de 8 Ω toma $9 \cdot 4/(4 + 8) = 3\,\text{A}$.
Coincide.
El resistor de 6 Ω no aparece en ninguno de los dos cálculos: está en serie con una fuente de corriente, que fija la corriente de su rama sea cual sea ese resistor.
Sí interviene en la potencia: la fuente tiene en sus bornes $V_2 + 6 \cdot 15 = 42 + 90 = 132\,\text{V}$ y entrega $1980\,\text{W}$, que es lo que absorben los seis resistores ($1350 + 252 + 162 + 144 + 72\,\text{W}$, del de 6 Ω al conjunto de 3 Ω y 5 Ω).

??? example "Código del ejemplo 4.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_2.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_2.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_2.m"
        ```

#### Problema de práctica 4.2: salida supuesta en un circuito con fuente de tensión

Se pide la tensión $V_o$ del resistor de 8 Ω de la figura 4.5, alimentado por una fuente de 10 V, partiendo de suponer $V_o = 1\,\text{V}$ (p. 130).
Respuesta del libro: $V_o = 4\,\text{V}$.

![Circuito del problema de práctica 4.2: una fuente de 10 V (+ arriba) a la izquierda, con un resistor de 5 Ω en paralelo; un resistor de 12 Ω en la rama superior lleva al resistor de 8 Ω de la derecha, con la tensión Vo (+ arriba).](img/cap04/fig-4-05.png)

*Planteo.*
Con $V_o = 1\,\text{V}$ se recorre el circuito desde la derecha hasta la fuente, y el resultado se escala por el cociente entre la fuente real y la calculada.
El resistor de 5 Ω está conectado directamente a los terminales de la fuente de tensión: toma su propia corriente, pero no cambia la tensión que llega a la rama de la derecha.

*Ecuaciones.*
Con $I$ la corriente de la rama de la derecha, que recorre los resistores de 12 Ω y de 8 Ω,

$$
I = \frac{V_o}{8},
\qquad
v_s = V_o + 12\,I,
\qquad
V_o^{\text{real}} = \frac{10}{v_s}\, V_o
$$

*Solución.*
Con $V_o = 1\,\text{V}$: $I = 0.125\,\text{A}$, la caída en el resistor de 12 Ω es de 1.5 V y $v_s = 2.5\,\text{V}$.
La fuente real es cuatro veces mayor:

$$
V_o = \frac{10}{2.5} \cdot 1\,\text{V} = 4\,\text{V}
$$

*Verificación.*
El divisor de tensión de la rama de la derecha da lo mismo directamente: $V_o = 10 \cdot 8/(12 + 8) = 4\,\text{V}$.
Balance de potencia: la rama de la derecha toma $10/20 = 0.5\,\text{A}$ y el resistor de 5 Ω, $2\,\text{A}$; la fuente entrega $10 \cdot 2.5 = 25\,\text{W}$, y los resistores de 5 Ω, 12 Ω y 8 Ω absorben $20 + 3 + 2 = 25\,\text{W}$.

??? example "Código del problema de práctica 4.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_2.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_2.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_2.m"
        ```

*Libro: sección 4.2, ecuaciones (4.1)–(4.4), figuras 4.1–4.5, ejemplos 4.1–4.2, pp. 128–130.*

## 4.3 Superposición

### El principio

En un circuito lineal con varias fuentes independientes, cada tensión y cada corriente es una combinación lineal de los valores de esas fuentes:

$$
y = a_1 x_1 + a_2 x_2 + \dots + a_n x_n
$$

El término $a_k x_k$ es lo que se obtiene cuando la fuente $k$ actúa sola y todas las demás valen cero.
Eso es la **superposición**: la respuesta total es la suma algebraica de las respuestas a cada fuente independiente por separado.
El libro la enuncia para la tensión o la corriente de un elemento, como la suma de las contribuciones «debido a que cada fuente independiente actúa sola» (p. 130).
En la fórmula, $y$ es la tensión o la corriente que se busca, $x_k$ es el valor de la fuente independiente $k$ (en volts o en amperes) y $a_k$ es una constante que depende sólo de los resistores y de las fuentes dependientes.

### Origen del principio

La fórmula se obtiene del sistema $\mathbf{A}\,\mathbf{x} = \mathbf{b}$ de la sección 4.2.
El vector $\mathbf{b}$ reúne los valores de las fuentes independientes, y se puede descomponer en una suma de vectores, cada uno con una sola fuente y ceros en el lugar de las demás:

$$
\mathbf{b} = \mathbf{b}_1 + \mathbf{b}_2 + \dots + \mathbf{b}_n
\quad\Rightarrow\quad
\mathbf{x} = \mathbf{A}^{-1}\mathbf{b} = \mathbf{A}^{-1}\mathbf{b}_1 + \mathbf{A}^{-1}\mathbf{b}_2 + \dots + \mathbf{A}^{-1}\mathbf{b}_n
$$

Cada término $\mathbf{A}^{-1}\mathbf{b}_k$ es la solución de un circuito con la misma matriz y con todas las fuentes en cero salvo la $k$: el circuito parcial de esa fuente.
Dos consecuencias se leen en la misma fórmula.
La matriz $\mathbf{A}$ es la misma en todos los circuitos parciales, y como contiene las ganancias de las fuentes dependientes, éstas tienen que estar presentes en todos.
Y la descomposición de $\mathbf{b}$ no tiene por qué ser de a una fuente: se pueden agrupar dos o más fuentes en un mismo circuito parcial, siempre que cada fuente aparezca en uno solo.

### Qué significa apagar una fuente

Para que una fuente valga cero hay que reemplazarla por el elemento que impone ese cero:

| Fuente | Valor cero | Se reemplaza por |
|:--|:--|:--|
| De tensión independiente | $v = 0$ para cualquier corriente | un cortocircuito |
| De corriente independiente | $i = 0$ para cualquier tensión | un circuito abierto |
| Dependiente (de cualquier tipo) | no se apaga | queda como está, controlada por su variable |

Una fuente de tensión real (con resistencia interna) se apaga dejando su resistencia: sólo se cortocircuita la parte ideal.
Lo mismo con una fuente de corriente real: se abre la parte ideal y queda su resistencia en paralelo.

!!! tip "Procedimiento de la superposición"
    1. Dejar activa una sola fuente independiente; apagar las demás (tensión: corto; corriente: abierto) y dejar intactas las dependientes.
    2. Calcular la contribución de esa fuente a la variable pedida, con cualquier método de los capítulos 2 y 3, respetando el sentido de referencia de la variable.
    3. Repetir con cada fuente independiente y sumar las contribuciones con su signo.

### Cuándo conviene y cuándo no

Como método de cálculo a mano, la superposición suele ser **más** trabajo que un análisis nodal: con tres fuentes hay que resolver tres circuitos.
Conviene cuando cada circuito parcial es tan simple que se resuelve con un divisor de tensión o de corriente, o cuando lo que interesa es la contribución de cada fuente.
Ese segundo caso es el más importante en la práctica:

- en el capítulo 10, con fuentes de distinta frecuencia, la superposición es **obligatoria**: cada frecuencia se analiza por separado;
- en una red de potencia, la contribución de cada generador a la corriente de una línea es un coeficiente fijo de la red, que se calcula una vez y se reutiliza para cualquier despacho (ver el ejemplo de abajo);
- en un diseño, saber qué fuente provoca qué parte de una tensión indica dónde actuar.

Con fuentes dependientes la superposición sigue valiendo, pero cada circuito parcial conserva la fuente dependiente, así que no siempre se simplifica mucho.
Los tres ejemplos del libro recorren los tres casos: en el 4.3 cada circuito parcial es un divisor, en el 4.4 hay una fuente controlada y en el 4.5 hay tres fuentes.

!!! warning "Errores típicos"
    - Apagar también la fuente dependiente. Su valor depende del estado del circuito, no de una entrada externa: si se la apaga, el resultado es otro circuito.
    - Olvidar que el sentido de referencia es el mismo en todos los circuitos parciales: una contribución que circula al revés entra con signo menos.
    - Sumar potencias. Se suman tensiones o corrientes y la potencia se calcula con el total.

### Ejemplo 4.3 del libro: dos divisores

Se pide la tensión $v$ del resistor de 4 Ω de la figura 4.6, que recibe corriente de una fuente de 6 V y de una fuente de 3 A (pp. 131–132).

![Circuito del ejemplo 4.3: una fuente de 6 V (+ arriba) en serie con un resistor de 8 Ω llega a un nodo del que bajan un resistor de 4 Ω, con la tensión v (+ arriba), y una fuente de corriente de 3 A que inyecta hacia arriba.](img/cap04/fig-4-06.png)

*Planteo.*
Hay dos fuentes independientes y ninguna dependiente, así que $v = v_1 + v_2$: $v_1$ con la fuente de 6 V sola y $v_2$ con la de 3 A sola, las dos con la misma referencia que $v$ (el $+$ arriba).

*Ecuaciones.*
Con la fuente de 3 A abierta queda un solo lazo, con los resistores de 8 Ω y de 4 Ω en serie, y $v_1$ es la salida de un divisor de tensión:

$$
v_1 = \frac{4}{4 + 8} \cdot 6
$$

Con la fuente de 6 V en cortocircuito, el extremo izquierdo del resistor de 8 Ω queda unido a la referencia: los dos resistores están en paralelo y se reparten los 3 A.
Por el de 4 Ω pasa la corriente $i_3$ de un divisor de corriente, y $v_2$ es su tensión:

$$
i_3 = \frac{8}{4 + 8} \cdot 3,
\qquad
v_2 = 4\,i_3
$$

*Solución.*

$$
v_1 = 2\,\text{V},
\qquad
i_3 = 2\,\text{A},
\quad
v_2 = 8\,\text{V},
\qquad
v = v_1 + v_2 = 10\,\text{V}
$$

*Verificación.*
Con las dos fuentes a la vez, la LCK en el nodo superior, con las corrientes que salen por los dos resistores a la izquierda y la de la fuente a la derecha, da

$$
\frac{v}{4} + \frac{v - 6}{8} = 3
\quad\Rightarrow\quad
3v - 6 = 24
\quad\Rightarrow\quad
v = 10\,\text{V}
$$

Balance de potencia: por el resistor de 8 Ω circulan $(10 - 6)/8 = 0.5\,\text{A}$ hacia la fuente de 6 V, que entran por su terminal $+$, así que esa fuente absorbe $3\,\text{W}$; la de 3 A entrega $3 \cdot 10 = 30\,\text{W}$; los resistores absorben $8 \cdot 0.5^2 = 2\,\text{W}$ y $10^2/4 = 25\,\text{W}$, y $2 + 25 + 3 = 30\,\text{W}$.
La potencia del resistor de 4 Ω no se obtiene de las partes: $2^2/4 + 8^2/4 = 1 + 16 = 17\,\text{W}$, mientras que la real es de 25 W; los 8 W de diferencia son el término cruzado $2 v_1 v_2/R = 2 \cdot 2 \cdot 8/4$.

??? example "Código del ejemplo 4.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_3.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_3.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_3.m"
        ```

#### Problema de práctica 4.3: superposición con una fuente de corriente y una de tensión

Se pide, por superposición, la tensión $v_o$ del resistor de 2 Ω de la figura 4.8, en un circuito con una fuente de 8 A y una de 20 V (p. 132).
Respuesta del libro: $v_o = 12\,\text{V}$.

![Circuito del problema de práctica 4.3: a la izquierda, un resistor de 2 Ω con la tensión vo (+ arriba); en la rama superior, un resistor de 3 Ω hasta un nodo central, donde una fuente de 8 A inyecta hacia arriba, y un resistor de 5 Ω hasta la fuente de 20 V (+ arriba) de la derecha.](img/cap04/fig-4-08.png)

*Planteo.*
Con dos fuentes independientes, $v_o = v_o' + v_o''$: $v_o'$ con la fuente de 8 A sola (la de 20 V en cortocircuito) y $v_o''$ con la de 20 V sola (la de 8 A abierta), las dos con el $+$ arriba, como $v_o$.

*Ecuaciones.*
Con la fuente de 8 A sola, el nodo central ve dos ramas a la referencia: la serie de 3 Ω y 2 Ω, que suma 5 Ω, y el resistor de 5 Ω, cuyo otro extremo queda unido a la referencia por el cortocircuito.
Con la fuente de 20 V sola queda un solo lazo con los tres resistores en serie, y $v_o''$ es la salida de un divisor de tensión:

$$
i' = \frac{5}{5 + 5} \cdot 8,
\qquad
v_o' = 2\,i',
\qquad
v_o'' = \frac{2}{2 + 3 + 5} \cdot 20
$$

*Solución.*

$$
i' = 4\,\text{A},
\quad
v_o' = 8\,\text{V},
\qquad
v_o'' = 4\,\text{V},
\qquad
v_o = 8 + 4 = 12\,\text{V}
$$

La corriente de la fuente de 20 V recorre el resistor de 2 Ω de arriba hacia abajo, así que $v_o''$ es positiva.

*Verificación.*
Con las dos fuentes a la vez, la LCK en el nodo de $v_o$ y en el nodo central $m$, con el nodo de la derecha a 20 V, es

$$
\frac{v_o}{2} + \frac{v_o - v_m}{3} = 0,
\qquad
\frac{v_m - v_o}{3} + \frac{v_m - 20}{5} = 8
$$

La primera da $v_m = 2.5\,v_o$, y la segunda queda $0.5\,v_o + 0.5\,v_o - 4 = 8$: $v_o = 12\,\text{V}$ y $v_m = 30\,\text{V}$.
Balance de potencia: la fuente de 8 A entrega $8 \cdot 30 = 240\,\text{W}$; por el resistor de 5 Ω circulan $(30 - 20)/5 = 2\,\text{A}$ que entran por el terminal $+$ de la fuente de 20 V, que absorbe $40\,\text{W}$; los resistores de 2 Ω, 3 Ω y 5 Ω absorben $72 + 108 + 20 = 200\,\text{W}$, y $200 + 40 = 240\,\text{W}$.
La potencia del resistor de 2 Ω no se superpone: $8^2/2 + 4^2/2 = 40\,\text{W}$, frente a los 72 W reales.

??? example "Código del problema de práctica 4.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_3.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_3.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_3.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_3.m"
        ```

### Ejemplo 4.4 del libro: superposición con una fuente controlada

Se pide la corriente $i_o$ que baja por el resistor de 5 Ω de la figura 4.9; el circuito tiene una fuente de 4 A, una de 20 V y una fuente de tensión controlada $5i_o$ (pp. 132–133).

![Circuito del ejemplo 4.4: a la izquierda, una fuente de corriente de 4 A que inyecta hacia arriba; arriba, un resistor de 2 Ω hasta la rama derecha, que baja por un resistor de 4 Ω; en el centro, una rama con 3 Ω arriba y 5 Ω abajo, por la que baja io; del punto medio de esa rama, un resistor de 1 Ω y la fuente controlada 5io (+ a la izquierda) llegan a la rama derecha; abajo, la fuente de 20 V (+ a la izquierda) entre la rama central y la derecha.](img/cap04/fig-4-09.png)

*Planteo.*
El libro resuelve cada circuito parcial con corrientes de malla; aquí se usan tensiones de nodo, que permiten escribir un solo sistema y cambiarle sólo el lado derecho.
La referencia es el extremo inferior de la rama central.
Las incógnitas son $v_t$ (nodo superior, donde se unen la fuente de 4 A y los resistores de 2 Ω y 3 Ω), $v_m$ (punto medio de la rama central) y $v_q$ (extremo superior de la rama derecha), y la corriente pedida es $i_o = v_m/5$.
Dos ramas necesitan una observación previa:

- la rama que une $m$ con $q$ tiene el resistor de 1 Ω en serie con la fuente controlada, con el $+$ del lado del resistor; el punto entre los dos está a $v_q + 5i_o = v_q + v_m$, y la corriente de la rama, de $m$ hacia $q$, es $\left(v_m - (v_q + v_m)\right)/1 = -v_q$;
- el extremo inferior del resistor de 4 Ω está unido a la referencia por la fuente de 20 V, con el $+$ en la referencia: queda a $-E$, con $E = 20\,\text{V}$ (y a cero cuando la fuente se apaga).

*Ecuaciones.*
Con $I$ la corriente de la fuente de 4 A, la LCK en los tres nodos es

$$
\begin{aligned}
\text{nodo } t:&\quad I = \frac{v_t - v_q}{2} + \frac{v_t - v_m}{3} \\
\text{nodo } m:&\quad \frac{v_t - v_m}{3} = \frac{v_m}{5} - v_q \\
\text{nodo } q:&\quad \frac{v_t - v_q}{2} - v_q = \frac{v_q + E}{4}
\end{aligned}
$$

Ordenadas,

$$
\begin{bmatrix} \tfrac56 & -\tfrac13 & -\tfrac12 \\[2pt] \tfrac13 & -\tfrac{8}{15} & 1 \\[2pt] \tfrac12 & 0 & -\tfrac74 \end{bmatrix}
\begin{bmatrix} v_t \\ v_m \\ v_q \end{bmatrix}
=
\begin{bmatrix} I \\ 0 \\ E/4 \end{bmatrix}
$$

Las fuentes independientes sólo aparecen a la derecha; la fuente controlada está en la matriz (el $1$ de la segunda fila y parte del $-\tfrac74$ de la tercera).
La superposición consiste en resolver el sistema dos veces: con $(I, 0, 0)$ y con $(0, 0, E/4)$.

*Solución.*
De la tercera ecuación, $v_t = 3.5\,v_q + E/2$; de la segunda, $v_m = \tfrac{15}{8}\left(\tfrac{v_t}{3} + v_q\right)$.

Con la fuente de 4 A sola ($I = 4\,\text{A}$, $E = 0$): $v_t = 3.5\,v_q$, $v_m = 4.0625\,v_q$, y la primera ecuación queda $1.0625\,v_q = 4$:

$$
v_q = \frac{64}{17} = 3.765\,\text{V},
\quad
v_m = \frac{260}{17} = 15.294\,\text{V},
\quad
v_t = \frac{224}{17} = 13.176\,\text{V},
\qquad
i_o' = \frac{v_m}{5} = \frac{52}{17} = 3.059\,\text{A}
$$

Con la fuente de 20 V sola ($I = 0$, $E = 20\,\text{V}$): $v_t = 3.5\,v_q + 10$, $v_m = 4.0625\,v_q + 6.25$, y la primera ecuación queda $1.0625\,v_q + 6.25 = 0$:

$$
v_q = -\frac{100}{17} = -5.882\,\text{V},
\quad
v_m = -\frac{300}{17} = -17.647\,\text{V},
\quad
v_t = -\frac{180}{17} = -10.588\,\text{V},
\qquad
i_o'' = -\frac{60}{17} = -3.529\,\text{A}
$$

$$
i_o = i_o' + i_o'' = \frac{52 - 60}{17} = -\frac{8}{17} = -0.4706\,\text{A}
$$

El signo indica que la corriente real sube por el resistor de 5 Ω.
En este ejemplo la superposición no reduce el trabajo: cada circuito parcial conserva los tres nodos y la fuente controlada.

*Verificación.*
Con las dos fuentes a la vez, el mismo sistema con $(4, 0, 5)$ a la derecha da $v_t = 44/17 = 2.588\,\text{V}$, $v_m = -40/17 = -2.353\,\text{V}$ y $v_q = -36/17 = -2.118\,\text{V}$, que son las sumas de los valores parciales ($224 - 180$, $260 - 300$ y $64 - 100$, sobre 17), e $i_o = v_m/5 = -0.4706\,\text{A}$.
Balance de potencia, en fracciones de denominador $17^2 = 289$: la fuente de 4 A entrega $4 \cdot 44/17 = 2992/289\,\text{W}$; por el resistor de 4 Ω bajan $(v_q + 20)/4 = 76/17 = 4.4706\,\text{A}$, que atraviesan la fuente de 20 V del terminal $-$ al $+$, de modo que ésta entrega $20 \cdot 76/17 = 25840/289\,\text{W}$; la fuente controlada vale $5i_o = -40/17\,\text{V}$ y la corriente de su rama, $-v_q = 36/17\,\text{A}$, le entra por el terminal $+$, de modo que absorbe una potencia negativa, es decir, entrega $1440/289\,\text{W}$.
En total, $30272/289 = 104.747\,\text{W}$.
Los resistores de 2 Ω, 3 Ω, 5 Ω, 1 Ω y 4 Ω absorben $(3200 + 2352 + 320 + 1296 + 23104)/289 = 30272/289\,\text{W}$.

??? example "Código del ejemplo 4.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_4.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_4.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_4.m"
        ```

#### Problema de práctica 4.4: superposición con una fuente controlada por tensión

Se pide, por superposición, la tensión $v_x$ del circuito de la figura 4.11, con una fuente de 10 V, una de 2 A y una fuente de corriente controlada $0.1v_x$ (p. 134).
Respuesta del libro: $v_x = 12.5\,\text{V}$.

![Circuito del problema de práctica 4.4: a la izquierda, una fuente de 10 V (+ arriba) y, en la rama superior, un resistor de 20 Ω hasta el nodo de tensión vx; de ese nodo a la referencia (abajo) están en paralelo una fuente de 2 A que inyecta hacia arriba, un resistor de 4 Ω y una fuente de corriente controlada 0.1vx que también inyecta hacia arriba.](img/cap04/fig-4-11.png)

*Planteo.*
El circuito tiene un solo nodo desconocido, el de $v_x$.
Las fuentes independientes son la de 10 V y la de 2 A; la controlada se conserva en los dos circuitos parciales: $v_x = v_{x1} + v_{x2}$.

*Ecuaciones.*
Con $E$ el valor de la fuente de tensión e $I$ el de la de corriente, la LCK en el nodo de $v_x$, con las corrientes de los resistores saliendo y las de las fuentes entrando, es

$$
\frac{v_x - E}{20} + \frac{v_x}{4} = I + 0.1\,v_x
\quad\Rightarrow\quad
(0.05 + 0.25 - 0.1)\,v_x = \frac{E}{20} + I
$$

La fuente controlada aparece en el coeficiente de $v_x$, igual en los dos casos; las independientes, sólo a la derecha.

*Solución.*
Con la fuente de 10 V sola ($E = 10\,\text{V}$, $I = 0$): $0.2\,v_{x1} = 0.5$, $v_{x1} = 2.5\,\text{V}$.
Con la de 2 A sola ($E = 0$, $I = 2\,\text{A}$): $0.2\,v_{x2} = 2$, $v_{x2} = 10\,\text{V}$.

$$
v_x = 2.5 + 10 = 12.5\,\text{V}
$$

*Verificación.*
Con las dos fuentes, la misma ecuación da $0.2\,v_x = 0.5 + 2$, es decir $v_x = 12.5\,\text{V}$.
Balance de potencia: por el resistor de 20 Ω circulan $(12.5 - 10)/20 = 0.125\,\text{A}$ hacia la fuente de 10 V, que entran por su terminal $+$, de modo que esa fuente absorbe $1.25\,\text{W}$; la de 2 A entrega $2 \cdot 12.5 = 25\,\text{W}$ y la controlada, de $1.25\,\text{A}$, entrega $15.625\,\text{W}$.
Los resistores de 4 Ω y 20 Ω absorben $39.0625 + 0.3125 = 39.375\,\text{W}$, y $39.375 + 1.25 = 25 + 15.625 = 40.625\,\text{W}$.

??? example "Código del problema de práctica 4.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_4.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_4.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_4.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_4.m"
        ```

### Ejemplo 4.5 del libro: tres fuentes

Se pide la corriente $i$ que baja por el resistor de 3 Ω de la figura 4.12, en un circuito con una fuente de 12 V, una de 24 V y una de 3 A (pp. 134–135).

![Circuito del ejemplo 4.5: arriba, una fuente de 24 V (+ a la izquierda) en serie con un resistor de 8 Ω; debajo, dos resistores de 4 Ω unen la rama izquierda con un nodo central y éste con la rama derecha; del nodo central baja un resistor de 3 Ω con la corriente i hacia abajo; a la izquierda, la fuente de 12 V (+ arriba); a la derecha, una fuente de 3 A que inyecta hacia arriba.](img/cap04/fig-4-12.png)

*Planteo.*
Con tres fuentes independientes, $i = i_1 + i_2 + i_3$: las contribuciones de la fuente de 12 V, la de 24 V y la de 3 A, todas hacia abajo por el resistor de 3 Ω.
El libro usa un método distinto en cada circuito parcial (reducción, mallas y nodos); aquí los tres se resuelven con reducciones y divisores, y el análisis nodal se reserva para la verificación.
Se llama $l$ al nodo de la izquierda (el $+$ de la fuente de 12 V), $c$ al nodo central y $r$ al de la derecha.

*Ecuaciones.*
Con la fuente de 12 V sola, la de 24 V es un corto y el resistor de 8 Ω queda entre $l$ y $r$; la de 3 A está abierta.
De $l$ a $c$ hay dos caminos en paralelo, el resistor de 4 Ω directo y la serie de 8 Ω y 4 Ω que pasa por $r$, y ese paralelo queda en serie con el resistor de 3 Ω:

$$
i_1 = \frac{12}{4 \parallel (8 + 4) + 3}
$$

Con la fuente de 24 V sola, la de 12 V es un corto y $l$ queda unido a la referencia: el resistor de 4 Ω entre $l$ y $c$ está en paralelo con el de 3 Ω.
Queda un solo lazo, con la fuente, el resistor de 8 Ω, el de 4 Ω entre $r$ y $c$ y ese paralelo, y la corriente del lazo se reparte entre los dos resistores del paralelo:

$$
I = \frac{24}{8 + 4 + 4 \parallel 3},
\qquad
|i_2| = \frac{4}{4 + 3}\, I
$$

El terminal $+$ de la fuente de 24 V está en $l$, es decir, en la referencia; el otro terminal queda a $-24\,\text{V}$, y la corriente circula de la referencia hacia $c$: sube por el resistor de 3 Ω, e $i_2$ es negativa.

Con la fuente de 3 A sola, las dos fuentes de tensión son cortos.
Los 3 A que entran en $r$ se reparten entre el resistor de 8 Ω, que va a la referencia, y la rama formada por el resistor de 4 Ω en serie con $4 \parallel 3$; la corriente de esa rama se reparte después como en el caso anterior:

$$
I' = \frac{8}{8 + (4 + 4 \parallel 3)} \cdot 3,
\qquad
i_3 = \frac{4}{4 + 3}\, I'
$$

*Solución.*

$$
4 \parallel 12 = 3\,\Omega,
\qquad
i_1 = \frac{12}{3 + 3} = 2\,\text{A}
$$

$$
4 \parallel 3 = \frac{12}{7}\,\Omega,
\qquad
I = \frac{24}{96/7} = 1.75\,\text{A},
\qquad
i_2 = -\frac{4}{7} \cdot 1.75 = -1\,\text{A}
$$

$$
I' = \frac{8}{96/7} \cdot 3 = 1.75\,\text{A},
\qquad
i_3 = \frac{4}{7} \cdot 1.75 = 1\,\text{A}
$$

$$
i = i_1 + i_2 + i_3 = 2 - 1 + 1 = 2\,\text{A}
$$

*Verificación.*
Con las tres fuentes a la vez, $v_l = 12\,\text{V}$ y el terminal $-$ de la fuente de 24 V está a $12 - 24 = -12\,\text{V}$.
Las incógnitas son $v_c$ y $v_r$:

$$
\begin{aligned}
\text{nodo } c:&\quad \frac{12 - v_c}{4} + \frac{v_r - v_c}{4} = \frac{v_c}{3} \\
\text{nodo } r:&\quad 3 = \frac{v_r - v_c}{4} + \frac{v_r + 12}{8}
\end{aligned}
\quad\Rightarrow\quad
v_c = 6\,\text{V},\;\; v_r = 8\,\text{V}
$$

e $i = v_c/3 = 2\,\text{A}$.
Balance de potencia: por el resistor de 8 Ω circulan $(8 + 12)/8 = 2.5\,\text{A}$ de $r$ hacia la fuente de 24 V, que la atraviesan del terminal $-$ al $+$, así que esa fuente entrega $60\,\text{W}$; la de 3 A entrega $3 \cdot 8 = 24\,\text{W}$; del terminal $+$ de la fuente de 12 V salen $1.5\,\text{A}$ hacia $c$ y le llegan $2.5\,\text{A}$ desde la fuente de 24 V, de modo que absorbe $12 \cdot 1 = 12\,\text{W}$.
Los resistores absorben $9 + 1 + 12 + 50 = 72\,\text{W}$ (4 Ω entre $l$ y $c$, 4 Ω entre $c$ y $r$, 3 Ω y 8 Ω), y $72 + 12 = 60 + 24 = 84\,\text{W}$.

??? example "Código del ejemplo 4.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_5.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_5.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_5.m"
        ```

#### Problema de práctica 4.5: superposición con tres fuentes en un lazo

Se pide, por superposición, la corriente $I$ del resistor de 8 Ω de la figura 4.14, en un lazo con una fuente de 16 V, una de 12 V y una fuente de 4 A en paralelo con un resistor de 2 Ω (p. 135).
Respuesta del libro: $I = 0.75\,\text{A}$.

![Circuito del problema de práctica 4.5: a la izquierda, una fuente de 16 V (+ arriba); en la rama superior, un resistor de 6 Ω, el paralelo de un resistor de 2 Ω y una fuente de 4 A cuya flecha apunta a la derecha, y un resistor de 8 Ω por el que circula I hacia la derecha; a la derecha, una fuente de 12 V (+ arriba).](img/cap04/fig-4-14.png)

*Planteo.*
Se llama $a$ al extremo izquierdo del paralelo de 2 Ω y 4 A, y $b$ al derecho.
La corriente pedida es $I = I_1 + I_2 + I_3$, las contribuciones de la fuente de 16 V, la de 12 V y la de 4 A, todas hacia la derecha por el resistor de 8 Ω.
Una fuente de tensión apagada es un cortocircuito y una de corriente apagada, un circuito abierto.

*Ecuaciones.*
Con la fuente de 4 A abierta, el lazo tiene los tres resistores en serie, $6 + 2 + 8 = 16\,\Omega$, y cada fuente de tensión sola impulsa su corriente por ellos.
Con las fuentes de tensión en cortocircuito, la fuente de 4 A lleva su corriente de $a$ a $b$ y ésta vuelve de $b$ a $a$ por dos caminos: el resistor de 2 Ω, o el resto del lazo, $8 + 6 = 14\,\Omega$, que recorre el resistor de 8 Ω hacia la derecha:

$$
I_1 = \frac{16}{16},
\qquad
I_2 = -\frac{12}{16},
\qquad
I_3 = \frac{2}{2 + 14} \cdot 4
$$

$I_2$ es negativa porque la fuente de 12 V, con el $+$ arriba, impulsa corriente hacia la izquierda por el resistor de 8 Ω.

*Solución.*

$$
I_1 = 1\,\text{A},
\qquad
I_2 = -0.75\,\text{A},
\qquad
I_3 = 0.5\,\text{A},
\qquad
I = 1 - 0.75 + 0.5 = 0.75\,\text{A}
$$

*Verificación.*
Con las tres fuentes, la corriente del resistor de 2 Ω, de $a$ hacia $b$, es $I - 4$ (la LCK en $b$), y la LTK del lazo es

$$
16 - 6I - 2(I - 4) - 8I - 12 = 0
\quad\Rightarrow\quad
16\,I = 12,
\qquad
I = 0.75\,\text{A}
$$

Tensiones: $v_a = 16 - 6 \cdot 0.75 = 11.5\,\text{V}$, $v_b = 12 + 8 \cdot 0.75 = 18\,\text{V}$; por el resistor de 2 Ω circulan $3.25\,\text{A}$ de $b$ hacia $a$.
Balance de potencia: la fuente de 16 V entrega $12\,\text{W}$; la de 4 A lleva su corriente de 11.5 V a 18 V y entrega $4 \cdot 6.5 = 26\,\text{W}$; a la de 12 V le entran 0.75 A por el terminal $+$ y absorbe $9\,\text{W}$.
Los resistores de 6 Ω, 2 Ω y 8 Ω absorben $3.375 + 21.125 + 4.5 = 29\,\text{W}$, y $29 + 9 = 12 + 26 = 38\,\text{W}$.

??? example "Código del problema de práctica 4.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_5.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_5.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_5.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_5.m"
        ```

### Ejemplo propio 4.2: dos generadores y la corriente de una línea

Una red de cd tiene tres barras unidas por tres líneas y una carga en la barra 3, que es su único camino a la referencia:

| Elemento | Entre nodos | Valor |
|:--|:--|:--|
| Generador G1 (fuente de corriente) | de 0 hacia la barra 1 | $I_1 = 10\,\text{A}$ |
| Generador G2 (fuente de corriente) | de 0 hacia la barra 2 | $I_2 = 5\,\text{A}$ |
| Línea 1-2 | 1 y 2 | $1\,\Omega$ |
| Línea 1-3 | 1 y 3 | $2\,\Omega$ |
| Línea 2-3 | 2 y 3 | $2\,\Omega$ |
| Carga | 3 y 0 | $5\,\Omega$ |

![Esquema de la red de tres barras con dos generadores. Las barras 1, 2 y 3 están en fila: una línea de 1 Ω une 1 con 2, una de 2 Ω une 2 con 3 y otra de 2 Ω une 1 con 3 por un conductor superior. Las corrientes de referencia i12, i23 e i13 van hacia la derecha: de 1 a 2, de 2 a 3 y de 1 a 3. Desde el conductor inferior, la referencia 0 (tierra), la fuente de corriente G1 inyecta I1 = 10 A hacia la barra 1 y la fuente G2 inyecta I2 = 5 A hacia la barra 2; la carga de 5 Ω va de la barra 3 a la referencia.](img/cap04/esquema-dos-generadores.png)

Se pide la corriente de cada línea por superposición, la parte de cada generador en la línea 1-3, y comprobar que las pérdidas de esa línea no se superponen.

*Planteo.*
Toda la corriente inyectada termina en la barra 3, porque es el único camino a la referencia.
Con G1 sola, sus 10 A van de la barra 1 a la barra 3 por dos caminos en paralelo: directo, por la línea 1-3 (2 Ω), o pasando por la barra 2, por las líneas 1-2 y 2-3 (3 Ω).
Con G2 sola, sus 5 A van de la barra 2 a la 3 directo (2 Ω) o pasando por la barra 1 (3 Ω).
Cada caso es un divisor de corriente entre dos ramas.

*Ecuaciones.*
Con una corriente $I$ que se reparte entre un camino de 2 Ω y otro de 3 Ω, el divisor de corriente da

$$
i_{\text{directo}} = \frac{3}{2 + 3}\, I,
\qquad
i_{\text{otro}} = \frac{2}{2 + 3}\, I
$$

y cada corriente de línea es la suma de las partes de G1 y de G2, con el signo que da su sentido de referencia.

*Solución.*
Divisor con G1: por el camino directo va la fracción $3/(2 + 3) = 0.6$ y por el otro $0.4$.
Divisor con G2: por el camino directo va $0.6$ y por el que pasa por la barra 1, $0.4$; ese camino recorre la línea 1-2 de la barra 2 a la 1 y la línea 1-3 de la 1 a la 3.
Con los sentidos 1→2, 1→3 y 2→3 como referencia:

| Línea | Sólo G1 (10 A) | Sólo G2 (5 A) | Total |
|:--|:--|:--|:--|
| 1-2 | $0.4 \cdot 10 = 4\,\text{A}$ | $-0.4 \cdot 5 = -2\,\text{A}$ | $2\,\text{A}$ |
| 1-3 | $0.6 \cdot 10 = 6\,\text{A}$ | $0.4 \cdot 5 = 2\,\text{A}$ | $8\,\text{A}$ |
| 2-3 | $0.4 \cdot 10 = 4\,\text{A}$ | $0.6 \cdot 5 = 3\,\text{A}$ | $7\,\text{A}$ |

La corriente de la línea 1-3 es, para cualquier par de inyecciones,

$$
i_{13} = 0.6\,I_1 + 0.4\,I_2
$$

Los coeficientes $0.6$ y $0.4$ son propiedades de la red, no del despacho: dicen cuánto sube la corriente de la línea por cada amperio adicional de cada generador.

*Verificación por análisis nodal.*
Con la matriz de conductancias formada por inspección,

$$
\begin{bmatrix} 1.5 & -1 & -0.5 \\ -1 & 1.5 & -0.5 \\ -0.5 & -0.5 & 1.2 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}
=
\begin{bmatrix} 10 \\ 5 \\ 0 \end{bmatrix}
\quad\Rightarrow\quad
v_1 = 91\,\text{V},\;\; v_2 = 89\,\text{V},\;\; v_3 = 75\,\text{V}
$$

y las corrientes son $(91 - 89)/1 = 2\,\text{A}$, $(91 - 75)/2 = 8\,\text{A}$ y $(89 - 75)/2 = 7\,\text{A}$.
LCK en la barra 3: llegan $8 + 7 = 15\,\text{A}$ y la carga toma $75/5 = 15\,\text{A}$.
Los generadores entregan $10 \cdot 91 + 5 \cdot 89 = 1355\,\text{W}$; la carga absorbe $1125\,\text{W}$ y las líneas $4 + 128 + 98 = 230\,\text{W}$.

*La potencia no se superpone.*
Con G1 sola la línea 1-3 disiparía $2 \cdot 6^2 = 72\,\text{W}$, y con G2 sola $2 \cdot 2^2 = 8\,\text{W}$; la suma, 80 W, no es la pérdida real, $2 \cdot 8^2 = 128\,\text{W}$.
La diferencia, 48 W, es el término cruzado $2R\,i' i'' = 2 \cdot 2 \cdot 6 \cdot 2$.

*Lectura de redes de potencia.*
Si la línea 1-3 tuviera un límite térmico de 7.8 A, habría que bajar su corriente 0.2 A.
Pasar generación de G1 a G2 cambia $i_{13}$ en $0.4 - 0.6 = -0.2\,\text{A}$ por cada amperio trasladado: basta con mover 1 A (despacho $I_1 = 9$, $I_2 = 6\,\text{A}$, que da $i_{13} = 7.8\,\text{A}$ sin cambiar la demanda).
Ese es el razonamiento de un **redespacho** por congestión.
En el flujo de carga de cd los coeficientes equivalentes se llaman **factores de distribución de transferencia de potencia** (PTDF): la fracción de una transferencia entre dos barras que circula por cada línea.
Se calculan con la matriz nodal de la red, una vez, y valen mientras la topología no cambie; abrir o cerrar una línea los cambia todos, y por eso la optimización de topología es una herramienta para aliviar congestiones.

??? example "Código del ejemplo propio 4.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/propio_4_2.cir"
        ```

    === "Python"

        ```python title="propio_4_2.py"
        --8<-- "src/course/apuntes/cap04/propio_4_2.py"
        ```

    === "Octave"

        ```matlab title="propio_4_2.m"
        --8<-- "src/course/apuntes/cap04/propio_4_2.m"
        ```

*Libro: sección 4.3, figuras 4.6–4.14, ejemplos 4.3–4.5, pp. 130–135.*

## 4.4 Transformación de fuentes

### Dos fuentes reales que no se distinguen desde afuera

Dos circuitos son **equivalentes** en un par de terminales cuando, vistos desde ahí, imponen la misma ley entre tensión y corriente; el comportamiento interno puede ser distinto.
Una fuente de tensión $v_s$ con un resistor $R$ en serie y una fuente de corriente $i_s$ con el mismo $R$ en paralelo son equivalentes si se elige $i_s$ adecuadamente.

![Transformación de fuentes: a la izquierda, fuente de tensión vs (terminal + arriba) en serie con un resistor R entre los terminales a y b; a la derecha, fuente de corriente is que apunta hacia a, en paralelo con un resistor R; una flecha doble indica que son intercambiables.](img/cap04/fig-4-15.png)

Para encontrar la condición basta comparar dos situaciones extremas en los terminales $a$-$b$:

- en circuito abierto, la serie da $v_{ab} = v_s$ (no circula corriente por $R$) y el paralelo da $v_{ab} = i_s R$ (toda la corriente de la fuente pasa por $R$);
- en cortocircuito, la serie da $i_{ab} = v_s/R$ y el paralelo da $i_{ab} = i_s$ (el resistor queda en paralelo con un corto y no toma corriente).

Las dos coinciden con la misma condición:

$$
v_s = i_s R
\qquad \text{o} \qquad
i_s = \frac{v_s}{R}
\tag{4.5}
$$

En (4.5), $v_s$ es la tensión de la fuente de la forma serie, $i_s$ la corriente de la fuente de la forma paralelo y $R$ la resistencia, la misma en las dos.

Como la relación $v$-$i$ de las dos es una recta, coincidir en dos puntos es coincidir en todos.
Se comprueba escribiendo la ley de cada circuito, con $i_{ab}$ la corriente que sale por $a$ hacia lo que se conecte entre los terminales.
En la forma serie, la LTK da la tensión de la fuente menos la caída en $R$; en la forma paralelo, la LCK en $a$ dice que la corriente de la fuente se reparte entre $R$ y la salida:

$$
\text{serie:}\quad v_{ab} = v_s - R\,i_{ab}
\qquad\qquad
\text{paralelo:}\quad i_{ab} = i_s - \frac{v_{ab}}{R}
\;\Rightarrow\;
v_{ab} = R\,i_s - R\,i_{ab}
$$

Las dos rectas tienen que coincidir término a término.
La pendiente, $-R$, obliga a que el resistor sea el mismo en las dos formas; la ordenada al origen, a que $v_s = R\,i_s$.
El libro llega a (4.5) con otro par de comprobaciones (p. 136): con las fuentes apagadas las dos formas presentan la misma resistencia $R$ entre los terminales, y las corrientes de cortocircuito, $v_s/R$ e $i_s$, tienen que ser iguales.

La transformación, como la conversión estrella-delta del capítulo 2, no altera el resto del circuito: lo que está conectado a $a$ y $b$ conserva sus tensiones y corrientes.
Sí cambia el número de nodos, porque la forma serie tiene un nodo interno, entre la fuente y el resistor, que en la forma paralelo no existe.
Por eso es útil antes de un análisis por inspección (sección 3.6): con todas las fuentes en la forma de corriente, la matriz de conductancias se escribe directamente y con un nodo menos por cada fuente transformada.

Reglas de uso:

- la flecha de la fuente de corriente apunta hacia el terminal donde estaba el $+$ de la fuente de tensión;
- el resistor es el **mismo** en los dos circuitos, sólo cambia de serie a paralelo;
- no se puede transformar una fuente de tensión ideal ($R = 0$ daría $i_s$ infinita) ni una de corriente ideal ($R = \infty$ daría $v_s$ infinita);
- vale también para fuentes dependientes (figura 4.16 del libro), siempre que la variable de control no desaparezca en la transformación: si el resistor que se mueve es el que lleva la tensión o la corriente de control, hay que reescribir antes el control en términos de otra variable.

!!! note "Equivalentes hacia afuera, no hacia adentro"
    En vacío la versión serie no disipa nada en $R$, mientras que la versión paralelo disipa $i_s^2 R$.
    Las dos entregan lo mismo a la carga, pero la potencia interna es distinta.
    La transformación sirve para calcular lo que ocurre **fuera** del par de terminales, nunca la potencia del resistor transformado.

Con números (datos supuestos: $v_s = 12\,\text{V}$ y $R = 4\,\Omega$, de modo que $i_s = 3\,\text{A}$): en vacío, el resistor de la forma serie no disipa nada y el de la forma paralelo disipa $3^2 \cdot 4 = 36\,\text{W}$; en cortocircuito ocurre lo contrario, $12^2/4 = 36\,\text{W}$ en la forma serie y nada en la paralelo.
Con una carga de $4\,\Omega$ la tensión en los terminales es de 6 V en las dos formas y la carga recibe 9 W en las dos; en ese caso particular, $R_L = R$, también coincide la potencia interna, 9 W.

Una fuente dependiente se transforma con la misma regla (figura 4.16 del libro): una fuente de tensión controlada de valor $k\,v_x$ en serie con $R$ equivale a una fuente de corriente controlada de valor $k\,v_x/R$ en paralelo con $R$, y al revés.
La fuente transformada sigue siendo dependiente, con la misma variable de control y otra ganancia, con otras unidades.

### Cómo se usa

La transformación sirve para reducir paso a paso un circuito en escalera, alternando entre las dos formas según convenga:

- resistores en **serie** se suman directamente con la forma de **tensión**;
- resistores en **paralelo** y fuentes de corriente en paralelo se combinan directamente con la forma de **corriente** (las conductancias se suman y las corrientes también).

Una fuente de tensión sin resistor en serie no se puede transformar y queda como está; es el caso de la fuente de 18 V del ejemplo 4.7.
El ejemplo 4.6 reduce un circuito con dos fuentes independientes hasta dejar un divisor de corriente, y el 4.7 combina la transformación con una fuente controlada.

### Ejemplo 4.6 del libro: reducción por transformaciones

Se pide la tensión $v_o$ del resistor de 8 Ω de la figura 4.17, que tiene a su izquierda una fuente de 3 A y a su derecha una de 12 V (p. 137).

![Circuito del ejemplo 4.6: a la izquierda, un resistor de 4 Ω y una fuente de 3 A que apunta hacia abajo, en paralelo; un resistor de 2 Ω los une con un nodo del que baja un resistor de 8 Ω con la tensión vo (+ arriba); un resistor de 3 Ω llega a la fuente de 12 V (+ arriba), a la derecha.](img/cap04/fig-4-17.png)

*Planteo.*
El resistor de 8 Ω, donde se mide $v_o$, no se modifica.
Lo que está a cada lado se convierte a la forma de corriente, para que al final todo quede en paralelo con ese resistor.
A la izquierda hay un resistor de 2 Ω en serie, que sólo se puede sumar en la forma de tensión: esa parte necesita dos transformaciones.

*Ecuaciones.*
Cada paso aplica (4.5) o una combinación en serie o en paralelo:

1. La fuente de 3 A, con la flecha hacia abajo, en paralelo con 4 Ω pasa a una fuente de $3 \cdot 4 = 12\,\text{V}$ en serie con 4 Ω, con el $+$ abajo, hacia donde apuntaba la flecha.
2. Los 4 Ω quedan en serie con los 2 Ω: 12 V en serie con $6\,\Omega$.
3. De vuelta a la forma de corriente: $12/6 = 2\,\text{A}$ en paralelo con 6 Ω, con la flecha hacia abajo.
4. A la derecha, la fuente de 12 V, con el $+$ arriba, en serie con 3 Ω pasa a $12/3 = 4\,\text{A}$ en paralelo con 3 Ω, con la flecha hacia arriba.
5. Las dos fuentes de corriente están en paralelo y tienen sentidos opuestos: $4 - 2 = 2\,\text{A}$ hacia arriba; los resistores de 6 Ω y 3 Ω en paralelo dan $2\,\Omega$.

Queda una fuente de 2 A que inyecta en el nodo superior, en paralelo con 2 Ω y con el resistor de 8 Ω.

*Solución.*
La tensión del paralelo es la corriente de la fuente por la resistencia equivalente:

$$
v_o = 2 \cdot (2 \parallel 8) = 2 \cdot 1.6 = 3.2\,\text{V},
\qquad
i = \frac{v_o}{8} = 0.4\,\text{A}
$$

El mismo valor de $i$ se obtiene del divisor de corriente, $2 \cdot 2/(2 + 8)$.

*Verificación.*
En el circuito original, con $v_l$ la tensión del nodo de la izquierda (sobre el resistor de 4 Ω y la fuente de 3 A) y $v_m = v_o$ la del nodo central, la LCK con las corrientes que salen de cada nodo es

$$
\begin{aligned}
\text{nodo } l:&\quad \frac{v_l}{4} + 3 + \frac{v_l - v_m}{2} = 0 \\
\text{nodo } m:&\quad \frac{v_m - v_l}{2} + \frac{v_m}{8} + \frac{v_m - 12}{3} = 0
\end{aligned}
\quad\Rightarrow\quad
v_l = -1.8667\,\text{V},\;\; v_m = 3.2\,\text{V}
$$

Balance de potencia: de la fuente de 12 V salen $(12 - 3.2)/3 = 2.9333\,\text{A}$ y entrega $35.2\,\text{W}$; la corriente de la fuente de 3 A va del nodo $l$, a $-1.8667\,\text{V}$, a la referencia, de modo que entrega $3 \cdot 1.8667 = 5.6\,\text{W}$; en total, $40.8\,\text{W}$.
Los resistores de 4 Ω, 2 Ω, 8 Ω y 3 Ω absorben $0.871 + 12.836 + 1.280 + 25.813 = 40.800\,\text{W}$.
El resistor de 2 Ω del circuito reducido disiparía $3.2^2/2 = 5.12\,\text{W}$, que no corresponde a ningún elemento real: la reducción conserva $v_o$, no las potencias internas.

??? example "Código del ejemplo 4.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_6.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_6.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_6.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 4.6, p. 137, dice $v_o\ (8 \parallel 2)(2\,\text{A})$; debe decir $v_o = (8 \parallel 2)(2\,\text{A})$, porque falta el signo igual entre $v_o$ y el producto.

#### Problema de práctica 4.6: reducción con una fuente de tensión entre dos nodos

Se pide, por transformación de fuentes, la corriente $i_o$ del resistor de 7 Ω de la figura 4.19, en un circuito con fuentes de 5 A, 3 A y 5 V (p. 137).
Respuesta del libro: $i_o = 1.78\,\text{A}$.

![Circuito del problema de práctica 4.6: de izquierda a derecha, un resistor de 6 Ω, una fuente de 5 A que inyecta hacia arriba y un resistor de 3 Ω, en paralelo entre el conductor superior izquierdo y la referencia; en el conductor superior, una fuente de 5 V con el − a la izquierda y el + a la derecha; después, un resistor de 7 Ω por el que baja io y una fuente de 3 A que inyecta hacia arriba; un resistor de 1 Ω en el conductor superior lleva a un resistor de 4 Ω que baja a la referencia.](img/cap04/fig-4-19.png)

*Planteo.*
Se llama 1 al nodo de la izquierda (6 Ω, 5 A y 3 Ω), 2 al del resistor de 7 Ω y la fuente de 3 A, y 3 al que une los resistores de 1 Ω y 4 Ω.
El resistor de 7 Ω no se toca; todo lo demás se lleva a la forma de corriente en paralelo con él.
La fuente de 5 V no tiene un resistor en serie propio, pero sí lo tendrá cuando el nodo 1 pase a la forma de tensión.

*Ecuaciones.*

1. En el nodo 1, los resistores de 6 Ω y 3 Ω en paralelo dan $2\,\Omega$, con la fuente de 5 A: en la forma de tensión, $5 \cdot 2 = 10\,\text{V}$ en serie con 2 Ω, con el $+$ hacia el nodo 1.
2. La fuente de 5 V queda en serie con esa, en el mismo sentido: $15\,\text{V}$ en serie con 2 Ω, hasta el nodo 2.
3. De vuelta a la forma de corriente: $15/2 = 7.5\,\text{A}$ que inyectan en el nodo 2, en paralelo con 2 Ω.
4. A la derecha, los resistores de 1 Ω y 4 Ω están en serie: $5\,\Omega$ del nodo 2 a la referencia.

En el nodo 2 quedan las fuentes de 7.5 A y 3 A en paralelo con 2 Ω, 7 Ω y 5 Ω:

$$
R_{eq} = \frac{1}{\tfrac12 + \tfrac17 + \tfrac15},
\qquad
v_2 = (7.5 + 3)\,R_{eq},
\qquad
i_o = \frac{v_2}{7}
$$

*Solución.*

$$
R_{eq} = \frac{70}{59} = 1.18644\,\Omega,
\qquad
v_2 = 10.5 \cdot 1.18644 = 12.4576\,\text{V},
\qquad
i_o = \frac{105}{59} = 1.7797\,\text{A}
$$

El libro redondea a 1.78 A.

*Verificación.*
En el circuito original, el nodo 1 y el nodo 2 forman un supernodo, con $v_2 = v_1 + 5$, y la LCK en el nodo 3 da $v_3 = 0.8\,v_2$.
La LCK del supernodo es

$$
\frac{v_1}{6} + \frac{v_1}{3} + \frac{v_2}{7} + \frac{v_2 - v_3}{1} = 5 + 3
\quad\Rightarrow\quad
0.5\,(v_2 - 5) + \left(\tfrac17 + 0.2\right) v_2 = 8
$$

que da $v_2 = 12.4576\,\text{V}$, $v_1 = 7.4576\,\text{V}$ y $v_3 = 9.9661\,\text{V}$.
Balance de potencia: la fuente de 5 A entrega $37.288\,\text{W}$, la de 3 A $37.373\,\text{W}$, y la de 5 V, recorrida por $5 - 7.4576/2 = 1.2712\,\text{A}$ del nodo 1 al nodo 2 (sale por su $+$), $6.356\,\text{W}$; en total, $81.017\,\text{W}$.
Los resistores de 6 Ω, 3 Ω, 7 Ω, 1 Ω y 4 Ω absorben $9.269 + 18.539 + 22.170 + 6.208 + 24.831 = 81.017\,\text{W}$.

??? example "Código del problema de práctica 4.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_6.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_6.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_6.m"
        ```

### Ejemplo 4.7 del libro: transformación con una fuente controlada

Se pide la tensión $v_x$ del circuito de la figura 4.20, que tiene dos fuentes de tensión y una fuente de corriente controlada por la misma $v_x$ (p. 138).

![Circuito del ejemplo 4.7: una fuente de 6 V (+ arriba) en serie con un resistor de 2 Ω llega a un nodo del que baja otro resistor de 2 Ω, con la tensión vx (+ arriba); entre ese nodo y el de la fuente de 18 V (+ arriba), a la derecha, están en paralelo una fuente controlada de corriente 0.25vx, que apunta hacia el nodo de vx, y por encima un resistor de 4 Ω.](img/cap04/fig-4-20.png)

*Planteo.*
La tensión $v_x$ es la del nodo $x$, donde se unen los dos resistores de 2 Ω, respecto del conductor inferior.
La fuente controlada $0.25v_x$ está en paralelo con el resistor de 4 Ω y se puede transformar.
La fuente de 6 V tiene un resistor de 2 Ω en serie y también; la de 18 V no tiene resistor en serie y queda como está.
La variable de control no se pierde en ningún paso: aunque el resistor que lleva $v_x$ se combina con otro, el nodo $x$ y la referencia siguen existiendo, y $v_x$ es la tensión entre ellos.

*Ecuaciones.*

1. La fuente $0.25v_x$ en paralelo con 4 Ω pasa a una fuente de tensión de $4 \cdot 0.25v_x = v_x$ en serie con 4 Ω, con el $+$ hacia $x$, adonde apuntaba la flecha.
2. La fuente de 6 V en serie con 2 Ω pasa a $3\,\text{A}$ en paralelo con 2 Ω; con el otro resistor de 2 Ω, $3\,\text{A}$ en paralelo con $1\,\Omega$, y de vuelta a la forma de tensión, $3\,\text{V}$ en serie con $1\,\Omega$.

Queda un solo lazo.
Con la corriente $i$ en sentido horario, que sale de la fuente de 3 V por su terminal $+$, pasa por el resistor de 1 Ω, llega a $x$, recorre el resistor de 4 Ω y entra por el terminal $+$ a la fuente $v_x$ y a la de 18 V, la LTK es

$$
-3 + 1\,i + 4i + v_x + 18 = 0
\tag{4.7.1}
$$

La tensión del nodo $x$ es la de la fuente de 3 V menos la caída en el resistor de 1 Ω:

$$
v_x = 3 - i
\tag{4.7.2}
$$

*Solución.*
Sustituyendo (4.7.2) en (4.7.1),

$$
15 + 5i + 3 - i = 0
\quad\Rightarrow\quad
i = -4.5\,\text{A},
\qquad
v_x = 3 - (-4.5) = 7.5\,\text{V}
$$

El signo de $i$ indica que la corriente real va de la fuente de 18 V hacia el nodo $x$.

*Verificación.*
En el circuito original, sin transformar nada, la LCK en el nodo $x$ con las corrientes que salen por los tres resistores y la que inyecta la fuente controlada es

$$
\frac{v_x - 6}{2} + \frac{v_x}{2} + \frac{v_x - 18}{4} - 0.25v_x = 0
$$

Los términos $v_x/4$ y $-0.25v_x$ se cancelan y queda $v_x = 6/2 + 18/4 = 7.5\,\text{V}$.
La corriente $i$ del lazo reducido es, en el original, la que va de $x$ hacia la fuente de 18 V por el resistor de 4 Ω y por la fuente controlada: $(7.5 - 18)/4 - 0.25 \cdot 7.5 = -2.625 - 1.875 = -4.5\,\text{A}$.
Balance de potencia: de la fuente de 18 V salen $4.5\,\text{A}$ y entrega $81\,\text{W}$; a la de 6 V le entran $0.75\,\text{A}$ por el terminal $+$ y absorbe $4.5\,\text{W}$; la fuente controlada lleva $1.875\,\text{A}$ desde el nodo de 18 V hasta $x$, a 7.5 V, y absorbe $1.875 \cdot 10.5 = 19.6875\,\text{W}$; los tres resistores absorben $1.125 + 28.125 + 27.5625 = 56.8125\,\text{W}$.
La suma de lo absorbido, $4.5 + 19.6875 + 56.8125$, da los $81\,\text{W}$.

??? example "Código del ejemplo 4.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_7.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_7.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_7.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 4.7, p. 138, dice «la fuente de tensión de 3 Ω»; debe decir **3 V**, porque es la fuente de 3 V de la figura 4.21b.

#### Problema de práctica 4.7: transformación de una fuente controlada por corriente

Se pide, por transformación de fuentes, la corriente $i_x$ del resistor de 10 Ω de la figura 4.22, en un circuito con una fuente de 4 A y una fuente de tensión controlada $2i_x$ (p. 138).
Respuesta del libro: $i_x = 1.176\,\text{A}$.

!!! warning "Errata del libro"
    P. 138, el recuadro del problema de práctica que sigue al ejemplo 4.7 dice «Problema de práctica 4.4»; debe decir **4.7**, porque así lo numera el pie de la figura 4.22.

![Circuito del problema de práctica 4.7: una fuente de 4 A inyecta hacia arriba en el nodo superior, del que bajan un resistor de 10 Ω, recorrido por ix hacia abajo, y una rama con un resistor de 5 Ω en el conductor superior y la fuente de tensión controlada 2ix, con el − arriba y el + abajo.](img/cap04/fig-4-22.png)

*Planteo.*
Se llama $t$ al nodo superior, de tensión $v$, y la referencia es el conductor inferior; como $i_x$ baja por el resistor de 10 Ω, $v = 10\,i_x$.
La fuente controlada está en serie con el resistor de 5 Ω y se puede transformar; el resistor de 10 Ω, que lleva la variable de control, se deja como está.

*Ecuaciones.*
La fuente de tensión $2i_x$ en serie con 5 Ω pasa a una fuente de corriente de $2i_x/5 = 0.4\,i_x$ en paralelo con 5 Ω.
La flecha apunta hacia el terminal $+$ de la fuente original, que está abajo: la fuente transformada saca $0.4\,i_x$ del nodo $t$.
Queda un solo nodo con tres resistores y dos fuentes de corriente, y su LCK es

$$
4 = i_x + \frac{v}{5} + 0.4\,i_x = i_x + 2\,i_x + 0.4\,i_x
$$

*Solución.*

$$
3.4\,i_x = 4
\quad\Rightarrow\quad
i_x = \frac{20}{17} = 1.1765\,\text{A},
\qquad
v = 11.765\,\text{V}
$$

*Verificación.*
Sin transformar, la tensión del terminal superior de la fuente controlada es $-2i_x$, y la corriente que baja por la rama derecha es $(v + 2i_x)/5$; con $i_x = v/10$, la LCK en $t$ da $4 = 0.1\,v + 0.24\,v$, es decir $v = 11.765\,\text{V}$, igual que antes.
Balance de potencia: la fuente de 4 A entrega $47.059\,\text{W}$; por la rama derecha bajan $2.8235\,\text{A}$, que entran a la fuente controlada por su terminal $-$, de modo que ésta entrega $2.3529 \cdot 2.8235 = 6.644\,\text{W}$; los resistores de 10 Ω y 5 Ω absorben $13.841 + 39.862 = 53.702\,\text{W}$, la suma de lo entregado.

??? example "Código del problema de práctica 4.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_7.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_7.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_7.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_7.m"
        ```

### Ejemplo propio 4.3: reducción de una escalera

Se busca la tensión $v_B$ del circuito:

| Elemento | Entre nodos | Valor |
|:--|:--|:--|
| Fuente de tensión, en serie con un resistor | 0 y $A$ ($+$ hacia $A$) | $36\,\text{V}$ y $6\,\Omega$ |
| Resistor | $A$ y 0 | $12\,\Omega$ |
| Resistor | $A$ y $B$ | $2\,\Omega$ |
| Fuente de corriente | de 0 hacia $B$ | $3\,\text{A}$ |
| Resistor (carga) | $B$ y 0 | $12\,\Omega$ |

![Esquema de la escalera. A la izquierda, la fuente de 36 V con el + arriba sube desde el conductor inferior, la referencia 0, y un resistor de 6 Ω la une con el nodo A; de A baja un resistor de 12 Ω a la referencia; un resistor de 2 Ω une A con el nodo B; de la referencia sube hacia B una fuente de corriente de 3 A, y a la derecha la carga de 12 Ω baja de B a la referencia, con su tensión vB, el + arriba.](img/cap04/esquema-escalera.png)

*Planteo.*
Se reduce desde la izquierda hasta dejar una sola fuente de corriente en paralelo con la carga.

*Ecuaciones.*

1. La fuente de 36 V con 6 Ω en serie pasa a $36/6 = 6\,\text{A}$ en paralelo con 6 Ω.
2. Los 6 Ω quedan en paralelo con los 12 Ω: $6 \parallel 12 = 4\,\Omega$, con la fuente de 6 A.
3. Se vuelve a la forma de tensión: $6 \cdot 4 = 24\,\text{V}$ en serie con 4 Ω; sumando el resistor de 2 Ω, $24\,\text{V}$ en serie con 6 Ω.
4. Otra vez a corriente: $24/6 = 4\,\text{A}$ en paralelo con 6 Ω, inyectados en $B$.
5. En $B$ se suman las dos fuentes de corriente, $4 + 3 = 7\,\text{A}$, y los dos resistores en paralelo, $6 \parallel 12 = 4\,\Omega$.

*Solución.*

$$
v_B = 7\,\text{A} \cdot 4\,\Omega = 28\,\text{V}
$$

*Verificación por análisis nodal.*
Con las conductancias en siemens y la convención «resistores salen, fuentes entran»:

$$
\begin{bmatrix} \tfrac16 + \tfrac1{12} + \tfrac12 & -\tfrac12 \\[2pt] -\tfrac12 & \tfrac12 + \tfrac1{12} \end{bmatrix}
\begin{bmatrix} v_A \\ v_B \end{bmatrix}
=
\begin{bmatrix} 36/6 \\ 3 \end{bmatrix}
\quad\Rightarrow\quad
v_A = 26.67\,\text{V},\;\; v_B = 28\,\text{V}
$$

*Balance de potencia en el circuito original.*
Por la fuente de 36 V circulan $(36 - 26.67)/6 = 1.556\,\text{A}$: entrega $56\,\text{W}$.
La de 3 A eleva su corriente hasta 28 V: entrega $84\,\text{W}$.
Los resistores absorben $14.52 + 59.26 + 0.89 + 65.33 = 140\,\text{W}$ (6 Ω, 12 Ω en $A$, 2 Ω y 12 Ω en $B$).
Las potencias de los pasos intermedios no sirven para este balance: en el paso 1, por ejemplo, el resistor de 6 Ω en paralelo disiparía $26.67^2/6 = 118.5\,\text{W}$, no los 14.52 W reales.

??? example "Código del ejemplo propio 4.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/propio_4_3.cir"
        ```

    === "Python"

        ```python title="propio_4_3.py"
        --8<-- "src/course/apuntes/cap04/propio_4_3.py"
        ```

    === "Octave"

        ```matlab title="propio_4_3.m"
        --8<-- "src/course/apuntes/cap04/propio_4_3.m"
        ```

*Libro: sección 4.4, ecuación (4.5), figuras 4.15–4.22, ejemplos 4.6–4.7, pp. 135–138.*

## 4.5 Teorema de Thevenin

### Qué dice

Muchas veces interesa un solo elemento que cambia (la **carga**) mientras el resto queda fijo: el parlante que se conecta a un amplificador, el instrumento que se conecta a un sensor, la demanda que varía en una barra de una red.
Resolver todo el circuito por cada valor de la carga requiere un trabajo innecesario.
El teorema de Thevenin dice que la parte fija, si es lineal, se comporta en sus dos terminales exactamente como una fuente de tensión $V_{\text{Th}}$ en serie con un resistor $R_{\text{Th}}$.

![Teorema de Thevenin: a) un circuito lineal de dos terminales a y b alimenta una carga con corriente I y tensión V; b) el mismo circuito reemplazado por una fuente VTh en serie con un resistor RTh, que alimenta la misma carga con la misma I y la misma V.](img/cap04/fig-4-23.png)

Los dos valores se identifican con dos experimentos sobre el circuito original, desconectada la carga:

$$
V_{\text{Th}} = v_{oc}
\tag{4.6}
$$

$$
R_{\text{Th}} = R_{\text{en}}
\tag{4.7}
$$

- $V_{\text{Th}}$ es la **tensión de circuito abierto** entre $a$ y $b$: en el equivalente, sin corriente, no cae nada en $R_{\text{Th}}$ y la tensión en los terminales es la de la fuente.
- $R_{\text{Th}}$ es la **resistencia de entrada** entre $a$ y $b$ con las fuentes independientes apagadas: en el equivalente, apagar la fuente deja sólo $R_{\text{Th}}$.

!!! warning "Errata del libro"
    P. 139, dice (4.6) en las dos ecuaciones; la segunda, $R_{\text{Th}} = R_{\text{en}}$, debe decir (4.7), porque la siguiente que numera el libro es la (4.8).

Visto como relación entre tensión y corriente, con $i$ saliendo del terminal $a$ hacia la carga, el equivalente es una recta:

$$
v = V_{\text{Th}} - R_{\text{Th}}\, i
$$

Su ordenada al origen es la tensión en vacío y su pendiente, con signo cambiado, es $R_{\text{Th}}$.
El teorema afirma que **cualquier** circuito lineal de dos terminales tiene una característica así, una recta, y por eso bastan dos números para describirlo (la demostración está en la sección 4.7).

### Cómo se calcula $R_{\text{Th}}$

Hay tres caminos; cuál conviene depende de qué fuentes tiene el circuito.

**Caso 1: sólo fuentes independientes.**
Se apagan todas (tensión: corto; corriente: abierto) y queda una red de resistores; $R_{\text{Th}}$ es su resistencia equivalente entre $a$ y $b$, por serie, paralelo o estrella-delta.

**Caso 2: hay fuentes dependientes.**
Las independientes se apagan, las dependientes no, y una red con fuentes dependientes no se reduce por serie y paralelo.
Se conecta en los terminales una **fuente de prueba**: una de tensión $v_o$, calculando la corriente $i_o$ que entrega, o una de corriente $i_o$, calculando la tensión $v_o$ que aparece.
En los dos casos

$$
R_{\text{Th}} = \frac{v_o}{i_o}
$$

con $i_o$ entrando al circuito por el terminal $a$ (convención pasiva vista desde el circuito).
Como el circuito es lineal, el valor de prueba es arbitrario: $v_o = 1\,\text{V}$ o $i_o = 1\,\text{A}$ ahorran una división.
La razón es que, con las fuentes independientes apagadas, el circuito ya no tiene ninguna excitación propia y la tensión en sus terminales es proporcional a la corriente que se le inyecta, $v_o = R_{\text{Th}}\,i_o$: el cociente es el mismo para cualquier valor de la fuente de prueba.
Las dos formas de la prueba dan el mismo resultado; conviene la fuente de corriente si después se plantea un análisis nodal (agrega un término conocido a la LCK del terminal) y la de tensión si se plantea un análisis de lazo.
El sentido de $i_o$ es parte de la definición: si se toma la corriente saliendo del circuito por $a$, el cociente cambia de signo.

**Tercer camino: circuito abierto y cortocircuito.**
Si el circuito tiene al menos una fuente independiente, $R_{\text{Th}} = v_{oc}/i_{sc}$, donde $i_{sc}$ es la corriente por un corto entre $a$ y $b$.
No exige apagar nada; se detalla en la sección 4.6.

!!! note "Resistencia de Thevenin negativa"
    Con fuentes dependientes, $R_{\text{Th}}$ puede resultar negativa: la corriente entra por el terminal $+$ y, sin embargo, el circuito entrega potencia.
    No es una contradicción: la potencia la aporta la fuente dependiente, que en un circuito real es un dispositivo activo (un transistor, un amplificador operacional) con su propia alimentación.
    El ejemplo 4.10, al final de la sección, es un caso así: $R_{\text{Th}} = -4\,\Omega$.

### Para qué sirve: la carga variable

Con el equivalente, la carga $R_L$ queda en un divisor de tensión:

$$
I_L = \frac{V_{\text{Th}}}{R_{\text{Th}} + R_L}
\tag{4.8a}
$$

$$
V_L = R_L I_L = \frac{R_L}{R_{\text{Th}} + R_L}\, V_{\text{Th}}
\tag{4.8b}
$$

Cada nuevo valor de la carga requiere una división.
En (4.8), $R_L$ es la resistencia de la carga, $I_L$ la corriente que le llega desde el terminal $a$ y $V_L$ la tensión entre $a$ y $b$.

!!! warning "Errata del libro"
    Texto que presenta (4.8), p. 140, dice «la corriente $V_L$ a través de la carga»; debe decir $I_L$, porque se trata de una corriente.

Las fórmulas (4.8) muestran también qué significa que $R_{\text{Th}}$ sea pequeña: la tensión en la carga casi no depende de la carga mientras $R_L \gg R_{\text{Th}}$.
Es la idea de **fortaleza** de una fuente o de una barra, que se retoma en la sección 4.6.

!!! tip "Procedimiento de Thevenin"
    1. Separar la carga y marcar los terminales $a$ y $b$.
    2. Calcular $v_{oc}$ con la carga desconectada, por cualquier método.
    3. Calcular $R_{\text{Th}}$: por reducción si sólo hay fuentes independientes; con fuente de prueba o con $v_{oc}/i_{sc}$ si hay dependientes.
    4. Volver a conectar la carga al equivalente y usar (4.8).
    5. Comprobar con un valor de carga resolviendo el circuito completo.

Los tres ejemplos del libro recorren los tres casos: sólo fuentes independientes (4.8), una fuente dependiente junto con una independiente (4.9) y sólo una fuente dependiente (4.10).

### Ejemplo 4.8 del libro: una carga que cambia

Se pide el equivalente de Thevenin del circuito de la figura 4.27 a la izquierda de $a$-$b$ y, con él, la corriente de la carga para $R_L = 6$, 16 y 36 Ω (pp. 140–141).

![Circuito del ejemplo 4.8: una fuente de 32 V (+ arriba) con un resistor de 4 Ω en serie; en derivación, un resistor de 12 Ω y una fuente de corriente de 2 A que inyecta hacia arriba; un resistor de 1 Ω llega al terminal a, y la carga variable RL va de a a b.](img/cap04/fig-4-27.png)

*Planteo.*
El circuito sólo tiene fuentes independientes, así que $R_{\text{Th}}$ se obtiene por reducción (caso 1).
El libro calcula $R_{\text{Th}}$ con las fuentes apagadas y $V_{\text{Th}}$ aparte, por análisis de lazo o nodal.
Aquí se obtienen los dos a la vez con transformaciones de fuente, y después se comprueba con la corriente de cortocircuito y con el circuito completo.

*Ecuaciones.*

1. La fuente de 32 V en serie con 4 Ω pasa a $32/4 = 8\,\text{A}$ en paralelo con 4 Ω.
2. En el mismo par de nodos están la fuente de 2 A y el resistor de 12 Ω: las corrientes se suman, $8 + 2 = 10\,\text{A}$, y los resistores se combinan, $4 \parallel 12 = 3\,\Omega$.
3. De vuelta a la forma de tensión: $10 \cdot 3 = 30\,\text{V}$ en serie con 3 Ω, y con el resistor de 1 Ω de salida, $30\,\text{V}$ en serie con $4\,\Omega$.

La resistencia coincide con la que se ve con las fuentes apagadas, $4 \parallel 12 + 1 = 4\,\Omega$, y la corriente de la carga es la de (4.8a):

$$
V_{\text{Th}} = 30\,\text{V},
\qquad
R_{\text{Th}} = 4\,\Omega,
\qquad
I_L = \frac{30}{4 + R_L}
$$

*Solución.*

| $R_L$ | $I_L = 30/(4 + R_L)$ | $V_L = R_L I_L$ | $P_L = V_L I_L$ |
|:--|:--|:--|:--|
| 6 Ω | 3 A | 18 V | 54 W |
| 16 Ω | 1.5 A | 24 V | 36 W |
| 36 Ω | 0.75 A | 27 V | 20.25 W |

Al crecer la carga, la tensión se acerca a los 30 V de vacío y la corriente baja.

*Verificación.*
Con $a$ unido a $b$, el resistor de 1 Ω queda entre el nodo interno (el del resistor de 12 Ω, a la tensión $v_m$) y la referencia, y la LCK de ese nodo, con la fuente de 32 V escrita en su forma de corriente, da

$$
10 = v_m\left(\frac14 + \frac1{12} + 1\right)
\quad\Rightarrow\quad
v_m = 7.5\,\text{V},
\qquad
i_{sc} = \frac{v_m}{1} = 7.5\,\text{A},
\qquad
\frac{v_{oc}}{i_{sc}} = \frac{30}{7.5} = 4\,\Omega
$$

Con la carga de 6 Ω en el circuito completo, la rama de salida tiene $1 + 6 = 7\,\Omega$:

$$
10 = v_m\left(\frac14 + \frac1{12} + \frac17\right)
\quad\Rightarrow\quad
v_m = 21\,\text{V},
\qquad
I_L = \frac{21}{7} = 3\,\text{A}
$$

Balance de potencia con esa carga: la fuente de 32 V entrega $32 \cdot (32 - 21)/4 = 88\,\text{W}$ y la de 2 A, $2 \cdot 21 = 42\,\text{W}$; los resistores de 4 Ω, 12 Ω, 1 Ω y 6 Ω absorben $30.25 + 36.75 + 9 + 54 = 130\,\text{W}$.
En el equivalente, $R_{\text{Th}}$ disiparía $4 \cdot 3^2 = 36\,\text{W}$, mientras que los tres resistores reales de la red disipan $76\,\text{W}$: el equivalente reproduce la carga, no las pérdidas internas.

??? example "Código del ejemplo 4.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_8.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_8.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_8.m"
        ```

#### Problema de práctica 4.8: equivalente de Thevenin y la corriente de una carga

Se pide el equivalente de Thevenin de lo que está a la izquierda de los terminales $a$-$b$ de la figura 4.30, y con él la corriente $I$ de la carga de 1 Ω (p. 142).
Respuesta del libro: $V_{\text{Th}} = 6\,\text{V}$, $R_{\text{Th}} = 3\,\Omega$, $I = 1.5\,\text{A}$.

![Circuito del problema de práctica 4.8: una fuente de 12 V (+ arriba) y un resistor de 6 Ω llegan a un nodo donde una fuente de 2 A inyecta hacia arriba; otro resistor de 6 Ω lleva al terminal a, del que baja un resistor de 4 Ω hasta el terminal b; entre a y b, la carga de 1 Ω con la corriente I hacia abajo.](img/cap04/fig-4-30.png)

*Planteo.*
Se retira la carga de 1 Ω.
Se llama $m$ al nodo de la fuente de 2 A; el terminal $b$ es la referencia.
$R_{\text{Th}}$ se obtiene apagando las fuentes (la de 12 V en cortocircuito, la de 2 A abierta) y $V_{\text{Th}}$ es la tensión de $a$ con los terminales abiertos.

*Ecuaciones.*
Con las fuentes apagadas, los dos resistores de 6 Ω quedan en serie y ese conjunto, en paralelo con el de 4 Ω.
Con los terminales abiertos, la LCK en $m$ y en $a$ es

$$
\frac{v_m - 12}{6} + \frac{v_m - v_a}{6} = 2,
\qquad
\frac{v_a - v_m}{6} + \frac{v_a}{4} = 0
$$

*Solución.*

$$
R_{\text{Th}} = (6 + 6) \parallel 4 = 3\,\Omega
$$

La segunda ecuación da $v_a = 0.4\,v_m$; en la primera, $1.6\,v_m = 24$, $v_m = 15\,\text{V}$ y $V_{\text{Th}} = v_a = 6\,\text{V}$.
Con la carga,

$$
I = \frac{V_{\text{Th}}}{R_{\text{Th}} + 1} = \frac{6}{4} = 1.5\,\text{A}
$$

*Verificación.*
Con $a$ y $b$ en cortocircuito, la LCK en $m$ da $(v_m - 12)/6 + v_m/6 = 2$, es decir $v_m = 12\,\text{V}$, y por el segundo resistor de 6 Ω pasa $i_{sc} = 2\,\text{A}$: $V_{\text{Th}}/i_{sc} = 3\,\Omega$, el mismo valor de $R_{\text{Th}}$ por otro camino.
En el circuito completo, con la carga de 1 Ω, el análisis nodal da $v_m = 12.75\,\text{V}$ y $v_a = 1.5\,\text{V}$, es decir $I = 1.5\,\text{A}$.
Balance de potencia en ese caso: la fuente de 2 A entrega $25.5\,\text{W}$; a la de 12 V le entran 0.125 A por el terminal $+$ y absorbe $1.5\,\text{W}$; los resistores absorben $0.094 + 21.094 + 0.563 + 2.25 = 24\,\text{W}$ (6 Ω, 6 Ω, 4 Ω y la carga).

??? example "Código del problema de práctica 4.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_8.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_8.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_8.m"
        ```

### Ejemplo 4.9 del libro: Thevenin con una fuente controlada

En el ejemplo 4.9 (pp. 142–143) se busca el equivalente de Thevenin en $a$-$b$ de un circuito con una fuente de 5 A y una fuente de tensión controlada $2v_x$, donde $v_x$ es la tensión del resistor de 4 Ω.

![Circuito del ejemplo 4.9: fuente de 5 A que inyecta en un nodo superior izquierdo; de ese nodo bajan a tierra un resistor de 4 Ω (tensión vx, + arriba); un resistor de 2 Ω y, por encima, una fuente controlada 2vx (terminal − a la izquierda, + a la derecha) unen ese nodo con un nodo central; del nodo central baja un resistor de 6 Ω y sale otro de 2 Ω hacia el terminal a; b es la línea inferior.](img/cap04/fig-4-31.png)

*Planteo.*
El libro aplica el análisis de lazo dos veces: con una fuente de prueba de 1 V para $R_{\text{Th}}$ y con los terminales abiertos para $V_{\text{Th}}$.
Aquí se usa análisis nodal con un supernodo y el tercer camino, $v_{oc}$ e $i_{sc}$, sin apagar la fuente de 5 A.
Sean $L$ el nodo de la izquierda (arriba del resistor de 4 Ω, $v_x = v_L$) y $M$ el central (arriba del de 6 Ω).
La fuente controlada une $L$ y $M$, con el $+$ en $M$:

$$
v_M - v_L = 2v_x = 2v_L
\quad\Rightarrow\quad
v_M = 3v_L
$$

$L$ y $M$ forman un supernodo; el resistor interno de 2 Ω, en paralelo con la fuente controlada, queda adentro y no aparece en su LCK.

*Tensión de circuito abierto.*
Al supernodo entran los 5 A y salen las corrientes del resistor de 4 Ω y del de 6 Ω; por el de 2 Ω hacia $a$ no circula nada:

$$
5 = \frac{v_L}{4} + \frac{3v_L}{6} = \frac{3}{4}v_L
\quad\Rightarrow\quad
v_L = 6.667\,\text{V},\;\; v_M = 20\,\text{V}
$$

Sin corriente, el resistor de 2 Ω no tiene caída: $v_{oc} = v_M = 20\,\text{V}$.

*Corriente de cortocircuito.*
Con $a$ unido a $b$, por el resistor de 2 Ω de salida circula $v_M/2$:

$$
5 = \frac{v_L}{4} + \frac{3v_L}{6} + \frac{3v_L}{2} = \frac{9}{4}v_L
\quad\Rightarrow\quad
v_L = 2.222\,\text{V},\;\; v_M = 6.667\,\text{V},\;\; i_{sc} = \frac{v_M}{2} = 3.333\,\text{A}
$$

*Resultado.*

$$
V_{\text{Th}} = 20\,\text{V},
\qquad
R_{\text{Th}} = \frac{v_{oc}}{i_{sc}} = \frac{20}{10/3} = 6\,\Omega
$$

como en el libro.

*Verificación con una fuente de prueba de corriente.*
Con la fuente de 5 A abierta y 1 A inyectado en $a$, ese amperio llega al supernodo por el resistor de 2 Ω: $1 = \tfrac34 v_L$, de donde $v_M = 3v_L = 4\,\text{V}$ y $v_a = v_M + 2 \cdot 1 = 6\,\text{V}$.
Entonces $R_{\text{Th}} = 6\,\text{V}/1\,\text{A} = 6\,\Omega$.
La interpretación es la siguiente: desde $M$ la red se ve como 4 Ω (la fuente controlada hace que el nodo $M$ tenga el triple de tensión que $L$), y se suman los 2 Ω de salida.

*Verificación con una carga.*
Con 6 Ω entre $a$ y $b$, el equivalente predice $I_L = 20/12 = 1.667\,\text{A}$ y $v_a = 10\,\text{V}$.
Resolviendo el circuito completo: $v_L = 4.444\,\text{V}$, $v_M = 13.33\,\text{V}$ y $v_a = 10\,\text{V}$.
Balance: la fuente de 5 A entrega $22.22\,\text{W}$; la fuente controlada, que lleva $8.333\,\text{A}$ de $L$ a $M$ y eleva la tensión $8.889\,\text{V}$, entrega $74.07\,\text{W}$; los cinco resistores absorben $4.94 + 39.51 + 29.63 + 5.56 + 16.67 = 96.30\,\text{W}$.

??? example "Código del ejemplo 4.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_9.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_9.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_9.m"
        ```

!!! warning "Errata del libro"
    (4.9.1), p. 142, dice $i_1 = 3i_2$; debe decir $i_1 = -3i_2$, porque se obtiene de $-4i_2 = v_x = i_1 - i_2$.

!!! warning "Errata del libro"
    (4.9.3), p. 142, dice $6(i_3 - i_2) + 2i_3 + 2 = 0$; debe decir $6(i_3 - i_2) + 2i_3 + 1 = 0$, porque la fuente de prueba vale 1 V.

!!! warning "Errata del libro"
    P. 143, dice $v_x = 4(i_1 + i_2)$ para la tensión del resistor de 4 Ω; debe decir $v_x = 4(i_1 - i_2)$, porque con el signo más resultaría $i_2 = 30\,\text{A}$ en lugar de $10/3\,\text{A}$.

Con las dos primeras correcciones, $i_1 = 1/6$, $i_2 = -1/18$ e $i_3 = -1/6\,\text{A}$, el valor que da el libro; con las ecuaciones tal como están impresas resultaría $i_3 = -1\,\text{A}$.
Los resultados finales del ejemplo 4.9, $R_{\text{Th}} = 6\,\Omega$ y $V_{\text{Th}} = 20\,\text{V}$, están bien.

#### Problema de práctica 4.9: Thevenin con una fuente controlada por corriente

Se pide el equivalente de Thevenin del circuito de la figura 4.34 entre los terminales $a$ y $b$; el circuito tiene una fuente de 6 V y una fuente de corriente controlada $1.5I_x$ (p. 143).
Respuesta del libro: $V_{\text{Th}} = 5.33\,\text{V}$, $R_{\text{Th}} = 0.44\,\Omega$.

![Circuito del problema de práctica 4.9: una fuente de 6 V (+ arriba) y un resistor de 5 Ω llegan a un nodo del que baja una fuente de corriente controlada 1.5Ix que inyecta hacia arriba; de ese nodo, la corriente Ix circula hacia la derecha por un resistor de 3 Ω hasta el terminal a, del que baja un resistor de 4 Ω hasta el terminal b.](img/cap04/fig-4-34.png)

*Planteo.*
Se llama $m$ al nodo de la fuente controlada; $b$ es la referencia, y $I_x = (v_m - v_a)/3$.
Como hay una fuente dependiente, $R_{\text{Th}}$ se obtiene con una fuente de prueba: se apaga la de 6 V, se inyecta 1 A en $a$ y $R_{\text{Th}} = v_a/1\,\text{A}$.
$V_{\text{Th}}$ es la tensión de $a$ con los terminales abiertos.

*Ecuaciones.*
La LCK en $m$ y en $a$, con $i_p$ la corriente de prueba inyectada en $a$ y $E$ la fuente independiente:

$$
\frac{v_m - E}{5} + I_x - 1.5\,I_x = 0,
\qquad
\frac{v_a}{4} - I_x = i_p
$$

*Solución.*
Con los terminales abiertos ($E = 6\,\text{V}$, $i_p = 0$): $I_x = v_a/4$ y $v_m = v_a + 3I_x = 1.75\,v_a$; la primera ecuación queda $(1.75\,v_a - 6)/5 = 0.125\,v_a$, es decir $1.125\,v_a = 6$:

$$
V_{\text{Th}} = \frac{16}{3} = 5.333\,\text{V}
$$

Con la prueba ($E = 0$, $i_p = 1\,\text{A}$): la primera ecuación da $v_m/5 = 0.5\,(v_m - v_a)/3$, es decir $v_m = -5\,v_a$, e $I_x = -2\,v_a$; la segunda queda $v_a/4 + 2\,v_a = 1$:

$$
R_{\text{Th}} = \frac{v_a}{1\,\text{A}} = \frac{4}{9} = 0.4444\,\Omega
$$

Sin la fuente controlada, la resistencia vista desde $a$ sería $(5 + 3) \parallel 4 = 2.667\,\Omega$; la fuente, que inyecta en $m$ 1.5 veces la corriente que sale por el resistor de 3 Ω, la reduce a 0.4444 Ω.

*Verificación.*
Con $a$ y $b$ en cortocircuito, $v_a = 0$ e $I_x = v_m/3$; la LCK en $m$ da $(v_m - 6)/5 = v_m/6$, es decir $v_m = 36\,\text{V}$, e $i_{sc} = I_x = 12\,\text{A}$.
Entonces $V_{\text{Th}}/i_{sc} = (16/3)/12 = 4/9\,\Omega$, igual a la resistencia obtenida con la fuente de prueba.

??? example "Código del problema de práctica 4.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_9.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_9.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_9.m"
        ```

### Ejemplo 4.10 del libro: resistencia de Thevenin negativa

Se pide el equivalente de Thevenin del circuito de la figura 4.35a, formado por una fuente de corriente controlada $2i_x$ y dos resistores, sin ninguna fuente independiente (pp. 143–145).

![Circuito del ejemplo 4.10, figura 4.35a: una fuente controlada de corriente 2ix, con la flecha hacia abajo, un resistor de 4 Ω y uno de 2 Ω en paralelo entre el conductor de arriba, que llega al terminal a, y el de abajo, que llega a b; ix sube por el resistor de 2 Ω.](img/cap04/fig-4-35.png)

*Planteo.*
Los tres elementos están en paralelo entre $a$ y $b$.
Sin fuentes independientes, el circuito aislado tiene todas sus tensiones y corrientes en cero: $v_{oc} = 0$, y por lo tanto $V_{\text{Th}} = 0$.
El cociente $v_{oc}/i_{sc}$ no sirve (es $0/0$) y $R_{\text{Th}}$ se obtiene con una fuente de prueba: se inyecta $i_o = 1\,\text{A}$ en $a$ y se busca la tensión $v_o$ de $a$ respecto de $b$.
La variable de control se escribe con esa incógnita: $i_x$ sube por el resistor de 2 Ω, de $b$ hacia $a$, así que $i_x = (0 - v_o)/2$.

*Ecuaciones.*
En el nodo $a$ entra la corriente de prueba y salen, hacia abajo, la de la fuente controlada y las de los dos resistores:

$$
1 = 2i_x + \frac{v_o}{4} + \frac{v_o}{2}
\tag{4.10.1}
$$

$$
i_x = -\frac{v_o}{2}
\tag{4.10.2}
$$

*Solución.*
Al sustituir (4.10.2), la fuente controlada aporta el término $2i_x = -v_o$:

$$
1 = \left(-1 + \frac14 + \frac12\right) v_o = -\frac{v_o}{4}
\quad\Rightarrow\quad
v_o = -4\,\text{V},
\qquad
R_{\text{Th}} = \frac{v_o}{i_o} = -4\,\Omega
$$

La fuente controlada se comporta, vista desde los terminales, como una conductancia de $-1\,\text{S}$, mayor en valor absoluto que la de los dos resistores juntos, $0.75\,\text{S}$; la suma, $-0.25\,\text{S}$, es la inversa de $R_{\text{Th}}$.

*Verificación.*
Con la otra forma de la prueba, una fuente de $v_o = 1\,\text{V}$ en los terminales: $i_x = -0.5\,\text{A}$ y la corriente que entra por $a$ es $i_o = 2(-0.5) + 1/4 + 1/2 = -0.25\,\text{A}$, de donde $R_{\text{Th}} = 1/(-0.25) = -4\,\Omega$.

El libro comprueba el equivalente conectando entre $a$ y $b$ una fuente de 10 V en serie con 9 Ω, y resuelve por mallas después de una transformación de fuente; aquí se plantea la LCK en $a$.
Con $i$ la corriente que sale por $a$, recorre el resistor de 9 Ω y entra a la fuente de 10 V por su terminal $+$, $i = (v_a - 10)/9$, y

$$
2i_x + \frac{v_a}{4} + \frac{v_a}{2} + \frac{v_a - 10}{9} = 0,
\quad i_x = -\frac{v_a}{2}
\quad\Rightarrow\quad
-\frac{v_a}{4} + \frac{v_a - 10}{9} = 0
\quad\Rightarrow\quad
v_a = -8\,\text{V},
\qquad
i = -2\,\text{A}
$$

Con el equivalente, la misma carga da $i = (V_{\text{Th}} - 10)/(R_{\text{Th}} + 9) = -10/5 = -2\,\text{A}$.
Balance de potencia en el circuito completo: $i_x = 4\,\text{A}$ y la fuente controlada lleva $2i_x = 8\,\text{A}$ de $a$, que está a $-8\,\text{V}$, hacia $b$, a cero, de modo que entrega $64\,\text{W}$; de la fuente de 10 V salen 2 A por su terminal $+$ y entrega $20\,\text{W}$; los resistores de 4 Ω, 2 Ω y 9 Ω absorben $16 + 32 + 36 = 84\,\text{W}$.
Entre $a$ y $b$, el circuito original entrega a la carga $64 - 16 - 32 = 16\,\text{W}$, lo mismo que el equivalente: una resistencia de $-4\,\Omega$ recorrida por 2 A absorbe $-4 \cdot 2^2 = -16\,\text{W}$.

??? example "Código del ejemplo 4.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_10.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_10.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_10.m"
        ```

#### Problema de práctica 4.10: resistencia de Thevenin negativa con una fuente controlada por tensión

Se pide el equivalente de Thevenin entre $a$ y $b$ del circuito de la figura 4.36, que sólo tiene resistores y una fuente de tensión controlada $4v_x$ (p. 145).
Respuesta del libro: $V_{\text{Th}} = 0\,\text{V}$, $R_{\text{Th}} = -7.5\,\Omega$.

![Circuito del problema de práctica 4.10: a la izquierda, un resistor de 5 Ω con la tensión vx (+ arriba); en el conductor superior, un resistor de 10 Ω y la fuente de tensión controlada 4vx, con el + a la izquierda, hasta el terminal a; de a baja un resistor de 15 Ω hasta el terminal b, unido al conductor inferior.](img/cap04/fig-4-36.png)

*Planteo.*
Sin fuentes independientes no hay nada que produzca una tensión en vacío: $V_{\text{Th}} = 0$.
Para $R_{\text{Th}}$ se inyecta 1 A en $a$ y se calcula $v_a$.
Se llama $i$ a la corriente que va de $a$ hacia la izquierda por la fuente controlada, el resistor de 10 Ω y el de 5 Ω, y $p$ al nodo entre el resistor de 10 Ω y la fuente.

*Ecuaciones.*
La rama de la izquierda es una serie recorrida por $i$:

$$
v_x = 5\,i,
\qquad
v_p = v_x + 10\,i = 15\,i,
\qquad
v_a = v_p - 4v_x = -5\,i
$$

y la LCK en $a$ reparte la corriente de prueba entre esa rama y el resistor de 15 Ω:

$$
1 = \frac{v_a}{15} + i
$$

*Solución.*
Con $i = -v_a/5$: $1 = v_a/15 - v_a/5 = -2\,v_a/15$, es decir

$$
v_a = -7.5\,\text{V},
\qquad
R_{\text{Th}} = -7.5\,\Omega
$$

La fuente controlada vale $4v_x = 30\,\text{V}$ y supera la caída en los resistores de su rama, $15\,i = 22.5\,\text{V}$: el terminal $a$ queda por debajo de la referencia aunque se le inyecte corriente.

*Verificación.*
Otra fuente de prueba: con 1 V aplicado entre $a$ y $b$, $i = -v_a/5 = -0.2\,\text{A}$ y la corriente que entra al circuito por $a$ es $1/15 - 0.2 = -0.1333\,\text{A}$.
El cociente $1\,\text{V}/(-0.1333\,\text{A}) = -7.5\,\Omega$ coincide.
Que la corriente entre por el terminal negativo de la fuente de prueba indica que el circuito le entrega potencia: la resistencia negativa es la fuente controlada vista desde afuera.

??? example "Código del problema de práctica 4.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_10.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_10.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_10.m"
        ```

*Libro: sección 4.5, ecuaciones (4.6)–(4.8), figuras 4.23–4.36, ejemplos 4.8–4.10, pp. 139–145.*

## 4.6 Teorema de Norton

### Qué dice

El teorema de Norton es el dual del de Thevenin: el mismo circuito lineal de dos terminales se comporta como una **fuente de corriente** $I_N$ en **paralelo** con un resistor $R_N$.
No hace falta demostrarlo de nuevo: basta aplicar una transformación de fuente al equivalente de Thevenin.
Por eso la resistencia es la misma y la corriente es la de la transformación:

$$
R_N = R_{\text{Th}}
\tag{4.9}
$$

$$
I_N = \frac{V_{\text{Th}}}{R_{\text{Th}}}
\tag{4.11}
$$

La corriente de Norton tiene su propio experimento: si se cortocircuitan los terminales del equivalente de Norton, el resistor en paralelo no toma corriente y toda la corriente de la fuente pasa por el corto.

$$
I_N = i_{sc}
\tag{4.10}
$$

con $i_{sc}$ la corriente que circula de $a$ a $b$ por el cortocircuito en el circuito original.
En términos de la recta $v$-$i$ de los terminales, $V_{\text{Th}}$ es el corte con el eje de tensión, $I_N$ el corte con el eje de corriente y $R_{\text{Th}}$ el cociente entre los dos.
El sentido de $i_{sc}$ es parte de la definición: de $a$ a $b$ por el corto, que es el sentido en que la flecha de $I_N$ apunta hacia $a$ dentro del equivalente.

### Norton con una carga

Con el equivalente de Norton, la carga $R_L$ queda en paralelo con $R_N$ y entre los dos se reparten la corriente $I_N$: un divisor de corriente, en lugar del divisor de tensión de (4.8).

$$
I_L = \frac{R_N}{R_N + R_L}\, I_N,
\qquad
V_L = (R_N \parallel R_L)\, I_N = \frac{R_N R_L}{R_N + R_L}\, I_N
$$

Son las mismas expresiones (4.8a) y (4.8b), porque $R_N I_N = V_{\text{Th}}$.
Para el circuito del ejemplo 4.8 ($V_{\text{Th}} = 30\,\text{V}$, $R_{\text{Th}} = 4\,\Omega$), el equivalente de Norton es $I_N = 30/4 = 7.5\,\text{A}$ en paralelo con 4 Ω, y la carga de 6 Ω recibe $7.5 \cdot 4/(4 + 6) = 3\,\text{A}$, como antes.
La forma de Norton conviene cuando la carga o el resto del circuito están en paralelo con los terminales (se suman conductancias y corrientes) y la de Thevenin cuando están en serie.

### Tres cantidades, dos cálculos

Los dos equivalentes quedan determinados por tres cantidades ligadas por la ley de Ohm:

$$
V_{\text{Th}} = v_{oc}
\tag{4.12a}
$$

$$
I_N = i_{sc}
\tag{4.12b}
$$

$$
R_{\text{Th}} = \frac{v_{oc}}{i_{sc}} = R_N
\tag{4.12c}
$$

Se calculan las dos que requieran menos trabajo y la tercera se obtiene de (4.12c):

| Se calcula | Cómo | Conviene cuando |
|:--|:--|:--|
| $v_{oc}$ | terminales abiertos, cualquier método | casi siempre es necesaria |
| $i_{sc}$ | terminales en corto; el corto suele anular resistores | el corto simplifica el circuito |
| $R_{\text{en}}$ | fuentes independientes apagadas; reducción o fuente de prueba | no hay fuentes dependientes |

Dos situaciones límite:

- si el circuito no tiene fuentes independientes, $v_{oc} = i_{sc} = 0$ y el cociente no sirve: $R_{\text{Th}}$ se obtiene con una fuente de prueba y los equivalentes son sólo un resistor;
- si $R_{\text{Th}} = 0$ (una fuente de tensión ideal entre los terminales) no existe el equivalente de Norton, y si $R_{\text{Th}} \to \infty$ (una fuente de corriente ideal) no existe el de Thevenin; son los mismos casos en que no se puede transformar una fuente.

Los dos ejemplos del libro aplican esa elección: el 4.11 calcula las tres cantidades en un circuito sin fuentes dependientes, y el 4.12 tiene una fuente controlada.

### Ejemplo 4.11 del libro: Norton por tres caminos

Se pide el equivalente de Norton en $a$-$b$ del circuito de la figura 4.39, con una fuente de 2 A y una de 12 V (pp. 146–147).

![Circuito del ejemplo 4.11: a la izquierda, una fuente de corriente de 2 A que inyecta hacia arriba; arriba, un resistor de 8 Ω hacia el terminal a y abajo otro de 8 Ω hacia b; entre los dos conductores, una rama con un resistor de 4 Ω en serie con una fuente de 12 V (+ arriba) y, más a la derecha, un resistor de 5 Ω.](img/cap04/fig-4-39.png)

*Planteo.*
Los conductores de arriba y de abajo están unidos, a la izquierda, por la fuente de 2 A y por la rama del resistor de 4 Ω con la fuente de 12 V; a la derecha, cada uno llega a su terminal por un resistor de 8 Ω, y el de 5 Ω está entre $a$ y $b$.
Se llama $u$ a la tensión del conductor de arriba respecto del de abajo, en la parte izquierda.
La fuente de 12 V tiene el $+$ arriba, así que por su rama bajan $(u - 12)/4$.
Como no hay fuentes dependientes, se pueden calcular las tres cantidades, cada una por su cuenta, y comprobar que cumplen (4.12c).

*Ecuaciones.*
Con las fuentes apagadas (la de 12 V en corto, la de 2 A abierta), desde $a$-$b$ se ve el resistor de 5 Ω en paralelo con la serie de los otros tres:

$$
R_N = 5 \parallel (8 + 4 + 8)
$$

Con $a$ unido a $b$, el resistor de 5 Ω queda sin tensión y los dos de 8 Ω quedan en serie entre los dos conductores.
La LCK en el conductor de arriba, con la corriente de la fuente a la izquierda y las que bajan por las dos ramas a la derecha, y la corriente del corto son

$$
2 = \frac{u - 12}{4} + \frac{u}{16},
\qquad
i_{sc} = \frac{u}{16}
$$

Con los terminales abiertos, la rama de la derecha tiene $8 + 5 + 8 = 21\,\Omega$:

$$
2 = \frac{u - 12}{4} + \frac{u}{21},
\qquad
v_{oc} = 5 \cdot \frac{u}{21}
$$

*Solución.*

$$
R_N = 5 \parallel 20 = 4\,\Omega
$$

$$
\text{corto:}\quad 5 = \frac{5}{16}\,u
\;\Rightarrow\;
u = 16\,\text{V},
\qquad
I_N = i_{sc} = 1\,\text{A}
$$

$$
\text{abierto:}\quad 5 = \frac{25}{84}\,u
\;\Rightarrow\;
u = 16.8\,\text{V},
\qquad
V_{\text{Th}} = v_{oc} = 5 \cdot 0.8 = 4\,\text{V}
$$

Las tres cantidades cumplen $v_{oc}/i_{sc} = 4/1 = 4\,\Omega = R_N$: con dos de ellas bastaba.

*Verificación.*
La corriente de cortocircuito también se obtiene por superposición, con dos divisores: la fuente de 2 A sola se reparte entre la rama de 4 Ω y la de 16 Ω y aporta $2 \cdot 4/20 = 0.4\,\text{A}$; la de 12 V sola alimenta la serie de 4 Ω y 16 Ω y aporta $12/20 = 0.6\,\text{A}$; la suma es 1 A.
Con una carga de 4 Ω entre $a$ y $b$ (valor supuesto), el equivalente de Norton reparte 1 A en partes iguales: $0.5\,\text{A}$ en la carga y $2\,\text{V}$ en los terminales.
En el circuito completo, la carga en paralelo con el resistor de 5 Ω da $20/9 = 2.222\,\Omega$, la LCK queda $5 = u\,(1/4 + 9/164)$, de donde $u = 16.4\,\text{V}$; por la rama de la derecha circulan $16.4/(164/9) = 0.9\,\text{A}$, y la tensión entre $a$ y $b$ es $0.9 \cdot 20/9 = 2\,\text{V}$.

??? example "Código del ejemplo 4.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_11.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_11.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_11.m"
        ```

#### Problema de práctica 4.11: equivalente de Norton de una escalera con dos fuentes

Se pide el equivalente de Norton entre $a$ y $b$ del circuito de la figura 4.42, con una fuente de 15 V y una de 4 A (p. 147).
Respuesta del libro: $R_N = 4\,\Omega$ e $I_N = 4.5\,\text{A}$; el primer valor es una errata.

![Circuito del problema de práctica 4.11: una fuente de 15 V (+ arriba) y un resistor de 3 Ω llegan a un nodo donde una fuente de 4 A inyecta hacia arriba; otro resistor de 3 Ω lleva al terminal a, del que baja un resistor de 6 Ω hasta el terminal b.](img/cap04/fig-4-42.png)

!!! warning "Errata del libro"
    Problema de práctica 4.11, p. 147, dice $R_N = 4\,\Omega$; debe decir $R_N = 3\,\Omega$, porque con las fuentes apagadas quedan $(3 + 3) \parallel 6 = 3\,\Omega$ entre $a$ y $b$.

*Planteo.*
Se llama $m$ al nodo de la fuente de 4 A; $b$ es la referencia.
$R_N$ se obtiene con las fuentes apagadas, e $I_N$ es la corriente de cortocircuito de $a$ a $b$.

*Ecuaciones.*
Con la fuente de 15 V en cortocircuito y la de 4 A abierta, los dos resistores de 3 Ω quedan en serie y en paralelo con el de 6 Ω.
Con $a$ y $b$ en cortocircuito, el resistor de 6 Ω no lleva corriente y la LCK en $m$ es

$$
\frac{v_m - 15}{3} + \frac{v_m}{3} = 4,
\qquad
I_N = \frac{v_m}{3}
$$

*Solución.*

$$
R_N = 6 \parallel 6 = 3\,\Omega,
\qquad
v_m = 13.5\,\text{V},
\qquad
I_N = 4.5\,\text{A}
$$

*Verificación.*
Por transformaciones: 15 V con 3 Ω pasa a 5 A con 3 Ω; con la fuente de 4 A, 9 A en paralelo con 3 Ω, es decir 27 V en serie con 3 Ω; con el otro resistor de 3 Ω, 27 V en serie con 6 Ω, que vuelve a 4.5 A en paralelo con 6 Ω; en paralelo con el resistor de 6 Ω de la salida quedan 4.5 A con 3 Ω, el mismo equivalente.
Con los terminales abiertos, el análisis nodal da $v_m = 20.25\,\text{V}$ y $V_{\text{Th}} = v_a = 13.5\,\text{V}$, que es $I_N R_N = 4.5 \cdot 3$; con $R_N = 4\,\Omega$ el producto sería 18 V, que no es la tensión en vacío del circuito.

??? example "Código del problema de práctica 4.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_11.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_11.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_11.m"
        ```

### Ejemplo 4.12 del libro: Norton con una fuente controlada

Se piden $R_N$ e $I_N$ en $a$-$b$ para el circuito de la figura 4.43, con una fuente de 10 V y una fuente de corriente controlada $2i_x$ (p. 148).

![Circuito del ejemplo 4.12: un resistor de 4 Ω, por el que baja ix, en paralelo con una fuente de 10 V (+ arriba); desde el nodo de arriba, un resistor de 5 Ω llega al terminal a, y por encima la fuente controlada de corriente 2ix lleva corriente del mismo nodo hacia a; b es el conductor de abajo.](img/cap04/fig-4-43.png)

*Planteo.*
El resistor de 4 Ω está conectado directamente a la fuente de 10 V, de modo que la variable de control queda fijada por esa fuente y no por lo que se conecte en los terminales: $i_x = 10/4 = 2.5\,\text{A}$ con la fuente encendida, e $i_x = 0$ con la fuente apagada.
Como hay una fuente dependiente, $R_N$ se obtiene con una fuente de prueba; $I_N$, con los terminales en corto.

*Ecuaciones.*
Para $R_N$ se apaga la fuente de 10 V, que pasa a ser un corto en paralelo con el resistor de 4 Ω: $i_x = 0$, la fuente controlada no lleva corriente y entre $a$ y $b$ sólo queda el resistor de 5 Ω.
Con una fuente de prueba $v_o = 1\,\text{V}$ en los terminales,

$$
i_o = \frac{v_o}{5},
\qquad
R_N = \frac{v_o}{i_o}
$$

Para $I_N$ se une $a$ con $b$ y se enciende la fuente: el resistor de 5 Ω queda con 10 V entre sus extremos y la fuente controlada lleva $2i_x$ hacia $a$.
La LCK en $a$ da la corriente del corto:

$$
i_{sc} = \frac{10}{5} + 2i_x
$$

*Solución.*

$$
i_o = 0.2\,\text{A},
\qquad
R_N = \frac{1}{0.2} = 5\,\Omega,
\qquad
I_N = i_{sc} = 2 + 2 \cdot 2.5 = 7\,\text{A}
$$

*Verificación.*
Con los terminales abiertos, la LCK en $a$ es $(10 - v_a)/5 + 2i_x = 0$, con $i_x = 2.5\,\text{A}$: $v_{oc} = 10 + 5 \cdot 5 = 35\,\text{V}$, y $v_{oc}/i_{sc} = 35/7 = 5\,\Omega$, igual a $R_N$.
Otra lectura: como $i_x$ no depende de los terminales, la fuente controlada equivale aquí a una fuente fija de 5 A en paralelo con el resistor de 5 Ω; la fuente de 10 V con ese resistor se transforma en 2 A en paralelo con 5 Ω, y las dos corrientes suman los 7 A.
Con una carga de 5 Ω (valor supuesto), el equivalente da $v_a = 7 \cdot (5 \parallel 5) = 17.5\,\text{V}$; en el circuito completo, $(10 - v_a)/5 + 5 = v_a/5$ da el mismo valor.
Balance de potencia con esa carga: del terminal $+$ de la fuente de 10 V salen $2.5\,\text{A}$ hacia el resistor de 4 Ω y $5\,\text{A}$ hacia la fuente controlada, y le llegan $1.5\,\text{A}$ por el resistor de 5 Ω, de modo que entrega $10 \cdot 6 = 60\,\text{W}$; la fuente controlada lleva 5 A de 10 V a 17.5 V y entrega $5 \cdot 7.5 = 37.5\,\text{W}$; los resistores de 4 Ω y 5 Ω y la carga absorben $25 + 11.25 + 61.25 = 97.5\,\text{W}$.

??? example "Código del ejemplo 4.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_12.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_12.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_12.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 4.12, p. 148, dice $i_s = 10/4 = 2.5\,\text{A}$; debe decir $i_x$, porque es la corriente del resistor de 4 Ω, la variable de control que usa la línea siguiente.

#### Problema de práctica 4.12: Norton con una fuente controlada por la tensión de salida

Se pide el equivalente de Norton entre $a$ y $b$ del circuito de la figura 4.45, con una fuente de 10 A y una fuente de tensión controlada $2v_x$, donde $v_x$ es la tensión del resistor de 2 Ω (p. 148).
Respuesta del libro: $R_N = 1\,\Omega$, $I_N = 10\,\text{A}$.

![Circuito del problema de práctica 4.12: a la izquierda, un resistor de 6 Ω y una fuente de 10 A que inyecta hacia arriba, en paralelo; en el conductor superior, la fuente de tensión controlada 2vx con el + a la izquierda, hasta el terminal a; de a baja un resistor de 2 Ω con la tensión vx (+ arriba) hasta el terminal b.](img/cap04/fig-4-45.png)

*Planteo.*
Se llama $n$ al nodo de la izquierda; $b$ es la referencia.
La tensión de control es la de la salida, $v_x = v_a$, y la fuente controlada fija $v_n - v_a = 2v_x$, es decir $v_n = 3v_a$.
$I_N$ es la corriente de cortocircuito; $R_N$ se obtiene con una fuente de prueba, porque hay una fuente dependiente.

*Ecuaciones.*
Los nodos $n$ y $a$ forman un supernodo; con una corriente de prueba $i_p$ inyectada en $a$ y la fuente de 10 A, su LCK es

$$
\frac{v_n}{6} + \frac{v_a}{2} = 10 + i_p,
\qquad
v_n = 3\,v_a
$$

*Solución.*
Con $a$ y $b$ en cortocircuito, $v_x = 0$: la fuente controlada vale cero, $v_n = 0$, el resistor de 6 Ω no lleva corriente y los 10 A pasan por el cortocircuito:

$$
I_N = 10\,\text{A}
$$

Con la fuente de 10 A apagada e $i_p = 1\,\text{A}$: $3v_a/6 + v_a/2 = 1$, es decir $v_a = 1\,\text{V}$ y

$$
R_N = \frac{v_a}{i_p} = 1\,\Omega
$$

*Verificación.*
Con los terminales abiertos y la fuente de 10 A: $v_a/2 + v_a/2 = 10$, es decir $V_{\text{Th}} = 10\,\text{V}$, igual a $I_N R_N = 10 \cdot 1$.
Balance de potencia en vacío: la fuente de 10 A, a $v_n = 30\,\text{V}$, entrega $300\,\text{W}$; la controlada, de 20 V, es recorrida por 5 A que entran por su terminal $+$ y absorbe $100\,\text{W}$; los resistores de 6 Ω y 2 Ω absorben $150 + 50 = 200\,\text{W}$.

??? example "Código del problema de práctica 4.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_12.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_12.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_12.m"
        ```

### En una red de potencia: nivel de cortocircuito y fortaleza

En un estudio de cortocircuito se hace exactamente el experimento de Norton: se une una barra con la referencia (una falla) y se calcula la corriente.
Esa **corriente de cortocircuito** es la corriente de Norton de la red vista desde la barra, y con la tensión previa a la falla define la **potencia de cortocircuito**, que en cd es

$$
S_{cc} = V_{\text{Th}}\, I_N = \frac{V_{\text{Th}}^2}{R_{\text{Th}}}
$$

(en ca trifásica, $\sqrt{3}\,V\,I_{cc}$ con valores de línea).
Un nivel de cortocircuito alto significa $R_{\text{Th}}$ pequeña: la barra es **fuerte**, y su tensión cambia poco cuando cambia la carga.
Para cargas pequeñas la caída relativa de tensión es aproximadamente el cociente entre la potencia de la carga y la de cortocircuito, porque $R_{\text{Th}}/(R_{\text{Th}} + R_L) \approx R_{\text{Th}}/R_L$.
El mismo número tiene una consecuencia desfavorable: los interruptores de la barra tienen que poder cortar esa corriente de falla.

### Ejemplo propio 4.5: equivalente de una red vista desde una barra

Dos generadores de cd alimentan una barra de carga, la 3:

| Elemento | Entre nodos | Valor |
|:--|:--|:--|
| Generador A (fuente con resistencia interna) | 0 y barra 1 ($+$ hacia 1) | $250\,\text{V}$, $0.5\,\Omega$ |
| Generador B (fuente con resistencia interna) | 0 y barra 2 ($+$ hacia 2) | $240\,\text{V}$, $1\,\Omega$ |
| Línea 1-3 | 1 y 3 | $0.5\,\Omega$ |
| Línea 2-3 | 2 y 3 | $1\,\Omega$ |
| Carga | 3 y 0 | $R_L = 10\,\Omega$ |

![Esquema de la barra de carga. A la izquierda, el generador A: una fuente de 250 V con el + arriba, que sube desde el conductor inferior, la referencia 0, y su resistencia interna de 0.5 Ω hasta la barra 1; la línea 1-3, de 0.5 Ω, llega a la barra 3. A la derecha, el generador B: una fuente de 240 V con el + arriba y su resistencia interna de 1 Ω hasta la barra 2; la línea 2-3, de 1 Ω, llega a la barra 3. De la barra 3 baja la carga RL = 10 Ω a la referencia.](img/cap04/esquema-barra-de-carga.png)

Se piden los equivalentes de Thevenin y Norton en la barra 3, la potencia de cortocircuito, la tensión con la carga y qué cambia si se abre la línea 1-3.

*Planteo.*
Vista desde la barra 3, cada generador con su línea es una fuente real: A con $0.5 + 0.5 = 1\,\Omega$ y B con $1 + 1 = 2\,\Omega$.
Las dos ramas quedan en paralelo entre la barra 3 y la referencia.

*Corriente de Norton por superposición.*
Con la barra 3 en corto, cada rama descarga su fuente sobre el corto sin influir en la otra: A aporta $250/1 = 250\,\text{A}$ y B aporta $240/2 = 120\,\text{A}$.

$$
I_N = i_{sc} = 250 + 120 = 370\,\text{A}
$$

Así se calcula en la práctica la contribución de cada generador a una falla.

*Resistencia y tensión de Thevenin.*
Con las fuentes apagadas quedan 1 Ω y 2 Ω en paralelo:

$$
R_{\text{Th}} = 1 \parallel 2 = 0.6667\,\Omega,
\qquad
V_{\text{Th}} = I_N R_{\text{Th}} = 246.67\,\text{V},
\qquad
S_{cc} = V_{\text{Th}}\, I_N = 91.27\,\text{kW}
$$

La tensión en vacío queda entre las dos fuerzas electromotrices, más cerca de la del generador con menos resistencia.

*Con la carga.*
Por (4.8):

$$
V_3 = \frac{10}{10.667} \cdot 246.67 = 231.25\,\text{V},
\qquad
I_L = 23.125\,\text{A},
\qquad
P_L = 5.348\,\text{kW}
$$

La caída respecto de la tensión en vacío es $R_{\text{Th}}/(R_{\text{Th}} + R_L) = 6.25\,\%$; la estimación $P_L/S_{cc} = 5.9\,\%$ da el orden correcto.

*Verificación con la red completa.*
El análisis nodal de las tres barras da $v_1 = 240.625\,\text{V}$, $v_2 = 235.625\,\text{V}$ y $v_3 = 231.25\,\text{V}$.
El generador A entrega $18.75\,\text{A}$ y el B $4.375\,\text{A}$, que suman los 23.125 A de la carga.
Balance: los generadores producen $250 \cdot 18.75 + 240 \cdot 4.375 = 5737.5\,\text{W}$, las resistencias internas y las líneas disipan $389.8\,\text{W}$ y la carga recibe $5347.7\,\text{W}$.

*Si se abre la línea 1-3.*
El generador A queda desconectado de la barra 3, que sólo ve la rama de B:

$$
R_{\text{Th}} = 2\,\Omega,
\qquad
V_{\text{Th}} = 240\,\text{V},
\qquad
I_N = 120\,\text{A},
\qquad
S_{cc} = 28.8\,\text{kW}
$$

La corriente de falla baja de 370 A a 120 A, al 32 % (algo menos de un tercio), pero la barra se debilita: con la misma carga de 10 Ω la tensión cae a $240 \cdot 10/12 = 200\,\text{V}$, un 16.7 % por debajo de la tensión en vacío.
Los dos efectos del mismo número son los que se ponderan en una decisión de topología: abrir líneas o separar barras es una forma real de limitar corrientes de cortocircuito que exceden la capacidad de los interruptores, y su costo es una red más débil, con peor tensión y menos caminos para la potencia.

??? example "Código del ejemplo propio 4.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/propio_4_5.cir"
        ```

    === "Python"

        ```python title="propio_4_5.py"
        --8<-- "src/course/apuntes/cap04/propio_4_5.py"
        ```

    === "Octave"

        ```matlab title="propio_4_5.m"
        --8<-- "src/course/apuntes/cap04/propio_4_5.m"
        ```

*Libro: sección 4.6, ecuaciones (4.9)–(4.12c), figuras 4.37–4.45, ejemplos 4.11–4.12, pp. 145–148.*

## 4.7 Derivación de los teoremas de Thevenin y Norton

La demostración es una aplicación directa de la superposición, y conviene seguirla porque indica exactamente qué se necesita para que los teoremas valgan.

### Thevenin: excitar con una corriente

Se toma el circuito lineal, con sus fuentes independientes internas (por ejemplo $v_{s1}$, $v_{s2}$, $i_{s1}$, $i_{s2}$) y las dependientes que tenga, y se le inyecta por el terminal $a$ una corriente $i$ desde una fuente externa.
La tensión $v$ entre $a$ y $b$ es, por superposición, una combinación lineal de **todas** las fuentes independientes, incluida la externa:

$$
v = A_0 i + A_1 v_{s1} + A_2 v_{s2} + A_3 i_{s1} + A_4 i_{s2}
\tag{4.13}
$$

Los términos de las fuentes internas no cambian cuando cambia $i$; se agrupan en una constante $B_0$:

$$
v = A_0 i + B_0
\tag{4.14}
$$

Quedan dos constantes, y cada una se identifica con un experimento:

- con los terminales abiertos, $i = 0$ y $v = B_0$: la constante es la tensión de circuito abierto, $B_0 = V_{\text{Th}}$ (4.15);
- con las fuentes internas apagadas, $B_0 = 0$ y $v = A_0 i$: la constante es la resistencia de entrada, $A_0 = R_{\text{Th}}$ (4.16).

Entonces

$$
v = R_{\text{Th}}\, i + V_{\text{Th}}
\tag{4.17}
$$

que es la relación de una fuente $V_{\text{Th}}$ en serie con $R_{\text{Th}}$ cuando la corriente $i$ entra por el terminal $+$.

Los coeficientes de (4.13) tienen significado y unidades: $A_0$ es una resistencia; $A_1$ y $A_2$ son números sin unidades (cuántos volts aparecen en los terminales por cada volt de una fuente interna de tensión); $A_3$ y $A_4$ son resistencias (cuántos volts por cada ampere de una fuente interna de corriente).
El signo de (4.17) difiere del de la recta de la sección 4.5, $v = V_{\text{Th}} - R_{\text{Th}}\,i$, sólo por el sentido de la corriente: aquí $i$ entra al circuito por $a$, porque la impone una fuente externa, y allí salía hacia la carga.
Con una carga $R_L$ en lugar de la fuente externa, la corriente que entra por $a$ es $i = -v/R_L$, y (4.17) da $v = V_{\text{Th}}\,R_L/(R_{\text{Th}} + R_L)$, que es (4.8b).

### Norton: excitar con una tensión

Si en cambio se aplica una tensión $v$ en los terminales, la corriente $i$ que entra al circuito es, también por superposición,

$$
i = C_0 v + D_0
\tag{4.18}
$$

donde $C_0 v$ es la parte debida a la fuente externa y $D_0$ reúne la de todas las fuentes internas.
Con los terminales en corto, $v = 0$ e $i = D_0$; pero la corriente de cortocircuito $i_{sc}$ se mide **saliendo** por $a$, así que $D_0 = -i_{sc} = -I_N$ (4.19).
Con las fuentes internas apagadas, $i = C_0 v$, y $C_0 = 1/R_{\text{Th}}$.
Resulta

$$
i = \frac{v}{R_{\text{Th}}} - I_N
\tag{4.20}
$$

la relación de una fuente de corriente $I_N$ en paralelo con $R_{\text{Th}}$.

Las dos derivaciones describen la misma recta.
Al despejar $i$ de (4.17) resulta $i = v/R_{\text{Th}} - V_{\text{Th}}/R_{\text{Th}}$, y la comparación con (4.20) da $I_N = V_{\text{Th}}/R_{\text{Th}}$, la relación (4.11), que en la sección 4.6 se había obtenido con una transformación de fuente.
Las dos excitaciones tienen, además, un caso que no pueden tratar: un circuito con $R_{\text{Th}} = 0$ no admite que se le imponga una tensión cualquiera, y uno con $R_{\text{Th}} \to \infty$ no admite una corriente cualquiera; son los casos sin equivalente de Norton o de Thevenin.

!!! warning "Errata del libro"
    P. 149, al explicar (4.18), dice «y contiene las contribuciones» de las fuentes internas; debe decir «y $D_0$ contiene», porque así impreso parece que $C_0 v$ incluye también las fuentes internas.

!!! warning "Errata del libro"
    P. 149, última línea, dice «$v_o = 0$» para el cortocircuito; debe decir $v = 0$, porque la tensión aplicada se llama $v$.

!!! warning "Errata del libro"
    P. 150, dice que «la ecuación (4.19) se convierte en» la (4.20); debe decir (4.18), porque es la que se transforma al reemplazar $C_0$ y $D_0$.

### Qué enseña la derivación

- Sólo se usó la superposición, así que basta que el circuito **reemplazado** sea lineal.
  La carga no necesita serlo: puede ser una lámpara, un diodo o un motor, y el punto de trabajo es la intersección de la recta (4.17) con la curva de la carga (la **recta de carga** de la electrónica).
- Las fuentes dependientes no aparecen como términos propios en (4.13): están dentro de los coeficientes $A_k$.
  Por eso no se apagan al calcular $R_{\text{Th}}$; apagarlas cambiaría $A_0$.
- Los dos teoremas son la misma afirmación, una recta en el plano $v$-$i$, leída despejando $v$ o despejando $i$.

*Libro: sección 4.7, ecuaciones (4.13)–(4.20), figuras 4.46–4.47, pp. 149–150.*

## 4.8 Máxima transferencia de potencia

### El problema

Dada una red lineal que alimenta una carga ajustable $R_L$, se busca el valor de $R_L$ que recibe más potencia.
Con el equivalente de Thevenin el problema tiene una variable:

$$
p = i^2 R_L = \left(\frac{V_{\text{Th}}}{R_{\text{Th}} + R_L}\right)^2 R_L
\tag{4.21}
$$

Los dos extremos dan cero: con $R_L = 0$ circula la corriente máxima pero no hay tensión en la carga, y con $R_L \to \infty$ hay tensión pero no corriente.
En algún punto intermedio hay un máximo.

![Potencia entregada a la carga en función de RL: la curva sale de cero, crece hasta un máximo pmáx en RL = RTh y luego decrece lentamente hacia cero.](img/cap04/fig-4-49.png)

### El resultado

En (4.21), $V_{\text{Th}}$ y $R_{\text{Th}}$ son constantes del circuito y la única variable es $R_L$.
La potencia es un cociente, $p = V_{\text{Th}}^2\,R_L/(R_{\text{Th}} + R_L)^2$, y se deriva con la regla del cociente: la derivada del numerador, que es 1, por el denominador, menos el numerador por la derivada del denominador, $2(R_{\text{Th}} + R_L)$, todo sobre el denominador al cuadrado.

$$
\frac{dp}{dR_L} = V_{\text{Th}}^2\,\frac{(R_{\text{Th}} + R_L)^2 - 2R_L(R_{\text{Th}} + R_L)}{(R_{\text{Th}} + R_L)^4}
$$

Al simplificar un factor $(R_{\text{Th}} + R_L)$ en el numerador y en el denominador,

$$
\frac{dp}{dR_L} = V_{\text{Th}}^2\,\frac{(R_{\text{Th}} + R_L) - 2R_L}{(R_{\text{Th}} + R_L)^3} = V_{\text{Th}}^2\,\frac{R_{\text{Th}} - R_L}{(R_{\text{Th}} + R_L)^3}
$$

La derivada es positiva para $R_L < R_{\text{Th}}$, negativa para $R_L > R_{\text{Th}}$ y se anula en

$$
0 = R_{\text{Th}} - R_L
\tag{4.22}
$$

$$
R_L = R_{\text{Th}}
\tag{4.23}
$$

así que ese punto es el máximo (el cambio de signo de la derivada lo confirma sin calcular la derivada segunda).
Cuando $R_L = R_{\text{Th}}$ se dice que la carga está **adaptada** a la fuente; la potencia que recibe es

$$
p_{\text{máx}} = \frac{V_{\text{Th}}^2}{4R_{\text{Th}}}
\tag{4.24}
$$

La fórmula (4.24) vale sólo en el punto adaptado; para otra carga se vuelve a (4.21).
Se obtiene al reemplazar $R_L$ por $R_{\text{Th}}$ en (4.21): la corriente es $V_{\text{Th}}/(2R_{\text{Th}})$, la tensión de la carga es $V_{\text{Th}}/2$, la mitad de la de vacío, y el producto de las dos es $V_{\text{Th}}^2/(4R_{\text{Th}})$.

El libro propone confirmar el máximo con la derivada segunda (p. 151).
Derivando otra vez y evaluando en $R_L = R_{\text{Th}}$,

$$
\frac{d^2p}{dR_L^2} = V_{\text{Th}}^2\,\frac{2R_L - 4R_{\text{Th}}}{(R_{\text{Th}} + R_L)^4}
\quad\Rightarrow\quad
\left.\frac{d^2p}{dR_L^2}\right|_{R_L = R_{\text{Th}}} = -\frac{V_{\text{Th}}^2}{8R_{\text{Th}}^3} < 0
$$

que es negativa, como corresponde a un máximo.

!!! warning "Errata del libro"
    P. 151, dice (4.42) como número de la condición $0 = R_{\text{Th}} - R_L$; debe decir (4.22), porque está entre la (4.21) y la (4.23).

### El mismo resultado sin derivar

El máximo también se obtiene con álgebra.
Al invertir (4.21) y usar la identidad $(R_{\text{Th}} + R_L)^2 = (R_{\text{Th}} - R_L)^2 + 4R_{\text{Th}}R_L$,

$$
\frac{V_{\text{Th}}^2}{p} = \frac{(R_{\text{Th}} + R_L)^2}{R_L} = \frac{(R_{\text{Th}} - R_L)^2}{R_L} + 4R_{\text{Th}}
$$

El primer término nunca es negativo y vale cero sólo con $R_L = R_{\text{Th}}$; ahí el miembro derecho es mínimo, $4R_{\text{Th}}$, y la potencia, máxima: $p_{\text{máx}} = V_{\text{Th}}^2/(4R_{\text{Th}})$.
La misma expresión muestra cuánto se pierde fuera del máximo: el término $(R_{\text{Th}} - R_L)^2/R_L$ se suma a $4R_{\text{Th}}$ en el denominador de la potencia.

!!! warning "La carga se ajusta, la fuente no"
    El teorema responde a la pregunta de qué carga recibe más potencia de una red **dada**.
    Si la carga es fija y lo que se puede elegir es $R_{\text{Th}}$ (la resistencia interna de la fuente, la de una línea), la potencia de la carga, $V_{\text{Th}}^2 R_L/(R_{\text{Th}} + R_L)^2$, crece siempre que $R_{\text{Th}}$ baja: lo óptimo es $R_{\text{Th}} = 0$, no $R_{\text{Th}} = R_L$.
    Con $V_{\text{Th}} = 22\,\text{V}$ y una carga fija de 9 Ω, una red con $R_{\text{Th}} = 9\,\Omega$ le entrega 13.44 W, y una con $R_{\text{Th}} = 0$, $22^2/9 = 53.78\,\text{W}$.

### La curva normalizada

Con $r = R_L/R_{\text{Th}}$, la potencia relativa y el rendimiento del equivalente (la fracción de la potencia de la fuente $V_{\text{Th}}$ que llega a la carga) son

$$
\frac{p}{p_{\text{máx}}} = \frac{4r}{(1 + r)^2},
\qquad
\eta = \frac{R_L}{R_{\text{Th}} + R_L} = \frac{r}{1 + r}
$$

| $r = R_L/R_{\text{Th}}$ | 0.25 | 0.5 | 1 | 2 | 4 | 10 | 100 |
|:--|:--|:--|:--|:--|:--|:--|:--|
| $p/p_{\text{máx}}$ | 0.64 | 0.889 | 1 | 0.889 | 0.64 | 0.331 | 0.039 |
| $\eta$ | 0.20 | 0.33 | 0.50 | 0.67 | 0.80 | 0.91 | 0.99 |

Las dos fórmulas se obtienen de (4.21) y (4.24).
Con $R_L = r\,R_{\text{Th}}$, la potencia es $p = V_{\text{Th}}^2\,r R_{\text{Th}}/\left((1 + r)^2 R_{\text{Th}}^2\right)$, y al dividirla por $V_{\text{Th}}^2/(4R_{\text{Th}})$ queda $4r/(1 + r)^2$.
Para el rendimiento, la fuente $V_{\text{Th}}$ entrega $V_{\text{Th}}\,i$ y la carga recibe $R_L\,i^2$, con la misma corriente $i = V_{\text{Th}}/(R_{\text{Th}} + R_L)$: el cociente es $R_L\,i/V_{\text{Th}} = R_L/(R_{\text{Th}} + R_L)$, el mismo factor del divisor de tensión.

Tres lecturas:

- la potencia es la misma para $r$ y para $1/r$ (las cargas $R_L$ y $R_{\text{Th}}^2/R_L$ reciben lo mismo), así que el máximo es poco pronunciado: con la carga al doble o a la mitad de la óptima se pierde sólo un 11 %;
- en el punto de máxima potencia, la mitad de lo que produce la fuente equivalente se disipa en $R_{\text{Th}}$: el rendimiento es del 50 %;
- para rendimientos altos hay que alejarse mucho del máximo, del lado de $R_L \gg R_{\text{Th}}$.

### Máxima potencia frente a rendimiento

La adaptación conviene cuando la señal es débil y lo que importa es aprovecharla toda: una antena que entrega microvatios a un receptor, un sensor, la salida de un amplificador hacia un parlante.
El 50 % de rendimiento es irrelevante porque la energía en juego es mínima.

En un sistema de potencia es al revés: la energía es el producto, y perder la mitad sería inadmisible.
Una red se opera con cargas muy grandes frente a su resistencia de Thevenin, es decir, con potencias pequeñas frente a la potencia de cortocircuito.
Con la barra del ejemplo de la sección 4.6 ($V_{\text{Th}} = 246.67\,\text{V}$, $R_{\text{Th}} = 0.667\,\Omega$):

| Carga | $P_L$ | $V_3$ | Rendimiento real de la red |
|:--|:--|:--|:--|
| $R_L = 10\,\Omega$ (operación normal) | 5.35 kW | 231.3 V | 93.2 % |
| $R_L = R_{\text{Th}} = 0.667\,\Omega$ (adaptada) | 22.82 kW | 123.3 V | 50.0 % |

La carga adaptada recibe cuatro veces más potencia, pero con la tensión reducida a la mitad de la de vacío y los generadores disipando tanto como entregan.
La analogía en ca es el **límite de estabilidad en régimen permanente** de una línea: hay una potencia máxima transmisible, y la red se opera con un margen amplio por debajo de ella.

!!! note "El rendimiento del equivalente no es el de la red"
    El equivalente de Thevenin reproduce lo que ocurre en los terminales, no adentro (como en la transformación de fuentes).
    La potencia que disipa $R_{\text{Th}}$ en el equivalente no tiene por qué coincidir con las pérdidas reales de la red.
    En la barra de arriba coinciden casi exactamente (93.2 % real frente a 93.75 % del equivalente con 10 Ω), porque la red es una simple combinación de fuentes reales; en el ejemplo siguiente no.

### Ejemplo 4.13 del libro: carga óptima de una escalera con dos fuentes

Una fuente de 12 V con 6 Ω en serie, un resistor de 12 Ω en derivación, 3 Ω en serie, una fuente de 2 A en derivación y 2 Ω en serie alimentan una carga $R_L$; el ejemplo 4.13 (pp. 151–152) pide la carga de máxima potencia y esa potencia.

![Circuito del ejemplo 4.13: fuente de 12 V con un resistor de 6 Ω en serie; resistor de 12 Ω en derivación; resistor de 3 Ω en serie; fuente de 2 A en derivación que inyecta hacia arriba; resistor de 2 Ω en serie hasta el terminal a; carga RL entre a y b.](img/cap04/fig-4-50.png)

*Planteo.*
El libro obtiene $R_{\text{Th}}$ por serie y paralelo y $V_{\text{Th}}$ por análisis de lazo.
Aquí se obtienen los dos a la vez con transformaciones de fuente sucesivas, y se verifica resolviendo el circuito completo para varias cargas.

*Solución por transformación de fuentes.*

1. 12 V con 6 Ω pasan a $2\,\text{A}$ en paralelo con 6 Ω; con los 12 Ω en paralelo, $2\,\text{A}$ con $4\,\Omega$.
2. Vuelta a tensión: $8\,\text{V}$ en serie con 4 Ω; con los 3 Ω, $8\,\text{V}$ en serie con $7\,\Omega$.
3. A corriente: $8/7\,\text{A}$ en paralelo con 7 Ω; sumando la fuente de 2 A, $22/7\,\text{A}$ con 7 Ω.
4. A tensión: $22\,\text{V}$ en serie con 7 Ω; con los 2 Ω de salida, $22\,\text{V}$ en serie con $9\,\Omega$.

$$
V_{\text{Th}} = 22\,\text{V},
\qquad
R_{\text{Th}} = 9\,\Omega,
\qquad
R_L = 9\,\Omega,
\qquad
p_{\text{máx}} = \frac{22^2}{4 \cdot 9} = 13.44\,\text{W}
$$

*Verificación con el circuito completo.*
Resolviendo por análisis nodal el circuito original con distintas cargas:

| $R_L$ (Ω) | 3 | 8 | 9 | 10 | 27 |
|:--|:--|:--|:--|:--|:--|
| $p$ (W) | 10.08 | 13.40 | 13.44 | 13.41 | 10.08 |

El máximo está en 9 Ω y las cargas de 3 Ω y 27 Ω, recíprocas respecto de 9 Ω ($3 \cdot 27 = 9^2$), reciben la misma potencia.
Además, con los terminales en corto la corriente es $i_{sc} = 2.444\,\text{A}$, y $22/2.444 = 9\,\Omega$ confirma $R_{\text{Th}}$ por el tercer camino.

*Balance y rendimiento real.*
Con $R_L = 9\,\Omega$ las tensiones de nodo son 11.11 V (sobre el resistor de 12 Ω), 13.44 V (sobre la fuente de 2 A) y 11 V en la carga.
La fuente de 12 V entrega $1.78\,\text{W}$ y la de 2 A $26.89\,\text{W}$: en total $28.67\,\text{W}$, de los que la carga recibe 13.44 W.
El rendimiento real es del 46.9 %, no del 50 % del equivalente.

??? example "Código del ejemplo 4.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_13.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_13.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_13.m"
        ```

#### Problema de práctica 4.13: carga óptima con una fuente controlada

Se pide el valor de $R_L$ que recibe la máxima potencia del circuito de la figura 4.52 y el valor de esa potencia (p. 152).
Respuesta del libro: $R_L = 4.22\,\Omega$, $p_{\text{máx}} = 2.901\,\text{W}$.

![Circuito del problema de práctica 4.13: una fuente de 9 V (+ arriba) y un resistor de 2 Ω con la tensión vx (+ a la izquierda) llegan a un nodo central; de ese nodo baja un resistor de 1 Ω en serie con la fuente de tensión controlada 3vx (+ arriba); un resistor de 4 Ω lleva del nodo central a la carga RL, que baja al conductor inferior.](img/cap04/fig-4-52.png)

*Planteo.*
Por (4.23), la carga óptima es $R_L = R_{\text{Th}}$, el equivalente visto desde los terminales de la carga.
Se llama $m$ al nodo central; $v_x = 9 - v_m$.
Como hay una fuente dependiente, $R_{\text{Th}} = V_{\text{Th}}/i_{sc}$, con la tensión en vacío y la corriente de cortocircuito.

*Ecuaciones.*
La corriente que baja por la rama del resistor de 1 Ω es $v_m - 3v_x$.
Con los terminales abiertos, el resistor de 4 Ω no lleva corriente y $V_{\text{Th}} = v_m$; en cortocircuito se suma la corriente $v_m/4$ que va por él:

$$
\frac{9 - v_m}{2} = v_m - 3(9 - v_m)
\qquad\text{(abierto)},
\qquad
\frac{9 - v_m}{2} = v_m - 3(9 - v_m) + \frac{v_m}{4}
\qquad\text{(en corto)}
$$

*Solución.*
Abierto: $4.5\,v_m = 31.5$, $V_{\text{Th}} = 7\,\text{V}$.
En corto: $4.75\,v_m = 31.5$, $v_m = 6.6316\,\text{V}$ e $i_{sc} = v_m/4 = 1.6579\,\text{A}$.

$$
R_L = R_{\text{Th}} = \frac{7}{1.6579} = \frac{38}{9} = 4.2222\,\Omega,
\qquad
p_{\text{máx}} = \frac{V_{\text{Th}}^2}{4R_{\text{Th}}} = \frac{49}{16.889} = 2.9013\,\text{W}
$$

*Verificación.*
En el circuito completo con $R_L = 38/9\,\Omega$, la LCK en $m$ es $31.5 = (4.5 + 9/74)\,v_m$, que da $v_m = 6.8158\,\text{V}$; la corriente de la carga es $v_m/(4 + 38/9) = 0.82895\,\text{A}$ y su potencia, $0.82895^2 \cdot 4.2222 = 2.9013\,\text{W}$.
Con cargas vecinas la potencia es menor: $2.8992\,\text{W}$ con 4 Ω y $2.8807\,\text{W}$ con 5 Ω.

??? example "Código del problema de práctica 4.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_13.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_13.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_13.m"
        ```

*Libro: sección 4.8, ecuaciones (4.21)–(4.24), figuras 4.48–4.52, ejemplo 4.13, pp. 150–152.*

## 4.9 Comprobación de teoremas de circuitos con PSpice

Un simulador no aplica los teoremas, pero permite hacer el experimento que los define: excitar los terminales con una fuente de prueba, variar su valor y observar la respuesta.
Como la característica en los terminales es una recta, el barrido de cd (`.dc` en SPICE, el lenguaje de netlists que comparten PSpice y ngspice) la dibuja y de ella se leen los dos parámetros.

- **Thevenin:** una fuente de corriente de prueba en los terminales, barrida por ejemplo de 0 a 1 A.
  La tensión en los terminales en función de esa corriente es una recta cuya ordenada en el origen es $V_{\text{Th}}$ y cuya pendiente es $R_{\text{Th}}$.
- **Norton:** una fuente de tensión de prueba, barrida de 0 a 1 V.
  La corriente que sale del circuito por el terminal $a$ tiene ordenada en el origen $I_N$ y pendiente $-1/R_N$.
- **Máxima potencia:** se barre el valor de la carga y se grafica la potencia que recibe; el máximo aparece en $R_L = R_{\text{Th}}$.

En los tres casos la lectura se apoya en una recta o una curva ya conocidas.
Con una fuente de corriente de prueba $I_p$ que inyecta en $a$, la relación (4.17) da $v = V_{\text{Th}} + R_{\text{Th}}\,I_p$: la tensión crece con la corriente inyectada.
Con una fuente de tensión de prueba $V_p$, la corriente que sale del circuito por $a$ es $i = I_N - V_p/R_N$, que es (4.20) con el signo cambiado.
Dos puntos de cada barrido bastarían; con más puntos se comprueba además que la característica es una recta, es decir, que el circuito es lineal.

El libro lo hace con PSpice y su editor de esquemas (fuentes ISRC y VSRC, barrido de cd y gráfico en Probe).
Los ejemplos 4.14 y 4.15 se resuelven aquí con ngspice, que lee el mismo formato de netlist.

### Ejemplo 4.14 del libro: los equivalentes con PSpice

Se piden los equivalentes de Thevenin y de Norton del circuito del ejemplo 4.9 (figura 4.31), obtenidos por simulación (pp. 153–154).

![Circuito del ejemplo 4.14, el mismo de la figura 4.31: fuente de 5 A que inyecta en un nodo superior izquierdo; de ese nodo baja un resistor de 4 Ω (tensión vx, + arriba); un resistor de 2 Ω y, por encima, una fuente controlada 2vx (terminal − a la izquierda, + a la derecha) unen ese nodo con un nodo central; del nodo central baja un resistor de 6 Ω y sale otro de 2 Ω hacia el terminal a; b es la línea inferior.](img/cap04/fig-4-31.png)

*Planteo.*
Los nodos se llaman como en la sección 4.5: $L$ sobre el resistor de 4 Ω, $M$ sobre el de 6 Ω y $a$ el terminal; $b$ es la referencia.
La fuente controlada se escribe `E1 M L L 0 2`, que impone $v_M - v_L = 2\,v_L$.
Para Thevenin se agrega una fuente de corriente de prueba, `Ip 0 a`, que inyecta su corriente en $a$, y se la barre de 0 a 1 A:

```spice
Thevenin del ejemplo 4.9 con una fuente de prueba
I5  0 L DC 5
R4  L 0 4
R2i L M 2
E1  M L L 0 2
R6  M 0 6
R2o M a 2
Ip  0 a DC 0
.dc Ip 0 1 0.5
.print dc v(a)
.end
```

*Ecuaciones.*
Las rectas esperadas, con los valores calculados a mano en el ejemplo 4.9 ($V_{\text{Th}} = 20\,\text{V}$, $R_{\text{Th}} = 6\,\Omega$, $I_N = 10/3\,\text{A}$), son

$$
v(a) = 20 + 6\,I_p,
\qquad
i = \frac{10}{3} - \frac{V_p}{6}
$$

con $v(a)$ en volts, $I_p$ e $i$ en amperes y $V_p$ en volts.

*Solución.*
El barrido de `Ip` da $v(a) = 20$, $23$ y $26\,\text{V}$ para 0, 0.5 y 1 A.
La ordenada al origen es $V_{\text{Th}} = 20\,\text{V}$ y la pendiente, $R_{\text{Th}} = (26 - 20)/1 = 6\,\Omega$.

Para Norton se reemplaza `Ip` por `Vp a 0 DC 0` y se barre `Vp` de 0 a 1 V.
ngspice informa la corriente que entra al terminal $+$ de la fuente de prueba, que es la que sale del circuito por $a$: $3.333\,\text{A}$ con 0 V, $3.250\,\text{A}$ con 0.5 V y $3.167\,\text{A}$ con 1 V.
La ordenada al origen es $I_N = 10/3\,\text{A}$ y la pendiente, $-(3.333 - 3.167)/1 = -1/6\,\text{S}$, es decir, $G_N = 1/R_N = 0.1667\,\text{S}$.

*Verificación.*
Los tres puntos de cada barrido están alineados (los incrementos son iguales, 3 V y $-0.0833\,\text{A}$ por cada medio paso), y los valores coinciden con los del ejemplo 4.9 y entre sí: $V_{\text{Th}}/I_N = 20/(10/3) = 6\,\Omega$.
El libro obtiene lo mismo con PSpice; sus valores para Norton, $I_N = 3.335\,\text{A}$ y $G_N = 3.335 - 3.165 = 0.17\,\text{S}$, están leídos del gráfico y son los exactos $3.333\,\text{A}$ y $0.1667\,\text{S}$ con el error de esa lectura.

??? example "Código del ejemplo 4.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_14.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_14.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_14.m"
        ```

#### Problema de práctica 4.14: el problema de práctica 4.9 con el simulador

Se pide repetir con el simulador el equivalente de Thevenin del problema de práctica 4.9, el circuito de la figura 4.34 (p. 154).
Respuesta del libro: $V_{\text{Th}} = 5.33\,\text{V}$, $R_{\text{Th}} = 0.44\,\Omega$.

![Circuito del problema de práctica 4.14, el mismo del problema de práctica 4.9: una fuente de 6 V (+ arriba) y un resistor de 5 Ω llegan a un nodo del que baja una fuente de corriente controlada 1.5Ix que inyecta hacia arriba; la corriente Ix circula por un resistor de 3 Ω hasta el terminal a, del que baja un resistor de 4 Ω hasta el terminal b.](img/cap04/fig-4-34.png)

*Planteo.*
Como en el ejemplo 4.14, se conecta en $a$ una fuente de prueba y se barre su valor; dos puntos de cada barrido bastan, porque la característica es una recta.
Una fuente de corriente $I_p$ de 0 y 1 A da $V_{\text{Th}}$ (con 0 A) y $R_{\text{Th}}$ (lo que sube $v_a$ por cada ampere); una fuente de tensión $V_p$ de 0 y 1 V da $I_N$ (con 0 V) y la pendiente $G_N = 1/R_{\text{Th}}$.
En ngspice, la fuente controlada por corriente es un elemento `F` que lee la corriente de una fuente de 0 V en serie con el resistor de 3 Ω.

*Ecuaciones.*
La recta en los terminales y su forma de Norton son

$$
v_a = V_{\text{Th}} + R_{\text{Th}}\, I_p,
\qquad
i = I_N - G_N\, V_p
$$

con $i$ la corriente que sale del circuito por $a$ y entra a la fuente de prueba por su terminal $+$.

*Solución.*
Los cuatro puntos son $v_a = 5.3333\,\text{V}$ con $I_p = 0$, $v_a = 5.7778\,\text{V}$ con $I_p = 1\,\text{A}$, $i = 12\,\text{A}$ con $V_p = 0$ e $i = 9.75\,\text{A}$ con $V_p = 1\,\text{V}$:

$$
V_{\text{Th}} = 5.333\,\text{V},
\qquad
R_{\text{Th}} = 0.4444\,\Omega,
\qquad
I_N = 12\,\text{A},
\qquad
G_N = 2.25\,\text{S}
$$

*Verificación.*
Los dos barridos son la misma recta: $1/G_N = 0.4444\,\Omega = R_{\text{Th}}$ y $I_N/G_N = 5.333\,\text{V} = V_{\text{Th}}$.
Los valores coinciden con los del cálculo a mano del problema de práctica 4.9, incluida la corriente de cortocircuito de 12 A.

??? example "Código del problema de práctica 4.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_14.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_14.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_14.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_14.m"
        ```

### Ejemplo 4.15 del libro: barrido de la carga

Se pide la potencia máxima que una fuente de 1 V con 1 kΩ en serie entrega a una carga variable $R_L$, obtenida con un barrido (figura 4.55, pp. 154–155).

![Circuito del ejemplo 4.15: una fuente de 1 V (+ arriba) en serie con un resistor de 1 kΩ y una carga variable RL.](img/cap04/fig-4-55.png)

*Planteo.*
El circuito ya tiene la forma de un equivalente de Thevenin, con $V_{\text{Th}} = 1\,\text{V}$ y $R_{\text{Th}} = 1\,\text{k}\Omega$.
El libro define la resistencia de carga como un parámetro global de PSpice y lo barre de 100 Ω a 5 kΩ en pasos de 100 Ω.
ngspice puede barrer directamente el valor de un resistor (`.dc RL 500 2000 500`), sin el parámetro.
La potencia se obtiene con una fuente de 0 V en serie con la carga, que hace de amperímetro: con `Vm 2 3 DC 0` delante de la carga `RL 3 0`, basta `.print dc v(3)*i(Vm)`.

*Ecuaciones.*
La curva esperada es (4.21) con los valores del circuito:

$$
p = \left(\frac{1}{1000 + R_L}\right)^2 R_L
$$

con $R_L$ en ohms y $p$ en watts.

*Solución.*

| $R_L$ | 100 Ω | 500 Ω | 1 kΩ | 2 kΩ | 5 kΩ |
|:--|:--|:--|:--|:--|:--|
| $p$ | 82.6 μW | 222.2 μW | 250 μW | 222.2 μW | 138.9 μW |

El máximo, 250 μW, aparece en $R_L = 1\,\text{k}\Omega$, igual a $R_{\text{Th}}$.

*Verificación.*
La fórmula (4.24) da $p_{\text{máx}} = 1^2/(4 \cdot 1000) = 250\,\mu\text{W}$.
Las cargas de 500 Ω y 2 kΩ reciben la misma potencia, 222 μW, porque son recíprocas respecto de $R_{\text{Th}}$ ($500 \cdot 2000 = 1000^2$): es la simetría $R_L \leftrightarrow R_{\text{Th}}^2/R_L$ de la sección 4.8.
En el máximo, la corriente es de 0.5 mA y la fuente entrega $1 \cdot 0.5\,\text{mA} = 500\,\mu\text{W}$, el doble de lo que recibe la carga: el rendimiento es del 50 %.

??? example "Código del ejemplo 4.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_15.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_15.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_15.m"
        ```

#### Problema de práctica 4.15: el barrido con una resistencia interna de 2 kΩ

Se pide la máxima potencia que recibe $R_L$ si en el circuito de la figura 4.55 el resistor de 1 kΩ se reemplaza por uno de 2 kΩ (p. 155).
Respuesta del libro: 125, sin unidad; el valor es 125 μW.

![Circuito del problema de práctica 4.15, el de la figura 4.55: una fuente de 1 V (+ arriba) en serie con un resistor, que en este problema es de 2 kΩ en lugar de 1 kΩ, y una carga variable RL.](img/cap04/fig-4-55.png)

*Planteo.*
El circuito sigue teniendo la forma de un equivalente de Thevenin, ahora con $V_{\text{Th}} = 1\,\text{V}$ y $R_{\text{Th}} = 2\,\text{k}\Omega$.
Se repite el barrido del ejemplo 4.15, de 100 Ω a 5 kΩ en pasos de 100 Ω.

*Ecuaciones.*

$$
p = \left(\frac{1}{2000 + R_L}\right)^2 R_L,
\qquad
p_{\text{máx}} = \frac{V_{\text{Th}}^2}{4R_{\text{Th}}}
$$

*Solución.*
El máximo del barrido está en $R_L = 2\,\text{k}\Omega$, igual a la nueva $R_{\text{Th}}$:

$$
p_{\text{máx}} = \frac{1}{4 \cdot 2000} = 125\,\mu\text{W}
$$

Duplicar la resistencia interna reduce la máxima potencia a la mitad (de 250 μW a 125 μW) y lleva el máximo a una carga dos veces mayor.

*Verificación.*
Las cargas de 1 kΩ y 4 kΩ, recíprocas respecto de 2 kΩ ($1000 \cdot 4000 = 2000^2$), reciben la misma potencia, $1000/3000^2 = 4000/6000^2 = 111.1\,\mu\text{W}$, menor que la del máximo.
En el máximo la corriente es $1/4000 = 0.25\,\text{mA}$ y la fuente entrega $250\,\mu\text{W}$, el doble de lo que recibe la carga.

??? example "Código del problema de práctica 4.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_15.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_15.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_15.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_15.m"
        ```

*Libro: sección 4.9, figuras 4.53–4.57, ejemplos 4.14–4.15, pp. 152–155; apéndice D.*

## 4.10 Aplicaciones

### 4.10.1 Modelado de fuentes

Lo que hace ideal a una fuente es que una de sus dos magnitudes no depende de la otra: la tensión de una fuente ideal de tensión no depende de la corriente que se le pida, y la corriente de una ideal de corriente no depende de la tensión que encuentre.
Una batería, un generador o una fuente de laboratorio sólo se acercan a eso, y la forma más simple de describir cuánto se apartan es su equivalente de Thevenin o de Norton: una fuente ideal con una resistencia interna $R_s$ en serie, o una fuente de corriente con una $R_p$ en paralelo.

Con una carga $R_L$, los divisores de tensión y de corriente dan

$$
v_L = \frac{R_L}{R_s + R_L}\, v_s
\tag{4.25}
$$

$$
i_L = \frac{R_p}{R_p + R_L}\, i_s
\tag{4.26}
$$

La tensión en los terminales baja cuando la carga toma más corriente; es el **efecto de carga**.
En (4.25), $v_s$ es la tensión de la fuente ideal del modelo, $R_s$ su resistencia interna en serie y $v_L$ la tensión que llega a la carga $R_L$; en (4.26), $i_s$ es la corriente de la fuente ideal, $R_p$ la resistencia interna en paralelo e $i_L$ la corriente de la carga.
Las dos fórmulas tienen la misma forma con los papeles cambiados: la tensión de la carga se acerca a $v_s$ cuando $R_L$ **crece**, y la corriente de la carga se acerca a $i_s$ cuando $R_L$ **disminuye**.
En los extremos, la fuente de tensión real en cortocircuito entrega $v_s/R_s$, una corriente finita, y la fuente de corriente real en vacío presenta $i_s R_p$, una tensión finita; las ideales darían en esos casos una corriente o una tensión sin límite.
Una fuente de tensión se acerca a la ideal cuando $R_s \ll R_L$, y una de corriente cuando $R_p \gg R_L$.
Las dos condiciones dicen lo mismo de distinta manera: la fuente es casi ideal si su resistencia de Thevenin es despreciable (tensión) o muy grande (corriente) frente a la de la carga.

**Cómo se miden $v_s$ y $R_s$.**
La tensión en vacío da directamente la fuente, porque sin corriente no hay caída en $R_s$:

$$
v_s = v_{oc}
\tag{4.27}
$$

Para la resistencia interna, el libro propone ajustar una carga variable hasta que la tensión en los terminales sea la mitad de la de vacío; en ese punto la carga es igual a la resistencia interna:

$$
R_s = R_L \quad \text{(cuando } v_L = v_{oc}/2\text{)}
\tag{4.28}
$$

La regla se obtiene de (4.25): $v_L = v_s/2$ exige $R_L/(R_s + R_L) = 1/2$, es decir, $R_L = R_s$; es también el punto de máxima transferencia de potencia de la sección 4.8.
No hace falta llegar a la mitad.
Con una carga conocida cualquiera, (4.25) se despeja para $R_s$:

$$
\frac{v_{oc}}{v_L} = \frac{R_s + R_L}{R_L}
\quad\Rightarrow\quad
R_s = R_L\left(\frac{v_{oc}}{v_L} - 1\right) = \frac{v_{oc} - v_L}{i_L}
$$

La última forma se lee directamente en el circuito: la tensión que falta en los terminales, $v_{oc} - v_L$, es la caída en $R_s$, recorrida por la corriente de la carga $i_L = v_L/R_L$.
**Dos mediciones con cargas conocidas** bastan, porque la característica es una recta; una de ellas puede ser la de vacío.

!!! warning "La medición a media tensión no siempre es prudente"
    Con una fuente de resistencia interna muy pequeña, cargarla hasta la mitad de su tensión es casi un cortocircuito.
    Una batería de automóvil de 12 V y 0.05 Ω (los valores que da el libro como referencia) entregaría 120 A en ese punto.
    Con baterías, fuentes de laboratorio o la red, se mide con una carga moderada y se calcula $R_s = (v_{oc} - v_L)/i_L$.

### Ejemplo 4.16 del libro: el modelo de una fuente

Una fuente presenta 12 V en sus terminales cuando alimenta una carga que consume 2 W, y 12.4 V sin carga; se piden $v_s$ y $R_s$ y la tensión que tendría con una carga de 8 Ω (p. 157).

![Figura 4.62 del ejemplo 4.16: a) dentro de un recuadro de trazos, la fuente vs (+ arriba) en serie con Rs; en los terminales, la tensión vL (+ arriba) sobre la carga RL, recorrida por iL; b) el mismo modelo con 12.4 V y 2.4 Ω, que alimenta una carga de 8 Ω con la tensión v.](img/cap04/fig-4-62.png)

*Planteo.*
La fuente se modela con $v_s$ en serie con $R_s$ (figura 4.62a).
Hay dos mediciones: en vacío, $v_{oc} = 12.4\,\text{V}$; con carga, $v_L = 12\,\text{V}$ y $p_L = 2\,\text{W}$.
La segunda no da la resistencia de la carga, sino su potencia, de la que se obtienen $R_L$ e $i_L$.

*Ecuaciones.*

$$
v_s = v_{oc},
\qquad
R_L = \frac{v_L^2}{p_L},
\qquad
i_L = \frac{v_L}{R_L},
\qquad
R_s = \frac{v_s - v_L}{i_L}
$$

Para la parte b), con el modelo ya conocido, el divisor (4.25) da la tensión con la nueva carga.

*Solución.*

- a) $v_s = 12.4\,\text{V}$; $R_L = 12^2/2 = 72\,\Omega$; $i_L = 12/72 = 1/6 = 0.1667\,\text{A}$; $R_s = 0.4/(1/6) = 2.4\,\Omega$.
- b) Con 8 Ω: $v = \dfrac{8}{8 + 2.4} \cdot 12.4 = 9.538\,\text{V}$.

*Verificación.*
La fórmula de las dos mediciones da el mismo valor sin pasar por la corriente: $R_s = 72\,(12.4/12 - 1) = 2.4\,\Omega$; y el divisor con el modelo reproduce la medición con carga, $12.4 \cdot 72/74.4 = 12\,\text{V}$.
Para la parte b), la corriente es $12.4/10.4 = 1.1923\,\text{A}$ y la tensión en los terminales, $12.4 - 2.4 \cdot 1.1923 = 9.538\,\text{V}$.
La fuente ideal entrega $14.785\,\text{W}$, de los que $11.373\,\text{W}$ llegan a la carga y $3.412\,\text{W}$ se disipan en $R_s$.
El efecto de carga crece con la corriente: con 72 Ω la tensión cae un 3.2 % respecto de la de vacío, y con 8 Ω, un 23.1 %.

??? example "Código del ejemplo 4.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_16.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_16.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_16.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 4.16, p. 157, dice «al desconectar la carga, como se muestra en la figura 4.62a), $v_L = 12\,\text{V}$»; debe decir al **conectarla**, porque la figura y los números corresponden a la carga conectada, y desconectada la tensión es la de vacío, 12.4 V.

!!! warning "Errata del libro"
    Ejemplo 4.16, p. 157, dice $i_L = v_L/R_L = 12^2/72 = 1/6\,\text{A}$; debe decir $12/72$, porque $v_L = 12\,\text{V}$ y $12^2/72$ vale 2.

#### Problema de práctica 4.16: el modelo de un amplificador

Un amplificador presenta 9 V en vacío y 8 V cuando se le conecta un altavoz de 20 Ω; se pide la tensión con un altavoz de 10 Ω (pp. 157–158).
Respuesta del libro: 7.2 V.

![Esquema del problema de práctica 4.16: el amplificador, dentro de un recuadro, es una fuente vs (+ arriba) en serie con su resistencia interna Rs; en sus terminales se conecta el altavoz, una resistencia RL de 20 Ω o de 10 Ω, con la tensión vL (+ arriba).](img/cap04/esquema-amplificador-altavoz.png)

*Planteo.*
El amplificador se modela como en la sección 4.10.1: una fuente $v_s$ en serie con $R_s$.
La medición en vacío da $v_s$, y la medición con el altavoz de 20 Ω, $R_s$.

*Ecuaciones.*

$$
v_s = v_{oc},
\qquad
i_L = \frac{v_L}{R_L},
\qquad
R_s = \frac{v_s - v_L}{i_L},
\qquad
v = \frac{R_L'}{R_s + R_L'}\, v_s
$$

con $R_L' = 10\,\Omega$ en el último paso.

*Solución.*
$v_s = 9\,\text{V}$; con el altavoz de 20 Ω, $i_L = 8/20 = 0.4\,\text{A}$ y $R_s = 1/0.4 = 2.5\,\Omega$.
Con el de 10 Ω:

$$
v = \frac{10}{2.5 + 10} \cdot 9 = 7.2\,\text{V}
$$

*Verificación.*
La fórmula sin pasar por la corriente da el mismo modelo: $R_s = 20\,(9/8 - 1) = 2.5\,\Omega$, y el divisor con 20 Ω reproduce la medición, $9 \cdot 20/22.5 = 8\,\text{V}$.
Con 10 Ω la corriente es $9/12.5 = 0.72\,\text{A}$ y la tensión en los terminales, $9 - 2.5 \cdot 0.72 = 7.2\,\text{V}$; el altavoz recibe $5.184\,\text{W}$, frente a los $3.2\,\text{W}$ del de 20 Ω.

??? example "Código del problema de práctica 4.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_16.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_16.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_16.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_16.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_16.m"
        ```

### 4.10.2 Medición de la resistencia

El puente de Wheatstone mide una resistencia desconocida $R_x$ comparándola con resistencias conocidas, sin depender de la exactitud de un voltímetro.
Son dos divisores de tensión alimentados por la misma fuente $v$, unidos en sus puntos medios por un galvanómetro (un amperímetro muy sensible, del orden de los microamperes).
El libro lo ubica entre los instrumentos de medición: el puente cubre el rango medio, aproximadamente de 1 Ω a 1 MΩ; las resistencias por debajo de ese rango se miden con un milióhmetro y las que lo superan con un megóhmetro (el libro lo llama «probador de Megger», p. 158).

![Puente de Wheatstone: fuente v que alimenta dos divisores en paralelo, el de la izquierda formado por R1 arriba y R2 (ajustable) abajo, el de la derecha por R3 arriba y Rx abajo; un galvanómetro une los puntos medios; v1 es la tensión de R2 y v2 la de Rx.](img/cap04/fig-4-63.png)

**Puente equilibrado.**
Se ajusta $R_2$ hasta que el galvanómetro marque cero.
Sin corriente por el galvanómetro, cada divisor trabaja como si estuviera solo, y las dos tensiones de los puntos medios son iguales:

$$
v_1 = \frac{R_2}{R_1 + R_2}\, v = v_2 = \frac{R_x}{R_3 + R_x}\, v
\tag{4.29}
$$

Igualando, $R_2 (R_3 + R_x) = R_x (R_1 + R_2)$, es decir $R_2 R_3 = R_1 R_x$:

$$
R_x = \frac{R_3}{R_1}\, R_2
\tag{4.30}
$$

El resultado no depende de $v$ ni de la resistencia del galvanómetro: sólo de la relación entre resistencias conocidas.
En (4.29) y (4.30), $R_1$ y $R_3$ son los resistores superiores de cada divisor, $R_2$ el resistor ajustable, $R_x$ la resistencia que se mide, y $v_1$ y $v_2$ las tensiones de $R_2$ y de $R_x$.
La condición de equilibrio se recuerda como un producto cruzado: los productos de los resistores opuestos son iguales, $R_2 R_3 = R_1 R_x$.
El instrumento sólo tiene que indicar cero, no medir un valor: por eso su exactitud y su resistencia no influyen, y la medición es tan exacta como los tres resistores conocidos.
Con $R_1 = R_3$, la lectura de $R_2$ en el equilibrio es directamente $R_x$.

!!! warning "Errata del libro"
    (4.29), p. 158, dice $v_L$ en el primer miembro; debe decir $v_1$, porque es la tensión de $R_2$.

**Puente desequilibrado.**
Si el puente no está en equilibrio, la corriente del galvanómetro se obtiene del equivalente de Thevenin visto desde sus terminales.
Con la fuente apagada (en corto), $R_1 \parallel R_2$ queda en serie con $R_3 \parallel R_x$, y la tensión de vacío es la diferencia de las dos salidas de los divisores:

$$
R_{\text{Th}} = R_1 \parallel R_2 + R_3 \parallel R_x,
\qquad
V_{\text{Th}} = v_1 - v_2,
\qquad
I = \frac{V_{\text{Th}}}{R_{\text{Th}} + R_m}
\tag{4.31}
$$

con $R_m$ la resistencia del galvanómetro.
La corriente $I$ va del punto medio de la izquierda al de la derecha, que es el sentido asociado a $V_{\text{Th}} = v_1 - v_2$.
La resistencia se entiende al apagar la fuente: su corto une el extremo superior de los dos divisores con el inferior, de modo que, visto desde el punto medio de la izquierda, $R_1$ y $R_2$ van los dos al mismo conductor y quedan en paralelo, y lo mismo $R_3$ y $R_x$ desde el otro punto medio; los dos paralelos quedan en serie entre los terminales del galvanómetro.
El puente equilibrado es el caso $V_{\text{Th}} = 0$ de (4.31): la corriente es nula para cualquier $R_m$.

### Ejemplo 4.17 del libro: medir con el puente equilibrado

En el puente de la figura 4.63, $R_1 = 500\,\Omega$ y $R_3 = 200\,\Omega$, y el galvanómetro marca cero cuando $R_2$ se ajusta a 125 Ω; se pide $R_x$ (p. 158).

![Puente de Wheatstone del ejemplo 4.17 (figura 4.63): la fuente v alimenta dos divisores en paralelo, R1 = 500 Ω arriba y R2 = 125 Ω (ajustable) abajo a la izquierda, R3 = 200 Ω arriba y Rx abajo a la derecha; el galvanómetro une los puntos medios.](img/cap04/fig-4-63.png)

*Planteo.*
Con el galvanómetro en cero, los dos puntos medios están a la misma tensión y vale la condición de equilibrio (4.30).
No hacen falta la tensión de la fuente ni la resistencia del galvanómetro, que el enunciado no da.

*Ecuaciones.*

$$
R_x = \frac{R_3}{R_1}\,R_2
$$

*Solución.*

$$
R_x = \frac{200}{500} \cdot 125 = 0.4 \cdot 125 = 50\,\Omega
$$

*Verificación.*
Cada divisor por separado: a la izquierda, $v_1 = v \cdot 125/(500 + 125) = 0.2\,v$; a la derecha, $v_2 = v \cdot 50/(200 + 50) = 0.2\,v$.
Las dos salidas son iguales para cualquier $v$, y los productos cruzados coinciden: $R_2 R_3 = 125 \cdot 200 = 25\,000$ y $R_1 R_x = 500 \cdot 50 = 25\,000$.
Para ver qué detecta el instrumento se agregan datos supuestos, que el ejemplo no da: $v = 10\,\text{V}$ y un galvanómetro de $R_m = 50\,\Omega$.
Con $R_x = 50\,\Omega$, $V_{\text{Th}} = 0$ e $I = 0$.
Si la resistencia medida fuera de 51 Ω, un 2 % mayor, $v_2 = 10 \cdot 51/251 = 2.03187\,\text{V}$, $V_{\text{Th}} = 2 - 2.03187 = -31.87\,\text{mV}$, $R_{\text{Th}} = 500 \parallel 125 + 200 \parallel 51 = 100 + 40.64 = 140.64\,\Omega$ e $I = -31.87\,\text{mV}/190.64\,\Omega = -167.2\,\mu\text{A}$, una corriente que un galvanómetro con resolución de microamperes detecta.

??? example "Código del ejemplo 4.17"

    === "Python"

        ```python title="ejemplo_4_17.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_17.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_17.m"
        ```

#### Problema de práctica 4.17: la resistencia que equilibra el puente

En un puente de Wheatstone con $R_1 = R_3 = 1\,\text{k}\Omega$, el galvanómetro marca cero cuando $R_2$ se ajusta a 3.2 kΩ; se pide la resistencia desconocida (p. 159).
Respuesta del libro: $R_x = 3.2\,\text{k}\Omega$.

![Puente de Wheatstone del problema de práctica 4.17 (figura 4.63): la fuente v alimenta dos divisores en paralelo, R1 = 1 kΩ arriba y R2 = 3.2 kΩ (ajustable) abajo a la izquierda, R3 = 1 kΩ arriba y Rx abajo a la derecha; el galvanómetro une los puntos medios.](img/cap04/fig-4-63.png)

*Planteo.*
Con el galvanómetro en cero, los dos puntos medios están a la misma tensión y vale la condición de equilibrio (4.30); no hacen falta la tensión de la fuente ni la resistencia del galvanómetro.

*Ecuaciones.*

$$
R_x = \frac{R_3}{R_1}\, R_2
$$

*Solución.*

$$
R_x = \frac{1}{1} \cdot 3.2\,\text{k}\Omega = 3.2\,\text{k}\Omega
$$

Con $R_1 = R_3$, la lectura de $R_2$ en el equilibrio es directamente $R_x$.

*Verificación.*
Cada divisor por separado: $v_1 = v \cdot 3.2/(1 + 3.2) = 0.7619\,v$ y $v_2 = v \cdot 3.2/(1 + 3.2) = 0.7619\,v$, iguales para cualquier $v$.
Los productos cruzados coinciden: $R_2 R_3 = 3.2 \cdot 1 = 3.2\,\text{k}\Omega^2$ y $R_1 R_x = 1 \cdot 3.2 = 3.2\,\text{k}\Omega^2$.

??? example "Código del problema de práctica 4.17"

    === "Python"

        ```python title="problema_de_practica_4_17.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_17.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_17.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_17.m"
        ```

### Ejemplo 4.18 del libro: un puente desequilibrado

Se pide la corriente del galvanómetro, de 40 Ω, en el puente de la figura 4.64, alimentado con 220 V (pp. 159–160).

![Circuito del ejemplo 4.18: una fuente de 220 V (+ arriba) alimenta dos ramas; la izquierda tiene 3 kΩ arriba y 1 kΩ abajo, unidos en el punto a; la derecha, 400 Ω arriba y 600 Ω abajo, unidos en el punto b; entre a y b, un resistor de 40 Ω en serie con el galvanómetro G.](img/cap04/fig-4-64.png)

*Planteo.*
El galvanómetro es la carga y se retira; se busca el equivalente de Thevenin entre $a$ (punto medio de la rama izquierda) y $b$ (punto medio de la derecha), con $a$ como terminal positivo.
La corriente $I$ se toma de $a$ hacia $b$ por el galvanómetro.

*Ecuaciones.*
Con la fuente en corto, cada rama queda como dos resistores en paralelo, y las dos ramas, en serie entre $a$ y $b$; sin el galvanómetro, cada rama es un divisor de tensión:

$$
R_{\text{Th}} = 3000 \parallel 1000 + 400 \parallel 600,
\qquad
v_1 = \frac{1000}{1000 + 3000} \cdot 220,
\qquad
v_2 = \frac{600}{600 + 400} \cdot 220
$$

$$
V_{\text{Th}} = v_1 - v_2,
\qquad
I = \frac{V_{\text{Th}}}{R_{\text{Th}} + R_m}
$$

*Solución.*

$$
R_{\text{Th}} = 750 + 240 = 990\,\Omega,
\qquad
v_1 = 55\,\text{V},
\quad
v_2 = 132\,\text{V},
\qquad
V_{\text{Th}} = -77\,\text{V}
$$

$$
I = \frac{-77}{990 + 40} = -74.76\,\text{mA}
$$

El signo indica que la corriente real va de $b$ hacia $a$: el punto $b$ está a mayor tensión.

*Verificación.*
Con el galvanómetro conectado, el análisis nodal tiene dos incógnitas, $v_a$ y $v_b$.
Con las conductancias en milisiemens ($1/3$, $1$, $2.5$, $1/0.6$ y, para los 40 Ω, $25$) y las corrientes en miliamperes,

$$
\begin{bmatrix} 26.3333 & -25 \\ -25 & 29.1667 \end{bmatrix}
\begin{bmatrix} v_a \\ v_b \end{bmatrix}
=
\begin{bmatrix} 73.3333 \\ 550 \end{bmatrix}
\quad\Rightarrow\quad
v_a = 111.0680\,\text{V},\;\; v_b = 114.0583\,\text{V}
$$

e $I = (v_a - v_b)/40\,\Omega = -2.9903/40 = -74.76\,\text{mA}$.
El galvanómetro, de 40 Ω frente a los 990 Ω de $R_{\text{Th}}$, carga a los dos divisores y acerca sus salidas: de 55 V y 132 V en vacío pasan a 111.07 V y 114.06 V, y la diferencia baja de 77 V a 2.99 V.
Balance de potencia: la fuente entrega $220 \cdot (36.311 + 264.854)\,\text{mA} = 66.256\,\text{W}$, y los resistores de 3 kΩ, 1 kΩ, 400 Ω, 600 Ω y 40 Ω absorben $3.955 + 12.336 + 28.059 + 21.682 + 0.224 = 66.256\,\text{W}$.

??? example "Código del ejemplo 4.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/ejemplo_4_18.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_18.py"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_18.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_18.m"
        --8<-- "src/course/apuntes/cap04/ejemplo_4_18.m"
        ```

#### Problema de práctica 4.18: la corriente del galvanómetro en un puente desequilibrado

Se pide la corriente del galvanómetro, de 14 Ω, en el puente de la figura 4.66, alimentado por una batería de 16 V (p. 160).
Respuesta del libro: 64 mA.

![Circuito del problema de práctica 4.18: un puente en forma de rombo; del vértice superior salen un resistor de 20 Ω hacia el vértice izquierdo y uno de 30 Ω hacia el derecho; del vértice inferior, uno de 60 Ω hacia el izquierdo y uno de 40 Ω hacia el derecho; el galvanómetro G en serie con un resistor de 14 Ω une el vértice superior con el inferior; la batería de 16 V, con la placa larga (+) del lado izquierdo, une los vértices izquierdo y derecho por abajo.](img/cap04/fig-4-66.png)

*Planteo.*
Se llama $t$ al vértice superior, $n$ al inferior, $l$ al izquierdo y $r$ al derecho, que es la referencia; la batería fija $v_l = 16\,\text{V}$.
El galvanómetro con sus 14 Ω es la carga: se retira y se busca el equivalente de Thevenin entre $t$ y $n$, con $t$ como terminal positivo.

*Ecuaciones.*
Sin el galvanómetro, cada mitad es un divisor entre $l$ y $r$; con la batería en cortocircuito, $l$ y $r$ quedan unidos y cada par de resistores que llega a un mismo vértice queda en paralelo:

$$
v_t = \frac{30}{20 + 30} \cdot 16,
\qquad
v_n = \frac{40}{60 + 40} \cdot 16,
\qquad
R_{\text{Th}} = 20 \parallel 30 + 60 \parallel 40
$$

*Solución.*

$$
v_t = 9.6\,\text{V},
\quad
v_n = 6.4\,\text{V},
\qquad
V_{\text{Th}} = 3.2\,\text{V},
\qquad
R_{\text{Th}} = 12 + 24 = 36\,\Omega
$$

$$
I = \frac{V_{\text{Th}}}{R_{\text{Th}} + 14} = \frac{3.2}{50} = 64\,\text{mA}
$$

La corriente va de $t$ hacia $n$ por el galvanómetro.

*Verificación.*
Con el galvanómetro conectado, la LCK en $t$ y en $n$ es

$$
\frac{v_t - 16}{20} + \frac{v_t}{30} + \frac{v_t - v_n}{14} = 0,
\qquad
\frac{v_n - 16}{60} + \frac{v_n}{40} + \frac{v_n - v_t}{14} = 0
$$

que da $v_t = 8.832\,\text{V}$ y $v_n = 7.936\,\text{V}$, e $I = 0.896/14 = 64\,\text{mA}$.
Balance de potencia: la batería entrega $16 \cdot 0.4928 = 7.8848\,\text{W}$, y los resistores de 20 Ω, 30 Ω, 60 Ω, 40 Ω y 14 Ω absorben $2.5690 + 2.6001 + 1.0838 + 1.5745 + 0.0573 = 7.8848\,\text{W}$.

??? example "Código del problema de práctica 4.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_18.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_4_18.py"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_18.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_4_18.m"
        --8<-- "src/course/apuntes/cap04/problema_de_practica_4_18.m"
        ```

### Ejemplo propio 4.7: sensibilidad de un puente casi equilibrado

Un puente se alimenta con $v = 10\,\text{V}$ y tiene $R_1 = R_3 = 1\,\text{k}\Omega$ y $R_2 = 2\,\text{k}\Omega$, así que está equilibrado con $R_x = 2\,\text{k}\Omega$.
La resistencia medida sube a $R_x = 2.1\,\text{k}\Omega$ (un 5 % más) y el galvanómetro tiene $R_m = 50\,\Omega$.
Se pide la corriente del galvanómetro y cómo depende del desequilibrio.

![Esquema del puente. A la izquierda, la fuente v = 10 V con el + arriba alimenta dos ramas en paralelo: la izquierda, R1 = 1 kΩ arriba y R2 = 2 kΩ abajo, unidos en el punto P; la derecha, R3 = 1 kΩ arriba y Rx = 2.1 kΩ abajo, unidos en el punto Q. El galvanómetro, una resistencia Rm = 50 Ω, une P con Q, y su corriente I va de P hacia Q. v1 es la tensión de R2 y v2 la de Rx, las dos con el + arriba.](img/cap04/esquema-puente-sensibilidad.png)

*Planteo.*
Thevenin desde los terminales del galvanómetro, con el terminal de $v_1$ (unión de $R_1$ y $R_2$) como positivo.

*Ecuaciones.*
Las ecuaciones (4.31), con las salidas de los dos divisores:

$$
V_{\text{Th}} = \frac{R_2}{R_1 + R_2}\, v - \frac{R_x}{R_3 + R_x}\, v,
\qquad
R_{\text{Th}} = R_1 \parallel R_2 + R_3 \parallel R_x,
\qquad
I = \frac{V_{\text{Th}}}{R_{\text{Th}} + R_m}
$$

*Solución.*

$$
v_1 = \frac{2}{3} \cdot 10 = 6.667\,\text{V},
\qquad
v_2 = \frac{2.1}{3.1} \cdot 10 = 6.774\,\text{V},
\qquad
V_{\text{Th}} = -0.1075\,\text{V}
$$

$$
R_{\text{Th}} = 1 \parallel 2 + 1 \parallel 2.1\;\text{k}\Omega = 666.7 + 677.4 = 1344.1\,\Omega,
\qquad
I = \frac{-0.1075}{1344.1 + 50} = -77.13\,\mu\text{A}
$$

El signo indica que la corriente va del lado de $R_x$ al lado de $R_2$: al aumentar $R_x$, sube la tensión de su punto medio.

*Verificación por análisis nodal.*
Con el nodo superior a 10 V, las incógnitas son las tensiones de los dos puntos medios, $v_P$ (entre $R_1$ y $R_2$) y $v_Q$ (entre $R_3$ y $R_x$), unidas por los 50 Ω del galvanómetro.
La solución es $v_P = 6.71809\,\text{V}$ y $v_Q = 6.72194\,\text{V}$, y $(v_P - v_Q)/50\,\Omega = -77.13\,\mu\text{A}$: coincide.
El galvanómetro carga a los dos divisores: las tensiones con él conectado ya no son 6.667 V y 6.774 V, y eso es lo que tiene en cuenta $R_{\text{Th}}$.

*Sensibilidad.*

| $R_x$ | 2000 Ω | 2002 Ω (+0.1 %) | 2020 Ω (+1 %) | 2100 Ω (+5 %) | 2200 Ω (+10 %) |
|:--|:--|:--|:--|:--|:--|
| $I$ | 0 | −1.61 μA | −15.9 μA | −77.1 μA | −148.4 μA |

Para desequilibrios pequeños la corriente es casi proporcional al cambio de $R_x$: unos 1.6 μA por cada 0.1 %.
Un galvanómetro que resuelve 1 μA detecta entonces variaciones de menos de una parte en mil.
Es el principio de los sensores con galgas extensométricas o con termorresistencias: el elemento sensible es $R_x$ y el puente convierte su pequeño cambio de resistencia en una señal que parte de cero.

??? example "Código del ejemplo propio 4.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap04/propio_4_7.cir"
        ```

    === "Python"

        ```python title="propio_4_7.py"
        --8<-- "src/course/apuntes/cap04/propio_4_7.py"
        ```

    === "Octave"

        ```matlab title="propio_4_7.m"
        --8<-- "src/course/apuntes/cap04/propio_4_7.m"
        ```

*Libro: sección 4.10, ecuaciones (4.25)–(4.31), figuras 4.58–4.66, ejemplos 4.16–4.18, pp. 155–160.*

## Resumen

| Tema | Idea o fórmula | Libro |
|:--|:--|:--|
| Linealidad | homogeneidad y aditividad; la salida es combinación lineal de las fuentes independientes | (4.1)–(4.4) |
| Proporcionalidad | suponer la salida, recorrer hacia atrás, escalar por $\text{fuente real}/\text{fuente calculada}$ | 4.2 |
| Superposición | suma de las respuestas a cada fuente independiente sola; tensión → corto, corriente → abierto, dependientes intactas | 4.3 |
| Potencia | no se superpone: $R(i_1 + i_2)^2 \ne R i_1^2 + R i_2^2$ | 4.2, 4.3 |
| Transformación de fuentes | $v_s$ en serie con $R$ $\leftrightarrow$ $i_s = v_s/R$ en paralelo con $R$ | (4.5) |
| Thevenin | $V_{\text{Th}} = v_{oc}$, $R_{\text{Th}} = R_{\text{en}}$ (fuentes independientes apagadas) | (4.6), (4.7) |
| Fuentes dependientes | no se apagan; $R_{\text{Th}} = v_o/i_o$ con fuente de prueba; puede ser negativa | 4.5 |
| Carga sobre el equivalente | $I_L = V_{\text{Th}}/(R_{\text{Th}} + R_L)$, $V_L = R_L V_{\text{Th}}/(R_{\text{Th}} + R_L)$ | (4.8) |
| Norton | $I_N = i_{sc}$, $R_N = R_{\text{Th}}$, $I_N = V_{\text{Th}}/R_{\text{Th}}$ | (4.9)–(4.12c) |
| Derivación | $v = R_{\text{Th}}\, i + V_{\text{Th}}$ por superposición; la carga puede ser no lineal | (4.13)–(4.20) |
| Máxima potencia | $R_L = R_{\text{Th}}$, $p_{\text{máx}} = V_{\text{Th}}^2/(4R_{\text{Th}})$, rendimiento del equivalente 50 % | (4.21)–(4.24) |
| Fuente real | $v_L = R_L v_s/(R_s + R_L)$; $v_s = v_{oc}$; $R_s$ con una segunda medición | (4.25)–(4.28) |
| Puente de Wheatstone | equilibrio: $R_x = R_2 R_3/R_1$; desequilibrio: $I = V_{\text{Th}}/(R_{\text{Th}} + R_m)$ | (4.29)–(4.31) |
| Red de potencia | corriente de cortocircuito de una barra $= I_N$; $S_{cc} = V_{\text{Th}}^2/R_{\text{Th}}$ | 4.6 (apuntes) |

Ideas que conviene retener:

- Todo el capítulo se deduce de una sola propiedad: en un circuito lineal, cada tensión y cada corriente es una combinación lineal de las fuentes independientes.
- Las fuentes dependientes son parte del circuito, no excitaciones: nunca se apagan.
- Un circuito lineal visto desde dos terminales es una recta en el plano $v$-$i$; Thevenin y Norton son dos maneras de escribirla, y $v_{oc}$, $i_{sc}$ y $R_{\text{Th}}$ son sus cortes con los ejes y su pendiente.
- Los equivalentes valen hacia afuera: sirven para la carga, no para la potencia interna del circuito reemplazado.
- En una red de potencia, el equivalente de Thevenin de una barra mide su fortaleza; la superposición da los factores de sensibilidad de las líneas; y la máxima transferencia de potencia es el punto que se evita, porque su rendimiento es del 50 %.

## Para practicar

Problemas del libro (pp. 162–173), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 4.2 Linealidad | [4.1](../respuestas/cap04-teoremas-de-circuitos.md#p4-1), [4.3](../respuestas/cap04-teoremas-de-circuitos.md#p4-3), [4.5](../respuestas/cap04-teoremas-de-circuitos.md#p4-5) | 4.1 a 4.7 |
| 4.3 Superposición | [4.8](../respuestas/cap04-teoremas-de-circuitos.md#p4-8), [4.10](../respuestas/cap04-teoremas-de-circuitos.md#p4-10), [4.13](../respuestas/cap04-teoremas-de-circuitos.md#p4-13), [4.15](../respuestas/cap04-teoremas-de-circuitos.md#p4-15) | 4.8 a 4.19 |
| 4.4 Transformación de fuentes | [4.20](../respuestas/cap04-teoremas-de-circuitos.md#p4-20), [4.23](../respuestas/cap04-teoremas-de-circuitos.md#p4-23), [4.27](../respuestas/cap04-teoremas-de-circuitos.md#p4-27), [4.31](../respuestas/cap04-teoremas-de-circuitos.md#p4-31) | 4.20 a 4.32 |
| 4.5 y 4.6 Thevenin y Norton | [4.33](../respuestas/cap04-teoremas-de-circuitos.md#p4-33), [4.36](../respuestas/cap04-teoremas-de-circuitos.md#p4-36), [4.39](../respuestas/cap04-teoremas-de-circuitos.md#p4-39), [4.44](../respuestas/cap04-teoremas-de-circuitos.md#p4-44), [4.47](../respuestas/cap04-teoremas-de-circuitos.md#p4-47), [4.52](../respuestas/cap04-teoremas-de-circuitos.md#p4-52) | 4.33 a 4.65 |
| 4.8 Máxima transferencia de potencia | [4.66](../respuestas/cap04-teoremas-de-circuitos.md#p4-66), [4.71](../respuestas/cap04-teoremas-de-circuitos.md#p4-71), [4.73](../respuestas/cap04-teoremas-de-circuitos.md#p4-73) | 4.66 a 4.75 |
| 4.9 PSpice | [4.76](../respuestas/cap04-teoremas-de-circuitos.md#p4-76), [4.79](../respuestas/cap04-teoremas-de-circuitos.md#p4-79) | 4.76 a 4.81 |
| 4.10 Aplicaciones | [4.82](../respuestas/cap04-teoremas-de-circuitos.md#p4-82), [4.84](../respuestas/cap04-teoremas-de-circuitos.md#p4-84), [4.86](../respuestas/cap04-teoremas-de-circuitos.md#p4-86), [4.90](../respuestas/cap04-teoremas-de-circuitos.md#p4-90) | 4.82 a 4.92 |
| Problemas de mayor extensión | [4.93](../respuestas/cap04-teoremas-de-circuitos.md#p4-93), [4.94](../respuestas/cap04-teoremas-de-circuitos.md#p4-94) | 4.93 a 4.98 |

El problema 4.15 pide además la potencia de un resistor: es un ejercicio adecuado para comprobar que la potencia no se superpone.
Los problemas 4.82, 4.84 y 4.86 son la versión de laboratorio de la sección 4.10.1: obtener el equivalente de una fuente a partir de mediciones.
Los problemas con asterisco (4.42, 4.55, 4.60, 4.61, 4.62, 4.68, 4.92, 4.95, 4.96 y 4.98) son los de mayor dificultad.
Las preguntas de repaso de la p. 161 sirven como autoevaluación rápida.
