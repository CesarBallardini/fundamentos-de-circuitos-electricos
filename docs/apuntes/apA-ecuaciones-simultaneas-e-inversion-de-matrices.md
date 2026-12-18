# Apéndice A: Ecuaciones simultáneas e inversión de matrices

El análisis nodal y el de lazo del [capítulo 3](cap03-metodos-de-analisis.md) conducen siempre a un sistema de ecuaciones lineales con tantas incógnitas como nodos o lazos.
Este apéndice del libro reúne las dos herramientas que usa para resolverlo a mano, la **regla de Cramer** (cocientes de determinantes) y la **inversión de matrices** (adjunta dividida por el determinante), con cuatro ejemplos de 2 × 2 y 3 × 3.
Son nueve páginas, foliadas A y A-1 a A-8 (pp. 902–910 en la numeración continua del libro).

Para el análisis de redes de potencia, esta álgebra es la base de cada cálculo.
Las ecuaciones nodales de una red son $\mathbf{Y}_{\text{bus}}\mathbf{V} = \mathbf{I}$ (capítulo 10), y una red real tiene miles de barras.
En ese caso ni Cramer ni la inversa son aplicables: se usa la **eliminación gaussiana** organizada como **factorización LU** de una matriz dispersa, que el libro sólo nombra.
Estos apuntes explican los dos métodos del libro, muestran por qué no escalan, y agregan dos complementos que el curso de optimización de topología necesita: la factorización LU con su costo, y la **actualización de rango uno** (fórmula de Sherman–Morrison) que permite evaluar la apertura de una línea sin factorizar de nuevo.

## Objetivos

Al terminar el apéndice se puede:

- escribir un sistema lineal en la forma $\mathbf{A}\mathbf{X} = \mathbf{B}$ y reconocer cuándo tiene solución única;
- calcular determinantes de 2 × 2 y 3 × 3 por desarrollo en cofactores o por productos diagonales, y aplicar la regla de Cramer;
- calcular la inversa de una matriz de 2 × 2 o 3 × 3 con la adjunta y usarla para resolver el sistema;
- resolver el mismo sistema por eliminación gaussiana y leer el resultado como una factorización $\mathbf{A} = \mathbf{L}\mathbf{U}$ (complemento, fuera del libro);
- estimar cuántas operaciones requiere cada método según el número de incógnitas, y explicar por qué una red de miles de barras se resuelve con LU dispersa y no con la inversa (complemento);
- calcular el efecto de abrir una línea con una actualización de rango uno, a partir de la factorización de la red completa (complemento).

## El problema: un sistema lineal en forma matricial

Un conjunto de $n$ ecuaciones lineales con $n$ incógnitas $x_1, \dots, x_n$,

$$
\begin{aligned}
a_{11}x_1 + a_{12}x_2 + \dots + a_{1n}x_n &= b_1 \\
a_{21}x_1 + a_{22}x_2 + \dots + a_{2n}x_n &= b_2 \\
&\;\;\vdots \\
a_{n1}x_1 + a_{n2}x_2 + \dots + a_{nn}x_n &= b_n
\end{aligned}
\tag{A.1}
$$

se escribe en forma compacta como

$$
\mathbf{A}\mathbf{X} = \mathbf{B}
\tag{A.3}
$$

con $\mathbf{A}$ la matriz cuadrada $n \times n$ de los coeficientes $a_{ij}$ (el primer índice es el renglón, también llamado fila; el segundo, la columna), $\mathbf{X}$ la matriz columna de las incógnitas y $\mathbf{B}$ la de los términos independientes (ecuaciones (A.2) y (A.4) del libro).

La forma compacta no agrega información: es otra escritura de (A.1).
El producto $\mathbf{A}\mathbf{X}$ es una matriz columna cuyo elemento $i$ se obtiene multiplicando el renglón $i$ de $\mathbf{A}$ por la columna $\mathbf{X}$, término a término, y sumando: $a_{i1}x_1 + a_{i2}x_2 + \dots + a_{in}x_n$.
Igualar ese elemento a $b_i$ es la ecuación $i$ de (A.1).
Por eso cada renglón de $\mathbf{A}$ pertenece a una ecuación y cada columna a una incógnita, y el orden importa: si se escriben las ecuaciones en otro orden cambian de lugar los renglones de $\mathbf{A}$ y de $\mathbf{B}$, y si se numeran las incógnitas de otro modo cambian de lugar las columnas de $\mathbf{A}$ y los renglones de $\mathbf{X}$.
Antes de formar la matriz, cada ecuación se ordena con las incógnitas a la izquierda, en el mismo orden, y el término independiente a la derecha; una incógnita que no aparece en una ecuación lleva coeficiente cero.

En un circuito, cada renglón es una ecuación de nodo o de lazo, $\mathbf{A}$ es la matriz de conductancias $\mathbf{G}$ o de resistencias $\mathbf{R}$ formada por inspección, $\mathbf{X}$ son las tensiones de nodo o las corrientes de lazo, y $\mathbf{B}$ son las fuentes.

El libro enumera cinco caminos para resolverlo: sustitución, eliminación gaussiana, regla de Cramer, inversión de matrices y análisis numérico; desarrolla sólo el tercero y el cuarto.

!!! warning "Errata del libro"
    (A.2), p. A, dice que el vector de la derecha empieza $b_2, b_2$; debe decir $b_1, b_2$, porque el primer renglón de (A.1) tiene término independiente $b_1$.

*Libro: apéndice A, introducción, ecuaciones (A.1)–(A.4), p. A.*

## A.1 Regla de Cramer

### La regla

Si el determinante $\Delta = \det\mathbf{A}$ no es nulo, cada incógnita es un cociente de determinantes:

$$
x_k = \frac{\Delta_k}{\Delta}, \qquad k = 1, 2, \dots, n
\tag{A.12}
$$

donde $\Delta_k$ se calcula sobre una copia de $\mathbf{A}$ en la que la columna $k$ se reemplazó por $\mathbf{B}$ (ecuaciones (A.5) y (A.6) del libro).

La condición $\Delta \neq 0$ es la de solución única.
Si $\Delta = 0$, alguna ecuación es combinación de las otras y el sistema tiene infinitas soluciones o ninguna.
En un circuito eso tiene un significado físico: se escribió la LCK también en el nodo de referencia (la suma de todas las ecuaciones de nodo da $0 = 0$), o una parte del circuito no tiene ningún camino hacia la referencia y su tensión queda indefinida.

El segundo caso se observa con dos nodos unidos por una conductancia de 2 S y sin ninguna rama hacia la referencia (datos supuestos).
Si una fuente inyecta $I$ en el nodo 1 y la retira del nodo 2, las ecuaciones de nodo son $2v_1 - 2v_2 = I$ y $-2v_1 + 2v_2 = -I$: la segunda es la primera cambiada de signo, y $\Delta = 2 \cdot 2 - (-2)(-2) = 0$.
El circuito fija la diferencia $v_1 - v_2 = I/2$, pero no cada tensión: cualquier valor sumado a las dos también cumple las ecuaciones.
Con una rama de 1 S del nodo 2 a la referencia, el elemento $a_{22}$ pasa a ser $2 + 1 = 3$ S y $\Delta = 2 \cdot 3 - (-2)(-2) = 2\ \text{S}^2$: la solución vuelve a ser única.
Con el mismo lado derecho, $\Delta_1 = 3I - (-2)(-I) = I$ y $\Delta_2 = 2(-I) - I(-2) = 0$ (en S·A), de modo que $v_1 = I/2$ y $v_2 = 0$.
Por la rama nueva no circula corriente, pero es la que fija la tensión del nodo 2.

### Origen de la regla

El libro enuncia la regla sin deducirla.
Para dos ecuaciones se obtiene por eliminación:

$$
\begin{aligned}
a_{11}x_1 + a_{12}x_2 &= b_1 \\
a_{21}x_1 + a_{22}x_2 &= b_2
\end{aligned}
$$

Se multiplica la primera por $a_{22}$ y la segunda por $a_{12}$, y se restan; los términos en $x_2$ se cancelan:

$$
(a_{11}a_{22} - a_{12}a_{21})\,x_1 = b_1a_{22} - a_{12}b_2
$$

El paréntesis de la izquierda es $\Delta$ y el lado derecho es el mismo determinante con $b_1$ y $b_2$ en lugar de $a_{11}$ y $a_{21}$, es decir, $\Delta_1$.
Del mismo modo, multiplicando la segunda por $a_{11}$ y la primera por $a_{21}$ y restando, $\Delta\,x_2 = a_{11}b_2 - b_1a_{21} = \Delta_2$.
Si $\Delta \neq 0$ se puede dividir, y resulta (A.12) con $n = 2$.

Para $n$ ecuaciones el argumento es el mismo, con los cofactores $c_{ik}$ de la subsección siguiente como multiplicadores.
Se multiplica la ecuación $i$ por $c_{ik}$, el cofactor del renglón $i$ y la columna $k$, y se suman las $n$ ecuaciones:

$$
\sum_{j=1}^{n}\left(\sum_{i=1}^{n} a_{ij}c_{ik}\right)x_j = \sum_{i=1}^{n} b_i c_{ik}
$$

El paréntesis vale $\Delta$ cuando $j = k$, porque es el desarrollo de $\Delta$ por la columna $k$, y vale cero cuando $j \neq k$, porque es el desarrollo de un determinante con dos columnas iguales.
A la izquierda queda sólo $\Delta\,x_k$.
El lado derecho es el desarrollo por la columna $k$ de la matriz que tiene a $\mathbf{B}$ en esa columna: es $\Delta_k$.
La regla es, entonces, una eliminación en la que todas las incógnitas menos una se cancelan en un solo paso.

### Determinantes por cofactores

El determinante se calcula desarrollando por un renglón o una columna.
Por el primer renglón,

