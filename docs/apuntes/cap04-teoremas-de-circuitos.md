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

Si la corriente pasa a $ki$, la tensión pasa a $kiR = kv$ (ecuación 4.2).
Si $i_1$ produce $v_1 = i_1 R$ e $i_2$ produce $v_2 = i_2 R$ (ecuaciones 4.3a y 4.3b), la suma de corrientes produce

$$
v = (i_1 + i_2)R = i_1 R + i_2 R = v_1 + v_2
\tag{4.4}
$$

Las dos propiedades juntas se pueden escribir en una sola: la respuesta a $a\,x_1 + b\,x_2$ es $a\,y_1 + b\,y_2$ para cualquier par de constantes.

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

En el ejemplo 4.1 del libro (p. 129) el circuito tiene una fuente controlada $3v_x$ y se comprueba que, al duplicar la fuente de 12 V a 24 V, la corriente pedida pasa de $12/76$ a $24/76\,\text{A}$; la fuente controlada no rompe la proporcionalidad porque forma parte del circuito, no de la excitación.

![Circuito del ejemplo 4.1: dos mallas con corrientes i1 e i2 en sentido horario. A la izquierda baja un resistor de 6 Ω; arriba, un resistor de 2 Ω con la tensión vx (+ a la izquierda) y uno de 8 Ω; en la rama central, un resistor de 4 Ω en serie con la fuente vs (+ arriba); en la rama derecha la corriente Io baja por un resistor de 4 Ω y por la fuente controlada 3vx, con el + abajo.](img/cap04/fig-4-02.png)

??? example "Código del ejemplo 4.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_1.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_1.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_1.m"
        ```

!!! warning "Errata del libro"
    (4.1.2), p. 129, dice $-4i_1 + 16i_2 - 3v_s - v_s = 0$; debe decir $-3v_x$, el valor de la fuente controlada, porque sólo así, con $v_x = 2i_1$, se llega a la (4.1.3), $-10i_1 + 16i_2 - v_s = 0$.

!!! warning "Errata del libro"
    Ejemplo 4.1, p. 129, dice $I_o = 12/16\,\text{A}$ para $v_s = 12\,\text{V}$; debe decir $12/76\,\text{A} = 0.158\,\text{A}$, porque la línea anterior da $i_2 = v_s/76$.

El resultado del ejemplo 4.1 para 24 V, $24/76\,\text{A}$, está bien.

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
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_2.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_2.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_2.m"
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
En el ejemplo 4.4 del libro (pp. 132–133), con una fuente de 4 A, una de 20 V y una controlada $5i_o$, las dos contribuciones son $52/17\,\text{A}$ y $-60/17\,\text{A}$, y la corriente pedida es $i_o = -8/17 = -0.4706\,\text{A}$.

![Circuito del ejemplo 4.4: a la izquierda, una fuente de corriente de 4 A que inyecta hacia arriba; arriba, un resistor de 2 Ω hasta la rama derecha, que baja por un resistor de 4 Ω; en el centro, una rama con 3 Ω arriba y 5 Ω abajo, por la que baja io; del punto medio de esa rama, un resistor de 1 Ω y la fuente controlada 5io (+ a la izquierda) llegan a la rama derecha; abajo, la fuente de 20 V (+ a la izquierda) entre la rama central y la derecha.](img/cap04/fig-4-09.png)

??? example "Código del ejemplo 4.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_4.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_4.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_4.m"
        ```

En el ejemplo 4.3 (p. 131) cada contribución se obtiene de un divisor: la fuente de 6 V aporta $2\,\text{V}$ y la de 3 A, $8\,\text{V}$, así que $v = 2 + 8 = 10\,\text{V}$.
El 4.5 (pp. 134–135) combina tres fuentes: la de 12 V aporta $2\,\text{A}$, la de 24 V $-1\,\text{A}$ y la de 3 A $1\,\text{A}$, e $i = 2 - 1 + 1 = 2\,\text{A}$.

