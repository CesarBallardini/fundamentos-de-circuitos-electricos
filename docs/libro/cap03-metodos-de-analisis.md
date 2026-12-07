# Capítulo 3. Métodos de análisis

<!-- p. 81 (PDF 109) -->

> Nunca alguna gran obra se ha hecho de prisa. Lograr un gran descubrimiento científico, imprimir una
> excelente fotografía, escribir un poema inmortal, convertirse en ministro o en un general famoso: hacer
> cualquier gran logro requiere tiempo, paciencia y perseverancia. Estos logros se hacen gradualmente,
> “poco a poco”.
>
> — W. J. Wilmont Buxton

### Desarrollo de su carrera

**Carrera en electrónica**

Un área de aplicación para el análisis de circuitos eléctricos es la electrónica. El término *electrónica* se
usó originalmente para distinguir circuitos de muy bajos niveles de corriente. Esta distinción ya no procede,
puesto que los dispositivos semiconductores de energía eléctrica operan a niveles altos de corriente. Hoy la
electrónica se considera la ciencia del movimiento de cargas en un gas, en el vacío o en semiconductores. La
electrónica moderna implica transistores y circuitos transistorizados. Los primeros circuitos electrónicos se
ensamblaron a partir de componentes. Ahora muchos circuitos electrónicos se producen como circuitos
integrados, fabricados en un sustrato o pastilla semiconductor.

![Fotografía: un técnico revisa un tablero de circuitería electrónica.](img/cap03/img-p0109-1.png)

*Identificación de problemas de un tablero de circuitería electrónica.* © *Michael Rosenfeld/Getty Images*

Los circuitos electrónicos se aplican en muchas áreas, como automatización, transmisión, computación e
instrumentación. La variedad de los dispositivos que usan circuitos electrónicos es enorme y sólo está limitada
por la imaginación. Radio, televisión, computadoras y sistemas estereofónicos son apenas unos cuantos.

El ingeniero eléctrico usualmente desempeña diversas funciones y es probable que use, diseñe o construya
sistemas que incorporen alguna forma de circuitos electrónicos. Así, es esencial para el ingeniero eléctrico el
conocimiento de la operación y análisis de la electrónica. Ésta se ha convertido en una especialidad distinta a
otras disciplinas dentro de la ingeniería eléctrica. A causa de que el campo de la electrónica está en
permanente avance, un ingeniero electrónico debe actualizar sus conocimientos periódicamente. La mejor manera
de hacerlo es integrarse a una organización profesional como el Institute of Electrical and Electronics
Engineers (IEEE). Con más de 300 000 miembros, el IEEE es la mayor organización profesional del mundo. Sus
miembros se benefician enormemente de las numerosas revistas, publicaciones, actas e informes de conferencias y
simposios anualmente editados por el IEEE. Usted debería considerar la posibilidad de convertirse en miembro de
este instituto.

<!-- p. 82 (PDF 110) -->

## 3.1 Introducción

Ya comprendidas las leyes fundamentales de la teoría de circuitos (la ley de Ohm y las leyes de Kirchhoff), se
está listo para aplicarlas al desarrollo de dos eficaces técnicas de análisis de circuitos: el análisis nodal,
el cual se basa en una aplicación sistemática de la ley de corriente de Kirchhoff (LCK), y el análisis de lazo,
el cual se basa en una aplicación sistemática de la ley de tensión de Kirchhoff (LTK). Estas dos técnicas son
tan importantes que este capítulo debería considerarse el más relevante del libro. Por lo tanto, se debe prestar
detenida atención.

Con las dos técnicas por presentar en este capítulo, es posible analizar cualquier circuito lineal mediante la
obtención de un conjunto de ecuaciones simultáneas que después sean resueltas para obtener los valores
requeridos de corriente o tensión. Un método para la resolución de ecuaciones simultáneas implica la regla de
Cramer, la cual permite calcular las variables de circuito como un cociente de determinantes. Los ejemplos de
este capítulo ilustrarán este método; en el apéndice A también se resumen brevemente los aspectos esenciales que
el lector debe conocer para aplicar la regla de Cramer. Otro método para la resolución de ecuaciones simultáneas
es usar *MATLAB*, software de computación que se explica en el apéndice E.

En este capítulo se presentará asimismo el uso de *PSpice for Windows*, programa de software de computación
para la simulación de circuitos que se usará a lo largo del texto. Por último, se aplicarán las técnicas
aprendidas en este capítulo para analizar circuitos transistorizados.

## 3.2 Análisis nodal

> **Nota:** El análisis nodal también se conoce como *método de la tensión de nodo*.

El análisis nodal brinda un procedimiento general para el análisis de circuitos con el uso de tensiones de nodo
como variables de circuito. La elección de las tensiones de nodo en vez de tensiones de elemento como las
variables de circuito es conveniente y reduce el número de ecuaciones que deben resolverse en forma simultánea.

Para simplificar las cosas, en esta sección se supondrá que los circuitos no contienen fuentes de tensión.
Circuitos que contienen fuentes de tensión se analizarán en la siguiente sección.

En el *análisis nodal* interesa hallar las tensiones de nodo. Dado un circuito con $n$ nodos sin fuentes de
tensión, el análisis nodal del circuito implica los tres pasos siguientes.

> **Pasos para determinar las tensiones de los nodos:**
>
> 1. Seleccione un nodo como nodo de referencia. Asigne las tensiones $v_1, v_2, \dots, v_{n-1}$, a los
>    $n - 1$ nodos restantes. Las tensiones se asignan respecto al nodo de referencia.
> 2. Aplique la LCK a cada uno de los $n - 1$ nodos de no referencia. Use la ley de Ohm para expresar las
>    corrientes de rama en términos de tensiones de nodo.
> 3. Resuelva las ecuaciones simultáneas resultantes para obtener las tensiones de nodo desconocidos.

Ahora se explicarán y aplicarán estos tres pasos.

<!-- p. 83 (PDF 111) -->

El primer paso del análisis nodal es seleccionar un nodo como *nodo de referencia* o *de base*. El nodo de
referencia se llama comúnmente *tierra*, pues se supone que tiene potencial cero. El nodo de referencia se indica con cualquiera de los tres símbolos de la
figura 3.1. El tipo de tierra de la figura 3.1*b*) se llama *tierra de chasis* (*armazón*) y se usa en
dispositivos en los que la caja, recipiente o chasis actúa como punto de referencia para todos los circuitos.
Cuando el potencial de la tierra se usa como referencia, se emplea la *tierra física* de la figura 3.1*a*) o
*c*). Aquí se usará siempre el símbolo de la figura 3.1*b*).

> **Nota:** El número de nodos de no referencia es igual al número de ecuaciones independientes que se derivará.

Una vez seleccionado el nodo de referencia, se hacen designaciones de tensión a los nodos de no referencia.
Considérese, por ejemplo, el circuito de la figura 3.2*a*). El nodo 0 es el nodo de referencia ($v = 0$),
mientras que a los nodos 1 y 2 se les asignan las tensiones $v_1$ y $v_2$, respectivamente. Téngase en cuenta
que las tensiones de nodo se definen respecto al nodo de referencia. Como se ilustra en la figura 3.2*a*), cada
tensión de nodo es la elevación de la tensión respecto al nodo de referencia desde el nodo correspondiente
distinto de tierra, o simplemente la tensión de ese nodo respecto al nodo de referencia.

Como segundo paso, se aplica la LCK a cada nodo de no referencia en el circuito. Para no recargar de
información el mismo circuito, el circuito de la figura 3.2*a*), se ha redibujado en la figura 3.2*b*), donde
ahora se añaden $i_1$, $i_2$ e $i_3$, como las corrientes a través de los resistores $R_1$, $R_2$ y $R_3$,
respectivamente. En el nodo 1, la aplicación de la LCK produce

$$
I_1 = I_2 + i_1 + i_2 \tag{3.1}
$$

En el nodo 2,

$$
I_2 + i_2 = i_3 \tag{3.2}
$$

![Tres símbolos de nodo de referencia: flecha hacia abajo, tierra con líneas horizontales y tierra de chasis con trazos oblicuos.](img/cap03/fig-3-01.png)

*Figura 3.1* Símbolos comunes para indicar el nodo de referencia: *a*) tierra común, *b*) tierra, *c*) tierra
de chasis.

Ahora se aplica la ley de Ohm para expresar las corrientes desconocidas $i_1$, $i_2$ e $i_3$, en términos de
tensiones de nodo. La idea clave por tener en cuenta es que, puesto que la resistencia es un elemento pasivo,
por la convención pasiva de los signos la corriente siempre debe fluir de un potencial mayor a uno menor.

> **La corriente fluye de un potencial mayor a un potencial menor en un resistor.**

Este principio se puede expresar como

$$
i = \frac{v_\text{mayor} - v_\text{menor}}{R} \tag{3.3}
$$

Nótese que este principio concuerda con la manera en que se definió la resistencia en el capítulo 2 (véase
figura 2.1). Con esto presente, de la figura 3.2*b*) se obtiene,

$$
\begin{aligned}
i_1 &= \frac{v_1 - 0}{R_1} &\qquad \text{o} \qquad i_1 &= G_1 v_1 \\
i_2 &= \frac{v_1 - v_2}{R_2} &\qquad \text{o} \qquad i_2 &= G_2(v_1 - v_2) \\
i_3 &= \frac{v_1 - 0}{R_3} &\qquad \text{o} \qquad i_3 &= G_3 v_2
\end{aligned}
\tag{3.4}
$$

<!-- errata?: el libro escribe i_3 = (v_1 - 0)/R_3 y a la derecha i_3 = G_3 v_2; debería ser (v_2 - 0)/R_3 -->

La sustitución de la ecuación (3.4) en las ecuaciones (3.1) y (3.2) da, respectivamente,

$$
I_1 = I_2 + \frac{v_1}{R_1} + \frac{v_1 - v_2}{R_2} \tag{3.5}
$$

$$
I_2 + \frac{v_1 - v_2}{R_2} = \frac{v_2}{R_3} \tag{3.6}
$$

![Circuito con fuentes de corriente I1 e I2 y resistores R1, R2, R3: a) con tensiones de nodo v1, v2 y nodo de referencia 0; b) con las corrientes i1, i2, i3 rotuladas.](img/cap03/fig-3-02.png)

*Figura 3.2* Circuito usual para el análisis nodal.

<!-- p. 84 (PDF 112) -->

En términos de las conductancias, las ecuaciones (3.5) y (3.6) se convierten en

$$
I_1 = I_2 + G_1 v_1 + G_2(v_1 - v_2) \tag{3.7}
$$

$$
I_2 + G_2(v_1 - v_2) = G_3 v_2 \tag{3.8}
$$

> **Nota:** En el apéndice A se analiza la aplicación de la regla de Cramer.

El tercer paso del análisis nodal es determinar las tensiones de nodo. Si se aplica la LCK a los $n - 1$ nodos
de no referencia, se obtienen $n - 1$ ecuaciones simultáneas como las ecuaciones (3.5) y (3.6) o (3.7) y (3.8).
En el caso del circuito de la figura 3.2, se resuelven las ecuaciones (3.5) y (3.6) o (3.7) y (3.8) para obtener
las tensiones de nodo $v_1$ y $v_2$, usando cualquier método estándar, como el método de sustitución, el método
de eliminación, la regla de Cramer o la inversión de matrices. Para emplear alguno de los dos últimos métodos,
las ecuaciones simultáneas deben enunciarse en forma matricial. Por ejemplo, las ecuaciones (3.7) y (3.8)
pueden enunciarse en forma matricial como

$$
\begin{bmatrix} G_1 + G_2 & -G_2 \\ -G_2 & G_2 + G_3 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
= \begin{bmatrix} I_1 - I_2 \\ I_2 \end{bmatrix}
\tag{3.9}
$$

la cual puede resolverse para obtener $v_1$ y $v_2$. La ecuación 3.9 se generalizará en la sección 3.6. Las
ecuaciones simultáneas también pueden resolverse con calculadora o con paquetes de software como *MATLAB*,
*Mathcad*, *Maple* y *Quattro Pro*.

#### Ejemplo 3.1

Calcule las tensiones de nodo en el circuito que se muestra en la figura 3.3*a*).

![Circuito original del ejemplo 3.1: fuente de 5 A entre los nodos 1 y 2, resistor de 4 Ω entre ellos, 2 Ω y 6 Ω a tierra y fuente de 10 A.](img/cap03/fig-3-03a.png)

![Circuito del ejemplo 3.1 preparado para el análisis, con tensiones v1, v2 y corrientes i1 a i5.](img/cap03/fig-3-03b.png)

*Figura 3.3* Para el ejemplo 3.1: *a*) circuito original, *b*) circuito para análisis.

**Solución:**

Considérese la figura 3.3*b*), donde el circuito de la figura 3.3*a*) se ha preparado para el análisis nodal.
Nótese cómo se han seleccionado las corrientes para la aplicación de la LCK. Excepto por las ramas con fuentes
de corriente, la rotulación de las corrientes es arbitraria, pero coherente. (Por coherente entendemos que si,
por ejemplo, se supone que $i_2$ entra al resistor de $4\,\Omega$ por el lado izquierdo, $i_2$ debe salir de
ese resistor por el lado derecho.) Se selecciona el nodo de referencia y se determinan las tensiones de nodo
$v_1$ y $v_2$.

En el nodo 1, la aplicación de la LCK y de la ley de Ohm produce

$$
i_1 = i_2 + i_3 \quad \Rightarrow \quad 5 = \frac{v_1 - v_2}{4} + \frac{v_1 - 0}{2}
$$

Al multiplicar cada término de esta última ecuación por 4 se obtiene

$$
20 = v_1 - v_2 + 2v_1
$$

o sea

$$
3v_1 - v_2 = 20 \tag{3.1.1}
$$

En el nodo 2 se hace lo mismo y se obtiene

$$
i_2 + i_4 = i_1 + i_5 \quad \Rightarrow \quad \frac{v_1 - v_2}{4} + 10 = 5 + \frac{v_2 - 0}{6}
$$

La multiplicación de cada término por 12 produce

$$
3v_1 - 3v_2 + 120 = 60 + 2v_2
$$

o sea

$$
-3v_1 + 5v_2 = 60 \tag{3.1.2}
$$

<!-- p. 85 (PDF 113) -->

Ahora hay dos ecuaciones simultáneas, (3.1.1) y (3.1.2). Se pueden resolver con cualquier método para obtener
los valores de $v_1$ y $v_2$.

■ **MÉTODO 1** Si se aplica la técnica de eliminación, se suman las ecuaciones (3.1.1) y (3.1.2).

$$
4v_2 = 80 \quad \Rightarrow \quad v_2 = 20\,\text{V}
$$

La sustitución de $v_2 = 20$ en la ecuación (3.1.1) produce

$$
3v_1 - 20 = 20 \quad \Rightarrow \quad v_1 = \frac{40}{3} = 13.33\,\text{V}
$$

■ **MÉTODO 2** Si se aplica la regla de Cramer, se deben enunciar las ecuaciones (3.1.1) y (3.1.2) en forma
matricial, de esta manera:

$$
\begin{bmatrix} 3 & -1 \\ -3 & 5 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
= \begin{bmatrix} 20 \\ 60 \end{bmatrix}
\tag{3.1.3}
$$

La determinante de la matriz es

$$
\Delta = \begin{vmatrix} 3 & -1 \\ -3 & 5 \end{vmatrix} = 15 - 3 = 12
$$

Ahora se obtienen $v_1$ y $v_2$ de esta forma:

$$
\begin{aligned}
v_1 &= \frac{\Delta_1}{\Delta} = \frac{\begin{vmatrix} 20 & -1 \\ 60 & 5 \end{vmatrix}}{\Delta}
= \frac{100 + 60}{12} = 13.33\,\text{V} \\[4pt]
v_2 &= \frac{\Delta_2}{\Delta} = \frac{\begin{vmatrix} 3 & 20 \\ -3 & 60 \end{vmatrix}}{\Delta}
= \frac{180 + 60}{12} = 20\,\text{V}
\end{aligned}
$$

lo que da el mismo resultado que con el método de eliminación.

Si se necesitan las corrientes, se pueden calcular fácilmente a partir de los valores de las tensiones de nodo.

$$
\begin{aligned}
&i_1 = 5\,\text{A}, \qquad i_2 = \frac{v_1 - v_2}{4} = -1.6667\,\text{A}, \qquad i_3 = \frac{v_1}{2} = 6.666\,\text{A} \\
&i_4 = 10\,\text{A}, \qquad i_5 = \frac{v_2}{6} = 3.333\,\text{A}
\end{aligned}
$$

El hecho de que $i_2$ sea negativa indica que la corriente fluye en la dirección contraria a la supuesta.

#### Problema de práctica 3.1

Obtenga las tensiones de nodo en el circuito de la figura 3.4.

![Circuito del problema de práctica 3.1: fuente de 1 A, resistores de 2 Ω, 6 Ω y 7 Ω y fuente de 4 A, con nodos 1 y 2.](img/cap03/fig-3-04.png)

*Figura 3.4* Para el problema de práctica 3.1.

