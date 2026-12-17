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

El $2M$ aparece porque hay dos tensiones mutuas: la que la bobina 1 induce en la 2 y la que la 2 induce en la 1.
Medir la inductancia en serie de las dos formas es una manera práctica de obtener $M$: la diferencia entre las dos lecturas es $4M$.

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

### Ejemplos del libro, resueltos en una línea

**Ejemplo 13.1 del libro (p. 561).**
Con $-j4\,\Omega$ y $j5\,\Omega$ en el lazo 1, $j6\,\Omega$ y $12\,\Omega$ en el lazo 2 y $j\omega M = j3\,\Omega$, las ecuaciones $j\mathbf{I}_1 - j3\mathbf{I}_2 = 12$ y $-j3\mathbf{I}_1 + (12 + j6)\mathbf{I}_2 = 0$ dan $\mathbf{I}_2 = 12/(4 - j) = 2.910\angle 14.04^\circ$ A e $\mathbf{I}_1 = (2 - j4)\mathbf{I}_2 = 13.02\angle{-49.40^\circ}$ A.
$\mathbf{I}_1$ baja por la bobina de $j5\,\Omega$ y entra por su punto; la $\mathbf{I}_2$ horaria sube por la de $j6\,\Omega$ y sale por su punto: por eso el término mutuo, $-j3$, lleva signo menos en las dos ecuaciones.

![Figura 13.9: fuente de 12∠0° V a la izquierda, con el + arriba; arriba, un capacitor de −j4 Ω hasta la bobina de j5 Ω, que baja con el punto en su terminal superior. A la derecha, la bobina de j6 Ω, con el punto arriba, cierra el lazo 2 con un resistor de 12 Ω. Una flecha curva marca la mutua j3 Ω entre las dos bobinas; corrientes de lazo I1 e I2 en sentido horario.](img/cap13/fig-13-09.png)

