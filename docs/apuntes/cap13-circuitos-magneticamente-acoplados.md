# Capítulo 13: Circuitos magnéticamente acoplados

Hasta aquí dos partes de un circuito sólo se influían si una corriente pasaba de una a otra por un conductor.
Este capítulo agrega una segunda vía: el campo magnético de una bobina atraviesa a otra cercana y le induce una tensión, aunque no haya ningún contacto eléctrico entre ellas.
Ese efecto se describe con un solo parámetro nuevo, la **inductancia mutua** $M$, y una regla gráfica para el signo, la **convención de los puntos**.
Con esas dos herramientas el libro estudia el **transformador**: primero el lineal (de núcleo de aire), con su impedancia reflejada y sus equivalentes T y Π; después el **transformador ideal**, que sólo cambia tensiones, corrientes e impedancias en una proporción fija; luego el **autotransformador**, los bancos trifásicos, la simulación con PSpice y tres aplicaciones.

Para el curso de optimización de topología de redes, éste es el capítulo del elemento que une los niveles de tensión.
Una red de transmisión y distribución es una sucesión de subredes de 500, 220, 132, 66, 33 o 13.2 kV unidas por transformadores, y en el modelo de flujo de potencia cada uno de ellos queda reducido a dos piezas: una impedancia serie y un transformador ideal (sección 13.5).
La **impedancia reflejada** es el fundamento de esa reducción: una impedancia vista a través de un transformador ideal se multiplica o divide por el cuadrado de la relación de vueltas.
De esa misma regla se deduce el **sistema por unidad**, que elige las bases de tensión de cada nivel de modo que el transformador ideal desaparezca del modelo; estos apuntes lo presentan como extensión, junto con la impedancia de cortocircuito $u_k$ de los datos de placa y el desfase de 30° de las conexiones estrella-delta.
Un transformador que se conecta o desconecta, o cuya toma cambia, es una de las decisiones que un problema de optimización de topología puede tomar.

!!! note "Convención de estos apuntes: valores eficaces"
    Como desde el capítulo 11, los fasores de las secciones de transformadores son **eficaces** (rms): una tensión nominal de «2 400/120 V» o de «132/13.2 kV» son valores eficaces, y la potencia compleja es $\mathbf{S} = \mathbf{V}\mathbf{I}^*$, sin el factor $\tfrac12$.
    En las secciones 13.2 a 13.4 el libro resuelve algunos ejemplos con la amplitud de la fuente como módulo del fasor (por ejemplo, $60\cos(4t + 30^\circ)$ V se convierte en $60\angle 30^\circ$ V); así se mantienen aquí, porque el ejemplo de la energía necesita los valores instantáneos.
    Las relaciones de tensión y corriente de los acoplamientos son lineales y valen con cualquiera de las dos convenciones; sólo las potencias cambian en el factor $\tfrac12$.
    Las redes trifásicas balanceadas de los ejemplos originales se analizan con el **equivalente por fase** del [capítulo 12](cap12-circuitos-trifasicos.md); para fasores, impedancias y potencia compleja, ver los apuntes de los capítulos [9](cap09-senoides-y-fasores.md), [10](cap10-analisis-senoidal-en-estado-estable.md) y [11](cap11-analisis-de-potencia-de-ca.md).

## Objetivos

Al terminar el capítulo se puede:

- explicar el origen de la tensión mutua $M\,di/dt$ y por qué $M$ es la misma vista desde cualquiera de las dos bobinas;
- aplicar la convención de los puntos para dar signo a cada tensión mutua, y escribir las ecuaciones de lazo de un circuito con bobinas acopladas, incluso cuando una corriente de lazo recorre las dos;
- calcular la inductancia de dos bobinas acopladas en serie, la energía almacenada y el coeficiente de acoplamiento $k$, y justificar que $k \le 1$;
- calcular la impedancia de entrada de un transformador lineal con su impedancia reflejada, y reemplazar dos bobinas acopladas por su equivalente T o Π;
- usar las relaciones del transformador ideal ($\mathbf{V}_2 = n\mathbf{V}_1$, $\mathbf{I}_2 = \mathbf{I}_1/n$, $\mathbf{Z}_{\text{ent}} = \mathbf{Z}_L/n^2$) con los signos que dictan los puntos, y reflejar un circuito entero de un lado al otro;
- reconocer cuándo no se puede reflejar (una conexión directa entre primario y secundario) y resolver ese caso por lazos;
- obtener la impedancia serie de un transformador de potencia a partir de su $u_k$, y pasar un circuito con transformadores al sistema por unidad;
- calcular tensiones, corrientes y potencia de los devanados de un autotransformador, y explicar por qué es más pequeño que un transformador de dos devanados de la misma potencia;
- relacionar tensiones y corrientes de línea en las cuatro conexiones trifásicas, y calcular el desfase de 30° de una conexión estrella-delta;
- simular bobinas acopladas y transformadores ideales en ngspice (o PSpice);
- dimensionar un transformador de aislamiento, de acoplamiento de impedancias o de distribución.

## 13.1 Introducción

En los capítulos anteriores los lazos de un circuito se afectaban porque compartían ramas: el acoplamiento era **conductivo**.
Si dos bobinas están cerca, la corriente variable de una produce un flujo magnético que atraviesa a la otra y le induce una tensión; se dice entonces que están **acopladas magnéticamente**, aunque estén aisladas entre sí.
El dispositivo que aprovecha ese efecto es el **transformador**, que lleva energía de un circuito a otro sin conexión eléctrica.
Sirve para elevar o reducir tensiones y corrientes de ca (su uso en las redes de potencia), para aislar una parte de un circuito de otra y para adaptar impedancias (sus usos en electrónica).

```mermaid
flowchart LR
    A["13.2 Inductancia mutua<br/>v2 = M di1/dt, puntos"] --> B["13.3 Energía<br/>w = ½L1i1² + ½L2i2² ± Mi1i2<br/>k = M/√(L1L2) ≤ 1"]
    A --> C["13.4 Transformador lineal<br/>ZR = ω²M²/(R2 + jωL2 + ZL)<br/>equivalentes T y Π"]
    B --> D["13.5 Transformador ideal<br/>k = 1, L → ∞<br/>V2 = nV1, I2 = I1/n, ZL/n²"]
    C --> D
    D --> E["13.6 Autotransformador"]
    D --> F["13.7 Trifásicos<br/>Y-Y, Δ-Δ, Y-Δ, Δ-Y"]
    D --> G["Más allá del libro:<br/>uk, por unidad, desfase de 30°"]
    D --> H["13.8 PSpice<br/>13.9 Aplicaciones"]
```

*Libro: sección 13.1, pp. 556–557.*

## 13.2 Inductancia mutua

### Una sola bobina: autoinductancia

Una bobina de $N$ vueltas por la que circula una corriente $i$ produce un flujo magnético $\phi$ que la atraviesa (figura 13.1 del libro).
Por la ley de Faraday, la tensión inducida es proporcional a $N$ y a la rapidez con que cambia el flujo:

$$
v = N\frac{d\phi}{dt}
\tag{13.1}
$$

Como el flujo lo produce la propia corriente, se puede aplicar la regla de la cadena, $d\phi/dt = (d\phi/di)(di/dt)$ (ecuación 13.2 del libro), y se llega a la relación del inductor del capítulo 6:

$$
v = L\frac{di}{dt},
\qquad
L = N\frac{d\phi}{di}
\tag{13.3, 13.4}
$$

$L$ se llama **autoinductancia** porque vincula la tensión de una bobina con la corriente de esa misma bobina.

### Dos bobinas: el flujo que se comparte

Sean ahora dos bobinas cercanas, de $N_1$ y $N_2$ vueltas, y supóngase primero que sólo la bobina 1 lleva corriente (figura 13.2 del libro).
El flujo $\phi_1$ que produce $i_1$ se divide en una parte $\phi_{11}$, que sólo atraviesa la bobina 1, y una parte $\phi_{12}$, que atraviesa las dos:

$$
\phi_1 = \phi_{11} + \phi_{12}
\tag{13.5}
$$

La bobina 1 ve todo $\phi_1$, y la bobina 2 sólo $\phi_{12}$; por Faraday y la regla de la cadena,

$$
v_1 = N_1\frac{d\phi_1}{dt} = L_1\frac{di_1}{dt},
\qquad
v_2 = N_2\frac{d\phi_{12}}{dt} = M_{21}\frac{di_1}{dt}
\tag{13.8, 13.9}
$$

con

$$
M_{21} = N_2\frac{d\phi_{12}}{di_1}
\tag{13.10}
$$

$M_{21}$ se llama **inductancia mutua** y mide cuánto afecta la corriente de la bobina 1 a la bobina 2: el primer subíndice dice dónde aparece la tensión y el segundo qué corriente la produce.
La tensión $v_2 = M_{21}\,di_1/dt$ es la tensión mutua **a circuito abierto** de la bobina 2 (ecuación 13.11).

Si es la bobina 2 la que lleva corriente y la 1 está abierta (figura 13.3 del libro), el razonamiento es el mismo con los papeles cambiados: $\phi_2 = \phi_{21} + \phi_{22}$, la bobina 2 ve todo el flujo ($v_2 = L_2\,di_2/dt$) y la 1 sólo $\phi_{21}$:

$$
M_{12} = N_1\frac{d\phi_{21}}{di_2},
\qquad
v_1 = M_{12}\frac{di_2}{dt}
\tag{13.15, 13.16}
$$

La sección 13.3 demuestra, con un argumento de energía, que las dos mutuas son iguales:

$$
M_{12} = M_{21} = M
\tag{13.17}
$$

$M$ se mide en henrys, es siempre positiva y sólo produce tensión si la corriente **varía**: en cd en estado estable una bobina es un cortocircuito, y dos bobinas acopladas no se transmiten nada.
Esta última observación es la base del aislamiento de cd de la sección 13.9.

### La convención de los puntos

El signo de $L\,di/dt$ lo fija la convención pasiva, porque tensión y corriente se refieren a los mismos dos terminales.
La tensión mutua, en cambio, relaciona la corriente de un par de terminales con la tensión de otro par, y su signo depende de cómo están arrolladas físicamente las dos bobinas, algo que un diagrama de circuito no muestra.
La solución es marcar con un **punto** un terminal de cada bobina, elegido de modo que corrientes que entran por los dos puntos producen flujos que se suman.
Con esa marca, la regla es:

> «Si una corriente entra a la terminal marcada de la bobina, la polaridad de referencia para la tensión mutua en la segunda bobina es positiva en la terminal con la marca de la segunda bobina.» (p. 559)

Dicho de otro modo: la corriente que **entra** por un punto induce en la otra bobina una tensión con el $+$ en **su** punto; si la corriente **sale** por el punto, el $+$ queda en el terminal sin punto.
La figura 13.5 del libro recorre los cuatro casos.

![Figura 13.5: cuatro pares de bobinas acopladas con inductancia mutua M. a) i1 entra por el punto superior de la bobina 1; la bobina 2 tiene el punto arriba y la tensión v2, + arriba, vale M di1/dt. b) i1 entra por el punto de la bobina 1, pero el punto de la bobina 2 está abajo; con el + arriba, v2 = −M di1/dt. c) i2 entra por la derecha a la bobina 2, cuyo punto está abajo; la bobina 1 tiene el punto arriba y v1, + arriba, vale −M di2/dt. d) i2 entra por la derecha a la bobina 2, con los dos puntos abajo; v1, + arriba, vale M di2/dt.](img/cap13/fig-13-05.png)

En c), $i_2$ entra por el terminal de arriba de la bobina 2, que no tiene punto: es lo mismo que si saliera por el punto, y la tensión mutua es positiva en el terminal **sin** punto de la bobina 1; con la referencia $+$ en el punto, lleva signo menos.
En d), $i_2$ también entra por el terminal sin punto, pero ahora el $+$ de $v_1$ está en el terminal sin punto de la bobina 1, y el signo es positivo.

!!! tip "Procedimiento para el signo de la tensión mutua"
    1. Determinar si la corriente que **produce** la tensión mutua entra por el punto de su bobina o sale.
    2. Si entra, la tensión mutua en la otra bobina tiene el $+$ en el punto; si sale, en el terminal sin punto.
    3. Comparar con la referencia de tensión (o con el sentido en que se recorre la LTK): si coinciden, $+M\,di/dt$ (en fasores, $+j\omega M\mathbf{I}$); si no, con signo menos.

    Cuando el diagrama resulta confuso, conviene redibujar sólo las dos bobinas con la corriente que interesa, como hace el libro en la figura 13.12.

### Bobinas acopladas en serie

Si las dos bobinas están en serie, la misma corriente las recorre a las dos y cada una suma a su autoinducción la tensión mutua de la otra.
Si la corriente entra por los dos puntos (o sale por los dos), los flujos se refuerzan; si entra por un punto y sale por el otro, se oponen (figura 13.6 del libro):

![Figura 13.6: dos bobinas L1 y L2 en serie con inductancia mutua M. a) La corriente i entra por el punto de L1 y por el punto de L2; la marca (+) indica que la tensión mutua se suma. b) La corriente entra por el punto de L1 y sale por el punto de L2, que está a la derecha; la marca (−) indica que la tensión mutua se resta.](img/cap13/fig-13-06.png)

$$
L = L_1 + L_2 + 2M \quad \text{(serie aditiva)}
\tag{13.18}
$$

$$
L = L_1 + L_2 - 2M \quad \text{(serie opositiva)}
\tag{13.19}
$$

Las dos fórmulas se deducen de la regla de los puntos.
En la conexión aditiva, $i$ entra por el punto de las dos bobinas, y la tensión mutua de cada una tiene el $+$ en su punto, el mismo terminal por el que entra la corriente y en el que está el $+$ de su tensión autoinducida:

$$
v_1 = L_1\frac{di}{dt} + M\frac{di}{dt},
\qquad
v_2 = L_2\frac{di}{dt} + M\frac{di}{dt}
$$

$$
v = v_1 + v_2 = (L_1 + L_2 + 2M)\frac{di}{dt}
$$

En la conexión opositiva, $i$ sale por el punto de la bobina 2: la tensión que induce en la bobina 1 tiene el $+$ en el terminal sin punto y se resta de $L_1\,di/dt$.
A su vez, $i$ entra por el punto de la bobina 1, y la tensión que induce en la bobina 2 tiene el $+$ en el punto de ésta, que es el terminal por el que la corriente sale: también se resta.
Cada bobina pierde $M\,di/dt$ y la suma es $(L_1 + L_2 - 2M)\,di/dt$.

El $2M$ aparece porque hay dos tensiones mutuas: la que la bobina 1 induce en la 2 y la que la 2 induce en la 1.
Medir la inductancia en serie de las dos formas es una manera práctica de obtener $M$: la diferencia entre las dos lecturas es $4M$.
Con las bobinas del ejemplo 13.5 ($L_1 = 10$ H, $L_2 = 4$ H, $M = 2$ H), la serie aditiva mide $10 + 4 + 4 = 18$ H y la opositiva $10 + 4 - 4 = 10$ H; la diferencia, 8 H, es $4M$.
La conexión que da la lectura mayor es, además, la que tiene la corriente entrando por los dos puntos: así se ubican los puntos de un par de bobinas sin marcar.

### Las ecuaciones de dos bobinas acopladas

Con una resistencia en serie con cada bobina y las dos corrientes entrando por los puntos (figura 13.7 del libro), la LTK en cada bobina da

$$
v_1 = i_1R_1 + L_1\frac{di_1}{dt} + M\frac{di_2}{dt},
\qquad
v_2 = i_2R_2 + L_2\frac{di_2}{dt} + M\frac{di_1}{dt}
\tag{13.20}
$$

y en el dominio de la frecuencia

$$
\mathbf{V}_1 = (R_1 + j\omega L_1)\mathbf{I}_1 + j\omega M\mathbf{I}_2,
\qquad
\mathbf{V}_2 = j\omega M\mathbf{I}_1 + (R_2 + j\omega L_2)\mathbf{I}_2
\tag{13.21}
$$

Cada bobina se comporta como su impedancia propia $j\omega L$ más una **fuente de tensión controlada por la corriente** de la otra bobina, de valor $\pm j\omega M\mathbf{I}$.
Con esa lectura, un circuito con acoplamientos se resuelve con el análisis de lazo del capítulo 10 sin elementos nuevos, salvo la atención a los signos.
El análisis de lazo conviene más que el nodal, porque las tensiones mutuas dependen de corrientes de rama, que en el análisis de lazo ya son incógnitas.

En el circuito de la figura 13.8 del libro, una fuente con impedancia $\mathbf{Z}_1$ alimenta la bobina 1 y la bobina 2 cierra sobre una carga $\mathbf{Z}_L$; con las dos corrientes de lazo en sentido horario, $\mathbf{I}_1$ entra por el punto de su bobina y $\mathbf{I}_2$ sale del suyo, así que la mutua lleva signo menos:

$$
\mathbf{V} = (\mathbf{Z}_1 + j\omega L_1)\mathbf{I}_1 - j\omega M\mathbf{I}_2,
\qquad
0 = -j\omega M\mathbf{I}_1 + (\mathbf{Z}_L + j\omega L_2)\mathbf{I}_2
\tag{13.22}
$$

El libro, como la mayoría de los textos de circuitos, toma $M$ y los puntos como datos del problema, igual que $R$, $L$ y $C$: calcularlos exige la teoría electromagnética y la geometría real de las bobinas.

### Ejemplo 13.1 del libro: dos lazos unidos sólo por la mutua

Se piden las corrientes de lazo $\mathbf{I}_1$ e $\mathbf{I}_2$ del circuito de la figura 13.9, cuyos dos lazos no comparten ninguna rama (pp. 561–562).

![Figura 13.9: fuente de 12∠0° V a la izquierda, con el + arriba; arriba, un capacitor de −j4 Ω hasta la bobina de j5 Ω, que baja con el punto en su terminal superior. A la derecha, la bobina de j6 Ω, con el punto arriba, cierra el lazo 2 con un resistor de 12 Ω. Una flecha curva marca la mutua j3 Ω entre las dos bobinas; corrientes de lazo I1 e I2 en sentido horario.](img/cap13/fig-13-09.png)

*Planteo.*
Las incógnitas son las dos corrientes de lazo, en sentido horario.
El lazo 1 contiene la fuente de $12\angle 0^\circ$ V, el capacitor de $-j4\,\Omega$ y la bobina de $j5\,\Omega$; el lazo 2, la bobina de $j6\,\Omega$ y el resistor de 12 Ω.
Lo único que los vincula es la mutua, $j\omega M = j3\,\Omega$.
$\mathbf{I}_1$ baja por la bobina de $j5\,\Omega$ y entra por su punto, que está arriba.
$\mathbf{I}_2$, horaria, sube por la bobina de $j6\,\Omega$ y **sale** por su punto, también arriba: equivale a una corriente $-\mathbf{I}_2$ que entra por él.
Con el $+$ de cada tensión en el punto de su bobina, (13.21) da

$$
\mathbf{V}_A = j5\,\mathbf{I}_1 + j3\,(-\mathbf{I}_2),
\qquad
\mathbf{V}_B = j6\,(-\mathbf{I}_2) + j3\,\mathbf{I}_1
$$

donde $\mathbf{V}_A$ es la tensión de la bobina de $j5\,\Omega$ y $\mathbf{V}_B$ la de la bobina de $j6\,\Omega$, las dos con el $+$ arriba.

*Ecuaciones.*
El lazo 1 sube por la fuente, pasa por el capacitor y baja por la bobina A en el sentido de su referencia:

$$
-12 - j4\,\mathbf{I}_1 + \mathbf{V}_A = 0
\quad\Rightarrow\quad
j\mathbf{I}_1 - j3\,\mathbf{I}_2 = 12
$$

El lazo 2 sube por la bobina B, contra su referencia, y baja por el resistor:

$$
-\mathbf{V}_B + 12\,\mathbf{I}_2 = 0
\quad\Rightarrow\quad
-j3\,\mathbf{I}_1 + (12 + j6)\,\mathbf{I}_2 = 0
$$

Son las ecuaciones (13.1.1) y (13.1.2) del libro.
El término mutuo, $-j3$, lleva signo menos en las dos, porque una corriente de lazo entra por su punto y la otra sale; la matriz de coeficientes es simétrica.

*Solución.*
La segunda ecuación da $\mathbf{I}_1$ en función de $\mathbf{I}_2$, y la primera queda con una sola incógnita:

$$
\mathbf{I}_1 = \frac{12 + j6}{j3}\,\mathbf{I}_2 = (2 - j4)\,\mathbf{I}_2,
\qquad
j(2 - j4)\,\mathbf{I}_2 - j3\,\mathbf{I}_2 = (4 - j)\,\mathbf{I}_2 = 12
$$

$$
\mathbf{I}_2 = \frac{12}{4 - j} = 2.8235 + j0.7059 = 2.910\angle 14.04^\circ\,\text{A}
$$

$$
\mathbf{I}_1 = (2 - j4)\,\mathbf{I}_2 = 8.4706 - j9.8824 = 13.02\angle{-49.40^\circ}\,\text{A}
$$

(el libro redondea la última cifra y escribe $13.01\angle{-49.39^\circ}$ A).

*Verificación.*
La tensión de cada bobina se calcula por dos caminos.
Con las corrientes, $\mathbf{V}_A = j5\,\mathbf{I}_1 - j3\,\mathbf{I}_2 = 51.53 + j33.88$ V; por el resto del lazo 1, $12 + j4\,\mathbf{I}_1 = 51.53 + j33.88$ V.
Del mismo modo, $\mathbf{V}_B = -j6\,\mathbf{I}_2 + j3\,\mathbf{I}_1 = 33.88 + j8.47$ V, que es $12\,\mathbf{I}_2$, la tensión del resistor.

El balance de potencia compleja también cierra (con los fasores tomados como eficaces; con amplitudes, todas las potencias valen la mitad).
Con $\lvert\mathbf{I}_1\rvert^2 = 169.412\,\text{A}^2$ y $\lvert\mathbf{I}_2\rvert^2 = 8.4706\,\text{A}^2$, la fuente entrega $12\,\mathbf{I}_1^* = 101.65 + j118.59$ VA y el resistor disipa $12\,\lvert\mathbf{I}_2\rvert^2 = 101.65$ W.
El capacitor absorbe $-4\,\lvert\mathbf{I}_1\rvert^2 = -677.65$ var.
Las dos bobinas, juntas, absorben $\mathbf{V}_A\mathbf{I}_1^* + \mathbf{V}_B(-\mathbf{I}_2)^*$, que no tiene parte real y cuya parte imaginaria es

$$
5\,\lvert\mathbf{I}_1\rvert^2 + 6\,\lvert\mathbf{I}_2\rvert^2 - 2(3)\operatorname{Re}(\mathbf{I}_1\mathbf{I}_2^*) = 847.059 + 50.824 - 101.647 = 796.24\,\text{var}
$$

con $\operatorname{Re}(\mathbf{I}_1\mathbf{I}_2^*) = 16.941\,\text{A}^2$.
La suma, $796.24 - 677.65 = 118.59$ var, es la potencia reactiva de la fuente.
Toda la potencia activa llega al resistor a través del acoplamiento: el lazo 2 no tiene fuente ni conexión con el lazo 1.

??? example "Código del ejemplo 13.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_1.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_1.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_1.m"
        ```

#### Problema de práctica 13.1: la tensión de salida de dos lazos acoplados

Se pide la tensión $\mathbf{V}_o$ del circuito de la figura 13.10, de dos lazos unidos sólo por la mutua (p. 562).
Respuesta del libro: $\mathbf{V}_o = 0.6\angle{-90^\circ}$ V.

![Figura 13.10: fuente de 6∠90° V a la izquierda, con el + arriba; resistor de 4 Ω arriba hasta la bobina de j8 Ω, que baja con el punto en su terminal superior. A la derecha, la bobina de j5 Ω, con el punto en su terminal inferior, cierra el lazo 2 con un resistor de 10 Ω, sobre el que se mide Vo, + arriba. Una flecha curva marca la mutua j1 Ω; corrientes de lazo I1 e I2 en sentido horario.](img/cap13/fig-13-10.png)

*Planteo.*
El lazo 1 contiene la fuente de $6\angle 90^\circ = j6$ V, el resistor de 4 Ω y la bobina de $j8\,\Omega$; el lazo 2, la bobina de $j5\,\Omega$ y el resistor de 10 Ω, con $j\omega M = j1\,\Omega$.
$\mathbf{I}_1$, horaria, baja por la bobina de $j8\,\Omega$ y entra por su punto, que está arriba.
$\mathbf{I}_2$, horaria, sube por la bobina de $j5\,\Omega$ y entra por su punto, que está abajo.
Las dos corrientes entran por los puntos, y la mutua lleva signo $+$.
Con el $+$ de cada tensión en el punto de su bobina, $\mathbf{V}_A = j8\,\mathbf{I}_1 + j\,\mathbf{I}_2$ es la de la bobina de $j8\,\Omega$ y $\mathbf{V}_B = j5\,\mathbf{I}_2 + j\,\mathbf{I}_1$ la de la bobina de $j5\,\Omega$.

*Ecuaciones.*
El lazo 1 baja por la bobina A en el sentido de su referencia, y el lazo 2 sube por la bobina B desde su punto, también en el sentido de su referencia:

$$
(4 + j8)\,\mathbf{I}_1 + j\,\mathbf{I}_2 = j6,
\qquad
j\,\mathbf{I}_1 + (10 + j5)\,\mathbf{I}_2 = 0,
\qquad
\mathbf{V}_o = 10\,\mathbf{I}_2
$$

*Solución.*
La segunda ecuación da $\mathbf{I}_1 = -\dfrac{10 + j5}{j}\,\mathbf{I}_2 = (-5 + j10)\,\mathbf{I}_2$, y en la primera $(4 + j8)(-5 + j10) = -100$:

$$
(-100 + j)\,\mathbf{I}_2 = j6
\quad\Rightarrow\quad
\mathbf{I}_2 = \frac{j6}{-100 + j} = 0.00059994 - j0.059994 = 0.059997\angle{-89.43^\circ}\,\text{A}
$$

$$
\mathbf{V}_o = 10\,\mathbf{I}_2 = 0.59997\angle{-89.43^\circ}\,\text{V},
\qquad
\mathbf{I}_1 = (-5 + j10)\,\mathbf{I}_2 = 0.59694 + j0.30597 = 0.6708\angle 27.14^\circ\,\text{A}
$$

El libro aproxima $-100 + j \approx -100$ y obtiene $\mathbf{I}_2 = -j0.06$ A y $\mathbf{V}_o = 0.6\angle{-90^\circ}$ V.
Es el circuito del ejemplo 13.6, que lo resuelve con la red T y con $\mathbf{I}_2$ en sentido antihorario: allí $\mathbf{I}_2$ tiene el signo opuesto y $\mathbf{V}_o$ es el mismo.

*Verificación.*
Con fasores eficaces, la fuente entrega $\operatorname{Re}(j6\,\mathbf{I}_1^*) = 6\,(0.30597) = 1.8358$ W.
Los resistores disipan $4\,(0.6708)^2 + 10\,(0.059997)^2 = 1.7998 + 0.0360 = 1.8358$ W, lo mismo; las bobinas acopladas no absorben potencia promedio.
Un análisis `.ac` en ngspice con $\omega = 1$ rad/s ($L_1 = 8$ H, $L_2 = 5$ H, $k = 1/\sqrt{40} = 0.1581$, el primer nodo de cada bobina en su punto) da $\mathbf{V}_o = 0.0059994 - j0.59994$ V.

??? example "Código del problema de práctica 13.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_1.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_1.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_1.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_1.m"
        ```

### Ejemplo 13.2 del libro: una corriente de lazo que recorre las dos bobinas

Se piden las corrientes de lazo del circuito de la figura 13.11.
Es el caso que requiere más atención: la bobina de $j6\,\Omega$ está en la rama común a los dos lazos, y la de $j8\,\Omega$ sólo en el lazo 2, así que $\mathbf{I}_2$ pasa por las dos bobinas y se induce tensión a sí misma a través de la mutua.

![Figura 13.11: fuente de 100∠0° V a la izquierda; arriba, resistor de 4 Ω y capacitor de −j3 Ω hasta el nodo central. Del nodo central baja la bobina de j6 Ω, con el punto en su terminal superior. Del nodo central sale hacia la derecha la bobina de j8 Ω, con el punto en su terminal derecho, y después baja un resistor de 5 Ω. Una flecha curva marca la mutua j2 Ω entre las dos bobinas. Corrientes de lazo I1 e I2 en sentido horario.](img/cap13/fig-13-11.png)

*Planteo.*
En lugar de seguir el razonamiento del libro (una tensión mutua por cada corriente de lazo), conviene escribir primero la tensión de cada **bobina** en función de las corrientes de **rama**, y sólo después recorrer los lazos.
Sean $\mathbf{I}_A = \mathbf{I}_1 - \mathbf{I}_2$ la corriente de la bobina de $j6\,\Omega$, que baja y por lo tanto entra por su punto, e $\mathbf{I}_B = \mathbf{I}_2$ la de la bobina de $j8\,\Omega$, que va de izquierda a derecha y por lo tanto **sale** por su punto (equivale a una corriente $-\mathbf{I}_2$ entrando por el punto).
Con la referencia $+$ en el punto de cada bobina, (13.21) da

$$
\mathbf{V}_A = j6\,\mathbf{I}_A + j2\,(-\mathbf{I}_2),
\qquad
\mathbf{V}_B = j8\,(-\mathbf{I}_2) + j2\,\mathbf{I}_A
$$

donde $\mathbf{V}_A$ tiene el $+$ arriba y $\mathbf{V}_B$ el $+$ a la derecha.

*Ecuaciones de lazo.*
El lazo 1 baja por la bobina A en el sentido de su referencia:

$$
100 = (4 - j3)\mathbf{I}_1 + \mathbf{V}_A = (4 + j3)\mathbf{I}_1 - j8\,\mathbf{I}_2
$$