![Circuito del ejemplo 4.3: una fuente de 6 V (+ arriba) en serie con un resistor de 8 Ω llega a un nodo del que bajan un resistor de 4 Ω, con la tensión v (+ arriba), y una fuente de corriente de 3 A que inyecta hacia arriba.](img/cap04/fig-4-06.png)

??? example "Código del ejemplo 4.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_3.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_3.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_3.m"
        ```

![Circuito del ejemplo 4.5: arriba, una fuente de 24 V (+ a la izquierda) en serie con un resistor de 8 Ω; debajo, dos resistores de 4 Ω unen la rama izquierda con un nodo central y éste con la rama derecha; del nodo central baja un resistor de 3 Ω con la corriente i hacia abajo; a la izquierda, la fuente de 12 V (+ arriba); a la derecha, una fuente de 3 A que inyecta hacia arriba.](img/cap04/fig-4-12.png)

??? example "Código del ejemplo 4.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_5.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_5.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_5.m"
        ```

!!! warning "Errores típicos"
    - Apagar también la fuente dependiente. Su valor depende del estado del circuito, no de una entrada externa: si se la apaga, el resultado es otro circuito.
    - Olvidar que el sentido de referencia es el mismo en todos los circuitos parciales: una contribución que circula al revés entra con signo menos.
    - Sumar potencias. Se suman tensiones o corrientes y la potencia se calcula con el total.

### Ejemplo: dos generadores y la corriente de una línea

Ejemplo original.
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

Como la relación $v$-$i$ de las dos es una recta, coincidir en dos puntos es coincidir en todos: en ambas $v_{ab} = v_s - R\,i_{ab}$.

Reglas de uso:

- la flecha de la fuente de corriente apunta hacia el terminal donde estaba el $+$ de la fuente de tensión;
- el resistor es el **mismo** en los dos circuitos, sólo cambia de serie a paralelo;
- no se puede transformar una fuente de tensión ideal ($R = 0$ daría $i_s$ infinita) ni una de corriente ideal ($R = \infty$ daría $v_s$ infinita);
- vale también para fuentes dependientes (figura 4.16 del libro), siempre que la variable de control no desaparezca en la transformación: si el resistor que se mueve es el que lleva la tensión o la corriente de control, hay que reescribir antes el control en términos de otra variable.

!!! note "Equivalentes hacia afuera, no hacia adentro"
    En vacío la versión serie no disipa nada en $R$, mientras que la versión paralelo disipa $i_s^2 R$.
    Las dos entregan lo mismo a la carga, pero la potencia interna es distinta.
    La transformación sirve para calcular lo que ocurre **fuera** del par de terminales, nunca la potencia del resistor transformado.

### Cómo se usa

La transformación sirve para reducir paso a paso un circuito en escalera, alternando entre las dos formas según convenga:

- resistores en **serie** se suman directamente con la forma de **tensión**;
- resistores en **paralelo** y fuentes de corriente en paralelo se combinan directamente con la forma de **corriente** (las conductancias se suman y las corrientes también).

Una fuente de tensión sin resistor en serie no se puede transformar y queda como está; es el caso de la fuente de 18 V en el ejemplo 4.7 del libro (p. 138), donde la transformación se combina con una fuente controlada $0.25v_x$ y da $v_x = 7.5\,\text{V}$.

![Circuito del ejemplo 4.7: una fuente de 6 V (+ arriba) en serie con un resistor de 2 Ω llega a un nodo del que baja otro resistor de 2 Ω, con la tensión vx (+ arriba); entre ese nodo y el de la fuente de 18 V (+ arriba), a la derecha, están en paralelo una fuente controlada de corriente 0.25vx, que apunta hacia el nodo de vx, y por encima un resistor de 4 Ω.](img/cap04/fig-4-20.png)