??? example "Código del ejemplo 13.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_1.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_1.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_1.m"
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
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_2.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_2.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_2.m"
        ```

*Libro: sección 13.2, ecuaciones (13.1)–(13.22), figuras 13.1–13.13, ejemplos 13.1 y 13.2, pp. 557–563.*

## 13.3 Energía en un circuito acoplado

### La energía de dos bobinas

Un inductor solo guarda $w = \tfrac12 Li^2$ (ecuación 13.23, del capítulo 6).
Para dos bobinas acopladas (figura 13.14 del libro), el libro calcula la energía llevando las corrientes desde cero hasta sus valores finales $I_1$ e $I_2$ en dos etapas, con las dos corrientes entrando por los puntos:

- primero sube $i_1$ con $i_2 = 0$; la bobina 2 no lleva corriente, así que no absorbe energía, y la 1 acumula $\tfrac12 L_1I_1^2$, igual que un inductor aislado (ecuaciones 13.24 y 13.25);
- después, con $i_1 = I_1$ fija, sube $i_2$; la bobina 2 acumula $\tfrac12 L_2I_2^2$, pero además la variación de $i_2$ induce en la bobina 1 la tensión $M_{12}\,di_2/dt$, y la fuente que mantiene $I_1$ tiene que entregar contra ella la energía $\int I_1M_{12}\,di_2 = M_{12}I_1I_2$ (ecuaciones 13.26 y 13.27).

En total, $w = \tfrac12 L_1I_1^2 + \tfrac12 L_2I_2^2 + M_{12}I_1I_2$ (ecuación 13.28).
Si las corrientes se establecen en el orden inverso, el término mutuo resulta $M_{21}I_1I_2$ (ecuación 13.29).
La energía almacenada depende sólo del estado final y no del camino (las bobinas no disipan), así que los dos resultados son iguales: **$M_{12} = M_{21} = M$** (ecuación 13.30a), la igualdad que la sección 13.2 dejó pendiente.

Como $I_1$ e $I_2$ son valores cualesquiera, la energía en cada instante es

$$
w = \tfrac12 L_1i_1^2 + \tfrac12 L_2i_2^2 \pm Mi_1i_2
\tag{13.32}
$$

con el signo $+$ si las dos corrientes entran por los puntos (o salen por los dos) y el signo $-$ si una entra y la otra sale (ecuación 13.31).

### Un límite para $M$: el coeficiente de acoplamiento

Un par de bobinas es un elemento pasivo: la energía que guarda no puede ser negativa para ninguna combinación de corrientes.
El caso crítico es el signo menos de (13.32).
Completando el cuadrado,

$$
\tfrac12 L_1i_1^2 + \tfrac12 L_2i_2^2 - Mi_1i_2
= \tfrac12\left(i_1\sqrt{L_1} - i_2\sqrt{L_2}\right)^2 + i_1i_2\left(\sqrt{L_1L_2} - M\right)
\tag{13.34}
$$

Si se eligen corrientes del mismo signo con $i_1\sqrt{L_1} = i_2\sqrt{L_2}$, el cuadrado se anula y sólo queda el segundo término, que debe ser $\ge 0$.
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

Físicamente, $k$ es la fracción del flujo de una bobina que atraviesa la otra: en la figura 13.2, $k = \phi_{12}/\phi_1 = \phi_{12}/(\phi_{11} + \phi_{12})$ (ecuaciones 13.38 y 13.39).
Con $k = 1$ todo el flujo es común y las bobinas están **perfectamente acopladas**; por convención se habla de acoplamiento **holgado** si $k < 0.5$ y **estrecho** si $k > 0.5$.
El valor depende de la distancia entre las bobinas, de su orientación, de cómo están arrolladas y, sobre todo, del núcleo: los transformadores de núcleo de aire de los circuitos de radiofrecuencia están holgadamente acoplados, y los de núcleo de hierro de los sistemas de potencia, estrechamente (figura 13.15 del libro).

!!! note "El flujo que no se comparte, en un transformador de potencia"
    En un transformador de potencia $k$ es muy cercano a 1, pero no igual.
    La pequeña parte del flujo de cada devanado que no llega al otro se llama **flujo de dispersión**, y es la que produce la reactancia serie del transformador.
    Esa reactancia es la que limita la corriente de cortocircuito y la que aparece, en por unidad, como impedancia de cortocircuito $u_k$ en la placa del equipo (sección 13.5 de estos apuntes).
    El transformador ideal de la sección 13.5 es el límite $k = 1$; el real se modela como un ideal más esa reactancia de dispersión.

### Ejemplo 13.3 del libro: la energía en un instante

El circuito es el de la figura 13.16 (p. 566).

![Figura 13.16: fuente v a la izquierda, con el + arriba, y resistor de 10 Ω arriba hasta la bobina de 5 H, que baja con el punto en su terminal superior. A la derecha, la bobina de 4 H, con el punto en su terminal inferior, cierra el lazo 2 con un capacitor de 1/16 F. Una flecha curva marca la mutua de 2.5 H.](img/cap13/fig-13-16.png)

Con $v = 60\cos(4t + 30^\circ)$ V, $L_1 = 5$ H, $L_2 = 4$ H, $M = 2.5$ H, un resistor de 10 Ω en el primario y un capacitor de 1/16 F en el secundario, el coeficiente es $k = 2.5/\sqrt{20} = 0.559$ (acoplamiento estrecho).
Las ecuaciones de lazo, $(10 + j20)\mathbf{I}_1 + j10\,\mathbf{I}_2 = 60\angle 30^\circ$ y $j10\,\mathbf{I}_1 + (j16 - j4)\,\mathbf{I}_2 = 0$, dan $\mathbf{I}_1 = 3.905\angle{-19.40^\circ}$ A e $\mathbf{I}_2 = 3.254\angle 160.60^\circ$ A.
En $t = 1$ s, $i_1 = -3.389$ A, $i_2 = 2.824$ A y, con el signo $+$ porque las dos corrientes de referencia entran por los puntos, $w = \tfrac12(5)(3.389)^2 + \tfrac12(4)(2.824)^2 + 2.5(-3.389)(2.824) = 20.74$ J.

![Gráfica propia: energía almacenada en las bobinas acopladas del ejemplo 13.3 del libro entre 0 y 2 s. La curva oscila con período π/4 s entre un máximo de 27.53 J, en t = 0.0846 s y cada 0.785 s, y un mínimo de 0 J, en t = 0.477 s; una recta a trazos marca el promedio de 13.76 J, y un cuadrado marca el valor de 20.74 J en t = 1 s.](img/cap13/grafica-energia-acoplada.png)

La gráfica muestra $w(t)$ completa.
Como en la potencia instantánea del capítulo 11, la energía tiene un término constante (13.76 J) y otro al doble de la frecuencia, de amplitud 13.76 J.
Que el mínimo sea exactamente cero tiene una explicación: la segunda ecuación de lazo da $\mathbf{I}_1 = -1.2\,\mathbf{I}_2$, una razón **real**, de modo que las dos corrientes pasan por cero en el mismo instante y en ese instante las bobinas no almacenan energía.
El término mutuo es negativo durante todo el ciclo ($i_1$ e $i_2$ tienen siempre signos opuestos), y aun así $w \ge 0$, como garantiza $k < 1$.

??? example "Código del ejemplo 13.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_3.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_3.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_3.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 13.3, p. 567, dice $i_2 = 3.254\cos(4t - 160.6^\circ)$ A; debe decir $+160.6^\circ$, porque es el ángulo del fasor $\mathbf{I}_2 = 3.254\angle 160.6^\circ$ A que el libro obtiene antes y el que usa para calcular $i_2(1) = 3.254\cos(229.2^\circ + 160.6^\circ) = 2.824$ A.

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

La segunda ecuación da $\mathbf{I}_2 = j\omega M\,\mathbf{I}_1/(R_2 + j\omega L_2 + \mathbf{Z}_L)$; llevada a la primera, la impedancia que ve la fuente es

$$
\mathbf{Z}_{\text{ent}} = \frac{\mathbf{V}}{\mathbf{I}_1} = R_1 + j\omega L_1 + \frac{\omega^2M^2}{R_2 + j\omega L_2 + \mathbf{Z}_L}
\tag{13.41}
$$

El primer término es la impedancia propia del primario; el segundo es el efecto del secundario visto desde el primario, la **impedancia reflejada** (algunos autores la llaman impedancia acoplada):

$$
\mathbf{Z}_R = \frac{\omega^2M^2}{R_2 + j\omega L_2 + \mathbf{Z}_L}
\tag{13.42}
$$

Tres observaciones sobre (13.42):

- **No depende de los puntos.** $M$ aparece al cuadrado, así que cambiar un punto de lugar (que equivale a cambiar $M$ por $-M$) no altera $\mathbf{Z}_{\text{ent}}$; sólo cambia el signo de $\mathbf{I}_2$.
- **Invierte el ángulo.** Si la impedancia total del secundario es $|\mathbf{Z}_{22}|\angle\theta$, la reflejada es $(\omega^2M^2/|\mathbf{Z}_{22}|)\angle{-\theta}$: un secundario inductivo se refleja con reactancia **negativa**. Es la forma circuital de la ley de Lenz: la corriente del secundario crea un flujo que se opone al del primario y reduce la inductancia aparente de éste.
- **Con el secundario abierto** ($\mathbf{Z}_L \to \infty$) la reflejada se anula y el primario es una bobina sola, $R_1 + j\omega L_1$.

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

Una red T con $L_a$ y $L_b$ en serie con cada puerto y $L_c$ en la rama común (figura 13.22) tiene la matriz de impedancias $\begin{bmatrix} j\omega(L_a + L_c) & j\omega L_c \\ j\omega L_c & j\omega(L_b + L_c) \end{bmatrix}$ (ecuación 13.45); igualando término a término con (13.43),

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

Las fórmulas suponen las referencias de la figura 13.21; si en el circuito real una corriente sale por su punto (o los puntos están en extremos opuestos), hay que usar $-M$ en su lugar.
Eso puede dar inductancias **negativas** en el equivalente: no se pueden construir, pero el modelo sigue siendo correcto para el análisis.
Las redes equivalentes no tienen acoplamiento, y en ellas ya no intervienen los puntos.

!!! note "Más allá del libro: el circuito equivalente de un transformador de potencia"
    En las máquinas eléctricas se usa la misma red T, pero después de referir el secundario al primario con la relación de vueltas $a = N_1/N_2$ ($\mathbf{V}_2' = a\mathbf{V}_2$, $\mathbf{I}_2' = \mathbf{I}_2/a$).
    La matriz (13.43) se convierte en $\begin{bmatrix} j\omega L_1 & j\omega aM \\ j\omega aM & j\omega a^2L_2 \end{bmatrix}$ y la red T queda con $L_1 - aM$, $a^2L_2 - aM$ y $aM$.
    Como $L_1 \propto N_1^2$, $L_2 \propto N_2^2$ y $k \approx 1$, las dos ramas serie son pequeñas (son las **inductancias de dispersión**) y la rama común es muy grande (es la **inductancia de magnetización**).
    Si se desprecia la corriente de magnetización, queda sólo la impedancia serie: el modelo de las secciones siguientes.

### Ejemplos del libro, resueltos en una línea

**Ejemplo 13.4 del libro (p. 570).**
Con $\mathbf{Z}_1 = 60 - j100\,\Omega$, $j\omega L_1 = j20\,\Omega$, $j\omega L_2 = j40\,\Omega$, $\omega M = 5\,\Omega$, $\mathbf{Z}_2 = 30 + j40\,\Omega$ y $\mathbf{Z}_L = 80 + j60\,\Omega$, la reflejada es $25/(110 + j140) = 0.0868 - j0.1104\,\Omega$ (una reactancia negativa, como se anticipó), $\mathbf{Z}_{\text{ent}} = 60.09 - j80.11 = 100.14\angle{-53.13^\circ}\,\Omega$ e $\mathbf{I}_1 = 50\angle 60^\circ/\mathbf{Z}_{\text{ent}} = 0.499\angle 113.13^\circ$ A.

![Figura 13.24: fuente de 50∠60° V con el + arriba, impedancia Z1 arriba y bobina primaria de j20 Ω con el punto arriba. A la derecha, bobina secundaria de j40 Ω con el punto arriba, impedancia Z2 arriba y carga ZL. Una flecha curva marca la mutua j5 Ω; corrientes de lazo I1 e I2 en sentido horario.](img/cap13/fig-13-24.png)

??? example "Código del ejemplo 13.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_4.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_4.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_4.m"
        ```