**Respuesta:** $v_1 = -2\,\text{V}$, $v_2 = -14\,\text{V}$.

<!-- p. 86 (PDF 114) -->

#### Ejemplo 3.2

Determine las tensiones en los nodos de la figura 3.5*a*).

**Solución:**

El circuito de este ejemplo tiene tres nodos de no referencia, a diferencia del ejemplo anterior, en el que
había dos nodos de no referencia. Se asignan tensiones a los tres nodos como se señala en la figura 3.5*b*) y se
rotulan las corrientes.

![Circuito original del ejemplo 3.2: fuente de 3 A, resistores de 2 Ω, 4 Ω, 8 Ω y 4 Ω, y fuente dependiente 2ix, con nodos 1, 2, 3 y 0.](img/cap03/fig-3-05a.png)

![Circuito del ejemplo 3.2 preparado para el análisis, con tensiones v1, v2, v3 y corrientes i1, i2, i3, ix.](img/cap03/fig-3-05b.png)

*Figura 3.5* Para el ejemplo 3.2: *a*) circuito original, *b*) circuito para análisis.

En el nodo 1,

$$
3 = i_1 + i_x \quad \Rightarrow \quad 3 = \frac{v_1 - v_3}{4} + \frac{v_1 - v_2}{2}
$$

Al multiplicar por 4 y reordenar los términos se obtiene

$$
3v_1 - 2v_2 - v_3 = 12 \tag{3.2.1}
$$

En el nodo 2,

$$
i_x = i_2 + i_3 \quad \Rightarrow \quad \frac{v_1 - v_2}{2} = \frac{v_2 - v_3}{8} + \frac{v_2 - 0}{4}
$$

Al multiplicar por 8 y reordenar los términos se obtienen

$$
-4v_1 + 7v_2 - v_3 = 0 \tag{3.2.2}
$$

En el nodo 3,

$$
i_1 + i_2 = 2i_x \quad \Rightarrow \quad \frac{v_1 - v_3}{4} + \frac{v_2 - v_3}{8} = \frac{2(v_1 - v_2)}{2}
$$

Al multiplicar por 8, reordenar los términos y dividir entre 3 se obtiene

$$
2v_1 - 3v_2 + v_3 = 0 \tag{3.2.3}
$$

Se tiene tres ecuaciones simultáneas por resolver para obtener las tensiones de nodo $v_1$, $v_2$ y $v_3$. Se
resolverán las ecuaciones de tres maneras.

■ **MÉTODO 1** Aplicando la técnica de eliminación, se suman las ecuaciones (3.2.1) y (3.2.3).

$$
5v_1 - 5v_2 = 12
$$

o sea

$$
v_1 - v_2 = \frac{12}{5} = 2.4 \tag{3.2.4}
$$

La suma de las ecuaciones (3.2.2) y (3.2.3) da por resultado

$$
-2v_1 + 4v_2 = 0 \quad \Rightarrow \quad v_1 = 2v_2 \tag{3.2.5}
$$

<!-- p. 87 (PDF 115) -->

La sustitución de la ecuación (3.2.5) en la ecuación (3.2.4) produce

$$
2v_2 - v_2 = 2.4 \quad \Rightarrow \quad v_2 = 2.4, \qquad v_1 = 2v_2 = 4.8\,\text{V}
$$

De la ecuación (3.2.3) se obtiene

$$
v_3 = 3v_2 - 2v_1 = 3v_2 - 4v_2 = -v_2 = -2.4\,\text{V}
$$

Así,

$$
v_1 = 4.8\,\text{V}, \qquad v_2 = 2.4\,\text{V} \qquad v_3 = -2.4\,\text{V}
$$

■ **MÉTODO 2** Para aplicar la regla de Cramer, se enuncian las ecuaciones (3.2.1) a (3.2.3) en forma
matricial.

$$
\begin{bmatrix} 3 & -2 & -1 \\ -4 & 7 & -1 \\ 2 & -3 & 1 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \end{bmatrix}
= \begin{bmatrix} 12 \\ 0 \\ 0 \end{bmatrix}
\tag{3.2.6}
$$

De esto se obtiene

$$
v_1 = \frac{\Delta_1}{\Delta}, \qquad v_2 = \frac{\Delta_2}{\Delta}, \qquad v_3 = \frac{\Delta_3}{\Delta}
$$

donde $\Delta$, $\Delta_1$, $\Delta_2$ y $\Delta_3$ son los determinantes por calcular, de la siguiente manera.
Como se explica en el apéndice A, para calcular el determinante de una matriz de 3 por 3, se repiten las dos
primeras hileras y se multiplica en forma cruzada.

$$
\begin{aligned}
\Delta &= \begin{vmatrix} 3 & -2 & -1 \\ -4 & 7 & -1 \\ 2 & -3 & 1 \end{vmatrix}
= \begin{array}{r|rrr|l}
 & 3 & -2 & -1 & \\
 & -4 & 7 & -1 & \\
 & 2 & -3 & 1 & \\
- & 3 & -2 & -1 & + \\
- & -4 & 7 & -1 & + \\
- & & & & +
\end{array} \\
&= 21 - 12 + 4 + 14 - 9 - 8 = 10
\end{aligned}
$$

De igual forma se obtiene

$$
\Delta_1 = \begin{array}{r|rrr|l}
 & 12 & -2 & -1 & \\
 & 0 & 7 & -1 & \\
 & 0 & -3 & 1 & \\
- & 12 & -2 & -1 & + \\
- & 0 & 7 & -1 & + \\
- & & & & +
\end{array} = 84 + 0 + 0 - 0 - 36 - 0 = 48
$$

$$
\Delta_2 = \begin{array}{r|rrr|l}
 & 3 & 12 & -1 & \\
 & -4 & 0 & -1 & \\
 & 2 & 0 & 1 & \\
- & 3 & 12 & -1 & + \\
- & -4 & 0 & -1 & + \\
- & & & & +
\end{array} = 0 + 0 - 24 - 0 - 0 + 48 = 24
$$

$$
\Delta_3 = \begin{array}{r|rrr|l}
 & 3 & -2 & 12 & \\
 & -4 & 7 & 0 & \\
 & 2 & -3 & 0 & \\
- & 3 & -2 & 12 & + \\
- & -4 & 7 & 0 & + \\
- & & & & +
\end{array} = 0 + 144 + 0 - 168 - 0 - 0 = -24
$$

<!-- p. 88 (PDF 116) -->

Así, se halla

$$
\begin{gathered}
v_1 = \frac{\Delta_1}{\Delta} = \frac{48}{10} = 4.8\,\text{V}, \qquad
v_2 = \frac{\Delta_2}{\Delta} = \frac{24}{10} = 2.4\,\text{V} \\[4pt]
v_3 = \frac{\Delta_3}{\Delta} = \frac{-24}{10} = -2.4\,\text{V}
\end{gathered}
$$

como se obtuvo con el método 1.

■ **MÉTODO 3** Ahora se usa *MATLAB* para resolver la matriz. La ecuación (3.2.6) puede escribirse como

$$
\mathbf{AV} = \mathbf{B} \quad \Rightarrow \quad \mathbf{V} = \mathbf{A}^{-1}\mathbf{B}
$$

donde $\mathbf{A}$ es la matriz cuadrada de 3 por 3, $\mathbf{B}$ es el vector de columna y $\mathbf{V}$ es el
vector de columna comprendido por $v_1$, $v_2$ y $v_3$ que se desea determinar. Se usa *MATLAB* para
determinar $\mathbf{V}$ como sigue:

```matlab
>>A = [3  -2  -1;  -4  7  -1;  2  -3  1];
>>B = [12  0  0]';
>>V = inv(A) * B
          4.800
    V =   2.4000
         -2.40000
```

Así, $v_1 = 4.8\,\text{V}$, $v_2 = 2.4\,\text{V}$ y $v_3 = -2.4\,\text{V}$, como se obtuvo anteriormente.

#### Problema de práctica 3.2

Halle las tensiones en los tres nodos de no referencia en el circuito de la figura 3.6.

![Circuito del problema de práctica 3.2: fuente de 10 A, resistores de 2 Ω, 3 Ω, 4 Ω y 6 Ω y fuente dependiente 4ix entre los nodos 2 y 3.](img/cap03/fig-3-06.png)

*Figura 3.6* Para el problema de práctica 3.2.

**Respuesta:** $v_1 = 80\,\text{V}$, $v_2 = -64\,\text{V}$, $v_3 = 156\,\text{V}$.

## 3.3 Análisis nodal con fuentes de tensión

Considérese ahora cómo fuentes de tensión afectan el análisis nodal. Se usará el circuito de la figura 3.7 para
efectos ilustrativos. Considérense las dos siguientes posibilidades.

■ **CASO 1** Si una fuente de tensión está conectada entre el nodo de referencia y un nodo de no referencia,
simplemente se fija la tensión en el nodo de no referencia como igual a la tensión de la fuente de tensión. En
la figura 3.7, por ejemplo,

$$
v_1 = 10\,\text{V} \tag{3.10}
$$

Así, el análisis se simplifica un poco por el conocimiento de la tensión en este nodo.

<!-- p. 89 (PDF 117) -->

■ **CASO 2** Si la fuente de tensión (dependiente o independiente) está conectada entre dos nodos de no
referencia, los dos nodos de no referencia forman un *nodo generalizado* o *supernodo*; se aplica tanto la LCK
como la LTK para determinar las tensiones de nodo.

![Circuito con fuente de 10 V, resistores de 2 Ω, 4 Ω, 8 Ω y 6 Ω y fuente de 5 V entre v2 y v3, encerrada con una línea punteada que marca el supernodo.](img/cap03/fig-3-07.png)

*Figura 3.7* Circuito con un supernodo.

> **Nota:** Un supernodo puede considerarse como una superficie cerrada que incluye a la fuente de tensión y
> sus dos nodos.

> **Un supernodo incluye a una fuente de tensión (dependiente o independiente) conectada entre dos nodos de no
> referencia y a cualesquiera elementos conectados en paralelo con ella.**

En la figura 3.7, los nodos 2 y 3 forman un supernodo. (Un supernodo puede estar formado por más de dos nodos.
Véase, por ejemplo, el circuito de la figura 3.14.) Un circuito con supernodos se analiza siguiendo los tres
mismos pasos mencionados en la sección anterior, salvo que a los supernodos se les trata de diferente manera.
¿Por qué? Porque un componente esencial del análisis nodal es la aplicación de la LCK, lo que requiere conocer
la corriente a través de cada elemento. Pero no hay manera de conocer con anticipación la corriente a través de
una fuente de tensión. Sin embargo, la LCK debe satisfacerse en un supernodo como en cualquier otro nodo. Así,
en el supernodo de la figura 3.7,

$$
i_1 + i_4 = i_2 + i_3 \tag{3.11a}
$$

o sea

$$
\frac{v_1 - v_2}{2} + \frac{v_1 - v_3}{4} = \frac{v_2 - 0}{8} + \frac{v_3 - 0}{6} \tag{3.11b}
$$

Para aplicar la ley de tensión de Kirchhoff al supernodo de la figura 3.7, se redibuja el circuito como se
muestra en la figura 3.8. Al recorrer el lazo en el sentido de las manecillas del reloj

$$
-v_2 + 5 + v_3 = 0 \quad \Rightarrow \quad v_2 - v_3 = 5 \tag{3.12}
$$

![Lazo de la LTK sobre el supernodo: fuente de 5 V entre v2 y v3, con flecha circular en sentido horario.](img/cap03/fig-3-08.png)

*Figura 3.8* Aplicación de la LTK a un supernodo.

De las ecuaciones (3.10), (3.11b) y (3.12) se obtienen las tensiones de nodo.

Cabe reparar en las siguientes propiedades de un supernodo:

1. La fuente de tensión dentro del supernodo aporta una ecuación de restricción necesaria para determinar las
   tensiones de nodo.
2. Un supernodo no tiene tensión propia.
3. Un supernodo requiere la aplicación tanto de la LCK como de la LTK.

<!-- p. 90 (PDF 118) -->

#### Ejemplo 3.3

En relación con el circuito que se muestra en la figura 3.9, halle las tensiones de nodo.

![Circuito del ejemplo 3.3: fuentes de 2 A y 7 A, resistores de 2 Ω y 4 Ω, y fuente de 2 V entre v1 y v2 con un resistor de 10 Ω en paralelo.](img/cap03/fig-3-09.png)

*Figura 3.9* Para el ejemplo 3.3.

**Solución:**

El supernodo contiene la fuente de 2 V, los nodos 1 y 2 y el resistor de $10\,\Omega$. La aplicación de la LCK
al supernodo como se indica en la figura 3.10*a*) da

$$
2 = i_1 + i_2 + 7
$$

Al expresar $i_1$ e $I_2$ en términos de las tensiones de nodo,

<!-- errata?: el libro escribe "I_2" (mayúscula); se refiere a la corriente i_2 -->

$$
2 = \frac{v_1 - 0}{2} + \frac{v_2 - 0}{4} + 7 \quad \Rightarrow \quad 8 = 2v_1 + v_2 + 28
$$

o sea

$$
v_2 = -20 - 2v_1 \tag{3.3.1}
$$

Para obtener la relación entre $v_1$ y $v_2$, se aplica la LTK al circuito de la figura 3.10*b*). Al recorrer
el lazo se obtiene

$$
-v_1 - 2 + v_2 = 7 \quad \Rightarrow \quad v_2 = v_1 + 2 \tag{3.3.2}
$$

<!-- errata?: el libro escribe "-v_1 - 2 + v_2 = 7"; de la LTK resulta "= 0", como confirma v_2 = v_1 + 2 -->

A partir de las ecuaciones (3.3.1) y (3.3.2) se escribe

$$
v_2 = v_1 + 2 = -20 - 2v_1
$$

o sea

$$
3v_1 = -22 \quad \Rightarrow \quad v_1 = -7.333\,\text{V}
$$

y $v_2 = v_1 + 2 = -5.333\,\text{V}$. Nótese que el resistor de $10\,\Omega$ no hace ninguna diferencia, porque
está conectado a través del supernodo.

![LCK al supernodo del ejemplo 3.3: fuentes de 2 A y 7 A, resistores de 2 Ω y 4 Ω y corrientes i1, i2.](img/cap03/fig-3-10a.png)

![LTK al lazo del ejemplo 3.3: fuente de 2 V entre los nodos 1 y 2, con tensiones v1 y v2 y flecha de recorrido.](img/cap03/fig-3-10b.png)

*Figura 3.10* Aplicación de: *a*) la LCK al supernodo, *b*) la LTK al lazo.

#### Problema de práctica 3.3

Halle $v$ e $i$ en el circuito de la figura 3.11.

![Circuito del problema de práctica 3.3: fuente de 7 V, resistores de 4 Ω, 3 Ω, 2 Ω y 6 Ω y fuente de 3 V; v sobre el resistor de 3 Ω e i por el de 2 Ω.](img/cap03/fig-3-11.png)

*Figura 3.11* Para el problema de práctica 3.3.

**Respuesta:** $-0.2\,\text{V}$, $1.4\,\text{A}$.

<!-- p. 91 (PDF 119) -->

#### Ejemplo 3.4

Halle las tensiones de nodo en el circuito de la figura 3.12.

![Circuito del ejemplo 3.4: fuente de 20 V entre los nodos 1 y 2, fuente dependiente 3vx entre los nodos 3 y 4, fuente de 10 A y resistores de 2 Ω, 3 Ω, 6 Ω, 4 Ω y 1 Ω; dos supernodos en línea punteada.](img/cap03/fig-3-12.png)

*Figura 3.12* Para el ejemplo 3.4.

**Solución:**

Los nodos 1 y 2 forman un supernodo, lo mismo que los nodos 3 y 4. Se aplica la LCK a los dos supernodos como
en la figura 3.13*a*). En el supernodo 1-2,

$$
i_3 + 10 = i_1 + i_2
$$

Al expresar esto en términos de las tensiones de nodo,

$$
\frac{v_3 - v_2}{6} + 10 = \frac{v_1 - v_4}{3} + \frac{v_1}{2}
$$

o sea

$$
5v_1 + v_2 - v_3 - 2v_4 = 60 \tag{3.4.1}
$$

En el supernodo 3-4,

$$
i_1 = i_3 + i_4 + i_5 \quad \Rightarrow \quad \frac{v_1 - v_4}{3} = \frac{v_3 - v_2}{6} + \frac{v_4}{1} + \frac{v_3}{4}
$$

o sea

$$
4v_1 + 2v_2 - 5v_3 - 16v_4 = 0 \tag{3.4.2}
$$

![LCK a los dos supernodos del ejemplo 3.4, con tensiones v1 a v4 y corrientes i1 a i5.](img/cap03/fig-3-13a.png)

![LTK a los lazos 1, 2 y 3 del ejemplo 3.4, con las tensiones v1 a v4 y la corriente i3.](img/cap03/fig-3-13b.png)

*Figura 3.13* Aplicación de: *a*) la LCK a los dos supernodos, *b*) la LTK a los lazos.

<!-- p. 92 (PDF 120) -->

