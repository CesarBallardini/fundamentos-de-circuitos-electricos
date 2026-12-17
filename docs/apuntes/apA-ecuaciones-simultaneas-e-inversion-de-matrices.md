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
Conviene desarrollar por el renglón o la columna con más ceros: cada cero evita el cálculo de un determinante.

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

y para 3 × 3, por la primera columna (ecuación (A.10)),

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

- **Ejemplo A.1 del libro** (pp. A-2–A-3): aplica (A.9) al caso más pequeño, el sistema de 2 × 2 $4x_1 - 3x_2 = 17$, $-3x_1 + 5x_2 = -21$.
  Los tres determinantes son $\Delta = 4 \cdot 5 - (-3)(-3) = 11$, $\Delta_1 = 17 \cdot 5 - (-3)(-21) = 22$ y $\Delta_2 = 4(-21) - 17(-3) = -33$, es decir $x_1 = 2$ y $x_2 = -3$.
  Se comprueba en las dos ecuaciones: $4(2) - 3(-3) = 17$ y $-3(2) + 5(-3) = -21$.

??? example "Código del ejemplo A.1"

    === "Python"

        ```python title="ejemplo_A_1.py"
        --8<-- "docs/apuntes/src/apA/ejemplo_A_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_A_1.m"
        --8<-- "docs/apuntes/src/apA/ejemplo_A_1.m"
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

*Solución.*
El determinante, por los seis productos de (A.11):

$$
\Delta = 2250 - 400 - 100 - 1000 - 400 - 225 = 125
$$

Los cofactores del primer renglón:

$$
c_{11} = \begin{vmatrix} 10 & -4 \\ -4 & 9 \end{vmatrix} = 74,
\qquad
c_{12} = -\begin{vmatrix} -5 & -4 \\ -5 & 9 \end{vmatrix} = 65,
\qquad
c_{13} = \begin{vmatrix} -5 & 10 \\ -5 & -4 \end{vmatrix} = 70
$$

De ahí $\Delta_1 = 3700$, $\Delta_2 = 3250$, $\Delta_3 = 3500$, y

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

*Interpretación.*
Con un solo término independiente no nulo, la solución es ese término multiplicado por una columna de $\mathbf{A}^{-1}$ (aquí, $50/\Delta$ por los cofactores del primer renglón).
En una red es la situación de inyectar corriente en una sola barra: las tensiones que aparecen son una columna de la matriz de impedancias de barra, como en el cálculo del equivalente de Thevenin de una barra del [capítulo 10](cap10-analisis-senoidal-en-estado-estable.md).

??? example "Código del ejemplo A.2"

    === "Python"

        ```python title="ejemplo_A_2.py"
        --8<-- "docs/apuntes/src/apA/ejemplo_A_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_A_2.m"
        --8<-- "docs/apuntes/src/apA/ejemplo_A_2.m"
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

!!! warning "Errata del libro"
    (A.18), p. A-5, dice $c_{11} = (-1)^2 = \lvert\cdots\rvert$; debe decir $c_{11} = (-1)^2\lvert\cdots\rvert$, sin el segundo signo igual, porque el cofactor es el producto del signo por el menor; con el signo igual, $c_{11}$ y el menor valdrían 1.

Para 2 × 2 la fórmula se reduce a una regla breve: se intercambian los elementos de la diagonal, se cambia el signo de los otros dos y se divide por el determinante:

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
\tag{A.23}
$$

Para 3 × 3 hay que calcular los nueve cofactores, cada uno un determinante de 2 × 2 con su signo (ecuación (A.26) del libro), transponer y dividir por $\lvert\mathbf{A}\rvert = a_{11}c_{11} + a_{12}c_{12} + a_{13}c_{13}$ (A.27).
- **Ejemplo A.3 del libro** (pp. A-6–A-7): aplica la regla de 2 × 2 al sistema $2x_1 + 10x_2 = 2$, $-x_1 + 3x_2 = 7$.
  Con $\lvert\mathbf{A}\rvert = 2 \cdot 3 - 10(-1) = 16$, la inversa es $\frac{1}{16}\begin{bmatrix} 3 & -10 \\ 1 & 2 \end{bmatrix}$, y su producto por $\mathbf{B} = (2, 7)$ da $\frac{1}{16}(-64,\ 16)$, es decir $x_1 = -4$ y $x_2 = 1$.
  Se comprueba en las dos ecuaciones: $2(-4) + 10(1) = 2$ y $-(-4) + 3(1) = 7$.

??? example "Código del ejemplo A.3"

    === "Python"

        ```python title="ejemplo_A_3.py"
        --8<-- "docs/apuntes/src/apA/ejemplo_A_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_A_3.m"
        --8<-- "docs/apuntes/src/apA/ejemplo_A_3.m"
        ```

### Ejemplo A.4 del libro: inversa de 3 × 3 por cofactores

Se resuelve, con la inversa, el sistema

$$
\begin{bmatrix} 1 & 1 & 1 \\ -1 & 2 & 0 \\ 4 & 1 & -1 \end{bmatrix}
\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}
=
\begin{bmatrix} 5 \\ 9 \\ -2 \end{bmatrix}
$$

*Planteo.*
Se calculan los nueve cofactores, se transponen y se divide por el determinante; la verificación se hace por otro camino, eliminación gaussiana, que el libro no usa.

*Solución.*
Los cofactores, ordenados como en $\mathbf{A}$, y la adjunta:

$$
\mathbf{C} =
\begin{bmatrix} -2 & -1 & -9 \\ 2 & -5 & 3 \\ -2 & -1 & 3 \end{bmatrix},
\qquad
\operatorname{adj}\mathbf{A} = \mathbf{C}^{T} =
\begin{bmatrix} -2 & 2 & -2 \\ -1 & -5 & -1 \\ -9 & 3 & 3 \end{bmatrix}
$$

Por ejemplo, $c_{12} = -\begin{vmatrix} -1 & 0 \\ 4 & -1 \end{vmatrix} = -1$ y $c_{23} = -\begin{vmatrix} 1 & 1 \\ 4 & 1 \end{vmatrix} = 3$.
El segundo renglón de $\mathbf{A}$ tiene un cero, así que conviene desarrollar el determinante por él: $\lvert\mathbf{A}\rvert = (-1)(2) + (2)(-5) + (0)(3) = -12$.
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

??? example "Código del ejemplo A.4"

    === "Python"

        ```python title="ejemplo_A_4.py"
        --8<-- "docs/apuntes/src/apA/ejemplo_A_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_A_4.m"
        --8<-- "docs/apuntes/src/apA/ejemplo_A_4.m"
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
Si un pivote es cero o muy pequeño, se intercambian renglones (**pivoteo**); una $\mathbf{Y}_{\text{bus}}$ con diagonal dominante normalmente no lo necesita.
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