$$
\Delta = a_{11}M_{11} - a_{12}M_{12} + a_{13}M_{13} - \dots + (-1)^{1+n}a_{1n}M_{1n}
\tag{A.7}
$$

y por la primera columna,

$$
\Delta = a_{11}M_{11} - a_{21}M_{21} + a_{31}M_{31} - \dots + (-1)^{n+1}a_{n1}M_{n1}
\tag{A.8}
$$

donde el **menor** $M_{ij}$ es el determinante de $(n-1) \times (n-1)$ que queda al tachar el renglón $i$ y la columna $j$.
Los signos se alternan en damero, $(-1)^{i+j}$; el menor con su signo es el **cofactor** $c_{ij} = (-1)^{i+j}M_{ij}$, que reaparece en la sección A.2.
Para 3 × 3 el damero de signos es

$$
\begin{bmatrix} + & - & + \\ - & + & - \\ + & - & + \end{bmatrix}
$$

con $+$ en toda la diagonal, porque allí $i + j$ es par.
El desarrollo vale para cualquier renglón y cualquier columna, no sólo para los primeros: cada elemento de la línea elegida se multiplica por su cofactor y se suman los productos (ecuación (A.20), en la sección A.2).
Conviene desarrollar por el renglón o la columna con más ceros: cada cero evita el cálculo de un determinante.
La definición es recursiva: un determinante de $n \times n$ se reduce a $n$ determinantes de $(n-1) \times (n-1)$, cada uno de ellos a $n - 1$ de un orden menos, y así hasta llegar a los de 2 × 2, que se calculan directamente.

Dos propiedades se usan más adelante.
Un determinante con dos renglones (o dos columnas) iguales vale cero.
Y sumar a un renglón un múltiplo de otro no cambia el determinante, que es la razón por la que la eliminación gaussiana lo conserva (complemento sobre la factorización LU).

!!! warning "Errata del libro"
    (A.7), p. A-1, dice que el último término es $(-1)^{1+n}a_{\text{ln}}M_{\text{ln}}$, con la letra «l»; debe decir $(-1)^{1+n}a_{1n}M_{1n}$, porque el desarrollo recorre el primer renglón.

!!! warning "Errata del libro"
    (A.8), p. A-1, dice que el último término es $(-1)^{n+1}a_{\text{ln}}M_{\text{ln}}$; debe decir $(-1)^{n+1}a_{n1}M_{n1}$, porque el desarrollo por la primera columna termina en el renglón $n$ de esa columna.

### Los casos de 2 × 2 y 3 × 3

Para 2 × 2 el desarrollo da directamente

$$
\begin{vmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{vmatrix} = a_{11}a_{22} - a_{12}a_{21}
\tag{A.9}
$$

porque los menores de $a_{11}$ y $a_{12}$ son los números $a_{22}$ y $a_{21}$: el producto de la diagonal principal menos el de la otra diagonal.

Para 3 × 3 el libro desarrolla por la primera columna.
Cada elemento de esa columna se multiplica por el determinante de 2 × 2 que queda al tachar su renglón y la primera columna, con los signos $+$, $-$, $+$ del damero:

$$
\Delta =
a_{11}\begin{vmatrix} a_{22} & a_{23} \\ a_{32} & a_{33} \end{vmatrix}
- a_{21}\begin{vmatrix} a_{12} & a_{13} \\ a_{32} & a_{33} \end{vmatrix}
+ a_{31}\begin{vmatrix} a_{12} & a_{13} \\ a_{22} & a_{23} \end{vmatrix}
$$

y con (A.9) en cada menor (ecuación (A.10)),

$$
\Delta = a_{11}(a_{22}a_{33} - a_{32}a_{23}) - a_{21}(a_{12}a_{33} - a_{32}a_{13}) + a_{31}(a_{12}a_{23} - a_{22}a_{13})
$$

Si se expanden los paréntesis quedan seis productos de tres factores, uno de cada renglón y de cada columna:

$$
\Delta = a_{11}a_{22}a_{33} + a_{21}a_{32}a_{13} + a_{31}a_{12}a_{23} - a_{13}a_{22}a_{31} - a_{23}a_{32}a_{11} - a_{33}a_{12}a_{21}
\tag{A.11}
$$

El libro los obtiene con una regla gráfica (más conocida como regla de Sarrus): se copian los dos primeros renglones debajo de la matriz y se multiplican las tres diagonales que bajan hacia la derecha (con signo $+$) y las tres que bajan hacia la izquierda (con signo $-$).
Sólo vale para 3 × 3; para 4 × 4 hay 24 productos, no 8.

Con los cinco renglones escritos, las tres diagonales positivas empiezan en $a_{11}$, $a_{21}$ y $a_{31}$ y bajan hacia la derecha: $a_{11}a_{22}a_{33}$, $a_{21}a_{32}a_{13}$ y $a_{31}a_{12}a_{23}$.
Las tres negativas empiezan en $a_{13}$, $a_{23}$ y $a_{33}$ y bajan hacia la izquierda: $a_{13}a_{22}a_{31}$, $a_{23}a_{32}a_{11}$ y $a_{33}a_{12}a_{21}$.
Son los seis productos de (A.11), en ese orden.
El error más frecuente al aplicarla es de signo: el signo de la regla ($+$ o $-$ según la diagonal) se aplica después de multiplicar los tres factores con sus propios signos.

### Ejemplo A.1 del libro: Cramer con dos incógnitas

Se resuelve el sistema $4x_1 - 3x_2 = 17$, $-3x_1 + 5x_2 = -21$ con la regla de Cramer (pp. A-2–A-3).
Es el caso más pequeño de la regla y no tiene un circuito asociado.

*Planteo.*
Las dos ecuaciones ya están ordenadas, con $x_1$ y $x_2$ a la izquierda y el término independiente a la derecha.
Hay dos incógnitas, de modo que se necesitan tres determinantes de 2 × 2: $\Delta$, $\Delta_1$ y $\Delta_2$, cada uno con (A.9).

*Ecuaciones.*
En forma matricial,

$$
\begin{bmatrix} 4 & -3 \\ -3 & 5 \end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
=
\begin{bmatrix} 17 \\ -21 \end{bmatrix}
$$

El primer renglón de la matriz son los coeficientes de la primera ecuación, y la primera columna, los de $x_1$.
Para $\Delta_1$ se reemplaza la primera columna por $\mathbf{B}$, y para $\Delta_2$, la segunda:

$$
\Delta = \begin{vmatrix} 4 & -3 \\ -3 & 5 \end{vmatrix},
\qquad
\Delta_1 = \begin{vmatrix} 17 & -3 \\ -21 & 5 \end{vmatrix},
\qquad
\Delta_2 = \begin{vmatrix} 4 & 17 \\ -3 & -21 \end{vmatrix}
$$

*Solución.*
Cada determinante es el producto de la diagonal principal menos el de la otra diagonal:

$$
\begin{aligned}
\Delta &= 4 \cdot 5 - (-3)(-3) = 20 - 9 = 11 \\
\Delta_1 &= 17 \cdot 5 - (-3)(-21) = 85 - 63 = 22 \\
\Delta_2 &= 4(-21) - 17(-3) = -84 + 51 = -33
\end{aligned}
$$

Como $\Delta \neq 0$, la solución es única:

$$
x_1 = \frac{\Delta_1}{\Delta} = \frac{22}{11} = 2,
\qquad
x_2 = \frac{\Delta_2}{\Delta} = \frac{-33}{11} = -3
$$

En los tres determinantes el segundo producto tiene dos factores negativos y resulta positivo antes de restarlo; omitir uno de esos signos es el error habitual.

*Comprobación.*
Por eliminación, sin determinantes: tres veces la primera ecuación es $12x_1 - 9x_2 = 51$ y cuatro veces la segunda es $-12x_1 + 20x_2 = -84$.
Al sumarlas se cancela $x_1$ y queda $11x_2 = -33$, es decir $x_2 = -3$; de la primera ecuación, $x_1 = (17 + 3x_2)/4 = (17 - 9)/4 = 2$.
El coeficiente 11 que queda delante de $x_2$ es $\Delta$ y el término $-33$ es $\Delta_2$, como en la deducción de la regla.
Además, la solución cumple las dos ecuaciones: $4(2) - 3(-3) = 17$ y $-3(2) + 5(-3) = -21$.

El problema de práctica A.1 (p. A-3) repite el procedimiento con otro sistema de 2 × 2.

??? example "Código del ejemplo A.1"

    === "Python"

        ```python title="ejemplo_A_1.py"
        --8<-- "src/course/apuntes/apA/ejemplo_A_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_A_1.m"
        --8<-- "src/course/apuntes/apA/ejemplo_A_1.m"
        ```

El libro justifica el apéndice con una frase que vale también para estos apuntes: «En cualquier caso, es importante conocer las bases matemáticas de aquellas calculadoras y paquetes de software» (p. A-2).

### Cuánto cuesta Cramer

El desarrollo por cofactores de un determinante de $n \times n$ tiene $n!$ productos de $n$ factores.
Con 3 incógnitas son 6 productos; con 10, unos 3.6 millones; con 20, más de $2 \times 10^{18}$.
Cramer necesita además $n + 1$ determinantes.
Por eso la regla es adecuada para 2 o 3 incógnitas a mano, y para despejar una fórmula cerrada (una función de transferencia, una impedancia de entrada), pero ningún programa la usa para resolver un sistema numérico.
Aun calculando cada determinante de la forma eficiente (por eliminación, sección siguiente), Cramer requiere $n + 1$ veces el trabajo de resolver el sistema una vez.

### Ejemplo A.2 del libro: tres ecuaciones con un solo término independiente

Se resuelve el sistema (pp. A-3–A-4)

$$
\begin{bmatrix} 25 & -5 & -20 \\ -5 & 10 & -4 \\ -5 & -4 & 9 \end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}
=
\begin{bmatrix} 50 \\ 0 \\ 0 \end{bmatrix}
$$