Ahora se aplica la LTK a las ramas que implican a las fuentes de tensión como se muestra en la figura
3.13*b*). En cuanto al lazo 1,

$$
-v_1 + 20 + v_2 = 0 \quad \Rightarrow \quad v_1 - v_2 = 20 \tag{3.4.3}
$$

En cuanto al lazo 2,

$$
-v_3 + 3v_x + v_4 = 0
$$

Pero $v_x = v_1 - v_4$, así que

$$
3v_1 - v_3 + 2v_4 = 0 \tag{3.4.4}
$$

En cuanto al lazo 3,

$$
v_x - 3v_x + 6i_3 - 20 = 0
$$

Pero $6i_3 = v_3 - v_2$ y $v_x = v_1 - v_4$. Por lo tanto,

$$
-2v_1 - v_2 + v_3 + 2v_4 = 20 \tag{3.4.5}
$$

Se necesitan cuatro tensiones de nodo, $v_1$, $v_2$, $v_3$ y $v_4$, y para hallarlas sólo se requieren cuatro
de las cinco ecuaciones (3.4.1) a (3.4.5). Aunque la quinta ecuación es redundante, puede utilizarse para
comprobar resultados. Se pueden resolver las ecuaciones (3.4.1) a (3.4.4) directamente usando *MATLAB*. Se puede
eliminar una tensión de nodo para resolver tres ecuaciones simultáneas en vez de cuatro. Con base en la ecuación
(3.4.3), $v_2 = v_1$. La sustitución de esto en las ecuaciones (3.4.1) y (3.4.2), respectivamente, da por
resultado

<!-- errata?: el libro escribe "v_2 = v_1"; de la ecuación (3.4.3) resulta v_2 = v_1 - 20 -->

$$
6v_1 - v_3 - 2v_4 = 80 \tag{3.4.6}
$$

y

$$
6v_1 - 5v_3 - 16v_4 = 40 \tag{3.4.7}
$$

Las ecuaciones (3.4.4), (3.4.6) y (3.4.7) pueden enunciarse en forma matricial como

$$
\begin{bmatrix} 3 & -1 & -2 \\ 6 & -1 & -2 \\ 6 & -5 & -16 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_3 \\ v_4 \end{bmatrix}
= \begin{bmatrix} 0 \\ 80 \\ 40 \end{bmatrix}
$$

La aplicación de la regla de Cramer da como resultado

$$
\begin{aligned}
\Delta &= \begin{vmatrix} 3 & -1 & -2 \\ 6 & -1 & -2 \\ 6 & -5 & -16 \end{vmatrix} = -18, &\qquad
\Delta_1 &= \begin{vmatrix} 0 & -1 & -2 \\ 80 & -1 & -2 \\ 40 & -5 & -16 \end{vmatrix} = -480 \\[6pt]
\Delta_3 &= \begin{vmatrix} 3 & 0 & -2 \\ 6 & 80 & -2 \\ 6 & 40 & -16 \end{vmatrix} = -3\,120, &\qquad
\Delta_4 &= \begin{vmatrix} 3 & -1 & 0 \\ 6 & -1 & 80 \\ 6 & -5 & 40 \end{vmatrix} = 840
\end{aligned}
$$

Así, se obtienen las tensiones de nodo de esta forma:

$$
\begin{gathered}
v_1 = \frac{\Delta_1}{\Delta} = \frac{-480}{-18} = 26.67\,\text{V}, \qquad
v_3 = \frac{\Delta_3}{\Delta} = \frac{-3\,120}{-18} = 173.33\,\text{V} \\[4pt]
v_4 = \frac{\Delta_4}{\Delta} = \frac{840}{-18} = -46.67\,\text{V}
\end{gathered}
$$

y $v_2 = v_1 - 20 = 6.667\,\text{V}$. No se ha usado la ecuación (3.4.5); aunque puede recurrir a ella para
comprobar los resultados.

<!-- p. 93 (PDF 121) -->

#### Problema de práctica 3.4

Halle $v_1$, $v_2$ y $v_3$ en el circuito de la figura 3.14 aplicando el análisis nodal.

![Circuito del problema de práctica 3.4: fuente de 10 V entre v1 y v2, fuente dependiente 5i entre v2 y v3, resistores de 2 Ω, 4 Ω, 3 Ω y 6 Ω.](img/cap03/fig-3-14.png)

*Figura 3.14* Para el problema de práctica 3.4.

**Respuesta:** $v_1 = 3.043\,\text{V}$, $v_2 = -6.956\,\text{V}$, $v_3 = 0.6522\,\text{V}$.

## 3.4 Análisis de lazo

> **Nota:** El análisis de lazo también se conoce como *análisis de lazo* o *método de la corriente de lazo*.

<!-- errata?: la nota repite "análisis de lazo"; el término alternativo sería "análisis de malla" -->

El análisis de lazo brinda otro procedimiento general para el análisis de circuitos, con el uso de corrientes de
lazo como las variables de circuito. Emplear corrientes de lazo en vez de corrientes de elemento como variables
de circuito es conveniente y reduce el número de ecuaciones que deben resolverse en forma simultánea.
Recuérdese que un lazo es una trayectoria cerrada que no pasa más de una vez por un nodo. Una malla es un lazo
que no contiene ningún otro lazo dentro de él.

En el análisis nodal se aplica la LCK para hallar las tensiones desconocidas en un circuito dado, mientras que en
el análisis de lazo se aplica la LTK para hallar las corrientes desconocidas. El análisis de lazo no es tan
general como el nodal, porque sólo es aplicable a un circuito con disposición *plana*. Un circuito de este tipo
es aquel que puede dibujarse en un plano sin ramas cruzadas; de lo contrario, *no es de disposición plana*. Un
circuito puede tener ramas cruzadas y ser de disposición plana de todos modos si es posible volver a dibujarlo
sin ramas que se cruzan. Por ejemplo, el circuito de la figura 3.15*a*) tiene dos ramas que se cruzan, pero
puede volver a dibujarse como en la figura 3.15*b*). Así, el circuito de la figura 3.15*a*) es de disposición
plana. En cambio, el circuito de la figura 3.16 no es de disposición plana, porque no hay manera de volver a
dibujarlo y de evitar el cruce de ramas. Los circuitos que no son de disposición plana pueden manejarse con el
análisis nodal, pero no se considerarán en este texto.

![Circuito de disposición plana dibujado con dos ramas que se cruzan (resistores de 1 Ω a 8 Ω y fuente de 1 A).](img/cap03/fig-3-15a.png)

![El mismo circuito redibujado sin ramas que se cruzan.](img/cap03/fig-3-15b.png)

*Figura 3.15* *a*) Circuito con disposición plana con ramas que se cruzan, *b*) el mismo circuito dibujado de
nuevo sin ramas que se cruzan.

![Circuito tridimensional con fuente de 5 A y resistores de 1 Ω a 13 Ω que no puede dibujarse sin cruces.](img/cap03/fig-3-16.png)

*Figura 3.16* Circuito sin disposición plana.

Para comprender el análisis de lazo, es necesario explicar más lo que se entiende por malla.

> **Una malla es un lazo que no contiene algún otro lazo dentro de ella.**

<!-- p. 94 (PDF 122) -->

![Circuito con dos mallas: fuentes V1 y V2, resistores R1, R2, R3, nodos a a f, corrientes de rama I1, I2, I3 y corrientes de malla i1, i2.](img/cap03/fig-3-17.png)

*Figura 3.17* Circuito con dos mallas.

En la figura 3.17, por ejemplo, las trayectorias *abefa* y *bcdeb* son mallas, pero la trayectoria *abcdefa* no es
una malla. La corriente a través de una malla se conoce como *corriente de malla*. En el análisis de malla
interesa aplicar la LTK para hallar las corrientes de malla en un circuito dado.

> **Nota:** Aunque la trayectoria *abcdefa* es un lazo y no una malla, se sigue cumpliendo la LTK. Ésta es la
> razón del uso indistinto de los términos *análisis de lazo* y *análisis de malla* para designar lo mismo.

En esta sección se aplica el análisis de lazo a circuitos planares que no contienen fuentes de corriente. En las
siguientes secciones se considerarán circuitos con fuentes de corriente. En el análisis de lazo de un circuito
con $n$ lazos se dan los tres siguientes pasos:

> **Pasos para determinar las corrientes de lazo:**
>
> 1. Asigne las corrientes de lazo $i_1, i_2, \dots, i_n$ a los $n$ lazos.
> 2. Aplique la LTK a cada uno de los $n$ lazos. Use la ley de Ohm para expresar las tensiones en términos de
>    las corrientes de lazo.
> 3. Resuelva las $n$ ecuaciones simultáneas resultantes para obtener las corrientes de lazo.

> **Nota:** La dirección de la corriente de lazo es arbitraria (en el sentido de las manecillas del reloj o en
> el sentido contrario) y no afecta la validez de la solución.

Para ilustrar estos pasos, considérese el circuito de la figura 3.17. El primer paso requiere asignar las
corrientes de lazo $i_1$ e $i_2$ a los lazos 1 y 2. Aunque una corriente de lazo puede asignarse a cada lazo en
una dirección arbitraria, por convención se supone que cada corriente de lazo fluye en la dirección de las
manecillas del reloj.

Como segundo paso, se aplica la LTK a cada lazo. De la aplicación de la LTK al lazo 1 se obtiene

$$
-V_1 + R_1 i_1 + R_3(i_1 - i_2) = 0
$$

o sea

$$
(R_1 + R_3)i_1 - R_3 i_2 = V_1 \tag{3.13}
$$

En el caso del lazo 2, la aplicación de la LTK produce

$$
R_2 i_2 + V_2 + R_3(i_2 - i_1) = 0
$$

o

$$
-R_3 i_1 + (R_2 + R_3)i_2 = -V_2 \tag{3.14}
$$

> **Nota:** Este atajo no se aplicará si una corriente de lazo se supone que va en la dirección de las
> manecillas del reloj y la otra se considera en sentido contrario, aunque esto es permisible.

Adviértase en la ecuación (3.13) que el coeficiente de $i_1$ es la suma de las resistencias en la primera malla,
mientras que el coeficiente de $i_2$ es el negativo de la resistencia común a los lazos 1 y 2. Obsérvese ahora
que lo mismo puede decirse de la ecuación (3.14). Esto puede servir como atajo para escribir las ecuaciones de
lazo. Esta idea se explotará en la sección 3.6.

<!-- p. 95 (PDF 123) -->

El tercer paso consiste en resolver respecto a las corrientes de malla. El arreglo de las ecuaciones (3.13) y
(3.14) en forma de matriz genera

$$
\begin{bmatrix} R_1 + R_3 & -R_3 \\ -R_3 & R_2 + R_3 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
= \begin{bmatrix} V_1 \\ -V_2 \end{bmatrix}
\tag{3.15}
$$

la cual puede resolverse para obtener las corrientes de lazo $i_1$ e $i_2$. Hay libertad de usar cualquier
técnica para resolver las ecuaciones simultáneas. De acuerdo con la ecuación (2.12), si un circuito tiene $n$
nodos, $b$ ramas y $l$ lazos independientes, entonces $l = b - n + 1$. Así, $l$ ecuaciones simultáneas
independientes se requieren para resolver el circuito con el uso del análisis de lazo.

Nótese que las corrientes de rama son diferentes a las corrientes de lazo a menos que el lazo esté aislado. Para
distinguir entre esos dos tipos de corrientes, se usa $i$ para una corriente de lazo e $I$ para una corriente de
rama. Los elementos de corriente $I_1$, $I_2$ e $I_3$ son sumas algebraicas de las corrientes de lazo. En la
figura 3.17 es evidente que

$$
I_1 = i_1, \qquad I_2 = i_2, \qquad I_3 = i_1 - i_2 \tag{3.16}
$$

#### Ejemplo 3.5

En relación con el circuito de la figura 3.18, halle las corrientes de rama $I_1$, $I_2$ e $I_3$ aplicando el
análisis de malla.

![Circuito del ejemplo 3.5: fuente de 15 V, resistores de 5 Ω, 10 Ω, 6 Ω y 4 Ω, fuente de 10 V en la rama central y corrientes de malla i1, i2.](img/cap03/fig-3-18.png)

*Figura 3.18* Para el ejemplo 3.5.

**Solución:**

Primero se obtienen las corrientes de lazo aplicando la LTK. En cuanto al lazo 1,

$$
-15 + 5i_1 + 10(i_1 - i_2) + 10 = 0
$$

o sea

$$
3i_1 - 2i_2 = 1 \tag{3.5.1}
$$

En cuanto al lazo 2,

$$
6i_2 + 4i_2 + 10(i_2 - i_1) - 10 = 0
$$

o sea

$$
i_1 = 2i_2 - 1 \tag{3.5.2}
$$

■ **MÉTODO 1** Siguiendo el método de sustitución, se sustituye la ecuación (3.5.2) en la ecuación (3.5.1) y se
escribe

$$
6i_2 - 3 - 2i_2 = 1 \quad \Rightarrow \quad i_2 = 1\,\text{A}
$$

Con base en la ecuación (3.5.2), $i_1 = 2i_2 - 1 = 2 - 1 = 1\,\text{A}$. Así,

$$
I_1 = i_1 = 1\,\text{A}, \qquad I_2 = i_2 = 1\,\text{A}, \qquad I_3 = i_1 - i_2 = 0
$$

■ **MÉTODO 2** Para aplicar la regla de Cramer, se enuncian las ecuaciones (3.5.1) y (3.5.2) en forma de matriz
como

$$
\begin{bmatrix} 3 & -2 \\ -1 & 2 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
= \begin{bmatrix} 1 \\ 1 \end{bmatrix}
$$

<!-- p. 96 (PDF 124) -->

Se obtienen los determinantes,

$$
\begin{gathered}
\Delta = \begin{vmatrix} 3 & -2 \\ -1 & 2 \end{vmatrix} = 6 - 2 = 4 \\[4pt]
\Delta_1 = \begin{vmatrix} 1 & -2 \\ 1 & 2 \end{vmatrix} = 2 + 2 = 4, \qquad
\Delta_2 = \begin{vmatrix} 3 & 1 \\ -1 & 1 \end{vmatrix} = 3 + 1 = 4
\end{gathered}
$$

Así,

$$
i_1 = \frac{\Delta_1}{\Delta} = 1\,\text{A}, \qquad i_2 = \frac{\Delta_2}{\Delta} = 1\,\text{A}
$$

como antes.

#### Problema de práctica 3.5

Calcule las corrientes de malla $i_1$ e $i_2$ en el circuito de la figura 3.19.

![Circuito del problema de práctica 3.5: fuentes de 12 V y 8 V, resistores de 2 Ω, 9 Ω, 12 Ω, 4 Ω y 3 Ω, corrientes de malla i1 e i2.](img/cap03/fig-3-19.png)

*Figura 3.19* Para el problema de práctica 3.5.

**Respuesta:** $i_1 = \frac{2}{3}\,\text{A}$, $i_2 = 0\,\text{A}$.

#### Ejemplo 3.6

Aplique el análisis de malla para hallar la corriente $I_o$ en el circuito de la figura 3.20.

![Circuito del ejemplo 3.6: fuente de 24 V, resistores de 10 Ω, 12 Ω, 24 Ω y 4 Ω, fuente dependiente 4Io, nodo A y corrientes de malla i1, i2, i3.](img/cap03/fig-3-20.png)

*Figura 3.20* Para el ejemplo 3.6.

**Solución:**

Se aplica la LTK a cada uno de los tres lazos. En cuanto al lazo 1,

$$
-24 + 10(i_1 - i_2) + 12(i_1 - i_3) = 0
$$

o sea

$$
11i_1 - 5i_2 - 6i_3 = 12 \tag{3.6.1}
$$

Para el lazo 2,

$$
24i_2 + 4(i_2 - i_3) + 10(i_2 - i_1) = 0
$$

o sea

$$
-5i_1 + 19i_2 - 2i_3 = 0 \tag{3.6.2}
$$

Para el lazo 3,

$$
4I_o + 12(i_3 - i_1) + 4(i_3 - i_2) = 0
$$

<!-- p. 97 (PDF 125) -->

Pero en el nodo A, $I_o \; i_1 - i_2$, así que

<!-- errata?: falta el signo igual: I_o = i_1 - i_2 -->

$$
4(i_1 - i_2) + 12(i_3 - i_1) + 4(i_3 - i_2) = 0
$$

o sea

$$
-i_1 - i_2 + 2i_3 = 0 \tag{3.6.3}
$$

En forma de matriz, las ecuaciones (3.6.1) a (3.6.3) se convierten en

$$
\begin{bmatrix} 11 & -5 & -6 \\ -5 & 19 & -2 \\ -1 & -1 & 2 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix}
= \begin{bmatrix} 12 \\ 0 \\ 0 \end{bmatrix}
$$

Los determinantes se obtienen de este modo:

$$
\begin{aligned}
\Delta &= \begin{array}{r|rrr|l}
 & 11 & -5 & -6 & \\
 & -5 & 19 & -2 & \\
 & -1 & -1 & 2 & \\