El lazo 2 recorre la bobina B de izquierda a derecha (contra su referencia, signo menos), baja por el resistor de 5 Ω y sube por la bobina A (otra vez contra su referencia):

$$
0 = -\mathbf{V}_B + 5\mathbf{I}_2 - \mathbf{V}_A = -j8\,\mathbf{I}_1 + (5 + j18)\,\mathbf{I}_2
$$

Son las ecuaciones (13.2.1) y (13.2.2) del libro.
El $j18$ reúne $j6 + j8$ de las dos autoinducciones y $2 \times j2$ de las dos mutuas, que se suman porque, para $\mathbf{I}_2$, las dos bobinas forman una serie aditiva: sale por los dos puntos.
El $-j8$ fuera de la diagonal junta la autoinducción compartida ($-j6$) con la mutua que $\mathbf{I}_1$ induce en la bobina B ($-j2$).

*Solución.*
Con el determinante $\Delta = (4 + j3)(5 + j18) - (-j8)^2 = 30 + j87$,

$$
\mathbf{I}_1 = \frac{100\,(5 + j18)}{30 + j87} = 20.30\angle 3.50^\circ\,\text{A},
\qquad
\mathbf{I}_2 = \frac{j800}{30 + j87} = 8.693\angle 19.03^\circ\,\text{A}
$$

*Verificación.*
Un análisis `.ac` en ngspice con $\omega = 1$ rad/s ($L_A = 6$ H, $L_B = 8$ H, $C = 1/3$ F y una línea `K` con $k = 2/\sqrt{48} = 0.2887$) da $\mathbf{I}_1 = 20.262 + j1.240$ A e $\mathbf{I}_2 = 8.218 + j2.834$ A, los mismos valores.
El balance de potencia también cierra: la fuente entrega $\operatorname{Re}(100\,\mathbf{I}_1^*) = 2026.2$ W, y los resistores disipan $4\,|\mathbf{I}_1|^2 + 5\,|\mathbf{I}_2|^2 = 1648.4 + 377.9 = 2026.2$ W; las bobinas acopladas, como el capacitor, no absorben potencia promedio.

??? example "Código del ejemplo 13.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_2.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_2.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_2.m"
        ```

#### Problema de práctica 13.2: una bobina acoplada en la rama común

Se piden las corrientes $\mathbf{I}_1$ e $\mathbf{I}_2$ del circuito de la figura 13.13, en el que la bobina de $j6\,\Omega$ está en la rama común a los dos lazos (p. 563).
Respuesta del libro: $\mathbf{I}_1 = 2.15\angle 86.56^\circ$ A, $\mathbf{I}_2 = 3.23\angle 86.56^\circ$ A.

![Figura 13.13: fuente de 12∠60° V a la izquierda, con el + arriba; arriba, un resistor de 5 Ω y una bobina horizontal de j2 Ω, con el punto en su terminal izquierdo, hasta el nodo central. Del nodo central baja la bobina de j6 Ω, con el punto en su terminal inferior. A la derecha, un capacitor de −j4 Ω cierra el lazo 2. Una flecha curva marca la mutua j3 Ω entre las dos bobinas; corrientes de lazo I1 e I2 en sentido horario.](img/cap13/fig-13-13.png)

*Planteo.*
Como en el ejemplo 13.2, primero se escribe la tensión de cada bobina con las corrientes que entran por sus puntos.
La bobina A ($j2\,\Omega$) lleva $\mathbf{I}_1$ de izquierda a derecha, que entra por su punto.
La bobina B ($j6\,\Omega$) lleva $\mathbf{I}_1 - \mathbf{I}_2$ hacia abajo, que sale por su punto: la corriente que entra por el punto es $\mathbf{I}_B = \mathbf{I}_2 - \mathbf{I}_1$.
Con el $+$ en el punto de cada bobina,

$$
\mathbf{V}_A = j2\,\mathbf{I}_1 + j3\,(\mathbf{I}_2 - \mathbf{I}_1),
\qquad
\mathbf{V}_B = j6\,(\mathbf{I}_2 - \mathbf{I}_1) + j3\,\mathbf{I}_1
$$

*Ecuaciones.*
El lazo 1 recorre la bobina A en el sentido de su referencia y baja por la bobina B, contra la suya; el lazo 2 sube por la bobina B, en el sentido de su referencia, y baja por el capacitor:

$$
-12\angle 60^\circ + 5\,\mathbf{I}_1 + \mathbf{V}_A - \mathbf{V}_B = 0
\quad\Rightarrow\quad
(5 + j2)\,\mathbf{I}_1 - j3\,\mathbf{I}_2 = 12\angle 60^\circ
$$

$$
\mathbf{V}_B - j4\,\mathbf{I}_2 = 0
\quad\Rightarrow\quad
-j3\,\mathbf{I}_1 + j2\,\mathbf{I}_2 = 0
$$

El $j2$ de la diagonal del lazo 1 reúne $j2 + j6$ de las dos autoinducciones y $-2 \times j3$ de las dos mutuas: para $\mathbf{I}_1$, que entra por el punto de A y sale por el de B, las dos bobinas forman una serie opositiva.

*Solución.*
La segunda ecuación da $\mathbf{I}_2 = 1.5\,\mathbf{I}_1$, y la primera queda $(5 + j2 - j4.5)\,\mathbf{I}_1 = (5 - j2.5)\,\mathbf{I}_1 = 12\angle 60^\circ$:

$$
\mathbf{I}_1 = \frac{12\angle 60^\circ}{5.5902\angle{-26.57^\circ}} = 2.1466\angle 86.57^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 1.5\,\mathbf{I}_1 = 3.2199\angle 86.57^\circ\,\text{A}
$$

(el libro redondea la última cifra y escribe $2.15\angle 86.56^\circ$ A y $3.23\angle 86.56^\circ$ A).
Las dos corrientes están en fase porque su cociente, 1.5, es real.

*Verificación.*
Con fasores eficaces, la fuente entrega $\operatorname{Re}(12\angle 60^\circ \cdot \mathbf{I}_1^*) = 12\,(2.1466)\cos(26.57^\circ) = 23.04$ W, y el resistor disipa $5\,(2.1466)^2 = 5\,(4.608) = 23.04$ W.
Un análisis `.ac` en ngspice con $\omega = 1$ rad/s ($L_A = 2$ H, $L_B = 6$ H, $C = 0.25$ F, $k = 3/\sqrt{12} = 0.8660$) da $\mathbf{I}_1 = 0.12862 + j2.14277$ A e $\mathbf{I}_2 = 0.19292 + j3.21415$ A.

??? example "Código del problema de práctica 13.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_2.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_2.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_2.m"
        ```

*Libro: sección 13.2, ecuaciones (13.1)–(13.22), figuras 13.1–13.13, ejemplos 13.1 y 13.2, pp. 557–563.*

## 13.3 Energía en un circuito acoplado

### La energía de dos bobinas

Un inductor solo guarda $w = \tfrac12 Li^2$ (ecuación 13.23, del capítulo 6).
Para dos bobinas acopladas (figura 13.14 del libro), el libro calcula la energía llevando las corrientes desde cero hasta sus valores finales $I_1$ e $I_2$ en dos etapas, con las dos corrientes entrando por los puntos:

- primero sube $i_1$ con $i_2 = 0$; la bobina 2 no lleva corriente, así que no absorbe energía, y la 1 acumula $\tfrac12 L_1I_1^2$, igual que un inductor aislado (ecuaciones 13.24 y 13.25);
- después, con $i_1 = I_1$ fija, sube $i_2$; la bobina 2 acumula $\tfrac12 L_2I_2^2$, pero además la variación de $i_2$ induce en la bobina 1 la tensión $M_{12}\,di_2/dt$, y la fuente que mantiene $I_1$ tiene que entregar contra ella la energía $\int I_1M_{12}\,di_2 = M_{12}I_1I_2$ (ecuaciones 13.26 y 13.27).

Con las integrales escritas, la primera etapa es

$$
p_1 = v_1i_1 = i_1L_1\frac{di_1}{dt},
\qquad
w_1 = \int p_1\,dt = L_1\int_0^{I_1} i_1\,di_1 = \tfrac12 L_1I_1^2
\tag{13.24, 13.25}
$$

El cambio de variable $(di_1/dt)\,dt = di_1$ hace que el resultado no dependa de la rapidez con que sube la corriente, sólo de su valor final.
En la segunda etapa, $i_1 = I_1$ es constante: la bobina 1 no tiene tensión autoinducida, sólo la mutua $M_{12}\,di_2/dt$, y la bobina 2 no tiene tensión mutua, sólo la autoinducida, porque $di_1/dt = 0$.
La potencia que entra por los dos pares de terminales es

$$
p_2 = I_1M_{12}\frac{di_2}{dt} + i_2L_2\frac{di_2}{dt}
\tag{13.26}
$$

$$
w_2 = \int p_2\,dt = M_{12}I_1\int_0^{I_2} di_2 + L_2\int_0^{I_2} i_2\,di_2 = M_{12}I_1I_2 + \tfrac12 L_2I_2^2
\tag{13.27}
$$

!!! warning "Errata del libro"
    Ecuación (13.27), p. 564, dice «=» entre las integrales $M_{12}I_1\int di_2$ y $L_2\int i_2\,di_2$; debe decir «+», porque son los dos términos de la potencia (13.26) y el renglón siguiente da su suma, $M_{12}I_1I_2 + \tfrac12 L_2I_2^2$.

En total, $w = w_1 + w_2 = \tfrac12 L_1I_1^2 + \tfrac12 L_2I_2^2 + M_{12}I_1I_2$ (ecuación 13.28).
Si las corrientes se establecen en el orden inverso, el término mutuo resulta $M_{21}I_1I_2$ (ecuación 13.29).
La energía almacenada depende sólo del estado final y no del camino (las bobinas no disipan), así que los dos resultados son iguales: **$M_{12} = M_{21} = M$** (ecuación 13.30a), la igualdad que la sección 13.2 dejó pendiente.
Si no lo fueran, bastaría establecer las corrientes en un orden y anularlas en el otro para obtener energía neta en cada ciclo, de un elemento que no tiene fuentes.

Como $I_1$ e $I_2$ son valores cualesquiera, la energía en cada instante es

$$
w = \tfrac12 L_1i_1^2 + \tfrac12 L_2i_2^2 \pm Mi_1i_2
\tag{13.32}
$$

con el signo $+$ si las dos corrientes entran por los puntos (o salen por los dos) y el signo $-$ si una entra y la otra sale (ecuación 13.31).

### Un límite para $M$: el coeficiente de acoplamiento

Un par de bobinas es un elemento pasivo: la energía que guarda no puede ser negativa para ninguna combinación de corrientes.
El caso crítico es el signo menos de (13.32).
Para completar el cuadrado se suma y se resta $i_1i_2\sqrt{L_1L_2}$: los dos primeros términos, junto con $-i_1i_2\sqrt{L_1L_2}$, forman el cuadrado de una diferencia, porque $\left(i_1\sqrt{L_1} - i_2\sqrt{L_2}\right)^2 = L_1i_1^2 + L_2i_2^2 - 2i_1i_2\sqrt{L_1L_2}$.
Queda

$$
\tfrac12 L_1i_1^2 + \tfrac12 L_2i_2^2 - Mi_1i_2
= \tfrac12\left(i_1\sqrt{L_1} - i_2\sqrt{L_2}\right)^2 + i_1i_2\left(\sqrt{L_1L_2} - M\right)
\tag{13.34}
$$

El cuadrado nunca es negativo, pero puede valer cero.
Si se eligen corrientes del mismo signo con $i_1\sqrt{L_1} = i_2\sqrt{L_2}$, el cuadrado se anula y sólo queda el segundo término, con $i_1i_2 > 0$, que debe ser $\ge 0$.
Con el signo $+$ de (13.32) se llega a la misma condición eligiendo corrientes de signos opuestos.
Por lo tanto,

$$
M \le \sqrt{L_1L_2}
\tag{13.35}
$$

La mutua nunca supera la media geométrica de las autoinductancias, y la fracción de ese máximo que alcanza es el **coeficiente de acoplamiento**:

$$
k = \frac{M}{\sqrt{L_1L_2}},
\qquad
0 \le k \le 1
\tag{13.36}
$$

Despejada, $M = k\sqrt{L_1L_2}$ (ecuación 13.37): es la forma en que se da el acoplamiento a un simulador, que pide $k$ y no $M$ (sección 13.8).
Con los valores del ejemplo 13.5, $k = 2/\sqrt{10 \cdot 4} = 0.316$; con los del ejemplo 13.3, $k = 2.5/\sqrt{5 \cdot 4} = 0.559$.

Físicamente, $k$ es la fracción del flujo de una bobina que atraviesa la otra: en la figura 13.2, $k = \phi_{12}/\phi_1 = \phi_{12}/(\phi_{11} + \phi_{12})$, y en la figura 13.3, $k = \phi_{21}/\phi_2 = \phi_{21}/(\phi_{21} + \phi_{22})$ (ecuaciones 13.38 y 13.39).
Con $k = 1$ todo el flujo es común y las bobinas están **perfectamente acopladas**; por convención se habla de acoplamiento **holgado** si $k < 0.5$ y **estrecho** si $k > 0.5$.
El valor depende de la distancia entre las bobinas, de su orientación, de cómo están arrolladas y, sobre todo, del núcleo: los transformadores de núcleo de aire de los circuitos de radiofrecuencia están holgadamente acoplados, y los de núcleo de hierro de los sistemas de potencia, estrechamente (figura 13.15 del libro).

!!! note "El flujo que no se comparte, en un transformador de potencia"
    En un transformador de potencia $k$ es muy cercano a 1, pero no igual.
    La pequeña parte del flujo de cada devanado que no llega al otro se llama **flujo de dispersión**, y es la que produce la reactancia serie del transformador.
    Esa reactancia es la que limita la corriente de cortocircuito y la que aparece, en por unidad, como impedancia de cortocircuito $u_k$ en la placa del equipo (sección 13.5 de estos apuntes).
    El transformador ideal de la sección 13.5 es el límite $k = 1$; el real se modela como un ideal más esa reactancia de dispersión.

### Ejemplo 13.3 del libro: la energía en un instante

Se piden el coeficiente de acoplamiento y la energía almacenada en las bobinas en $t = 1$ s, en el circuito de la figura 13.16, con $v = 60\cos(4t + 30^\circ)$ V (pp. 566–567).

![Figura 13.16: fuente v a la izquierda, con el + arriba, y resistor de 10 Ω arriba hasta la bobina de 5 H, que baja con el punto en su terminal superior. A la derecha, la bobina de 4 H, con el punto en su terminal inferior, cierra el lazo 2 con un capacitor de 1/16 F. Una flecha curva marca la mutua de 2.5 H.](img/cap13/fig-13-16.png)

*Planteo.*
Los datos son $L_1 = 5$ H, $L_2 = 4$ H, $M = 2.5$ H, un resistor de 10 Ω en el lazo de la fuente y un capacitor de 1/16 F en el lazo del secundario.
El coeficiente se obtiene de (13.36):

$$
k = \frac{M}{\sqrt{L_1L_2}} = \frac{2.5}{\sqrt{20}} = 0.559
$$

Es mayor que 0.5: acoplamiento estrecho.
La energía (13.32) necesita los valores instantáneos de las dos corrientes, que se obtienen del circuito en el dominio de la frecuencia, con $\omega = 4$ rad/s y la amplitud de la fuente como módulo de su fasor:

| Elemento | Dominio del tiempo | Dominio de la frecuencia |
|:--|:--|:--|
| Fuente | $60\cos(4t + 30^\circ)$ V | $60\angle 30^\circ$ V |
| Bobina 1 | 5 H | $j\omega L_1 = j20\,\Omega$ |
| Bobina 2 | 4 H | $j\omega L_2 = j16\,\Omega$ |
| Mutua | 2.5 H | $j\omega M = j10\,\Omega$ |
| Capacitor | 1/16 F | $1/(j\omega C) = -j4\,\Omega$ |

Las corrientes de lazo se toman en sentido horario.
$\mathbf{I}_1$ baja por la bobina 1 y entra por su punto, que está arriba; $\mathbf{I}_2$ sube por la bobina 2 y entra por su punto, que está abajo.
Las dos entran por los puntos: la mutua lleva signo $+$ en las ecuaciones de lazo y también en la energía.

*Ecuaciones.*
La LTK de cada lazo, con la tensión de cada bobina dada por (13.21), es

$$
(10 + j20)\,\mathbf{I}_1 + j10\,\mathbf{I}_2 = 60\angle 30^\circ,
\qquad
j10\,\mathbf{I}_1 + (j16 - j4)\,\mathbf{I}_2 = 0
$$

*Solución.*
La segunda ecuación da $\mathbf{I}_1 = -(j12/j10)\,\mathbf{I}_2 = -1.2\,\mathbf{I}_2$, y la primera queda

$$
(-12 - j24 + j10)\,\mathbf{I}_2 = (-12 - j14)\,\mathbf{I}_2 = 60\angle 30^\circ
$$

$$
\mathbf{I}_2 = \frac{60\angle 30^\circ}{18.439\angle{-130.60^\circ}} = 3.254\angle 160.60^\circ\,\text{A},
\qquad
\mathbf{I}_1 = -1.2\,\mathbf{I}_2 = 3.905\angle{-19.40^\circ}\,\text{A}
$$

En el dominio del tiempo, $i_1 = 3.905\cos(4t - 19.40^\circ)$ A e $i_2 = 3.254\cos(4t + 160.60^\circ)$ A.
En $t = 1$ s el argumento es $4\,\text{rad} = 229.18^\circ$:

$$
i_1(1) = 3.905\cos(229.18^\circ - 19.40^\circ) = -3.389\,\text{A},
\qquad
i_2(1) = 3.254\cos(229.18^\circ + 160.60^\circ) = 2.824\,\text{A}
$$

y, con el signo $+$ en el término mutuo,

$$
w = \tfrac12(5)(-3.389)^2 + \tfrac12(4)(2.824)^2 + 2.5(-3.389)(2.824) = 28.713 + 15.950 - 23.926 = 20.74\,\text{J}
$$

(el libro redondea la última cifra y escribe 20.73 J).

*Verificación.*
Como $i_1 = -1.2\,i_2$ en todo instante, la energía se reduce a un solo término, $w = \left[\tfrac12(5)(1.2)^2 + \tfrac12(4) - 2.5(1.2)\right]i_2^2 = 2.6\,i_2^2$, y en $t = 1$ s vale $2.6\,(2.8241)^2 = 20.74$ J.
El balance de potencia promedio confirma las corrientes: la fuente entrega $\tfrac12\operatorname{Re}(60\angle 30^\circ \cdot \mathbf{I}_1^*) = 76.24$ W y el resistor disipa $\tfrac12(10)(3.9048)^2 = 76.24$ W; las bobinas y el capacitor no absorben potencia promedio.

![Gráfica propia: energía almacenada en las bobinas acopladas del ejemplo 13.3 del libro entre 0 y 2 s. La curva oscila con período π/4 s entre un máximo de 27.53 J, en t = 0.0846 s y cada 0.785 s, y un mínimo de 0 J, en t = 0.477 s; una recta a trazos marca el promedio de 13.76 J, y un cuadrado marca el valor de 20.74 J en t = 1 s.](img/cap13/grafica-energia-acoplada.png)

La gráfica muestra $w(t)$ completa.
Como en la potencia instantánea del capítulo 11, la energía tiene un término constante (13.76 J) y otro al doble de la frecuencia, de amplitud 13.76 J.
Que el mínimo sea exactamente cero tiene una explicación: la segunda ecuación de lazo da $\mathbf{I}_1 = -1.2\,\mathbf{I}_2$, una razón **real**, de modo que las dos corrientes pasan por cero en el mismo instante y en ese instante las bobinas no almacenan energía.
El término mutuo es negativo durante todo el ciclo ($i_1$ e $i_2$ tienen siempre signos opuestos), y aun así $w \ge 0$, como garantiza $k < 1$.

??? example "Código del ejemplo 13.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_3.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_3.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_3.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 13.3, p. 567, dice $i_2 = 3.254\cos(4t - 160.6^\circ)$ A; debe decir $+160.6^\circ$, porque es el ángulo del fasor $\mathbf{I}_2 = 3.254\angle 160.6^\circ$ A que el libro obtiene antes y el que usa para calcular $i_2(1) = 3.254\cos(229.2^\circ + 160.6^\circ) = 2.824$ A.

#### Problema de práctica 13.3: coeficiente de acoplamiento y energía en $t = 1.5$ s

Se piden el coeficiente de acoplamiento y la energía almacenada en las bobinas acopladas en $t = 1.5$ s, en el circuito de la figura 13.18 (p. 567).
Respuesta del libro: $k = 0.7071$, $w = 9.85$ J (ver la errata).

![Figura 13.18: fuente de 20 cos 2t V a la izquierda, con el + arriba; arriba, un resistor de 4 Ω y un capacitor de 1/8 F hasta la bobina de 2 H, que baja con el punto en su terminal inferior. A la derecha, la bobina de 1 H, con el punto en su terminal inferior, cierra el lazo 2 con un resistor de 2 Ω. Una flecha curva marca la mutua de 1 H.](img/cap13/fig-13-18.png)

*Planteo.*
Los datos son $L_1 = 2$ H, $L_2 = 1$ H y $M = 1$ H, de modo que
$$
k = \frac{M}{\sqrt{L_1L_2}} = \frac{1}{\sqrt 2} = 0.7071
$$
Con $\omega = 2$ rad/s y la amplitud de la fuente como módulo de su fasor, la fuente es $20\angle 0^\circ$ V, las bobinas valen $j4$ y $j2\,\Omega$, la mutua $j\omega M = j2\,\Omega$ y el capacitor $1/(j2 \cdot 1/8) = -j4\,\Omega$.
Corrientes de lazo horarias: $\mathbf{I}_1$ baja por la bobina de 2 H y **sale** por su punto, que está abajo; $\mathbf{I}_2$ sube por la bobina de 1 H y entra por su punto, también abajo.
Una entra y la otra sale: la mutua lleva signo menos en las ecuaciones de lazo y en la energía (13.32).

*Ecuaciones.*

$$
(4 - j4 + j4)\,\mathbf{I}_1 - j2\,\mathbf{I}_2 = 20,
\qquad
-j2\,\mathbf{I}_1 + (2 + j2)\,\mathbf{I}_2 = 0
$$

$$
w = \tfrac12 L_1i_1^2 + \tfrac12 L_2i_2^2 - Mi_1i_2
$$

En el lazo 1 la reactancia del capacitor anula la de la bobina de 2 H: a 2 rad/s están en resonancia serie.

*Solución.*
La segunda ecuación da $\mathbf{I}_1 = \dfrac{2 + j2}{j2}\,\mathbf{I}_2 = (1 - j)\,\mathbf{I}_2$, y la primera queda $(4 - j4 - j2)\,\mathbf{I}_2 = 20$:

$$
\mathbf{I}_2 = \frac{20}{4 - j6} = 1.53846 + j2.30769 = 2.7735\angle 56.31^\circ\,\text{A},
\qquad
\mathbf{I}_1 = (1 - j)\,\mathbf{I}_2 = 3.84615 + j0.76923 = 3.9223\angle 11.31^\circ\,\text{A}
$$

En $t = 1.5$ s el argumento es $2t = 3$ rad $= 171.887^\circ$:

$$
i_1(1.5) = 3.9223\cos(171.887^\circ + 11.31^\circ) = -3.9162\,\text{A},
\qquad
i_2(1.5) = 2.7735\cos(171.887^\circ + 56.31^\circ) = -1.8487\,\text{A}
$$

$$
w = \tfrac12(2)(3.9162)^2 + \tfrac12(1)(1.8487)^2 - (1)(-3.9162)(-1.8487) = 15.337 + 1.709 - 7.240 = 9.806\,\text{J}
$$

*Verificación.*
Con las corrientes que entran por los puntos, $i_A = -i_1 = 3.9162$ A e $i_B = i_2 = -1.8487$ A, la energía lleva el signo $+$: $\tfrac12(2)(3.9162)^2 + \tfrac12(1)(1.8487)^2 + (1)(3.9162)(-1.8487) = 9.806$ J, el mismo valor.
El balance de potencia promedio confirma las corrientes: la fuente entrega $\tfrac12\operatorname{Re}(20\,\mathbf{I}_1^*) = 10\,(3.84615) = 38.462$ W, y los resistores disipan $\tfrac12(4)(3.9223)^2 + \tfrac12(2)(2.7735)^2 = 30.769 + 7.692 = 38.462$ W.
Un análisis `.ac` en ngspice a $f = 1/\pi$ Hz, con una línea `K` de $k = 0.7071$ y el primer nodo de cada bobina en su punto, da las mismas corrientes y $w(1.5\,\text{s}) = 9.8056$ J.