**Ejemplo 13.5 del libro (p. 571).**
Con $L_1 = 10$ H, $L_2 = 4$ H y $M = 2$ H, y las referencias de la figura 13.21 (las dos corrientes entran por los puntos), el T tiene $L_a = 8$ H, $L_b = 2$ H y $L_c = 2$ H; con (13.48), el Π (problema de práctica 13.5) tiene $L_A = 36/2 = 18$ H, $L_B = 36/8 = 4.5$ H y $L_C = 36/2 = 18$ H.

![Figura 13.26: a) transformador lineal con el primario de 10 H entre los terminales a y b y el secundario de 4 H entre c y d, los dos con el punto arriba, y mutua de 2 H; I1 entra por a e I2 entra por c. b) Su red T equivalente: 8 H entre a y el nodo central, 2 H entre el nodo central y c, y 2 H del nodo central a la línea inferior b-d.](img/cap13/fig-13-26.png)

??? example "Código del ejemplo 13.5"

    === "Python"

        ```python title="ejemplo_13_5.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_5.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_5.m"
        ```

**Ejemplo 13.6 del libro (p. 572).**
En el circuito del problema de práctica 13.1 (fuente $j6$ V, 4 Ω, $j8\,\Omega$ y $j5\,\Omega$ con $j\omega M = j1\,\Omega$, carga de 10 Ω), los puntos obligan a usar $-M$: el T tiene $j9$, $j6$ y $-j1\,\Omega$, y las ecuaciones de lazo dan $\mathbf{I}_2 = j6/(100 - j) = 0.0600\angle 90.57^\circ$ A, $\mathbf{I}_1 = (5 - j10)\,\mathbf{I}_2 = 0.671\angle 27.14^\circ$ A y $\mathbf{V}_o = -10\,\mathbf{I}_2 = 0.600\angle{-89.43^\circ}$ V; el libro redondea $100 - j \approx 100$ y obtiene $0.6\angle{-90^\circ}$ V e $\mathbf{I}_1 = 0.6 + j0.3$ A.