??? example "Código del ejemplo 4.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_7.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_7.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_7.m"
        ```

En el ejemplo 4.6 (p. 137) la reducción termina en una fuente de 2 A con $8\,\Omega \parallel 2\,\Omega$, y $v_o = 3.2\,\text{V}$.

![Circuito del ejemplo 4.6: a la izquierda, un resistor de 4 Ω y una fuente de 3 A que apunta hacia abajo, en paralelo; un resistor de 2 Ω los une con un nodo del que baja un resistor de 8 Ω con la tensión vo (+ arriba); un resistor de 3 Ω llega a la fuente de 12 V (+ arriba), a la derecha.](img/cap04/fig-4-17.png)

??? example "Código del ejemplo 4.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_6.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_6.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_6.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 4.7, p. 138, dice «la fuente de tensión de 3 Ω»; debe decir **3 V**, porque es la fuente de 3 V de la figura 4.21b.

!!! warning "Errata del libro"
    P. 138, el recuadro del problema de práctica que sigue al ejemplo 4.7 dice «Problema de práctica 4.4»; debe decir **4.7**, porque así lo numera el pie de la figura 4.22.

### Ejemplo: reducción de una escalera

Ejemplo original.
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

*Solución.*

1. La fuente de 36 V con 6 Ω en serie pasa a $36/6 = 6\,\text{A}$ en paralelo con 6 Ω.
2. Los 6 Ω quedan en paralelo con los 12 Ω: $6 \parallel 12 = 4\,\Omega$, con la fuente de 6 A.
3. Se vuelve a la forma de tensión: $6 \cdot 4 = 24\,\text{V}$ en serie con 4 Ω; sumando el resistor de 2 Ω, $24\,\text{V}$ en serie con 6 Ω.
4. Otra vez a corriente: $24/6 = 4\,\text{A}$ en paralelo con 6 Ω, inyectados en $B$.
5. En $B$ se suman las dos fuentes de corriente, $4 + 3 = 7\,\text{A}$, y los dos resistores en paralelo, $6 \parallel 12 = 4\,\Omega$.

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

**Tercer camino: circuito abierto y cortocircuito.**
Si el circuito tiene al menos una fuente independiente, $R_{\text{Th}} = v_{oc}/i_{sc}$, donde $i_{sc}$ es la corriente por un corto entre $a$ y $b$.
No exige apagar nada; se detalla en la sección 4.6.

!!! note "Resistencia de Thevenin negativa"
    Con fuentes dependientes, $R_{\text{Th}}$ puede resultar negativa: la corriente entra por el terminal $+$ y, sin embargo, el circuito entrega potencia.
    No es una contradicción: la potencia la aporta la fuente dependiente, que en un circuito real es un dispositivo activo (un transistor, un amplificador operacional) con su propia alimentación.
    En el ejemplo 4.10 del libro (pp. 143–144) una fuente controlada $2i_x$ en paralelo con 4 Ω y 2 Ω da $R_{\text{Th}} = -4\,\Omega$; como no hay fuentes independientes, $V_{\text{Th}} = 0$.
    El libro lo comprueba conectando una fuente de 10 V con 9 Ω: tanto el circuito original como el equivalente dan $i = -2\,\text{A}$.

    ![Circuito del ejemplo 4.10, figura 4.35a: una fuente controlada de corriente 2ix, con la flecha hacia abajo, un resistor de 4 Ω y uno de 2 Ω en paralelo entre el conductor de arriba, que llega al terminal a, y el de abajo, que llega a b; ix sube por el resistor de 2 Ω.](img/cap04/fig-4-35.png)

    ??? example "Código del ejemplo 4.10"

        === "SPICE (Interactivo)"

            ```spice
            --8<-- "docs/apuntes/src/cap04/ejemplo_4_10.cir"
            ```

        === "Python"

            ```python title="ejemplo_4_10.py"
            --8<-- "docs/apuntes/src/cap04/ejemplo_4_10.py"
            ```

        === "Octave"

            ```matlab title="ejemplo_4_10.m"
            --8<-- "docs/apuntes/src/cap04/ejemplo_4_10.m"
            ```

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
En el ejemplo 4.8 del libro (pp. 140–141) la red que ve la carga tiene $V_{\text{Th}} = 30\,\text{V}$ y $R_{\text{Th}} = 4\,\Omega$, y las corrientes para 6, 16 y 36 Ω se obtienen de inmediato: 3 A, 1.5 A y 0.75 A.

![Circuito del ejemplo 4.8: una fuente de 32 V (+ arriba) con un resistor de 4 Ω en serie; en derivación, un resistor de 12 Ω y una fuente de corriente de 2 A que inyecta hacia arriba; un resistor de 1 Ω llega al terminal a, y la carga variable RL va de a a b.](img/cap04/fig-4-27.png)

??? example "Código del ejemplo 4.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_8.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_8.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_8.m"
        ```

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
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_9.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_9.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_9.m"
        ```

!!! warning "Errata del libro"
    (4.9.1), p. 142, dice $i_1 = 3i_2$; debe decir $i_1 = -3i_2$, porque se obtiene de $-4i_2 = v_x = i_1 - i_2$.

!!! warning "Errata del libro"
    (4.9.3), p. 142, dice $6(i_3 - i_2) + 2i_3 + 2 = 0$; debe decir $6(i_3 - i_2) + 2i_3 + 1 = 0$, porque la fuente de prueba vale 1 V.

!!! warning "Errata del libro"
    P. 143, dice $v_x = 4(i_1 + i_2)$ para la tensión del resistor de 4 Ω; debe decir $v_x = 4(i_1 - i_2)$, porque con el signo más resultaría $i_2 = 30\,\text{A}$ en lugar de $10/3\,\text{A}$.

Con las dos primeras correcciones, $i_1 = 1/6$, $i_2 = -1/18$ e $i_3 = -1/6\,\text{A}$, el valor que da el libro; con las ecuaciones tal como están impresas resultaría $i_3 = -1\,\text{A}$.
Los resultados finales del ejemplo 4.9, $R_{\text{Th}} = 6\,\Omega$ y $V_{\text{Th}} = 20\,\text{V}$, están bien.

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

En el ejemplo 4.11 del libro (pp. 146–147) se usan los tres caminos sobre el mismo circuito y coinciden: $R_N = 4\,\Omega$, $I_N = 1\,\text{A}$ y $V_{\text{Th}} = 4\,\text{V}$.

![Circuito del ejemplo 4.11: a la izquierda, una fuente de corriente de 2 A que inyecta hacia arriba; arriba, un resistor de 8 Ω hacia el terminal a y abajo otro de 8 Ω hacia b; entre los dos conductores, una rama con un resistor de 4 Ω en serie con una fuente de 12 V (+ arriba) y, más a la derecha, un resistor de 5 Ω.](img/cap04/fig-4-39.png)

??? example "Código del ejemplo 4.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_11.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_11.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_11.m"
        ```