??? example "Código del problema de práctica 13.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_3.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_3.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_3.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_3.m"
        ```

!!! warning "Errata del libro"
    Problema de práctica 13.3, p. 567, dice que la energía almacenada en $t = 1.5$ s es de 9.85 J; debe decir 9.81 J, porque con $i_1(1.5) = -3.916$ A e $i_2(1.5) = -1.849$ A del circuito de la figura 13.18 la energía (13.32) vale $15.337 + 1.709 - 7.240 = 9.806$ J.

*Libro: sección 13.3, ecuaciones (13.23)–(13.39), figuras 13.14–13.18, ejemplo 13.3, pp. 564–567.*

## 13.4 Transformadores lineales

### Primario, secundario e impedancia reflejada

Un **transformador** es, en general, un dispositivo de cuatro terminales formado por dos o más bobinas acopladas magnéticamente.
La bobina conectada a la fuente es el devanado **primario**, y la conectada a la carga, el **secundario**; las resistencias $R_1$ y $R_2$ representan las pérdidas en el cobre de cada devanado (figura 13.19).
El transformador es **lineal** si el núcleo tiene permeabilidad constante (aire, plástico, madera, ferritas en su zona lineal), de modo que el flujo es proporcional a las corrientes; el nombre habitual de **núcleo de aire** describe el caso típico, pero el núcleo puede ser otro material lineal.

![Figura 13.19: transformador lineal. A la izquierda, fuente V con resistencia R1 en serie y bobina primaria L1 con el punto arriba; corriente de lazo I1 en sentido horario. A la derecha, bobina secundaria L2 con el punto arriba, resistencia R2 e impedancia de carga ZL; corriente de lazo I2 en sentido horario. Una flecha curva marca la mutua M.](img/cap13/fig-13-19.png)

Con las dos corrientes de lazo en sentido horario, $\mathbf{I}_1$ entra por el punto del primario y $\mathbf{I}_2$ sale por el del secundario, y la LTK da

$$
\mathbf{V} = (R_1 + j\omega L_1)\mathbf{I}_1 - j\omega M\mathbf{I}_2,
\qquad
0 = -j\omega M\mathbf{I}_1 + (R_2 + j\omega L_2 + \mathbf{Z}_L)\mathbf{I}_2
\tag{13.40}
$$

La fuente sólo percibe el circuito a través de $\mathbf{I}_1$, de modo que el comportamiento del lazo primario queda descrito por la impedancia de entrada $\mathbf{Z}_{\text{ent}} = \mathbf{V}/\mathbf{I}_1$.
Para obtenerla se elimina $\mathbf{I}_2$.
La segunda ecuación da

$$
\mathbf{I}_2 = \frac{j\omega M}{R_2 + j\omega L_2 + \mathbf{Z}_L}\,\mathbf{I}_1
$$

y al llevarla a la primera el término mutuo se convierte en $-j\omega M \cdot j\omega M\,\mathbf{I}_1/(R_2 + j\omega L_2 + \mathbf{Z}_L)$.
Como $-(j\omega M)^2 = +\omega^2M^2$, la impedancia que ve la fuente es

$$
\mathbf{Z}_{\text{ent}} = \frac{\mathbf{V}}{\mathbf{I}_1} = R_1 + j\omega L_1 + \frac{\omega^2M^2}{R_2 + j\omega L_2 + \mathbf{Z}_L}
\tag{13.41}
$$

El primer término es la impedancia propia del primario; el segundo es el efecto del secundario visto desde el primario, la **impedancia reflejada** (algunos autores la llaman impedancia acoplada):

$$
\mathbf{Z}_R = \frac{\omega^2M^2}{R_2 + j\omega L_2 + \mathbf{Z}_L}
\tag{13.42}
$$

Cuatro observaciones sobre (13.42):

- **No depende de los puntos.** $M$ aparece al cuadrado, así que cambiar un punto de lugar (que equivale a cambiar $M$ por $-M$) no altera $\mathbf{Z}_{\text{ent}}$; sólo cambia el signo de $\mathbf{I}_2$.
- **Invierte el ángulo.** Si la impedancia total del secundario es $|\mathbf{Z}_{22}|\angle\theta$, la reflejada es $(\omega^2M^2/|\mathbf{Z}_{22}|)\angle{-\theta}$: un secundario inductivo se refleja con reactancia **negativa**. Es la forma circuital de la ley de Lenz: la corriente del secundario crea un flujo que se opone al del primario y reduce la inductancia aparente de éste.
- **Con el secundario abierto** ($\mathbf{Z}_L \to \infty$) la reflejada se anula y el primario es una bobina sola, $R_1 + j\omega L_1$.
- **Su parte real lleva la potencia que pasa al secundario.** Si $\mathbf{Z}_{22} = R_2 + j\omega L_2 + \mathbf{Z}_L$ es la impedancia total del lazo secundario y $R_{22}$ su parte real, $\operatorname{Re}(\mathbf{Z}_R) = \omega^2M^2R_{22}/\lvert\mathbf{Z}_{22}\rvert^2$ y $\lvert\mathbf{I}_2\rvert = \omega M\lvert\mathbf{I}_1\rvert/\lvert\mathbf{Z}_{22}\rvert$, de modo que $\operatorname{Re}(\mathbf{Z}_R)\lvert\mathbf{I}_1\rvert^2 = R_{22}\lvert\mathbf{I}_2\rvert^2$: lo que la reflejada absorbe en el primario es lo que disipan las resistencias del secundario (el ejemplo 13.4 lo comprueba con números).

### Equivalentes T y Π

Los signos de las mutuas son la principal fuente de errores; a veces conviene reemplazar las dos bobinas por una red de tres inductores **sin** acoplamiento.
Con las dos corrientes entrando por los puntos (figura 13.21), las bobinas cumplen

$$
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \end{bmatrix}
=
\begin{bmatrix} j\omega L_1 & j\omega M \\ j\omega M & j\omega L_2 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
\tag{13.43}
$$

![Figura 13.21: bobinas acopladas L1 y L2 con los puntos arriba y mutua M; la corriente I1 entra por el terminal superior izquierdo y la corriente I2 entra por el terminal superior derecho; tensiones V1 y V2 con el + arriba.](img/cap13/fig-13-21.png)

Dos redes son equivalentes, vistas desde sus dos pares de terminales, si imponen la misma relación entre $\mathbf{V}_1$, $\mathbf{V}_2$, $\mathbf{I}_1$ e $\mathbf{I}_2$: basta que tengan la misma matriz.

En una red T con $L_a$ y $L_b$ en serie con cada puerto y $L_c$ en la rama común (figura 13.22), las dos corrientes bajan juntas por $L_c$, y la LTK de cada lazo da

$$
\mathbf{V}_1 = j\omega L_a\mathbf{I}_1 + j\omega L_c(\mathbf{I}_1 + \mathbf{I}_2),
\qquad
\mathbf{V}_2 = j\omega L_b\mathbf{I}_2 + j\omega L_c(\mathbf{I}_1 + \mathbf{I}_2)
$$

es decir, la matriz de impedancias $\begin{bmatrix} j\omega(L_a + L_c) & j\omega L_c \\ j\omega L_c & j\omega(L_b + L_c) \end{bmatrix}$ (ecuación 13.45).
El término fuera de la diagonal da $L_c = M$, y los de la diagonal, $L_a + L_c = L_1$ y $L_b + L_c = L_2$; igualando término a término con (13.43),

$$
L_a = L_1 - M,
\qquad
L_b = L_2 - M,
\qquad
L_c = M
\tag{13.46}
$$

![Figura 13.22: circuito T equivalente: inductor La en serie con el puerto 1, inductor Lb en serie con el puerto 2 e inductor Lc en la rama que une el punto medio con la línea inferior común.](img/cap13/fig-13-22.png)

Para la red Π (figura 13.23: $L_A$ en paralelo con el puerto 1, $L_B$ con el puerto 2 y $L_C$ entre los dos terminales superiores) se comparan las matrices de **admitancias**: la inversa de (13.43) (ecuación 13.44 del libro) con la de la red Π (ecuación 13.47).
La inversa de (13.43) tiene el determinante $(j\omega)^2(L_1L_2 - M^2)$ en el denominador:

$$
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\frac{1}{j\omega(L_1L_2 - M^2)}
\begin{bmatrix} L_2 & -M \\ -M & L_1 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \end{bmatrix}
\tag{13.44}
$$

En la red Π, la LCK en cada terminal superior suma la corriente del inductor en paralelo y la que pasa por $L_C$ hacia el otro puerto:

$$
\mathbf{I}_1 = \frac{\mathbf{V}_1}{j\omega L_A} + \frac{\mathbf{V}_1 - \mathbf{V}_2}{j\omega L_C},
\qquad
\mathbf{I}_2 = \frac{\mathbf{V}_2}{j\omega L_B} + \frac{\mathbf{V}_2 - \mathbf{V}_1}{j\omega L_C}
\tag{13.47}
$$

Los términos cruzados dan $1/L_C = M/(L_1L_2 - M^2)$.
El coeficiente de $\mathbf{V}_1$ en la primera ecuación da $1/L_A + 1/L_C = L_2/(L_1L_2 - M^2)$, de donde $1/L_A = (L_2 - M)/(L_1L_2 - M^2)$, y del mismo modo $1/L_B = (L_1 - M)/(L_1L_2 - M^2)$.
El resultado es

$$
L_A = \frac{L_1L_2 - M^2}{L_2 - M},
\qquad
L_B = \frac{L_1L_2 - M^2}{L_1 - M},
\qquad
L_C = \frac{L_1L_2 - M^2}{M}
\tag{13.48}
$$

![Figura 13.23: circuito Π equivalente: inductor LA en paralelo con el puerto 1, inductor LB en paralelo con el puerto 2 e inductor LC en serie entre los dos terminales superiores.](img/cap13/fig-13-23.png)

El numerador común es $L_1L_2 - M^2 = L_1L_2(1 - k^2)$, positivo siempre que $k < 1$.
Con acoplamiento perfecto se anula: la matriz (13.43) no tiene inversa y la red Π no existe, mientras que la red T sigue definida.

Las fórmulas suponen las referencias de la figura 13.21; si en el circuito real una corriente sale por su punto (o los puntos están en extremos opuestos), hay que usar $-M$ en su lugar.
Eso puede dar inductancias **negativas** en el equivalente: no se pueden construir, pero el modelo sigue siendo correcto para el análisis.
Las redes equivalentes no tienen acoplamiento, y en ellas ya no intervienen los puntos.

!!! note "Más allá del libro: el circuito equivalente de un transformador de potencia"
    En las máquinas eléctricas se usa la misma red T, pero después de referir el secundario al primario con la relación de vueltas $a = N_1/N_2$ ($\mathbf{V}_2' = a\mathbf{V}_2$, $\mathbf{I}_2' = \mathbf{I}_2/a$).
    La matriz (13.43) se convierte en $\begin{bmatrix} j\omega L_1 & j\omega aM \\ j\omega aM & j\omega a^2L_2 \end{bmatrix}$ y la red T queda con $L_1 - aM$, $a^2L_2 - aM$ y $aM$.
    Como $L_1 \propto N_1^2$, $L_2 \propto N_2^2$ y $k \approx 1$, las dos ramas serie son pequeñas (son las **inductancias de dispersión**) y la rama común es muy grande (es la **inductancia de magnetización**).
    Si se desprecia la corriente de magnetización, queda sólo la impedancia serie: el modelo de las secciones siguientes.

### Ejemplo 13.4 del libro: impedancia de entrada con la reflejada

Se piden la impedancia de entrada y la corriente $\mathbf{I}_1$ del circuito de la figura 13.24, con $\mathbf{Z}_1 = 60 - j100\,\Omega$, $\mathbf{Z}_2 = 30 + j40\,\Omega$ y $\mathbf{Z}_L = 80 + j60\,\Omega$ (pp. 570–571).

![Figura 13.24: fuente de 50∠60° V con el + arriba, impedancia Z1 arriba y bobina primaria de j20 Ω con el punto arriba. A la derecha, bobina secundaria de j40 Ω con el punto arriba, impedancia Z2 arriba y carga ZL. Una flecha curva marca la mutua j5 Ω; corrientes de lazo I1 e I2 en sentido horario.](img/cap13/fig-13-24.png)

*Planteo.*
Es el circuito de la figura 13.19 con impedancias en lugar de $R_1$ y $R_2$: en el lazo primario, $\mathbf{Z}_1$ y la bobina de $j\omega L_1 = j20\,\Omega$; en el secundario, la bobina de $j\omega L_2 = j40\,\Omega$, $\mathbf{Z}_2$ y la carga.
La mutua es $\omega M = 5\,\Omega$.
Sólo se pide lo que ve la fuente, así que no hace falta resolver los dos lazos: alcanza con (13.41), en la que los puntos no intervienen.

*Ecuaciones.*
La impedancia total del lazo secundario y la reflejada (13.42) son

$$
\mathbf{Z}_{22} = j40 + \mathbf{Z}_2 + \mathbf{Z}_L,
\qquad
\mathbf{Z}_R = \frac{(\omega M)^2}{\mathbf{Z}_{22}},
\qquad
\mathbf{Z}_{\text{ent}} = \mathbf{Z}_1 + j20 + \mathbf{Z}_R
$$

*Solución.*

$$
\mathbf{Z}_{22} = 110 + j140 = 178.04\angle 51.84^\circ\,\Omega,
\qquad
\mathbf{Z}_R = \frac{25}{178.04\angle 51.84^\circ} = 0.1404\angle{-51.84^\circ} = 0.0868 - j0.1104\,\Omega
$$

El secundario es inductivo y su reflejada tiene reactancia negativa, como se anticipó.

$$
\mathbf{Z}_{\text{ent}} = 60 - j100 + j20 + 0.0868 - j0.1104 = 60.09 - j80.11 = 100.14\angle{-53.13^\circ}\,\Omega
$$

$$
\mathbf{I}_1 = \frac{50\angle 60^\circ}{100.14\angle{-53.13^\circ}} = 0.499\angle 113.13^\circ\,\text{A}
$$

*Verificación.*
La segunda ecuación de (13.40) da la corriente del secundario, $\mathbf{I}_2 = j5\,\mathbf{I}_1/\mathbf{Z}_{22} = 0.01402\angle 151.29^\circ$ A, y las dos ecuaciones de lazo resueltas juntas dan los mismos valores.
Con los fasores tomados como eficaces y $\lvert\mathbf{I}_1\rvert = 0.4993$ A, la fuente entrega $\operatorname{Re}(50\angle 60^\circ \cdot \mathbf{I}_1^*) = 14.980$ W.
La parte resistiva de $\mathbf{Z}_1$ disipa $60\,(0.4993)^2 = 14.958$ W, y las resistencias del secundario, $(30 + 80)(0.01402)^2 = 0.0216$ W: la suma es 14.980 W.
Esos 0.0216 W son también $\operatorname{Re}(\mathbf{Z}_R)\lvert\mathbf{I}_1\rvert^2 = 0.0868\,(0.4993)^2$, la potencia que absorbe la impedancia reflejada.
El acoplamiento es holgado, $k = 5/\sqrt{20 \cdot 40} = 0.177$, y el secundario casi no influye: sin él, la fuente vería $60 - j80 = 100\angle{-53.13^\circ}\,\Omega$ y entregaría $0.5\angle 113.13^\circ$ A.

??? example "Código del ejemplo 13.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_4.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_4.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_4.m"
        ```

#### Problema de práctica 13.4: impedancia de entrada con un secundario RLC

Se piden la impedancia de entrada del circuito de la figura 13.25 y la corriente de la fuente (p. 571).
Respuesta del libro: $\mathbf{Z}_{\text{ent}} = 8.58\angle 58.05^\circ\,\Omega$, $\mathbf{I} = 1.165\angle{-58.05^\circ}$ A.

![Figura 13.25: fuente de 10∠0° V a la izquierda, con el + arriba; resistor de 4 Ω arriba hasta la bobina primaria de j8 Ω, con el punto arriba. A la derecha, la bobina secundaria de j10 Ω, con el punto abajo; desde su terminal superior, un capacitor de −j6 Ω, y en el lado derecho un resistor de 6 Ω y un inductor de j4 Ω en serie hasta la línea inferior. Una flecha curva marca la mutua j3 Ω.](img/cap13/fig-13-25.png)

*Planteo.*
Es un transformador lineal: en el primario, el resistor de 4 Ω y la bobina de $j8\,\Omega$; en el secundario, la bobina de $j10\,\Omega$ y la carga de $-j6 + 6 + j4\,\Omega$; $\omega M = 3\,\Omega$.
Sólo se pide lo que ve la fuente, y la impedancia reflejada (13.42) no depende de los puntos.

*Ecuaciones.*

$$
\mathbf{Z}_{22} = j10 - j6 + 6 + j4,
\qquad
\mathbf{Z}_R = \frac{(\omega M)^2}{\mathbf{Z}_{22}},
\qquad
\mathbf{Z}_{\text{ent}} = 4 + j8 + \mathbf{Z}_R,
\qquad
\mathbf{I} = \frac{10}{\mathbf{Z}_{\text{ent}}}
$$

*Solución.*

$$
\mathbf{Z}_{22} = 6 + j8 = 10\angle 53.13^\circ\,\Omega,
\qquad
\mathbf{Z}_R = \frac{9}{6 + j8} = 0.54 - j0.72\,\Omega
$$

$$
\mathbf{Z}_{\text{ent}} = 4.54 + j7.28 = 8.580\angle 58.05^\circ\,\Omega,
\qquad
\mathbf{I} = \frac{10}{8.580\angle 58.05^\circ} = 1.1655\angle{-58.05^\circ}\,\text{A}
$$

(el libro escribe 1.165 A; la diferencia está en la última cifra).
Como en el ejemplo 13.4, el secundario inductivo se refleja con reactancia negativa, $-j0.72\,\Omega$.

*Verificación.*
Por lazos, con las dos corrientes horarias: $\mathbf{I}_1$ entra por el punto del primario e $\mathbf{I}_2$ sube por el secundario y entra por su punto, que está abajo, así que la mutua lleva signo $+$: $(4 + j8)\,\mathbf{I}_1 + j3\,\mathbf{I}_2 = 10$ y $j3\,\mathbf{I}_1 + (6 + j8)\,\mathbf{I}_2 = 0$.
Resueltas juntas dan $\mathbf{I}_1 = 0.61676 - j0.98900$ A, la misma corriente, e $\mathbf{I}_2 = -0.32604 + j0.12634 = 0.34967\angle 158.82^\circ$ A.
Con fasores eficaces, la fuente entrega $\operatorname{Re}(10\,\mathbf{I}^*) = 6.1676$ W; el resistor de 4 Ω disipa $4\,(1.1655)^2 = 5.4340$ W y el de 6 Ω, $6\,(0.34967)^2 = 0.7336$ W, que es también $\operatorname{Re}(\mathbf{Z}_R)\,\lvert\mathbf{I}\rvert^2 = 0.54\,(1.35851)$: la suma es 6.1676 W.
Un análisis `.ac` en ngspice con $\omega = 1$ rad/s y $k = 3/\sqrt{80} = 0.3354$ da $\mathbf{Z}_{\text{ent}} = 4.54 + j7.28\,\Omega$.

??? example "Código del problema de práctica 13.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_4.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_4.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_4.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_4.m"
        ```

### Ejemplo 13.5 del libro: la red T de un transformador lineal

Se pide la red T equivalente del transformador lineal de la figura 13.26a (p. 571).

![Figura 13.26: a) transformador lineal con el primario de 10 H entre los terminales a y b y el secundario de 4 H entre c y d, los dos con el punto arriba, y mutua de 2 H; I1 entra por a e I2 entra por c. b) Su red T equivalente: 8 H entre a y el nodo central, 2 H entre el nodo central y c, y 2 H del nodo central a la línea inferior b-d.](img/cap13/fig-13-26.png)

*Planteo.*
Los datos son $L_1 = 10$ H, $L_2 = 4$ H y $M = 2$ H.
Antes de aplicar las fórmulas se comparan las referencias con las de la figura 13.21: $\mathbf{I}_1$ entra por a e $\mathbf{I}_2$ por c, los dos terminales con punto, y las tensiones tienen el $+$ en esos mismos terminales.
Coinciden, así que $M$ se usa con su signo.

*Ecuaciones.*
Las de (13.46), que salen de igualar la matriz de impedancias de las bobinas (13.43) con la de la red T (13.45).

*Solución.*

$$
L_a = L_1 - M = 10 - 2 = 8\,\text{H},
\qquad
L_b = L_2 - M = 4 - 2 = 2\,\text{H},
\qquad
L_c = M = 2\,\text{H}
$$

*Verificación.*
Tres mediciones en los terminales tienen que dar lo mismo en las bobinas y en la red T.

| Medición | Bobinas acopladas | Red T |
|:--|:--|:--|
| Desde a-b, con c-d abierto | $L_1 = 10$ H | $8 + 2 = 10$ H |
| Desde a-b, con c-d en cortocircuito | $L_1 - M^2/L_2 = 9$ H | $8 + 2 \parallel 2 = 9$ H |
| Desde c-d, con a-b en cortocircuito | $L_2 - M^2/L_1 = 3.6$ H | $2 + 8 \parallel 2 = 3.6$ H |

La segunda fila es (13.41) sin resistencias y con $\mathbf{Z}_L = 0$: la impedancia de entrada es $j\omega L_1 + \omega^2M^2/(j\omega L_2) = j\omega(L_1 - M^2/L_2)$, y el secundario en cortocircuito reduce la inductancia que se mide en el primario.

??? example "Código del ejemplo 13.5"

    === "Python"

        ```python title="ejemplo_13_5.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_5.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_5.m"
        ```

#### Problema de práctica 13.5: la red Π del mismo transformador

Se pide la red Π equivalente del transformador lineal de la figura 13.26a (p. 572).
Respuesta del libro: $L_A = 18$ H, $L_B = 4.5$ H, $L_C = 18$ H.

![Figura 13.26: a) transformador lineal con el primario de 10 H entre los terminales a y b y el secundario de 4 H entre c y d, los dos con el punto arriba, y mutua de 2 H; I1 entra por a e I2 entra por c. b) La red T equivalente del ejemplo 13.5: 8 H entre a y el nodo central, 2 H entre el nodo central y c, y 2 H del nodo central a la línea inferior b-d.](img/cap13/fig-13-26.png)

*Planteo.*
Los datos son los del ejemplo 13.5, $L_1 = 10$ H, $L_2 = 4$ H y $M = 2$ H, con las referencias de la figura 13.21: las dos corrientes entran por los puntos, y $M$ se usa con su signo.
La red Π tiene $L_A$ en paralelo con el puerto a-b, $L_B$ en paralelo con el puerto c-d y $L_C$ entre a y c.

*Ecuaciones.*
Las de (13.48), que salen de igualar la matriz de admitancias de las bobinas (13.44) con la de la red Π (13.47):

$$
L_A = \frac{L_1L_2 - M^2}{L_2 - M},
\qquad
L_B = \frac{L_1L_2 - M^2}{L_1 - M},
\qquad
L_C = \frac{L_1L_2 - M^2}{M}
$$

*Solución.*
El numerador común es $L_1L_2 - M^2 = 40 - 4 = 36\,\text{H}^2$:

$$
L_A = \frac{36}{4 - 2} = 18\,\text{H},
\qquad
L_B = \frac{36}{10 - 2} = 4.5\,\text{H},
\qquad
L_C = \frac{36}{2} = 18\,\text{H}
$$

*Verificación.*
Las mismas tres mediciones de la verificación del ejemplo 13.5 dan lo mismo en las bobinas y en la red Π.

| Medición | Bobinas acopladas | Red Π |
|:--|:--|:--|
| Desde a-b, con c-d abierto | $L_1 = 10$ H | $18 \parallel (18 + 4.5) = 10$ H |
| Desde a-b, con c-d en cortocircuito | $L_1 - M^2/L_2 = 9$ H | $18 \parallel 18 = 9$ H |
| Desde c-d, con a-b en cortocircuito | $L_2 - M^2/L_1 = 3.6$ H | $4.5 \parallel 18 = 3.6$ H |

Con c-d en cortocircuito, $L_B$ queda anulada y $L_C$ aparece en paralelo con $L_A$; con c-d abierto, $L_C$ y $L_B$ están en serie.

??? example "Código del problema de práctica 13.5"

    === "Python"

        ```python title="problema_de_practica_13_5.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_5.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_5.m"
        ```

### Ejemplo 13.6 del libro: la red T con $-M$

Se piden $\mathbf{I}_1$, $\mathbf{I}_2$ y $\mathbf{V}_o$ en el circuito de la figura 13.27, que es el del problema de práctica 13.1, reemplazando las bobinas por su red T (pp. 572–573).

![Figura 13.27: fuente rotulada 60∠90° V (es de 6∠90° V, ver la errata), con el + arriba; resistor de 4 Ω arriba y bobina de j8 Ω con el punto arriba. A la derecha, bobina de j5 Ω con el punto abajo y resistor de 10 Ω con la tensión Vo, + arriba. Una flecha curva marca la mutua j1 Ω; I1 circula en sentido horario e I2 en sentido antihorario.](img/cap13/fig-13-27.png)

*Planteo.*
La fuente es de $6\angle 90^\circ = j6$ V; en el lazo 1 están el resistor de 4 Ω y la bobina de $j8\,\Omega$, y en el lazo 2 la bobina de $j5\,\Omega$ y el resistor de 10 Ω, con $j\omega M = j1\,\Omega$.
El libro dibuja $\mathbf{I}_2$ en sentido antihorario para que las dos corrientes entren a las bobinas por los terminales de arriba, como en la figura 13.21.
Queda una diferencia con esa figura: el punto de la bobina de $j5\,\Omega$ está abajo, de modo que $\mathbf{I}_2$ entra por el terminal **sin** punto.
Eso equivale a cambiar el signo de la mutua, y en (13.46) se usa $-M$.
Como no se da la frecuencia, las fórmulas se aplican directamente a las reactancias (es lo mismo que suponer $\omega = 1$ rad/s).

*Ecuaciones.*
Las ramas de la red T valen

$$
j\omega L_a = j8 - (-j1) = j9\,\Omega,
\qquad
j\omega L_b = j5 - (-j1) = j6\,\Omega,
\qquad
j\omega L_c = -j1\,\Omega
$$

La rama común resulta una reactancia negativa: no corresponde a un inductor que pueda construirse, pero el circuito equivalente (figura 13.29 del libro) se resuelve como cualquier otro.
$\mathbf{I}_1$, horaria, e $\mathbf{I}_2$, antihoraria, bajan las dos por la rama común, y las ecuaciones de lazo son

$$
j6 = (4 + j9 - j1)\,\mathbf{I}_1 - j1\,\mathbf{I}_2,
\qquad
0 = -j1\,\mathbf{I}_1 + (10 + j6 - j1)\,\mathbf{I}_2
$$

*Solución.*
De la segunda, $\mathbf{I}_1 = \dfrac{10 + j5}{j}\,\mathbf{I}_2 = (5 - j10)\,\mathbf{I}_2$.
En la primera, $(4 + j8)(5 - j10) = 100$, y queda

$$
(100 - j)\,\mathbf{I}_2 = j6
\quad\Rightarrow\quad
\mathbf{I}_2 = \frac{j6}{100 - j} = 0.0600\angle 90.57^\circ\,\text{A}
$$

$$
\mathbf{I}_1 = (5 - j10)\,\mathbf{I}_2 = 0.671\angle 27.14^\circ\,\text{A},
\qquad
\mathbf{V}_o = -10\,\mathbf{I}_2 = 0.600\angle{-89.43^\circ}\,\text{V}
$$

El signo menos de $\mathbf{V}_o$ se debe a que $\mathbf{I}_2$ sube por el resistor de 10 Ω, hacia el $+$ de la tensión.
El libro aproxima $100 - j \approx 100$ y obtiene $\mathbf{I}_2 = j0.06$ A, $\mathbf{I}_1 = 0.6 + j0.3$ A y $\mathbf{V}_o = 0.6\angle{-90^\circ}$ V; el valor exacto de $\mathbf{I}_1$ es $0.5969 + j0.3060$ A.

*Verificación.*
Sin la red T, con las bobinas acopladas: $\mathbf{I}_1$ entra por el punto de la bobina de $j8\,\Omega$ e $\mathbf{I}_2$ baja por la de $j5\,\Omega$ y sale por su punto, así que la mutua lleva signo menos, y las ecuaciones de lazo son $(4 + j8)\,\mathbf{I}_1 - j\mathbf{I}_2 = j6$ y $-j\mathbf{I}_1 + (10 + j5)\,\mathbf{I}_2 = 0$: las mismas que las de la red T.
El balance de potencia, con fasores eficaces, $\lvert\mathbf{I}_1\rvert^2 = 0.44996\,\text{A}^2$ y $\lvert\mathbf{I}_2\rvert^2 = 0.0035996\,\text{A}^2$, también cierra: la fuente entrega $\operatorname{Re}(j6\,\mathbf{I}_1^*) = 1.8358$ W, y los resistores disipan $4\,\lvert\mathbf{I}_1\rvert^2 + 10\,\lvert\mathbf{I}_2\rvert^2 = 1.7998 + 0.0360 = 1.8358$ W.

??? example "Código del ejemplo 13.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_6.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_6.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_6.m"
        ```

!!! warning "Errata del libro"
    Figura 13.27, p. 572, dice que la fuente es de $60\angle 90^\circ$ V; debe decir $6\angle 90^\circ$ V, porque el ejemplo 13.6 dice que el circuito es el del problema de práctica 13.1 (figura 13.10, con fuente de $6\angle 90^\circ$ V) y la solución escribe la fuente como $j6$.

#### Problema de práctica 13.6: el ejemplo 13.1 con la red T

Se pide resolver el circuito del ejemplo 13.1 (figura 13.9) reemplazando las bobinas acopladas por su red T (p. 573).
Respuesta del libro: $\mathbf{I}_1 = 13\angle{-49.4^\circ}$ A, $\mathbf{I}_2 = 2.91\angle 14.04^\circ$ A.

![Figura 13.9, la del ejemplo 13.1: fuente de 12∠0° V a la izquierda, con el + arriba; arriba, un capacitor de −j4 Ω hasta la bobina de j5 Ω, que baja con el punto en su terminal superior. A la derecha, la bobina de j6 Ω, con el punto arriba, cierra el lazo 2 con un resistor de 12 Ω. Una flecha curva marca la mutua j3 Ω; corrientes de lazo I1 e I2 en sentido horario.](img/cap13/fig-13-09.png)

*Planteo.*
Los dos puntos están arriba, como en la figura 13.21.
$\mathbf{I}_1$ entra por el punto de la bobina de $j5\,\Omega$, e $\mathbf{I}_2$, horaria, sale por el de la bobina de $j6\,\Omega$: la corriente que entra por ese punto es $-\mathbf{I}_2$.
Las fórmulas (13.46) suponen corrientes entrando por los puntos, y con $-\mathbf{I}_2$ como corriente del puerto 2 se aplican con $M$ sin cambiar de signo.
La red T une los bornes inferiores de las dos bobinas; en la figura 13.9 los dos lazos no tienen ninguna otra conexión, así que unirlos en un punto no hace circular corriente entre ellos y no cambia el circuito.

*Ecuaciones.*
Las ramas de la red T, en reactancias, son

$$
j\omega L_a = j5 - j3 = j2\,\Omega,
\qquad
j\omega L_b = j6 - j3 = j3\,\Omega,
\qquad
j\omega L_c = j3\,\Omega
$$

Por la rama común baja $\mathbf{I}_1 - \mathbf{I}_2$, y las LTK de los dos lazos son

$$
(-j4 + j2 + j3)\,\mathbf{I}_1 - j3\,\mathbf{I}_2 = 12,
\qquad
-j3\,\mathbf{I}_1 + (j3 + j3 + 12)\,\mathbf{I}_2 = 0
$$

Son las ecuaciones (13.1.1) y (13.1.2) del ejemplo 13.1: $j\,\mathbf{I}_1 - j3\,\mathbf{I}_2 = 12$ y $-j3\,\mathbf{I}_1 + (12 + j6)\,\mathbf{I}_2 = 0$.

*Solución.*
Como en el ejemplo 13.1, $\mathbf{I}_1 = (2 - j4)\,\mathbf{I}_2$ y $(4 - j)\,\mathbf{I}_2 = 12$:

$$
\mathbf{I}_2 = \frac{12}{4 - j} = 2.8235 + j0.7059 = 2.910\angle 14.04^\circ\,\text{A},
\qquad
\mathbf{I}_1 = 8.4706 - j9.8824 = 13.02\angle{-49.40^\circ}\,\text{A}
$$

(el libro escribe $13\angle{-49.4^\circ}$ A, con menos cifras).

*Verificación.*
Las corrientes coinciden con las del ejemplo 13.1, obtenidas con las bobinas acopladas y la mutua en cada ecuación.
La tensión del puerto 2 (borne superior de la bobina de $j6\,\Omega$ respecto de la línea común) es, en la red T, la de la rama común menos la de $L_b$: $j3\,(\mathbf{I}_1 - \mathbf{I}_2) - j3\,\mathbf{I}_2 = (31.765 + j16.941) - (-2.118 + j8.471) = 33.88 + j8.47$ V.
En el circuito original es la tensión de la bobina, $j6\,(-\mathbf{I}_2) + j3\,\mathbf{I}_1 = 33.88 + j8.47$ V, y también la del resistor, $12\,\mathbf{I}_2$.
Un análisis `.ac` en ngspice con $\omega = 1$ rad/s, tres inductores sin acoplamiento (2 H, 3 H y 3 H) y $C = 0.25$ F da $\mathbf{I}_1 = 8.4706 - j9.8824$ A e $\mathbf{I}_2 = 2.8235 + j0.7059$ A.