![Figura 13.27: fuente rotulada 60∠90° V (es de 6∠90° V, ver la errata), con el + arriba; resistor de 4 Ω arriba y bobina de j8 Ω con el punto arriba. A la derecha, bobina de j5 Ω con el punto abajo y resistor de 10 Ω con la tensión Vo, + arriba. Una flecha curva marca la mutua j1 Ω; I1 circula en sentido horario e I2 en sentido antihorario.](img/cap13/fig-13-27.png)

??? example "Código del ejemplo 13.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_6.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_6.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_6.m"
        ```

!!! warning "Errata del libro"
    Figura 13.27, p. 572, dice que la fuente es de $60\angle 90^\circ$ V; debe decir $6\angle 90^\circ$ V, porque el ejemplo 13.6 dice que el circuito es el del problema de práctica 13.1 (figura 13.10, con fuente de $6\angle 90^\circ$ V) y la solución escribe la fuente como $j6$.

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
Si además $L_1$, $L_2$ y $M$ tienden a infinito con $n$ fijo, la corriente necesaria para magnetizar el núcleo tiende a cero.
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
Las corrientes cambian, por lo tanto, en la proporción inversa que las tensiones:

$$
\frac{\mathbf{I}_2}{\mathbf{I}_1} = \frac{N_1}{N_2} = \frac{1}{n}
\tag{13.55}
$$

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

### Ejemplos del libro, resueltos en una línea

**Ejemplo 13.7 del libro (p. 578).**
Un transformador de 2 400/120 V y 9.6 kVA tiene $n = 120/2400 = 0.05$; con 50 vueltas en el secundario, el primario tiene $50/0.05 = 1000$; las corrientes nominales son $9600/2400 = 4$ A y $9600/120 = 80$ A (y, en efecto, $80 = 4/0.05$).
Es un cálculo con los datos de placa, sin circuito.

??? example "Código del ejemplo 13.7"

    === "Python"

        ```python title="ejemplo_13_7.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_7.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_7.m"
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
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_8.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_8.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_8.m"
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
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_9.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_9.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_9.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 13.9, p. 580, dice que la LTK del lazo 2 es $-\mathbf{V}_2 + (10 + 30)\mathbf{I}_2 + 30\mathbf{I}_2 = 0$, es decir $-30\mathbf{I}_1 + 40\mathbf{I}_2 + \mathbf{V}_2 = 0$ (13.9.2), con $\mathbf{I}_2 = 2\mathbf{I}_1$ (13.9.4) y $-55\mathbf{I}_1 - 2\mathbf{V}_2 = 120$ (13.9.5); debe decir $-\mathbf{V}_2 + (10 + 30)\mathbf{I}_2 - 30\mathbf{I}_1 = 0$, es decir $-30\mathbf{I}_1 + 40\mathbf{I}_2 - \mathbf{V}_2 = 0$, con $\mathbf{I}_2 = -2\mathbf{I}_1$ y $-55\mathbf{I}_2 - 2\mathbf{V}_2 = 120$, porque el término compartido con el lazo 1 lleva $\mathbf{I}_1$, el lazo sube por $\mathbf{V}_2$ y las dos corrientes entran por los puntos.