En el 4.12 (p. 148) hay una fuente controlada $2i_x$; con la fuente de prueba, la variable de control se anula ($i_x = 0$) y queda $R_N = 5\,\Omega$, mientras que con los terminales en corto la fuente controlada aporta $2i_x = 5\,\text{A}$ a la corriente de cortocircuito, $I_N = 7\,\text{A}$.

![Circuito del ejemplo 4.12: un resistor de 4 Ω, por el que baja ix, en paralelo con una fuente de 10 V (+ arriba); desde el nodo de arriba, un resistor de 5 Ω llega al terminal a, y por encima la fuente controlada de corriente 2ix lleva corriente del mismo nodo hacia a; b es el conductor de abajo.](img/cap04/fig-4-43.png)

??? example "Código del ejemplo 4.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_12.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_12.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_12.m"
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

### Ejemplo: equivalente de una red vista desde una barra

Ejemplo original.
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

Derivando (4.21) respecto de $R_L$:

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

!!! warning "Errata del libro"
    P. 151, dice (4.42) como número de la condición $0 = R_{\text{Th}} - R_L$; debe decir (4.22), porque está entre la (4.21) y la (4.23).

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
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_13.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_13.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_13.m"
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

El libro lo hace con PSpice y su editor de esquemas (fuentes ISRC y VSRC, barrido de cd y gráfico en Probe).
Con ngspice el mismo experimento para el circuito del ejemplo 4.9 se escribe así (nodos $L$ y $M$ como en la sección 4.5; `E1 M L L 0 2` es la fuente controlada, que impone $v_M - v_L = 2\,v_L$):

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