*Planteo.*
El libro calcula los cuatro determinantes con la regla de las diagonales.
Aquí se aprovecha que $\mathbf{B}$ tiene un solo elemento no nulo: al desarrollar $\Delta_k$ por su columna $k$ (la que contiene a $\mathbf{B}$) queda un único término, $\Delta_k = 50\,c_{1k}$, con $c_{1k}$ el cofactor del renglón 1 y la columna $k$ de $\mathbf{A}$.

*Ecuaciones.*
Las cuatro matrices cuyos determinantes se necesitan son $\mathbf{A}$ y sus tres copias con $\mathbf{B}$ en la columna 1, 2 o 3:

$$
\Delta_1 = \begin{vmatrix} 50 & -5 & -20 \\ 0 & 10 & -4 \\ 0 & -4 & 9 \end{vmatrix},
\qquad
\Delta_2 = \begin{vmatrix} 25 & 50 & -20 \\ -5 & 0 & -4 \\ -5 & 0 & 9 \end{vmatrix},
\qquad
\Delta_3 = \begin{vmatrix} 25 & -5 & 50 \\ -5 & 10 & 0 \\ -5 & -4 & 0 \end{vmatrix}
$$

En cada una, la columna de $\mathbf{B}$ tiene dos ceros.
Al desarrollar por esa columna sólo queda el término del 50, que está en el renglón 1 y la columna $k$: su menor se obtiene tachando ese renglón y esa columna, y lo que queda son elementos de $\mathbf{A}$.
Por eso $\Delta_k = 50\,c_{1k}$.

*Solución.*
El determinante, por los seis productos de (A.11), con las tres diagonales positivas primero:

$$
\begin{aligned}
\Delta &= 25(10)(9) + (-5)(-4)(-20) + (-5)(-5)(-4) \\
&\quad - (-20)(10)(-5) - (-4)(-4)(25) - 9(-5)(-5)
\end{aligned}
$$

$$
\Delta = 2250 - 400 - 100 - 1000 - 400 - 225 = 125
$$

Los cofactores del primer renglón, cada uno con (A.9) y el signo del damero ($c_{11} = 90 - 16$, $c_{12} = -(-45 - 20)$, $c_{13} = 20 + 50$):

$$
c_{11} = \begin{vmatrix} 10 & -4 \\ -4 & 9 \end{vmatrix} = 74,
\qquad
c_{12} = -\begin{vmatrix} -5 & -4 \\ -5 & 9 \end{vmatrix} = 65,
\qquad
c_{13} = \begin{vmatrix} -5 & 10 \\ -5 & -4 \end{vmatrix} = 70
$$

De ahí $\Delta_1 = 50 \cdot 74 = 3700$, $\Delta_2 = 50 \cdot 65 = 3250$, $\Delta_3 = 50 \cdot 70 = 3500$.
La regla de las diagonales, que es el camino del libro, da los mismos valores con seis productos cada uno, de los que cuatro son nulos por los ceros de $\mathbf{B}$:

$$
\begin{aligned}
\Delta_1 &= 50(10)(9) - (-4)(-4)(50) = 4500 - 800 = 3700 \\
\Delta_2 &= (-5)(50)(-4) - 9(50)(-5) = 1000 + 2250 = 3250 \\
\Delta_3 &= (-5)(-4)(50) - 50(10)(-5) = 1000 + 2500 = 3500
\end{aligned}
$$

Entonces

$$
x_1 = \frac{3700}{125} = 29.6,
\qquad
x_2 = \frac{3250}{125} = 26,
\qquad
x_3 = \frac{3500}{125} = 28
$$

Como control, el mismo desarrollo por el primer renglón da el determinante sin la regla de las diagonales: $25 \cdot 74 + (-5) \cdot 65 + (-20) \cdot 70 = 1850 - 325 - 1400 = 125$.

*Verificación.*
Reemplazando en las ecuaciones: $25(29.6) - 5(26) - 20(28) = 740 - 130 - 560 = 50$; $-5(29.6) + 10(26) - 4(28) = -148 + 260 - 112 = 0$; $-5(29.6) - 4(26) + 9(28) = -148 - 104 + 252 = 0$.

Una segunda comprobación, sin determinantes, es la eliminación gaussiana que desarrolla el complemento sobre la factorización LU.
Sumando al renglón 2 y al renglón 3 el renglón 1 multiplicado por $5/25 = 0.2$, y después al nuevo renglón 3 el nuevo renglón 2 multiplicado por $5/9$, la matriz ampliada $[\mathbf{A} \mid \mathbf{B}]$ queda triangular:

$$
\left[\begin{array}{ccc|c} 25 & -5 & -20 & 50 \\ -5 & 10 & -4 & 0 \\ -5 & -4 & 9 & 0 \end{array}\right]
\;\to\;
\left[\begin{array}{ccc|c} 25 & -5 & -20 & 50 \\ 0 & 9 & -8 & 10 \\ 0 & -5 & 5 & 10 \end{array}\right]
\;\to\;
\left[\begin{array}{ccc|c} 25 & -5 & -20 & 50 \\ 0 & 9 & -8 & 10 \\ 0 & 0 & 5/9 & 140/9 \end{array}\right]
$$

De abajo hacia arriba: $x_3 = (140/9)/(5/9) = 28$, $x_2 = (10 + 8 \cdot 28)/9 = 26$ y $x_1 = (50 + 5 \cdot 26 + 20 \cdot 28)/25 = 29.6$.
El producto de la diagonal, $25 \cdot 9 \cdot (5/9) = 125$, es $\Delta$.

*Interpretación.*
Con un solo término independiente no nulo, la solución es ese término multiplicado por una columna de $\mathbf{A}^{-1}$ (aquí, $50/\Delta$ por los cofactores del primer renglón).
En una red es la situación de inyectar corriente en una sola barra: las tensiones que aparecen son una columna de la matriz de impedancias de barra, como en el cálculo del equivalente de Thevenin de una barra del [capítulo 10](cap10-analisis-senoidal-en-estado-estable.md).

??? example "Código del ejemplo A.2"

    === "Python"

        ```python title="ejemplo_A_2.py"
        --8<-- "src/course/apuntes/apA/ejemplo_A_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_A_2.m"
        --8<-- "src/course/apuntes/apA/ejemplo_A_2.m"
        ```

!!! warning "Errata del libro"
    ejemplo A.2, p. A-4, dice $x_3 = \Delta_2/\Delta$; debe decir $x_3 = \Delta_3/\Delta$, porque la tercera incógnita usa la matriz con $\mathbf{B}$ en la tercera columna.

El valor numérico que da el libro, $3500/125 = 28$, es el correcto: sólo el subíndice es incorrecto.

!!! warning "Errata del libro"
    problema de práctica A.2, p. A-4, dice que la respuesta es $x_1 = x_3 = 3$, $x_2 = 2$; debe decir $x_1 = -7/11$, $x_2 = -2/3$, $x_3 = -37/33$, porque la respuesta impresa no cumple la tercera ecuación: $-2(3) + 3(2) - 6(3) = -18 \neq 6$.

Con los datos impresos, $\Delta = -99$, $\Delta_1 = 63$, $\Delta_2 = 66$ y $\Delta_3 = 111$.
La respuesta del libro sí resulta si la tercera ecuación es $-2x_1 - 3x_2 + 6x_3 = 6$ ($\Delta = 39$).
Es la única ecuación que se obtiene cambiando sólo signos de la impresa, y además hace simétrica la matriz, como las de nodo y de lazo formadas por inspección.
No es la única corrección posible: cambiar sólo el coeficiente de $x_3$ por $2$, o sólo el término independiente por $-18$, también da $(3, 2, 3)$.
Por eso esa lectura es probable, pero el libro no permite confirmarla.

*Libro: sección A.1, ecuaciones (A.5)–(A.12), ejemplos A.1–A.2, problemas de práctica A.1–A.2, pp. A–A-4.*

## A.2 Inversión de matrices

### La idea

Si $\mathbf{A}$ tiene inversa, multiplicar los dos lados de $\mathbf{A}\mathbf{X} = \mathbf{B}$ por $\mathbf{A}^{-1}$ por la izquierda deja la incógnita sola:

$$
\mathbf{X} = \mathbf{A}^{-1}\mathbf{B}
\tag{A.13}
$$

con la inversa definida por $\mathbf{A}^{-1}\mathbf{A} = \mathbf{A}\mathbf{A}^{-1} = \mathbf{I}$, la matriz identidad (A.14).
Paso a paso: $\mathbf{A}^{-1}(\mathbf{A}\mathbf{X}) = \mathbf{A}^{-1}\mathbf{B}$; el producto de matrices es asociativo, así que la izquierda es $(\mathbf{A}^{-1}\mathbf{A})\mathbf{X} = \mathbf{I}\mathbf{X} = \mathbf{X}$.
La identidad $\mathbf{I}$ tiene unos en la diagonal y ceros en el resto, y cumple en el producto de matrices el papel del 1 en el de números.
El producto de matrices no es conmutativo, y por eso el lado importa: $\mathbf{B}\mathbf{A}^{-1}$ ni siquiera está definido, porque $\mathbf{B}$ es una columna de $n \times 1$ y $\mathbf{A}^{-1}$ es de $n \times n$.
La inversa existe sólo si $\lvert\mathbf{A}\rvert \neq 0$, la misma condición de solución única de la regla de Cramer; una matriz con determinante nulo se llama singular.
La ventaja frente a Cramer aparece cuando hay que resolver con la misma $\mathbf{A}$ y muchos $\mathbf{B}$ distintos: la inversa se calcula una vez y cada solución es un producto matriz por vector.
Además, la inversa tiene significado propio: en una red, $\mathbf{Z}_{\text{bus}} = \mathbf{Y}_{\text{bus}}^{-1}$ es la matriz de impedancias de barra, y su elemento $Z_{kj}$ es la tensión que aparece en la barra $k$ por cada amperio inyectado en la barra $j$.