- & 11 & -5 & -6 & + \\
- & -5 & 19 & -2 & + \\
- & & & & +
\end{array} \\
&= 418 - 30 - 10 - 114 - 22 - 50 = 192
\end{aligned}
$$

$$
\Delta_1 = \begin{array}{r|rrr|l}
 & 12 & -5 & -6 & \\
 & 0 & 19 & -2 & \\
 & 0 & -1 & 2 & \\
- & 12 & -5 & -6 & + \\
- & 0 & 19 & -2 & + \\
- & & & & +
\end{array} = 456 - 24 = 432
$$

$$
\Delta_2 = \begin{array}{r|rrr|l}
 & 11 & 12 & -6 & \\
 & -5 & 0 & -2 & \\
 & -1 & 0 & 2 & \\
- & 11 & 12 & -6 & + \\
- & -5 & 0 & -2 & + \\
- & & & & +
\end{array} = 24 + 120 = 144
$$

$$
\Delta_3 = \begin{array}{r|rrr|l}
 & 11 & -5 & 12 & \\
 & -5 & 19 & 0 & \\
 & -1 & -1 & 0 & \\
- & 11 & -5 & 12 & + \\
- & -5 & 19 & 0 & + \\
- & & & & +
\end{array} = 60 + 228 = 288
$$

Se calculan las corrientes de lazo aplicando la regla de Cramer de esta manera:

$$
\begin{gathered}
i_1 = \frac{\Delta_1}{\Delta} = \frac{432}{192} = 2.25\,\text{A}, \qquad
i_2 = \frac{\Delta_2}{\Delta} = \frac{144}{192} = 0.75\,\text{A} \\[4pt]
i_3 = \frac{\Delta_3}{\Delta} = \frac{288}{192} = 1.5\,\text{A}
\end{gathered}
$$

Así, $I_o = i_1 - i_2 = 1.5\,\text{A}$.

<!-- p. 98 (PDF 126) -->

#### Problema de práctica 3.6

Aplicando el análisis de lazo, halle $I_o$ en el circuito de la figura 3.21.

![Circuito del problema de práctica 3.6: fuente de 20 V, resistores de 4 Ω, 8 Ω, 2 Ω y 6 Ω, fuente dependiente 10io y corrientes de malla i1, i2, i3.](img/cap03/fig-3-21.png)

*Figura 3.21* Para el problema de práctica 3.6.

**Respuesta:** $-5\,\text{A}$.

## 3.5 Análisis de lazo con fuentes de corriente

Aplicar el análisis de lazo a circuitos que contienen fuentes de corriente (dependientes o independientes) puede
parecer complicado. Pero en realidad es mucho más fácil que lo visto en la sección anterior, porque la presencia
de las fuentes de corriente reduce el número de ecuaciones. Considérense los dos posibles casos siguientes.

■ **CASO 1** Cuando existe una fuente de corriente sólo en un lazo: considérese el circuito de la figura 3.22,
por ejemplo. Se establece $i_2 = -5\,\text{A}$ y se escribe una ecuación de lazo para el otro lazo en la forma
acostumbrada; esto es,

$$
-10 + 4i_1 + 6(i_1 - i_2) = 0 \quad \Rightarrow \quad i_1 = -2\,\text{A} \tag{3.17}
$$

![Circuito con fuente de 10 V, resistores de 4 Ω, 6 Ω y 3 Ω y fuente de corriente de 5 A en la malla de la derecha.](img/cap03/fig-3-22.png)

*Figura 3.22* Circuito con una fuente de corriente.

■ **CASO 2** Cuando existe una fuente de corriente entre dos lazos: considérese el circuito de la figura
3.23*a*), por ejemplo. Se crea un *superlazo* excluyendo la fuente de corriente y cualesquiera elementos
conectados en serie con éste, como se advierte en la figura 3.23*b*). Así,

> **Se obtiene un superlazo cuando dos lazos tienen una fuente de corriente (dependiente o independiente) en
> común.**

![Dos lazos con una fuente de 6 A en común (en serie con 2 Ω), fuente de 20 V y resistores de 6 Ω, 10 Ω y 4 Ω; se marcan los elementos que se excluyen.](img/cap03/fig-3-23a.png)

![Superlazo formado al excluir la fuente de corriente: fuente de 20 V y resistores de 6 Ω, 10 Ω y 4 Ω.](img/cap03/fig-3-23b.png)

*Figura 3.23* *a*) Dos lazos con una fuente de corriente en común, *b*) un superlazo, creado al excluir la fuente
de corriente.

Como se muestra en la figura 3.23*b*), se crea un superlazo como resultado de la periferia de los dos lazos y se
trata de diferente manera. (Si un circuito tiene dos o más superlazos que se intersectan, deben combinarse para
formar un superlazo más grande.) ¿Por qué se trata de manera diferente al superlazo? Porque en el análisis de
lazo se aplica la LTK, lo cual requiere que se conozca la tensión en cada rama, y no se conoce con anticipación
la tensión en la fuente de corriente. Sin embargo, un superlazo debe satisfacer la LTK como cualquier otro lazo.
En consecuencia, la aplicación de la LTK al superlazo de la figura 3.23*b*) produce

$$
-20 + 6i_1 + 10i_2 + 4i_2 = 0
$$

<!-- p. 99 (PDF 127) -->

o sea

$$
6i_1 + 14i_2 = 20 \tag{3.18}
$$

Se aplica la LCK a un nodo de la rama donde se intersecan los dos lazos. La aplicación de la LCK al nodo 0 de
la figura 3.23*a*) da como resultado

$$
i_2 = i_1 + 6 \tag{3.19}
$$

Al resolver las ecuaciones (3.18) y (3.19) se obtiene

$$
i_1 = -3.2\,\text{A}, \qquad i_2 = 2.8\,\text{A} \tag{3.20}
$$

Se observan las siguientes propiedades de un superlazo:

1. La fuente de corriente en el superlazo aporta la ecuación de restricción necesaria para determinar las
   corrientes de lazo.
2. Un superlazo no tiene corriente propia.
3. Un superlazo requiere la aplicación tanto de la LTK como de la LCK.

#### Ejemplo 3.7

Para el circuito de la figura 3.24, halle $i_1$ a $i_4$ aplicando el análisis de lazo.

![Circuito del ejemplo 3.7: fuente de 5 A entre los lazos 1 y 2 (nodo P), fuente dependiente 3Io entre los lazos 2 y 3 (nodo Q), resistores de 2 Ω, 4 Ω, 6 Ω, 8 Ω y 2 Ω, fuente de 10 V; el superlazo se marca con línea punteada.](img/cap03/fig-3-24.png)

*Figura 3.24* Para el ejemplo 3.7.

**Solución:**

Nótese que los lazos 1 y 2 forman un superlazo, ya que tienen una fuente de corriente independiente en común.
Asimismo, los lazos 2 y 3 forman otro superlazo, porque tienen una fuente de corriente dependiente en común. Los
dos superlazos se intersectan y forman un superlazo más grande, como se indica. Al aplicar la LTK al superlazo
más grande,

$$
2i_1 + 4i_3 + 8(i_3 - i_4) + 6i_2 = 0
$$

o sea

$$
i_1 + 3i_2 + 6i_3 - 4i_4 = 0 \tag{3.7.1}
$$

Para la fuente de corriente independiente, se aplica la LCK en nodo $P$:

$$
i_2 = i_1 + 5 \tag{3.7.2}
$$

Para la fuente de corriente dependiente, se aplica la LCK en nodo $Q$:

$$
i_2 = i_3 + 3I_o
$$

<!-- p. 100 (PDF 128) -->

Pero $i_o = -i_4$, así que

<!-- errata?: el libro escribe "i_o" (minúscula); en la figura y en la ecuación anterior es I_o -->

$$
i_2 = i_3 - 3i_4 \tag{3.7.3}
$$

Al aplicar la LTK al lazo 4,

$$
2i_4 + 8(i_4 - i_3) + 10 = 0
$$

o sea

$$
5i_4 - 4i_3 = -5 \tag{3.7.4}
$$

Con base en las ecuaciones (3.7.1) a (3.7.4),

$$
i_1 = -7.5\,\text{A}, \qquad i_2 = -2.5\,\text{A}, \qquad i_3 = 3.93\,\text{A}, \qquad i_4 = 2.143\,\text{A}
$$

#### Problema de práctica 3.7

Aplique el análisis de lazo para determinar $i_1$, $i_2$ e $i_3$ en la figura 3.25.

![Circuito del problema de práctica 3.7: fuente de 6 V, fuente de corriente de 3 A, resistores de 2 Ω, 2 Ω, 4 Ω, 1 Ω y 8 Ω y corrientes de lazo i1, i2, i3.](img/cap03/fig-3-25.png)

*Figura 3.25* Para el problema de práctica 3.7.

**Respuesta:** $i_1 = 3.474\,\text{A}$, $i_2 = 0.4737\,\text{A}$, $i_3 = 1.1052\,\text{A}$.

## 3.6 †Análisis nodal y de lazo por inspección

Esta sección presenta un procedimiento generalizado para el análisis nodal o de lazo. Es un atajo que se basa en
la mera inspección de un circuito.

Cuando todas las fuentes en un circuito son fuentes de corriente independientes, no es necesario aplicar la LCK
a cada nodo para obtener las ecuaciones de tensión de nodo como se vio en la sección 3.2. Se pueden obtener las
ecuaciones por mera inspección del circuito. Como ejemplo, reexamínese el circuito de la figura 3.2, el cual se
reproduce en la figura 3.26*a*) para mayor comodidad. Este circuito tiene dos nodos de no referencia y las
ecuaciones de nodo se derivaron en la sección 3.2 como

$$
\begin{bmatrix} G_1 + G_2 & -G_2 \\ -G_2 & G_2 + G_3 \end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \end{bmatrix}
= \begin{bmatrix} I_1 - I_2 \\ I_2 \end{bmatrix}
\tag{3.21}
$$

![Circuito de la figura 3.2 con conductancias G1, G2, G3, fuentes I1, I2 y tensiones v1, v2.](img/cap03/fig-3-26a.png)

![Circuito de la figura 3.17 con fuentes V1, V2, resistores R1, R2, R3 y corrientes de malla.](img/cap03/fig-3-26b.png)

*Figura 3.26* *a*) Circuito de la figura 3.2, *b*) circuito de la figura 3.17.

Obsérvese que cada uno de los términos diagonales es la suma de las conductancias conectadas directamente al nodo
1 o 2, mientras que los términos no diagonales son los negativos de las conductancias conectadas entre los nodos.
Asimismo, cada término del miembro derecho de la ecuación (3.21) es la suma algebraica de las corrientes que
entran al nodo.

En general, si un circuito con fuentes de corriente independientes tiene $N$ nodos distintos del de referencia,
las ecuaciones de tensión de nodo pueden escribirse en términos de las conductancias como

$$
\begin{bmatrix}
G_{11} & G_{12} & \dots & G_{1N} \\
G_{21} & G_{22} & \dots & G_{2N} \\
\vdots & \vdots & \vdots & \vdots \\
G_{N1} & G_{N2} & \dots & G_{NN}
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ \vdots \\ v_N \end{bmatrix}
= \begin{bmatrix} i_1 \\ i_2 \\ \vdots \\ i_N \end{bmatrix}
\tag{3.22}
$$

<!-- p. 101 (PDF 129) -->

o simplemente

$$
\mathbf{Gv} = \mathbf{i} \tag{3.23}
$$

donde

- $G_{kk} =$ Suma de las conductancias conectadas al nodo $k$
- $G_{kj} = G_{jk} =$ Negativo de la suma de las conductancias que conectan directamente a los nodos $k$ y $j$,
  $k \neq j$
- $v_k =$ Tensión desconocida en el nodo $k$
- $i_k =$ Suma de todas las fuentes de corriente independientes directamente conectadas al nodo $k$, con las
  corrientes que entran al nodo consideradas positivas

$\mathbf{G}$ se llama *matriz de las conductancias*; $\mathbf{v}$ es el vector de salida, e $\mathbf{i}$ es el
vector de entrada. La ecuación (3.22) puede resolverse para obtener las tensiones de nodo desconocidos. Téngase
en cuenta que esto es válido para circuitos con sólo fuentes de corriente independientes y resistores lineales.

De igual forma, se pueden obtener ecuaciones de corriente de lazo por inspección cuando un circuito resistivo
lineal tiene sólo fuentes de tensión independientes. Considérese el circuito de la figura 3.17, el cual se ha
reproducido en la figura 3.26*b*) para mayor comodidad. Este circuito tiene dos nodos no de referencia y las
ecuaciones de nodo que ya se obtuvieron en la sección 3.4 como

<!-- errata?: el párrafo habla de "dos nodos no de referencia" y "ecuaciones de nodo"; se refiere a dos lazos y a sus ecuaciones de lazo -->

$$
\begin{bmatrix} R_1 + R_3 & -R_3 \\ -R_3 & R_2 + R_3 \end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
= \begin{bmatrix} v_1 \\ -v_2 \end{bmatrix}
\tag{3.24}
$$

Adviértase que cada uno de los términos diagonales es la suma de las resistencias en el lazo correspondiente,
mientras que cada uno de los términos no diagonales es el negativo de la resistencia común a los lazos 1 y 2.
Cada uno de los términos del miembro derecho de la ecuación (3.24) es la suma algebraica en el sentido de las
manecillas del reloj de todas las fuentes de tensión independientes en el lazo correspondiente.

En general, si el circuito tiene $N$ lazos, las ecuaciones de corriente de lazo pueden expresarse en términos de
la resistencia como

$$
\begin{bmatrix}
R_{11} & R_{12} & \dots & R_{1N} \\
R_{21} & R_{22} & \dots & R_{2N} \\
\vdots & \vdots & \vdots & \vdots \\
R_{N1} & R_{N2} & \dots & R_{NN}
\end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ \vdots \\ i_N \end{bmatrix}
= \begin{bmatrix} v_1 \\ v_2 \\ \vdots \\ v_N \end{bmatrix}
\tag{3.25}
$$

o simplemente

$$
\mathbf{Ri} = \mathbf{v} \tag{3.26}
$$

donde

- $R_{kk} =$ Suma de las resistencias en el lazo $k$
- $R_{kj} = R_{jk} =$ Negativo de la suma de las resistencias en común de los lazos $k$ y $j$, $k \neq j$
- $i_k =$ Corriente de lazo desconocido para el lazo $k$ en el sentido de las manecillas del reloj
- $v_k =$ Suma en el sentido de las manecillas del reloj de todas las fuentes de tensión independientes en el
  lazo $k$, tratando como positivo el aumento de tensión

$\mathbf{R}$ se conoce como *matriz de resistencia*; $\mathbf{i}$ es el vector de salida, y $\mathbf{v}$ es el
vector de entrada. Se puede resolver la ecuación (3.25) para obtener las corrientes de lazo desconocidos.

<!-- p. 102 (PDF 130) -->

#### Ejemplo 3.8

Escriba por inspección la matriz de las ecuaciones de tensión de nodos del circuito de la figura 3.27.

![Circuito del ejemplo 3.8: nodos v1 a v4, fuentes de 3 A, 1 A, 4 A y 2 A, resistores de 10 Ω, 5 Ω, 8 Ω, 8 Ω, 4 Ω, 2 Ω y 1 Ω.](img/cap03/fig-3-27.png)

*Figura 3.27* Para el ejemplo 3.8.

**Solución:**

El circuito de la figura 3.27 tiene cuatro nodos de no referencia, así que se necesitan cuatro ecuaciones de nodo.
Esto implica que el tamaño de la matriz de conductancia $\mathbf{G}$ es de 4 por 4. Los términos diagonales de
$\mathbf{G}$, en siemens, son

$$
\begin{gathered}
G_{11} = \frac{1}{5} + \frac{1}{10} = 0.3, \qquad G_{22} = \frac{1}{5} + \frac{1}{8} + \frac{1}{1} = 1.325 \\[4pt]
G_{33} = \frac{1}{8} + \frac{1}{8} + \frac{1}{4} = 0.5, \qquad G_{44} = \frac{1}{8} + \frac{1}{2} + \frac{1}{1} = 1.625
\end{gathered}
$$

Los términos no diagonales son

$$
\begin{gathered}
G_{12} = -\frac{1}{5} = -0.2, \qquad G_{13} = G_{14} = 0 \\[4pt]
G_{21} = -0.2, \qquad G_{23} = -\frac{1}{8} = -0.125, \qquad G_{24} = -\frac{1}{1} = -1 \\[4pt]
G_{31} = 0, \qquad G_{32} = -0.125, \qquad G_{34} = -\frac{1}{8} = -0.125 \\[4pt]
G_{41} = 0, \qquad G_{42} = -1, \qquad G_{43} = -0.125
\end{gathered}
$$

El vector de corriente de entrada $\mathbf{i}$ tiene los siguientes términos, en amperes:

$$
i_1 = 3, \qquad i_2 = -1 - 2 = -3, \qquad i_3 = 0, \qquad i_4 = 2 + 4 = 6
$$

Así, las ecuaciones de tensión de nodo son