La fuente `Ip 0 a` inyecta su corriente en el nodo $a$.
El resultado es $v(a) = 20$, $23$ y $26\,\text{V}$ para 0, 0.5 y 1 A: ordenada $20\,\text{V}$, pendiente $6\,\Omega$.
Reemplazando `Ip` por `Vp a 0 DC 0` y barriendo `Vp` de 0 a 1 V, ngspice informa la corriente que entra al terminal $+$ de la fuente de prueba, que es la que sale del circuito: $3.333\,\text{A}$ con 0 V y $3.167\,\text{A}$ con 1 V, es decir, $I_N = 10/3\,\text{A}$ y una pendiente de $-1/6\,\text{S}$.
Es el mismo resultado que el libro obtiene en el ejemplo 4.14 (pp. 153–154; allí, $I_N = 3.335\,\text{A}$ y $G_N = 0.17\,\text{S}$, leídos del gráfico).

??? example "Código del ejemplo 4.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_14.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_14.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_14.m"
        ```

Para la máxima potencia, ngspice puede barrer directamente el valor de un resistor (`.dc RL 500 2000 500`), sin el parámetro global que pide PSpice.
La potencia se obtiene con una fuente de 0 V en serie con la carga, que hace de amperímetro: con `Vm 2 3 DC 0` delante de la carga `RL 3 0`, basta `.print dc v(3)*i(Vm)`.
En el ejemplo 4.15 del libro (pp. 154–155; 1 V con 1 kΩ) da 222 μW con 500 Ω y con 2 kΩ, y 250 μW con 1 kΩ: el máximo y la simetría $R_L \leftrightarrow R_{\text{Th}}^2/R_L$ de la sección 4.8.

![Circuito del ejemplo 4.15: una fuente de 1 V (+ arriba) en serie con un resistor de 1 kΩ y una carga variable RL.](img/cap04/fig-4-55.png)

??? example "Código del ejemplo 4.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_15.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_15.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_15.m"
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
Una fuente de tensión se acerca a la ideal cuando $R_s \ll R_L$, y una de corriente cuando $R_p \gg R_L$.
Las dos condiciones dicen lo mismo de distinta manera: la fuente es casi ideal si su resistencia de Thevenin es despreciable (tensión) o muy grande (corriente) frente a la de la carga.

**Cómo se miden $v_s$ y $R_s$.**
La tensión en vacío da directamente la fuente:

$$
v_s = v_{oc}
\tag{4.27}
$$

Para la resistencia interna, el libro propone ajustar una carga variable hasta que la tensión en los terminales sea la mitad de la de vacío; en ese punto la carga es igual a la resistencia interna:

$$
R_s = R_L \quad \text{(cuando } v_L = v_{oc}/2\text{)}
\tag{4.28}
$$

En el ejemplo 4.16 del libro (p. 157) una fuente da 12.4 V en vacío y 12 V cuando alimenta una carga que consume 2 W; de ahí $R_L = 72\,\Omega$, $i_L = 1/6\,\text{A}$ y $R_s = 0.4/(1/6) = 2.4\,\Omega$, y con 8 Ω la tensión sería $12.4 \cdot 8/10.4 = 9.538\,\text{V}$.

![Figura 4.62 del ejemplo 4.16: a) dentro de un recuadro de trazos, la fuente vs (+ arriba) en serie con Rs; en los terminales, la tensión vL (+ arriba) sobre la carga RL, recorrida por iL; b) el mismo modelo con 12.4 V y 2.4 Ω, que alimenta una carga de 8 Ω con la tensión v.](img/cap04/fig-4-62.png)
Ese ejemplo muestra el método general, que no exige llegar a la mitad: **dos mediciones con cargas conocidas** bastan, porque la característica es una recta.

??? example "Código del ejemplo 4.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_16.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_16.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_16.m"
        ```