??? example "Código del problema de práctica 13.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_6.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_6.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_6.m"
        ```

*Libro: sección 13.4, ecuaciones (13.40)–(13.48), figuras 13.19–13.29, ejemplos 13.4–13.6, pp. 567–573.*

## 13.5 Transformadores ideales

### Del acoplamiento perfecto al transformador ideal

El **transformador ideal** se obtiene llevando al extremo dos bobinas acopladas sin resistencia: acoplamiento perfecto e inductancias que crecen sin límite.
En la práctica se aproxima con dos devanados de muchas vueltas sobre un núcleo común de hierro de alta permeabilidad, que obliga a casi todo el flujo a atravesar las dos bobinas.

El límite se ve en las ecuaciones de las bobinas sin pérdidas (13.49):

$$
\mathbf{V}_1 = j\omega L_1\mathbf{I}_1 + j\omega M\mathbf{I}_2,
\qquad
\mathbf{V}_2 = j\omega M\mathbf{I}_1 + j\omega L_2\mathbf{I}_2
$$

Despejando $\mathbf{I}_1$ de la primera y llevándolo a la segunda,

$$
\mathbf{V}_2 = \frac{M}{L_1}\mathbf{V}_1 + j\omega\left(L_2 - \frac{M^2}{L_1}\right)\mathbf{I}_2
$$

Con acoplamiento perfecto, $M^2 = L_1L_2$, el paréntesis se anula y la tensión del secundario deja de depender de la corriente:

$$
\mathbf{V}_2 = \sqrt{\frac{L_2}{L_1}}\,\mathbf{V}_1 = n\mathbf{V}_1
$$

donde $n = \sqrt{L_2/L_1}$ es la **relación de vueltas** (como $L \propto N^2$, $n = N_2/N_1$).
La tensión del secundario queda fijada por la del primario y no por la carga: es la primera propiedad del transformador ideal.

La segunda se obtiene de la corriente.
La primera de las ecuaciones (13.49), con $M/L_1 = \sqrt{L_2/L_1} = n$, da

$$
\mathbf{I}_1 = \frac{\mathbf{V}_1}{j\omega L_1} - \frac{M}{L_1}\,\mathbf{I}_2 = \frac{\mathbf{V}_1}{j\omega L_1} - n\,\mathbf{I}_2
$$

El primer término es la **corriente de magnetización**, la que el primario toma aun con el secundario abierto; el segundo compensa los amperes-vuelta de la corriente del secundario.
Si $L_1$, $L_2$ y $M$ tienden a infinito con $n$ fijo, la corriente de magnetización tiende a cero y queda $\mathbf{I}_1 = -n\,\mathbf{I}_2$.
El signo menos corresponde a las referencias de (13.49), con las dos corrientes entrando por los puntos; con $\mathbf{I}_2$ saliendo hacia la carga, como en la figura 13.31, es $\mathbf{I}_1 = n\,\mathbf{I}_2$.
Un transformador es entonces ideal si:

1. sus bobinas tienen reactancias muy grandes ($L_1, L_2, M \to \infty$);
2. el acoplamiento es perfecto ($k = 1$);
3. los devanados no tienen pérdidas ($R_1 = R_2 = 0$).

Los transformadores de núcleo de hierro de los sistemas de potencia se acercan mucho a este modelo.
El símbolo (figura 13.30 del libro) lleva dos líneas verticales entre las bobinas, que indican núcleo de hierro y lo distinguen del transformador lineal.

### Relaciones de tensión y de corriente

Como el mismo flujo $\phi$ atraviesa las $N_1$ y las $N_2$ vueltas (figura 13.31), la ley de Faraday aplicada a cada devanado da $v_1 = N_1\,d\phi/dt$ y $v_2 = N_2\,d\phi/dt$ (ecuación 13.50), y su cociente es

$$
\frac{\mathbf{V}_2}{\mathbf{V}_1} = \frac{N_2}{N_1} = n
\tag{13.52}
$$

![Figura 13.31: transformador ideal 1:n. Fuente V conectada al primario; la corriente I1 entra por el terminal superior del primario, que tiene el punto; la corriente I2 sale por el terminal superior del secundario, que también tiene el punto, hacia la carga ZL. Las tensiones V1 y V2 tienen el + arriba.](img/cap13/fig-13-31.png)

Un transformador ideal no tiene pérdidas ni guarda energía, así que la potencia que entra por el primario sale por el secundario en cada instante, $v_1i_1 = v_2i_2$ (ecuación 13.53).
Dividiendo por $v_1i_2$ resulta $i_1/i_2 = v_2/v_1$, y con (13.52), en fasores, $\mathbf{I}_1/\mathbf{I}_2 = \mathbf{V}_2/\mathbf{V}_1 = n$ (ecuación 13.54).
Las corrientes cambian, por lo tanto, en la proporción inversa que las tensiones:

$$
\frac{\mathbf{I}_2}{\mathbf{I}_1} = \frac{N_1}{N_2} = \frac{1}{n}
\tag{13.55}
$$

!!! warning "Errata del libro"
    Ecuación (13.55), p. 575, dice $\mathbf{I}_2/\mathbf{I}_1 = N_2/N_1 = 1/n$; debe decir $N_1/N_2 = 1/n$, porque $n = N_2/N_1$ por (13.52) y la ecuación anterior, (13.54), da $\mathbf{I}_1/\mathbf{I}_2 = n$.

La misma relación se deduce del núcleo: con permeabilidad infinita, la fuerza magnetomotriz neta tiene que ser nula, y los amperes-vuelta de un devanado compensan exactamente los del otro ($N_1\mathbf{I}_1 = N_2\mathbf{I}_2$ con las referencias de la figura 13.31).
Despejadas,

$$
\mathbf{V}_1 = \frac{\mathbf{V}_2}{n},
\quad
\mathbf{V}_2 = n\mathbf{V}_1,
\qquad
\mathbf{I}_1 = n\mathbf{I}_2,
\quad
\mathbf{I}_2 = \frac{\mathbf{I}_1}{n}
\tag{13.56, 13.57}
$$

Según $n$, el transformador es:

| $n = N_2/N_1$ | Nombre | Tensión del secundario |
|:--|:--|:--|
| $n = 1$ | de aislamiento | igual a la del primario (sección 13.9.1) |
| $n > 1$ | elevador | mayor que la del primario |
| $n < 1$ | reductor | menor que la del primario |

Los datos de placa dan las tensiones nominales como $V_1/V_2$, en valores **eficaces**: un transformador de 2 400/120 V es reductor, con $n = 1/20$.
En una red, los elevadores están a la salida de las centrales y los reductores en las subestaciones y en los centros de distribución (sección 13.9.3).

!!! warning "El transformador ideal sólo vale para ca"
    Las relaciones (13.52) y (13.55) se deducen de $d\phi/dt$: con tensiones y corrientes constantes no hay inducción.
    Un transformador real excitado con cd en estado estable no transmite nada al secundario, y su primario es un cortocircuito (sólo queda la resistencia del devanado).
    El modelo con fuentes controladas que se usa en los simuladores (sección 13.8), en cambio, transmitiría la cd: no debe usarse para un análisis de cd.

### Los signos: dónde están los puntos

Las relaciones anteriores valen con las referencias de la figura 13.31; si se invierte una polaridad o una corriente, $n$ se convierte en $-n$.
El libro lo resume en dos reglas:

1. Si $\mathbf{V}_1$ y $\mathbf{V}_2$ tienen las dos el $+$ en el punto (o las dos en el terminal sin punto), se usa $+n$ en (13.52); si no, $-n$.
2. Si $\mathbf{I}_1$ e $\mathbf{I}_2$ **entran** las dos por los puntos (o salen las dos), se usa $-n$ en (13.55); si una entra y la otra sale, $+n$.

La regla 2 tiene una justificación física directa: dos corrientes que entran por los puntos producen flujos que se suman, y el núcleo ideal no admite fuerza magnetomotriz neta; la única posibilidad es $N_1\mathbf{I}_1 + N_2\mathbf{I}_2 = 0$, es decir, $\mathbf{I}_2 = -\mathbf{I}_1/n$.
La figura 13.32 del libro muestra los cuatro casos.

![Figura 13.32: cuatro transformadores ideales N1:N2. a) Puntos arriba en los dos devanados, V1 y V2 con el + arriba, I1 entra por el punto e I2 sale por el punto: V2/V1 = N2/N1 e I2/I1 = N1/N2. b) Igual, pero I2 entra por el punto del secundario: V2/V1 = N2/N1 e I2/I1 = −N1/N2. c) El punto del primario está abajo, V1 con el + arriba, e I2 entra por el punto superior del secundario: V2/V1 = −N2/N1 e I2/I1 = N1/N2. d) Punto del primario arriba y del secundario abajo, I1 entra por el punto e I2 sale por el terminal superior sin punto: V2/V1 = −N2/N1 e I2/I1 = −N1/N2.](img/cap13/fig-13-32.png)

!!! warning "Dos convenciones para la relación de transformación"
    El libro define $n = N_2/N_1$ (secundario sobre primario), de modo que $\mathbf{V}_2 = n\mathbf{V}_1$.
    En los textos de máquinas y de sistemas de potencia es más común $a = N_1/N_2$ (primario sobre secundario), y en los programas de flujo de potencia la relación se expresa como una **toma** $t$ cercana a 1 respecto de las tensiones nominales.
    Antes de usar una fórmula de otra fuente conviene verificar cuál de las relaciones usa: con la otra, $n$ y $1/n$ se intercambian.

### La potencia y la impedancia reflejada

Con (13.56) y (13.57), la potencia compleja que entra al primario es

$$
\mathbf{S}_1 = \mathbf{V}_1\mathbf{I}_1^* = \frac{\mathbf{V}_2}{n}\,(n\mathbf{I}_2)^* = \mathbf{V}_2\mathbf{I}_2^* = \mathbf{S}_2
\tag{13.58}
$$

El transformador ideal no absorbe potencia activa ni reactiva: entrega al secundario exactamente lo que recibe.

La impedancia que ve la fuente de la figura 13.31 es

$$
\mathbf{Z}_{\text{ent}} = \frac{\mathbf{V}_1}{\mathbf{I}_1} = \frac{\mathbf{V}_2/n}{n\mathbf{I}_2} = \frac{1}{n^2}\,\frac{\mathbf{V}_2}{\mathbf{I}_2}
\tag{13.59}
$$

y como $\mathbf{V}_2/\mathbf{I}_2 = \mathbf{Z}_L$,

$$
\mathbf{Z}_{\text{ent}} = \frac{\mathbf{Z}_L}{n^2}
\tag{13.60}
$$

Es la **impedancia reflejada** del transformador ideal: una carga vista desde el otro lado se divide por el cuadrado de la relación de vueltas, conservando su ángulo.
A diferencia de la reflejada del transformador lineal (13.42), no invierte el ángulo: una carga inductiva se ve inductiva, porque en el ideal no hay inductancia de magnetización que la corriente del secundario tenga que compensar.
Como $n$ aparece al cuadrado, el resultado tampoco depende de los puntos.
Una forma de recordar la dirección: el lado de **mayor tensión** es el de **mayor impedancia**; vista desde 132 kV, una impedancia de 13.2 kV se multiplica por $10^2 = 100$.

!!! warning "Errata del libro"
    Ecuación (13.59), p. 576, dice $\mathbf{Z}_{\text{ent}} = \mathbf{V}_2/\mathbf{I}_1$; debe decir $\mathbf{V}_1/\mathbf{I}_1$, porque la impedancia de entrada es la tensión del primario sobre su corriente y sólo así, con (13.56) y (13.57), resulta $(1/n^2)\,\mathbf{V}_2/\mathbf{I}_2$.

Las dos impedancias reflejadas del capítulo se conectan con un límite.
En (13.41) sin resistencias y con acoplamiento perfecto, $M^2 = L_1L_2$, los dos términos se reúnen sobre un denominador común y el producto $\omega^2L_1L_2$ se cancela:

$$
\mathbf{Z}_{\text{ent}} = j\omega L_1 + \frac{\omega^2L_1L_2}{j\omega L_2 + \mathbf{Z}_L}
= \frac{j\omega L_1\,\mathbf{Z}_L}{j\omega L_2 + \mathbf{Z}_L}
= \frac{j\omega L_1\,(\mathbf{Z}_L/n^2)}{j\omega L_1 + \mathbf{Z}_L/n^2}
$$

(en el último paso se dividen numerador y denominador por $n^2 = L_2/L_1$).
Es el paralelo de la reactancia del primario, $j\omega L_1$, con la carga reflejada $\mathbf{Z}_L/n^2$: un transformador sin pérdidas y perfectamente acoplado se ve desde la fuente como la carga reflejada con la reactancia de magnetización en paralelo.
Cuando $L_1 \to \infty$, esa rama en paralelo deja de tomar corriente y queda (13.60).
Con datos supuestos, $n = 2$ y $\mathbf{Z}_L = 20\,\Omega$ (reflejada: 5 Ω):

| $\omega L_1$ | $\mathbf{Z}_{\text{ent}}$ |
|--:|:--|
| 10 Ω | $4.000 + j2.000\,\Omega$ |
| 100 Ω | $4.9875 + j0.2494\,\Omega$ |
| 1 000 Ω | $4.9999 + j0.0250\,\Omega$ |
| $\to \infty$ | $5\,\Omega$ |

La inversión del ángulo de (13.42) y su conservación en (13.60) no se contradicen.
En ese mismo límite, la reflejada del transformador lineal tiende a $-j\omega L_1 + \mathbf{Z}_L/n^2$: su reactancia negativa cancela la reactancia propia del primario, y lo que queda es la carga dividida por $n^2$, con su ángulo.
Con $\omega L_1 = 1\,000\,\Omega$ en la tabla, $\mathbf{Z}_R = 4.9999 - j999.975\,\Omega$.

Esta propiedad sirve para **acoplar impedancias** (elegir $n$ para que la carga reflejada tenga el valor que conviene a la fuente, sección 13.9.2) y, sobre todo, para eliminar el transformador del análisis.

### Reflejar un circuito entero

En el circuito de la figura 13.33, con fuentes e impedancias de los dos lados, se puede reemplazar todo lo que está a la derecha de los terminales a-b por su equivalente de Thevenin visto desde el primario.

![Figura 13.33: circuito con transformador ideal 1:n. A la izquierda, fuente Vs1 con impedancia Z1 en serie, conectada a los terminales a-b del primario; la corriente I1 entra por a. A la derecha, los terminales c-d del secundario, con la corriente I2 saliendo por c hacia la impedancia Z2 y la fuente Vs2. Los dos puntos están arriba, y V1 y V2 tienen el + arriba.](img/cap13/fig-13-33.png)

- **Tensión de Thevenin.** Con a-b abiertos, $\mathbf{I}_1 = 0$, luego $\mathbf{I}_2 = 0$, no cae tensión en $\mathbf{Z}_2$ y $\mathbf{V}_2 = \mathbf{V}_{s2}$; entonces $\mathbf{V}_{\text{Th}} = \mathbf{V}_1 = \mathbf{V}_{s2}/n$ (ecuación 13.61).
- **Impedancia de Thevenin.** Con $\mathbf{V}_{s2}$ apagada y una fuente de prueba en a-b, $\mathbf{V}_2 = \mathbf{Z}_2\mathbf{I}_2$ y, con (13.56)–(13.57), $\mathbf{Z}_{\text{Th}} = \mathbf{V}_1/\mathbf{I}_1 = \mathbf{Z}_2/n^2$ (ecuación 13.62), que es (13.60) otra vez.

El resultado es el circuito de la figura 13.35, que ya no tiene transformador.

![Figura 13.35: circuito equivalente reflejado al primario: fuente Vs1, impedancia Z1, terminales a-b con la tensión V1, impedancia Z2/n² y fuente Vs2/n, todo en un solo lazo.](img/cap13/fig-13-35.png)

Lo mismo puede hacerse en el otro sentido, llevando el primario al lado del secundario (figura 13.36).

![Figura 13.36: circuito equivalente reflejado al secundario: fuente nVs1, impedancia n²Z1, terminales c-d con la tensión V2, impedancia Z2 y fuente Vs2, todo en un solo lazo.](img/cap13/fig-13-36.png)

Las dos reglas del libro se resumen en una tabla:

| Al llevar un elemento… | del secundario al primario | del primario al secundario |
|:--|:--|:--|
| impedancia | se divide por $n^2$ | se multiplica por $n^2$ |
| fuente de tensión | se divide por $n$ | se multiplica por $n$ |
| fuente de corriente | se multiplica por $n$ | se divide por $n$ |

La potencia de cada elemento es la misma en el circuito original y en el reflejado, por (13.58).
Dos condiciones limitan el método:

- **No debe haber conexiones entre los dos lados** fuera del propio transformador (como el resistor de 30 Ω del ejemplo 13.9): si las hay, se resuelve por lazos o nodos, con (13.56)–(13.57) como ecuaciones adicionales.
- **Los puntos determinan el signo:** si un punto cambia de extremo, la fuente reflejada cambia de signo (se usa $-n$ en lugar de $n$); las impedancias reflejadas no cambian.

### Ejemplo 13.7 del libro: vueltas y corrientes nominales

Un transformador ideal tiene datos de placa de 2 400/120 V y 9.6 kVA, y 50 vueltas en el secundario; se piden la relación de vueltas, las vueltas del primario y las corrientes nominales de los dos devanados (p. 578).
Es un cálculo con los datos de placa, sin circuito.

*Planteo.*
La placa da las tensiones como $V_1/V_2$, en valores eficaces: $V_1 = 2\,400$ V y $V_2 = 120$ V.
La tensión del secundario es la menor, así que el transformador es reductor y $n < 1$.
La potencia nominal es la potencia aparente que el transformador puede transferir, la misma en los dos devanados porque el ideal no absorbe potencia.

*Ecuaciones.*

$$
n = \frac{V_2}{V_1} = \frac{N_2}{N_1},
\qquad
S = V_1I_1 = V_2I_2
$$

*Solución.*

- a) $n = 120/2\,400 = 0.05$, es decir, $1/20$.
- b) $N_1 = N_2/n = 50/0.05 = 1\,000$ vueltas.
- c) $I_1 = 9\,600/2\,400 = 4$ A e $I_2 = 9\,600/120 = 80$ A.

*Verificación.*
Las corrientes cumplen (13.57), $I_2 = I_1/n = 4/0.05 = 80$ A, y los amperes-vuelta de los dos devanados son iguales: $1\,000 \times 4 = 50 \times 80 = 4\,000$.
La tensión por vuelta también coincide, $2\,400/1\,000 = 120/50 = 2.4$ V, como exige que el mismo flujo atraviese todas las vueltas.
La carga que lleva el transformador a su régimen nominal es de $120/80 = 1.5\,\Omega$ en el secundario; vista desde el primario es $2\,400/4 = 600\,\Omega$, y el cociente, 400, es $1/n^2$, como indica (13.60).

??? example "Código del ejemplo 13.7"

    === "Python"

        ```python title="ejemplo_13_7.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_7.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_7.m"
        ```

#### Problema de práctica 13.7: datos de placa de un transformador de 3 300/110 V

Por el primario de un transformador ideal de 3 300/110 V circulan 3 A; se piden la relación de vueltas, la potencia nominal en kVA y la corriente del secundario (p. 578).
Respuesta del libro: a) $n = 1/30$, b) 9.9 kVA, c) 90 A.
Es un cálculo con los datos de placa, sin circuito.

*Planteo.*
Las tensiones de placa son eficaces, $V_1 = 3\,300$ V y $V_2 = 110$ V; el transformador es reductor y $n < 1$.
Con 3 A en el primario, la potencia aparente que transfiere es la misma en los dos devanados.

*Ecuaciones.*

$$
n = \frac{V_2}{V_1},
\qquad
S = V_1I_1,
\qquad
I_2 = \frac{I_1}{n}
$$

*Solución.*

- a) $n = 110/3\,300 = 1/30 = 0.03333$: el primario tiene 30 veces más vueltas que el secundario.
- b) $S = 3\,300 \times 3 = 9\,900$ VA $= 9.9$ kVA.
- c) $I_2 = 3/(1/30) = 90$ A.

*Verificación.*
Con las magnitudes del secundario, $V_2I_2 = 110 \times 90 = 9\,900$ VA, la misma potencia.
Los amperes-vuelta coinciden: si el secundario tiene $N_2$ vueltas, el primario tiene $30N_2$, y $30N_2 \times 3 = N_2 \times 90$.

??? example "Código del problema de práctica 13.7"

    === "Python"

        ```python title="problema_de_practica_13_7.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_7.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_7.m"
        ```

### Ejemplo 13.8 del libro: reflejar y no olvidar los puntos

Se piden la corriente de la fuente, la tensión de salida y la potencia compleja de la fuente del circuito de la figura 13.37 (pp. 578–579); el libro refleja la carga al primario, y aquí se refleja el primario al secundario, que obliga a considerar el signo de la fuente reflejada.

![Figura 13.37: fuente de 120∠0° V rms; resistor de 4 Ω y capacitor de −j6 Ω en serie hasta el terminal superior del primario de un transformador ideal 1:2. El punto del primario está en su terminal inferior y el del secundario en su terminal superior. V1 y V2 tienen el + arriba; I1 entra por el terminal superior del primario e I2 sale por el terminal superior del secundario hacia una carga de 20 Ω con tensión Vo.](img/cap13/fig-13-37.png)

*Signos.*
$\mathbf{V}_1$ tiene el $+$ en el terminal sin punto y $\mathbf{V}_2$ en el punto: por la regla 1, $\mathbf{V}_2 = -2\mathbf{V}_1$.
$\mathbf{I}_1$ entra por arriba y sale por el punto de abajo, e $\mathbf{I}_2$ sale por el punto del secundario: las dos **salen** por los puntos, y por la regla 2, $\mathbf{I}_2 = -\mathbf{I}_1/2$.

*Reflejo al secundario.*
Con $n = 2$, la impedancia del primario se multiplica por 4 y la fuente por $-2$ (el signo menos es el de la regla 1):

$$
\mathbf{I}_2 = \frac{-2(120)}{4(4 - j6) + 20} = \frac{-240}{36 - j24} = 5.547\angle{-146.31^\circ}\,\text{A}
$$

$$
\mathbf{V}_o = 20\,\mathbf{I}_2 = 110.9\angle{-146.31^\circ}\,\text{V},
\qquad
\mathbf{I}_1 = -2\,\mathbf{I}_2 = 11.09\angle 33.69^\circ\,\text{A}
$$

El libro escribe $\mathbf{V}_o = 110.9\angle 213.69^\circ$ V, el mismo fasor ($213.69^\circ - 360^\circ = -146.31^\circ$).
Por el camino del libro, la impedancia de entrada es $4 - j6 + 20/4 = 9 - j6 = 10.82\angle{-33.69^\circ}\,\Omega$, y da la misma $\mathbf{I}_1$.

*Potencia.*

$$
\mathbf{S} = \mathbf{V}_s\mathbf{I}_1^* = 120\,(11.09\angle{-33.69^\circ}) = 1331\angle{-33.69^\circ} = 1107.7 - j738.5\,\text{VA}
$$

(el libro da 1330.8 VA porque redondea la corriente a 11.09 A).
El balance cierra: el resistor de 4 Ω disipa $4\,(11.09)^2 = 492.3$ W, la carga $20\,(5.547)^2 = 615.4$ W, y la suma es 1107.7 W; el capacitor aporta $-6\,(11.09)^2 = -738.5$ var, toda la reactiva.
El transformador no aparece en el balance: no absorbe potencia.

*Verificación.*
En ngspice, con $\omega = 1$ rad/s ($C = 1/6$ F) y el transformador ideal modelado con un par de fuentes controladas (sección 13.8), la corriente de la fuente es $9.231 + j6.154$ A, $\mathbf{V}_o = -92.31 - j61.54$ V y la potencia de la fuente $1107.7 - j738.5$ VA.

??? example "Código del ejemplo 13.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_8.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_8.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_8.m"
        ```

#### Problema de práctica 13.8: un ideal 1:4 con los puntos en extremos opuestos

Se piden $\mathbf{V}_o$ y la potencia compleja que entrega la fuente en el circuito de la figura 13.38 (p. 579).
Respuesta del libro: $\mathbf{V}_o = 178.9\angle 116.56^\circ$ V, $\mathbf{S} = 2\,981.5\angle{-26.56^\circ}$ VA.

![Figura 13.38: fuente de 100∠0° V rms a la izquierda, con el + arriba; resistor de 2 Ω arriba hasta el terminal superior del primario de un transformador ideal 1:4, por el que entra la corriente I1. El punto del primario está arriba y el del secundario abajo; V1 y V2 tienen el + arriba. La corriente I2 sale por el terminal superior del secundario hacia un resistor de 16 Ω y un capacitor de −j24 Ω, que baja a la línea inferior, con la tensión Vo, + arriba.](img/cap13/fig-13-38.png)

*Planteo.*
Con $N_1 : N_2 = 1 : 4$, $n = 4$.
$\mathbf{V}_1$ tiene el $+$ en el punto y $\mathbf{V}_2$ en el terminal sin punto: por la regla 1, $\mathbf{V}_2 = -4\,\mathbf{V}_1$.
$\mathbf{I}_1$ entra por el punto del primario; $\mathbf{I}_2$ sale por el terminal superior del secundario, de modo que dentro del devanado circula de abajo hacia arriba y entra por su punto: las dos entran, y por la regla 2, $\mathbf{I}_2 = -\mathbf{I}_1/4$.

*Ecuaciones.*

$$
100 = 2\,\mathbf{I}_1 + \mathbf{V}_1,
\qquad
\mathbf{V}_2 = (16 - j24)\,\mathbf{I}_2,
\qquad
\mathbf{V}_2 = -4\,\mathbf{V}_1,
\qquad
\mathbf{I}_1 = -4\,\mathbf{I}_2
$$

*Solución.*
Con $\mathbf{V}_1 = -(16 - j24)\,\mathbf{I}_2/4 = -(4 - j6)\,\mathbf{I}_2$ e $\mathbf{I}_1 = -4\,\mathbf{I}_2$, la primera ecuación queda $100 = -(8 + 4 - j6)\,\mathbf{I}_2$:

$$
\mathbf{I}_2 = \frac{-100}{12 - j6} = -6.6667 - j3.3333 = 7.4536\angle{-153.43^\circ}\,\text{A},
\qquad
\mathbf{I}_1 = -4\,\mathbf{I}_2 = 26.667 + j13.333 = 29.814\angle 26.57^\circ\,\text{A}
$$

$$
\mathbf{V}_o = -j24\,\mathbf{I}_2 = -80 + j160 = 178.89\angle 116.57^\circ\,\text{V}
$$

$$
\mathbf{S} = 100\,\mathbf{I}_1^* = 2\,666.7 - j1\,333.3 = 2\,981.4\angle{-26.57^\circ}\,\text{VA}
$$

(el libro redondea la última cifra y escribe 2 981.5 VA; los ángulos, $116.56^\circ$ y $-26.56^\circ$, también difieren en la última cifra).

*Verificación.*
Por reflexión: la carga vista desde el primario es $(16 - j24)/n^2 = 1 - j1.5\,\Omega$, y $\mathbf{I}_1 = 100/(2 + 1 - j1.5) = 26.667 + j13.333$ A, la misma; la impedancia reflejada no depende de los puntos.
El balance cierra sin el transformador: el resistor de 2 Ω disipa $2\,(29.814)^2 = 1\,777.8$ W, el de 16 Ω $16\,(7.4536)^2 = 888.9$ W (suma 2 666.7 W), y el capacitor aporta $-24\,(7.4536)^2 = -1\,333.3$ var.
En ngspice, con el subcircuito `ideal` de la sección 13.8 conectado como `X1 p 0 0 q` (punto del secundario en la línea común) y $C = 1/24$ F, $\mathbf{V}_o = -80 + j160$ V y $\mathbf{S} = 2\,666.7 - j1\,333.3$ VA.