### La fórmula de la adjunta

El libro da la inversa en términos de cofactores:

$$
\mathbf{A}^{-1} = \frac{\operatorname{adj}\mathbf{A}}{\det\mathbf{A}} = \frac{\mathbf{C}^{T}}{\lvert\mathbf{A}\rvert}
\tag{A.21}
$$

donde $\mathbf{C} = \operatorname{cof}(\mathbf{A})$ es la matriz de los cofactores $c_{ij} = (-1)^{i+j}M_{ij}$ (A.17) y la **adjunta** es su transpuesta, $\operatorname{adj}\mathbf{A} = \mathbf{C}^{T}$ (A.19).
Se debe tener en cuenta la transpuesta: el cofactor del renglón $i$ y la columna $j$ va al lugar $(j, i)$ de la inversa.
El determinante se obtiene de los mismos cofactores, desarrollando por cualquier renglón $i$:

$$
\lvert\mathbf{A}\rvert = \sum_{j=1}^{n} a_{ij}c_{ij}
\tag{A.20}
$$

La justificación es la siguiente: el producto de un renglón de $\mathbf{A}$ por los cofactores de ese mismo renglón es el determinante, y por los cofactores de otro renglón es cero (es el determinante de una matriz con dos renglones iguales); así, $\mathbf{A}\,\mathbf{C}^{T} = \lvert\mathbf{A}\rvert\,\mathbf{I}$.
En detalle, el elemento $(i, k)$ del producto $\mathbf{A}\,\mathbf{C}^{T}$ es el renglón $i$ de $\mathbf{A}$ por la columna $k$ de $\mathbf{C}^{T}$, que es el renglón $k$ de $\mathbf{C}$:

$$
\left(\mathbf{A}\,\mathbf{C}^{T}\right)_{ik} = \sum_{j=1}^{n} a_{ij}c_{kj} =
\begin{cases}
\lvert\mathbf{A}\rvert, & i = k \\
0, & i \neq k
\end{cases}
$$

Con $i = k$ es (A.20).
Con $i \neq k$ es el desarrollo, por el renglón $k$, de la matriz que resulta de copiar el renglón $i$ sobre el renglón $k$: los cofactores del renglón $k$ no dependen de lo que haya en ese renglón, y la matriz tiene dos renglones iguales.
Al dividir por $\lvert\mathbf{A}\rvert$ queda $\mathbf{A}\,(\mathbf{C}^{T}/\lvert\mathbf{A}\rvert) = \mathbf{I}$, que es la definición (A.14) de la inversa.
En el ejemplo A.4, más abajo, el renglón 1 de $\mathbf{A}$ por los cofactores del renglón 2 da $1(2) + 1(-5) + 1(3) = 0$.

La fórmula de la adjunta y la regla de Cramer son el mismo cálculo escrito de dos formas.
El renglón $k$ de $\mathbf{C}^{T}$ es la columna $k$ de $\mathbf{C}$, así que el elemento $k$ de $\mathbf{X} = \mathbf{C}^{T}\mathbf{B}/\lvert\mathbf{A}\rvert$ es

$$
x_k = \frac{1}{\lvert\mathbf{A}\rvert}\sum_{i=1}^{n} c_{ik}b_i = \frac{\Delta_k}{\Delta}
$$

porque la suma es el desarrollo de $\Delta_k$ por su columna $k$, la que contiene a $\mathbf{B}$.
La diferencia está en lo que se guarda: Cramer calcula sólo la combinación de cofactores que pide un $\mathbf{B}$ dado, y la adjunta conserva los $n^2$ cofactores para usarlos con cualquier $\mathbf{B}$.

!!! warning "Errata del libro"
    (A.18), p. A-5, dice $c_{11} = (-1)^2 = \lvert\cdots\rvert$; debe decir $c_{11} = (-1)^2\lvert\cdots\rvert$, sin el segundo signo igual, porque el cofactor es el producto del signo por el menor; con el signo igual, $c_{11}$ y el menor valdrían 1.

Para 2 × 2 la fórmula se reduce a una regla breve: se intercambian los elementos de la diagonal, se cambia el signo de los otros dos y se divide por el determinante:

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
\tag{A.23}
$$

La regla se obtiene de (A.21).
En una matriz de 2 × 2 cada menor es un solo número, el elemento que queda al tachar un renglón y una columna, y los cofactores son $c_{11} = d$, $c_{12} = -c$, $c_{21} = -b$ y $c_{22} = a$:

$$
\mathbf{C} = \begin{bmatrix} d & -c \\ -b & a \end{bmatrix},
\qquad
\mathbf{C}^{T} = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix},
\qquad
\lvert\mathbf{A}\rvert = a\,c_{11} + b\,c_{12} = ad - bc
$$

La transpuesta es la que lleva $-b$ arriba a la derecha y $-c$ abajo a la izquierda: cada uno queda en el lugar que tenía en $\mathbf{A}$, con el signo cambiado.
El producto confirma el resultado: el primer renglón de $\mathbf{A}$ por la primera columna de $\mathbf{C}^{T}$ es $ad - bc$, y por la segunda, $-ab + ba = 0$.

Para 3 × 3 hay que calcular los nueve cofactores, cada uno un determinante de 2 × 2 con su signo, transponer y dividir por $\lvert\mathbf{A}\rvert = a_{11}c_{11} + a_{12}c_{12} + a_{13}c_{13}$ (A.27).
Los del primer renglón, por ejemplo, son (ecuación (A.26) del libro, que da los nueve)

$$
c_{11} = \begin{vmatrix} a_{22} & a_{23} \\ a_{32} & a_{33} \end{vmatrix},
\qquad
c_{12} = -\begin{vmatrix} a_{21} & a_{23} \\ a_{31} & a_{33} \end{vmatrix},
\qquad
c_{13} = \begin{vmatrix} a_{21} & a_{22} \\ a_{31} & a_{32} \end{vmatrix}
$$

y los otros seis se forman igual: se tachan el renglón y la columna del cofactor, se conserva el orden de los cuatro elementos que quedan y se aplica el signo del damero.
El orden de trabajo que evita errores es fijo: los nueve cofactores en una matriz $\mathbf{C}$ ordenada como $\mathbf{A}$, después la transpuesta, después el determinante con un renglón de $\mathbf{A}$ y el mismo renglón de $\mathbf{C}$, y por último el producto por $\mathbf{B}$.
El libro limita el método a 2 × 2 y 3 × 3; para $n = 4$ serían dieciséis cofactores, cada uno un determinante de 3 × 3.

### Ejemplo A.3 del libro: inversa de 2 × 2

Se resuelve el sistema $2x_1 + 10x_2 = 2$, $-x_1 + 3x_2 = 7$ con la inversa de su matriz (pp. A-6–A-7).

*Planteo.*
Se escribe el sistema como $\mathbf{A}\mathbf{X} = \mathbf{B}$, se invierte $\mathbf{A}$ con la regla de 2 × 2 (A.23) y se multiplica la inversa por $\mathbf{B}$.

*Ecuaciones.*

$$
\mathbf{A} = \begin{bmatrix} 2 & 10 \\ -1 & 3 \end{bmatrix},
\qquad
\mathbf{X} = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix},
\qquad
\mathbf{B} = \begin{bmatrix} 2 \\ 7 \end{bmatrix},
\qquad
\mathbf{X} = \mathbf{A}^{-1}\mathbf{B}
$$

En la notación de (A.22), $a = 2$, $b = 10$, $c = -1$ y $d = 3$.

*Solución.*
El determinante es

$$
\lvert\mathbf{A}\rvert = ad - bc = 2 \cdot 3 - 10(-1) = 6 + 10 = 16
$$

Se intercambian el 2 y el 3 de la diagonal y se cambia el signo del 10 y del $-1$:

$$
\mathbf{A}^{-1} = \frac{1}{16}\begin{bmatrix} 3 & -10 \\ 1 & 2 \end{bmatrix}
$$

El producto por $\mathbf{B}$ se hace renglón por columna, y conviene dejar el factor $1/16$ para el final:

$$
\mathbf{X} = \frac{1}{16}\begin{bmatrix} 3 & -10 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 2 \\ 7 \end{bmatrix}
= \frac{1}{16}\begin{bmatrix} 3(2) - 10(7) \\ 1(2) + 2(7) \end{bmatrix}
= \frac{1}{16}\begin{bmatrix} -64 \\ 16 \end{bmatrix}
= \begin{bmatrix} -4 \\ 1 \end{bmatrix}
$$

es decir, $x_1 = -4$ y $x_2 = 1$.

*Comprobación.*
Por la regla de Cramer, con el mismo $\Delta = 16$: $\Delta_1 = 2 \cdot 3 - 10 \cdot 7 = -64$ y $\Delta_2 = 2 \cdot 7 - 2(-1) = 16$, que dan $x_1 = -64/16 = -4$ y $x_2 = 16/16 = 1$.
Los dos numeradores son los elementos del vector $\operatorname{adj}\mathbf{A}\,\mathbf{B} = (-64, 16)$ de la solución, como indica la equivalencia entre la adjunta y Cramer.
La inversa también se comprueba sola: el primer renglón de $\mathbf{A}$ por las columnas de la adjunta da $2(3) + 10(1) = 16$ y $2(-10) + 10(2) = 0$; el segundo, $-1(3) + 3(1) = 0$ y $-1(-10) + 3(2) = 16$, de modo que $\mathbf{A}\operatorname{adj}\mathbf{A} = 16\,\mathbf{I}$.
Y la solución cumple las dos ecuaciones: $2(-4) + 10(1) = 2$ y $-(-4) + 3(1) = 7$.

Con un solo $\mathbf{B}$, la inversa no reduce el trabajo frente a Cramer; lo reduce cuando el mismo sistema se resuelve con varios lados derechos.
El problema de práctica A.3 (p. A-7) pide lo mismo con otro sistema de 2 × 2.