Desde (13.9.6) el libro usa los signos correctos y su resultado, 5.3 W, es correcto; con las ecuaciones tal como están impresas se obtendría $\mathbf{I}_2 = 2.67$ A.

### Ejemplo: la carga de un alimentador vista desde 132 kV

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

### Ejemplo: impedancia de cortocircuito y el alimentador en por unidad

Ejemplo original, con datos supuestos: el transformador del ejemplo anterior es de 40 MVA, 132/13.2 kV, con $u_k = 10$ % y $P_{cc} = 180$ kW.

- a) Calcular su impedancia serie en ohms, referida a cada lado, y en por unidad.
- b) Rehacer el ejemplo anterior con esa impedancia, en por unidad, y comparar.
- c) Calcular la corriente de un cortocircuito trifásico en bornes de 13.2 kV, con la barra de 132 kV supuesta infinita.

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

| | Transformador ideal (ejemplo anterior) | Con $u_k = 10$ % |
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

### Ejemplos del libro, resueltos en una línea

**Ejemplo 13.10 del libro (p. 582).**
Los devanados de un transformador de 240/12 V y 48 VA (0.2 A y 4 A) se conectan en serie como autotransformador de 252/240 V; cada devanado sigue con su tensión y su corriente, pero la potencia transferida pasa a ser $4.2 \times 240 = 4 \times 252 = 1008$ VA, 21 veces la original; es la fórmula anterior aplicada en sentido inverso: $48 = 1008\,(1 - 240/252)$.

![Figura 13.43: a) transformador de dos devanados, con 240 V y 0.2 A en el primario, Vp con el + arriba, y 12 V en el secundario, Vs con el + arriba; la corriente del secundario está rotulada 4.2 A (es de 4 A, ver la errata). b) Los mismos devanados en serie como autotransformador: entran 4.2 A por la toma a 240 V; 0.2 A bajan por el devanado de 240 V y 4 A suben por el de 12 V hacia la salida de 252 V.](img/cap13/fig-13-43.png)

??? example "Código del ejemplo 13.10"

    === "Python"

        ```python title="ejemplo_13_10.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_10.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_10.m"
        ```

!!! warning "Errata del libro"
    Figura 13.43a, p. 582, dice que la corriente del secundario del transformador de dos devanados es de 4.2 A; debe decir 4 A, porque ese devanado es de 12 V y 48 VA ($48/12 = 4$ A) y la solución escribe $S_2 = 4(12) = 48$ VA.

**Ejemplo 13.11 del libro (p. 583).**
Con $N_1 = 80$ vueltas entre la toma y la línea común, $N_2 = 120$ por encima y $120\angle 30^\circ$ V en la toma, el elevador da $\mathbf{V}_2 = (200/80)(120\angle 30^\circ) = 300\angle 30^\circ$ V, $\mathbf{I}_2 = 300\angle 30^\circ/(8 + j6) = 30\angle{-6.87^\circ}$ A, $\mathbf{I}_1 = 2.5\,\mathbf{I}_2 = 75\angle{-6.87^\circ}$ A y, por la LCK en la toma, $\mathbf{I}_o = \mathbf{I}_2 - \mathbf{I}_1 = 45\angle 173.13^\circ$ A; la carga recibe $(30)^2(8 + j6) = 7.2 + j5.4$ kVA, lo mismo que entrega la fuente, $120\angle 30^\circ \cdot \mathbf{I}_1^*$.

![Figura 13.44: autotransformador elevador. La fuente de 120∠30° V rms, con el + arriba, se conecta entre la toma y la línea inferior, con la corriente I1 entrando por la toma y la tensión V1; la corriente Io sube por la parte inferior del devanado. El devanado completo alimenta la carga ZL, con la tensión V2, + arriba, y la corriente I2 saliendo por el extremo superior. Los puntos están en el extremo superior y en la toma; los rótulos dicen 80 vueltas arriba y 120 vueltas abajo (deben ir al revés, ver la errata).](img/cap13/fig-13-44.png)