??? example "Código del problema de práctica 13.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_8.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_8.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_8.m"
        ```

### Ejemplo 13.9 del libro: cuando no se puede reflejar

Se pide la potencia del resistor de 10 Ω de la figura 13.39 (pp. 579–580).
El resistor de 30 Ω une los terminales inferiores del primario y del secundario con la línea común: hay una conexión entre los dos lados y la reflexión no es aplicable.

![Figura 13.39: fuente de 120∠0° V rms a la izquierda, resistor de 20 Ω arriba hasta el terminal superior del primario de un transformador ideal 2:1. El punto del primario está arriba y el del secundario abajo; V1 y V2 tienen el + arriba. Los terminales inferiores de los dos devanados están unidos y bajan por un resistor de 30 Ω a la línea inferior. Del terminal superior del secundario sale un conductor hacia la derecha y baja por un resistor de 10 Ω a la línea inferior. Corrientes de lazo I1 e I2 en sentido horario.](img/cap13/fig-13-39.png)

*Signos.*
Con $N_1 : N_2 = 2 : 1$, $n = 1/2$.
$\mathbf{V}_1$ tiene el $+$ en el punto y $\mathbf{V}_2$ en el terminal sin punto: $\mathbf{V}_2 = -\tfrac12\mathbf{V}_1$.
$\mathbf{I}_1$ baja por el primario y entra por su punto; $\mathbf{I}_2$ (horaria en el lazo derecho) sube por el secundario y entra por su punto, que está abajo: las dos entran, y $\mathbf{I}_2 = -\mathbf{I}_1/n = -2\mathbf{I}_1$.

*Ecuaciones de lazo.*
El lazo 1 pasa por la fuente, el resistor de 20 Ω, el primario (cae $\mathbf{V}_1$) y el resistor de 30 Ω, que comparte con el lazo 2.
El lazo 2 sube por el secundario (de $-$ a $+$, una subida de $\mathbf{V}_2$), baja por 10 Ω y sube por 30 Ω:

$$
-120 + 20\mathbf{I}_1 + \mathbf{V}_1 + 30(\mathbf{I}_1 - \mathbf{I}_2) = 0,
\qquad
-\mathbf{V}_2 + 10\mathbf{I}_2 + 30(\mathbf{I}_2 - \mathbf{I}_1) = 0
$$

Con $\mathbf{V}_1 = -2\mathbf{V}_2$ e $\mathbf{I}_1 = -\mathbf{I}_2/2$ quedan dos ecuaciones en $\mathbf{V}_2$ e $\mathbf{I}_2$:

$$
-55\,\mathbf{I}_2 - 2\mathbf{V}_2 = 120,
\qquad
\mathbf{V}_2 = 55\,\mathbf{I}_2
$$

y entonces $-165\,\mathbf{I}_2 = 120$, $\mathbf{I}_2 = -0.7273$ A, y

$$
P_{10} = (0.7273)^2(10) = 5.29\,\text{W}
$$

*Verificación.*
Las demás magnitudes son $\mathbf{I}_1 = 0.3636$ A, $\mathbf{V}_1 = 80$ V y $\mathbf{V}_2 = -40$ V.
La fuente entrega $120 \times 0.3636 = 43.64$ W; los resistores disipan $20(0.3636)^2 + 30(1.0909)^2 + 10(0.7273)^2 = 2.64 + 35.70 + 5.29 = 43.64$ W.
El primario absorbe $\mathbf{V}_1\mathbf{I}_1 = 29.09$ W y el secundario entrega $(-40)(-0.7273) = 29.09$ W: el transformador transfiere la potencia sin absorber nada.
ngspice, con el transformador ideal de fuentes controladas, da $\mathbf{I}_1 = 0.3636$ A, $\mathbf{I}_2 = -0.7273$ A y 5.289 W.

??? example "Código del ejemplo 13.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_9.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_9.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_9.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 13.9, p. 580, dice que la LTK del lazo 2 es $-\mathbf{V}_2 + (10 + 30)\mathbf{I}_2 + 30\mathbf{I}_2 = 0$, es decir $-30\mathbf{I}_1 + 40\mathbf{I}_2 + \mathbf{V}_2 = 0$ (13.9.2), con $\mathbf{I}_2 = 2\mathbf{I}_1$ (13.9.4) y $-55\mathbf{I}_1 - 2\mathbf{V}_2 = 120$ (13.9.5); debe decir $-\mathbf{V}_2 + (10 + 30)\mathbf{I}_2 - 30\mathbf{I}_1 = 0$, es decir $-30\mathbf{I}_1 + 40\mathbf{I}_2 - \mathbf{V}_2 = 0$, con $\mathbf{I}_2 = -2\mathbf{I}_1$ y $-55\mathbf{I}_2 - 2\mathbf{V}_2 = 120$, porque el término compartido con el lazo 1 lleva $\mathbf{I}_1$, el lazo sube por $\mathbf{V}_2$ y las dos corrientes entran por los puntos.

Desde (13.9.6) el libro usa los signos correctos y su resultado, 5.3 W, es correcto; con las ecuaciones tal como están impresas se obtendría $\mathbf{I}_2 = 2.67$ A.

#### Problema de práctica 13.9: un resistor que une los dos lados del ideal

Se pide $\mathbf{V}_o$ en el circuito de la figura 13.40 (p. 580).
Respuesta del libro: $\mathbf{V}_o = 24$ V.

![Figura 13.40: fuente de 60∠0° V a la izquierda, con el + arriba; resistor de 4 Ω arriba hasta el terminal superior del primario de un transformador ideal 1:2, con el punto arriba. El secundario tiene el punto abajo; desde su terminal superior, un resistor de 2 Ω llega al nodo de la derecha, del que baja un resistor de 8 Ω. Otro resistor de 8 Ω, con la tensión Vo (+ a la izquierda), une por arriba el terminal superior del primario con el nodo de la derecha. Los terminales inferiores de los dos devanados están en la línea inferior.](img/cap13/fig-13-40.png)

*Planteo.*
El resistor de 8 Ω de arriba une el primario con el secundario fuera del transformador: como en el ejemplo 13.9, no se puede reflejar, y se resuelve por nodos con las relaciones del ideal como ecuaciones adicionales.
Con la línea inferior como referencia, sean a el borne superior del primario, b el del secundario y c el nodo de la derecha.
Con $N_1 : N_2 = 1 : 2$, $n = 2$.
El primario tiene el punto en a; el secundario, en la línea común, y su tensión con el $+$ en b es $\mathbf{V}_b = -2\,\mathbf{V}_a$.
Si $\mathbf{I}_1$ entra por el punto del primario, la corriente que entra por el punto del secundario (desde la línea común) es $-\mathbf{I}_1/2$, y es la que sale por b hacia el resistor de 2 Ω.

*Ecuaciones.*
LCK en a, en el borne b y en c:

$$
\frac{60 - \mathbf{V}_a}{4} = \frac{\mathbf{V}_a - \mathbf{V}_c}{8} + \mathbf{I}_1,
\qquad
\frac{\mathbf{V}_b - \mathbf{V}_c}{2} = -\frac{\mathbf{I}_1}{2},
\qquad
\frac{\mathbf{V}_a - \mathbf{V}_c}{8} + \frac{\mathbf{V}_b - \mathbf{V}_c}{2} = \frac{\mathbf{V}_c}{8}
$$

*Solución.*
La segunda da $\mathbf{I}_1 = \mathbf{V}_c - \mathbf{V}_b = \mathbf{V}_c + 2\,\mathbf{V}_a$.
La tercera, multiplicada por 8, queda $\mathbf{V}_a - \mathbf{V}_c - 8\,\mathbf{V}_a - 4\,\mathbf{V}_c = \mathbf{V}_c$, es decir, $\mathbf{V}_c = -\tfrac76\,\mathbf{V}_a$.
La primera, multiplicada por 8, queda $120 = 19\,\mathbf{V}_a + 7\,\mathbf{V}_c = \tfrac{65}{6}\,\mathbf{V}_a$:

$$
\mathbf{V}_a = \frac{144}{13} = 11.0769\,\text{V},
\qquad
\mathbf{V}_c = -\frac{168}{13} = -12.9231\,\text{V},
\qquad
\mathbf{V}_b = -\frac{288}{13} = -22.1538\,\text{V},
\qquad
\mathbf{I}_1 = \frac{120}{13} = 9.2308\,\text{A}
$$

$$
\mathbf{V}_o = \mathbf{V}_a - \mathbf{V}_c = \frac{312}{13} = 24\,\text{V}
$$

*Verificación.*
La fuente entrega $60 \times (60 - 11.0769)/4 = 60 \times 12.2308 = 733.85$ W.
Los resistores disipan $4\,(12.2308)^2 + 24^2/8 + (9.2308)^2/2 + (12.9231)^2/8 = 598.37 + 72 + 42.60 + 20.88 = 733.85$ W.
El primario absorbe $\mathbf{V}_a\mathbf{I}_1 = 11.0769 \times 9.2308 = 102.25$ W y el secundario entrega $\mathbf{V}_b(-\mathbf{I}_1/2) = (-22.1538)(-4.6154) = 102.25$ W: el transformador transfiere la potencia sin absorberla.
En ngspice, con el subcircuito `ideal` conectado como `X1 a 0 0 b`, $\mathbf{V}_o = 24$ V.

??? example "Código del problema de práctica 13.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_9.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_9.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_9.m"
        ```

### Ejemplo propio 13.1: la carga de un alimentador vista desde 132 kV

Ejemplo original, con datos supuestos.
Una subestación reduce de 132 kV a 13.2 kV con un transformador trifásico estrella-estrella que, en este ejemplo, se supone **ideal**.
De la barra de 13.2 kV sale un alimentador de impedancia $\mathbf{Z}_a = 0.4 + j0.8\,\Omega$ por fase, que termina en una carga de impedancia constante: a 13.2 kV absorbería 15 MVA con fp 0.9 atrasado.
La barra de 132 kV se mantiene a su tensión nominal.

- a) Calcular la impedancia de la carga y la del alimentador vistas desde 132 kV.
- b) Calcular las corrientes de los dos lados y la tensión en la carga.
- c) Hacer el balance de potencia y comprobar que se obtiene el mismo resultado al resolver del lado de 13.2 kV.

![Esquema propio, por fase: la barra de 132 kV es una fuente de 76.21∠0° kV, con el + arriba, conectada al primario de un transformador ideal 1:n con n = 0.1 y los puntos arriba; la corriente I1 va de la barra al primario. Del secundario sale la corriente I2 por el alimentador, Za = 0.4 + j0.8 Ω, hasta la carga Zc = 10.454 + j5.063 Ω, que vuelve al terminal inferior del secundario; Vc es la tensión de la carga, con el + arriba.](img/cap13/esquema-alimentador-132kv.png)

*Planteo por fase.*
En una conexión estrella-estrella, la relación de las tensiones de fase es la misma que la de las de línea, y el equivalente por fase es un transformador ideal con $n = 13.2/132 = 0.1$.
La impedancia de la carga, con $\mathbf{Z} = V^2/\mathbf{S}^*$ (capítulo 11) a la tensión nominal, es

$$
\mathbf{Z}_c = \frac{V_L^2}{S}\angle\cos^{-1}0.9 = \frac{(13.2\,\text{kV})^2}{15\,\text{MVA}}\angle 25.84^\circ = 11.616\angle 25.84^\circ = 10.454 + j5.063\,\Omega
$$

*a) Reflexión.*
Vistas desde 132 kV, las impedancias se dividen por $n^2 = 0.01$, es decir, se multiplican por 100:

$$
\mathbf{Z}_c' = 1045.4 + j506.3\,\Omega,
\qquad
\mathbf{Z}_a' = 40 + j80\,\Omega,
\qquad
\mathbf{Z}_{\text{ent}} = 1085.4 + j586.3 = 1233.7\angle 28.38^\circ\,\Omega
$$

Un alimentador de menos de un ohm en 13.2 kV representa, visto desde 132 kV, una impedancia mayor que la de la línea de 132 kV y 80 km de los ejemplos de los capítulos 9 y 11 ($9.6 + j32\,\Omega$): las impedancias referidas a un mismo nivel se suman directamente con las de la red de ese nivel.

*b) Corrientes y tensión.*
Con $\mathbf{V}_1 = 132/\sqrt3 = 76.21\angle 0^\circ$ kV,

$$
\mathbf{I}_1 = \frac{76\,210\angle 0^\circ}{1233.7\angle 28.38^\circ} = 61.77\angle{-28.38^\circ}\,\text{A},
\qquad
\mathbf{I}_2 = \frac{\mathbf{I}_1}{n} = 617.7\angle{-28.38^\circ}\,\text{A}
$$

$$
\mathbf{V}_c = \mathbf{Z}_c\mathbf{I}_2 = 7176\angle{-2.53^\circ}\,\text{V por fase} \;\Rightarrow\; 12.43\,\text{kV entre fases}
$$

La caída en el alimentador es del 5.8 %, y la corriente de 132 kV es diez veces menor que la de 13.2 kV: es la razón de ser de la transmisión en alta tensión.

*c) Balance.*
Con $\mathbf{S} = 3\mathbf{V}\mathbf{I}^*$ en cada elemento:

| Elemento | $P$ (MW) | $Q$ (Mvar) |
|:--|--:|--:|
| Entregada por la barra de 132 kV, $3\mathbf{V}_1\mathbf{I}_1^*$ | 12.427 | 6.713 |
| Carga, $3\lvert\mathbf{I}_2\rvert^2\mathbf{Z}_c$ | 11.969 | 5.797 |
| Alimentador, $3\lvert\mathbf{I}_2\rvert^2\mathbf{Z}_a$ | 0.458 | 0.916 |

Carga y alimentador suman lo que entrega la barra, y el transformador ideal no figura.
La carga absorbe 13.30 MVA y no 15: con impedancia constante, la potencia baja con el cuadrado de la tensión, $15\,(12.43/13.2)^2 = 13.30$ MVA.
Resolviendo del lado de 13.2 kV, con la fuente reflejada $n\mathbf{V}_1 = 7621$ V, $\mathbf{I}_2 = 7621/(\mathbf{Z}_a + \mathbf{Z}_c) = 617.7\angle{-28.38^\circ}$ A: el mismo resultado.

*Verificación.*
Un análisis `.ac` a 50 Hz en ngspice, por fase, con el transformador ideal de fuentes controladas, da $\mathbf{I}_1 = 54.35 - j29.36$ A, $|\mathbf{V}_c| = 7175.8$ V a $-2.53^\circ$ y una potencia trifásica entregada de $12.427 + j6.713$ MVA.

??? example "Código del ejemplo propio 13.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/propio_13_1.cir"
        ```

    === "Python"

        ```python title="propio_13_1.py"
        --8<-- "src/course/apuntes/cap13/propio_13_1.py"
        ```

    === "Octave"

        ```matlab title="propio_13_1.m"
        --8<-- "src/course/apuntes/cap13/propio_13_1.m"
        ```

### Más allá del libro: el transformador real y su impedancia de cortocircuito $u_k$

Un transformador de potencia se aparta del ideal en tres aspectos: la resistencia de los devanados, el flujo de dispersión (sección 13.3) y la corriente de magnetización.
Las dos primeras se agrupan en una **impedancia serie** $\mathbf{Z}_T = R_T + jX_T$, que es lo que queda del circuito T de la sección 13.4 cuando se desprecia la rama de magnetización; el modelo de red de un transformador es, entonces, esa impedancia en serie con un transformador ideal.

La placa no da $\mathbf{Z}_T$ en ohms, sino la **tensión de cortocircuito** $u_k$ (también llamada impedancia porcentual): con un devanado en cortocircuito, se aplica al otro la tensión que hace circular la corriente nominal, y $u_k$ es esa tensión como fracción de la nominal.
En ese ensayo la tensión es pequeña, el flujo también, y casi toda la tensión aplicada cae en $\mathbf{Z}_T$, así que

$$
\lvert\mathbf{Z}_T\rvert = u_k\,\frac{V_n^2}{S_n},
\qquad
R_T = \frac{P_{cc}}{S_n}\,\frac{V_n^2}{S_n},
\qquad
X_T = \sqrt{\lvert\mathbf{Z}_T\rvert^2 - R_T^2}
$$

donde $V_n$ es la tensión nominal **del lado al que se refiere la impedancia**, $S_n$ la potencia nominal y $P_{cc}$ las pérdidas medidas en el ensayo (las pérdidas en el cobre a corriente nominal).
La misma impedancia vale $u_kV_{n1}^2/S_n$ referida al primario y $u_kV_{n2}^2/S_n$ referida al secundario: el cociente es $(V_{n1}/V_{n2})^2$, la regla de la impedancia reflejada.

Como valores de referencia (órdenes de magnitud habituales en los catálogos de fabricantes, no valores tomados de una norma), $u_k$ ronda el 4 % al 6 % en transformadores de distribución de cientos de kVA, el 8 % al 14 % en transformadores de subestación de decenas de MVA y valores mayores en las unidades más grandes; la relación $X_T/R_T$ crece con el tamaño y en los transformadores de potencia suele superar 20.
El $u_k$ fija la caída de tensión con carga y, sobre todo, la corriente de cortocircuito: con la red de alta tensión supuesta infinita, un cortocircuito en bornes de baja deja pasar $I_n/u_k$, diez veces la nominal con $u_k = 10$ %.

### Más allá del libro: el sistema por unidad, consecuencia de la reflexión

El sistema **por unidad** expresa cada magnitud como fracción de un valor de **base**: $v = V/V_b$, $i = I/I_b$, $z = Z/Z_b$, $s = S/S_b$.
En una red se elige una sola potencia base $S_b$ (por ejemplo, 100 MVA) y una tensión base por cada nivel, con

$$
I_b = \frac{S_b}{\sqrt3\,V_b},
\qquad
Z_b = \frac{V_b^2}{S_b}
$$

(con $V_b$ entre fases y $S_b$ trifásica; en monofásico, $I_b = S_b/V_b$).
Lo esencial es elegir las tensiones base de los dos lados de cada transformador **en la misma proporción que sus tensiones nominales**: $V_{b2}/V_{b1} = n$.
Entonces $Z_{b2}/Z_{b1} = n^2$, y para cualquier impedancia del secundario,

$$
z_{\text{vista desde 1}} = \frac{\mathbf{Z}_2/n^2}{Z_{b1}} = \frac{\mathbf{Z}_2}{Z_{b2}} = z_2
$$

La impedancia reflejada en por unidad es el **mismo número** que la impedancia original en por unidad.
Lo mismo ocurre con tensiones ($n\mathbf{V}_1/V_{b2} = \mathbf{V}_1/V_{b1}$) y corrientes: en por unidad, el transformador ideal se convierte en uno de relación 1:1, es decir, en un cable, y desaparece del modelo.
Una red con muchos niveles de tensión queda como un solo circuito de impedancias, sin transformadores ideales; es la forma en que trabajan los programas de flujo de potencia y los modelos de optimización.

Tres consecuencias prácticas:

- El $u_k$ de placa **ya es** la impedancia del transformador en por unidad, en la base de su potencia nominal y sus tensiones nominales, del lado que se quiera; para otra base, $z_{\text{nueva}} = z_{\text{placa}}\,(S_{b,\text{nueva}}/S_n)\,(V_n/V_{b,\text{nueva}})^2$.
- Si la relación real de un transformador no coincide con el cociente de las tensiones base (por ejemplo, porque el cambiador de tomas está en otra posición), queda un transformador ideal **residual** de relación $t$ cercana a 1; los modelos de flujo de potencia lo representan así, y la posición de la toma puede ser una variable de decisión.
  Con el dato supuesto $t = 1.05$ en un transformador de 132/13.2 kV, en vacío el lado de 13.2 kV queda a 1.05 por unidad, 13.86 kV.
- Un transformador **desfasador** se modela igual, con una relación compleja $t\angle\alpha$: es el desfase de la sección 13.7 convertido en herramienta de control del flujo.

Con el ideal de relación compleja $t$ del lado 1 ($\mathbf{v}_1' = t\,\mathbf{v}_1$ en vacío) y la admitancia serie $y$ entre $\mathbf{v}_1'$ y la barra 2, la conservación de la potencia en el ideal da $\mathbf{i}_1 = t^*\,\mathbf{i}_1'$, y la rama queda descrita por

$$
\begin{bmatrix} \mathbf{i}_1 \\ \mathbf{i}_2 \end{bmatrix}
=
\begin{bmatrix} \lvert t\rvert^2 y & -t^*y \\ -t\,y & y \end{bmatrix}
\begin{bmatrix} \mathbf{v}_1 \\ \mathbf{v}_2 \end{bmatrix}
$$

Con $t$ real (sólo toma) la matriz es simétrica y la rama equivale a un circuito Π de admitancias.
Con $\alpha \ne 0$ los términos fuera de la diagonal difieren ($-t^*y \ne -t\,y$): la matriz de admitancias de la rama deja de ser simétrica, y la rama ya no puede representarse con elementos pasivos.

### Ejemplo propio 13.2: impedancia de cortocircuito y el alimentador en por unidad

Ejemplo original, con datos supuestos: el transformador del ejemplo propio 13.1 es de 40 MVA, 132/13.2 kV, con $u_k = 10$ % y $P_{cc} = 180$ kW.

- a) Calcular su impedancia serie en ohms, referida a cada lado, y en por unidad.
- b) Rehacer el ejemplo propio 13.1 con esa impedancia, en por unidad, y comparar.
- c) Calcular la corriente de un cortocircuito trifásico en bornes de 13.2 kV, con la barra de 132 kV supuesta infinita.

*Planteo.*
El transformador se modela como una impedancia serie, obtenida de $u_k$ y de $P_{cc}$, seguida de un transformador ideal; el resto del circuito, por fase, es el del ejemplo propio 13.1.
En por unidad se toman las bases del transformador: $S_b = 40$ MVA y tensiones base de 132 y 13.2 kV, en la misma proporción que las nominales.

*a) Impedancia serie.*
En por unidad, en la base del transformador, $r = 180/40\,000 = 0.0045$ y $x = \sqrt{0.10^2 - 0.0045^2} = 0.0999$ ($X/R = 22$).
Las impedancias base son $Z_{b,\text{AT}} = 132^2/40 = 435.6\,\Omega$ y $Z_{b,\text{BT}} = 13.2^2/40 = 4.356\,\Omega$, de modo que

$$
\mathbf{Z}_T = (0.0045 + j0.0999)(435.6) = 1.960 + j43.52\,\Omega \;\text{(referida a 132 kV)}
$$

$$
\mathbf{Z}_T = (0.0045 + j0.0999)(4.356) = 0.0196 + j0.4352\,\Omega \;\text{(referida a 13.2 kV)}
$$

El cociente es 100, el $n^2$ de la reflexión.
En el ensayo de cortocircuito desde el lado de 132 kV, se necesitarían 13.2 kV entre fases para que circulen los 174.95 A nominales de ese lado.

*b) El circuito en por unidad.*
Con $S_b = 40$ MVA y tensiones base de 132 y 13.2 kV, el transformador ideal desaparece y queda un solo lazo por fase: la barra ($v = 1\angle 0^\circ$), el transformador, el alimentador y la carga en serie.

![Esquema propio, en por unidad: un solo lazo con la fuente v = 1∠0°, con el + arriba, en la barra de 132 kV; la corriente i recorre en serie la impedancia del transformador, zT = 0.0045 + j0.0999, el nodo de los bornes de 13.2 kV, el alimentador, za = 0.0918 + j0.1837, y la carga, zc = 2.400 + j1.162, con la tensión vc, + arriba. No queda ningún transformador ideal.](img/cap13/esquema-alimentador-por-unidad.png)

Los valores son

$$
z_T = 0.0045 + j0.0999,
\qquad
z_a = \frac{0.4 + j0.8}{4.356} = 0.0918 + j0.1837,
\qquad
z_c = \frac{10.454 + j5.063}{4.356} = 2.400 + j1.162
$$

$$
i = \frac{1}{z_T + z_a + z_c} = \frac{1}{2.496 + j1.446} = 0.3466\angle{-30.08^\circ},
\qquad
v_c = z_c\,i = 0.9244\angle{-4.24^\circ}
$$

De vuelta a unidades físicas, con $I_{b,\text{BT}} = 40/(\sqrt3 \cdot 13.2) = 1749.5$ A e $I_{b,\text{AT}} = 174.95$ A: la corriente del alimentador es 606.5 A, la de 132 kV es 60.65 A, y la carga queda a $0.9244 \times 13.2 = 12.20$ kV.
La tensión en bornes de 13.2 kV del transformador es $v = (z_a + z_c)\,i = 0.9817\angle{-1.70^\circ}$, o 12.96 kV.

| | Transformador ideal (ejemplo propio 13.1) | Con $u_k = 10$ % |
|:--|--:|--:|
| Tensión en la carga | 12.43 kV | 12.20 kV |
| Corriente del alimentador | 617.7 A | 606.5 A |
| Potencia desde 132 kV | $12.43 + j6.71$ MVA | $12.00 + j6.95$ MVA |
| Pérdidas del transformador | — | $0.022 + j0.480$ MVA |

El transformador agrega casi dos puntos de caída de tensión y consume 0.48 Mvar en su reactancia de dispersión, contra sólo 22 kW de pérdidas activas: en una red, los transformadores son consumidores importantes de potencia reactiva.

*c) Cortocircuito.*
Con la barra de 132 kV de impedancia nula, sólo $z_T$ limita la corriente: $i_{cc} = 1/0.10 = 10$ por unidad, es decir, $10 \times 1749.5 = 17.5$ kA en 13.2 kV (una potencia de cortocircuito de 400 MVA).

*Verificación.*
El mismo cálculo en ohms referidos a 132 kV ($\mathbf{Z}_T + 100\,\mathbf{Z}_a + 100\,\mathbf{Z}_c$) da 60.65 A en 132 kV y 12.20 kV en la carga.
En ngspice, con $\mathbf{Z}_T$ en el lado de 132 kV ($1.960\,\Omega$ en serie con 138.5 mH) antes del transformador ideal, la tensión de la carga es 7044.6 V por fase (12.20 kV entre fases), la de bornes de 13.2 kV es 7481.8 V (12.96 kV) y la potencia trifásica entregada es $11.998 + j6.950$ MVA.

??? example "Código del ejemplo propio 13.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/propio_13_2.cir"
        ```

    === "Python"

        ```python title="propio_13_2.py"
        --8<-- "src/course/apuntes/cap13/propio_13_2.py"
        ```

    === "Octave"

        ```matlab title="propio_13_2.m"
        --8<-- "src/course/apuntes/cap13/propio_13_2.m"
        ```

*Libro: sección 13.5, ecuaciones (13.49)–(13.62), figuras 13.30–13.40, ejemplos 13.7–13.9, pp. 573–580.*

## 13.6 Autotransformadores ideales

### Un solo devanado con una toma

Un **autotransformador** tiene un único devanado continuo con una conexión intermedia, la **toma**, que separa el lado de mayor tensión del de menor tensión; primario y secundario comparten las vueltas de la parte común.
Si la toma es deslizante (el autotransformador variable de laboratorio de la figura 13.41 del libro), la tensión de salida se puede ajustar de manera continua.
Puede trabajar como reductor o como elevador (figura 13.42).

![Figura 13.42: a) autotransformador reductor: la fuente V alimenta el devanado completo, de N1 + N2 vueltas, con la corriente I1; la toma separa la parte superior, de N1 vueltas, de la inferior, de N2 vueltas, y la carga ZL se conecta entre la toma y la línea inferior, con la tensión V2 y la corriente I2. b) autotransformador elevador: la fuente, con la corriente I1, se conecta entre la toma y la línea inferior, sobre la parte de N1 vueltas, y la carga ZL toma la tensión V2 del devanado completo, de N1 + N2 vueltas, con la corriente I2. Los puntos están en el extremo superior de cada parte.](img/cap13/fig-13-42.png)

En el autotransformador ideal valen las mismas hipótesis que en el transformador ideal: misma tensión por vuelta en todo el devanado, sin pérdidas.
En el **reductor** de la figura 13.42a, la tensión de entrada está sobre $N_1 + N_2$ vueltas y la de salida sobre $N_2$:

$$
\frac{\mathbf{V}_1}{\mathbf{V}_2} = \frac{N_1 + N_2}{N_2} = 1 + \frac{N_1}{N_2}
\tag{13.63}
$$

Como no hay pérdidas, $\mathbf{S}_1 = \mathbf{V}_1\mathbf{I}_1^* = \mathbf{V}_2\mathbf{I}_2^* = \mathbf{S}_2$ (ecuación 13.64), y las corrientes van en la proporción inversa de las tensiones:

$$
\frac{\mathbf{I}_1}{\mathbf{I}_2} = \frac{\mathbf{V}_2}{\mathbf{V}_1} = \frac{N_2}{N_1 + N_2}
\tag{13.65, 13.66}
$$

En el **elevador** de la figura 13.42b los papeles se invierten: la entrada está sobre $N_1$ vueltas y la salida sobre $N_1 + N_2$,

$$
\frac{\mathbf{V}_1}{\mathbf{V}_2} = \frac{N_1}{N_1 + N_2},
\qquad
\frac{\mathbf{I}_1}{\mathbf{I}_2} = \frac{N_1 + N_2}{N_1} = 1 + \frac{N_2}{N_1}
\tag{13.67, 13.68}
$$

!!! warning "Errata del libro"
    Ecuación (13.68), p. 582, dice $\mathbf{I}_1/\mathbf{I}_2 = (N_1 + N_2)/N_1 = 1 + N_1/N_2$; debe decir $1 + N_2/N_1$, porque $(N_1 + N_2)/N_1 = 1 + N_2/N_1$; el ejemplo 13.11 del libro usa el valor correcto, $200/80 = 2.5 = 1 + 120/80$.

Las dos relaciones de tensión son una sola idea: todas las vueltas del devanado abrazan el mismo flujo, la tensión por vuelta es la misma en las dos partes, y cada par de terminales tiene tantas veces esa tensión como vueltas hay entre ellos.
En el elevador, por ejemplo, $\mathbf{V}_1/N_1 = \mathbf{V}_2/(N_1 + N_2)$.

Las relaciones de corriente, que el libro obtiene de la conservación de la potencia, se deducen también del equilibrio de amperes-vuelta, como en el transformador ideal.
En el reductor, la parte superior lleva $\mathbf{I}_1$ y, por la LCK en la toma, la parte inferior lleva $\mathbf{I}_2 - \mathbf{I}_1$ en el sentido contrario respecto de los puntos; el núcleo ideal exige

$$
N_1\mathbf{I}_1 = N_2(\mathbf{I}_2 - \mathbf{I}_1)
\quad\Rightarrow\quad
(N_1 + N_2)\,\mathbf{I}_1 = N_2\,\mathbf{I}_2
$$

que es (13.66).
El mismo equilibrio en el elevador, con $\mathbf{I}_2$ en la parte superior e $\mathbf{I}_1 - \mathbf{I}_2$ en la inferior, da $N_2\mathbf{I}_2 = N_1(\mathbf{I}_1 - \mathbf{I}_2)$, es decir, (13.68).
El ejemplo 13.11 comprueba ese equilibrio con números.

### Por qué es más pequeño: la potencia que no pasa por inducción

Primario y secundario están unidos **eléctricamente** además de magnéticamente.
Parte de la potencia pasa de la entrada a la salida por conducción, a través de la toma, y sólo el resto tiene que ser transformada por el núcleo.
En el reductor, la parte superior del devanado (la **serie**, de $N_1$ vueltas) lleva la corriente de entrada $I_1$ con la tensión $V_1 - V_2$, y la parte inferior (la **común**, de $N_2$ vueltas) lleva la diferencia $I_2 - I_1$ con la tensión $V_2$.
La potencia que manejan los devanados es, en cada parte,

$$
S_{\text{serie}} = (V_1 - V_2)\,I_1,
\qquad
S_{\text{común}} = V_2\,(I_2 - I_1)
$$

y con $V_1I_1 = V_2I_2 = S$ las dos valen lo mismo:

$$
S_{\text{devanado}} = S\left(1 - \frac{V_2}{V_1}\right)
$$

Un transformador de dos devanados que transfiere $S$ tiene que manejar $S$ en cada devanado; el autotransformador, sólo la fracción $1 - V_L/V_H$ (tensión menor sobre tensión mayor).
El tamaño del núcleo y del cobre depende, en primera aproximación, de la potencia de los devanados, así que el ahorro es grande cuando las dos tensiones son parecidas y casi nulo cuando son muy distintas.

La desventaja es la falta de **aislamiento eléctrico**: el lado de menor tensión queda unido al de mayor, y una falla o una sobretensión de un lado llega directamente al otro.
Por eso se usa un autotransformador sólo donde no es necesario aislar los dos circuitos.

### Ejemplo 13.10 del libro: dos devanados conectados como autotransformador

Se comparan las potencias nominales de un transformador de dos devanados de 240/12 V y del autotransformador que se forma al conectar en serie esos mismos devanados (figura 13.43, p. 582).

![Figura 13.43: a) transformador de dos devanados, con 240 V y 0.2 A en el primario, Vp con el + arriba, y 12 V en el secundario, Vs con el + arriba; la corriente del secundario está rotulada 4.2 A (es de 4 A, ver la errata). b) Los mismos devanados en serie como autotransformador: entran 4.2 A por la toma a 240 V; 0.2 A bajan por el devanado de 240 V y 4 A suben por el de 12 V hacia la salida de 252 V.](img/cap13/fig-13-43.png)