??? example "Código del ejemplo A.3"

    === "Python"

        ```python title="ejemplo_A_3.py"
        --8<-- "src/course/apuntes/apA/ejemplo_A_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_A_3.m"
        --8<-- "src/course/apuntes/apA/ejemplo_A_3.m"
        ```

### Ejemplo A.4 del libro: inversa de 3 × 3 por cofactores

Se resuelve, con la inversa, el sistema (pp. A-7–A-8)

$$
\begin{bmatrix} 1 & 1 & 1 \\ -1 & 2 & 0 \\ 4 & 1 & -1 \end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}
=
\begin{bmatrix} 5 \\ 9 \\ -2 \end{bmatrix}
$$

*Planteo.*
Se calculan los nueve cofactores, se transponen y se divide por el determinante; la verificación se hace por otro camino, eliminación gaussiana, que el libro no usa.

*Ecuaciones.*
Cada cofactor es el determinante de 2 × 2 que queda al tachar su renglón y su columna en $\mathbf{A}$, con el signo del damero:

$$
\begin{aligned}
c_{11} &= \begin{vmatrix} 2 & 0 \\ 1 & -1 \end{vmatrix} = -2, &
c_{12} &= -\begin{vmatrix} -1 & 0 \\ 4 & -1 \end{vmatrix} = -1, &
c_{13} &= \begin{vmatrix} -1 & 2 \\ 4 & 1 \end{vmatrix} = -9 \\
c_{21} &= -\begin{vmatrix} 1 & 1 \\ 1 & -1 \end{vmatrix} = 2, &
c_{22} &= \begin{vmatrix} 1 & 1 \\ 4 & -1 \end{vmatrix} = -5, &
c_{23} &= -\begin{vmatrix} 1 & 1 \\ 4 & 1 \end{vmatrix} = 3 \\
c_{31} &= \begin{vmatrix} 1 & 1 \\ 2 & 0 \end{vmatrix} = -2, &
c_{32} &= -\begin{vmatrix} 1 & 1 \\ -1 & 0 \end{vmatrix} = -1, &
c_{33} &= \begin{vmatrix} 1 & 1 \\ -1 & 2 \end{vmatrix} = 3
\end{aligned}
$$

*Solución.*
Los cofactores, ordenados como en $\mathbf{A}$, y la adjunta:

$$
\mathbf{C} =
\begin{bmatrix} -2 & -1 & -9 \\ 2 & -5 & 3 \\ -2 & -1 & 3 \end{bmatrix},
\qquad
\operatorname{adj}\mathbf{A} = \mathbf{C}^{T} =
\begin{bmatrix} -2 & 2 & -2 \\ -1 & -5 & -1 \\ -9 & 3 & 3 \end{bmatrix}
$$

El segundo renglón de $\mathbf{A}$ tiene un cero, así que conviene desarrollar el determinante por él: $\lvert\mathbf{A}\rvert = (-1)(2) + (2)(-5) + (0)(3) = -12$.
Cualquier otro renglón da el mismo resultado, y sirve de control de los cofactores: por el primero, $1(-2) + 1(-1) + 1(-9) = -12$, y por el tercero, $4(-2) + 1(-1) + (-1)(3) = -12$.
En el producto que sigue, el signo de $1/(-12)$ se pasa a la matriz, que queda multiplicada por $1/12$ con todos sus elementos cambiados de signo.
El primer renglón da $2(5) - 2(9) + 2(-2) = -12$, el segundo $1(5) + 5(9) + 1(-2) = 48$ y el tercero $9(5) - 3(9) - 3(-2) = 24$.
Entonces

$$
\mathbf{X} = \mathbf{A}^{-1}\mathbf{B} = \frac{1}{12}
\begin{bmatrix} 2 & -2 & 2 \\ 1 & 5 & 1 \\ 9 & -3 & -3 \end{bmatrix}
\begin{bmatrix} 5 \\ 9 \\ -2 \end{bmatrix}
= \frac{1}{12}\begin{bmatrix} -12 \\ 48 \\ 24 \end{bmatrix}
= \begin{bmatrix} -1 \\ 4 \\ 2 \end{bmatrix}
$$

*Verificación por eliminación.*
Se trabaja sobre la matriz ampliada $[\mathbf{A} \mid \mathbf{B}]$.
Sumando el renglón 1 al 2 y restando 4 veces el renglón 1 al 3 desaparece $x_1$ de los renglones 2 y 3; sumando después el nuevo renglón 2 al 3 desaparece $x_2$ del renglón 3:

$$
\left[\begin{array}{ccc|c} 1 & 1 & 1 & 5 \\ -1 & 2 & 0 & 9 \\ 4 & 1 & -1 & -2 \end{array}\right]
\;\to\;
\left[\begin{array}{ccc|c} 1 & 1 & 1 & 5 \\ 0 & 3 & 1 & 14 \\ 0 & -3 & -5 & -22 \end{array}\right]
\;\to\;
\left[\begin{array}{ccc|c} 1 & 1 & 1 & 5 \\ 0 & 3 & 1 & 14 \\ 0 & 0 & -4 & -8 \end{array}\right]
$$

De abajo hacia arriba: $x_3 = -8/(-4) = 2$, $x_2 = (14 - 2)/3 = 4$, $x_1 = 5 - 4 - 2 = -1$, lo mismo que con la inversa.
El producto de los elementos de la diagonal final, $1 \cdot 3 \cdot (-4) = -12$, es el determinante: la eliminación lo da sin cálculo adicional.

La inversa se comprueba además con su definición, $\mathbf{A}\operatorname{adj}\mathbf{A} = \lvert\mathbf{A}\rvert\,\mathbf{I}$.
El primer renglón de $\mathbf{A}$ por las tres columnas de la adjunta da $-2 - 1 - 9 = -12$, $2 - 5 + 3 = 0$ y $-2 - 1 + 3 = 0$; el segundo, $2 - 2 = 0$, $-2 - 10 = -12$ y $2 - 2 = 0$; el tercero, $-8 - 1 + 9 = 0$, $8 - 5 - 3 = 0$ y $-8 - 1 - 3 = -12$.
Por último, la solución cumple las tres ecuaciones: $-1 + 4 + 2 = 5$, $-(-1) + 2(4) = 9$ y $4(-1) + 4 - 2 = -2$.
El problema de práctica A.4 (p. A-8) tiene determinante 1, de modo que su inversa es la adjunta misma.

??? example "Código del ejemplo A.4"

    === "Python"

        ```python title="ejemplo_A_4.py"
        --8<-- "src/course/apuntes/apA/ejemplo_A_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_A_4.m"
        --8<-- "src/course/apuntes/apA/ejemplo_A_4.m"
        ```

!!! warning "Errata del libro"
    ejemplo A.4, p. A-8, dice $\lvert\mathbf{A}\rvert = -1(2) + 2(5-5) = -12$; debe decir $-1(2) + 2(-5) = -12$, porque $c_{22} = -5$; la expresión impresa vale $-2$.

*Libro: sección A.2, ecuaciones (A.13)–(A.27), ejemplos A.3–A.4, problemas de práctica A.3–A.4, pp. A-4–A-8.*

## Complemento: eliminación gaussiana y factorización LU

El libro menciona la eliminación gaussiana en la introducción pero no la desarrolla.
Es, sin embargo, el método que usan todos los programas, desde la función `numpy.linalg.solve` hasta los de flujo de carga, y el que hace posible resolver redes de miles de barras.

### De la eliminación a la factorización

La verificación del ejemplo A.4 hizo dos cosas a la vez: transformó $\mathbf{A}$ en una matriz triangular superior $\mathbf{U}$ y aplicó las mismas operaciones a $\mathbf{B}$.
Si se anotan los **multiplicadores** usados (cuántas veces se restó cada renglón pivote de cada renglón de abajo), se puede separar el trabajo sobre $\mathbf{A}$ del trabajo sobre $\mathbf{B}$.
Los multiplicadores forman una matriz triangular inferior $\mathbf{L}$ con unos en la diagonal, y resulta $\mathbf{A} = \mathbf{L}\mathbf{U}$.
En el ejemplo A.4 se restó $-1$ vez el renglón 1 del 2, $4$ veces el renglón 1 del 3 y $-1$ vez el renglón 2 del 3:

$$
\begin{bmatrix} 1 & 1 & 1 \\ -1 & 2 & 0 \\ 4 & 1 & -1 \end{bmatrix}
=
\begin{bmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ 4 & -1 & 1 \end{bmatrix}
\begin{bmatrix} 1 & 1 & 1 \\ 0 & 3 & 1 \\ 0 & 0 & -4 \end{bmatrix}
$$

Con la factorización hecha, resolver $\mathbf{L}\mathbf{U}\mathbf{X} = \mathbf{B}$ son dos pasos de bajo costo de cálculo: **sustitución hacia adelante** en $\mathbf{L}\mathbf{W} = \mathbf{B}$ (de arriba hacia abajo) y **sustitución hacia atrás** en $\mathbf{U}\mathbf{X} = \mathbf{W}$ (de abajo hacia arriba).

```mermaid
flowchart LR
    A["Matriz A<br/>(Y bus)"] -->|"factorizar una vez<br/>≈ n³/3 densa"| LU["L y U"]
    B["Vector B<br/>(inyecciones)"] --> F["Sustitución<br/>hacia adelante<br/>L W = B"]
    LU --> F
    F --> R["Sustitución<br/>hacia atrás<br/>U X = W"]
    LU --> R
    R --> X["Solución X<br/>(tensiones)"]
```

Los programas resuelven dos detalles en forma automática.
Si un pivote es nulo o casi nulo, se intercambian renglones (**pivoteo**); una $\mathbf{Y}_{\text{bus}}$ con diagonal dominante normalmente no lo necesita.
Además, si la matriz es simétrica, como la $\mathbf{Y}_{\text{bus}}$ sin transformadores desfasadores, $\mathbf{U} = \mathbf{D}\mathbf{L}^{T}$, con $\mathbf{D}$ la matriz diagonal de los pivotes, y basta guardar la mitad.

### Cuánto cuesta cada método

Contando multiplicaciones, con $n$ incógnitas y sólo el término de mayor orden:

| Método | Crece como | $n = 3$ | $n = 1000$ |
|:--|:--|:--|:--|
| Cramer con determinantes por cofactores | $(n+1)!$ | unas decenas | un número de más de 2500 cifras |
| Cramer con determinantes por eliminación | $(n+1)\,n^3/3$ | 36 | $3.3 \times 10^{11}$ |
| Inversa y producto $\mathbf{A}^{-1}\mathbf{B}$ | $n^3$ | 27 | $10^{9}$ |
| Factorización LU | $n^3/3$ | 9 | $3.3 \times 10^{8}$ |
| Sustituciones, con la LU ya hecha | $n^2$ | 9 | $10^{6}$ |

Con 3 incógnitas todos los métodos son instantáneos, y por eso el libro puede elegir el de explicación más directa.
Con 1000, la diferencia entre Cramer y LU es la diferencia entre un cálculo irrealizable y una fracción de segundo.
Calcular la inversa cuesta tres veces más que factorizar y además acumula más error de redondeo; por eso la recomendación habitual es no invertir nunca para resolver un sistema (en NumPy, `solve` y no `inv(A) @ b`).

### Matrices dispersas: por qué una red de miles de barras se puede resolver

La tabla anterior supone una matriz **densa**, con todos sus elementos distintos de cero.
La $\mathbf{Y}_{\text{bus}}$ de una red real es **dispersa** (o rala): cada barra se conecta con pocas vecinas, así que cada renglón tiene pocos elementos no nulos, cualquiera sea el número de barras de la red.
Una factorización que sólo guarda y opera los no nulos cuesta mucho menos que $n^3/3$.

La contrapartida es el **relleno**: al restar un renglón de otro aparecen no nulos donde $\mathbf{Y}_{\text{bus}}$ tenía ceros, y cuántos aparecen depende del orden en que se eliminan las barras.
Elegir ese orden es una parte esencial del método: los programas de redes usan desde fines de los años sesenta ordenamientos que eliminan primero las barras con menos conexiones, propuestos por W. F. Tinney y J. W. Walker en un artículo de 1967 de los *Proceedings of the IEEE* (como referencia histórica).

La tabla muestra el efecto en una red sintética en forma de grilla cuadrada (datos supuestos: barras en una cuadrícula, cada una unida a sus vecinas por líneas de conductancia elegida al azar entre 1 y 5 S con una semilla fija, y una pequeña rama a tierra en cada barra), factorizada con `scipy.sparse.linalg.splu`.
Los conteos no dependen de la semilla: con esta matriz de diagonal dominante la factorización no intercambia renglones, y los no nulos dependen sólo de qué barras están conectadas.

| Barras $n$ | No nulos de $\mathbf{Y}$ | No nulos de $\mathbf{L}+\mathbf{U}$, renglón por renglón | No nulos de $\mathbf{L}+\mathbf{U}$, orden COLAMD | Elementos de una matriz llena, $n^2$ |
|:--|:--|:--|:--|:--|
| 100 | 460 | 1 918 | 1 426 | 10 000 |
| 1 024 | 4 992 | 64 574 | 36 310 | $1.05 \times 10^{6}$ |
| 10 000 | 49 600 | 1 990 198 | 635 750 | $10^{8}$ |
| 40 000 | 199 200 | 15 960 398 | 3 432 176 | $1.6 \times 10^{9}$ |

![Gráfica propia, en escala logarítmica: números que hay que guardar en función del número de barras, de 100 a 40 000, para la red en grilla cuadrada con datos supuestos. De arriba hacia abajo: la matriz de impedancias de barra llena, n al cuadrado, que llega a 1.6 × 10⁹; los factores L más U con las barras numeradas renglón por renglón, que llegan a 1.6 × 10⁷; los factores L más U con el orden COLAMD, que llegan a 3.4 × 10⁶; y la matriz de admitancias de barra, que llega a 199 200.](img/apA/grafica-almacenamiento.png)

De la tabla se deducen tres observaciones.
Primero, $\mathbf{Y}$ tiene unos 5 no nulos por renglón para cualquier tamaño: con 40 000 barras, el 0.012 % de la matriz.
Segundo, numerar las barras renglón por renglón de la cuadrícula ya limita el relleno a una banda, pero un buen orden (aquí COLAMD, el que `splu` usa por omisión) lo reduce otras 4.6 veces en la red más grande.
Tercero, la inversa no es dispersa: en una red conexa, una corriente inyectada en cualquier barra cambia la tensión de todas, así que $\mathbf{Z}_{\text{bus}}$ es **llena**.
Para 40 000 barras serían $1.6 \times 10^{9}$ números complejos, unos 25.6 GB a 16 bytes cada uno, frente a unos 55 MB de los factores $\mathbf{L}$ y $\mathbf{U}$; y la LU densa necesitaría unas $2 \times 10^{13}$ multiplicaciones, frente a unas $2.5 \times 10^{8}$ de la dispersa.

El costo de la LU dispersa crece mucho más lentamente que $n^3$: en esta grilla, al pasar de 10 000 a 40 000 barras las multiplicaciones de la factorización (contadas sobre los $\mathbf{L}$ y $\mathbf{U}$ que devuelve `splu`) se multiplican por 10, no por 64.
Como valor de referencia, para grillas y, en general, para redes planas, el orden de disección anidada lleva el costo de la factorización a crecer como $n^{1.5}$ (A. George, 1973, para grillas; R. J. Lipton, D. J. Rose y R. E. Tarjan, 1979, para grafos planos); con ese crecimiento, cuadruplicar las barras multiplicaría el costo por 8.
Una vez factorizada la matriz, cada resolución con un $\mathbf{B}$ nuevo cuesta del orden de los no nulos de $\mathbf{L} + \mathbf{U}$: en la red de 40 000 barras, unas 70 veces menos que factorizar.

### Ejemplo: la red de tres barras por Cramer, por inversión y por LU

Ejemplo original.
Se resuelve la red de tres barras de 132 kV de los apuntes del [capítulo 10](cap10-analisis-senoidal-en-estado-estable.md) (datos supuestos allí: tres líneas, un generador en la barra 1, una red externa en la barra 3, una carga y un banco de capacitores en la barra 2) por los tres métodos, para comprobar que dan el mismo resultado y mostrar qué produce cada uno.

![Esquema propio: circuito por fase de la red de tres barras (datos supuestos). Los nodos 1, 2 y 3 están en una fila; la línea 1-2 (9.6 Ω y j32 Ω en serie) une 1 con 2, la línea 2-3 (6 Ω y j20 Ω) une 2 con 3 y la línea 1-3 (14.4 Ω y j48 Ω) pasa por arriba de 1 a 3. Del nodo 1 baja a la tierra el generador: la reactancia j25 Ω y la fuente E_G = 112∠6° kV con el + arriba; del nodo 3, la red externa: j8 Ω y la fuente E_R = 108∠0° kV con el + arriba. Del nodo 2 bajan en paralelo la carga, 200 Ω y j60 Ω en serie, y el banco de capacitores de j1 mS. La tierra común es el nodo 0.](img/cap10/esquema-red-tres-barras.png)

Las ramas del generador y de la red externa, pasadas a su forma de Norton como en el capítulo 10, dan las inyecciones $\mathbf{I}_1 = \mathbf{E}_G/j25$ e $\mathbf{I}_3 = \mathbf{E}_R/j8$, y sus admitancias, $1/j25$ y $1/j8$, se suman a la diagonal de $\mathbf{Y}_{\text{bus}}$; la barra 2 no tiene inyección.

*Planteo.*
Con las admitancias en mS y las corrientes en A, las tensiones resultan en kV.
La matriz y el vector de inyecciones son los del capítulo 10, con los cuatro decimales con que ese capítulo imprime la matriz:

$$
\mathbf{Y}_{\text{bus}} =
\begin{bmatrix}
14.3349 - j87.7829 & -8.6009 + j28.6697 & -5.7339 + j19.1131 \\
-8.6009 + j28.6697 & 26.9495 - j74.9174 & -13.7615 + j45.8716 \\
-5.7339 + j19.1131 & -13.7615 + j45.8716 & 19.4954 - j189.9847
\end{bmatrix}\text{mS},
\qquad
\mathbf{I} =
\begin{bmatrix} 468.29 - j4455.46 \\ 0 \\ -j13\,500 \end{bmatrix}\text{A}
$$

El decimal adicional es necesario.
Las tensiones de barra difieren entre sí en pocos kV sobre unos 108 kV, y la corriente de una línea es la diferencia de dos de ellas: con la matriz redondeada a tres decimales, el ángulo de $\mathbf{V}_2$ resulta $-2.85^\circ$ y la corriente de la línea 2-3, 219.73 A, en lugar de los $-2.84^\circ$ y 219.67 A de la matriz exacta.
Con cuatro decimales, los resultados que siguen se reproducen con la precisión con que se publican.

*a) Cramer.*
Los cuatro determinantes son números complejos; con (A.11) o con cualquier desarrollo,

$$
\Delta = -4.5834 \times 10^{5} + j7.7080 \times 10^{5} = 8.9677 \times 10^{5}\angle 120.7368^\circ\ \text{mS}^3
$$

$$
\Delta_1 = 9.8659 \times 10^{7}\angle 122.2337^\circ,
\qquad
\Delta_2 = 9.5304 \times 10^{7}\angle 117.8924^\circ,
\qquad
\Delta_3 = 9.6800 \times 10^{7}\angle 120.1780^\circ
$$

(en $\text{mS}^2 \cdot \text{A}$), y los cocientes dan