??? example "Código del ejemplo 13.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_11.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_11.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_11.m"
        ```

!!! warning "Errata del libro"
    Figura 13.44, p. 583, rotula con «80 vueltas» la parte del devanado que está sobre la toma y con «120 vueltas» la de abajo, donde se conecta la fuente; debe decir 120 vueltas arriba y 80 abajo, porque la solución del ejemplo 13.11 toma $N_1 = 80$ como la parte de la fuente, igual que la figura 13.42b.

Con los rótulos tal como están impresos, los resultados serían $\mathbf{V}_2 = 200\angle 30^\circ$ V, $\mathbf{I}_2 = 20\angle{-6.87^\circ}$ A, $\mathbf{I}_1 = 33.3\angle{-6.87^\circ}$ A, $\mathbf{I}_o = 13.3\angle 173.13^\circ$ A y 4 kVA en la carga.

### Ejemplo: un autotransformador entre 132 y 66 kV

Ejemplo original, con datos supuestos.
Una red de 132 kV se vincula con una de 66 kV mediante un banco trifásico de autotransformadores en estrella con neutro a tierra, de 150 MVA de potencia pasante; se lo supone ideal.

- a) Calcular las corrientes de línea de cada lado y las de los devanados serie y común.
- b) Calcular la potencia de los devanados y compararla con la de un transformador de dos devanados de 132/66 kV y 150 MVA.
- c) Discutir por qué no se usa un autotransformador entre 132 y 13.2 kV.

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

![Figura 13.48: conexión Y-Δ de un transformador trifásico 1:n. A la izquierda, tres devanados primarios en estrella, con la tensión de línea VLp y la corriente de línea ILp; a la derecha, tres devanados secundarios en delta, con la tensión de línea VLs = nVLp/√3 y la corriente de línea ILs = √3 ILp/n. Cada devanado lleva su punto.](img/cap13/fig-13-48.png)

La conexión Δ-Δ tiene una propiedad que las otras no tienen: si se retira una de las tres unidades, las dos restantes forman una **delta abierta** que sigue entregando tensiones trifásicas, con una capacidad reducida.

### Ejemplos del libro, resueltos en una línea

- Ejemplo 13.12 (p. 585): el banco de la figura 13.50 es Y-Δ (primarios en estrella con el neutro a tierra, secundarios en delta) con $n = 5$; para la carga de 42 kVA a 240 V, $I_{Ls} = 42\,000/(\sqrt3 \cdot 240) = 101.0$ A, y con (13.71), $I_{Lp} = 5 \times 101.0/\sqrt3 = 291.7$ A y $V_{Lp} = \sqrt3 \times 240/5 = 83.14$ V; cada unidad lleva un tercio, 14 kVA, que es también $240\,\text{V} \times 58.3\,\text{A}$ en cada devanado secundario.

![Figura 13.50: banco de tres transformadores monofásicos 1:5. Los primarios, a la izquierda, reciben las fases a, b y c y tienen el otro extremo unido en un neutro conectado a tierra; los secundarios, a la derecha, están conectados en delta y alimentan las líneas A, B y C de una carga trifásica de 42 kVA, con 240 V entre las líneas A y B.](img/cap13/fig-13-50.png)

??? example "Código del ejemplo 13.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_12.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_12.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_12.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 13.12, p. 586, dice que en el «lado primario» la conexión es en delta, con corriente de fase $I_{Lp}/\sqrt3 = 58.39$ Δ (la «Δ» está en lugar de la unidad «A») y $S = 240 \times 58.34 = 14$ kVA; debe decir lado secundario, con corriente de fase $I_{Ls}/\sqrt3 = 101.0/\sqrt3 = 58.3$ A y $S = 240 \times 58.3 = 14.0$ kVA, porque la delta de 240 V es el secundario (el propio libro lo dice en el inciso a) e $I_{Lp}/\sqrt3 = 168.4$ A.

### Más allá del libro: el desfase de 30° de la conexión estrella-delta

Las fórmulas (13.70)–(13.72) dan sólo módulos.
En las conexiones Y-Y y Δ-Δ las tensiones de línea de los dos lados están en fase; en las conexiones mixtas, no.
En una Y-Δ, cada devanado secundario reproduce la tensión de **fase** del primario y la presenta como tensión de **línea** del secundario; como en el capítulo 12 la tensión de línea y la de fase difieren en 30°, las tensiones de línea de los dos lados quedan desfasadas 30°.
El sentido del desfase depende de entre qué terminales del secundario se conecta cada devanado.

### Ejemplo: el desfase de un banco Y-Δ de 132/13.2 kV

Ejemplo original, con datos supuestos.
Tres transformadores monofásicos ideales forman un banco de 132/13.2 kV: los primarios en estrella con el neutro a tierra, sobre una red de 132 kV de secuencia abc con $\mathbf{V}_{AN} = 76.21\angle 0^\circ$ kV; los secundarios en delta.
El devanado secundario de la fase A va entre los terminales a (con el punto) y b, el de la fase B entre b y c, y el de la fase C entre c y a.
El banco alimenta una carga resistiva balanceada de 30 MW.

- a) Calcular la relación de vueltas de cada unidad monofásica.
- b) Calcular las tensiones de línea de los dos lados y el desfase entre ellas.
- c) Calcular las corrientes de línea de los dos lados.
- d) Explicar qué ocurriría si este banco se conectara en paralelo con uno estrella-estrella de la misma relación.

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
Un cálculo independiente en Python, con la LTK y la matriz de inductancias, da los mismos valores.
$\mathbf{I}_2$ coincide con el libro, y se puede comprobar a mano: la rama de 70 Ω y 2 H une directamente las dos fuentes, así que $\mathbf{I}_2 = (60\angle{-10^\circ} - 40)/(70 + j24\pi)$, sin que intervengan las bobinas acopladas.

??? example "Código del ejemplo 13.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_13.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_13.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_13.m"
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

### Ejemplos del libro, resueltos en una línea

**Ejemplo 13.14 del libro (p. 589).**
En el circuito de la figura 13.56 (transformador ideal 4:1 con los terminales inferiores unidos y a tierra por 20 Ω, como en el ejemplo 13.9), $\mathbf{V}_2 = -\mathbf{V}_1/4$ e $\mathbf{I}_2 = -4\mathbf{I}_1$, y las ecuaciones de lazo dan $\mathbf{V}_1 = 91.09\angle 37.81^\circ$ V y $\mathbf{V}_2 = 22.77\angle{-142.19^\circ}$ V; el subcircuito ideal de ngspice da el mismo resultado. El PSpice del libro da $91.12\angle 37.92^\circ$ V porque su transformador «ideal» tiene $k = 0.99999$ e inductancias finitas; la comprobación por lazos del propio libro da el valor exacto.

![Figura 13.56: fuente de 120∠30° V con el + arriba; arriba, un resistor de 80 Ω y un capacitor de −j40 Ω hasta el terminal superior del primario de un transformador ideal 4:1. El punto del primario está arriba y el del secundario abajo; V1 y V2 tienen el + arriba. Los terminales inferiores de los dos devanados están unidos y bajan por un resistor de 20 Ω a la línea inferior. Del terminal superior del secundario, un resistor de 6 Ω y una bobina de j10 Ω en serie bajan a la línea inferior.](img/cap13/fig-13-56.png)

??? example "Código del ejemplo 13.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_14.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_14.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_14.m"
        ```