!!! warning "La medición a media tensión no siempre es prudente"
    Con una fuente de resistencia interna muy pequeña, cargarla hasta la mitad de su tensión es casi un cortocircuito.
    Una batería de automóvil de 12 V y 0.05 Ω (los valores que da el libro como referencia) entregaría 120 A en ese punto.
    Con baterías, fuentes de laboratorio o la red, se mide con una carga moderada y se calcula $R_s = (v_{oc} - v_L)/i_L$.

!!! warning "Errata del libro"
    Ejemplo 4.16, p. 157, dice «al desconectar la carga, como se muestra en la figura 4.62a), $v_L = 12\,\text{V}$»; debe decir al **conectarla**, porque la figura y los números corresponden a la carga conectada, y desconectada la tensión es la de vacío, 12.4 V.

### 4.10.2 Medición de la resistencia

El puente de Wheatstone mide una resistencia desconocida $R_x$ comparándola con resistencias conocidas, sin depender de la exactitud de un voltímetro.
Son dos divisores de tensión alimentados por la misma fuente $v$, unidos en sus puntos medios por un galvanómetro (un amperímetro muy sensible).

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
Con $R_1 = R_3$, la lectura de $R_2$ en el equilibrio es directamente $R_x$.
En el ejemplo 4.17 del libro (p. 158), sobre la misma figura 4.63, $R_1 = 500\,\Omega$, $R_3 = 200\,\Omega$ y el equilibrio con $R_2 = 125\,\Omega$ dan $R_x = 50\,\Omega$.

??? example "Código del ejemplo 4.17"

    === "Python"

        ```python title="ejemplo_4_17.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_17.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_17.m"
        ```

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
En el ejemplo 4.18 del libro (pp. 159–160; 220 V, ramas de 3 kΩ con 1 kΩ y de 400 Ω con 600 Ω, galvanómetro de 40 Ω) resultan $R_{\text{Th}} = 990\,\Omega$, $V_{\text{Th}} = 55 - 132 = -77\,\text{V}$ e $I = -74.76\,\text{mA}$.

![Circuito del ejemplo 4.18: una fuente de 220 V (+ arriba) alimenta dos ramas; la izquierda tiene 3 kΩ arriba y 1 kΩ abajo, unidos en el punto a; la derecha, 400 Ω arriba y 600 Ω abajo, unidos en el punto b; entre a y b, un resistor de 40 Ω en serie con el galvanómetro G.](img/cap04/fig-4-64.png)

??? example "Código del ejemplo 4.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_18.cir"
        ```

    === "Python"

        ```python title="ejemplo_4_18.py"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_18.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_4_18.m"
        --8<-- "docs/apuntes/src/cap04/ejemplo_4_18.m"
        ```

### Ejemplo: sensibilidad de un puente casi equilibrado

Ejemplo original.
Un puente se alimenta con $v = 10\,\text{V}$ y tiene $R_1 = R_3 = 1\,\text{k}\Omega$ y $R_2 = 2\,\text{k}\Omega$, así que está equilibrado con $R_x = 2\,\text{k}\Omega$.
La resistencia medida sube a $R_x = 2.1\,\text{k}\Omega$ (un 5 % más) y el galvanómetro tiene $R_m = 50\,\Omega$.
Se pide la corriente del galvanómetro y cómo depende del desequilibrio.

![Esquema del puente. A la izquierda, la fuente v = 10 V con el + arriba alimenta dos ramas en paralelo: la izquierda, R1 = 1 kΩ arriba y R2 = 2 kΩ abajo, unidos en el punto P; la derecha, R3 = 1 kΩ arriba y Rx = 2.1 kΩ abajo, unidos en el punto Q. El galvanómetro, una resistencia Rm = 50 Ω, une P con Q, y su corriente I va de P hacia Q. v1 es la tensión de R2 y v2 la de Rx, las dos con el + arriba.](img/cap04/esquema-puente-sensibilidad.png)

*Planteo.*
Thevenin desde los terminales del galvanómetro, con el terminal de $v_1$ (unión de $R_1$ y $R_2$) como positivo.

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