$$
\mathbf{V}_1 = 110.02\angle 1.50^\circ\,\text{kV},
\qquad
\mathbf{V}_2 = 106.27\angle{-2.84^\circ}\,\text{kV},
\qquad
\mathbf{V}_3 = 107.94\angle{-0.56^\circ}\,\text{kV}
$$

Por ejemplo, $\mathbf{V}_1 = \Delta_1/\Delta$: el módulo es $9.8659 \times 10^{7}/8.9677 \times 10^{5} = 110.02$ y el ángulo $122.2337^\circ - 120.7368^\circ = 1.50^\circ$.
Los ángulos de los determinantes llevan cuatro decimales porque el de cada tensión es una resta de dos números cercanos a 120°: con dos decimales, el de $\mathbf{V}_1$ resultaría $1.49^\circ$.

*b) Inversión.*
La inversa es la matriz de impedancias de barra del capítulo 10, también con cuatro decimales y calculada, como allí, con la $\mathbf{Y}_{\text{bus}}$ sin redondear (invertir la de arriba cambia en una unidad la cuarta cifra decimal de $Z_{12}$ y $Z_{22}$: $0.8574$ y $j17.8008$),

$$
\mathbf{Z}_{\text{bus}} =
\begin{bmatrix}
1.6240 + j14.3340 & 0.8573 + j7.3742 & -0.2516 + j3.3595 \\
0.8573 + j7.3742 & 5.1157 + j17.8007 & 0.3635 + j5.3990 \\
-0.2516 + j3.3595 & 0.3635 + j5.3990 & 0.2776 + j6.8954
\end{bmatrix}\Omega
$$

y como $\mathbf{I}_2 = 0$ sólo hacen falta sus columnas 1 y 3.
Por ejemplo, $\mathbf{V}_1 = Z_{11}\mathbf{I}_1 + Z_{13}\mathbf{I}_3 = 64.63\angle{-0.46^\circ} + 45.48\angle 4.28^\circ = 110.02\angle 1.50^\circ$ kV: el generador aporta algo más de la mitad de la tensión de su barra y la red externa el resto.

*c) Factorización LU.*
La diagonal de $\mathbf{Y}_{\text{bus}}$ domina en cada renglón, así que la eliminación no necesita pivoteo.
Los multiplicadores son $\ell_{21} = Y_{21}/Y_{11} = -0.3337 - j0.0435$ y $\ell_{31} = -0.2225 - j0.0290$ en el primer paso, y $\ell_{32} = -0.7838 + j0.0212$ en el segundo:

$$
\mathbf{L} =
\begin{bmatrix}
1 & 0 & 0 \\
-0.3337 - j0.0435 & 1 & 0 \\
-0.2225 - j0.0290 & -0.7838 + j0.0212 & 1
\end{bmatrix},
\qquad
\mathbf{U} =
\begin{bmatrix}
14.3349 - j87.7829 & -8.6009 + j28.6697 & -5.7339 + j19.1131 \\
0 & 22.8327 - j65.7244 & -16.5060 + j52.0003 \\
0 & 0 & 5.8282 - j144.7900
\end{bmatrix}
$$

La sustitución hacia adelante da $\mathbf{W} = (468.29 - j4455.46,\; 350.02 - j1466.42,\; 476.67 - j15\,634.45)$ A, y la sustitución hacia atrás, empezando por $\mathbf{V}_3 = W_3/U_{33}$,

$$
\mathbf{V} = (109.978 + j2.874,\; 106.143 - j5.274,\; 107.938 - j1.053)\,\text{kV}
$$

que son los mismos tres fasores.

*Verificación.*
En el cálculo con NumPy y SciPy (`numpy.linalg.det`, `numpy.linalg.inv` y `scipy.linalg.lu_factor`, que devuelve los mismos $\mathbf{L}$ y $\mathbf{U}$, sin intercambio de renglones), las tres soluciones difieren en menos de $3 \times 10^{-13}$ kV, el redondeo de la aritmética de doble precisión, y coinciden con las tensiones del capítulo 10, verificadas allí con ngspice.
Además, el producto de la diagonal de $\mathbf{U}$ es $\Delta$: la eliminación da el determinante que Cramer necesitaba.

*Interpretación.*
Con tres barras los tres métodos tienen el mismo costo; difieren en lo que dejan calculado.
Cramer deja sólo la respuesta.
La inversa deja $\mathbf{Z}_{\text{bus}}$, útil para el cortocircuito y el equivalente de Thevenin de cada barra, pero llena.
La LU deja una factorización dispersa con la que cualquier otro vector de inyecciones, o cualquier columna de $\mathbf{Z}_{\text{bus}}$ que se necesite, se obtiene con dos sustituciones.

## Complemento: abrir una línea sin factorizar de nuevo

### El cambio es de rango uno

Una línea de admitancia serie $y$ entre las barras $k$ y $m$ aparece en $\mathbf{Y}_{\text{bus}}$ en sólo cuatro lugares: suma $y$ en $Y_{kk}$ y $Y_{mm}$ y resta $y$ en $Y_{km}$ y $Y_{mk}$.
Con el vector $\mathbf{e}$ que tiene $+1$ en la barra $k$, $-1$ en la barra $m$ y ceros en el resto, esos cuatro términos son la matriz $y\,\mathbf{e}\mathbf{e}^{T}$, y abrir la línea deja

$$
\mathbf{Y}' = \mathbf{Y} - y\,\mathbf{e}\mathbf{e}^{T}
$$

Una matriz de la forma $\mathbf{e}\mathbf{e}^{T}$ tiene rango uno (todas sus columnas son múltiplos de $\mathbf{e}$), por eso se habla de una **actualización de rango uno**.
Una optimización de topología prueba muchas aperturas y cierres, y factorizar de nuevo la red para cada una no aprovecharía la factorización ya disponible.

### La fórmula de Sherman–Morrison

Se busca $\mathbf{V}'$ con $\mathbf{Y}'\mathbf{V}' = \mathbf{I}$, conociendo la solución $\mathbf{V}$ de la red completa y la factorización de $\mathbf{Y}$.
Pasando el término de la línea al otro lado,

$$
\mathbf{Y}\mathbf{V}' = \mathbf{I} + \mathbf{e}\,\alpha,
\qquad
\alpha = y\,\mathbf{e}^{T}\mathbf{V}' = y\,(V_k' - V_m')
$$

Es decir: la red **completa** con una inyección extra $\alpha$ en la barra $k$ y $-\alpha$ en la barra $m$ tiene las mismas tensiones que la red sin la línea, si $\alpha$ es la corriente que la línea llevaría con las tensiones nuevas.
Por superposición, $\mathbf{V}' = \mathbf{V} + \alpha\,\mathbf{z}$, con $\mathbf{z} = \mathbf{Y}^{-1}\mathbf{e}$.
Multiplicando por $y\,\mathbf{e}^{T}$ se despeja el escalar $\alpha$:

$$
\alpha = \frac{y\,\mathbf{e}^{T}\mathbf{V}}{1 - y\,\mathbf{e}^{T}\mathbf{z}},
\qquad
\mathbf{V}' = \mathbf{V} + \alpha\,\mathbf{z}
$$

Los dos números del cociente tienen significado físico.
El numerador, $y\,(V_k - V_m)$, es la corriente que la línea llevaba antes de abrirla.
En el denominador, $\mathbf{e}^{T}\mathbf{z} = Z_{kk} + Z_{mm} - 2Z_{km}$ es la impedancia de Thevenin de la red vista entre las barras $k$ y $m$, con la línea todavía conectada.
Si el denominador se anula, la línea era el único camino entre sus dos extremos: abrirla separa la red en dos islas, y la fórmula lo detecta en lugar de dar un resultado falso.

Escrita para la inversa, es la **fórmula de Sherman–Morrison**:

$$
\left(\mathbf{Y} - y\,\mathbf{e}\mathbf{e}^{T}\right)^{-1} = \mathbf{Y}^{-1} + \frac{y\,\mathbf{Y}^{-1}\mathbf{e}\,\mathbf{e}^{T}\mathbf{Y}^{-1}}{1 - y\,\mathbf{e}^{T}\mathbf{Y}^{-1}\mathbf{e}}
$$

que permite actualizar $\mathbf{Z}_{\text{bus}}$ entera cuando un programa de cortocircuito la tiene guardada.
Con $\mathbf{Y}_{\text{bus}}$ compleja simétrica se usa la transpuesta, $\mathbf{e}^{T}$, no la conjugada.
Para abrir $r$ líneas a la vez existe la generalización de rango $r$ (fórmula de Woodbury), que en lugar del cociente escalar resuelve un sistema de $r \times r$.
Los apuntes del capítulo 19 ([cap19-redes-de-dos-puertos.md](cap19-redes-de-dos-puertos.md)) vuelven sobre $\mathbf{Y}_{\text{bus}}$ y sobre estas actualizaciones.

**Costo.**
Con la LU de $\mathbf{Y}$ ya hecha, calcular $\mathbf{z}$ son dos sustituciones, y lo demás son unas pocas operaciones más $n$ multiplicaciones para $\alpha\,\mathbf{z}$.
Factorizar de nuevo cuesta $n^3/3$ en una matriz densa, o, en la grilla dispersa de 40 000 barras de la sección anterior, unas 70 veces lo que cuestan las dos sustituciones.
En un análisis de contingencias, que abre una a una todas las líneas de la red, la factorización se hace una sola vez y cada línea cuesta un par de sustituciones.

### Ejemplo: abrir la línea 2-3 con una actualización de rango uno

Ejemplo original, sobre la red de tres barras del capítulo 10 (datos supuestos allí) ya factorizada en el ejemplo anterior.
Se abre la línea 2-3, de admitancia $y_{23} = 13.7615 - j45.8716$ mS; se pide la tensión nueva de cada barra sin factorizar de nuevo, y comprobarla contra la red resuelta desde cero.