*Libro: sección 13.8, figuras 13.51–13.58, ejemplos 13.13 y 13.14, pp. 586–591.*

## 13.9 Aplicaciones

Los transformadores son de los equipos más grandes, pesados y costosos de un circuito, y también de las máquinas más eficientes (el libro da un 95 % como valor común, que puede llegar al 99 %).
El libro destaca tres usos: aislar, acoplar impedancias y distribuir la energía.

### 13.9.1 El transformador como dispositivo de aislamiento

Dos circuitos están **aislados eléctricamente** si no hay ninguna conexión conductora entre ellos; el transformador de dos devanados lleva energía de uno a otro sólo a través del campo magnético.
El libro da tres usos:

- entre la red y un **rectificador** (figura 13.59), para adaptar la tensión y para que el equipo electrónico no quede conectado a la red, lo que reduce el riesgo de choque eléctrico;
- entre dos **etapas de un amplificador** (figura 13.60), para que la polarización de cd de una no se transmita a la otra: sólo pasa la señal de ca;
- para **medir** la tensión de una línea de 13.2 kV con un voltímetro común (figura 13.61): el transformador reduce la tensión a un nivel seguro y aísla el instrumento; la lectura se multiplica después por la relación de vueltas.

En las redes de potencia, este último uso es el de los **transformadores de medición** (de tensión y de corriente), que alimentan los medidores y los relés de protección con 110 V o 5 A (o 1 A) nominales, aislados de la alta tensión (son valores nominales habituales, citados como referencia).

- Ejemplo 13.15 (p. 593): en la figura 13.62, una fuente de 12 V de cd y otra de 120 V de ca alimentan el primario de un transformador 3:1; por superposición, la cd no induce nada ($v_{L1} = 0$) y la ca llega como $120/3 = 40$ V (el libro toma los 120 V sobre el primario, sin caída en $R_s$): el transformador deja pasar sólo la componente alterna.
- Problema de práctica 13.15: para llevar 13.2 kV a 120 V se necesita una relación $13\,200/120 = 110$.

![Figura 13.62: en el primario, una fuente de 120 V de ca, con el + arriba, en serie con una batería de 12 V de cd, con el + arriba, y un resistor Rs, alimentan un transformador 3:1 con núcleo; el secundario alimenta una carga RL = 5 kΩ.](img/cap13/fig-13-62.png)

??? example "Código del ejemplo 13.15"

    === "Python"

        ```python title="ejemplo_13_15.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_15.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_15.m"
        ```