$$
\begin{bmatrix}
0.3 & -0.2 & 0 & 0 \\
-0.2 & 1.325 & -0.125 & -1 \\
0 & -0.125 & 0.5 & -0.125 \\
0 & -1 & -0.125 & 1.625
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \\ v_4 \end{bmatrix}
= \begin{bmatrix} 3 \\ -3 \\ 0 \\ 6 \end{bmatrix}
$$

las cuales pueden resolverse usando *MATLAB* para obtener las tensiones de nodo $v_1$, $v_2$, $v_3$ y $v_4$.

<!-- p. 103 (PDF 131) -->

#### Problema de práctica 3.8

Por inspección, obtenga las ecuaciones de tensión de nodo del circuito de la figura 3.28.

![Circuito del problema de práctica 3.8: nodos v1 a v4, fuentes de 1 A, 2 A y 3 A, resistores de 1 Ω, 4 Ω, 5 Ω, 10 Ω y 2 Ω.](img/cap03/fig-3-28.png)

*Figura 3.28* Para el problema de práctica 3.8.

**Respuesta:**

$$
\begin{bmatrix}
1.3 & -0.2 & -1 & 0 \\
-0.2 & 0.2 & 0 & 0 \\
-1 & 0 & 1.25 & -0.25 \\
0 & 0 & -0.25 & 0.75
\end{bmatrix}
\begin{bmatrix} v_1 \\ v_2 \\ v_3 \\ v_4 \end{bmatrix}
= \begin{bmatrix} 0 \\ 3 \\ -1 \\ 3 \end{bmatrix}
$$

#### Ejemplo 3.9

Por inspección, escriba las ecuaciones de corriente de lazo del circuito de la figura 3.29.

![Circuito del ejemplo 3.9 con cinco lazos i1 a i5, fuentes de 4 V, 10 V, 6 V y 12 V y resistores de 5 Ω, 2 Ω, 2 Ω, 2 Ω, 4 Ω, 3 Ω, 1 Ω, 1 Ω, 4 Ω y 3 Ω.](img/cap03/fig-3-29.png)

*Figura 3.29* Para el ejemplo 3.9.

**Solución:**

Haya cinco lazos, así que la matriz de resistencia es de 5 por 5. Los términos de la diagonal, en ohms, son:

<!-- errata?: "Haya" por "Hay" -->

$$
\begin{gathered}
R_{11} = 5 + 2 + 2 = 9, \qquad R_{22} = 2 + 4 + 1 + 1 + 2 = 10 \\
R_{33} = 2 + 3 + 4 = 9, \qquad R_{44} = 1 + 3 + 4 = 8, \qquad R_{55} = 1 + 3 = 4
\end{gathered}
$$

Los términos fuera de la diagonal son:

$$
\begin{gathered}
R_{12} = -2, \qquad R_{13} = -2, \qquad R_{14} = 0 = R_{15} \\
R_{21} = -2, \qquad R_{23} = -4, \qquad R_{24} = -1, \qquad R_{25} = -1 \\
R_{31} = -2, \qquad R_{32} = -4, \qquad R_{34} = 0 = R_{35} \\
R_{41} = 0, \qquad R_{42} = -1, \qquad R_{43} = 0, \qquad R_{45} = -3 \\
R_{51} = 0, \qquad R_{52} = -1, \qquad R_{53} = 0, \qquad R_{54} = -3
\end{gathered}
$$

El vector de tensiones de entrada $\mathbf{v}$ tiene los siguientes términos, en volts:

$$
\begin{gathered}
v_1 = 4, \qquad v_2 = 10 - 4 = 6 \\
v_3 = -12 + 6 = -6, \qquad v_4 = 0, \qquad v_5 = -6
\end{gathered}
$$

<!-- p. 104 (PDF 132) -->

Así, las ecuaciones de corriente de lazo son

$$
\begin{bmatrix}
9 & -2 & -2 & 0 & 0 \\
-2 & 10 & -4 & -1 & -1 \\
-2 & -4 & 9 & 0 & 0 \\
0 & -1 & 0 & 8 & -3 \\
0 & -1 & 0 & -3 & 4
\end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \\ i_4 \\ i_5 \end{bmatrix}
= \begin{bmatrix} 4 \\ 6 \\ -6 \\ 0 \\ -6 \end{bmatrix}
$$

A partir de esto, se puede usar *MATLAB* para obtener las corrientes de lazo $i_1$, $i_2$, $i_3$, $i_4$ e $i_5$.

#### Problema de práctica 3.9

Por inspección, obtenga las ecuaciones de corriente de lazo del circuito de la figura 3.30.

![Circuito del problema de práctica 3.9 con cinco lazos i1 a i5, fuentes de 24 V, 12 V y 10 V y resistores de 50 Ω, 40 Ω, 30 Ω, 10 Ω, 20 Ω, 80 Ω y 60 Ω.](img/cap03/fig-3-30.png)

*Figura 3.30* Para el problema de práctica 3.9.

**Respuesta:**

$$
\begin{bmatrix}
170 & -40 & 0 & -80 & 0 \\
-40 & 80 & -30 & -10 & 0 \\
0 & -30 & 50 & 0 & -20 \\
-80 & -10 & 0 & 90 & 0 \\
0 & 0 & -20 & 0 & 80
\end{bmatrix}
\begin{bmatrix} i_1 \\ i_2 \\ i_3 \\ i_4 \\ i_5 \end{bmatrix}
= \begin{bmatrix} 24 \\ 0 \\ -12 \\ 10 \\ -10 \end{bmatrix}
$$

## 3.7 Comparación del análisis nodal con el de lazo

Los análisis tanto nodal como de lazo brindan un medio sistemático para analizar una red compleja. Pero cabría
preguntarse: dada una red por analizar, ¿cómo saber qué método es mejor o más eficiente? La selección del mejor
método la determinan dos factores.

<!-- p. 105 (PDF 133) -->

El primer factor es la naturaleza de la red particular. Las redes que contienen muchos elementos conectados en
serie, fuentes de tensión o superlazos son más adecuadas para el análisis de lazo, mientras que las redes con
elementos conectados en paralelo, fuentes de corriente o supernodos son más adecuadas para el análisis nodal.
Asimismo, un circuito con menos nodos que lazos se analiza mejor con el análisis nodal, mientras que un circuito
con menos lazos que nodos se analiza mejor con el análisis de lazo. La clave es seleccionar el método que produce
un número menor de ecuaciones.

El segundo factor es la información requerida. Si se requieren tensiones de nodo, puede ser ventajoso aplicar el
análisis nodal. Si se requieren corrientes de rama o lazo, puede ser mejor aplicar el análisis de lazo.

Es útil familiarizarse con ambos métodos de análisis, por al menos dos razones. Primero, un método, de ser
posible, puede emplearse para comprobar los resultados del otro. Segundo, dado que cada método tiene sus
limitaciones, únicamente uno de ellos podría ser conveniente para un problema particular. Por ejemplo, el
análisis de lazo es el único método que se usa al analizar circuitos transistorizados, como se verá en la
sección 3.9. Sin embargo, el análisis de lazo no es fácil de utilizar para resolver un circuito amplificador
operacional, como se verá en el capítulo 5, porque no hay una manera directa de obtener la tensión en el propio
amplificador operacional. En el caso de redes que no son de disposición plana, el análisis nodal es la única
opción, porque el análisis de lazo sólo se aplica a redes de disposición plana. Asimismo, el análisis nodal es
más compatible con la solución por computadora, ya que es fácil de programar. Esto permite analizar circuitos
complicados que desafían el cálculo manual. En seguida se presenta un paquete de software de computación basado
en el análisis nodal.

## 3.8 Análisis de circuitos con *PSpice*

*PSpice* es un programa de software de computación para el análisis de circuitos que aprenderán a usar
gradualmente en el curso de este texto. Esta sección ilustra cómo usar *PSpice for Windows* para analizar los
circuitos de cd que se han estudiado hasta aquí.

> **Nota:** En el apéndice D se proporciona un tutorial sobre el uso de *PSpice for Windows*.

Se espera que el lector consulte las secciones D.1 a D.3 del apéndice D antes de proceder con esta sección. Cabe
señalar que *PSpice* sólo es útil en la determinación de tensiones y corrientes de rama cuando se conocen los
valores numéricos de todos los componentes de un circuito.

#### Ejemplo 3.10

Use *PSpice* para hallar las tensiones de nodo en el circuito de la figura 3.31.

![Circuito del ejemplo 3.10: fuente de 120 V, resistores de 20 Ω, 10 Ω, 30 Ω y 40 Ω y fuente de 3 A, con nodos 1, 2, 3 y 0.](img/cap03/fig-3-31.png)

*Figura 3.31* Para el ejemplo 3.10.

**Solución:**

El primer paso es dibujar el circuito dado con el uso de Schematics. Si se siguen las instrucciones de las
secciones D.2 y D.3 del apéndice D, se produce el esquema de la figura 3.32. Puesto que éste es un análisis de
cd, se usa la fuente de tensión VDC y la fuente de corriente IDC. Se añade el seudocomponente VIEWPOINTS para
exhibir las tensiones de nodo requeridas. Una vez dibujado el circuito y guardado como *exam310.sch*, se ejecuta
*PSpice* seleccionando **Analysis/Simulate**. Se simula el circuito y los resultados se presentan en VIEWPOINTS y
se guardan en el archivo de salida *exam310.out*. El archivo de salida incluye lo siguiente:

<!-- p. 106 (PDF 134) -->

![Esquema de PSpice del circuito de la figura 3.31 con V1 de 120 V, R1 a R4, I1 de 3 A y marcadores VIEWPOINTS que muestran 120.0000, 81.2900 y 89.0320.](img/cap03/fig-3-32.png)

*Figura 3.32* Para el ejemplo 3.10; esquema del circuito de la figura 3.31.

```text
NODE  VOLTAGE   NODE  VOLTAGE  NODE  VOLTAGE
(1)   120.0000  (2)   81.2900  (3)   89.0320
```

lo que indica que $V_1 = 120\,\text{V}$, $V_2 = 81.29\,\text{V}$, $V_3 = 89.032\,\text{V}$.

#### Problema de práctica 3.10

Para el circuito de la figura 3.33, use *PSpice* para hallar las tensiones de nodo.

![Circuito del problema de práctica 3.10: fuente de 2 A entre los nodos 1 y 2, resistores de 30 Ω, 60 Ω, 50 Ω, 25 Ω y 100 Ω y fuente de 200 V.](img/cap03/fig-3-33.png)

*Figura 3.33* Para el problema de práctica 3.10.

**Respuesta:** $V_1 = 240\,\text{V}$, $V_2 = 57.14\,\text{V}$, $V_3 = 200\,\text{V}$.

#### Ejemplo 3.11

En el circuito de la figura 3.34, determine las corrientes $i_1$, $i_2$ e $i_3$.

![Circuito del ejemplo 3.11: fuente de 24 V, resistores de 4 Ω, 2 Ω, 1 Ω, 2 Ω, 8 Ω y 4 Ω y fuente dependiente 3vo; corrientes i1, i2, i3.](img/cap03/fig-3-34.png)

*Figura 3.34* Para el ejemplo 3.11.

<!-- p. 107 (PDF 135) -->

**Solución:**

El esquema aparece en la figura 3.35. (Este esquema incluye los resultados de salida, lo que implica que es el
exhibido en la pantalla *después* de la simulación.) Obsérvese que la fuente de tensión controlada por tensión E1
en la figura 3.35 está conectada de tal manera que la tensión en su entrada sea la del resistor de $4\,\Omega$; su
ganancia se fija igual a 3. Para exhibir las corrientes requeridas, se inserta el seudocomponente IPROBES en las
ramas apropiadas. El circuito esquemático se guarda como *exam311.sch* y se simula seleccionando
**Analysis/Simulate**. Los resultados se presentan en IPROBES como se muestra en la figura 3.35 y se guardan en el
archivo de salida *exam311.out*. Del archivo de salida o de IPROBES se obtiene $i_1 = i_2 = 1.333\,\text{A}$ e
$i_3 = 2.67\,\text{A}$.

![Esquema de PSpice del circuito de la figura 3.34 con la fuente controlada E1, resistores R1 a R6 y tres IPROBES que indican 1.333E+00, 1.333E+00 y 2.667E+00.](img/cap03/fig-3-35.png)

*Figura 3.35* Esquema del circuito de la figura 3.34.

#### Problema de práctica 3.11

Use *PSpice* para determinar las corrientes $i_1$, $i_2$ e $i_3$ en el circuito de la figura 3.36.

![Circuito del problema de práctica 3.11: fuente de 10 V, fuente de 2 A, fuente de corriente dependiente de i1 y resistores de 2 Ω, 1 Ω, 4 Ω y 2 Ω.](img/cap03/fig-3-36.png)

*Figura 3.36* Para el problema de práctica 3.11.

**Respuesta:** $i_1 = -0.4286\,\text{A}$, $i_2 = 2.286\,\text{A}$, $i_3 = 2\,\text{A}$.

## 3.9 †Aplicaciones: Circuitos transistorizados de cd

La mayoría de los lectores trata con productos electrónicos en forma rutinaria y tiene cierta experiencia con
computadoras personales. Un componente básico de los circuitos electrónicos que se hallan en esos aparatos
electrónicos y computadoras es el dispositivo activo de tres terminales conocido como *transistor*. Conocer el
transistor es esencial para que un ingeniero pueda emprender el diseño de un circuito electrónico.

En la figura 3.37 se muestran varios tipos de transistores comerciales. Hay dos tipos básicos de transistores: los
*transistores de unión bipolar* (BJT) y los *transistores de efecto de campo* (FET). Aquí sólo se considerarán los
BJT, el primer tipo básico en aparecer y aún en uso. El objetivo es presentar detalles suficientes sobre los BJT
que permitan aplicar las técnicas presentadas en este capítulo para analizar circuitos transistorizados de cd.

<!-- p. 108 (PDF 136) -->

### Perfiles históricos

![Fotografía de William Schockley, John Bardeen y Walter Brattain junto a un equipo de laboratorio.](img/cap03/img-p0136-1.png)

*Cortesía de Lucent Technologies/Bell Labs*

**William Schockley** (1910-1989), **John Bardeen** (1908-1991) y **Walter Brattain** (1902-1987) coinventaron el
transistor.

Nada ha tenido tanto impacto en la transición de la “era industrial” a la “era de la ingeniería” como el
transistor. Seguramente los doctores Schockley, Bardeen y Brattain no tenían la menor idea de que tendrían tan
increíble efecto en la historia. Mientras trabajaban en los Bell Laboratories, probaron con éxito el transistor de
puntos de contacto, inventado por Bardeen y Brattain en 1947, y el transistor de unión, que Schockley concibió en
1948 y produjo exitosamente en 1951.

Es interesante señalar que la idea del transistor de efecto de campo, el de uso más común en la actualidad, lo
concibió originalmente en 1925-1928 J. E. Lilienfeld, inmigrante alemán en Estados Unidos. Esto es evidente a
partir de sus patentes de lo que parece ser un transistor de efecto de campo. Por desgracia, la tecnología para
producir ese dispositivo tuvo que esperar hasta 1954, cuando se hizo realidad el transistor de efecto de campo de
Schockley. ¡Basta imaginar cómo serían hoy las cosas si se hubiera tenido este transistor 30 años antes!

Por sus contribuciones a la creación del transistor, los doctores Schockley, Bardeen y Brattain recibieron en 1956
el Premio Nobel de física. Cabe indicar que el doctor Bardeen es el único individuo que ha ganado dos premios
Nobel de física; recibió el segundo por su posterior labor en la superconductividad en la Universidad de Illinois.

![Fotografía de cuatro transistores comerciales de distintos encapsulados.](img/cap03/fig-3-37.png)

*Figura 3.37* Varios tipos de transistores. (*Cortesía de Tech America.*)

![Transistor npn: capas n, p, n con terminales colector, base y emisor, y su símbolo de circuito con terminales C, B, E.](img/cap03/fig-3-38a.png)

![Transistor pnp: capas p, n, p con terminales colector, base y emisor, y su símbolo de circuito con terminales C, B, E.](img/cap03/fig-3-38b.png)

*Figura 3.38* Dos tipos de BJT y sus símbolos de circuitos: *a*) *npn*, *b*) *pnp*.

Hay dos tipos de BJT: *npn* y *pnp*, cuyos símbolos de circuitos se indican en la figura 3.38. Cada tipo tiene tres
terminales, designadas como emisor (E), base (B) y colector (C). En el caso del transistor *npn*, las corrientes y
tensiones del transistor se especifican como en la figura 3.39. La aplicación de la LCK a la figura 3.39*a*)
produce

$$
\boxed{I_E = I_B + I_C} \tag{3.27}
$$

<!-- p. 109 (PDF 137) -->

donde $I_E$, $I_C$ e $I_B$, son las corrientes del emisor, colector y base, respectivamente. De igual manera, la
aplicación de la LTK a la figura 3.39*b*) produce

$$
V_{CE} + V_{EB} + V_{BC} = 0 \tag{3.28}
$$