*Planteo.*
La comparación se hace con cada devanado en su régimen nominal en las dos conexiones: 240 V y 0.2 A el de más vueltas, 12 V y 4 A el otro.
El número de vueltas y la sección del conductor de cada devanado están dimensionados para esos valores, y no cambian al reconectarlos.
En el autotransformador, el devanado de 12 V queda en serie sobre el de 240 V: la fuente se conecta a la unión de los dos (la toma), a 240 V, y la carga al extremo libre, a $240 + 12 = 252$ V.

*Ecuaciones.*
Con dos devanados, $S = V_pI_p = V_sI_s$.
Como autotransformador, los 4 A de la carga pasan por el devanado de 12 V y los 0.2 A del devanado de 240 V bajan desde la toma, de modo que la LCK en la toma da la corriente de la fuente, $4 + 0.2 = 4.2$ A; la potencia es $S = V_1I_1 = V_2I_2$ con esas magnitudes de entrada y de salida.

*Solución.*

$$
S_{\text{dos devanados}} = 240(0.2) = 12(4) = 48\,\text{VA}
$$

$$
S_{\text{autotransformador}} = 240(4.2) = 252(4) = 1\,008\,\text{VA}
$$

El mismo cobre y el mismo núcleo transfieren 21 veces más potencia.

*Verificación.*
Es la fórmula de los devanados aplicada en sentido inverso: $1\,008\,(1 - 240/252) = 48$ VA, y el cociente es $V_H/(V_H - V_L) = 252/12 = 21$.
La potencia de salida se separa en dos partes: $240 \times 4 = 960$ VA llegan por conducción, porque los 4 A de la carga vienen directamente de la fuente de 240 V, y $12 \times 4 = 48$ VA los agrega el devanado de 12 V por inducción, a expensas de los $240 \times 0.2 = 48$ VA que toma el de 240 V.
La suma es $960 + 48 = 1\,008$ VA.
El costo es que la carga queda unida eléctricamente a la fuente, y que las dos tensiones difieren sólo en un 5 %.

??? example "Código del ejemplo 13.10"

    === "Python"

        ```python title="ejemplo_13_10.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_10.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_10.m"
        ```

!!! warning "Errata del libro"
    Figura 13.43a, p. 582, dice que la corriente del secundario del transformador de dos devanados es de 4.2 A; debe decir 4 A, porque ese devanado es de 12 V y 48 VA ($48/12 = 4$ A) y la solución escribe $S_2 = 4(12) = 48$ VA.

#### Problema de práctica 13.10: un transformador de 60 VA conectado como autotransformador

Los devanados de un transformador de 60 VA y 120 V/10 V se conectan como en la figura 13.43b; se pide la potencia nominal del autotransformador que resulta (p. 583).
Respuesta del libro: 780 VA.
Es un cálculo con los datos de placa, sin circuito.

*Planteo.*
Como en el ejemplo 13.10, cada devanado conserva su régimen nominal: el de 120 V lleva $60/120 = 0.5$ A y el de 10 V, $60/10 = 6$ A.
En la conexión de la figura 13.43b, el devanado de 10 V queda en serie sobre el de 120 V: la fuente se conecta a la toma, a 120 V, y la carga al extremo libre, a $120 + 10 = 130$ V, con los 6 A del devanado de 10 V.

*Ecuaciones.*
La LCK en la toma da la corriente de la fuente, y la potencia es la de la salida o la de la entrada:

$$
I_1 = 6 + 0.5,
\qquad
S = V_2I_2 = V_1I_1
$$

*Solución.*

$$
I_1 = 6.5\,\text{A},
\qquad
S = 130 \times 6 = 120 \times 6.5 = 780\,\text{VA}
$$

El mismo cobre y el mismo núcleo transfieren 13 veces la potencia del transformador de dos devanados.

*Verificación.*
La fórmula de los devanados del autotransformador da la potencia del transformador original: $780\,(1 - 120/130) = 60$ VA.
De los 780 VA de salida, $120 \times 6 = 720$ VA pasan por conducción y $10 \times 6 = 60$ VA los agrega el devanado de 10 V, a expensas de los $120 \times 0.5 = 60$ VA que toma el de 120 V.

??? example "Código del problema de práctica 13.10"

    === "Python"

        ```python title="problema_de_practica_13_10.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_10.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_10.m"
        ```

### Ejemplo 13.11 del libro: corrientes de un autotransformador elevador

Se piden las corrientes $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_o$ del autotransformador de la figura 13.44, con una carga $\mathbf{Z}_L = 8 + j6\,\Omega$, y la potencia compleja que recibe la carga (p. 583).

![Figura 13.44: autotransformador elevador. La fuente de 120∠30° V rms, con el + arriba, se conecta entre la toma y la línea inferior, con la corriente I1 entrando por la toma y la tensión V1; la corriente Io sube por la parte inferior del devanado. El devanado completo alimenta la carga ZL, con la tensión V2, + arriba, y la corriente I2 saliendo por el extremo superior. Los puntos están en el extremo superior y en la toma; los rótulos dicen 80 vueltas arriba y 120 vueltas abajo (deben ir al revés, ver la errata).](img/cap13/fig-13-44.png)

*Planteo.*
Es un elevador como el de la figura 13.42b: la fuente de $120\angle 30^\circ$ V eficaces se conecta entre la toma y la línea común, sobre $N_1 = 80$ vueltas, y la carga toma la tensión del devanado completo, de $N_1 + N_2 = 80 + 120 = 200$ vueltas.
$\mathbf{I}_1$ es la corriente que la fuente entrega a la toma, $\mathbf{I}_2$ la que sale por el extremo superior hacia la carga, e $\mathbf{I}_o$ la que sube por la parte común hacia la toma.

*Ecuaciones.*
La tensión de salida se obtiene de (13.67), la corriente de la carga de la ley de Ohm, la de la fuente de (13.68) y la de la parte común de la LCK en la toma:

$$
\mathbf{V}_2 = \frac{N_1 + N_2}{N_1}\,\mathbf{V}_1,
\qquad
\mathbf{I}_2 = \frac{\mathbf{V}_2}{\mathbf{Z}_L},
\qquad
\mathbf{I}_1 = \frac{N_1 + N_2}{N_1}\,\mathbf{I}_2,
\qquad
\mathbf{I}_1 + \mathbf{I}_o = \mathbf{I}_2
$$

*Solución.*
Con $(N_1 + N_2)/N_1 = 200/80 = 2.5$ y $\mathbf{Z}_L = 10\angle 36.87^\circ\,\Omega$,

$$
\mathbf{V}_2 = 2.5\,(120\angle 30^\circ) = 300\angle 30^\circ\,\text{V},
\qquad
\mathbf{I}_2 = \frac{300\angle 30^\circ}{10\angle 36.87^\circ} = 30\angle{-6.87^\circ}\,\text{A}
$$

$$
\mathbf{I}_1 = 2.5\,\mathbf{I}_2 = 75\angle{-6.87^\circ}\,\text{A},
\qquad
\mathbf{I}_o = \mathbf{I}_2 - \mathbf{I}_1 = -45\angle{-6.87^\circ} = 45\angle 173.13^\circ\,\text{A}
$$

Las tres corrientes están sobre la misma recta del plano complejo, y la resta es la de sus módulos; el signo menos indica que por la parte común circulan 45 A hacia abajo, en contra de la flecha de $\mathbf{I}_o$.
La potencia compleja de la carga es

$$
\mathbf{S}_2 = \lvert\mathbf{I}_2\rvert^2\,\mathbf{Z}_L = (30)^2(8 + j6) = 7.2 + j5.4\,\text{kVA} = 9\angle 36.87^\circ\,\text{kVA}
$$

*Verificación.*
La fuente entrega $\mathbf{V}_1\mathbf{I}_1^* = (120\angle 30^\circ)(75\angle 6.87^\circ) = 9\,000\angle 36.87^\circ$ VA, lo mismo que recibe la carga.
Los amperes-vuelta se compensan: la parte superior, de 120 vueltas, lleva 30 A hacia arriba, y la común, de 80 vueltas, 45 A hacia abajo, $120 \times 30 = 80 \times 45 = 3\,600$.
Cada parte del devanado maneja $(300 - 120) \times 30 = 120 \times 45 = 5\,400$ VA, que es $9\,000\,(1 - 120/300)$; los $120 \times 30 = 3\,600$ VA restantes pasan de la fuente a la carga por conducción.

??? example "Código del ejemplo 13.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_11.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_11.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_11.m"
        ```

!!! warning "Errata del libro"
    Figura 13.44, p. 583, rotula con «80 vueltas» la parte del devanado que está sobre la toma y con «120 vueltas» la de abajo, donde se conecta la fuente; debe decir 120 vueltas arriba y 80 abajo, porque la solución del ejemplo 13.11 toma $N_1 = 80$ como la parte de la fuente, igual que la figura 13.42b.

Con los rótulos tal como están impresos, los resultados serían $\mathbf{V}_2 = 200\angle 30^\circ$ V, $\mathbf{I}_2 = 20\angle{-6.87^\circ}$ A, $\mathbf{I}_1 = 33.3\angle{-6.87^\circ}$ A, $\mathbf{I}_o = 13.3\angle 173.13^\circ$ A y 4 kVA en la carga.

#### Problema de práctica 13.11: un autotransformador reductor de 1 250/800 V

Se piden las corrientes $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_o$ del autotransformador de la figura 13.45, con $V_1 = 1\,250$ V, $V_2 = 800$ V y una carga de 16 kVA (p. 584).
Respuesta del libro: $I_1 = 12.8$ A, $I_2 = 20$ A, $I_o = 7.2$ A.

![Figura 13.45: autotransformador reductor. La tensión V1, con el + arriba, se aplica al devanado completo, por cuyo extremo superior entra la corriente I1. Los puntos están en el extremo superior y en la toma. De la toma sale la corriente I2 hacia una carga de 16 kVA, con la tensión V2, + arriba; la corriente Io sube por la parte inferior del devanado hacia la toma.](img/cap13/fig-13-45.png)

*Planteo.*
Es un reductor como el de la figura 13.42a: la entrada está sobre el devanado completo y la salida entre la toma y la línea común.
La parte serie, entre el extremo superior y la toma, tiene $1\,250 - 800 = 450$ V; la común, 800 V.
En el autotransformador ideal las corrientes de entrada y de salida están en fase (su cociente es real), así que sólo cuentan los módulos y el factor de potencia de la carga no interviene.

*Ecuaciones.*
Sin pérdidas, la potencia aparente es la misma a la entrada y a la salida (13.64), y la LCK en la toma da la corriente de la parte común:

$$
S = V_1I_1 = V_2I_2,
\qquad
I_1 + I_o = I_2
$$

*Solución.*

$$
I_1 = \frac{16\,000}{1\,250} = 12.8\,\text{A},
\qquad
I_2 = \frac{16\,000}{800} = 20\,\text{A},
\qquad
I_o = 20 - 12.8 = 7.2\,\text{A}
$$

*Verificación.*
Las vueltas de cada parte son proporcionales a su tensión, y los amperes-vuelta se compensan: $450 \times 12.8 = 800 \times 7.2 = 5\,760$ (en volts por ampere, una magnitud proporcional a los amperes-vuelta).
Cada parte del devanado maneja $450 \times 12.8 = 800 \times 7.2 = 5\,760$ VA, que es $16\,000\,(1 - 800/1\,250)$.
Un análisis `.ac` en ngspice, con un ideal de relación $800/450$ entre la parte serie y la común y la carga tomada como un resistor de $800^2/16\,000 = 40\,\Omega$, da 12.8 A, 20 A y 7.2 A.

??? example "Código del problema de práctica 13.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_11.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_11.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_11.m"
        ```

### Ejemplo propio 13.3: un autotransformador entre 132 y 66 kV

Ejemplo original, con datos supuestos.
Una red de 132 kV se vincula con una de 66 kV mediante un banco trifásico de autotransformadores en estrella con neutro a tierra, de 150 MVA de potencia pasante; se lo supone ideal.

- a) Calcular las corrientes de línea de cada lado y las de los devanados serie y común.
- b) Calcular la potencia de los devanados y compararla con la de un transformador de dos devanados de 132/66 kV y 150 MVA.
- c) Discutir por qué no se usa un autotransformador entre 132 y 13.2 kV.

*Planteo.*
Por fase, el banco es un solo devanado con una toma: la parte serie va de la línea de 132 kV a la toma, que es la línea de 66 kV, y la parte común va de la toma al neutro.
El autotransformador ideal conserva la potencia y tiene la misma tensión por vuelta en todo el devanado (sección 13.6).

![Esquema propio de una fase del banco: un solo devanado con núcleo, con el terminal H arriba, la toma X al medio y el extremo inferior en el neutro a tierra. La corriente IH = 656.1 A llega desde la red de 132 kV al terminal H; la corriente IL = 1312.2 A sale por la toma X hacia la red de 66 kV, y la diferencia, IL − IH = 656.1 A, sube por el devanado común desde el neutro. El devanado serie, entre H y X, y el común, entre X y el neutro, tienen 38.11 kV cada uno, con el + arriba y el punto en su extremo superior.](img/cap13/esquema-autotransformador-132-66kv.png)

*a) Corrientes.*
A plena carga,

$$
I_H = \frac{150\,\text{MVA}}{\sqrt3 \cdot 132\,\text{kV}} = 656.1\,\text{A},
\qquad
I_L = \frac{150\,\text{MVA}}{\sqrt3 \cdot 66\,\text{kV}} = 1312.2\,\text{A}
$$

El devanado serie lleva la corriente de línea de 132 kV, 656.1 A; el común lleva la diferencia, $1312.2 - 656.1 = 656.1$ A (en el autotransformador ideal $\mathbf{I}_H/\mathbf{I}_L = V_L/V_H$ es un número real, así que las dos corrientes están en fase con cualquier carga y la diferencia de fasores es la de módulos).
Por fase, el devanado serie tiene $(132 - 66)/\sqrt3 = 38.11$ kV y el común $66/\sqrt3 = 38.11$ kV: con una relación 2:1 los dos devanados son iguales.

*b) Potencia de los devanados.*
Cada devanado maneja $3 \times 38.11\,\text{kV} \times 656.1\,\text{A} = 75$ MVA, que es $150\,(1 - 66/132)$.
Un transformador de dos devanados de 132/66 kV necesitaría dos devanados de 150 MVA; el autotransformador transfiere los mismos 150 MVA con devanados de 75 MVA, la mitad del material activo en primera aproximación.
De los 150 MVA que pasan, la mitad va por conducción a través de la toma y la otra mitad por inducción.

*c) Por qué no entre 132 y 13.2 kV.*
Con la fórmula, la fracción por inducción es $1 - 13.2/132 = 0.9$: el ahorro sería del 10 %, y a cambio el lado de 13.2 kV quedaría unido eléctricamente a la red de 132 kV, con su nivel de aislamiento y sus sobretensiones.
Entre niveles de tensión parecidos, en cambio, el autotransformador es la solución habitual: la gráfica muestra la fracción de potencia que pasa por los devanados para algunos pares de tensiones nominales.

![Gráfica propia: fracción de la potencia pasante que manejan los devanados de un autotransformador, 1 − VL/VH, en función de la relación VH/VL entre 1 y 11. La curva sube desde 0 y se aplana hacia 1. Puntos marcados: 220/132 kV, 0.40; 132/66 kV, 0.50; 500/220 kV, 0.56; 132/33 kV, 0.75; 132/13.2 kV, 0.90.](img/cap13/grafica-ahorro-autotransformador.png)

Los niveles de 500, 220, 132 y 66 kV son tensiones nominales de transmisión habituales en redes de 50 Hz (por ejemplo, la argentina), y se citan como valores de referencia.

!!! note "Más allá del libro: la impedancia de un autotransformador es menor"
    La impedancia de cortocircuito de un autotransformador también es menor que la de un transformador de dos devanados de la misma potencia pasante.
    Con los terminales de baja tensión en cortocircuito, el devanado común queda cortocircuitado y la tensión de ensayo se aplica sólo al devanado serie: es el ensayo de un transformador de dos devanados de potencia $S_w = S(1 - 1/a)$, con $a = V_H/V_L$, visto desde su devanado de $V_H - V_L$.
    Si ese par de devanados tiene impedancia $z_w$ en su propia base, la del autotransformador en la base de su potencia pasante y de $V_H$ es
    $$
    z = z_w\,\frac{(V_H - V_L)^2/S_w}{V_H^2/S} = z_w\left(1 - \frac{1}{a}\right)
    $$
    Para 132/66 kV, la mitad.
    La caída de tensión es menor, pero la corriente de cortocircuito que deja pasar es mayor, un dato que importa al decidir la topología de una red.

*Verificación.*
Un análisis `.ac` en ngspice, por fase, con un transformador ideal de relación 1:1 conectado como autotransformador (devanado serie entre 132 y 66 kV, común entre 66 kV y tierra) y una carga de $66^2/150 = 29.04\,\Omega$ por fase, da 656.08 A en la línea de 132 kV, 1312.16 A en la carga, 656.08 A en el devanado común, 38.105 kV en la toma y 150.0 MW entregados.

??? example "Código del ejemplo propio 13.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/propio_13_3.cir"
        ```

    === "Python"

        ```python title="propio_13_3.py"
        --8<-- "src/course/apuntes/cap13/propio_13_3.py"
        ```

    === "Octave"

        ```matlab title="propio_13_3.m"
        --8<-- "src/course/apuntes/cap13/propio_13_3.m"
        ```

*Libro: sección 13.6, ecuaciones (13.63)–(13.68), figuras 13.41–13.45, ejemplos 13.10 y 13.11, pp. 581–584.*

## 13.7 Transformadores trifásicos

### Bancos y unidades trifásicas

Para transformar un sistema trifásico hay dos caminos: un **banco** de tres transformadores monofásicos, uno por fase, o un **transformador trifásico** con los tres pares de devanados sobre un mismo núcleo.
Para la misma potencia, la unidad trifásica es más pequeña y de menor costo; el banco tiene la ventaja de que una unidad de reserva reemplaza a cualquiera de las tres.
En un banco, las tres unidades deben tener la misma relación de vueltas $n$, o el sistema transformado queda desbalanceado.

Primario y secundario pueden conectarse cada uno en estrella o en delta, lo que da cuatro conexiones: Y-Y, Δ-Δ, Y-Δ y Δ-Y.
En todas, con transformadores ideales, la potencia se conserva y se calcula con las magnitudes de línea de cualquiera de los dos lados, como en el capítulo 12:

$$
S_T = \sqrt3\,V_LI_L,
\qquad
P_T = S_T\cos\theta,
\qquad
Q_T = S_T\operatorname{sen}\theta,
\qquad
V_{Ls}I_{Ls} = V_{Lp}I_{Lp}
\tag{13.69}
$$

### Las cuatro conexiones

$n$ es siempre la relación de vueltas de **cada** transformador monofásico (o de cada par de devanados): relaciona la tensión de un devanado del primario con la del devanado correspondiente del secundario.
Lo que cambia entre conexiones es qué tensión tiene cada devanado: en una estrella, la tensión de fase, $V_L/\sqrt3$; en una delta, la tensión de línea.

| Conexión | $V_{Ls}$ | $I_{Ls}$ | Libro |
|:--|:--|:--|:--|
| Y-Y | $nV_{Lp}$ | $I_{Lp}/n$ | (13.70) |
| Δ-Δ | $nV_{Lp}$ | $I_{Lp}/n$ | (13.70) |
| Y-Δ | $nV_{Lp}/\sqrt3$ | $\sqrt3\,I_{Lp}/n$ | (13.71) |
| Δ-Y | $\sqrt3\,nV_{Lp}$ | $I_{Lp}/(\sqrt3\,n)$ | (13.72) |

En la conexión Y-Δ, por ejemplo, cada devanado primario recibe $V_{Lp}/\sqrt3$, cada secundario entrega $n$ veces eso, y como el secundario está en delta, esa es directamente su tensión de línea (figura 13.48).

Las cuatro filas se obtienen con el mismo razonamiento en tres pasos: de la tensión de línea del primario a la de un devanado primario, de ésta a la del devanado secundario (se multiplica por $n$), y de ahí a la tensión de línea del secundario.

| Conexión | Devanado primario | Devanado secundario | $V_{Ls}$ |
|:--|:--|:--|:--|
| Y-Y | $V_{Lp}/\sqrt3$ | $nV_{Lp}/\sqrt3$ | $\sqrt3 \cdot nV_{Lp}/\sqrt3 = nV_{Lp}$ |
| Δ-Δ | $V_{Lp}$ | $nV_{Lp}$ | $nV_{Lp}$ |
| Y-Δ | $V_{Lp}/\sqrt3$ | $nV_{Lp}/\sqrt3$ | $nV_{Lp}/\sqrt3$ |
| Δ-Y | $V_{Lp}$ | $nV_{Lp}$ | $\sqrt3\,nV_{Lp}$ |

Las corrientes siguen el camino inverso, con $1/n$ en lugar de $n$: en una estrella la corriente del devanado es la de línea, y en una delta es la de línea dividida por $\sqrt3$.
En la Y-Δ, el devanado primario lleva $I_{Lp}$, el secundario $I_{Lp}/n$, y la línea del secundario, conectada a un vértice de la delta, $\sqrt3\,I_{Lp}/n$.
En todos los casos el producto $V_{Ls}I_{Ls}$ es igual a $V_{Lp}I_{Lp}$, como exige (13.69).
Una consecuencia práctica: en las conexiones mixtas, la relación entre las tensiones de línea no es $n$, sino $n/\sqrt3$ o $\sqrt3\,n$.

![Figura 13.48: conexión Y-Δ de un transformador trifásico 1:n. A la izquierda, tres devanados primarios en estrella, con la tensión de línea VLp y la corriente de línea ILp; a la derecha, tres devanados secundarios en delta, con la tensión de línea VLs = nVLp/√3 y la corriente de línea ILs = √3 ILp/n. Cada devanado lleva su punto.](img/cap13/fig-13-48.png)

La conexión Δ-Δ tiene una propiedad que las otras no tienen: si se retira una de las tres unidades, las dos restantes forman una **delta abierta** que sigue entregando tensiones trifásicas, con una capacidad reducida.

### Ejemplo 13.12 del libro: un banco Y-Δ para una carga de 42 kVA

Un banco de tres transformadores ideales alimenta una carga balanceada de 42 kVA con 240 V de línea (figura 13.50); se piden el tipo de conexión, la tensión y la corriente de línea del primario y la potencia nominal de cada unidad (pp. 585–586).

![Figura 13.50: banco de tres transformadores monofásicos 1:5. Los primarios, a la izquierda, reciben las fases a, b y c y tienen el otro extremo unido en un neutro conectado a tierra; los secundarios, a la derecha, están conectados en delta y alimentan las líneas A, B y C de una carga trifásica de 42 kVA, con 240 V entre las líneas A y B.](img/cap13/fig-13-50.png)

*Planteo.*
La conexión se lee en la figura: los tres primarios tienen un extremo en una fase y el otro en un punto común, el neutro, de modo que forman una estrella; los tres secundarios están unidos extremo con extremo en un anillo cerrado, de cuyos vértices salen las líneas, y forman una delta.
El banco es Y-Δ, con $n = 5$ en cada unidad.
Los datos están del lado secundario: $S_T = 42$ kVA y $V_{Ls} = 240$ V.

*Ecuaciones.*
La corriente de línea del secundario se obtiene de (13.69), y las magnitudes del primario, de (13.71) despejada:

$$
I_{Ls} = \frac{S_T}{\sqrt3\,V_{Ls}},
\qquad
I_{Lp} = \frac{n}{\sqrt3}\,I_{Ls},
\qquad
V_{Lp} = \frac{\sqrt3}{n}\,V_{Ls}
$$

*Solución.*

$$
I_{Ls} = \frac{42\,000}{\sqrt3\,(240)} = 101.0\,\text{A},
\qquad
I_{Lp} = \frac{5 \times 101.0}{\sqrt3} = 291.7\,\text{A},
\qquad
V_{Lp} = \frac{\sqrt3 \times 240}{5} = 83.14\,\text{V}
$$

(el libro redondea a 101 A y 292 A).
Con la carga balanceada, cada unidad lleva un tercio de la potencia, $42/3 = 14$ kVA.
Aunque cada transformador eleva la tensión cinco veces, la tensión de línea sólo sube $240/83.14 = 2.89$ veces, que es $n/\sqrt3$.

*Verificación.*
Devanado por devanado: cada primario tiene la tensión de fase, $83.14/\sqrt3 = 48.0$ V, y la corriente de línea, 291.7 A, es decir, $48.0 \times 291.7 = 14.0$ kVA.
Cada secundario tiene $5 \times 48.0 = 240$ V, la tensión de línea de la delta, y $291.7/5 = 58.33$ A, que es $101.0/\sqrt3$, la corriente de fase de la delta: $240 \times 58.33 = 14.0$ kVA.
Del lado primario, $\sqrt3\,(83.14)(291.7) = 42.0$ kVA, la potencia de la carga.

??? example "Código del ejemplo 13.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_12.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_12.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_12.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 13.12, p. 586, dice que en el «lado primario» la conexión es en delta, con corriente de fase $I_{Lp}/\sqrt3 = 58.39$ Δ (la «Δ» está en lugar de la unidad «A») y $S = 240 \times 58.34 = 14$ kVA; debe decir lado secundario, con corriente de fase $I_{Ls}/\sqrt3 = 101.0/\sqrt3 = 58.3$ A y $S = 240 \times 58.3 = 14.0$ kVA, porque la delta de 240 V es el secundario (el propio libro lo dice en el inciso a) e $I_{Lp}/\sqrt3 = 168.4$ A.

#### Problema de práctica 13.12: un banco Δ-Δ de 625/12.5 kV para una planta de 40 MW

Un transformador trifásico Δ-Δ reduce una tensión de línea de 625 kV a 12.5 kV para alimentar una planta que toma 40 MW con fp 0.85 atrasado; se piden la corriente de la planta, la relación de vueltas, la corriente del primario y la potencia que lleva cada transformador (p. 586).
Respuesta del libro: a) 2.1736 kA, b) 0.02, c) 43.47 A, d) 15.69 MVA.
El banco se da por sus tensiones de línea y la planta por su potencia: es un cálculo con (13.69) y (13.70), sin circuito.

*Planteo.*
En una conexión Δ-Δ cada devanado tiene la tensión de línea de su lado, de modo que $n$ es directamente el cociente de las tensiones de línea.
La potencia aparente de la planta es $S = P/\text{fp}$, y cada una de las tres unidades lleva un tercio.

*Ecuaciones.*

$$
I_{Ls} = \frac{P}{\sqrt3\,V_{Ls}\,\text{fp}},
\qquad
n = \frac{V_{Ls}}{V_{Lp}},
\qquad
I_{Lp} = n\,I_{Ls},
\qquad
S_1 = \frac{P}{3\,\text{fp}}
$$

*Solución.*

- a) $I_{Ls} = \dfrac{40 \times 10^6}{\sqrt3\,(12.5 \times 10^3)(0.85)} = 2\,173.55$ A $= 2.1736$ kA.
- b) $n = 12.5/625 = 0.02$.
- c) $I_{Lp} = 0.02 \times 2\,173.55 = 43.471$ A.
- d) $S = 40/0.85 = 47.059$ MVA, y cada transformador lleva $47.059/3 = 15.686$ MVA (el libro escribe 15.69 MVA).

*Verificación.*
Del lado primario, $\sqrt3\,(625\,\text{kV})(43.471\,\text{A}) = 47.059$ MVA, la potencia aparente de la planta.
Devanado por devanado: cada secundario lleva la corriente de fase de la delta, $2\,173.55/\sqrt3 = 1\,254.9$ A, con 12.5 kV, es decir, $12.5 \times 1\,254.9 = 15.686$ MVA.

??? example "Código del problema de práctica 13.12"

    === "Python"

        ```python title="problema_de_practica_13_12.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_12.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_12.m"
        ```

### Más allá del libro: el desfase de 30° de la conexión estrella-delta

Las fórmulas (13.70)–(13.72) dan sólo módulos.
En las conexiones Y-Y y Δ-Δ las tensiones de línea de los dos lados están en fase; en las conexiones mixtas, no.
En una Y-Δ, cada devanado secundario reproduce la tensión de **fase** del primario y la presenta como tensión de **línea** del secundario; como en el capítulo 12 la tensión de línea y la de fase difieren en 30°, las tensiones de línea de los dos lados quedan desfasadas 30°.
El sentido del desfase depende de entre qué terminales del secundario se conecta cada devanado.

### Ejemplo propio 13.4: el desfase de un banco Y-Δ de 132/13.2 kV

Ejemplo original, con datos supuestos.
Tres transformadores monofásicos ideales forman un banco de 132/13.2 kV: los primarios en estrella con el neutro a tierra, sobre una red de 132 kV de secuencia abc con $\mathbf{V}_{AN} = 76.21\angle 0^\circ$ kV; los secundarios en delta.
El devanado secundario de la fase A va entre los terminales a (con el punto) y b, el de la fase B entre b y c, y el de la fase C entre c y a.
El banco alimenta una carga resistiva balanceada de 30 MW.

- a) Calcular la relación de vueltas de cada unidad monofásica.
- b) Calcular las tensiones de línea de los dos lados y el desfase entre ellas.
- c) Calcular las corrientes de línea de los dos lados.
- d) Explicar qué ocurriría si este banco se conectara en paralelo con uno estrella-estrella de la misma relación.

*Planteo.*
Cada unidad monofásica relaciona la tensión de su devanado primario, que en la estrella es la de fase, con la de su devanado secundario, que en la delta es la de línea.
Las tensiones se escriben como fasores para seguir los ángulos, y la carga resistiva se analiza con su estrella equivalente (capítulo 12).

![Esquema propio del banco: tres transformadores 1:n apilados. Cada primario va del terminal de su fase, A, B o C, con el punto, a un neutro común N conectado a tierra; la corriente IA entra por el terminal A. Los secundarios forman la delta: el de la fase A va de a, con el punto, a b; el de la B, de b a c; el de la C, de c a a, por un conductor que rodea el banco. Los terminales a, b y c llevan a la carga de 30 MW, y la corriente Ia sale por a.](img/cap13/esquema-banco-yd1.png)

*a) Relación de vueltas.*
Cada primario tiene la tensión de fase, $132/\sqrt3 = 76.21$ kV, y cada secundario la tensión de línea, 13.2 kV:

$$
n = \frac{13.2}{76.21} = 0.1732 = \frac{\sqrt3}{10}
$$

La relación entre tensiones de línea es 10, pero la de cada transformador no: (13.71) da $V_{Ls} = 0.1732 \times 132/\sqrt3 = 13.2$ kV.

*b) Tensiones.*
Por la conexión elegida, $\mathbf{V}_{ab} = n\,\mathbf{V}_{AN} = 13.2\angle 0^\circ$ kV.
Del lado de 132 kV, en cambio, $\mathbf{V}_{AB} = \sqrt3\,\mathbf{V}_{AN}\angle 30^\circ = 132\angle 30^\circ$ kV (capítulo 12).
Las tensiones de línea de 13.2 kV **atrasan 30°** respecto de las de 132 kV, y lo mismo las tensiones de fase de la estrella equivalente del secundario: $\mathbf{V}_{an} = \mathbf{V}_{ab}/\sqrt3\,\angle{-30^\circ} = 7.621\angle{-30^\circ}$ kV, contra $\mathbf{V}_{AN} = 76.21\angle 0^\circ$ kV.
Si en cambio cada devanado se conecta hacia la fase anterior (el de la fase A entre a y c, el de la B entre b y a, el de la C entre c y b, siempre con el punto en el primer terminal), resulta $\mathbf{V}_{ca} = -n\mathbf{V}_{AN}$ y $\mathbf{V}_{ab} = -n\mathbf{V}_{BN} = 13.2\angle 60^\circ$ kV: el secundario **adelanta** 30°.

![Gráfica propia: diagrama fasorial en por unidad del banco Y-Δ del ejemplo. En azul, las tensiones de línea de 132 kV, VAB a 30°, VBC a −90° y VCA a 150°, de módulo 1. En naranja, las de 13.2 kV, Vab a 0°, Vbc a −120° y Vca a 120°, también de módulo 1 pero dibujadas al 82 % para distinguirlas. Un arco marca los 30° entre VAB y Vab.](img/cap13/grafica-desfase-yd.png)

*c) Corrientes.*
La carga de 30 MW toma $I_{Ls} = 30/(\sqrt3 \cdot 13.2) = 1312.2$ A por línea; con resistencias, $\mathbf{I}_a$ está en fase con $\mathbf{V}_{an}$: $\mathbf{I}_a = 1312.2\angle{-30^\circ}$ A.
La corriente del devanado a-b es $\mathbf{I}_{ab} = \mathbf{I}_a/(\sqrt3\angle{-30^\circ}) = 757.6\angle 0^\circ$ A, y la del primario A, $n\,\mathbf{I}_{ab} = 131.2\angle 0^\circ$ A, que es $30/(\sqrt3 \cdot 132)$ y está en fase con $\mathbf{V}_{AN}$.
Las corrientes también atrasan 30° al pasar de 132 a 13.2 kV, y la potencia se conserva: $3 \times 76.21\,\text{kV} \times 131.2\,\text{A} = 30$ MW.

*d) Paralelo con un banco Y-Y.*
Un banco Y-Y de la misma relación daría $\mathbf{V}_{ab} = 13.2\angle 30^\circ$ kV.
Si se conectaran los dos bancos a las mismas barras, entre sus secundarios habría, en vacío, una diferencia de $|1\angle 0^\circ - 1\angle 30^\circ| = 0.518$ por unidad, aplicada sobre las dos impedancias de cortocircuito en serie; con $u_k = 10$ % cada uno, circularían $0.518/0.2 = 2.6$ veces la corriente nominal sin ninguna carga.
Por eso sólo se ponen en paralelo transformadores con el mismo desfase.

![Esquema propio, por fase y en por unidad: la barra de 132 kV, alimentada por una fuente v = 1∠0° con el + arriba, se une con la barra de 13.2 kV, en vacío, por dos ramas en paralelo. Arriba, el banco Yd1: una impedancia z = j0.1 en serie con un transformador ideal de relación 1 : 1∠−30°. Abajo, el banco Yy0: z = j0.1 en serie con un ideal 1 : 1. Los transformadores tienen los puntos arriba y los terminales inferiores a tierra. La corriente circulante va hacia la derecha por la rama de arriba y vuelve hacia la izquierda por la de abajo.](img/cap13/esquema-bancos-paralelo.png)

![Gráfica propia: corriente que circula en vacío entre dos bancos en paralelo con u_k = 10 % cada uno, en por unidad, en función de la diferencia de desfase entre ellos, de 0° a 35°. La curva, 2 sen(θ/2)/0.2, crece casi en línea recta; cruza la corriente nominal, 1 pu (línea a trazos), en 11.5°, y vale 2.59 pu en 30°, el caso de un Yd1 en paralelo con un Yy0.](img/cap13/grafica-corriente-circulante.png)

La gráfica generaliza el inciso: la corriente circulante vale $2\operatorname{sen}(\theta/2)/\lvert z_1 + z_2\rvert$ para una diferencia de desfase $\theta$, y con dos bancos de $u_k = 10$ % basta con 11.48° para que circule la corriente nominal; con 30°, el cálculo exacto da 2.588 por unidad, los 2.6 del inciso.

*Verificación.*
Un análisis `.ac` a 50 Hz en ngspice con tres transformadores ideales de fuentes controladas (primarios en estrella, secundarios en delta, cada devanado de 13.2 kV con 1 µΩ en serie para que la delta no sea un lazo de fuentes de tensión) y la carga en estrella de $13.2^2/30 = 5.808\,\Omega$ por fase da $\mathbf{V}_{AB} = 132\angle 30^\circ$ kV, $\mathbf{V}_{ab} = 13.2\angle 0^\circ$ kV, $\mathbf{I}_a = 1312.16\angle{-30^\circ}$ A, $\mathbf{I}_A = 131.22\angle 0^\circ$ A y 30.0 MW.

??? example "Código del ejemplo propio 13.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/propio_13_4.cir"
        ```

    === "Python"

        ```python title="propio_13_4.py"
        --8<-- "src/course/apuntes/cap13/propio_13_4.py"
        ```

    === "Octave"

        ```matlab title="propio_13_4.m"
        --8<-- "src/course/apuntes/cap13/propio_13_4.m"
        ```