!!! warning "Errata del libro"
    Pie de la figura de la p. 593, dice «Figura 13.93»; debe decir «Figura 13.63», porque es la figura que cita el texto del ejemplo 13.15 (la 13.93 es la del problema 13.24).

### 13.9.2 El transformador como dispositivo de acoplamiento

La máxima transferencia de potencia del capítulo 11 requiere una carga igual a la resistencia de la fuente, pero las dos suelen estar fijas.
Un transformador ideal intercalado (figura 13.64 del libro) hace que la fuente vea $R_L/n^2$, y basta elegir $n$ para que

$$
R_s = \frac{R_L}{n^2}
\tag{13.73}
$$

Si $R_s > R_L$ se necesita un reductor ($n < 1$); si $R_s < R_L$, un elevador.
El ejemplo clásico es un altavoz de pocos ohms conectado a un amplificador de salida de alta impedancia.

- Ejemplo 13.16 (p. 594): para acoplar un altavoz de 12 Ω a un amplificador de impedancia de Thevenin 192 Ω, $n^2 = 12/192 = 1/16$ y $n = 0.25$; sin transformador el altavoz recibe $12\,V_{\text{Th}}^2/204^2 = 288\,\mu\text{W}$ por cada volt al cuadrado de $V_{\text{Th}}$, y con él, $V_{\text{Th}}^2/(4 \cdot 192) = 1302\,\mu\text{W}$ por volt al cuadrado, el máximo posible.

![Figura 13.65: un bloque «circuito amplificador» alimenta el primario de un transformador ideal 1:n con núcleo, y el secundario alimenta un altavoz.](img/cap13/fig-13-65.png)

??? example "Código del ejemplo 13.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_16.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_16.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_16.m"
        ```

Como se vio en el capítulo 11, las redes de potencia **no** trabajan adaptadas: una carga que tomara la máxima potencia disiparía en la red tanto como recibe.
El acoplamiento de impedancias es una herramienta de la electrónica y las comunicaciones.

### 13.9.3 Distribución de potencia

La energía eléctrica recorre tres etapas: se genera, se transmite y se distribuye.
Los generadores producen a tensiones del orden de 18 kV (el valor que da el libro); transformadores trifásicos **elevadores** llevan esa tensión a la de transmisión, y en las subestaciones transformadores **reductores** la bajan, en etapas, hasta la de distribución y finalmente a la de los usuarios (figura 13.67 del libro).

La razón es la de la sección 13.5: para transmitir la misma potencia, una tensión diez veces mayor implica una corriente diez veces menor y pérdidas $I^2R$ cien veces menores.
El libro lo muestra con 100 kVA: a 1000 V se necesitan 100 A, y a 10 000 V, 10 A.
La cd no admite un cambio de nivel tan simple, y por eso las redes se construyeron en ca.
El libro da como referencia 120/240 V para los usuarios residenciales y tensiones como 460/208 V para los industriales en los Estados Unidos; en la Argentina, como valor de referencia, los usuarios reciben 220/380 V.

- Ejemplo 13.17 (p. 596): un transformador de distribución de 2 400/240 V con 72 vueltas en el secundario tiene $72 \times 2400/240 = 720$ vueltas en el primario; con una carga de ocho lámparas de 100 W, una cocina de 15 kW y 350 W de un televisor (16 150 W en total, cargas resistivas), la corriente del primario es $16\,150/2400 = 6.729$ A.
- Problema de práctica 13.17: con doce lámparas de 60 W, el televisor y un acondicionador de 4.5 kW, la carga es de 5570 W y la corriente del primario, 2.321 A.

![Figura 13.68: transformador de distribución con 2 400 V en el primario, por el que entra la corriente Ip, y un secundario con toma central a tierra, de 120 V por mitad. El televisor se conecta entre el conductor superior y el central, las ocho lámparas entre el central y el inferior, y la cocina (estufa en el libro) entre los dos extremos, a 240 V.](img/cap13/fig-13-68.png)

??? example "Código del ejemplo 13.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_17.cir"
        ```

    === "Python"

        ```python title="ejemplo_13_17.py"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_13_17.m"
        --8<-- "docs/apuntes/src/cap13/ejemplo_13_17.m"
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

Los más cercanos a los ejemplos originales de estos apuntes: el 13.38 y el 13.39 (transformador con su impedancia referida a un lado, como el ejemplo de la impedancia de cortocircuito); el 13.37 y el 13.89 a 13.91 (relaciones de vueltas y corrientes nominales); el 13.67 (autotransformador reductor con una carga en kVA); el 13.72, el 13.75 y el 13.76 (bancos trifásicos; el 13.76 con un alimentador entre el transformador y la carga, como el ejemplo de 132 kV); el 13.77 (transformador de poste alimentado desde una red de 13.2 kV); y el 13.26 (efecto de cambiar un punto).

Las preguntas de repaso de la p. 598 sirven como autoevaluación rápida.