![Transistor npn con las corrientes IB, IC e IE en sus terminales.](img/cap03/fig-3-39a.png)

![Transistor npn con las tensiones VCB, VBE y VCE entre sus terminales.](img/cap03/fig-3-39b.png)

*Figura 3.39* Variables de terminales de un transistor *npn*: *a*) corrientes, *b*) tensiones.

donde $V_{CE}$, $V_{EB}$ y $V_{BC}$, son las tensiones colector-emisor, emisor-base y base-colector. El BJT puede
operar en uno de tres modos: activo, de corte y de saturación. Cuando los transistores operan en el modo activo,
habitualmente $V_{BE} \simeq 0.7\,\text{V}$,

$$
I_C = \alpha I_E \tag{3.29}
$$

donde $\alpha$ se llama *ganancia de corriente de base común*. En la ecuación (3.29) $\alpha$ denota la fracción de
electrones inyectada por el emisor que recoge el colector. Asimismo,

$$
\boxed{I_C = \beta I_B} \tag{3.30}
$$

donde $\beta$ se conoce como *ganancia de corriente de emisor común*. La $\alpha$ y la $\beta$ son propiedades
características de un transistor dado y toman valores constantes para ese transistor. Usualmente, $\alpha$ adopta
valores en la gama de 0.98 a 0.999, mientras que $\beta$ adopta valores en la gama de 50 a 1 000. Con base en las
ecuaciones (3.27) a (3.30), es evidente que

$$
I_E = (1 + \beta)I_B \tag{3.31}
$$

y

$$
\beta = \frac{\alpha}{1 - \alpha} \tag{3.32}
$$

> **Nota:** De hecho, los circuitos transistorizados fomentan el estudio de las fuentes dependientes.

Estas ecuaciones indican que, en el modo activo, el BJT puede modelarse como una fuente de corriente dependiente
controlada por corriente. Así, en el análisis de circuitos, el modelo equivalente de cd de la figura 3.40*b*) puede
usarse para remplazar al transistor *npn* de la figura 3.40*a*). Puesto que $\beta$ en la ecuación (3.32) es
grande, una corriente de base pequeña controla corrientes altas en el circuito de salida. En consecuencia, es
factible que el transistor bipolar sirva como amplificador, pues produce tanto ganancia de corriente como de
tensión. Tales amplificadores se utilizan para proporcionar una cantidad considerable de potencia a transductores,
como los altavoces o los motores de control.

![Transistor npn con la corriente IB y las tensiones VBE y VCE.](img/cap03/fig-3-40a.png)

![Modelo equivalente de cd: fuente VBE entre B y E y fuente de corriente dependiente βIB entre C y E.](img/cap03/fig-3-40b.png)

*Figura 3.40* *a*) Transistor *npn*, *b*) su modelo equivalente de cd.

En los siguientes ejemplos debe repararse en que los circuitos transistorizados no pueden analizarse directamente
con el análisis nodal, a causa de la diferencia de potencial entre las terminales del transistor. Sólo cuando el
transistor se sustituye por su modelo equivalente es posible aplicar el análisis nodal.

<!-- p. 110 (PDF 138) -->

#### Ejemplo 3.12

Halle $I_B$, $I_c$ y $v_o$ en el circuito transistorizado de la figura 3.41. Suponga que el transistor opera en el
modo activo y que $\beta = 50$.

![Circuito del ejemplo 3.12: transistor con fuente de 4 V y resistor de 20 kΩ en el lazo de entrada, y fuente de 6 V y resistor de 100 Ω en el lazo de salida.](img/cap03/fig-3-41.png)

*Figura 3.41* Para el ejemplo 3.12.

**Solución:**

En relación con el lazo de entrada, la LTK da

$$
-4 + I_B(20 \times 10^3) + V_{BE} = 0
$$

Puesto que $V_{BE} = 0.7\,\text{V}$ en el modo activo,

$$
I_B = \frac{4 - 0.7}{20 \times 10^3} = 165\,\mu\text{A}
$$

Pero,

$$
I_C = \beta I_B = 50 \times 165\,\mu\text{A} = 8.25\,\text{mA}
$$

Para el lazo de salida, la LTK produce

$$
-v_o - 100I_C + 6 = 0
$$

o sea

$$
v_o = 6 - 100I_C = 6 - 0.825 = 5.175\,\text{V}
$$

Nótese que $v_o = V_{CE}$ en este caso.

#### Problema de práctica 3.12

Para el circuito transistorizado de la figura 3.42, sea $\beta = 100$ y $V_{BE} = 0.7\,\text{V}$. Determine $v_o$ y
$V_{CE}$.

![Circuito del problema de práctica 3.12: transistor con fuente de 5 V y resistor de 10 kΩ en la base, resistor de 500 Ω en el colector, resistor de 200 Ω en el emisor y fuente de 12 V; vo sobre el resistor de 200 Ω.](img/cap03/fig-3-42.png)

*Figura 3.42* Para el problema de práctica 3.12.

**Respuesta:** $2.876\,\text{V}$, $1.984\,\text{V}$.

<!-- p. 111 (PDF 139) -->

#### Ejemplo 3.13

En el circuito BJT de la figura 3.43, $\beta = 150$ y $V_{BE} = 0.7\,\text{V}$. Halle $v_o$.

![Circuito del ejemplo 3.13: transistor con fuente de 2 V, resistores de 100 kΩ y 200 kΩ en la base, resistor de 1 kΩ en el colector y fuente de 16 V.](img/cap03/fig-3-43.png)

*Figura 3.43* Para el ejemplo 3.13.

**Solución:**

1. **Definir.** El circuito está claramente definido y el problema formulado con claridad. Al parecer, no hay
   preguntas adicionales por plantear.
2. **Presentar.** Se debe determinar la tensión de salida del circuito que aparece en la figura 3.43. Este
   circuito contiene un transistor ideal con $\beta = 150$ y $V_{BE} = 0.7\,\text{V}$.
3. **Alternativas.** Se puede aplicar el análisis de lazos para determinar $v_o$. Es posible remplazar el
   transistor por su circuito equivalente y aplicar el análisis nodal. Se puede probar ambos métodos y usarlos
   para comprobarlos entre sí. Como tercera comprobación se puede emplear el circuito equivalente y resolver
   usando *PSpice*.
4. **Intentar.**

■ **MÉTODO 1** Trabajando con la figura 3.44*a*), se comienza con el primer lazo.

$$
-2 + 100\text{k}I_1 + 200\text{k}(I_1 - I_2) = 0 \qquad \text{o} \qquad 3I_1 - 2I_2 = 2 \times 10^{-5} \tag{3.13.1}
$$

![Circuito del ejemplo 3.13 con las corrientes de lazo I1, I2 e I3 (método 1).](img/cap03/fig-3-44a.png)

![Circuito del ejemplo 3.13 con el transistor reemplazado por su modelo equivalente: fuente de 0.7 V y fuente dependiente 150IB (método 2).](img/cap03/fig-3-44b.png)

![Esquema de PSpice del circuito equivalente, que indica 700.00mV y 14.58 V (método 3).](img/cap03/fig-3-44c.png)

*Figura 3.44* Solución del problema del ejemplo 3.13: *a*) método 1, *b*) método 2, *c*) método 3.

<!-- p. 112 (PDF 140) -->

Ahora, en cuanto al lazo número 2,

$$
200\text{k}(I_2 - I_1) + V_{BE} = 0 \qquad \text{o} \qquad -2I_1 + 2I_2 = -0.7 \times 10^{-5} \tag{3.13.2}
$$

Dado que hay dos ecuaciones y dos incógnitas, se puede determinar $I_1$ e $I_2$. Al sumar la ecuación (3.13.1) y
(3.13.2) se obtiene

$$
I_1 = 1.3 \times 10^{-5}\,\text{A} \qquad \text{e} \qquad I_2 = (-0.7 + 2.6)10^{-5}/2 = 9.5\,\mu\text{A}
$$

Puesto que $I_3 = -150I_2 = -1.425\,\text{mA}$, ahora se puede determinar $v_o$ usando el lazo 3:

$$
-v_o + {}^{1}\text{k}I_3 + 16 = 0 \qquad \text{o} \qquad v_o = -1.425 + 16 = \mathbf{14.575\,V}
$$

<!-- errata?: el libro escribe "¹kI_3" (superíndice); debería ser 1kI_3 -->

■ **MÉTODO 2** El remplazo del transistor por su circuito equivalente produce el circuito que se observa en la
figura 3.44*b*). Ahora se puede usar el análisis nodal para determinar $v_o$.

En el nodo número 1: $V_1 = 0.7\,\text{V}$

$$
(0.7 - 2)/100\text{k} + 0.7/200\text{k} + I_B = 0 \qquad \text{o} \qquad I_B = 9.5\,\mu\text{A}
$$

En el nodo número 2 se tiene

$$
\begin{aligned}
&150I_B + (v_o - 16)/1\text{k} = 0 \qquad \text{o} \\
&\qquad v_o = 16 - 150 \times 10^3 \times 9.5 \times 10^{-6} = \mathbf{14.575\,V}
\end{aligned}
$$

5. **Evaluar.** Las respuestas se comprueban, pero para una comprobación adicional se puede usar *PSpice*
   (método 3), el que da la solución que se muestra en la figura 3.44*c*).
6. **¿Satisfactorio?** Obviamente se ha obtenido la respuesta deseada con un muy alto nivel de confianza. Ahora
   se puede presentar el trabajo como solución del problema.

#### Problema de práctica 3.13

El circuito transistorizado de la figura 3.45 tiene $\beta = 80$ y $V_{BE} = 0.7\,\text{V}$. Halle $v_o$ e $I_o$.

![Circuito del problema de práctica 3.13: transistor con fuente de 1 V y resistor de 120 kΩ en la base, resistores de 20 kΩ, fuente de 10 V, corriente Io y tensión vo.](img/cap03/fig-3-45.png)

*Figura 3.45* Para el problema de práctica 3.13.

**Respuesta:** $3\,\text{V}$, $150\,\mu\text{A}$.

## 3.10 Resumen

1. El análisis nodal es la aplicación de la ley de la corriente de Kirchhoff a los nodos distintos del de
   referencia. (Se aplica tanto a circuitos de disposición plana como no plana.) Se expresa el resultado en
   términos de voltajes de nodo. La solución de las ecuaciones simultáneas produce las tensiones de los nodos.
2. Un supernodo consta de dos nodos distintos del de referencia conectados mediante una fuente de tensión
   (dependiente o independiente).
3. El análisis de lazo es la aplicación de la ley de tensión de Kirchhoff a alrededor de los lazos en un
   circuito de disposición plana. El resultado se expresa en términos de corrientes de lazo. La solución de las
   ecuaciones simultáneas produce las corrientes de lazo.

<!-- p. 113 (PDF 141) -->

4. Una supermalla consta de dos lazos que tienen una fuente de corriente (dependiente o independiente) en común.
5. El análisis nodal se aplica normalmente cuando un circuito tiene menos ecuaciones de nodo que de lazo. El
   análisis de lazo se aplica normalmente cuando un circuito tiene menos ecuaciones de lazo que ecuaciones de
   nodo.
6. El análisis de circuitos puede realizarse usando *PSpice*.
7. Los circuitos transistorizados de cd pueden analizarse siguiendo las técnicas cubiertas en este capítulo.

## Preguntas de repaso

**3.1** En el nodo 1 del circuito de la figura 3.46, la aplicación de la LCK da:

- *a*) $2 + \dfrac{12 - v_1}{3} = \dfrac{v_1}{6} + \dfrac{v_1 - v_2}{4}$
- *b*) $2 + \dfrac{v_1 - 12}{3} = \dfrac{v_1}{6} + \dfrac{v_2 - v_1}{4}$
- *c*) $2 + \dfrac{12 - v_1}{3} = \dfrac{0 - v_1}{6} + \dfrac{v_1 - v_2}{4}$
- *d*) $2 + \dfrac{v_1 - 12}{3} = \dfrac{0 - v_1}{6} + \dfrac{v_2 - v_1}{4}$

![Circuito de las preguntas de repaso 3.1 y 3.2: fuente de 12 V, resistores de 3 Ω, 6 Ω, 4 Ω, 8 Ω y 6 Ω, fuente de 2 A, nodos 1 (v1) y 2 (v2).](img/cap03/fig-3-46.png)

*Figura 3.46* Para las preguntas de repaso 3.1 y 3.2.

**3.2** En el circuito de la figura 3.46, la aplicación de la LCK al nodo 2 da:

- *a*) $\dfrac{v_2 - v_1}{4} + \dfrac{v_2}{8} = \dfrac{v_2}{6}$
- *b*) $\dfrac{v_1 - v_2}{4} + \dfrac{v_2}{8} = \dfrac{v_2}{6}$
- *c*) $\dfrac{v_1 - v_2}{4} + \dfrac{12 - v_2}{8} = \dfrac{v_2}{6}$
- *d*) $\dfrac{v_2 - v_1}{4} + \dfrac{v_2 - 12}{8} = \dfrac{v_2}{6}$

**3.3** En el circuito de la figura 3.47, $v_1$ y $v_2$ se relacionan como:

- *a*) $v_1 = 6i + 8 + v_2$
- *b*) $v_1 = 6i - 8 + v_2$
- *c*) $v_1 = -6i + 8 + v_2$
- *d*) $v_1 = -6i - 8 + v_2$

![Circuito de las preguntas de repaso 3.3 y 3.4: fuente de 12 V, resistor de 6 Ω, fuente de 8 V y resistor de 4 Ω, con corriente i y tensiones v1, v2.](img/cap03/fig-3-47.png)

*Figura 3.47* Para las preguntas de repaso 3.3 y 3.4.

**3.4** En el circuito de la figura 3.47, la tensión $v_2$ es de:

- *a*) $-8\,\text{V}$
- *b*) $-1.6\,\text{V}$
- *c*) $1.6\,\text{V}$
- *d*) $8\,\text{V}$

**3.5** La corriente $i$ en el circuito de la figura 3.48 es de:

- *a*) $-2.667\,\text{A}$
- *b*) $-0.667\,\text{A}$
- *c*) $0.667\,\text{A}$
- *d*) $2.667\,\text{A}$

![Circuito de las preguntas de repaso 3.5 y 3.6: lazo con fuentes de 10 V y 6 V, resistores de 4 Ω y 2 Ω y corriente de lazo i.](img/cap03/fig-3-48.png)

*Figura 3.48* Para las preguntas de repaso 3.5 y 3.6.

**3.6** La ecuación de lazo del circuito de la figura 3.48 es:

- *a*) $-10 + 4i + 6 + 2i = 0$
- *b*) $10 + 4i + 6 + 2i = 0$
- *c*) $10 + 4i - 6 + 2i = 0$
- *d*) $-10 + 4i - 6 + 2i = 0$

<!-- p. 114 (PDF 142) -->

**3.7** En el circuito de la figura 3.49, la corriente $i_2$ es de:

- *a*) $4\,\text{A}$
- *b*) $3\,\text{A}$
- *c*) $2\,\text{A}$
- *d*) $1\,\text{A}$

![Circuito de las preguntas de repaso 3.7 y 3.8: fuente de 20 V, resistores de 2 Ω, 3 Ω, 1 Ω y 4 Ω, fuente de 2 A con tensión v y corrientes de lazo i1, i2.](img/cap03/fig-3-49.png)

*Figura 3.49* Para las preguntas de repaso 3.7 y 3.8.

**3.8** La tensión $v$ de la fuente de corriente del circuito de la figura 3.49 es de:

- *a*) $20\,\text{V}$
- *b*) $15\,\text{V}$
- *c*) $10\,\text{V}$
- *d*) $5\,\text{V}$

**3.9** El nombre de la parte de *PSpice* para una fuente de tensión controlada por corriente es:

- *a*) EX
- *b*) FX
- *c*) HX
- *d*) GX

**3.10** ¿Cuáles de los siguientes enunciados no son ciertos respecto del seudocomponente IPROBE?

- *a*) Debe conectarse en serie.
- *b*) Grafica la corriente de rama.
- *c*) Muestra la corriente a través de la rama en la que está conectado.
- *d*) Puede utilizarse para mostrar exhibir tensión conectándolo en paralelo.
- *e*) Sólo se utiliza para análisis de cd.
- *f*) No corresponde a ningún elemento de circuitos particular.

<!-- errata?: en d), "mostrar exhibir" repite el verbo -->

**Respuestas:** 3.1*a*, 3.2*c*, 3.3*a*, 3.4*c*, 3.5*c*, 3.6*a*, 3.7*d*, 3.8*b*, 3.9*c*, 3.10*b*, *d*.

## Problemas

### Secciones 3.2 y 3.3 Análisis nodal

**3.1** Determine $I_x$ en el circuito que se muestra en la figura 3.50 aplicando el análisis nodal.

![Circuito del problema 3.1: fuentes de 9 V y 6 V, resistores de 1 kΩ, 4 kΩ y 2 kΩ, corriente Ix por el de 2 kΩ.](img/cap03/fig-3-50.png)

*Figura 3.50* Para el problema 3.1.