!!! note "El desfase en los modelos de red"
    Las normas de transformadores de potencia (por ejemplo, la IEC 60076-1) designan cada conexión con letras y un número horario: la mayúscula es el lado de mayor tensión, la minúscula el de menor, y el número cuenta el atraso del lado de menor tensión en múltiplos de 30°.
    Con esa notación, el banco del ejemplo es un Yd1 (atraso de 30°) y la variante del final del inciso b) un Yd11 (atraso de 330°, es decir, adelanto de 30°); como referencia habitual, los transformadores de distribución suelen ser Dyn11, con neutro accesible del lado de baja.
    En un modelo de flujo de potencia el desfase es una relación de transformación compleja, $1\angle \pm 30^\circ$.
    En una red radial se puede ignorar, redefiniendo la referencia de ángulos de cada subred; en una red mallada, en cambio, la suma de los desfases a lo largo de cualquier lazo cerrado debe ser cero, o circula una corriente como la del inciso d).
    Al cerrar un interruptor que forma un lazo entre dos niveles de tensión, un modelo de optimización de topología tiene que respetar esa condición.
    En secuencia negativa el desfase cambia de signo, un detalle que importa en el análisis de fallas desbalanceadas.

*Libro: sección 13.7, ecuaciones (13.69)–(13.72), figuras 13.46–13.50, ejemplo 13.12, pp. 584–586.*

## 13.8 Análisis con PSpice de circuitos magnéticamente acoplados

### En PSpice

El libro describe los pasos en el editor de esquemas de PSpice:

- Las bobinas acopladas son inductores comunes, y el **punto** está siempre en el terminal 1: el izquierdo cuando el inductor se coloca horizontal sin rotar; las rotaciones se hacen alrededor de ese terminal, de modo que el inductor se rota hasta que el terminal 1 quede donde el circuito tiene el punto.
- El acoplamiento se define con el símbolo **K_LINEAR**, que no tiene terminales: se le asigna el coeficiente $k$ (COUPLING) y los nombres de hasta seis inductores acoplados con el mismo $k$; si el dato es $M$, hay que calcular $k = M/\sqrt{L_1L_2}$.
- El transformador de núcleo de aire es la parte **XFRM_LINEAR** (atributos $k$, $L_1$ y $L_2$), y uno casi ideal es **XFRM_NONLINEAR** (atributos $k$ y números de vueltas); como el ideal exige inductancias infinitas, el libro usa $k = 0.99999$ y números de vueltas muy grandes (400 000 y 100 000).

### En ngspice

En una netlist de ngspice (o SPICE en general) las mismas ideas se escriben así:

- cada inductor es una línea `L` con dos nodos, y **el primer nodo es el terminal con punto**;
- el acoplamiento es una línea `K` que nombra dos inductores y da $k$ (una línea por cada par);
- un transformador ideal no necesita inductancias: se forma con una fuente de tensión controlada por tensión (que impone $\mathbf{V}_2 = n\mathbf{V}_1$) y una fuente de corriente controlada por corriente (que impone $\mathbf{I}_1 = n\mathbf{I}_2$), con una fuente de 0 V para medir $\mathbf{I}_2$.

```spice
* Transformador ideal 1:n. d1/u1: terminal con punto y sin punto del primario;
* d2/u2: lo mismo en el secundario. V(d2,u2) = n V(d1,u1), y la corriente
* que entra por d1 es n veces la que sale por d2.
.subckt ideal d1 u1 d2 u2 n=1
E1 x u2 d1 u1 {n}
Vs x d2 DC 0
F1 d1 u1 Vs {n}
.ends ideal
```

Con este subcircuito se verificaron los ejemplos de transformadores de estos apuntes.
Dos precauciones: un nodo que sólo se conecta a capacitores y a la fuente de corriente no tiene camino de cd, y el punto de operación previo al análisis `.ac` falla (se agrega un resistor muy grande a tierra); y tres devanados en delta forman un lazo de fuentes de tensión, que se rompe con una resistencia de 1 µΩ en serie.
Además, ngspice no distingue mayúsculas de minúsculas en los nombres de nodos: `A` y `a` son el mismo nodo.

### Ejemplo 13.13 del libro: tres bobinas acopladas

Se piden $i_1$, $i_2$ e $i_3$ en el circuito de la figura 13.53, a $\omega = 12\pi$ rad/s ($f = 6$ Hz) (pp. 587–589).

![Figura 13.53: fuente de 60 cos(12πt − 10°) V a la izquierda y de 40 cos 12πt V a la derecha, con el + arriba. Arriba, entre los dos extremos superiores, un resistor de 70 Ω y un inductor de 2 H en serie, con la corriente i2 hacia la derecha. En el medio, un resistor de 100 Ω y una bobina de 3 H con el punto en su extremo derecho, que llega a un nodo central; de ese nodo sale hacia la derecha otra bobina de 3 H, con el punto en su extremo izquierdo, hasta el extremo superior de la fuente de la derecha. Del nodo central baja una bobina de 4 H, con el punto abajo, en serie con un capacitor de 270 µF hasta la línea inferior. Mutuas: 1 H entre las dos bobinas de 3 H, 1.5 H entre la de la izquierda y la de 4 H, 2 H entre la de la derecha y la de 4 H. La corriente i1 sube por el conductor de la fuente izquierda e i3 por el de la fuente derecha.](img/cap13/fig-13-53.png)

*Acoplamientos.*
Con $L_1$ la bobina de 3 H de la izquierda, $L_2$ la de la derecha y $L_3$ la de 4 H:

$$
k_{12} = \frac{1}{\sqrt{3 \cdot 3}} = 0.3333,
\qquad
k_{13} = \frac{1.5}{\sqrt{3 \cdot 4}} = 0.4330,
\qquad
k_{23} = \frac{2}{\sqrt{3 \cdot 4}} = 0.5774
$$

*Netlist.*
Con los nodos `a` (fuente izquierda), `b` (fuente derecha), `t` (entre el resistor de 70 Ω y el inductor de 2 H), `m` (entre el resistor de 100 Ω y $L_1$), `c` (nodo central) y `d` (entre $L_3$ y el capacitor), y el terminal con punto primero en cada inductor:

```spice
V1 a 0 AC 60 -10
R70 a t 70
L4 t b 2
V2 b 0 AC 40 0
R100 a m 100
L1 c m 3
L2 c b 3
L3 d c 4
C1 d 0 270u
K12 L1 L2 0.333333
K13 L1 L3 0.433013
K23 L2 L3 0.577350
.ac lin 1 6 6
```

*Resultado.*
Con $i_1$ e $i_3$ como las corrientes que salen por el $+$ de cada fuente, ngspice da

$$
\mathbf{I}_1 = 0.4173\angle{-72.61^\circ}\,\text{A},
\qquad
\mathbf{I}_2 = 0.2114\angle{-75.75^\circ}\,\text{A},
\qquad
\mathbf{I}_3 = 0.2378\angle 115.69^\circ\,\text{A}
$$

es decir, $i_1 = 0.4173\cos(12\pi t - 72.61^\circ)$ A, $i_2 = 0.2114\cos(12\pi t - 75.75^\circ)$ A e $i_3 = 0.2378\cos(12\pi t + 115.69^\circ)$ A.

*Verificación.*
Un cálculo independiente en Python, con la LTK y la matriz de inductancias, da los mismos valores.
$\mathbf{I}_2$ coincide con el libro, y se puede comprobar a mano: la rama de 70 Ω y 2 H une directamente las dos fuentes, así que $\mathbf{I}_2 = (60\angle{-10^\circ} - 40)/(70 + j24\pi)$, sin que intervengan las bobinas acopladas.
El balance de potencia promedio también cierra (los fasores son amplitudes, con el factor $\tfrac12$).
La fuente de $60\angle{-10^\circ}$ V entrega $\tfrac12\operatorname{Re}(60\angle{-10^\circ}\,\mathbf{I}_1^*) = 5.759$ W, y la de 40 V entrega $\tfrac12\operatorname{Re}(40\,\mathbf{I}_3^*) = -2.061$ W, es decir, recibe 2.061 W.
Por el resistor de 100 Ω circula $0.2066\angle{-69.40^\circ}$ A, de la fuente izquierda hacia $L_1$.
Los resistores disipan $\tfrac12(70)(0.21137)^2 + \tfrac12(100)(0.20659)^2 = 1.564 + 2.134 = 3.698$ W, que es $5.759 - 2.061$: las bobinas y el capacitor no absorben potencia promedio.

??? example "Código del ejemplo 13.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_13.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_13.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_13.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 13.13, p. 589, dice $i_2 = 0.2114\cos(12\pi t - 70.75^\circ)$ A e $i_3 = 0.1095\cos(12\pi t - 17.15^\circ)$ A; debe decir $-75.75^\circ$ y $+17.15^\circ$, porque son los ángulos de los fasores $\mathbf{I}_2 = 0.2114\angle{-75.75^\circ}$ e $\mathbf{I}_3 = 0.1095\angle 17.15^\circ$ que el libro obtiene en la línea anterior.

!!! warning "Errata del libro"
    Esquema de la figura 13.54, p. 588, dice que K2 acopla L2 con L3 con COUPLING = 0.433 y que K3 acopla L1 con L3 con COUPLING = 0.5774; debe decir K2 con 0.5774 y K3 con 0.433, porque la mutua de 2 H une la bobina de la derecha (L2) con la de 4 H y la de 1.5 H une la de la izquierda (L1) con la de 4 H, como el propio libro calcula en $k_{23} = 0.5774$ y $k_{13} = 0.433$.

!!! note "Origen de los valores del libro"
    El libro da $\mathbf{I}_1 = 0.4654\angle{-70.25^\circ}$ A e $\mathbf{I}_3 = 0.1095\angle 17.15^\circ$ A, que no se obtienen de la figura 13.53 (los resultados de arriba).
    Se reproducen si en el circuito simulado hay dos diferencias con la figura: el capacitor está en cortocircuito (como si valiera varios faradios en lugar de 270 µF) y el punto de la bobina de 4 H está en su terminal de arriba, el del nodo central.
    Con esos dos cambios y los $k$ del libro, ngspice da $\mathbf{I}_1 = 0.4654\angle{-70.25^\circ}$ A y, en la rama de la fuente de 40 V, una corriente de $0.1095\angle 17.15^\circ$ A que **entra** por el $+$ de la fuente (el sentido opuesto a $i_3$).
    Ninguno de los dos cambios por separado es suficiente, y con los acoplamientos intercambiados del esquema los valores tampoco coinciden: la simulación del libro usó los $k$ correctamente asignados, y el intercambio de la figura 13.54 es sólo de impresión.
    Los valores de estos apuntes se obtienen de la figura 13.53.

#### Problema de práctica 13.13: tres mallas y dos bobinas acopladas

Se pide $i_o$ en el circuito de la figura 13.55 (p. 589; el libro lo pide con PSpice).
Respuesta del libro: $i_o = 0.1006\cos(4t + 68.52^\circ)$ A.

![Figura 13.55: fuente de 8 cos(4t + 50°) V a la izquierda, con el + arriba. Arriba, un resistor de 20 Ω hasta la bobina de 5 H, que baja con el punto en su terminal superior; a su lado, la bobina de 4 H, con el punto en su terminal inferior, sube hasta un resistor de 12 Ω y una bobina de 6 H que baja por la derecha; una flecha curva marca el acoplamiento k = 0.4. En la línea del medio, un resistor de 10 Ω va del terminal inferior de la fuente a los extremos inferiores de las dos bobinas, y un capacitor de 25 mF de ahí a la bobina de 6 H. Abajo, un resistor de 8 Ω vuelve a la fuente, con la corriente io hacia la izquierda.](img/cap13/fig-13-55.png)

*Planteo.*
Con $\omega = 4$ rad/s y la amplitud como módulo del fasor, la fuente es $8\angle 50^\circ$ V; las bobinas valen $j20$, $j16$ y $j24\,\Omega$, el capacitor $1/(j4 \times 0.025) = -j10\,\Omega$, y $M = 0.4\sqrt{5 \times 4} = 1.78885$ H, $j\omega M = j7.1554\,\Omega$.
Se toman tres corrientes de malla horarias: $\mathbf{I}_A$ en la malla de la fuente (20 Ω, la bobina de 5 H y 10 Ω), $\mathbf{I}_B$ en la de arriba a la derecha (la bobina de 4 H, 12 Ω, la de 6 H y el capacitor) e $\mathbf{I}_C$ en la de abajo (10 Ω, el capacitor y 8 Ω); $i_o$ es $\mathbf{I}_C$.
$\mathbf{I}_A$ baja por la bobina de 5 H y entra por su punto, arriba; $\mathbf{I}_B$ sube por la de 4 H y entra por su punto, abajo: la mutua lleva signo $+$.

*Ecuaciones.*
La malla A comparte el resistor de 10 Ω con la C, y la B comparte el capacitor con la C:

$$
(30 + j20)\,\mathbf{I}_A + j7.1554\,\mathbf{I}_B - 10\,\mathbf{I}_C = 8\angle 50^\circ
$$

$$
j7.1554\,\mathbf{I}_A + (12 + j16 + j24 - j10)\,\mathbf{I}_B + j10\,\mathbf{I}_C = 0
$$

$$
-10\,\mathbf{I}_A + j10\,\mathbf{I}_B + (10 - j10 + 8)\,\mathbf{I}_C = 0
$$

*Solución.*

$$
\mathbf{I}_A = 0.2288 + j0.0923 = 0.2467\angle 21.97^\circ\,\text{A},
\qquad
\mathbf{I}_B = -0.03928 - j0.06892 = 0.07933\angle{-119.68^\circ}\,\text{A}
$$

$$
\mathbf{I}_C = 0.036834 + j0.093569 = 0.10056\angle 68.51^\circ\,\text{A}
\quad\Rightarrow\quad
i_o = 0.1006\cos(4t + 68.51^\circ)\,\text{A}
$$

(el libro redondea la última cifra y escribe $68.52^\circ$).

*Verificación.*
Balance de potencia promedio, con el factor $\tfrac12$ de los fasores de amplitud: la fuente entrega $\tfrac12\operatorname{Re}(8\angle 50^\circ \cdot \mathbf{I}_A^*) = 0.8711$ W.
Los resistores disipan $\tfrac12(20)(0.2467)^2 + \tfrac12(10)\lvert\mathbf{I}_A - \mathbf{I}_C\rvert^2 + \tfrac12(12)(0.07933)^2 + \tfrac12(8)(0.10056)^2 = 0.6087 + 0.1842 + 0.0378 + 0.0404 = 0.8711$ W.
Un análisis `.ac` en ngspice a $f = 2/\pi$ Hz, con una línea `K` de $k = 0.4$ y el primer nodo de cada bobina en su punto, da $i_o = 0.036834 + j0.093569$ A.

??? example "Código del problema de práctica 13.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_13.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_13.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_13.m"
        ```

### Ejemplo 13.14 del libro: un ideal con los bornes inferiores unidos

Se piden las tensiones $\mathbf{V}_1$ y $\mathbf{V}_2$ de los devanados del transformador ideal de la figura 13.56; el libro las obtiene con PSpice y las comprueba por lazos (pp. 589–591).

![Figura 13.56: fuente de 120∠30° V con el + arriba; arriba, un resistor de 80 Ω y un capacitor de −j40 Ω hasta el terminal superior del primario de un transformador ideal 4:1. El punto del primario está arriba y el del secundario abajo; V1 y V2 tienen el + arriba. Los terminales inferiores de los dos devanados están unidos y bajan por un resistor de 20 Ω a la línea inferior. Del terminal superior del secundario, un resistor de 6 Ω y una bobina de j10 Ω en serie bajan a la línea inferior.](img/cap13/fig-13-56.png)

*Planteo.*
Los bornes inferiores de los dos devanados están unidos y van a la línea inferior por un resistor de 20 Ω: como en el ejemplo 13.9, hay una conexión entre los dos lados y no se puede reflejar.
Se plantean dos lazos con corrientes horarias, $\mathbf{I}_1$ en el de la fuente e $\mathbf{I}_2$ en el de la carga, y las relaciones del ideal como ecuaciones adicionales.
La relación es 4:1, de modo que $n = 1/4$.
$\mathbf{V}_1$ tiene el $+$ en el punto y $\mathbf{V}_2$ en el terminal sin punto: por la regla 1, $\mathbf{V}_2 = -\mathbf{V}_1/4$.
$\mathbf{I}_1$ baja por el primario y entra por su punto; $\mathbf{I}_2$ sube por el secundario y entra por su punto, que está abajo: por la regla 2, $\mathbf{I}_2 = -\mathbf{I}_1/n = -4\,\mathbf{I}_1$.

*Ecuaciones.*
El lazo 1 recorre la fuente, el resistor de 80 Ω, el capacitor, el primario (una caída de $\mathbf{V}_1$) y el resistor de 20 Ω, que comparte con el lazo 2.
El lazo 2 sube por el resistor de 20 Ω, sube por el secundario (una subida de $\mathbf{V}_2$) y baja por la rama de $6 + j10\,\Omega$:

$$
-120\angle 30^\circ + (80 - j40)\,\mathbf{I}_1 + \mathbf{V}_1 + 20(\mathbf{I}_1 - \mathbf{I}_2) = 0,
\qquad
20(\mathbf{I}_2 - \mathbf{I}_1) - \mathbf{V}_2 + (6 + j10)\,\mathbf{I}_2 = 0
$$

Con $\mathbf{I}_2 = -4\,\mathbf{I}_1$ y $\mathbf{V}_2 = -\mathbf{V}_1/4$, la corriente de la rama común es $\mathbf{I}_1 - \mathbf{I}_2 = 5\,\mathbf{I}_1$, y quedan dos ecuaciones en $\mathbf{I}_1$ y $\mathbf{V}_1$:

$$
(180 - j40)\,\mathbf{I}_1 + \mathbf{V}_1 = 120\angle 30^\circ,
\qquad
(-124 - j40)\,\mathbf{I}_1 + \tfrac14\mathbf{V}_1 = 0
$$

*Solución.*
La segunda da $\mathbf{I}_1 = \mathbf{V}_1/(496 + j160)$, y en la primera

$$
\left(\frac{180 - j40}{496 + j160} + 1\right)\mathbf{V}_1 = (0.3051 - j0.1791 + 1)\,\mathbf{V}_1 = 120\angle 30^\circ
$$

$$
\mathbf{V}_1 = \frac{120\angle 30^\circ}{1.3174\angle{-7.81^\circ}} = 91.09\angle 37.81^\circ\,\text{V},
\qquad
\mathbf{V}_2 = -\frac{\mathbf{V}_1}{4} = 22.77\angle{-142.19^\circ}\,\text{V}
$$

(el libro redondea la última cifra y escribe $22.78\angle{-142.19^\circ}$ V).
El subcircuito ideal de ngspice da el mismo resultado.
El PSpice del libro da $91.12\angle 37.92^\circ$ V porque su transformador «ideal» tiene $k = 0.99999$ e inductancias finitas; la comprobación por lazos del propio libro da el valor exacto.

*Verificación.*
Las corrientes son $\mathbf{I}_1 = \mathbf{V}_1/(496 + j160) = 0.17478\angle 19.93^\circ$ A e $\mathbf{I}_2 = -4\,\mathbf{I}_1 = 0.69913\angle{-160.07^\circ}$ A.
La fuente entrega $(120\angle 30^\circ)\,\mathbf{I}_1^* = 20.651 + j3.666$ VA.
Los resistores disipan $80\,\lvert\mathbf{I}_1\rvert^2 + 20\,\lvert 5\,\mathbf{I}_1\rvert^2 + 6\,\lvert\mathbf{I}_2\rvert^2 = 2.444 + 15.274 + 2.933 = 20.651$ W, y los elementos reactivos absorben $-40\,\lvert\mathbf{I}_1\rvert^2 + 10\,\lvert\mathbf{I}_2\rvert^2 = -1.222 + 4.888 = 3.666$ var.
El primario absorbe $\mathbf{V}_1\mathbf{I}_1^* = 15.152 + j4.888$ VA, y el secundario entrega exactamente lo mismo a su lazo: el transformador no figura en el balance.

??? example "Código del ejemplo 13.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_14.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_14.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_14.m"
        ```

#### Problema de práctica 13.14: un ideal 2:3 con los bornes inferiores comunes

Se piden las tensiones $\mathbf{V}_1$ y $\mathbf{V}_2$ de los devanados del transformador ideal de la figura 13.58 (p. 591; el libro las pide con PSpice).
Respuesta del libro: $\mathbf{V}_1 = 63.1\angle 28.65^\circ$ V, $\mathbf{V}_2 = 94.64\angle{-151.4^\circ}$ V.

![Figura 13.58: fuente de 100∠20° V a la izquierda, con el + arriba. Desde su terminal superior, una rama con un resistor de 20 Ω y un inductor de j15 Ω llega por arriba al extremo derecho, y otra, más abajo, con un resistor de 10 Ω, llega al terminal superior del primario de un transformador ideal 2:3. El punto del primario está arriba y el del secundario abajo; V1 y V2 tienen el + arriba. Desde el terminal superior del secundario, un resistor de 30 Ω llega al nodo de la derecha, unido a la rama de arriba, del que baja un capacitor de −j16 Ω. Los terminales inferiores de los dos devanados están en la línea inferior.](img/cap13/fig-13-58.png)

*Planteo.*
La rama de $20 + j15\,\Omega$ une los dos lados del transformador: no se puede reflejar, y se resuelve por nodos con las relaciones del ideal.
Con la línea inferior como referencia, sean P el borne superior del primario, S el del secundario y C el nodo de la derecha.
Con $N_1 : N_2 = 2 : 3$, $n = 1.5$.
$\mathbf{V}_1$ tiene el $+$ en el punto y $\mathbf{V}_2$ en el terminal sin punto: $\mathbf{V}_2 = -1.5\,\mathbf{V}_1$.
Si $\mathbf{I}_1$ entra por el punto del primario, la corriente que entra por el punto del secundario es $-\mathbf{I}_1/1.5$, y es la que sale por S hacia el resistor de 30 Ω.

*Ecuaciones.*
LCK en P, en S y en C, con $\mathbf{V}_s = 100\angle 20^\circ$ V y $\mathbf{Z}_s = 20 + j15\,\Omega$:

$$
\frac{\mathbf{V}_s - \mathbf{V}_1}{10} = \mathbf{I}_1,
\qquad
\frac{\mathbf{V}_2 - \mathbf{V}_C}{30} = -\frac{\mathbf{I}_1}{1.5},
\qquad
\frac{\mathbf{V}_C - \mathbf{V}_s}{\mathbf{Z}_s} + \frac{\mathbf{V}_C - \mathbf{V}_2}{30} + \frac{\mathbf{V}_C}{-j16} = 0
$$

*Solución.*
Con $\mathbf{V}_2 = -1.5\,\mathbf{V}_1$ y la primera ecuación en la segunda, $-1.5\,\mathbf{V}_1 - \mathbf{V}_C = -2(\mathbf{V}_s - \mathbf{V}_1)$, es decir, $\mathbf{V}_C = 2\,\mathbf{V}_s - 3.5\,\mathbf{V}_1$.
En la tercera, con $1/\mathbf{Z}_s = 0.032 - j0.024$ S, queda una sola incógnita:

$$
\left(\frac{3.5}{\mathbf{Z}_s} + \frac{2}{30} + \frac{j3.5}{16}\right)\mathbf{V}_1 = \left(\frac{1}{\mathbf{Z}_s} + \frac{2}{30} + \frac{j2}{16}\right)\mathbf{V}_s
\quad\Rightarrow\quad
(0.17867 + j0.13475)\,\mathbf{V}_1 = (0.09867 + j0.10100)\,\mathbf{V}_s
$$

$$
\mathbf{V}_1 = 55.372 + j30.247 = 63.094\angle 28.65^\circ\,\text{V},
\qquad
\mathbf{V}_2 = -1.5\,\mathbf{V}_1 = 94.642\angle{-151.35^\circ}\,\text{V}
$$

(el libro escribe $63.1$ V y $-151.4^\circ$, con menos cifras).
Las demás magnitudes son $\mathbf{V}_C = -5.862 - j37.461$ V, $\mathbf{I}_1 = 3.8598 + j0.3955 = 3.8800\angle 5.85^\circ$ A y, en la rama de arriba, $(\mathbf{V}_s - \mathbf{V}_C)/\mathbf{Z}_s = 4.9156\angle{-1.20^\circ}$ A.

*Verificación.*
La fuente entrega $\mathbf{V}_s(\mathbf{I}_1 + 4.9145 - j0.1027)^* = 834.53 + j272.59$ VA (fasores eficaces).
Los resistores disipan $10\,(3.8800)^2 + 20\,(4.9156)^2 + 30\,(3.8800/1.5)^2 = 150.54 + 483.26 + 200.72 = 834.53$ W, y los elementos reactivos absorben $15\,(4.9156)^2 - \lvert\mathbf{V}_C\rvert^2/16 = 362.45 - 89.86 = 272.59$ var.
El primario absorbe $\mathbf{V}_1\mathbf{I}_1^* = 225.68 + j94.85$ VA, y el secundario entrega lo mismo: el transformador no figura en el balance.
En ngspice, con el subcircuito `ideal` conectado como `X1 p 0 0 s` (sin las inductancias finitas del PSpice del libro), $\mathbf{V}_1 = 55.372 + j30.247$ V y $\mathbf{V}_2 = -83.057 - j45.371$ V.

??? example "Código del problema de práctica 13.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_14.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_14.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_14.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_14.m"
        ```

*Libro: sección 13.8, figuras 13.51–13.58, ejemplos 13.13 y 13.14, pp. 586–591.*

## 13.9 Aplicaciones

Los transformadores son de los equipos más grandes, pesados y costosos de un circuito, y también de las máquinas más eficientes (el libro da un 95 % como valor común, que puede llegar al 99 %).
Entre sus usos, el libro enumera cambiar el nivel de tensión o de corriente para la transmisión y la distribución, aislar una parte de un circuito de otra, acoplar impedancias y formar circuitos selectivos en frecuencia.
La sección desarrolla tres: aislar, acoplar impedancias y distribuir la energía.

### 13.9.1 El transformador como dispositivo de aislamiento

Dos circuitos están **aislados eléctricamente** si no hay ninguna conexión conductora entre ellos; el transformador de dos devanados lleva energía de uno a otro sólo a través del campo magnético.
El libro da tres usos:

- entre la red y un **rectificador** (figura 13.59), para adaptar la tensión y para que el equipo electrónico no quede conectado a la red, lo que reduce el riesgo de choque eléctrico;
- entre dos **etapas de un amplificador** (figura 13.60), para que la polarización de cd de una no se transmita a la otra: sólo pasa la señal de ca;
- para **medir** la tensión de una línea de 13.2 kV con un voltímetro común (figura 13.61): el transformador reduce la tensión a un nivel seguro y aísla el instrumento; la lectura se multiplica después por la relación de vueltas.

En las redes de potencia, este último uso es el de los **transformadores de medición** (de tensión y de corriente), que alimentan los medidores y los relés de protección con 110 V o 5 A (o 1 A) nominales, aislados de la alta tensión (son valores nominales habituales, citados como referencia).

El segundo uso se apoya en la polarización: cada etapa de un amplificador necesita una tensión de cd propia que fija su modo de operación, y una conexión directa entre etapas la alteraría.
Cuando el transformador sólo debe aislar, su relación de vueltas es $n = 1$.

### Ejemplo 13.15 del libro: la cd no pasa al secundario

Se pide la tensión en la carga de la figura 13.62, en la que una fuente de 120 V de ca y una batería de 12 V de cd, en serie, alimentan el primario de un transformador 3:1 (p. 593).

![Figura 13.62: en el primario, una fuente de 120 V de ca, con el + arriba, en serie con una batería de 12 V de cd, con el + arriba, y un resistor Rs, alimentan un transformador 3:1 con núcleo; el secundario alimenta una carga RL = 5 kΩ.](img/cap13/fig-13-62.png)

*Planteo.*
Las dos fuentes tienen frecuencias distintas (una, cero), y el circuito es lineal: se aplica superposición, como en el capítulo 10, y la tensión de la carga es $v_L = v_{L1} + v_{L2}$, con $v_{L1}$ debida a la batería y $v_{L2}$ a la fuente de ca.
La relación 3:1 significa $n = N_2/N_1 = 1/3$.

*Ecuaciones.*
Con la batería sola, en estado estable la corriente del primario es constante, el flujo no varía y la ley de Faraday (13.50) da una tensión nula en el secundario.
Con la fuente de ca sola vale (13.52), y el libro toma los 120 V aplicados al primario, sin caída en $R_s$:

$$
v_{L1} = N_2\frac{d\phi}{dt} = 0,
\qquad
\mathbf{V}_{L2} = n\,\mathbf{V}_1 = \frac{120}{3}
$$

*Solución.*
$v_{L1} = 0$ y $\mathbf{V}_{L2} = 40$ V de ca: en la carga sólo aparece la componente alterna, dividida por tres.
La batería no produce ningún efecto en el secundario.

*Verificación.*
Por el lado de las corrientes: la carga toma $40/5\,000 = 8$ mA, y el primario, $n$ veces eso, 2.667 mA.
La carga reflejada al primario es $5\,000/n^2 = 45\,\text{k}\Omega$, y $120/45\,000 = 2.667$ mA, el mismo valor; la potencia es $40^2/5\,000 = 0.32$ W en la carga y $120 \times 2.667\,\text{mA} = 0.32$ W en el primario.
La reflejada también acota la hipótesis del libro: los 120 V quedan sobre el primario si $R_s$ es mucho menor que 45 kΩ.

??? example "Código del ejemplo 13.15"

    === "Python"

        ```python title="ejemplo_13_15.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_15.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_15.m"
        ```

!!! warning "Errata del libro"
    Pie de la figura de la p. 593, dice «Figura 13.93»; debe decir «Figura 13.63», porque es la figura que cita el texto del ejemplo 13.15 (la 13.93 es la del problema 13.24).

#### Problema de práctica 13.15: la relación de un transformador de medición

Se pide la relación de vueltas que reduce la tensión de línea de 13.2 kV a 120 V para el voltímetro de la figura 13.61 (p. 593).
Respuesta del libro: 110.
Es un cálculo con las dos tensiones, sin circuito.

*Planteo.*
En el transformador ideal la tensión por vuelta es la misma en los dos devanados, de modo que el cociente de las vueltas es el de las tensiones.
La respuesta del libro, 110, es $N_1/N_2$, el número de vueltas del primario por cada vuelta del secundario; con la definición $n = N_2/N_1$ de (13.52), $n = 1/110$.

*Ecuaciones.*

$$
\frac{N_1}{N_2} = \frac{V_1}{V_2},
\qquad
n = \frac{N_2}{N_1}
$$

*Solución.*

$$
\frac{N_1}{N_2} = \frac{13\,200}{120} = 110,
\qquad
n = \frac{1}{110} = 0.009091
$$

*Verificación.*
La lectura del voltímetro se multiplica por la relación para obtener la tensión de la línea: $120 \times 110 = 13\,200$ V.
Con una carga de voltímetro de impedancia alta, la corriente del primario es $n$ veces la del instrumento, del orden de microamperes.

??? example "Código del problema de práctica 13.15"

    === "Python"

        ```python title="problema_de_practica_13_15.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_15.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_15.m"
        ```

### 13.9.2 El transformador como dispositivo de acoplamiento

La máxima transferencia de potencia del capítulo 11 requiere una carga igual a la resistencia de la fuente, pero las dos suelen estar fijas.
Un transformador ideal intercalado (figura 13.64 del libro) hace que la fuente vea $R_L/n^2$, y basta elegir $n$ para que

$$
R_s = \frac{R_L}{n^2}
\tag{13.73}
$$

Si $R_s > R_L$ se necesita un reductor ($n < 1$); si $R_s < R_L$, un elevador.
El ejemplo clásico es un altavoz de pocos ohms conectado a un amplificador de salida de alta impedancia.

La condición (13.73) se comprueba escribiendo la potencia de la carga en función de $n$.
Con la fuente $V_s$ (eficaz) y la carga reflejada $R_L/n^2$ en serie con $R_s$, la corriente del primario es $V_s/(R_s + R_L/n^2)$, la del secundario es esa corriente dividida por $n$, y

$$
P_L(n) = \left(\frac{V_s/n}{R_s + R_L/n^2}\right)^2 R_L = \frac{n^2\,V_s^2\,R_L}{(n^2R_s + R_L)^2}
$$

La derivada respecto de $n^2$ tiene el numerador proporcional a $R_L - n^2R_s$: se anula en $n^2 = R_L/R_s$, donde la potencia vale $V_s^2/(4R_s)$, el máximo del capítulo 11.
Con una relación mayor o menor, la carga reflejada se aparta de $R_s$ y la potencia baja.

### Ejemplo 13.16 del libro: acoplar un altavoz a un amplificador

Un amplificador con impedancia de Thevenin de 192 Ω alimenta un altavoz de 12 Ω a través de un transformador ideal (figura 13.65); se pide la relación de vueltas que da la máxima transferencia de potencia (p. 594).

![Figura 13.65: un bloque «circuito amplificador» alimenta el primario de un transformador ideal 1:n con núcleo, y el secundario alimenta un altavoz.](img/cap13/fig-13-65.png)

*Planteo.*
El amplificador se reemplaza por su equivalente de Thevenin, $V_{\text{Th}}$ en serie con $\mathbf{Z}_{\text{Th}} = 192\,\Omega$, y el altavoz, $\mathbf{Z}_L = 12\,\Omega$, se refleja al primario (figura 13.66 del libro).
Queda un solo lazo: $V_{\text{Th}}$, 192 Ω y $12/n^2$.

*Ecuaciones.*
La condición de máxima transferencia es (13.73), y la potencia del altavoz, sin transformador y con él,

$$
\frac{\mathbf{Z}_L}{n^2} = \mathbf{Z}_{\text{Th}},
\qquad
P_{\text{sin}} = \left(\frac{V_{\text{Th}}}{\mathbf{Z}_{\text{Th}} + \mathbf{Z}_L}\right)^2\mathbf{Z}_L,
\qquad
P_{\text{con}} = \left(\frac{n\,V_{\text{Th}}}{n^2\,\mathbf{Z}_{\text{Th}} + \mathbf{Z}_L}\right)^2\mathbf{Z}_L
$$

*Solución.*

$$
n^2 = \frac{12}{192} = \frac{1}{16}
\quad\Rightarrow\quad
n = 0.25
$$

Es un reductor, porque la fuente tiene más resistencia que la carga.
Sin transformador, $P_{\text{sin}} = 12\,V_{\text{Th}}^2/204^2 = 288\,\mu\text{W}$ por cada volt al cuadrado de $V_{\text{Th}}$.
Con él, la corriente del primario es $V_{\text{Th}}/(192 + 192) = V_{\text{Th}}/384$, la del secundario es cuatro veces mayor, $V_{\text{Th}}/96$, y $P_{\text{con}} = 12\,V_{\text{Th}}^2/96^2 = 1302\,\mu\text{W}$ por volt al cuadrado, 4.5 veces la anterior.

*Verificación.*
El valor con transformador es el máximo del capítulo 11, $V_{\text{Th}}^2/(4 \cdot 192) = 1302\,\mu\text{W}$ por volt al cuadrado.
La fórmula de $P_L(n)$ confirma que es un máximo respecto de $n$:

| $n$ | Carga reflejada | $P_L$ por $\text{V}^2$ de $V_{\text{Th}}$ |
|--:|--:|--:|
| 0.20 | 300 Ω | 1239 µW |
| 0.25 | 192 Ω | 1302 µW |
| 0.30 | 133.3 Ω | 1260 µW |
| 1 (sin transformador) | 12 Ω | 288 µW |

??? example "Código del ejemplo 13.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_16.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_16.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_16.m"
        ```

Como se vio en el capítulo 11, las redes de potencia **no** trabajan adaptadas: una carga que tomara la máxima potencia disiparía en la red tanto como recibe.
El acoplamiento de impedancias es una herramienta de la electrónica y las comunicaciones.

#### Problema de práctica 13.16: acoplar una carga de 100 Ω a la fuente

Se piden la relación de vueltas del transformador ideal que acopla una carga de 100 Ω a una fuente de 30 V con resistencia interna (figura 13.64), y la tensión de la carga (p. 594).
Respuesta del libro: $n = 0.2$, 3 V.
El enunciado dice que la resistencia interna es de 2.5 Ω, pero la respuesta corresponde a 2.5 kΩ (ver la errata); se resuelve con $R_s = 2.5\,\text{k}\Omega$.

![Figura 13.64: transformador como dispositivo de acoplamiento. A la izquierda, la fuente vs con la resistencia Rs en serie (fuente); en el centro, dentro de un recuadro a trazos, un transformador ideal 1:n con núcleo (transformador de acoplamiento); a la derecha, la resistencia de carga RL (carga).](img/cap13/fig-13-64.png)

*Planteo.*
La carga reflejada al primario es $R_L/n^2$ (13.60), y la máxima transferencia pide que sea igual a $R_s$ (13.73).
Con la carga adaptada, la fuente ve $R_s$ en serie con $R_s$, y la tensión del primario es la mitad de la de la fuente.
Los puntos no se dan; se toman en los terminales de arriba, $\mathbf{V}_2 = n\mathbf{V}_1$.

*Ecuaciones.*

$$
n^2 = \frac{R_L}{R_s},
\qquad
V_1 = V_s\,\frac{R_L/n^2}{R_s + R_L/n^2},
\qquad
V_L = n\,V_1
$$

*Solución.*

$$
n = \sqrt{\frac{100}{2\,500}} = 0.2,
\qquad
V_1 = \frac{30}{2} = 15\,\text{V},
\qquad
V_L = 0.2 \times 15 = 3\,\text{V}
$$

Es un reductor, porque la fuente tiene más resistencia que la carga.

*Verificación.*
La carga recibe $3^2/100 = 90$ mW, que es el máximo $V_s^2/(4R_s) = 900/10\,000 = 90$ mW, y lo mismo que entra al primario, $15^2/2\,500 = 90$ mW.
Con el valor impreso, 2.5 Ω, la relación sería $n = \sqrt{100/2.5} = 6.325$ (un elevador) y la carga quedaría a $6.325 \times 15 = 94.87$ V.
Un análisis `.ac` en ngspice con el subcircuito `ideal` de relación 0.2 da $V_L = 3$ V y una impedancia de entrada de 2 500 Ω.

??? example "Código del problema de práctica 13.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_16.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_16.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_16.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_16.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_16.m"
        ```

!!! warning "Errata del libro"
    Problema de práctica 13.16, p. 594, dice que la impedancia interna de la fuente es de 2.5 Ω; debe decir 2.5 kΩ, porque la respuesta del libro, $n = 0.2$ y 3 V, sale de $n^2 = 100/2\,500$, y con 2.5 Ω resultarían $n = 6.325$ y 94.87 V.

### 13.9.3 Distribución de potencia

La energía eléctrica recorre tres etapas: se genera, se transmite y se distribuye.
Los generadores producen a tensiones del orden de 18 kV (el valor que da el libro); transformadores trifásicos **elevadores** llevan esa tensión a la de transmisión, y en las subestaciones transformadores **reductores** la bajan, en etapas, hasta la de distribución y finalmente a la de los usuarios (figura 13.67 del libro).

La razón es la de la sección 13.5: para transmitir la misma potencia, una tensión diez veces mayor implica una corriente diez veces menor y pérdidas $I^2R$ cien veces menores.
El libro lo muestra con 100 kVA: a 1000 V se necesitan 100 A, y a 10 000 V, 10 A.
Por cada ohm de resistencia de la línea, las pérdidas son $100^2 \times 1 = 10\,000$ W en el primer caso y $10^2 \times 1 = 100$ W en el segundo.
Elevar la tensión no aumenta la corriente de la línea, como podría suponerse al aplicar la ley de Ohm a la tensión total: la corriente la fija la potencia que pide la carga, $I = S/V$, y la tensión que cae en la resistencia de la línea es sólo la diferencia entre la del extremo emisor y la del receptor, pequeña frente a cualquiera de las dos.
Como referencia de escala, el libro cita 1 MV como la mayor tensión de transmisión en uso al momento de su edición, y conductores de aluminio con alma de acero de hasta 40 mm de diámetro, para corrientes de hasta 1 380 A.
La cd no admite un cambio de nivel tan simple, y por eso las redes se construyeron en ca.
El libro da como referencia 120/240 V para los usuarios residenciales y tensiones como 460/208 V para los industriales en los Estados Unidos; en la Argentina, como valor de referencia, los usuarios reciben 220/380 V.

### Ejemplo 13.17 del libro: un transformador de distribución

Un transformador de distribución de 2 400/240 V, con 72 vueltas en el secundario, alimenta una vivienda con ocho lámparas de 100 W, un televisor de 350 W y una cocina de 15 kW (figura 13.68); se piden las vueltas del primario y la corriente del primario (p. 596).

![Figura 13.68: transformador de distribución con 2 400 V en el primario, por el que entra la corriente Ip, y un secundario con toma central a tierra, de 120 V por mitad. El televisor se conecta entre el conductor superior y el central, las ocho lámparas entre el central y el inferior, y la cocina (estufa en el libro) entre los dos extremos, a 240 V.](img/cap13/fig-13-68.png)

*Planteo.*
El secundario tiene una toma central a tierra: entrega 120 V entre cada extremo y el centro y 240 V entre los extremos.
El televisor y las lámparas se conectan a 120 V, cada grupo sobre una mitad, y la cocina a 240 V.
Sólo se piden módulos, así que la posición de los puntos no interviene, y las cargas se toman como resistivas, de modo que la potencia aparente es la suma de las potencias activas.

*Ecuaciones.*

$$
\frac{N_p}{N_s} = \frac{V_p}{V_s},
\qquad
S = V_pI_p = V_sI_s
$$

*Solución.*

- a) $N_p = 72 \times 2\,400/240 = 720$ vueltas.
- b) $S = 8 \times 100 + 350 + 15\,000 = 16\,150$ W, e $I_p = 16\,150/2\,400 = 6.729$ A.

*Verificación.*
Las corrientes del secundario, carga por carga, son $800/120 = 6.667$ A en las lámparas, $350/120 = 2.917$ A en el televisor y $15\,000/240 = 62.5$ A en la cocina.
La mitad del devanado que alimenta al televisor lleva $2.917 + 62.5 = 65.417$ A, y la que alimenta a las lámparas, $6.667 + 62.5 = 69.167$ A; por el conductor central vuelve la diferencia, 3.75 A.
Cada mitad tiene 36 vueltas, y sus amperes-vuelta suman $36\,(65.417 + 69.167) = 4\,845$, los mismos que los del primario, $720 \times 6.729 = 4\,845$.
Las dos mitades no llevan la misma corriente, pero el primario sólo percibe su suma.

??? example "Código del ejemplo 13.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/ejemplo_13_17.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_17.py"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_17.m"
        --8<-- "src/course/apuntes/cap13/ejemplo_13_17.m"
        ```

#### Problema de práctica 13.17: el transformador de distribución con otra carga

En el ejemplo 13.17 las ocho lámparas de 100 W se reemplazan por doce de 60 W y la cocina por un acondicionador de aire de 4.5 kW; se piden la potencia total y la corriente del primario (p. 596).
Respuesta del libro: a) 5.57 kW, b) $I_p = 2.321$ A.

![Figura 13.68, la del ejemplo 13.17: transformador de distribución con 2 400 V en el primario, por el que entra la corriente Ip, y un secundario con toma central a tierra, de 120 V por mitad. En este problema el televisor sigue entre el conductor superior y el central, las doce lámparas de 60 W van entre el central y el inferior en lugar de las ocho de 100 W, y el acondicionador de aire de 4.5 kW entre los dos extremos, a 240 V, en lugar de la cocina.](img/cap13/fig-13-68.png)

*Planteo.*
Es el transformador de 2 400/240 V del ejemplo 13.17, con 720 vueltas en el primario y 72 en el secundario (36 por mitad).
Las cargas se toman como resistivas, de modo que la potencia aparente es la suma de las potencias activas.

*Ecuaciones.*

$$
S = 12 \times 60 + 350 + 4\,500,
\qquad
I_p = \frac{S}{V_p}
$$

*Solución.*

- a) $S = 720 + 350 + 4\,500 = 5\,570$ W $= 5.57$ kW.
- b) $I_p = 5\,570/2\,400 = 2.3208$ A (el libro redondea la última cifra y escribe 2.321 A).

*Verificación.*
Carga por carga, el acondicionador toma $4\,500/240 = 18.75$ A, el televisor $350/120 = 2.917$ A y las lámparas $720/120 = 6$ A.
La mitad del devanado que alimenta al televisor lleva $2.917 + 18.75 = 21.667$ A, y la de las lámparas, $6 + 18.75 = 24.75$ A; por el conductor central vuelve la diferencia, 3.083 A.
Los amperes-vuelta del secundario, $36\,(21.667 + 24.75) = 1\,671$, son los del primario, $720 \times 2.3208 = 1\,671$.
Un análisis `.ac` en ngspice con dos ideales de relación 0.05 y las cargas como resistores ($120^2/350$, $120^2/720 = 20$ y $240^2/4\,500 = 12.8\,\Omega$) da $I_p = 2.3208$ A.

??? example "Código del problema de práctica 13.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_17.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_13_17.py"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_17.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_13_17.m"
        --8<-- "src/course/apuntes/cap13/problema_de_practica_13_17.m"
        ```

*Libro: sección 13.9, ecuación (13.73), figuras 13.59–13.68, ejemplos 13.15–13.17, pp. 591–596.*

## 13.10 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Tensión mutua | $v_2 = M\,di_1/dt$; fasores: $\mathbf{V}_2 = j\omega M\mathbf{I}_1$ | (13.9), (13.21) |
| Convención de los puntos | corriente que entra por un punto: $+$ en el punto de la otra bobina | sección 13.2 |
| Serie aditiva y opuesta | $L = L_1 + L_2 \pm 2M$ | (13.18), (13.19) |
| Energía almacenada | $w = \tfrac12L_1i_1^2 + \tfrac12L_2i_2^2 \pm Mi_1i_2$ | (13.32) |
| Coeficiente de acoplamiento | $k = M/\sqrt{L_1L_2}$, $0 \le k \le 1$ | (13.36) |
| Impedancia reflejada (lineal) | $\mathbf{Z}_R = \omega^2M^2/(R_2 + j\omega L_2 + \mathbf{Z}_L)$ | (13.42) |
| Equivalente T | $L_a = L_1 - M$, $L_b = L_2 - M$, $L_c = M$ | (13.46) |
| Equivalente Π | $L_A = (L_1L_2 - M^2)/(L_2 - M)$, $L_B = (L_1L_2 - M^2)/(L_1 - M)$, $L_C = (L_1L_2 - M^2)/M$ | (13.48) |
| Transformador ideal | $\mathbf{V}_2 = n\mathbf{V}_1$, $\mathbf{I}_2 = \mathbf{I}_1/n$, $n = N_2/N_1$ (signos según los puntos) | (13.52)–(13.57) |
| Potencia en el ideal | $\mathbf{S}_1 = \mathbf{S}_2$ | (13.58) |
| Impedancia reflejada (ideal) | $\mathbf{Z}_{\text{ent}} = \mathbf{Z}_L/n^2$ | (13.60) |
| Reflejar al primario | $\mathbf{Z}_2/n^2$, $\mathbf{V}_{s2}/n$, $n\mathbf{I}_{s2}$ | (13.61), (13.62) |
| Autotransformador reductor | $\mathbf{V}_1/\mathbf{V}_2 = (N_1 + N_2)/N_2$, $\mathbf{I}_1/\mathbf{I}_2 = N_2/(N_1 + N_2)$ | (13.63), (13.66) |
| Potencia de los devanados del autotransformador | $S_{\text{devanado}} = S(1 - V_L/V_H)$ | |
| Trifásico | Y-Y y Δ-Δ: $V_{Ls} = nV_{Lp}$; Y-Δ: $V_{Ls} = nV_{Lp}/\sqrt3$; Δ-Y: $V_{Ls} = \sqrt3\,nV_{Lp}$ | (13.70)–(13.72) |
| Impedancia de cortocircuito | $\lvert\mathbf{Z}_T\rvert = u_kV_n^2/S_n$, $R_T = (P_{cc}/S_n)\,V_n^2/S_n$ | |
| Por unidad | $Z_b = V_b^2/S_b$; con $V_{b2}/V_{b1} = n$, el transformador ideal desaparece | |
| Acoplamiento de impedancias | $n = \sqrt{R_L/R_s}$ | (13.73) |

Ideas que conviene retener:

- La tensión mutua depende de la corriente de la **otra** bobina; su signo lo dan los puntos y las referencias, y conviene escribir primero la tensión de cada bobina y después la LTK.
- La energía de dos bobinas acopladas no puede ser negativa: de ahí se deduce $M \le \sqrt{L_1L_2}$.
- En el transformador lineal, la carga se ve desde el primario con el ángulo **invertido** y escalada por $\omega^2M^2$; en el ideal, con el **mismo** ángulo y dividida por $n^2$.
- El transformador ideal no absorbe potencia: cambia la tensión, la corriente y la impedancia, nunca la potencia compleja.
- Reflejar un lado entero elimina el transformador, siempre que no haya otra conexión entre los dos lados; los puntos determinan el signo de las fuentes reflejadas.
- Un transformador real es, en el modelo de red, una impedancia serie (dada por su $u_k$) más un transformador ideal; con tensiones base en la relación de vueltas, el ideal desaparece y queda sólo la impedancia en por unidad.
- El autotransformador es más pequeño y tiene menos impedancia que un transformador de dos devanados entre tensiones parecidas, pero no aísla los dos circuitos.
- Las conexiones estrella-delta desfasan 30° las tensiones de los dos lados; en una red mallada, la suma de los desfases a lo largo de un lazo debe ser cero.

!!! warning "Errata del libro"
    Resumen, p. 597, ítem 8, dice que el transformador «sirve como dispositivo acoplador cuando $n = 1$»; debe decir dispositivo **de aislamiento**, porque con $n = 1$ no cambia la tensión ni la impedancia y lo único que aporta es la separación eléctrica (sección 13.9.1); el acoplamiento de impedancias (sección 13.9.2) pide $n \ne 1$.

## Para practicar

Problemas del libro (pp. 599–611), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 13.2 Inductancia mutua | [13.3](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-3), [13.7](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-7), [13.9](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-9), [13.11](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-11) | 13.1 a 13.19 |
| 13.3 Energía en un circuito acoplado | [13.20](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-20), [13.21](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-21), [13.23](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-23), [13.25](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-25) | 13.20 a 13.28 |
| 13.4 Transformadores lineales | [13.29](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-29), [13.30](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-30), [13.31](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-31), [13.33](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-33) | 13.29 a 13.35 |
| 13.5 Transformadores ideales | [13.36](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-36), [13.37](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-37), [13.39](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-39), [13.40](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-40), [13.54](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-54) | 13.36 a 13.65 |
| 13.6 Autotransformadores ideales | [13.66](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-66), [13.67](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-67) | 13.66 a 13.71 |
| 13.7 Transformadores trifásicos | [13.72](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-72), [13.74](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-74), [13.75](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-75) | 13.72 a 13.77 |
| 13.8 Análisis con PSpice | [13.78](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-78), [13.81](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-81) | 13.78 a 13.84 |
| 13.9 Aplicaciones | [13.85](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-85), [13.89](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-89), [13.91](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-91), [13.92](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-92) | 13.85 a 13.92 |
| Problemas de mayor extensión | [13.93](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-93), [13.95](../respuestas/cap13-circuitos-magneticamente-acoplados.md#p13-95) | 13.93 a 13.95 |

Los problemas marcados con asterisco son el 13.22, el 13.28, el 13.32, el 13.35, el 13.44, el 13.61, el 13.65, el 13.69 y el 13.94.
Entre ellos, el 13.32 (dos transformadores lineales en cascada) y el 13.94 (un transformador de 440/110 V conectado como autotransformador, como el ejemplo 13.10) son los más ilustrativos del modelo.
Llevan el ícono de problema de diseño, entre otros, el 13.69, el 13.72 y el 13.77.
Los problemas de la sección 13.8 piden PSpice; se resuelven igual en ngspice con las líneas `K` y el subcircuito `ideal` de la sección 13.8 de estos apuntes.

Los más cercanos a los ejemplos propios de estos apuntes: el 13.38 y el 13.39 (transformador con su impedancia referida a un lado, como el ejemplo propio 13.2); el 13.37 y el 13.89 a 13.91 (relaciones de vueltas y corrientes nominales); el 13.67 (autotransformador reductor con una carga en kVA); el 13.72, el 13.75 y el 13.76 (bancos trifásicos; el 13.76 con un alimentador entre el transformador y la carga, como el ejemplo propio 13.1); el 13.77 (transformador de poste alimentado desde una red de 13.2 kV); y el 13.26 (efecto de cambiar un punto).

Las preguntas de repaso de la p. 598 sirven como autoevaluación rápida.