![Esquema propio: el mismo circuito por fase de la red de tres barras (datos supuestos), con la línea 2-3 todavía conectada y, en paralelo con ella, una fuente de corriente α entre el conductor de la barra 3 y el de la barra 2, tendida por encima de la línea 2-3 y por debajo de la 1-3, con la flecha hacia la barra 2: inyecta α en la barra 2 y la saca de la barra 3. El resto no cambia: la línea 1-2 (9.6 Ω y j32 Ω), la 2-3 (6 Ω y j20 Ω), la 1-3 (14.4 Ω y j48 Ω), el generador (j25 Ω y E_G = 112∠6° kV, + arriba) en el nodo 1, la red externa (j8 Ω y E_R = 108∠0° kV, + arriba) en el nodo 3, y la carga (200 Ω y j60 Ω) y el banco de j1 mS en el nodo 2; la tierra común es el nodo 0.](img/apA/esquema-compensacion-linea-2-3.png)

El dibujo representa la idea de la sección anterior: la red completa, con la línea 2-3 en su lugar y una fuente $\alpha$ que inyecta en la barra 2 y saca de la barra 3, tiene las mismas tensiones que la red sin esa línea cuando $\alpha$ vale $y_{23}(\mathbf{V}_2' - \mathbf{V}_3')$.
Ésa es la corriente que la línea saca de la barra 2 con las tensiones nuevas; la fuente la devuelve, y entre las dos no circula corriente neta de la barra 2 a la 3, como si la línea no estuviera.

*Planteo.*
Aquí $\mathbf{e} = (0, 1, -1)$.
Se necesita $\mathbf{z} = \mathbf{Y}^{-1}\mathbf{e}$, que se obtiene con dos sustituciones con los $\mathbf{L}$ y $\mathbf{U}$ del ejemplo anterior, y las tensiones $\mathbf{V}$ de la red completa.

*Solución.*
Las dos sustituciones dan, en Ω (mS en la matriz y A en el lado derecho dan kΩ; aquí se pasan a Ω),

$$
\mathbf{z} = (1.1090 + j4.0147,\; 4.7522 + j12.4018,\; 0.0859 - j1.4964)\,\Omega
$$

y entonces la impedancia vista entre las barras 2 y 3 es

$$
\mathbf{e}^{T}\mathbf{z} = z_2 - z_3 = 4.6663 + j13.8982 = 14.66\angle 71.44^\circ\,\Omega
$$

La corriente que llevaba la línea, de la barra 2 a la 3, es $y_{23}(\mathbf{V}_2 - \mathbf{V}_3) = 219.67\angle 173.66^\circ$ A, la misma del capítulo 10 (circula en realidad de 3 a 2).
Para reproducirla hacen falta las tensiones con tres decimales, en la forma rectangular de c): es la diferencia de dos tensiones casi iguales, y con las formas polares de dos decimales resulta 219.21 A.
El denominador vale $1 - y_{23}\,\mathbf{e}^{T}\mathbf{z} = 1 - (0.70175 - j0.0228) = 0.29825 + j0.0228 = 0.29912\angle 4.37^\circ$, y

$$
\alpha = \frac{219.67\angle 173.66^\circ}{0.29912\angle 4.37^\circ} = 734.39\angle 169.29^\circ\,\text{A}
$$

Las correcciones $\alpha\,\mathbf{z}$, calculadas sin redondear $\alpha$, son $3.059\angle{-116.15^\circ}$, $9.754\angle{-121.67^\circ}$ y $1.101\angle 82.58^\circ$ kV, y sumadas a $\mathbf{V}$:

$$
\mathbf{V}_1' = 108.63\angle 0.07^\circ\,\text{kV},
\qquad
\mathbf{V}_2' = 101.93\angle{-7.65^\circ}\,\text{kV},
\qquad
\mathbf{V}_3' = 108.08\angle 0.02^\circ\,\text{kV}
$$

*Verificación.*
Resolviendo desde cero la red con $\pm y_{23}$ quitada de los cuatro elementos de $\mathbf{Y}_{\text{bus}}$ se obtienen los mismos fasores (con NumPy, `numpy.linalg.solve` y la actualización difieren en unos $3 \times 10^{-14}$ kV), y $\mathbf{V}_2'$ coincide con la tensión de la barra 2 sin la línea 2-3 de la tabla del capítulo 10.
Lo mismo con la línea 1-3: la actualización da $\mathbf{V}_2' = 106.36\angle{-2.72^\circ}$ kV, también como en esa tabla.
Además, la $\mathbf{Z}_{\text{bus}}$ actualizada con la fórmula de Sherman–Morrison coincide con la inversa de la matriz nueva.

*Interpretación.*
El denominador, 0.30 en módulo, mide cuánto depende la conexión entre las barras 2 y 3 de esa línea: por los otros caminos, la impedancia entre ellas es unas 2.3 veces la de la línea, así que abrirla desvía la corriente por un camino más largo a través de la barra 1, y la tensión de la barra 2, la de la carga, cae al 94.6 % de la nominal (107.78 kV de pico por fase).
El desvío se observa en la línea 1-2, cuya corriente pasa de 269.5 A a 469.1 A, como en el ejemplo de la apertura de la línea 2-3 de los apuntes del [capítulo 19](cap19-redes-de-dos-puertos.md).
La corrección $\alpha = 734$ A, más de tres veces la corriente que llevaba la línea, es la corriente que la línea llevaría con las tensiones nuevas: inyectada en la red completa, reproduce el efecto de quitar la línea.
Con tres barras ahorrar una factorización no tiene efecto apreciable; con decenas de miles de barras y miles de líneas candidatas, es lo que hace posible evaluar cada maniobra.

## Resumen

| Tema | Idea o fórmula | Libro |
|:--|:--|:--|
| Sistema lineal | $\mathbf{A}\mathbf{X} = \mathbf{B}$; solución única si $\det\mathbf{A} \neq 0$ | (A.1)–(A.4) |
| Regla de Cramer | $x_k = \Delta_k/\Delta$, $\Delta_k$ con $\mathbf{B}$ en la columna $k$ | (A.5), (A.6), (A.12) |
| Determinante por cofactores | $\Delta = \sum_j a_{ij}c_{ij}$, $c_{ij} = (-1)^{i+j}M_{ij}$; desarrollar por el renglón con más ceros | (A.7), (A.8), (A.20) |
| 2 × 2 y 3 × 3 | $a_{11}a_{22} - a_{12}a_{21}$; seis productos de la regla de las diagonales | (A.9)–(A.11) |
| Inversa | $\mathbf{A}^{-1} = \mathbf{C}^{T}/\lvert\mathbf{A}\rvert$; en 2 × 2, intercambiar la diagonal y cambiar el signo del resto | (A.13)–(A.23) |
| Eliminación gaussiana | $\mathbf{A} = \mathbf{L}\mathbf{U}$; el producto de los pivotes es $\det\mathbf{A}$ | complemento |
| Costo | Cramer por cofactores $\sim (n+1)!$; inversa $n^3$; LU $n^3/3$; sustituciones $n^2$ | complemento |
| Redes grandes | $\mathbf{Y}_{\text{bus}}$ dispersa, LU dispersa con buen orden; $\mathbf{Z}_{\text{bus}}$ es llena y no se calcula | complemento |
| Abrir una línea | $\mathbf{Y}' = \mathbf{Y} - y\,\mathbf{e}\mathbf{e}^{T}$; $\mathbf{V}' = \mathbf{V} + \alpha\mathbf{z}$, $\alpha = y\,\mathbf{e}^{T}\mathbf{V}/(1 - y\,\mathbf{e}^{T}\mathbf{z})$ | complemento |

Ideas que conviene retener:

- Cramer y la adjunta sirven para 2 o 3 incógnitas a mano y para fórmulas cerradas; su costo crece como un factorial.
- Toda solución numérica es una eliminación gaussiana: se factoriza una vez y se resuelve con sustituciones tantas veces como sea necesario.
- No se invierte una matriz para resolver un sistema: cuesta tres veces más, pierde precisión y, en una red, convierte una matriz dispersa en una llena.
- Una línea es un término de rango uno en $\mathbf{Y}_{\text{bus}}$; abrirla o cerrarla se evalúa con la factorización que ya se tiene.
- Una respuesta equivocada se detecta sustituyéndola en las ecuaciones (así aparece la errata del problema de práctica A.2): es el control de menor costo.

## Para practicar

El apéndice no tiene problemas al final.
Sus propios ejercicios son los cuatro problemas de práctica, con su respuesta impresa:

| Problema | Método que pide | Comentario |
|:--|:--|:--|
| Práctica A.1, p. A-3 | Cramer, 2 × 2 | $\Delta = 48$ |
| Práctica A.2, p. A-4 | Cramer, 3 × 3 | la respuesta impresa no corresponde a los datos (ver la errata de la sección A.1) |
| Práctica A.3, p. A-7 | inversa, 2 × 2 | $\Delta = 7$ |
| Práctica A.4, p. A-8 | inversa, 3 × 3 | $\Delta = 1$: la inversa tiene coeficientes enteros |

Conviene resolver cada uno dos veces, con el método que pide el libro y por eliminación, y comprobar con `numpy.linalg.solve`.

En el capítulo 3, estos métodos se usan en:

- los ejemplos 3.1, 3.2, 3.4, 3.5 y 3.6 del libro, que resuelven por la regla de Cramer (el 3.2, con la regla de las diagonales de 3 × 3, y también con MATLAB);
- los problemas 3.24, 3.25, 3.28 y 3.29 (análisis nodal con MATLAB) y 3.65 y 3.66 (análisis de lazo con MATLAB), que con NumPy se resuelven del mismo modo;
- los problemas 3.67 y 3.71, que piden formar la matriz por inspección y después resolver el sistema.

Ejercicios resueltos del capítulo 3: [Sadiku, capítulo 3](../exercises/sadiku-cap03.md).