**3.2** Para el circuito de la figura 3.51, obtenga $v_1$ y $v_2$.

![Circuito del problema 3.2: resistores de 10 Ω, 5 Ω, 4 Ω y 2 Ω, fuentes de 6 A y 3 A, nodos v1 y v2.](img/cap03/fig-3-51.png)

*Figura 3.51* Para el problema 3.2.

**3.3** Halle las corrientes $I_1$ a $I_4$ y la tensión $v_o$ en el circuito de la figura 3.52.

![Circuito del problema 3.3: fuente de 10 A, resistores de 10 Ω, 20 Ω, 30 Ω y 60 Ω en paralelo con una fuente de 2 A, corrientes I1 a I4 y tensión vo.](img/cap03/fig-3-52.png)

*Figura 3.52* Para el problema 3.3.

**3.4** Dado el circuito de la figura 3.53, calcule las corrientes $I_1$ a $I_4$.

![Circuito del problema 3.4: fuentes de 4 A, 2 A y 5 A, resistores de 5 Ω, 10 Ω, 10 Ω y 5 Ω, corrientes I1 a I4.](img/cap03/fig-3-53.png)

*Figura 3.53* Para el problema 3.4.

<!-- p. 115 (PDF 143) -->

**3.5** Obtenga $v_o$ en el circuito de la figura 3.54.

![Circuito del problema 3.5: fuentes de 30 V y 20 V con resistores de 2 kΩ y 5 kΩ, y resistor de 4 kΩ con tensión vo.](img/cap03/fig-3-54.png)

*Figura 3.54* Para el problema 3.5.

**3.6** Aplique el análisis nodal para obtener $v_o$ en el circuito de la figura 3.55.

![Circuito del problema 3.6: fuente de 12 V, resistores de 4 Ω, 6 Ω y 2 Ω, fuente de 10 V, corrientes I1, I2, I3 y tensión vo.](img/cap03/fig-3-55.png)

*Figura 3.55* Para el problema 3.6.

**3.7** Aplique el análisis nodal para determinar $V_x$ en el circuito de la figura 3.56.

![Circuito del problema 3.7: fuente de 2 A, resistores de 10 Ω y 20 Ω y fuente de corriente dependiente 0.2Vx.](img/cap03/fig-3-56.png)

*Figura 3.56* Para el problema 3.7.

**3.8** Aplicando el análisis nodal, halle $v_o$ en el circuito de la figura 3.57.

![Circuito del problema 3.8: resistores de 3 Ω, 5 Ω, 2 Ω y 1 Ω, fuente de 3 V y fuente de tensión dependiente 4vo.](img/cap03/fig-3-57.png)

*Figura 3.57* Para el problema 3.8.

**3.9** Determine $I_b$ en el circuito de la figura 3.58 aplicando el análisis nodal.

![Circuito del problema 3.9: fuente de 24 V, resistores de 250 Ω, 50 Ω y 150 Ω y fuente de tensión dependiente 60Ib.](img/cap03/fig-3-58.png)

*Figura 3.58* Para el problema 3.9.

**3.10** Halle $I_o$ en el circuito de la figura 3.59.

![Circuito del problema 3.10: fuente de 4 A, fuente de corriente dependiente 2Io, resistores de 1 Ω, 8 Ω, 2 Ω y 4 Ω.](img/cap03/fig-3-59.png)

*Figura 3.59* Para el problema 3.10.

**3.11** Halle $v_o$ y la potencia disipada en todos los resistores del circuito de la figura 3.60.

![Circuito del problema 3.11: fuentes de 36 V y 12 V, resistores de 1 Ω, 2 Ω y 4 Ω, tensión de nodo Vo.](img/cap03/fig-3-60.png)

*Figura 3.60* Para el problema 3.11.

**3.12** Aplicando el análisis nodal, determine $v_o$ en el circuito de la figura 3.61.

![Circuito del problema 3.12: fuente de 30 V, resistores de 10 Ω, 1 Ω, 2 Ω y 5 Ω, fuente de corriente dependiente 4Ix y tensión Vo.](img/cap03/fig-3-61.png)

*Figura 3.61* Para el problema 3.12.

<!-- p. 116 (PDF 144) -->

**3.13** Calcule $v_1$ y $v_2$ en el circuito de la figura 3.62 aplicando el análisis nodal.

![Circuito del problema 3.13: resistores de 8 Ω, 2 Ω y 4 Ω, fuente de 2 V entre v1 y v2 y fuente de 3 A.](img/cap03/fig-3-62.png)

*Figura 3.62* Para el problema 3.13.

**3.14** Aplicando el análisis nodal, halle $v_o$ en el circuito de la figura 3.63.

![Circuito del problema 3.14: fuentes de 40 V, 20 V y 5 A, resistores de 1 Ω, 2 Ω, 8 Ω y 4 Ω, tensión vo sobre el de 4 Ω.](img/cap03/fig-3-63.png)

*Figura 3.63* Para el problema 3.14.

**3.15** Aplique el análisis nodal para hallar $i_o$ y la potencia disipada en cada resistor del circuito de la
figura 3.64.

![Circuito del problema 3.15: fuentes de 2 A, 4 A y 10 V, conductancias de 6 S, 5 S y 3 S, corriente io.](img/cap03/fig-3-64.png)

*Figura 3.64* Para el problema 3.15.

**3.16** Determine las tensiones $v_1$ a $v_3$ en el circuito de la figura 3.65 aplicando el análisis nodal.

![Circuito del problema 3.16: fuente de 2 A, conductancias de 1 S, 2 S, 4 S y 8 S, fuente dependiente 2vo, fuente de 13 V y nodos v1, v2, v3.](img/cap03/fig-3-65.png)

*Figura 3.65* Para el problema 3.16.

**3.17** Aplicando el análisis nodal, halle la corriente $i_1$ en el circuito de la figura 3.66.

<!-- errata?: el enunciado pide i_1, pero la figura 3.66 rotula la corriente como i_o -->

![Circuito del problema 3.17: fuente de 60 V, resistores de 4 Ω, 10 Ω, 2 Ω y 8 Ω, fuente de corriente dependiente 3io y corriente io.](img/cap03/fig-3-66.png)

*Figura 3.66* Para el problema 3.17.

**3.18** Determine las tensiones de los nodos en el circuito de la figura 3.67 aplicando el análisis nodal.

![Circuito del problema 3.18: fuente de 10 V entre los nodos 1 y 3, resistores de 2 Ω, 2 Ω, 4 Ω y 8 Ω y fuente de 5 A en el nodo 2.](img/cap03/fig-3-67.png)

*Figura 3.67* Para el problema 3.18.

**3.19** Aplique el análisis nodal para hallar $v_1$, $v_2$ y $v_3$ en el circuito de la figura 3.68. [ML]

![Circuito del problema 3.19: fuentes de 5 A, 3 A y 12 V, resistores de 2 Ω, 8 Ω, 4 Ω, 4 Ω, 2 Ω y 8 Ω, nodos v1, v2, v3.](img/cap03/fig-3-68.png)

*Figura 3.68* Para el problema 3.19.

<!-- p. 117 (PDF 145) -->

**3.20** Para el circuito de la figura 3.69, halle $v_1$, $v_2$ y $v_3$ aplicando el análisis nodal.

![Circuito del problema 3.20: fuente de 12 V entre v1 y v3, fuente dependiente 2i entre v1 y v2, resistores de 4 Ω, 1 Ω, 2 Ω y 4 Ω, corriente i.](img/cap03/fig-3-69.png)

*Figura 3.69* Para el problema 3.20.

**3.21** Para el circuito de la figura 3.70, halle $v_1$ y $v_2$ aplicando el análisis nodal.

![Circuito del problema 3.21: fuente de 3 mA, resistores de 4 kΩ, 2 kΩ y 1 kΩ, fuente dependiente 3vo entre v1 y v2.](img/cap03/fig-3-70.png)

*Figura 3.70* Para el problema 3.21.

**3.22** Determine $v_1$ y $v_2$ en el circuito de la figura 3.71.

![Circuito del problema 3.22: fuente de 12 V, resistores de 2 Ω, 8 Ω, 4 Ω y 1 Ω, fuente de 3 A y fuente dependiente 5vo.](img/cap03/fig-3-71.png)

*Figura 3.71* Para el problema 3.22.

**3.23** Aplique el análisis nodal para hallar $v_o$ en el circuito de la figura 3.72.

![Circuito del problema 3.23: fuente de 30 V, resistores de 1 Ω, 2 Ω, 4 Ω y 16 Ω, fuente dependiente 2Vo y fuente de 3 A.](img/cap03/fig-3-72.png)

*Figura 3.72* Para el problema 3.23.

**3.24** Aplique el análisis nodal y *MATLAB* para hallar $V_o$ en el circuito de la figura 3.73. [ML]

![Circuito del problema 3.24: fuentes de 4 A y 2 A, resistores de 8 Ω, 4 Ω, 1 Ω, 2 Ω, 2 Ω y 1 Ω, tensión Vo.](img/cap03/fig-3-73.png)

*Figura 3.73* Para el problema 3.24.

**3.25** Aplique el análisis nodal junto con *MATLAB* para determinar las tensiones en los nodos de la figura
3.74. [ML]

![Circuito del problema 3.25: fuente de 4 A, resistores de 1 Ω, 8 Ω, 10 Ω, 10 Ω, 20 Ω, 20 Ω y 30 Ω, nodos v1 a v4.](img/cap03/fig-3-74.png)

*Figura 3.74* Para el problema 3.25.

**3.26** Calcule las tensiones de nodo $v_1$, $v_2$ y $v_3$ en el circuito de la figura 3.75. [ML]

![Circuito del problema 3.26: fuentes de 3 A, 15 V y 10 V, fuente dependiente 4io, resistores de 10 Ω, 5 Ω, 5 Ω, 20 Ω, 5 Ω y 15 Ω, nodos v1, v2, v3.](img/cap03/fig-3-75.png)

*Figura 3.75* Para el problema 3.26.

<!-- p. 118 (PDF 146) -->

**\*3.27** Aplique el análisis nodal para determinar las tensiones $v_1$, $v_2$ y $v_3$, en el circuito de la
figura 3.76. [ML]

![Circuito del problema 3.27: fuentes de 2 A y 4 A, fuente dependiente io, conductancias de 4 S, 1 S, 1 S, 2 S, 4 S y 2 S, nodos v1, v2, v3.](img/cap03/fig-3-76.png)

*Figura 3.76* Para el problema 3.27.

**\*3.28** Use *MATLAB* para hallar las tensiones en los nodos $a$, $b$, $c$ y $d$ en el circuito de la figura
3.77. [ML]

![Circuito del problema 3.28: fuentes de 30 V y 45 V, resistores de 10 Ω, 5 Ω, 4 Ω, 20 Ω, 8 Ω, 4 Ω, 16 Ω y 8 Ω, nodos a, b, c, d.](img/cap03/fig-3-77.png)

*Figura 3.77* Para el problema 3.28.

**3.29** Use *MATLAB* para determinar las tensiones de nodo en el circuito de la figura 3.78. [ML]

![Circuito del problema 3.29: fuentes de 5 A, 6 A y 2 A, conductancias de 1 S, 3 S, 1 S, 1 S, 4 S, 2 S y 2 S, nodos V1 a V4.](img/cap03/fig-3-78.png)

*Figura 3.78* Para el problema 3.29.

**3.30** Aplicando el análisis nodal, halle $v_o$ e $I_o$ en el circuito de la figura 3.79.

![Circuito del problema 3.30: fuentes de 100 V y 120 V, resistores de 10 Ω, 40 Ω, 20 Ω y 80 Ω, fuentes dependientes 4vo y 2Io.](img/cap03/fig-3-79.png)

*Figura 3.79* Para el problema 3.30.

**3.31** Halle las tensiones de los nodos del circuito de la figura 3.80. [ML]

![Circuito del problema 3.31: fuente de 1 A, fuente de 10 V, resistores de 1 Ω, 4 Ω, 1 Ω, 4 Ω y 2 Ω, fuentes dependientes 4Io y 2vo, nodos v1, v2, v3.](img/cap03/fig-3-80.png)

*Figura 3.80* Para el problema 3.31.

**\*3.32** Obtenga las tensiones de los nodos $v_1$, $v_2$ y $v_3$ en el circuito de la figura 3.81. [ML]

![Circuito del problema 3.32: fuente de 4 mA, fuentes de 10 V, 20 V y 12 V, resistores de 5 kΩ y 10 kΩ, nodos v1, v2, v3.](img/cap03/fig-3-81.png)

*Figura 3.81* Para el problema 3.32.

\* Un asterisco indica un problema difícil.

<!-- p. 119 (PDF 147) -->

### Secciones 3.4 y 3.5 Análisis de malla

**3.33** ¿Cuál de los circuitos de la figura 3.82 es de disposición plana? Para determinarlo, vuelva a dibujar los
circuitos sin que se crucen las ramas.

![Circuito a) del problema 3.33: fuente de 2 A y resistores de 1 Ω a 6 Ω con ramas que se cruzan.](img/cap03/fig-3-82a.png)

![Circuito b) del problema 3.33: fuente de 12 V y resistores de 1 Ω a 5 Ω con ramas diagonales que se cruzan.](img/cap03/fig-3-82b.png)

*Figura 3.82* Para el problema 3.33.

**3.34** Determine cuál de los circuitos de la figura 3.83 es de disposición plana y redibújelo sin ramas que se
crucen.

![Circuito a) del problema 3.34: fuente de 10 V y resistores de 1 Ω a 7 Ω con ramas que se cruzan.](img/cap03/fig-3-83a.png)

![Circuito b) del problema 3.34: fuente de 4 A y resistores de 1 Ω a 8 Ω con ramas que se cruzan.](img/cap03/fig-3-83b.png)

*Figura 3.83* Para el problema 3.34.

**3.35** Repita el problema 3.5 aplicando el análisis de lazos.

**3.36** Repita el problema 3.6 aplicando el análisis de lazos.

**3.37** Resuelva el problema 3.8 aplicando el análisis de lazos.

**3.38** Aplique el análisis de malla al circuito de la figura 3.84 y obtenga $I_o$. [ML]

![Circuito del problema 3.38: fuentes de 24 V, 9 V, 4 A y 2 A, resistores de 4 Ω, 3 Ω, 1 Ω, 2 Ω, 2 Ω, 1 Ω, 1 Ω y 4 Ω, corriente Io.](img/cap03/fig-3-84.png)

*Figura 3.84* Para el problema 3.38.

**3.39** Determine las corrientes de lazo $i_1$ e $i_2$, en el circuito que se muestra en la figura 3.85.

![Circuito del problema 3.39: fuentes de 10 V y 12 V, fuente dependiente 2Ix, resistores de 4 Ω, 6 Ω y 2 Ω, corrientes de lazo i1, i2.](img/cap03/fig-3-85.png)

*Figura 3.85* Para el problema 3.39.

<!-- p. 120 (PDF 148) -->

**3.40** Para la red puente de la figura 3.86, halle $i_o$ aplicando el análisis del lazo. [ML]

![Red puente del problema 3.40: fuente de 30 V, resistores de 2 kΩ, 6 kΩ, 6 kΩ, 2 kΩ, 4 kΩ y 4 kΩ, corriente io.](img/cap03/fig-3-86.png)

*Figura 3.86* Para el problema 3.40.

**3.41** Aplique el análisis de lazo para hallar $i$ en la figura 3.87. [ML]

![Circuito del problema 3.41: fuentes de 6 V y 8 V, resistores de 10 Ω, 2 Ω, 1 Ω, 4 Ω y 5 Ω, corrientes de lazo i1, i2, i3 y corriente i.](img/cap03/fig-3-87.png)

*Figura 3.87* Para el problema 3.41.

**3.42** Determine las corrientes de lazo en el circuito de la figura 3.88. [ML]

![Circuito del problema 3.42: fuentes de 12 V, 8 V y 6 V, resistores de 20 Ω, 30 Ω, 10 Ω, 30 Ω y 40 Ω, corrientes de lazo i1, i2, i3.](img/cap03/fig-3-88.png)

*Figura 3.88* Para el problema 3.42.

**3.43** Aplique el análisis de lazos para hallar $v_{ab}$ e $i_o$ en el circuito de la figura 3.89. [ML]

![Circuito del problema 3.43: dos fuentes de 80 V, resistores de 20 Ω y 30 Ω, tensión vab y corriente io.](img/cap03/fig-3-89.png)

*Figura 3.89* Para el problema 3.43.

**3.44** Aplique el análisis de lazos para obtener $i_o$ en el circuito de la figura 3.90.

![Circuito del problema 3.44: fuentes de 6 V, 12 V y 3 A, resistores de 2 Ω, 5 Ω, 1 Ω y 4 Ω, corriente io.](img/cap03/fig-3-90.png)

*Figura 3.90* Para el problema 3.44.

**3.45** Halle la corriente $i$ en el circuito de la figura 3.91. [ML]

![Circuito del problema 3.45: fuente de 30 V, fuente de 4 A, resistores de 4 Ω, 8 Ω, 2 Ω, 6 Ω, 3 Ω y 1 Ω, corriente i.](img/cap03/fig-3-91.png)

*Figura 3.91* Para el problema 3.45.

**3.46** Calcule las corrientes de lazos $i_1$ e $i_2$ en la figura 3.92.

![Circuito del problema 3.46: fuente de 12 V, resistores de 3 Ω, 6 Ω y 8 Ω, fuente dependiente 2vo, corrientes de lazo i1, i2.](img/cap03/fig-3-92.png)

*Figura 3.92* Para el problema 3.46.

<!-- p. 121 (PDF 149) -->

**3.47** Repita el problema 3.19 aplicando el análisis de lazo. [ML]

**3.48** Determine la corriente a través del resistor de $10\,\text{k}\Omega$ en el circuito de la figura 3.93
aplicando el análisis de lazo. [ML]

![Circuito del problema 3.48: fuentes de 12 V, 8 V y 6 V, resistores de 3 kΩ, 4 kΩ, 2 kΩ, 5 kΩ, 1 kΩ y 10 kΩ.](img/cap03/fig-3-93.png)

*Figura 3.93* Para el problema 3.48.

**3.49** Halle $v_o$ e $i_o$ en el circuito de la figura 3.94.

![Circuito del problema 3.49: fuente de 16 V, fuente dependiente 2io, resistores de 3 Ω, 1 Ω, 2 Ω y 2 Ω, tensión vo y corriente io.](img/cap03/fig-3-94.png)

*Figura 3.94* Para el problema 3.49.

**3.50** Aplique el análisis de lazo para hallar la corriente $i_o$ en el circuito de la figura 3.95. [ML]

![Circuito del problema 3.50: fuente de 60 V, fuente dependiente 3io, resistores de 4 Ω, 10 Ω, 2 Ω y 8 Ω, corriente io.](img/cap03/fig-3-95.png)

*Figura 3.95* Para el problema 3.50.

**3.51** Aplicar el análisis de lazo para hallar $v_o$ en el circuito de la figura 3.96.

![Circuito del problema 3.51: fuentes de 5 A, 40 V y 20 V, resistores de 2 Ω, 8 Ω, 1 Ω y 4 Ω, tensión de nodo vo.](img/cap03/fig-3-96.png)

*Figura 3.96* Para el problema 3.51.

**3.52** Aplique el análisis de lazos para hallar $i_1$, $i_2$ e $i_3$ en el circuito de la figura 3.97. [ML]

![Circuito del problema 3.52: fuente de 12 V, fuente de 3 A, fuente dependiente 2vo, resistores de 2 Ω, 4 Ω y 8 Ω, corrientes de lazo i1, i2, i3.](img/cap03/fig-3-97.png)

*Figura 3.97* Para el problema 3.52.

**3.53** Hallar las corrientes de lazo en el circuito de la figura 3.98 usando *MATLAB*. [ML]

![Circuito del problema 3.53: fuente de 12 V, fuente de 3 mA, resistores de 2 kΩ, 6 kΩ, 8 kΩ, 8 kΩ, 1 kΩ, 4 kΩ y 3 kΩ, corrientes de lazo I1 a I5.](img/cap03/fig-3-98.png)

*Figura 3.98* Para el problema 3.53.

<!-- p. 122 (PDF 150) -->

**3.54** Hallar las corrientes de lazos $i_1$, $i_2$ e $i_3$ en el circuito de la figura 3.99. [ML]

![Circuito del problema 3.54: fuentes de 12 V, 10 V y 12 V, resistores de 1 kΩ, corrientes de lazo i1, i2, i3.](img/cap03/fig-3-99.png)

*Figura 3.99* Para el problema 3.54.

**\*3.55** En el circuito de la figura 3.100, determinar $I_1$, $I_2$ e $I_3$. [ML]

![Circuito del problema 3.55: fuentes de 10 V, 8 V, 4 A y 1 A, resistores de 6 Ω, 12 Ω, 4 Ω y 2 Ω, corrientes I1, I2, I3.](img/cap03/fig-3-100.png)

*Figura 3.100* Para el problema 3.55.

**3.56** Determine $v_1$ y $v_2$, en el circuito de la figura 3.101.

![Circuito del problema 3.56: fuente de 12 V y resistores de 2 Ω, tensiones v1 y v2.](img/cap03/fig-3-101.png)

*Figura 3.101* Para el problema 3.56.

**3.57** En el circuito de la figura 3.102, halle los valores de $R$, $V_1$ y $V_2$ dado que $i_o = 18\,\text{mA}$.

![Circuito del problema 3.57: fuente de 100 V, resistor R en paralelo con 3 kΩ (tensión V1) y resistor de 4 kΩ (tensión V2), corriente io.](img/cap03/fig-3-102.png)

*Figura 3.102* Para el problema 3.57.

**3.58** Halle $i_1$, $i_2$ e $i_3$ en el circuito de la figura 3.103. [ML]

![Circuito del problema 3.58: fuente de 120 V, resistores de 10 Ω y 30 Ω en disposición circular, corrientes de lazo i1, i2, i3.](img/cap03/fig-3-103.png)

*Figura 3.103* Para el problema 3.58.

**3.59** Repita el problema 3.30 aplicando el análisis de lazo. [ML]

**3.60** Calcular la potencia disipada en cada resistor del circuito de la figura 3.104.

![Circuito del problema 3.60: fuente de 10 V, fuente dependiente 0.5io, resistores de 4 Ω, 8 Ω, 1 Ω y 2 Ω, corriente io.](img/cap03/fig-3-104.png)

*Figura 3.104* Para el problema 3.60.

**3.61** Calcular la ganancia de corriente $i_o/i_s$, en el circuito de la figura 3.105.

![Circuito del problema 3.61: fuente de corriente is, resistores de 30 Ω, 20 Ω, 10 Ω y 40 Ω, fuente dependiente 5vo, corriente io.](img/cap03/fig-3-105.png)

*Figura 3.105* Para el problema 3.61.

<!-- p. 123 (PDF 151) -->

**3.62** Hallar las corrientes de lazo $i_1$, $i_2$ e $i_3$ en la red de la figura 3.106. [ML]

![Red del problema 3.62: fuentes de 100 V y 40 V, fuente de 4 mA, fuente dependiente 2i1, resistores de 4 kΩ, 8 kΩ y 2 kΩ, corrientes de lazo i1, i2, i3.](img/cap03/fig-3-106.png)

*Figura 3.106* Para el problema 3.62.

**3.63** Hallar $v_x$ e $i_x$ en el circuito que se muestra en la figura 3.107.

![Circuito del problema 3.63: fuente de 50 V, fuente de 3 A, fuente dependiente vx/4, fuente dependiente 4ix, resistores de 10 Ω, 2 Ω y 5 Ω.](img/cap03/fig-3-107.png)

*Figura 3.107* Para el problema 3.63.

**3.64** Halle $v_o$ e $i_o$ en el circuito de la figura 3.108. [ML] [PS]

![Circuito del problema 3.64: fuente de 100 V, resistores de 50 Ω, 10 Ω, 10 Ω y 40 Ω, fuentes dependientes 4io y 0.2vo, fuente de 2 A.](img/cap03/fig-3-108.png)

*Figura 3.108* Para el problema 3.64.

**3.65** Use *MATLAB* para resolver las corrientes de lazo del circuito de la figura 3.109. [ML]

![Circuito del problema 3.65: fuentes de 6 V, 10 V, 12 V y 9 V, resistores de 1 Ω a 8 Ω, corrientes de lazo i1 a i5.](img/cap03/fig-3-109.png)

*Figura 3.109* Para el problema 3.65.

**3.66** Escriba el conjunto de ecuaciones de los lazos para el circuito de la figura 3.110. Use *MATLAB* para
determinar las corrientes de lazo. [ML]

![Circuito del problema 3.66: fuentes de 12 V, 24 V, 40 V, 30 V y 32 V, resistores de 2 Ω a 10 Ω, corrientes de lazo i1 a i5.](img/cap03/fig-3-110.png)

*Figura 3.110* Para el problema 3.66.

### Sección 3.6 Análisis nodal y de lazo por inspección

**3.67** Obtenga las ecuaciones de tensión de los nodos del circuito de la figura 3.111 por inspección. Después
determine $V_o$. [ML]

![Circuito del problema 3.67: fuente dependiente 3Vo, fuentes de 2 A y 4 A, resistores de 10 Ω, 4 Ω, 5 Ω y 2 Ω, tensión Vo.](img/cap03/fig-3-111.png)

*Figura 3.111* Para el problema 3.67.

**3.68** Halle la tensión $V_o$ en el circuito de la figura 3.112.

![Circuito del problema 3.68: fuentes de 4 A, 3 A y 24 V, resistores de 40 Ω, 10 Ω, 20 Ω y 25 Ω, tensión Vo.](img/cap03/fig-3-112.png)

*Figura 3.112* Para el problema 3.68.

<!-- p. 124 (PDF 152) -->

**3.69** En referencia al circuito que aparece en la figura 3.113, escriba las ecuaciones de tensión de los nodos
por inspección.

![Circuito del problema 3.69: fuentes de 20 mA, 5 mA y 10 mA, resistores de 1 kΩ, 4 kΩ, 4 kΩ, 2 kΩ y 2 kΩ, nodos v1, v2, v3.](img/cap03/fig-3-113.png)

*Figura 3.113* Para el problema 3.69.

**3.70** Escriba las ecuaciones de tensión de nodo por inspección y después determine los valores de $V_1$ y $V_2$
en el circuito de la figura 3.114.

![Circuito del problema 3.70: fuentes de 4 A y 2 A, fuente dependiente 4ix, conductancias de 1 S, 2 S y 5 S, nodos V1, V2.](img/cap03/fig-3-114.png)

*Figura 3.114* Para el problema 3.70.

**3.71** Escriba las ecuaciones de corriente de los lazos del circuito de la figura 3.115. Después determine los
valores de $i_1$, $i_2$ e $i_3$. [ML]

![Circuito del problema 3.71: fuentes de 10 V y 5 V, resistores de 5 Ω, 4 Ω, 1 Ω, 3 Ω y 2 Ω, corrientes de lazo i1, i2, i3.](img/cap03/fig-3-115.png)

*Figura 3.115* Para el problema 3.71.

**3.72** Por inspección, escriba las ecuaciones de corriente de los lazos del circuito de la figura 3.116.

![Circuito del problema 3.72: fuentes de 8 V, 4 V y 10 V, resistores de 5 Ω, 2 Ω, 4 Ω, 1 Ω y 4 Ω, corrientes de lazo i1 a i4.](img/cap03/fig-3-116.png)

*Figura 3.116* Para el problema 3.72.

**3.73** Escriba las ecuaciones de corriente de los lazos del circuito de la figura 3.117.

![Circuito del problema 3.73: fuentes de 6 V, 4 V, 2 V y 3 V, resistores de 1 Ω a 5 Ω, corrientes de lazo i1 a i4.](img/cap03/fig-3-117.png)

*Figura 3.117* Para el problema 3.73.

**3.74** Por inspección, obtenga las ecuaciones de corriente de los lazos del circuito de la figura 3.118.

![Circuito del problema 3.74: fuentes V1 a V4, resistores R1 a R8, corrientes de lazo i1 a i4.](img/cap03/fig-3-118.png)

*Figura 3.118* Para el problema 3.74.

### Sección 3.8 Análisis de circuitos con *PSpice*

**3.75** Use *PSpice* para resolver el problema 3.58. [PS]

**3.76** Use *PSpice* para resolver el problema 3.27.

<!-- p. 125 (PDF 153) -->

**3.77** Determine $V_1$ y $V_2$ en el circuito de la figura 3.119 usando *PSpice*.

![Circuito del problema 3.77: fuentes de 5 A y 2 A, fuente dependiente 2ix, resistores de 5 Ω, 2 Ω y 1 Ω, nodos V1, V2.](img/cap03/fig-3-119.png)

*Figura 3.119* Para el problema 3.77.

**3.78** Resuelva el problema 3.20 usando *PSpice*.

**3.79** Repita el problema 3.28 usando *PSpice*.

**3.80** Halle las tensiones nodales $v_1$ a $v_4$ en el circuito de la figura 3.120 usando *PSpice*. [ML]

![Circuito del problema 3.80: fuente de 8 A, fuente de 20 V, fuente dependiente 6Io, resistores de 10 Ω, 12 Ω, 4 Ω, 2 Ω y 1 Ω, nodos v1 a v4.](img/cap03/fig-3-120.png)

*Figura 3.120* Para el problema 3.80.

**3.81** Use *PSpice* para resolver el problema del ejemplo 3.4.

**3.82** Si la Schematics Netlist de una red es la siguiente, trace la red.

```text
R_R1     1   2   2K
R_R2     2   0   4K
R_R3     3   0   8K
R_R4     3   4   6K
R_R5     1   3   3K
V_VS     4   0   DC      100
I_IS     0   1   DC      4
F_F1     1   3   VF_F1   2
VF_F1    5   0   0V
E_E1     3   2   1       3     3
```

**3.83** El siguiente programa es la Schematics Netlist de un circuito particular. Trace el circuito y determine
la tensión en el nodo 2.

```text
R_R1   1   2   20
R_R2   2   0   50
R_R3   2   3   70
R_R4   3   0   30
V_VS   1   0   20V
I_IS   2   0   DC    2A
```

### Sección 3.9 Aplicaciones

**3.84** Calcule $v_o$ e $I_o$ en el circuito de la figura 3.121.

![Circuito del problema 3.84: fuente de 3 mV, resistor de 4 kΩ, fuente dependiente vo/100, fuente de corriente dependiente 50Io y resistor de 20 kΩ con tensión vo.](img/cap03/fig-3-121.png)

*Figura 3.121* Para el problema 3.84.

**3.85** Un amplificador de audio con una resistencia de $9\,\Omega$ suministra energía a un altavoz. ¿Cuál debería
ser la resistencia del altavoz para el suministro de la energía máxima? [e2d]

**3.86** Para el circuito transistorizado simplificado de la figura 3.122, calcule la tensión $v_o$.

![Circuito del problema 3.86: fuente de 30 mV, resistores de 1 kΩ, 2 kΩ y 5 kΩ, fuente de corriente dependiente 400I, tensión vo.](img/cap03/fig-3-122.png)

*Figura 3.122* Para el problema 3.86.

**3.87** Para el circuito de la figura 3.123, hallar la ganancia $v_o/v_s$.

![Circuito del problema 3.87: fuente vs, resistores de 2 kΩ, 500 Ω, 200 Ω y 400 Ω, fuente dependiente 60v1, tensiones v1 y vo.](img/cap03/fig-3-123.png)

*Figura 3.123* Para el problema 3.87.

<!-- p. 126 (PDF 154) -->

**\*3.88** Determinar la ganancia $v_o/v_s$ del circuito amplificador transistorizado de la figura 3.124.

![Circuito del problema 3.88: fuente vs, resistores de 200 Ω, 100 Ω, 2 kΩ y 10 kΩ, fuente dependiente vo/1 000, fuente de corriente dependiente 40Io, tensión vo.](img/cap03/fig-3-124.png)

*Figura 3.124* Para el problema 3.88.

**3.89** Para el circuito transistorizado que aparece en la figura 3.125, halle $I_B$ y $V_{CE}$. Sea
$\beta = 100$ y $V_{BE} = 0.7\,\text{V}$.

![Circuito del problema 3.89: transistor con fuentes de 3 V, 0.7 V y 15 V, resistores de 100 kΩ y 1 kΩ.](img/cap03/fig-3-125.png)

*Figura 3.125* Para el problema 3.89.

**3.90** Calcule $v_s$ en el transistor de la figura 3.126 dado que $v_o = 4\,\text{V}$, $\beta = 150$,
$V_{BE} = 0.7\,\text{V}$.

![Circuito del problema 3.90: transistor con fuente vs, resistores de 10 kΩ, 1 kΩ y 500 Ω, fuente de 18 V y tensión vo.](img/cap03/fig-3-126.png)

*Figura 3.126* Para el problema 3.90.

**3.91** Para el circuito transistorizado de la figura 3.127, hallar $I_B$, $V_{CE}$ y $v_o$. Suponga
$\beta = 200$, $V_{BE} = 0.7\,\text{V}$.

![Circuito del problema 3.91: transistor con fuentes de 3 V y 9 V, resistores de 6 kΩ, 2 kΩ, 5 kΩ y 400 Ω, corriente IB, tensiones VCE y vo.](img/cap03/fig-3-127.png)

*Figura 3.127* Para el problema 3.91.

**3.92** Hallar $I_B$ y $V_C$ en el circuito de la figura 3.128. Sea $\beta = 100$, $V_{BE} = 0.7\,\text{V}$.

![Circuito del problema 3.92: transistor con resistores de 10 kΩ, 5 kΩ y 4 kΩ, fuente de 12 V, corriente IB y tensión VC.](img/cap03/fig-3-128.png)

*Figura 3.128* Para el problema 3.92.

## Problemas de mayor extensión

**\*3.93** Rehaga el ejercicio 3.11 con los cálculos a mano.
