# Capítulo 10: Análisis senoidal en estado estable

El capítulo 9 dejó dos herramientas: el fasor, que representa una senoide por su amplitud y su fase, y la impedancia, que relaciona el fasor de tensión de un elemento con el de su corriente.
Con ellas, las leyes de Kirchhoff valen en el dominio frecuencial igual que en cd (también llamada corriente continua).
Este capítulo extrae la consecuencia: **todos los métodos de análisis de los capítulos 3 y 4** (análisis nodal, análisis de lazo, superposición, transformación de fuentes, equivalentes de Thevenin y Norton) se aplican sin cambios a un circuito de ca en estado estable senoidal, con la única diferencia de que los coeficientes y las incógnitas son números complejos.
El libro lo muestra con ejemplos, agrega los circuitos con amplificadores operacionales, explica cómo resolver estos problemas con PSpice y termina con dos aplicaciones: el multiplicador de capacitancia y el oscilador de puente de Wien.

Para el análisis de redes eléctricas de potencia, éste es el capítulo donde la teoría de circuitos se convierte en el modelo de la red.
El análisis nodal con fasores, escrito en forma matricial, es exactamente $\mathbf{Y}_{\text{bus}}\mathbf{V} = \mathbf{I}$: la matriz de admitancias de barra que usan todos los programas de flujo de potencia, de cortocircuito y de optimización de topología.
Su inversa, la matriz de impedancias de barra, contiene en su diagonal el **equivalente de Thevenin** de la red vista desde cada barra, que es lo que define el nivel de cortocircuito de esa barra.
La **transformación de fuentes** es la que permite escribir un generador (una fuerza electromotriz detrás de una reactancia) como una inyección de corriente en su barra.
La **superposición** explica por qué las armónicas de una red se calculan con un circuito fasorial por cada frecuencia.
Los ejemplos originales de estos apuntes usan una misma red de tres barras de 132 kV, para que cada método se vea aplicado al mismo objeto; los valores son de pico, como en el libro y en el capítulo 9.

## Objetivos

Al terminar el capítulo se puede:

- seguir los tres pasos del análisis de ca: pasar al dominio frecuencial, resolver con una técnica de circuitos y volver al dominio del tiempo;
- escribir y resolver las ecuaciones nodales de un circuito de ca, con supernodos y fuentes dependientes, y formar la matriz de admitancias por inspección;
- escribir y resolver las ecuaciones de lazo de un circuito de ca plano, con superlazos;
- aplicar la superposición a fuentes de una misma frecuencia y, sobre todo, a fuentes de frecuencias distintas, sumando las respuestas en el dominio del tiempo;
- transformar una fuente de tensión con impedancia en serie en una fuente de corriente con la misma impedancia en paralelo, y al revés;
- obtener los equivalentes de Thevenin y de Norton de un circuito de ca, también con fuentes dependientes;
- analizar circuitos de ca con amplificadores operacionales ideales usando impedancias;
- resolver un circuito de ca de una sola frecuencia con PSpice (o ngspice) y validar el resultado;
- explicar el multiplicador de capacitancia y las condiciones de oscilación de Barkhausen, y diseñar un oscilador de puente de Wien;
- en una red de potencia, formar la matriz $\mathbf{Y}_{\text{bus}}$, convertir un generador en inyección de corriente, calcular el equivalente de Thevenin y la corriente de cortocircuito de una barra, y estimar la tensión armónica que produce una carga no lineal.

## 10.1 Introducción

### Tres pasos

El análisis de un circuito de ca en estado estable se organiza siempre igual:

1. **Pasar al dominio frecuencial**: cada fuente senoidal se reemplaza por su fasor (en coseno, como en el capítulo 9) y cada *R*, *L* y *C* por su impedancia a la frecuencia de las fuentes.
2. **Resolver el circuito fasorial** con cualquiera de las técnicas de cd: análisis nodal, de lazo, superposición, transformaciones, Thevenin o Norton.
3. **Volver al dominio del tiempo**: cada fasor de resultado se convierte en un coseno con su módulo como amplitud y su ángulo como fase.

Si el enunciado ya viene con impedancias y fasores (como muchos ejemplos del libro y casi todos los datos de una red), el paso 1 no es necesario, y a menudo tampoco el 3: en una red de potencia el resultado que interesa es el fasor mismo.

```mermaid
flowchart LR
    A["Circuito en el tiempo<br/>v(t), i(t), R, L, C"] -->|"1. fasores e<br/>impedancias"| B["Circuito fasorial<br/>V, I, Z"]
    B -->|"2. nodos, lazos,<br/>superposición,<br/>Thevenin, Norton"| C["Fasores de<br/>la respuesta"]
    C -->|"3. Re(V e^jωt)"| D["Respuesta de<br/>estado estable"]
```

### Por qué conviene el dominio frecuencial

En el dominio del tiempo, cada inductor y cada capacitor aporta una derivada, y las leyes de Kirchhoff dan ecuaciones diferenciales.
El caso más simple lo muestra: una fuente $v_s = V_m\cos(\omega t + \phi)$ que alimenta un resistor $R$ en serie con un inductor $L$ cumple, por la LTK,

$$
L\,\frac{di}{dt} + R\,i = V_m\cos(\omega t + \phi)
$$

Para hallar la respuesta de estado estable en el tiempo se propone $i = A\cos\omega t + B\operatorname{sen}\omega t$, se deriva, se sustituye y se igualan por separado los coeficientes de $\cos\omega t$ y de $\operatorname{sen}\omega t$: dos ecuaciones reales para $A$ y $B$, y después una conversión a amplitud y fase.
Con fasores, la corriente se escribe $i = \operatorname{Re}(\mathbf{I}e^{j\omega t})$ y la fuente $v_s = \operatorname{Re}(\mathbf{V}_s e^{j\omega t})$, con $\mathbf{V}_s = V_m\angle\phi$.
Como derivar $e^{j\omega t}$ equivale a multiplicarlo por $j\omega$, el factor $e^{j\omega t}$ aparece en todos los términos y se cancela:

$$
j\omega L\,\mathbf{I} + R\,\mathbf{I} = \mathbf{V}_s
\qquad\Rightarrow\qquad
\mathbf{I} = \frac{\mathbf{V}_s}{R + j\omega L}
$$

La ecuación diferencial se convirtió en una ecuación algebraica, y su solución es una división de números complejos.
En un circuito con $n$ nodos ocurre lo mismo con cada ecuación: en lugar de un sistema de ecuaciones diferenciales acopladas queda un sistema de $n$ ecuaciones algebraicas lineales con coeficientes complejos, que se resuelve con los métodos de cd.

El reemplazo es válido bajo cuatro condiciones, que son las del capítulo 9:

- el circuito es **lineal** (resistores, inductores, capacitores, fuentes dependientes lineales y amplificadores operacionales en su zona lineal);
- las fuentes independientes son **senoidales**, y todas las que se tratan juntas tienen la **misma frecuencia**;
- interesa el **estado estable**, es decir, el circuito lleva conectado el tiempo suficiente para que la respuesta natural se haya extinguido;
- el circuito es estable, de modo que esa respuesta natural efectivamente se extingue (lo son los circuitos pasivos con resistencia; con fuentes dependientes o amplificadores puede no serlo, como muestra el oscilador de la sección 10.9).

### Qué cambia y qué no respecto de cd

Las leyes de Kirchhoff, la ley de Ohm fasorial, los divisores, la combinación serie y paralelo y la linealidad son las mismas; por eso las técnicas también lo son.
Lo que cambia es la aritmética: cada ecuación tiene coeficientes complejos, y un sistema de $n$ ecuaciones complejas equivale a $2n$ ecuaciones reales.
A mano, conviene la forma rectangular para sumar y la polar para multiplicar y dividir; con más de dos incógnitas, lo razonable es escribir el sistema en forma matricial y resolverlo con una computadora (NumPy, Octave, MATLAB), que trabaja con complejos de manera nativa.

Dos advertencias válidas para todo el capítulo:

- el método sólo da la respuesta **de estado estable**, la que queda cuando el transitorio se extinguió; las condiciones iniciales no intervienen;
- un circuito fasorial vale para **una sola frecuencia**; si hay fuentes de frecuencias distintas, hay que resolver un circuito por frecuencia (sección 10.4).

Tres errores típicos al pasar al dominio frecuencial, que reaparecen en los ejemplos del capítulo:

- dejar una fuente en seno: $\operatorname{sen}(\omega t + \theta) = \cos(\omega t + \theta - 90^\circ)$, así que su fasor lleva el ángulo $\theta - 90^\circ$ (ejemplos 10.6 y 10.13);
- equivocar el signo de la reactancia capacitiva: $1/(j\omega C) = -j/(\omega C)$, y a la inversa $1/(-jX) = +j/X$ (la admitancia de un capacitor es $+j\omega C$);
- tomar el ángulo de un complejo con parte real negativa como $\tan^{-1}(b/a)$ sin corregir el cuadrante: a $-13.2 - j4.4$ le corresponden $-161.57^\circ$, no $18.43^\circ$ (ejemplo 10.1).

*Libro: sección 10.1, p. 414.*

## 10.2 Análisis nodal

### La LCK con admitancias

El análisis nodal se apoya en la LCK, que en la sección 9.6 se mostró válida para fasores.
El procedimiento es el del capítulo 3: se elige un nodo de referencia, se nombran las tensiones de los demás nodos, y en cada uno se iguala a cero la suma de las corrientes que salen, cada una escrita como (diferencia de tensiones) / (impedancia de la rama).
Con admitancias, $\mathbf{Y} = 1/\mathbf{Z}$, cada término es un producto y la ecuación del nodo $k$ queda

$$
\sum_{m} \mathbf{Y}_{km}\,(\mathbf{V}_k - \mathbf{V}_m) + \mathbf{Y}_{k0}\,\mathbf{V}_k = \mathbf{I}_k
$$

donde $\mathbf{Y}_{km}$ es la admitancia de la rama entre los nodos $k$ y $m$, $\mathbf{Y}_{k0}$ la admitancia total entre $k$ y la referencia, e $\mathbf{I}_k$ la suma de las corrientes de las fuentes de corriente que **entran** al nodo.

El lado izquierdo reúne lo que sale del nodo por las ramas pasivas y el derecho lo que las fuentes le entregan.
La convención de signos es la que evita errores: en la ecuación del nodo $k$, la tensión $\mathbf{V}_k$ aparece siempre primero en cada diferencia, porque la corriente que **sale** de $k$ hacia $m$ es $(\mathbf{V}_k - \mathbf{V}_m)/\mathbf{Z}_{km}$.
Las admitancias de los tres elementos son $1/R$ para un resistor, $1/(j\omega L) = -j/(\omega L)$ para un inductor y $j\omega C$ para un capacitor.

### La matriz de admitancias por inspección

Al agrupar la ecuación del nodo $k$ por incógnitas, queda

$$
\Bigl(\mathbf{Y}_{k0} + \sum_{m} \mathbf{Y}_{km}\Bigr)\mathbf{V}_k - \sum_{m} \mathbf{Y}_{km}\,\mathbf{V}_m = \mathbf{I}_k
$$

El coeficiente de la tensión del propio nodo es la suma de todas las admitancias que llegan a él, y el coeficiente de la tensión de cada vecino es la admitancia de la rama que los une, con signo menos.
La rama entre $k$ y $m$ aparece con la misma admitancia en la ecuación de $k$ (como coeficiente de $\mathbf{V}_m$) y en la de $m$ (como coeficiente de $\mathbf{V}_k$): de ahí la simetría.

Si el circuito sólo tiene fuentes de corriente independientes, las ecuaciones de todos los nodos se escriben entonces de una vez como

$$
\mathbf{Y}\,\mathbf{V} = \mathbf{I}
$$

con una matriz que se forma por inspección del circuito, igual que la matriz de conductancias del capítulo 3:

- el elemento diagonal $Y_{kk}$ es la **suma de todas las admitancias conectadas al nodo** $k$, incluidas las que van a la referencia;
- el elemento fuera de la diagonal $Y_{km}$ es **menos la admitancia** de la rama entre $k$ y $m$ (cero si no hay rama);
- el vector $\mathbf{I}$ tiene la corriente que las fuentes inyectan en cada nodo.

Sin fuentes dependientes la matriz es **simétrica** ($Y_{km} = Y_{mk}$), pero, a diferencia de la de cd, sus elementos son complejos.
En una red de potencia esta matriz se llama $\mathbf{Y}_{\text{bus}}$, y su estructura refleja la topología: una línea entre las barras $k$ y $m$ aparece sólo en cuatro elementos ($Y_{kk}$, $Y_{mm}$, $Y_{km}$, $Y_{mk}$), y como cada barra se conecta con pocas otras, la matriz es casi toda ceros (dispersa).

### Fuentes de tensión, supernodos y fuentes dependientes

Las situaciones especiales son las del capítulo 3:

- una fuente de tensión entre un nodo y la referencia **fija** la tensión de ese nodo, que deja de ser incógnita; sus términos pasan al lado derecho de las ecuaciones de los nodos vecinos;
- una fuente de tensión entre dos nodos que no son la referencia forma un **supernodo**: se escribe una sola LCK para la región que encierra a los dos nodos, y la ecuación de la fuente, $\mathbf{V}_1 - \mathbf{V}_2 = \mathbf{V}_s$, completa el sistema;
- una fuente dependiente se escribe primero como si fuera independiente y después se expresa su variable de control en función de las tensiones de nodo; sus términos van a la matriz, que deja de ser simétrica.

Una fuente de tensión **con una impedancia en serie** no necesita supernodo: la corriente de esa rama es $(\mathbf{V}_k - \mathbf{V}_s)/\mathbf{Z}_s$, y el término conocido $\mathbf{V}_s/\mathbf{Z}_s$ pasa al lado derecho como si fuera una fuente de corriente que entra al nodo.
Es la transformación de fuentes de la sección 10.5 aplicada de manera implícita, y es la forma en que entra un generador en la ecuación de su barra.

El supernodo es necesario porque la corriente de una fuente de tensión ideal no se puede escribir con la ley de Ohm: la fuente impone su tensión y conduce la corriente que el resto del circuito le pida.
La LCK de un solo nodo tendría esa corriente como incógnita adicional; al encerrar los dos nodos en una región, la corriente de la fuente entra por un lado y sale por el otro y no aparece en la suma.
Lo mismo ocurre con cualquier elemento en paralelo con la fuente: queda dentro de la región y no interviene en su LCK.

### Procedimiento y resolución a mano

El análisis nodal de un circuito de ca sigue siempre los mismos pasos:

1. pasar al dominio frecuencial (si el circuito está dado en el tiempo) y elegir la referencia, por lo general el nodo con más ramas o el borne negativo de una fuente de tensión;
2. rotular las tensiones de los demás nodos y descartar como incógnitas las que fija una fuente de tensión conectada a la referencia;
3. escribir la LCK de cada nodo restante (o de cada supernodo, más la ecuación de su fuente);
4. expresar la variable de control de cada fuente dependiente con las tensiones de nodo;
5. ordenar el sistema, resolverlo y calcular lo pedido con la ley de Ohm;
6. volver al tiempo si el enunciado lo pide.

Dos recursos acortan el trabajo a mano.
El primero es multiplicar cada ecuación por un factor que elimine los denominadores: una ecuación con las impedancias $10$, $-j2.5$ y $j4\,\Omega$ se multiplica por 20, porque $20/(-j2.5) = j8$ y $20/(j4) = -j5$.
El segundo es la regla de Cramer para dos incógnitas, que el libro usa en casi todos los ejemplos: el sistema

$$
\begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \end{bmatrix}
=
\begin{bmatrix} b_1 \\ b_2 \end{bmatrix}
$$

tiene la solución

$$
\Delta = a_{11}a_{22} - a_{12}a_{21},
\qquad
\mathbf{V}_1 = \frac{b_1a_{22} - a_{12}b_2}{\Delta},
\qquad
\mathbf{V}_2 = \frac{a_{11}b_2 - b_1a_{21}}{\Delta}
$$

con todos los productos entre complejos.
Los productos y las sumas de los determinantes se hacen en forma rectangular, y sólo el cociente final se pasa a polar.
Con tres incógnitas o más, los determinantes de complejos son largos y propensos a errores, y conviene la computadora.

Los ejemplos 10.1 (una fuente controlada por corriente que vuelve asimétrica la matriz) y 10.2 (un supernodo) del libro se desarrollan a continuación; con sus problemas de práctica, están resueltos también con SPICE, Python y Octave en la [página de ejercicios del capítulo](../exercises/sadiku-cap10.md), con la misma notación de estos apuntes.

### Ejemplo 10.1 del libro: una fuente controlada por corriente

Se pide la corriente $i_x$ del capacitor en el circuito de la figura 10.1, alimentado con $20\cos 4t$ V y con una fuente de corriente que depende de esa misma corriente (pp. 414–416).

![Figura 10.1: a la izquierda, la fuente de 20 cos 4t V con el + arriba; un resistor de 10 Ω la une con el nodo 1, del que baja un capacitor de 0.1 F por el que circula i_x hacia abajo; un inductor de 1 H une el nodo 1 con el nodo 2, del que bajan una fuente de corriente controlada 2i_x, con la flecha hacia arriba, y un inductor de 0.5 H; la línea inferior es la referencia.](img/cap10/fig-10-01.png)

*Paso 1: el circuito fasorial.*
La fuente fija $\omega = 4$ rad/s, y con ella cada elemento pasa a su impedancia:

$$
\begin{aligned}
20\cos 4t\ \text{V} &\;\to\; 20\angle 0^\circ\ \text{V} \\
1\ \text{H} &\;\to\; j\omega L = j4\,\Omega \\
0.5\ \text{H} &\;\to\; j\omega L = j2\,\Omega \\
0.1\ \text{F} &\;\to\; \frac{1}{j\omega C} = \frac{1}{j0.4} = -j2.5\,\Omega
\end{aligned}
$$

La referencia es la línea inferior y las incógnitas son $\mathbf{V}_1$ y $\mathbf{V}_2$; el nodo de la fuente no es incógnita, porque la fuente lo fija en $20\angle 0^\circ$ V.
La variable de control es la corriente que baja por el capacitor, que se escribe con la tensión de su nodo:

$$
\mathbf{I}_x = \frac{\mathbf{V}_1}{-j2.5} = j0.4\,\mathbf{V}_1
$$

*Paso 2: las ecuaciones nodales.*
En el nodo 1 salen tres corrientes, hacia la fuente por el resistor, hacia la referencia por el capacitor y hacia el nodo 2 por el inductor:

$$
\frac{\mathbf{V}_1 - 20}{10} + \frac{\mathbf{V}_1}{-j2.5} + \frac{\mathbf{V}_1 - \mathbf{V}_2}{j4} = 0
$$

Con las admitancias $0.1$, $j0.4$ y $-j0.25$ S, y el término conocido $20/10 = 2$ A a la derecha,

$$
(0.1 + j0.15)\,\mathbf{V}_1 + j0.25\,\mathbf{V}_2 = 2
$$

En el nodo 2 salen la corriente del inductor de $j4\,\Omega$ hacia el nodo 1 y la del inductor de $j2\,\Omega$ hacia la referencia, y entra la de la fuente controlada, $2\mathbf{I}_x = j0.8\,\mathbf{V}_1$:

$$
\frac{\mathbf{V}_2 - \mathbf{V}_1}{j4} + \frac{\mathbf{V}_2}{j2} = j0.8\,\mathbf{V}_1
\qquad\Rightarrow\qquad
-j0.55\,\mathbf{V}_1 - j0.75\,\mathbf{V}_2 = 0
$$

En forma matricial,

$$
\begin{bmatrix} 0.1 + j0.15 & j0.25 \\ -j0.55 & -j0.75 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \end{bmatrix}
=
\begin{bmatrix} 2 \\ 0 \end{bmatrix}
$$

Sin la fuente controlada, los dos elementos fuera de la diagonal serían $j0.25$ S (menos la admitancia $-j0.25$ S del inductor que une los nodos).
La fuente agrega $-j0.8$ S sólo en la fila del nodo 2, y la matriz deja de ser simétrica.
Al multiplicar la primera ecuación por 10 y dividir la segunda por $-j0.05$ quedan las formas del libro:

$$
(1 + j1.5)\,\mathbf{V}_1 + j2.5\,\mathbf{V}_2 = 20,
\qquad
11\,\mathbf{V}_1 + 15\,\mathbf{V}_2 = 0
$$

*Solución.*
De la segunda ecuación, $\mathbf{V}_2 = -\tfrac{11}{15}\mathbf{V}_1$; al sustituir en la primera, el coeficiente de $\mathbf{V}_1$ es $1 + j1.5 - j2.5 \cdot \tfrac{11}{15} = 1 - j\tfrac{1}{3}$, y

$$
\mathbf{V}_1 = \frac{20}{1 - j\tfrac{1}{3}} = \frac{60}{3 - j} = 18 + j6 = 18.97\angle 18.43^\circ\,\text{V}
$$

$$
\mathbf{V}_2 = -\tfrac{11}{15}(18 + j6) = -13.2 - j4.4 = 13.91\angle{-161.57^\circ}\,\text{V}
$$

El libro llega a los mismos valores con la regla de Cramer: $\Delta = 15(1 + j1.5) - 11(j2.5) = 15 - j5$, $\Delta_1 = 300$ y $\Delta_2 = -220$.
La corriente pedida es

$$
\mathbf{I}_x = j0.4\,(18 + j6) = -2.4 + j7.2 = 7.59\angle 108.43^\circ\,\text{A}
$$

*Paso 3: vuelta al tiempo.*
El fasor se convierte en un coseno de la frecuencia de la fuente:

$$
i_x(t) = 7.59\cos(4t + 108.43^\circ)\,\text{A}
$$

*Verificación.*
Con los fasores obtenidos se calculan las corrientes de las ramas y se comprueba la LCK en cada nodo.
La fuente entrega $(20 - \mathbf{V}_1)/10 = 0.2 - j0.6$ A; por el inductor de $j4\,\Omega$ circulan $(\mathbf{V}_1 - \mathbf{V}_2)/(j4) = 2.6 - j7.8$ A hacia el nodo 2, y por el de $j2\,\Omega$ bajan $\mathbf{V}_2/(j2) = -2.2 + j6.6$ A.
En el nodo 1, $\mathbf{I}_x$ más la corriente del inductor suman $(-2.4 + j7.2) + (2.6 - j7.8) = 0.2 - j0.6$ A, lo que entrega la fuente.
En el nodo 2, la fuente controlada y el inductor aportan $2(-2.4 + j7.2) + (2.6 - j7.8) = -2.2 + j6.6$ A, lo que baja por el inductor de $j2\,\Omega$.

El balance de potencia compleja, con $\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^*$ para fasores de pico (capítulo 11), cierra de manera independiente:

| Elemento | Potencia compleja (VA) |
|:--|:--|
| Fuente de 20 V (entrega) | $\tfrac{1}{2} \cdot 20 \cdot (0.2 - j0.6)^* = 2 + j6$ |
| Fuente controlada (entrega) | $\tfrac{1}{2}\mathbf{V}_2\,(2\mathbf{I}_x)^* = j105.6$ |
| Resistor de 10 Ω (absorbe) | $\tfrac{1}{2} \cdot 10 \cdot 0.4 = 2$ |
| Capacitor (absorbe) | $-j\tfrac{1}{2} \cdot 2.5 \cdot 57.6 = -j72$ |
| Inductor de $j4\,\Omega$ (absorbe) | $j\tfrac{1}{2} \cdot 4 \cdot 67.6 = j135.2$ |
| Inductor de $j2\,\Omega$ (absorbe) | $j\tfrac{1}{2} \cdot 2 \cdot 48.4 = j48.4$ |

Las fuentes entregan $2 + j111.6$ VA y los elementos pasivos absorben $2 + j(-72 + 135.2 + 48.4) = 2 + j111.6$ VA.
La fuente independiente aporta toda la potencia activa, 2 W, que se disipa en el único resistor; la fuente controlada sólo intercambia potencia reactiva.

??? example "Código del ejemplo 10.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_1.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_1.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_1.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 10.1, p. 415, dice $\mathbf{V}_2 = 13.91\angle 198.3^\circ$ V; debe decir $13.91\angle 198.43^\circ$ V, es decir $13.91\angle{-161.57^\circ}$ V, porque $\mathbf{V}_2 = -220/(15 - j5)$ tiene el ángulo de $15 - j5$ ($-18.43^\circ$) cambiado de signo y corrido $180^\circ$ por el signo menos.

$\mathbf{I}_x$ y la respuesta final no dependen de $\mathbf{V}_2$ y son correctos.

#### Problema de práctica 10.1: una fuente en seno y una fuente de tensión dependiente

Se piden $v_1$ y $v_2$ en el circuito de la figura 10.3, con el análisis nodal (p. 416).
Respuesta del libro: $v_1(t) = 11.32\operatorname{sen}(2t + 60.01^\circ)$ V y $v_2(t) = 33.02\operatorname{sen}(2t + 57.12^\circ)$ V.

![Figura 10.3: a la izquierda, una fuente de corriente de 10 sen 2t A con la flecha hacia arriba que entra al nodo v1; del nodo v1 baja un resistor de 2 Ω con la tensión vx (+ arriba); un capacitor de 0.2 F une v1 con el nodo v2, del que baja un inductor de 2 H; de v2, un resistor de 4 Ω llega al borne + de una fuente de tensión dependiente 3vx, a la derecha; la línea inferior es la referencia.](img/cap10/fig-10-03.png)

*Planteo.*
La fuente fija $\omega = 2$ rad/s.
Con la referencia coseno, $10\operatorname{sen}2t = 10\cos(2t - 90^\circ)$, y el fasor de la fuente es $10\angle{-90^\circ} = -j10$ A; el capacitor es $1/(j\omega C) = 1/(j0.4) = -j2.5\,\Omega$ y el inductor, $j\omega L = j4\,\Omega$.
La tensión de control es la del resistor de 2 Ω, que está entre el nodo 1 y la referencia: $\mathbf{V}_x = \mathbf{V}_1$.
La fuente dependiente fija la tensión de su borne en $3\mathbf{V}_1$, de modo que la corriente del resistor de 4 Ω se escribe con las tensiones de nodo, y las incógnitas son $\mathbf{V}_1$ y $\mathbf{V}_2$.

*Ecuaciones.*
En el nodo 1 entra la corriente de la fuente y salen la del resistor de 2 Ω y la del capacitor:

$$
-j10 = \frac{\mathbf{V}_1}{2} + \frac{\mathbf{V}_1 - \mathbf{V}_2}{-j2.5}
\qquad\Rightarrow\qquad
(0.5 + j0.4)\,\mathbf{V}_1 - j0.4\,\mathbf{V}_2 = -j10
$$

En el nodo 2 salen la corriente del capacitor hacia el nodo 1, la del inductor y la del resistor de 4 Ω hacia la fuente dependiente:

$$
\frac{\mathbf{V}_2 - \mathbf{V}_1}{-j2.5} + \frac{\mathbf{V}_2}{j4} + \frac{\mathbf{V}_2 - 3\mathbf{V}_1}{4} = 0
\qquad\Rightarrow\qquad
-(0.75 + j0.4)\,\mathbf{V}_1 + (0.25 + j0.15)\,\mathbf{V}_2 = 0
$$

La fuente dependiente agrega $-0.75$ S fuera de la diagonal, sólo en la fila del nodo 2, y la matriz deja de ser simétrica.

*Solución.*
De la segunda ecuación, $\mathbf{V}_2 = \dfrac{0.75 + j0.4}{0.25 + j0.15}\,\mathbf{V}_1 = (2.9118 - j0.1471)\,\mathbf{V}_1$; al sustituir en la primera, el coeficiente de $\mathbf{V}_1$ es $0.5 + j0.4 - j0.4\,(2.9118 - j0.1471) = 0.4412 - j0.7647$, y

$$
\mathbf{V}_1 = \frac{-j10}{0.4412 - j0.7647} = 9.8113 - j5.6604 = 11.327\angle{-29.98^\circ}\,\text{V},
\qquad
\mathbf{V}_2 = 27.7358 - j17.9245 = 33.024\angle{-32.87^\circ}\,\text{V}
$$

En el tiempo, con $\cos(\theta) = \operatorname{sen}(\theta + 90^\circ)$,

$$
v_1(t) = 11.33\operatorname{sen}(2t + 60.02^\circ)\,\text{V},
\qquad
v_2(t) = 33.02\operatorname{sen}(2t + 57.13^\circ)\,\text{V}
$$

(el libro escribe 11.32 V, $60.01^\circ$ y $57.12^\circ$; la diferencia está en la última cifra).

*Verificación.*
En el nodo 1, el resistor de 2 Ω lleva $\mathbf{V}_1/2 = 4.9057 - j2.8302$ A y el capacitor, $(\mathbf{V}_1 - \mathbf{V}_2)/(-j2.5) = -4.9057 - j7.1698$ A: suman $-j10$ A, la corriente de la fuente.
En el nodo 2, esa corriente del capacitor es la suma de la del inductor, $\mathbf{V}_2/(j4) = -4.4811 - j6.9340$ A, y la del resistor de 4 Ω, $(\mathbf{V}_2 - 3\mathbf{V}_1)/4 = -0.4245 - j0.2358$ A.
El balance de potencia compleja ($\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^*$) cierra: la fuente de corriente entrega $28.30 + j49.06$ VA y la dependiente, $4.25 - j7.08$ VA, en total $32.55 + j41.98$ VA; los resistores disipan $32.08 + 0.47 = 32.55$ W, y el capacitor y el inductor absorben $-j94.34$ y $j136.32$ var, que suman $j41.98$ var.

??? example "Código del problema de práctica 10.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_1.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_1.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_1.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_1.m"
        ```

### Ejemplo 10.2 del libro: un supernodo

Se piden las tensiones $\mathbf{V}_1$ y $\mathbf{V}_2$ del circuito de la figura 10.4, dado ya con fasores e impedancias, que tiene una fuente de tensión entre los dos nodos (pp. 416–417).

![Figura 10.4: a la izquierda, una fuente de corriente de 3∠0° A con la flecha hacia arriba alimenta el nodo 1 (V1), del que baja un capacitor de −j3 Ω; un resistor de 4 Ω une los nodos 1 y 2, y por arriba una fuente de 10∠45° V, con el + del lado del nodo 1, une los mismos nodos; del nodo 2 (V2) bajan un inductor de j6 Ω y un resistor de 12 Ω hasta la referencia.](img/cap10/fig-10-04.png)

*Planteo.*
El circuito ya está en el dominio frecuencial, así que el paso 1 no hace falta, y como se piden fasores tampoco el 3.
La fuente de $10\angle 45^\circ$ V une dos nodos que no son la referencia: su corriente no se conoce de antemano, y los nodos 1 y 2 se tratan como un supernodo.
El resistor de 4 Ω está en paralelo con la fuente, de modo que su tensión es la de la fuente y su corriente, $10\angle 45^\circ/4 = 2.5\angle 45^\circ$ A, cualquiera sea el resto del circuito; circula de un nodo al otro dentro del supernodo y no interviene en su LCK.

*Ecuaciones.*
Al supernodo entran los 3 A de la fuente de corriente y salen las corrientes de las tres ramas que lo unen con la referencia:

$$
3 = \frac{\mathbf{V}_1}{-j3} + \frac{\mathbf{V}_2}{j6} + \frac{\mathbf{V}_2}{12}
$$

Al multiplicar por 12, con $12/(-j3) = j4$ y $12/(j6) = -j2$,

$$
36 = j4\,\mathbf{V}_1 + (1 - j2)\,\mathbf{V}_2
$$

La segunda ecuación es la de la fuente, que tiene el + del lado del nodo 1:

$$
\mathbf{V}_1 = \mathbf{V}_2 + 10\angle 45^\circ
$$

*Solución.*
Al sustituir la segunda en la primera, el coeficiente de $\mathbf{V}_2$ es $j4 + 1 - j2 = 1 + j2$, y el término $j4 \cdot 10\angle 45^\circ = 40\angle 135^\circ = -28.284 + j28.284$ pasa a la izquierda:

$$
\mathbf{V}_2 = \frac{36 - 40\angle 135^\circ}{1 + j2} = \frac{64.284 - j28.284}{1 + j2} = \frac{70.23\angle{-23.75^\circ}}{2.236\angle 63.43^\circ} = 31.41\angle{-87.18^\circ}\,\text{V}
$$

En forma rectangular, $\mathbf{V}_2 = 1.543 - j31.371$ V, y con $10\angle 45^\circ = 7.071 + j7.071$ V,

$$
\mathbf{V}_1 = (1.543 - j31.371) + (7.071 + j7.071) = 8.614 - j24.299 = 25.78\angle{-70.48^\circ}\,\text{V}
$$

*Verificación.*
Las tres corrientes que salen del supernodo son $\mathbf{V}_1/(-j3) = 8.100 + j2.871$ A por el capacitor, $\mathbf{V}_2/(j6) = -5.228 - j0.257$ A por el inductor y $\mathbf{V}_2/12 = 0.129 - j2.614$ A por el resistor; su suma es $3.000 + j0.000$ A.
La LCK del nodo 1 solo da la corriente que la fuente de tensión conduce del nodo 1 al nodo 2: $3 - (8.100 + j2.871) - 2.5\angle 45^\circ = -6.868 - j4.639$ A, es decir $8.288\angle{-145.96^\circ}$ A.
Con ese valor se cumple la LCK del nodo 2: $(-6.868 - j4.639) + (1.768 + j1.768) = -5.100 - j2.871$ A, que es la suma de las corrientes del inductor y del resistor de 12 Ω.

El balance de potencia compleja ($\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^*$) también cierra.
La fuente de corriente entrega $\tfrac{1}{2}\mathbf{V}_1 \cdot 3 = 12.92 - j36.45$ VA y la de tensión, $40.68 + j7.88$ VA: en total, $53.60 - j28.57$ VA.
Los resistores disipan $\tfrac{1}{2} \cdot 4 \cdot 2.5^2 = 12.50$ W y $\tfrac{1}{2} \cdot 12 \cdot 2.6174^2 = 41.10$ W, que suman 53.60 W; el capacitor y el inductor absorben $-j110.78$ y $j82.21$ var, que suman $-j28.57$ var.
El resistor de 4 Ω no modifica $\mathbf{V}_1$ ni $\mathbf{V}_2$, pero sí la corriente y la potencia de la fuente de tensión: sin él, a la corriente que la fuente conduce del nodo 1 al 2 se le sumaría el fasor $2.5\angle 45^\circ$ A.

??? example "Código del ejemplo 10.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_2.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_2.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_2.m"
        ```

#### Problema de práctica 10.2: un supernodo con dos fuentes de tensión

Se piden $\mathbf{V}_1$ y $\mathbf{V}_2$ en el circuito de la figura 10.6, dado con fasores e impedancias (p. 417).
Respuesta del libro: $\mathbf{V}_1 = 19.36\angle 69.67^\circ$ V y $\mathbf{V}_2 = 3.376\angle 165.7^\circ$ V.

![Figura 10.6: a la izquierda, una fuente de 15∠0° V con el + arriba y un resistor de 4 Ω hasta el nodo V1, del que baja un inductor de j4 Ω; arriba, una fuente de 20∠60° V, con el + del lado de V1, une los nodos V1 y V2; del nodo V2 bajan un capacitor de −j1 Ω y un resistor de 2 Ω; la línea inferior es la referencia.](img/cap10/fig-10-06.png)

*Planteo.*
La fuente de $20\angle 60^\circ$ V une dos nodos que no son la referencia, y su corriente no se conoce: los nodos 1 y 2 forman un supernodo.
Se escriben la LCK del supernodo, que no incluye la corriente de esa fuente, y la ecuación de la propia fuente.

*Ecuaciones.*
Del supernodo salen cuatro corrientes, por el resistor de 4 Ω hacia la fuente de 15 V, por el inductor, por el capacitor y por el resistor de 2 Ω:

$$
\frac{\mathbf{V}_1 - 15}{4} + \frac{\mathbf{V}_1}{j4} + \frac{\mathbf{V}_2}{-j1} + \frac{\mathbf{V}_2}{2} = 0
\qquad\Rightarrow\qquad
(0.25 - j0.25)\,\mathbf{V}_1 + (0.5 + j)\,\mathbf{V}_2 = 3.75
$$

La fuente, con el + del lado del nodo 1, da $\mathbf{V}_1 = \mathbf{V}_2 + 20\angle 60^\circ = \mathbf{V}_2 + 10 + j17.3205$.

*Solución.*
Al sustituir, el coeficiente de $\mathbf{V}_2$ es $0.25 - j0.25 + 0.5 + j = 0.75 + j0.75$, y el término $(0.25 - j0.25)(10 + j17.3205) = 6.8301 + j1.8301$ pasa a la derecha:

$$
\mathbf{V}_2 = \frac{3.75 - 6.8301 - j1.8301}{0.75 + j0.75} = \frac{-3.0801 - j1.8301}{0.75 + j0.75} = -3.2735 + j0.8333 = 3.378\angle 165.72^\circ\,\text{V}
$$

$$
\mathbf{V}_1 = (-3.2735 + j0.8333) + (10 + j17.3205) = 6.7265 + j18.1538 = 19.36\angle 69.67^\circ\,\text{V}
$$

El libro escribe $3.376\angle 165.7^\circ$ V para $\mathbf{V}_2$; la diferencia está en la cuarta cifra.

*Verificación.*
Por el resistor de 4 Ω llegan al nodo 1 $(15 - \mathbf{V}_1)/4 = 2.0684 - j4.5385$ A y por el inductor bajan $\mathbf{V}_1/(j4) = 4.5385 - j1.6816$ A; la diferencia, $-2.4701 - j2.8568$ A, es la corriente que la fuente de 20 V conduce del nodo 1 al nodo 2.
En el nodo 2 esa corriente es la suma de las del capacitor, $\mathbf{V}_2/(-j1) = -0.8333 - j3.2735$ A, y del resistor de 2 Ω, $\mathbf{V}_2/2 = -1.6368 + j0.4167$ A: la LCK del nodo 2, que no se usó por separado, se cumple.
En potencia compleja, la fuente de 15 V entrega $15.51 + j34.04$ VA y la de 20 V, $37.09 + j7.11$ VA, en total $52.60 + j41.15$ VA; los resistores disipan $49.75 + 2.85 = 52.60$ W, y el inductor y el capacitor absorben $j46.85$ y $-j5.71$ var.

??? example "Código del problema de práctica 10.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_2.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_2.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_2.m"
        ```

### Ejemplo propio 10.1: una red de tres barras como $\mathbf{Y}_{\text{bus}}\mathbf{V} = \mathbf{I}$

Ejemplo original, con datos supuestos: la red, sus fuentes y su carga se eligieron para el ejemplo, con valores del orden de los de una red de 132 kV, y no corresponden a una red real.
La red de 50 Hz de la tabla se representa por fase (en su estrella equivalente) y con fasores de pico; los ángulos se miden respecto de la fuerza electromotriz de la red externa.
Las tres líneas usan el conductor de la sección 9.5 de los apuntes del capítulo 9, $0.12 + j0.40\,\Omega/\text{km}$, con el modelo de línea corta.

| Elemento | Conexión | Dato |
|:--|:--|:--|
| Línea 1-2 (80 km) | barras 1 y 2 | $\mathbf{Z}_{12} = 9.6 + j32\,\Omega$ |
| Línea 1-3 (120 km) | barras 1 y 3 | $\mathbf{Z}_{13} = 14.4 + j48\,\Omega$ |
| Línea 2-3 (50 km) | barras 2 y 3 | $\mathbf{Z}_{23} = 6 + j20\,\Omega$ |
| Generador | barra 1 | $\mathbf{E}_G = 112\angle 6^\circ$ kV detrás de $j25\,\Omega$ |
| Red externa | barra 3 | $\mathbf{E}_R = 108\angle 0^\circ$ kV detrás de $j8\,\Omega$ |
| Carga | barra 2 a tierra | $\mathbf{Z}_C = 200 + j60\,\Omega$ |
| Banco de capacitores | barra 2 a tierra | $\mathbf{Y}_B = j1\,\text{mS}$ |

El generador y la red externa se modelan cada uno como una fuente de tensión ideal (su fuerza electromotriz) en serie con una reactancia; la red externa representa todo lo que hay detrás de la barra 3, y su reactancia es pequeña porque esa red es «fuerte».

![Gráfica propia: diagrama unifilar de la red de tres barras. Arriba, la barra 1 a la izquierda y la barra 3 a la derecha, unidas por la línea 1-3 de 120 km y 14.4 + j48 Ω. Abajo, al centro, la barra 2, unida a la 1 por la línea de 80 km y 9.6 + j32 Ω y a la 3 por la de 50 km y 6 + j20 Ω. En la barra 1, un generador de E_G = 112∠6° kV detrás de j25 Ω; en la barra 3, una red externa de E_R = 108∠0° kV detrás de j8 Ω; en la barra 2, una carga de 200 + j60 Ω y un banco de capacitores de j1 mS. Al pie: datos supuestos, 132 kV, 50 Hz, por fase, valores de pico.](img/cap10/grafica-red-tres-barras.png)

El circuito por fase que resuelven las ecuaciones nodales es el del esquema: cada línea, un resistor y un inductor en serie; las fuentes, con su reactancia, y la carga y el banco, entre su barra y la tierra, que es el nodo de referencia 0.

![Esquema propio: circuito por fase de la red de tres barras. Los nodos 1, 2 y 3 están en una fila; la línea 1-2 (9.6 Ω y j32 Ω en serie) une 1 con 2, la línea 2-3 (6 Ω y j20 Ω) une 2 con 3 y la línea 1-3 (14.4 Ω y j48 Ω) pasa por arriba de 1 a 3. Del nodo 1 baja a la tierra el generador: la reactancia j25 Ω y la fuente E_G = 112∠6° kV con el + arriba; del nodo 3, la red externa: j8 Ω y la fuente E_R = 108∠0° kV con el + arriba. Del nodo 2 bajan en paralelo la carga, 200 Ω y j60 Ω en serie, y el banco de capacitores de j1 mS. La tierra común es el nodo 0.](img/cap10/esquema-red-tres-barras.png)

- a) Formar la matriz $\mathbf{Y}_{\text{bus}}$ y el vector de inyecciones.
- b) Resolver las tensiones de las tres barras.
- c) Calcular las corrientes de las líneas y verificar la LCK en cada barra.

*Planteo.*
Cada fuente con su reactancia se escribe en la forma de Norton: una corriente inyectada en su barra y una admitancia de la barra a tierra.
Así todas las ramas son admitancias entre dos barras o entre una barra y tierra, y las ecuaciones nodales toman la forma $\mathbf{Y}_{\text{bus}}\mathbf{V} = \mathbf{I}$, con la matriz formada por inspección.

*a) La matriz.*
Las admitancias serie de las líneas son

$$
\mathbf{y}_{12} = \frac{1}{9.6 + j32} = 8.6009 - j28.6697\,\text{mS},
\qquad
\mathbf{y}_{13} = 5.7339 - j19.1131\,\text{mS},
\qquad
\mathbf{y}_{23} = 13.7615 - j45.8716\,\text{mS}
$$

y las de las ramas a tierra son $1/(j25) = -j40\,\text{mS}$ (generador), $1/(j8) = -j125\,\text{mS}$ (red externa), $1/\mathbf{Z}_C = 4.5872 - j1.3761\,\text{mS}$ (carga) y $+j1\,\text{mS}$ (banco).
En la barra 1, la rama del generador aporta la corriente $(\mathbf{V}_1 - \mathbf{E}_G)/(j25)$; su parte $-\mathbf{E}_G/(j25)$ es conocida y pasa al lado derecho, donde actúa como una corriente inyectada

$$
\mathbf{I}_1 = \frac{\mathbf{E}_G}{j25} = \frac{112\,000\angle 6^\circ}{25\angle 90^\circ} = 4480\angle{-84^\circ}\,\text{A} = 468.29 - j4455.46\,\text{A}
$$

y lo mismo ocurre en la barra 3: $\mathbf{I}_3 = \mathbf{E}_R/(j8) = 13\,500\angle{-90^\circ}\,\text{A}$.
Con las reglas de inspección, en mS,

$$
\mathbf{Y}_{\text{bus}} =
\begin{bmatrix}
14.3349 - j87.7829 & -8.6009 + j28.6697 & -5.7339 + j19.1131 \\
-8.6009 + j28.6697 & 26.9495 - j74.9174 & -13.7615 + j45.8716 \\
-5.7339 + j19.1131 & -13.7615 + j45.8716 & 19.4954 - j189.9847
\end{bmatrix},
\qquad
\mathbf{I} =
\begin{bmatrix} 4480\angle{-84^\circ} \\ 0 \\ 13\,500\angle{-90^\circ} \end{bmatrix}\text{A}
$$

Por ejemplo, $Y_{11} = \mathbf{y}_{12} + \mathbf{y}_{13} - j40$ y $Y_{22} = \mathbf{y}_{12} + \mathbf{y}_{23} + 1/\mathbf{Z}_C + j1$, todo en mS.
La matriz es simétrica y sus partes imaginarias dominan, porque líneas y fuentes son casi puramente inductivas.
Lleva cuatro decimales porque las tensiones de barra difieren entre sí en pocos kV y las corrientes de línea son diferencias de ellas: resolviendo con la matriz redondeada a tres decimales, el ángulo de $\mathbf{V}_2$ resulta $-2.85^\circ$ y la corriente de la línea 2-3, 219.73 A, en lugar de los valores de abajo.
Se forma con las admitancias sin redondear; sumar las de cuatro decimales puede cambiar en una unidad la última cifra ($Y_{11}$ daría $14.3348 - j87.7828$).

*b) Tensiones.*
Resolviendo el sistema (con NumPy, por ejemplo),

$$
\mathbf{V}_1 = 110.02\angle 1.50^\circ\,\text{kV},
\qquad
\mathbf{V}_2 = 106.27\angle{-2.84^\circ}\,\text{kV},
\qquad
\mathbf{V}_3 = 107.94\angle{-0.56^\circ}\,\text{kV}
$$

y en forma rectangular, con cuatro decimales, que es la que se usa en lo que sigue,

$$
\mathbf{V}_1 = 109.9778 + j2.8740,
\qquad
\mathbf{V}_2 = 106.1429 - j5.2738,
\qquad
\mathbf{V}_3 = 107.9378 - j1.0527\,\text{kV}
$$

Se obtienen de la matriz sin redondear: resolviendo con la de cuatro decimales, $\mathbf{V}_1$ cambia en una unidad la cuarta cifra decimal ($109.9777 + j2.8739$ kV), y las formas polares no cambian.

Respecto de la amplitud nominal de fase, $107.78$ kV (capítulo 9), las barras quedan al 102.1 %, 98.6 % y 100.2 % (con los módulos de la forma rectangular, 110.015, 106.274 y 107.943 kV): la barra de la carga es la más baja y la del generador la más alta y la más adelantada.

*c) Corrientes de línea.*
Con la ley de Ohm en cada línea, en el sentido de la primera barra a la segunda,

$$
\mathbf{I}_{12} = \frac{\mathbf{V}_1 - \mathbf{V}_2}{\mathbf{Z}_{12}} = 269.54\angle{-8.51^\circ}\,\text{A},
\qquad
\mathbf{I}_{13} = 88.30\angle{-10.75^\circ}\,\text{A},
\qquad
\mathbf{I}_{23} = 219.67\angle 173.66^\circ\,\text{A}
$$

Cada una es la diferencia de dos tensiones casi iguales, y por eso se calcula con la forma rectangular: con las formas polares de dos decimales, $\mathbf{I}_{12}$ resultaría 269.58 A e $\mathbf{I}_{23}$, 219.21 A.
El ángulo de $\mathbf{I}_{23}$, cercano a 180°, indica que la corriente de esa línea circula en realidad de la barra 3 a la 2: la carga se alimenta desde los dos lados.
La corriente del generador es $(\mathbf{E}_G - \mathbf{V}_1)/(j25) = 357.79\angle{-9.06^\circ}$ A, la de la red externa $131.81\angle{-3.38^\circ}$ A, la de la carga $\mathbf{V}_2/\mathbf{Z}_C = 508.96\angle{-19.54^\circ}$ A y la del banco $j0.001\,\mathbf{V}_2 = 106.27\angle 87.16^\circ$ A.
La de la red externa, $(\mathbf{E}_R - \mathbf{V}_3)/(j8)$, se obtiene de las tensiones sin redondear: $\mathbf{E}_R - \mathbf{V}_3$ es de sólo 1.05 kV, y con la forma de cuatro decimales daría 131.82 A.
En la barra 2 llegan $\mathbf{I}_{12} - \mathbf{I}_{23}$ y salen la de la carga y la del banco; la diferencia es nula (del orden de $10^{-13}$ A en el cálculo), y lo mismo en las barras 1 y 3.

*Verificación.*
Un análisis `.ac` a 50 Hz en ngspice, con las dos fuentes, cada reactancia como inductor ($L = X/\omega$), la carga como resistor en serie con inductor y el banco como capacitor de $1\,\text{mS}/\omega = 3.183\,\mu\text{F}$, da $|\mathbf{V}_1| = 110\,015$ V con 1.497°, $|\mathbf{V}_2| = 106\,274$ V con $-2.844^\circ$ y $|\mathbf{V}_3| = 107\,943$ V con $-0.559^\circ$, y $\mathbf{I}_{12} = 266.578 - j39.870$ A, que es $269.54\angle{-8.51^\circ}$ A.

*Interpretación.*
Éste es el problema que resuelve un programa de redes, con dos diferencias.
Primero, en un flujo de potencia las cargas y los generadores no se dan como impedancias y fuerzas electromotrices sino como potencias (capítulo 11), y entonces las ecuaciones nodales dejan de ser lineales y se resuelven por iteraciones; pero cada iteración vuelve a usar $\mathbf{Y}_{\text{bus}}$.
Segundo, las redes reales tienen miles de barras, y la dispersión de $\mathbf{Y}_{\text{bus}}$ es lo que hace posible resolverlas.
Para la optimización de topología, la observación clave es la del inciso a): abrir o cerrar la línea $k$-$m$ cambia sólo cuatro elementos de la matriz, en $\pm\mathbf{y}_{km}$.

??? example "Código del ejemplo propio 10.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/propio_10_1.cir"
        ```

    === "Python"

        ```python title="propio_10_1.py"
        --8<-- "src/course/apuntes/cap10/propio_10_1.py"
        ```

    === "Octave"

        ```matlab title="propio_10_1.m"
        --8<-- "src/course/apuntes/cap10/propio_10_1.m"
        ```

*Libro: sección 10.2, ejemplos 10.1 y 10.2, figuras 10.1–10.6, pp. 414–417.*

## 10.3 Análisis de lazo

### La LTK con impedancias

El análisis de lazo (también llamado análisis de mallas) es el dual del nodal: las incógnitas son corrientes de lazo y las ecuaciones son la LTK de cada lazo, que también vale para fasores (sección 9.6).
Con todas las corrientes de lazo en sentido horario y sólo fuentes de tensión independientes, el sistema es

$$
\mathbf{Z}\,\mathbf{I} = \mathbf{V}
$$

y la matriz se forma por inspección:

- $Z_{kk}$ es la **suma de las impedancias del lazo** $k$;
- $Z_{km}$ es **menos la impedancia compartida** por los lazos $k$ y $m$ (si los dos giran en el mismo sentido, sus corrientes recorren la rama común en sentidos opuestos);
- $\mathbf{V}_k$ es la suma de las tensiones de las fuentes del lazo, con signo positivo cuando la fuente impulsa la corriente en el sentido del lazo.

Las reglas se obtienen al escribir la LTK del lazo $k$ elemento por elemento.
Por una impedancia que sólo pertenece al lazo $k$ circula $\mathbf{I}_k$, y su caída en el sentido del recorrido es $\mathbf{Z}\,\mathbf{I}_k$.
Por una impedancia compartida con el lazo $m$ circulan las dos corrientes de lazo en sentidos opuestos, de modo que la corriente neta en el sentido del lazo $k$ es $\mathbf{I}_k - \mathbf{I}_m$ y la caída, $\mathbf{Z}_{\text{comp}}(\mathbf{I}_k - \mathbf{I}_m)$.
Al sumar las caídas e igualarlas a la tensión que aportan las fuentes,

$$
\Bigl(\sum_{\text{lazo } k} \mathbf{Z}\Bigr)\mathbf{I}_k - \sum_{m} \mathbf{Z}_{km}^{\text{comp}}\,\mathbf{I}_m = \mathbf{V}_k
$$

donde la primera suma incluye las impedancias propias y las compartidas.
Una fuente de tensión se recorre como en cd: si la corriente del lazo entra por su borne positivo es una caída (va con signo más del lado izquierdo, o con signo menos al pasarla a la derecha), y si sale por el positivo, una subida.

Las fuentes de corriente se tratan como en cd.
Si una fuente de corriente pertenece a un solo lazo, fija directamente esa corriente de lazo (con el signo que corresponda a su flecha).
Si está entre dos lazos, se forma un **superlazo**: se escribe la LTK por el contorno que rodea a los dos, evitando la rama de la fuente, y se agrega la ecuación que relaciona las dos corrientes con la de la fuente.
La razón es la dual de la del supernodo: la tensión de una fuente de corriente ideal no se puede escribir con la ley de Ohm, porque la fuente impone su corriente y toma la tensión que el resto del circuito le fije.
La LTK de un lazo que pasara por esa rama tendría esa tensión como incógnita adicional; el contorno del superlazo la evita.
Las fuentes dependientes, como en el análisis nodal, rompen la simetría de la matriz.

El procedimiento, paso a paso:

1. comprobar que el circuito es plano y asignar una corriente de lazo, en sentido horario, a cada ventana;
2. asignar directamente las corrientes de los lazos que tienen una fuente de corriente en su borde exterior;
3. escribir la LTK de cada lazo restante, o del superlazo donde una fuente de corriente separa dos lazos, y la ecuación de esa fuente;
4. expresar las variables de control de las fuentes dependientes con las corrientes de lazo;
5. resolver el sistema y obtener cada corriente de rama como la corriente de su lazo, o como la diferencia de las dos corrientes de lazo que la recorren.

El error más frecuente está en el último paso: la corriente pedida puede tener el sentido contrario al de la corriente de lazo, como en el ejemplo 10.3, o ser una diferencia, como en el 10.4.

Una limitación que el libro recuerda: el análisis de mallas, con lazos que son las «ventanas» del dibujo, sólo sirve para circuitos planos, los que se pueden dibujar sin que se crucen ramas; en palabras del libro, el método, por su naturaleza misma, «debe aplicarse a circuitos planares» (p. 417).

### Nodos o lazos

En un circuito pequeño la elección depende de cuál da menos ecuaciones y cuál se adapta mejor a las fuentes presentes: el nodal conviene con fuentes de corriente y muchas ramas en paralelo, el de lazo con fuentes de tensión y ramas en serie.
Un circuito conexo con $b$ ramas y $n$ nodos (contando la referencia) tiene $n - 1$ ecuaciones nodales y $b - n + 1$ ecuaciones de lazo independientes.
En la red de tres barras de la sección anterior hay 7 ramas (tres líneas, dos fuentes con su reactancia, la carga y el banco) y 4 nodos: 3 ecuaciones nodales frente a 4 de lazo.

Los programas de redes de potencia usan siempre el análisis nodal, por razones que van más allá del número de ecuaciones: las tensiones de barra son lo que se mide y se controla, la matriz se forma barra por barra sin buscar lazos, la red no tiene por qué ser plana (las líneas se cruzan en el mapa sin tocarse), y cada elemento conectado a tierra (un generador, una carga, un banco) agrega una ecuación de lazo pero ninguna nodal.
El análisis de lazo reaparece, en cambio, en el estudio de corrientes que circulan por un lazo de la red, como la corriente de circulación del transformador desfasador del capítulo 9.

Los ejemplos 10.3 (tres lazos, uno de ellos con una fuente de corriente propia) y 10.4 (un superlazo, resuelto por eliminación y con MATLAB) se desarrollan a continuación; con los problemas de práctica 10.3 y 10.4, están resueltos también con SPICE, Python y Octave en la [página de ejercicios del capítulo](../exercises/sadiku-cap10.md).
En los dos se hace la comprobación que conviene hacer siempre: con las corrientes de lazo se reconstruyen las tensiones de los nodos, y con ellas el balance de potencia compleja del circuito.

### Ejemplo 10.3 del libro: tres lazos y una fuente de corriente

Se pide $\mathbf{I}_o$, la corriente que sube por la rama de la fuente de $20\angle 90^\circ$ V en el circuito de la figura 10.7, con el análisis de lazo (pp. 417–418).

![Figura 10.7: tres lazos con sus corrientes I1, I2 e I3 en sentido horario. Arriba a la izquierda, una fuente de corriente de 5∠0° A con la flecha hacia arriba (lazo 3); abajo a la izquierda, un resistor de 8 Ω (lazo 1); un inductor de j10 Ω separa los lazos 1 y 3; en la rama central, dos capacitores de −j2 Ω, uno entre los lazos 3 y 2 y otro entre los lazos 1 y 2; a la derecha, un resistor de 4 Ω arriba y una fuente de 20∠90° V con el + arriba, junto a la cual sube la corriente I_o.](img/cap10/fig-10-07.png)

*Planteo.*
El circuito es plano y tiene tres ventanas, cada una con su corriente de lazo en sentido horario.
El lazo 1, abajo a la izquierda, recorre el resistor de 8 Ω, el inductor de $j10\,\Omega$ y el capacitor inferior; el lazo 2, a la derecha, los dos capacitores, el resistor de 4 Ω y la fuente de tensión; el lazo 3, arriba a la izquierda, la fuente de corriente, el capacitor superior y el inductor.
La fuente de corriente está en el borde exterior del lazo 3 y su flecha, hacia arriba, coincide con el sentido horario de ese lazo, de modo que

$$
\mathbf{I}_3 = 5\,\text{A}
$$

y sólo quedan dos incógnitas.

*Ecuaciones.*
En el lazo 1 no hay fuentes; el inductor se comparte con el lazo 3 y el capacitor inferior con el lazo 2:

$$
(8 + j10 - j2)\,\mathbf{I}_1 - (-j2)\,\mathbf{I}_2 - j10\,\mathbf{I}_3 = 0
$$

En el lazo 2, la corriente recorre la fuente de tensión de arriba hacia abajo, entrando por el borne positivo, así que la fuente cuenta como una caída de $20\angle 90^\circ = j20$ V; el capacitor inferior se comparte con el lazo 1 y el superior con el lazo 3:

$$
(4 - j2 - j2)\,\mathbf{I}_2 - (-j2)\,\mathbf{I}_1 - (-j2)\,\mathbf{I}_3 + j20 = 0
$$

Al sustituir $\mathbf{I}_3 = 5$ A, los términos $-j10 \cdot 5 = -j50$ y $j2 \cdot 5 = j10$ pasan a la derecha:

$$
\begin{bmatrix} 8 + j8 & j2 \\ j2 & 4 - j4 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\begin{bmatrix} j50 \\ -j30 \end{bmatrix}
$$

La matriz es simétrica, porque no hay fuentes dependientes, y sus elementos fuera de la diagonal son menos la impedancia compartida: $-(-j2) = j2\,\Omega$.

*Solución.*
Con la regla de Cramer,

$$
\begin{aligned}
\Delta &= (8 + j8)(4 - j4) - (j2)^2 = 64 + 4 = 68 \\
\Delta_1 &= (j50)(4 - j4) - (j2)(-j30) = 140 + j200 \\
\Delta_2 &= (8 + j8)(-j30) - (j2)(j50) = 340 - j240
\end{aligned}
$$

$$
\mathbf{I}_1 = \frac{140 + j200}{68} = 2.059 + j2.941 = 3.590\angle 55.01^\circ\,\text{A},
\qquad
\mathbf{I}_2 = \frac{340 - j240}{68} = 5 - j3.529 = 6.12\angle{-35.22^\circ}\,\text{A}
$$

El determinante resulta real, lo que evita una división compleja.
La corriente pedida sube por la rama derecha, y la corriente del lazo 2 la recorre hacia abajo:

$$
\mathbf{I}_o = -\mathbf{I}_2 = -5 + j3.529 = 6.12\angle 144.78^\circ\,\text{A}
$$

Cambiar el signo de un fasor equivale a sumar (o restar) 180° a su ángulo: $-35.22^\circ + 180^\circ = 144.78^\circ$.

*Verificación.*
Las corrientes de las ramas compartidas son $\mathbf{I}_1 - \mathbf{I}_2 = -2.941 + j6.471$ A (hacia abajo por el capacitor inferior), $\mathbf{I}_3 - \mathbf{I}_2 = j3.529$ A (hacia abajo por el superior) e $\mathbf{I}_1 - \mathbf{I}_3 = -2.941 + j2.941$ A (hacia la derecha por el inductor).
Con la línea inferior como referencia, el nodo entre los dos capacitores está a $-j2(\mathbf{I}_1 - \mathbf{I}_2) = 12.941 + j5.882$ V; el nodo superior, a esa tensión más la del capacitor superior, $20 + j5.882$ V; y el nodo de la izquierda, entre la fuente de corriente y el resistor, a $-8\,\mathbf{I}_1 = -16.471 - j23.529$ V.
La tensión del nodo superior se confirma por el otro camino, la rama derecha: $j20 + 4(5 - j3.529) = 20 + j5.882$ V.

Con esas tensiones, la fuente de corriente tiene entre sus bornes $(20 + j5.882) - (-16.471 - j23.529) = 36.471 + j29.412$ V y entrega $\tfrac{1}{2}(36.471 + j29.412) \cdot 5 = 91.18 + j73.53$ VA.
La fuente de tensión entrega $\tfrac{1}{2}(j20)\,\mathbf{I}_o^* = 35.29 - j50.00$ VA.
En total, las fuentes entregan $126.47 + j23.53$ VA.
Los resistores disipan $\tfrac{1}{2} \cdot 8 \cdot 3.5902^2 = 51.56$ W y $\tfrac{1}{2} \cdot 4 \cdot 6.1202^2 = 74.91$ W, que suman 126.47 W; el inductor absorbe $j86.51$ var y los capacitores $-j50.52$ y $-j12.46$ var, que suman $j23.53$ var.
El ejemplo 10.5 resuelve el mismo circuito por superposición y da una tercera comprobación.

??? example "Código del ejemplo 10.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_3.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_3.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_3.m"
        ```

#### Problema de práctica 10.3: una fuente de corriente en el borde de un lazo

Se pide $\mathbf{I}_o$ en el circuito de la figura 10.8, con el análisis de lazo (p. 418).
Respuesta del libro: $\mathbf{I}_o = 1.194\angle 65.45^\circ$ A.

![Figura 10.8: a la izquierda, un resistor de 8 Ω por el que baja la corriente I_o; arriba a la izquierda, un capacitor de −j2 Ω hasta el nodo central, del que baja un inductor de j4 Ω; del nodo central, un resistor de 6 Ω hasta la rama derecha, donde baja una fuente de 10∠30° V con el + arriba; por encima del resistor de 6 Ω, una fuente de corriente de 2∠0° A con la flecha hacia la izquierda une las mismas dos ramas.](img/cap10/fig-10-08.png)

*Planteo.*
El circuito tiene tres ventanas, con corrientes de lazo en sentido horario: el lazo 1 a la izquierda (el resistor de 8 Ω, el capacitor y el inductor), el lazo 2 abajo a la derecha (el inductor, el resistor de 6 Ω y la fuente de tensión) y el lazo 3 arriba (la fuente de corriente y el resistor de 6 Ω).
La fuente de corriente está en el borde exterior del lazo 3, y su flecha apunta contra el sentido horario de ese lazo: $\mathbf{I}_3 = -2$ A.
El lazo 1 sube por el resistor de 8 Ω, de modo que $\mathbf{I}_o = -\mathbf{I}_1$.

*Ecuaciones.*
En el lazo 1 no hay fuentes, y el inductor se comparte con el lazo 2:

$$
(8 - j2 + j4)\,\mathbf{I}_1 - j4\,\mathbf{I}_2 = 0
$$

En el lazo 2 la corriente baja por la fuente de tensión entrando por su borne positivo (una caída de $10\angle 30^\circ$ V); el inductor se comparte con el lazo 1 y el resistor de 6 Ω con el lazo 3:

$$
j4\,(\mathbf{I}_2 - \mathbf{I}_1) + 6\,(\mathbf{I}_2 - \mathbf{I}_3) + 10\angle 30^\circ = 0
\qquad\Rightarrow\qquad
-j4\,\mathbf{I}_1 + (6 + j4)\,\mathbf{I}_2 = -10\angle 30^\circ - 12
$$

con $\mathbf{I}_3 = -2$ A ya sustituida y $10\angle 30^\circ = 8.6603 + j5$ V.

*Solución.*
De la ecuación del lazo 1, $\mathbf{I}_2 = (8 + j2)\,\mathbf{I}_1/(j4) = (0.5 - j2)\,\mathbf{I}_1$; con $(6 + j4)(0.5 - j2) = 11 - j10$, la del lazo 2 queda

$$
(11 - j14)\,\mathbf{I}_1 = -20.6603 - j5
\qquad\Rightarrow\qquad
\mathbf{I}_1 = -0.4961 - j1.0859\,\text{A}
$$

$$
\mathbf{I}_o = -\mathbf{I}_1 = 0.4961 + j1.0859 = 1.194\angle 65.45^\circ\,\text{A}
$$

y $\mathbf{I}_2 = -2.4199 + j0.4492$ A.

*Verificación.*
Una sola ecuación nodal da el mismo resultado.
Sea $\mathbf{V}_M$ la tensión del nodo central; la rama del resistor de 8 Ω y el capacitor va de ese nodo a la referencia, y por ella baja $\mathbf{I}_o$.
Al nodo entran los 2 A de la fuente de corriente, y salen las corrientes de esa rama, del inductor y del resistor de 6 Ω hacia el borne de la fuente de tensión:

$$
\mathbf{V}_M\left(\frac{1}{8 - j2} + \frac{1}{j4} + \frac{1}{6}\right) = 2 + \frac{10\angle 30^\circ}{6}
\qquad\Rightarrow\qquad
\mathbf{V}_M = \frac{3.4434 + j0.8333}{0.2843 - j0.2206} = 6.1407 + j7.6953\,\text{V}
$$

e $\mathbf{I}_o = \mathbf{V}_M/(8 - j2) = 0.4961 + j1.0859$ A.
La corriente del inductor, $\mathbf{V}_M/(j4) = 1.9238 - j1.5352$ A, es además $\mathbf{I}_1 - \mathbf{I}_2$.

??? example "Código del problema de práctica 10.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_3.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_3.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_3.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_3.m"
        ```

### Ejemplo 10.4 del libro: un superlazo

Se pide $\mathbf{V}_o$, la tensión del capacitor de $-j2\,\Omega$ del circuito de la figura 10.9, con el análisis de lazo; el circuito tiene una fuente de tensión y dos de corriente (pp. 419–420).

![Figura 10.9: a la izquierda, un capacitor de −j4 Ω arriba y una fuente de 10∠0° V con el + arriba abajo; un resistor de 8 Ω une la rama izquierda con el nodo central; en la rama central, una fuente de corriente de 4∠0° A con la flecha hacia arriba y, abajo, un capacitor de −j2 Ω con la tensión V_o (+ arriba); un inductor de j5 Ω une el nodo central con la rama derecha, que tiene un resistor de 6 Ω arriba y una fuente de corriente de 3∠0° A con la flecha hacia arriba abajo.](img/cap10/fig-10-09.png)

*Planteo.*
El circuito tiene cuatro ventanas, que el libro numera así (figura 10.10), todas con corriente en sentido horario: el lazo 1 abajo a la izquierda (la fuente de 10 V, el resistor de 8 Ω y el capacitor de $-j2\,\Omega$), el lazo 2 abajo a la derecha (ese capacitor, el inductor y la fuente de 3 A), el lazo 3 arriba a la izquierda (el capacitor de $-j4\,\Omega$, la fuente de 4 A y el resistor de 8 Ω) y el lazo 4 arriba a la derecha (la fuente de 4 A, el resistor de 6 Ω y el inductor).
Las dos fuentes de corriente se tratan de manera distinta:

- la de 3 A está en el borde exterior del lazo 2, con la flecha hacia arriba, mientras la corriente horaria del lazo baja por esa rama: $\mathbf{I}_2 = -3$ A;
- la de 4 A está en la rama común a los lazos 3 y 4, que forman un superlazo; por esa rama $\mathbf{I}_4$ sube e $\mathbf{I}_3$ baja, así que $\mathbf{I}_4 - \mathbf{I}_3 = 4$ A.

*Ecuaciones.*
En el lazo 1, la corriente sale por el borne positivo de la fuente (una subida de 10 V), y el resistor y el capacitor se comparten con los lazos 3 y 2:

$$
-10 + 8(\mathbf{I}_1 - \mathbf{I}_3) + (-j2)(\mathbf{I}_1 - \mathbf{I}_2) = 0
\qquad\Rightarrow\qquad
(8 - j2)\,\mathbf{I}_1 + j2\,\mathbf{I}_2 - 8\,\mathbf{I}_3 = 10
$$

El superlazo se recorre por el contorno exterior de los lazos 3 y 4, sin pasar por la fuente de 4 A: el capacitor de $-j4\,\Omega$ con $\mathbf{I}_3$, el resistor de 6 Ω con $\mathbf{I}_4$, el inductor con $\mathbf{I}_4 - \mathbf{I}_2$ y el resistor de 8 Ω con $\mathbf{I}_3 - \mathbf{I}_1$:

$$
-j4\,\mathbf{I}_3 + 6\,\mathbf{I}_4 + j5(\mathbf{I}_4 - \mathbf{I}_2) + 8(\mathbf{I}_3 - \mathbf{I}_1) = 0
\qquad\Rightarrow\qquad
-8\,\mathbf{I}_1 - j5\,\mathbf{I}_2 + (8 - j4)\,\mathbf{I}_3 + (6 + j5)\,\mathbf{I}_4 = 0
$$

Con las dos ecuaciones de las fuentes de corriente, son cuatro ecuaciones para cuatro incógnitas, el sistema (10.4.7a) del libro.

*Reducción a dos incógnitas.*
Al sustituir $\mathbf{I}_2 = -3$ en la ecuación del lazo 1, el término $j2(-3) = -j6$ pasa a la derecha.
En la del superlazo se sustituyen $\mathbf{I}_2 = -3$ e $\mathbf{I}_4 = \mathbf{I}_3 + 4$: el coeficiente de $\mathbf{I}_3$ es $(8 - j4) + (6 + j5) = 14 + j$, y los términos conocidos, $-j5(-3) + 4(6 + j5) = 24 + j35$, pasan a la derecha:

$$
\begin{bmatrix} 8 - j2 & -8 \\ -8 & 14 + j \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} 10 + j6 \\ -24 - j35 \end{bmatrix}
$$

*Solución.*

$$
\begin{aligned}
\Delta &= (8 - j2)(14 + j) - (-8)(-8) = 114 - j20 - 64 = 50 - j20 \\
\Delta_1 &= (10 + j6)(14 + j) - (-8)(-24 - j35) = (134 + j94) - (192 + j280) = -58 - j186 \\
\Delta_3 &= (8 - j2)(-24 - j35) - (-8)(10 + j6) = (-262 - j232) + (80 + j48) = -182 - j184
\end{aligned}
$$

$$
\mathbf{I}_1 = \frac{-58 - j186}{50 - j20} = 0.2828 - j3.6069 = 3.618\angle 274.48^\circ\,\text{A},
\qquad
\mathbf{I}_3 = \frac{-182 - j184}{50 - j20} = -1.8690 - j4.4276\,\text{A}
$$

e $\mathbf{I}_4 = \mathbf{I}_3 + 4 = 2.1310 - j4.4276$ A.
Por el capacitor de $-j2\,\Omega$ bajan $\mathbf{I}_1 - \mathbf{I}_2 = 3.2828 - j3.6069$ A, y la tensión pedida, con el + arriba, es

$$
\mathbf{V}_o = -j2(\mathbf{I}_1 - \mathbf{I}_2) = -7.2138 - j6.5655 = 9.754\angle 222.31^\circ\,\text{V}
$$

El libro escribe $9.756\angle 222.32^\circ$ V porque opera con $\mathbf{I}_1$ redondeado a $3.618\angle 274.5^\circ$ A; su resultado con MATLAB, que resuelve las cuatro ecuaciones sin reducirlas, es el exacto.
El ángulo de $222.31^\circ$ es el mismo que $-137.69^\circ$.

*Verificación.*
Con la línea inferior como referencia, el nodo central está a $\mathbf{V}_o$, el nodo superior a $10 - (-j4)\,\mathbf{I}_3 = 27.710 - j7.476$ V y el nodo de la derecha, entre el inductor, el resistor de 6 Ω y la fuente de 3 A, a $\mathbf{V}_o + j5(\mathbf{I}_4 - \mathbf{I}_2) = 14.924 + j19.090$ V.
La LTK de la rama del resistor de 6 Ω, que no se usó por separado, se cumple: $(27.710 - j7.476) - 6(2.1310 - j4.4276) = 14.924 + j19.090$ V.

En el balance de potencia compleja, con un decimal, la fuente de 10 V entrega $\tfrac{1}{2} \cdot 10\,\mathbf{I}_1^* = 1.4 + j18.0$ VA; la de 4 A, con $(27.710 - j7.476) - \mathbf{V}_o = 34.924 - j0.910$ V entre sus bornes, $69.8 - j1.8$ VA; y la de 3 A, $\tfrac{1}{2}(14.924 + j19.090) \cdot 3 = 22.4 + j28.6$ VA: en total, $93.6 + j44.8$ VA.
Los resistores disipan $\tfrac{1}{2} \cdot 8 \cdot 2.3029^2 = 21.2$ W y $\tfrac{1}{2} \cdot 6 \cdot 4.9137^2 = 72.4$ W, que suman 93.6 W; los capacitores absorben $-j46.2$ y $-j23.8$ var y el inductor $j114.8$ var, que suman $j44.8$ var.
La fuente de tensión aporta poco más de 1 W: casi toda la potencia activa proviene de las dos fuentes de corriente.

??? example "Código del ejemplo 10.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_4.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_4.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_4.m"
        ```

#### Problema de práctica 10.4: un superlazo en un puente

Se pide la corriente $\mathbf{I}_o$ en el circuito de la figura 10.11 (p. 421).
Respuesta del libro: $\mathbf{I}_o = 5.075\angle 5.943^\circ$ A.

![Figura 10.11: a la izquierda, una fuente de 50∠0° V con el + arriba; arriba, un resistor de 10 Ω, con I_o hacia la derecha, llega al vértice superior de un puente en forma de rombo; del vértice superior bajan −j4 Ω al vértice izquierdo y j8 Ω al derecho; del vértice izquierdo, 5 Ω al inferior, y del derecho, −j6 Ω al inferior, que se une al borne − de la fuente; por la diagonal horizontal, una fuente de 2∠0° A con la flecha hacia la derecha.](img/cap10/fig-10-11.png)

*Planteo.*
Se llaman T, L, R y B a los vértices superior, izquierdo, derecho e inferior del puente.
Hay tres ventanas, con corrientes de lazo en sentido horario: el lazo 1 a la izquierda (la fuente, el resistor de 10 Ω, el capacitor de $-j4\,\Omega$ y el resistor de 5 Ω), el lazo 2 en el triángulo superior T-R-L y el lazo 3 en el inferior L-R-B.
La fuente de corriente está en la rama común a los lazos 2 y 3, que forman un superlazo; en esa rama $\mathbf{I}_3$ va de L a R y $\mathbf{I}_2$ de R a L, así que $\mathbf{I}_3 - \mathbf{I}_2 = 2$ A.
El lazo 1 recorre el resistor de 10 Ω hacia la derecha: $\mathbf{I}_o = \mathbf{I}_1$.

*Ecuaciones.*
En el lazo 1 la corriente sale por el borne positivo de la fuente (una subida de 50 V):

$$
-50 + 10\,\mathbf{I}_1 - j4\,(\mathbf{I}_1 - \mathbf{I}_2) + 5\,(\mathbf{I}_1 - \mathbf{I}_3) = 0
$$

El superlazo se recorre por el contorno de los dos triángulos sin pasar por la fuente de corriente (T-R, R-B, B-L, L-T):

$$
j8\,\mathbf{I}_2 - j6\,\mathbf{I}_3 + 5\,(\mathbf{I}_3 - \mathbf{I}_1) - j4\,(\mathbf{I}_2 - \mathbf{I}_1) = 0
$$

Con $\mathbf{I}_3 = \mathbf{I}_2 + 2$ quedan dos ecuaciones:

$$
\begin{bmatrix} 15 - j4 & -5 + j4 \\ -5 + j4 & 5 - j2 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\begin{bmatrix} 60 \\ -10 + j12 \end{bmatrix}
$$

*Solución.*

$$
\Delta = (15 - j4)(5 - j2) - (-5 + j4)^2 = (67 - j50) - (9 - j40) = 58 - j10,
\qquad
\Delta_1 = 60\,(5 - j2) - (-5 + j4)(-10 + j12) = 298 - j20
$$

$$
\mathbf{I}_o = \mathbf{I}_1 = \frac{298 - j20}{58 - j10} = 5.0473 + j0.5254 = 5.075\angle 5.94^\circ\,\text{A}
$$

y, de la segunda ecuación, $\mathbf{I}_2 = 3.3730 + j0.2367$ A e $\mathbf{I}_3 = 5.3730 + j0.2367$ A.

*Verificación.*
El análisis nodal no necesita el superlazo, porque la fuente de corriente entra directamente en el vector de la derecha.
Con B como referencia, las ecuaciones de los nodos T, L y R son

$$
\begin{bmatrix} 0.1 + j0.125 & -j0.25 & j0.125 \\ -j0.25 & 0.2 + j0.25 & 0 \\ j0.125 & 0 & j0.04167 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_T \\ \mathbf{V}_L \\ \mathbf{V}_R \end{bmatrix}
=
\begin{bmatrix} 5 \\ -2 \\ 2 \end{bmatrix}
$$

(el 5 es la fuente de 50 V con su resistor de 10 Ω, convertida en una corriente inyectada), y dan $\mathbf{V}_T = -0.4734 - j5.2540$ V, de donde $\mathbf{I}_o = (50 - \mathbf{V}_T)/10 = 5.0473 + j0.5254$ A.
La tensión del vértice L, $-1.6282 + j1.4434$ V, coincide con la caída en el resistor de 5 Ω que dan las corrientes de lazo, $5\,(\mathbf{I}_1 - \mathbf{I}_3)$.

??? example "Código del problema de práctica 10.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_4.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_4.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_4.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_4.m"
        ```

*Libro: sección 10.3, ejemplos 10.3 y 10.4, figuras 10.7–10.11, pp. 417–421.*

## 10.4 Teorema de superposición

### Fuentes de una misma frecuencia

Un circuito de ca con elementos lineales es lineal, y la superposición vale como en cd: la respuesta a varias fuentes independientes es la suma de las respuestas a cada una actuando sola, con las demás **apagadas** (una fuente de tensión apagada es un cortocircuito, una de corriente apagada es un circuito abierto; las fuentes dependientes nunca se apagan).
Si todas las fuentes tienen la misma frecuencia, las respuestas parciales son fasores de esa frecuencia y se suman como fasores.

En ese caso la superposición rara vez es el camino más corto: el ejemplo 10.5 del libro resuelve con ella el circuito del ejemplo 10.3, y llega al mismo resultado con el doble de trabajo.
Su utilidad es otra: muestra **cuánto aporta cada fuente**, que es lo que interesa cuando se quiere saber qué resulta si una de ellas cambia.

La justificación está en la forma de las ecuaciones.
Tanto el sistema nodal $\mathbf{Y}\mathbf{V} = \mathbf{I}$ como el de lazo $\mathbf{Z}\mathbf{I} = \mathbf{V}$ tienen las fuentes independientes sólo en el vector de la derecha, y la solución de un sistema lineal es lineal en ese vector: si el vector se separa en una suma, con una fuente en cada sumando, la solución es la suma de las soluciones de cada sumando.
Cualquier tensión o corriente del circuito se escribe entonces como

$$
\mathbf{X} = \mathbf{H}_1\,\mathbf{S}_1 + \mathbf{H}_2\,\mathbf{S}_2 + \cdots
$$

donde $\mathbf{S}_1, \mathbf{S}_2, \ldots$ son los fasores de las fuentes independientes y $\mathbf{H}_1, \mathbf{H}_2, \ldots$ son constantes complejas que dependen sólo de los elementos del circuito y de la frecuencia.
Apagar una fuente es poner su fasor en cero, y lo que se pone en cero es su tensión o su corriente, no su rama: por eso una fuente de tensión apagada queda como un cortocircuito y una de corriente, como un circuito abierto.
Las fuentes dependientes no están en el vector de la derecha sino en la matriz, y por eso no se apagan.
Dos consecuencias prácticas: si una fuente se multiplica por un factor complejo (cambia de amplitud o de fase), su aporte se multiplica por el mismo factor y los demás no cambian; y la superposición vale para tensiones y corrientes, pero no para potencias, que no son lineales en las fuentes.

### Ejemplo 10.5 del libro: el ejemplo 10.3 por superposición

Se pide de nuevo $\mathbf{I}_o$ en el circuito de la figura 10.7, ahora con el teorema de superposición (pp. 421–422).
Las dos fuentes tienen la misma frecuencia, así que los aportes son fasores y se suman como tales: $\mathbf{I}_o = \mathbf{I}_o' + \mathbf{I}_o''$, con $\mathbf{I}_o'$ debida a la fuente de tensión e $\mathbf{I}_o''$ a la de corriente.

![Figura 10.12: los dos circuitos parciales del ejemplo 10.5. a) Con la fuente de corriente abierta: la fuente de j20 V, con el + arriba, a la derecha, el resistor de 4 Ω arriba y los dos capacitores de −j2 Ω en la rama central; el inductor de j10 Ω y el resistor de 8 Ω quedan en una rama colgada de la unión de los capacitores; I_o' sube junto a la fuente. b) Con la fuente de tensión en corto: la fuente de 5 A, con la flecha hacia arriba, en el lazo 3, el inductor de j10 Ω, el resistor de 8 Ω, los dos capacitores y el resistor de 4 Ω, con las corrientes de lazo I1, I2 e I3 e I_o'' subiendo por el corto de la derecha.](img/cap10/fig-10-12.png)

*Aporte de la fuente de tensión.*
Con la fuente de corriente abierta (circuito a de la figura 10.12), el inductor y el resistor de 8 Ω quedan en serie y, juntos, en paralelo con el capacitor inferior:

$$
\mathbf{Z} = (-j2) \parallel (8 + j10) = \frac{-j2\,(8 + j10)}{8 + j8} = \frac{20 - j16}{8 + j8} = 0.25 - j2.25\,\Omega
$$

Queda un solo lazo, con la fuente de $j20$ V, el resistor de 4 Ω, el capacitor superior y $\mathbf{Z}$ en serie; $\mathbf{I}_o'$ es la corriente que sale por el borne positivo de la fuente:

$$
\mathbf{I}_o' = \frac{j20}{4 - j2 + \mathbf{Z}} = \frac{j20}{4.25 - j4.25} = \frac{j20\,(4.25 + j4.25)}{36.125} = -2.353 + j2.353\,\text{A}
$$

*Aporte de la fuente de corriente.*
Con la fuente de tensión en corto (circuito b), el circuito conserva sus tres lazos y no se reduce por combinaciones serie y paralelo.
Las ecuaciones de lazo son las del ejemplo 10.3 sin el término de la fuente de tensión: con $\mathbf{I}_3 = 5$ A,

$$
\begin{bmatrix} 8 + j8 & j2 \\ j2 & 4 - j4 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\begin{bmatrix} j50 \\ -j10 \end{bmatrix}
$$

El determinante es el mismo, $\Delta = 68$, y

$$
\Delta_2 = (8 + j8)(-j10) - (j2)(j50) = 180 - j80,
\qquad
\mathbf{I}_2 = \frac{180 - j80}{68} = 2.647 - j1.176\,\text{A}
$$

$$
\mathbf{I}_o'' = -\mathbf{I}_2 = -2.647 + j1.176\,\text{A}
$$

El libro llega al mismo valor por sustitución: despeja $\mathbf{I}_1 = (2 + j2)\mathbf{I}_2 - 5$ de la ecuación del lazo 2 y lo reemplaza en la del lazo 1, de donde $\mathbf{I}_2 = (90 - j40)/34$.

*Suma.*

$$
\mathbf{I}_o = (-2.353 + j2.353) + (-2.647 + j1.176) = -5 + j3.529 = 6.12\angle 144.78^\circ\,\text{A}
$$

que es el resultado del ejemplo 10.3.

*Verificación.*
La superposición se ve directamente en el sistema del ejemplo 10.3: su vector de la derecha es la suma de un vector por cada fuente,

$$
\begin{bmatrix} j50 \\ -j30 \end{bmatrix}
=
\underbrace{\begin{bmatrix} 0 \\ -j20 \end{bmatrix}}_{\text{fuente de tensión}}
+
\underbrace{\begin{bmatrix} j50 \\ -j10 \end{bmatrix}}_{\text{fuente de corriente}}
$$

El segundo sumando es el sistema resuelto arriba.
El primero, con la misma matriz, da $\Delta_2 = (8 + j8)(-j20) = 160 - j160$ e $\mathbf{I}_2 = 2.353 - j2.353$ A, es decir $\mathbf{I}_o' = -2.353 + j2.353$ A: el mismo valor que la reducción serie y paralelo, obtenido por otro camino.

*Interpretación.*
Los aportes son $\mathbf{I}_o' = 3.328\angle 135^\circ$ A e $\mathbf{I}_o'' = 2.897\angle 156.04^\circ$ A; como sus ángulos difieren en sólo 21°, se refuerzan, y el módulo de la suma, 6.12 A, queda cerca de la suma de los módulos, 6.22 A.
Si la fuente de tensión se invirtiera, su aporte cambiaría de signo y la corriente sería $\mathbf{I}_o'' - \mathbf{I}_o' = -0.294 - j1.176$ A, de sólo 1.21 A: este tipo de pregunta se responde con los aportes ya calculados, sin resolver de nuevo el circuito.

??? example "Código del ejemplo 10.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_5.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_5.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_5.m"
        ```

#### Problema de práctica 10.5: el problema de práctica 10.3 por superposición

Se pide de nuevo $\mathbf{I}_o$ en el circuito de la figura 10.8, ahora con el teorema de superposición (p. 422).
Respuesta del libro: $\mathbf{I}_o = 1.194\angle 65.45^\circ$ A.

![Figura 10.8 (la del problema de práctica 10.3): el resistor de 8 Ω, por el que baja I_o, y el capacitor de −j2 Ω en serie entre la referencia y el nodo central; del nodo central, el inductor de j4 Ω a la referencia y el resistor de 6 Ω hasta la fuente de 10∠30° V, con el + arriba; la fuente de 2∠0° A, con la flecha hacia la izquierda, inyecta su corriente en el nodo central.](img/cap10/fig-10-08.png)

*Planteo.*
Se escribe $\mathbf{I}_o = \mathbf{I}_o' + \mathbf{I}_o''$, con $\mathbf{I}_o'$ debida a la fuente de tensión (la de corriente abierta) e $\mathbf{I}_o''$ a la de corriente (la de tensión en corto).
Las dos fuentes tienen la misma frecuencia y los aportes se suman como fasores.
En los dos circuitos parciales, la rama de $\mathbf{I}_o$ es $\mathbf{Z}_i = 8 - j2\,\Omega$, del nodo central M a la referencia, e $\mathbf{I}_o = \mathbf{V}_M/\mathbf{Z}_i$.

*Aporte de la fuente de tensión.*
Con la fuente de corriente abierta, M es el punto medio de un divisor entre el resistor de 6 Ω y el paralelo del inductor con la rama de $\mathbf{I}_o$:

$$
\mathbf{Z}_p = j4 \parallel (8 - j2) = 1.8824 + j3.5294\,\Omega,
\qquad
\mathbf{V}_M' = 10\angle 30^\circ\,\frac{\mathbf{Z}_p}{6 + \mathbf{Z}_p} = 1.7495 + j4.2884\,\text{V}
$$

$$
\mathbf{I}_o' = \frac{\mathbf{V}_M'}{8 - j2} = 0.0797 + j0.5560 = 0.5617\angle 81.84^\circ\,\text{A}
$$

*Aporte de la fuente de corriente.*
Con la fuente de tensión en corto, el resistor de 6 Ω queda de M a la referencia, y los 2 A ven tres ramas en paralelo:

$$
\mathbf{Z}_q = 6 \parallel j4 \parallel (8 - j2) = 2.1956 + j1.7035\,\Omega,
\qquad
\mathbf{V}_M'' = 2\,\mathbf{Z}_q = 4.3912 + j3.4069\,\text{V}
$$

$$
\mathbf{I}_o'' = \frac{\mathbf{V}_M''}{8 - j2} = 0.4164 + j0.5300 = 0.6740\angle 51.84^\circ\,\text{A}
$$

*Solución.*

$$
\mathbf{I}_o = (0.0797 + j0.5560) + (0.4164 + j0.5300) = 0.4961 + j1.0859 = 1.194\angle 65.45^\circ\,\text{A}
$$

que es el resultado del problema de práctica 10.3.

*Verificación.*
El cociente de los dos aportes se puede predecir sin resolver nada: la fuente de tensión con su resistor de 6 Ω equivale a una fuente de corriente de $10\angle 30^\circ/6$ A en paralelo con 6 Ω, que inyecta en M igual que la de 2 A y ve la misma $\mathbf{Z}_q$.
Por eso $\mathbf{I}_o'/\mathbf{I}_o'' = (10\angle 30^\circ/6)/2 = 0.8333\angle 30^\circ$, y los valores de arriba lo cumplen: $0.5617/0.6740 = 0.8334$ y $81.84^\circ - 51.84^\circ = 30^\circ$.

??? example "Código del problema de práctica 10.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_5.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_5.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_5.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_5.m"
        ```

### Fuentes de frecuencias distintas

Aquí la superposición deja de ser una alternativa y pasa a ser el **único** método.
Las impedancias dependen de la frecuencia, así que no existe un único circuito fasorial: hay uno por cada frecuencia, con sus propias reactancias.
Se resuelve cada uno por separado, cada resultado se lleva al dominio del tiempo, y sólo entonces se suman.
Una fuente de cd es el caso $\omega = 0$: el inductor es un cortocircuito ($j\omega L = 0$) y el capacitor un circuito abierto ($1/j\omega C \to \infty$).

El procedimiento es:

1. agrupar las fuentes independientes por frecuencia (las de una misma frecuencia pueden tratarse juntas, en un solo circuito fasorial);
2. para cada frecuencia, apagar las fuentes de las demás, calcular las impedancias a esa frecuencia y pasar las fuentes a fasores con referencia coseno;
3. resolver cada circuito fasorial con el método más corto, que puede ser distinto para cada uno;
4. convertir cada fasor de respuesta en una función del tiempo con **su** frecuencia;
5. sumar las funciones del tiempo.

En la expresión $\mathbf{X} = \mathbf{H}_1\mathbf{S}_1 + \mathbf{H}_2\mathbf{S}_2$ de arriba, lo que cambia es que cada constante se evalúa a la frecuencia de su fuente, $\mathbf{H}_1(\omega_1)$ y $\mathbf{H}_2(\omega_2)$, y que los dos productos ya no se pueden sumar como complejos.

!!! warning "No se suman fasores de frecuencias distintas"
    Un fasor es una abreviatura de $\operatorname{Re}(\mathbf{V}e^{j\omega t})$, y el factor $e^{j\omega t}$ que se omite es distinto para cada frecuencia.
    Sumar $\mathbf{V}_{(\omega_1)} + \mathbf{V}_{(\omega_2)}$ es sumar coeficientes de funciones distintas, y el número que resulta no representa ninguna senoide.
    La suma correcta es $|\mathbf{V}_{(\omega_1)}|\cos(\omega_1 t + \theta_1) + |\mathbf{V}_{(\omega_2)}|\cos(\omega_2 t + \theta_2)$, en el tiempo.

Lo mismo vale para los equivalentes de Thevenin y Norton (sección 10.6): con fuentes de varias frecuencias hay un equivalente distinto para cada una.
Por la misma razón, el análisis de ca con PSpice de una sola frecuencia no puede resolver de una vez un circuito con fuentes de frecuencias distintas (es la pregunta de repaso 10.10).

### Ejemplo 10.6 del libro: tres fuentes, tres frecuencias

Se pide $v_o$ en el circuito de la figura 10.13, que tiene una fuente de tensión de $10\cos 2t$ V, una de corriente de $2\operatorname{sen}5t$ A y una de cd de 5 V (pp. 422–424).

![Figura 10.13: a la izquierda, fuente de 10 cos 2t V; de su borne superior sale un inductor de 2 H hacia un nodo del que baja una fuente de corriente de 2 sen 5t A con la flecha hacia arriba; de ese nodo, un resistor de 1 Ω, con v_o marcada con el más a la izquierda, lleva a otro nodo del que baja un capacitor de 0.1 F; de allí un resistor de 4 Ω llega al borne positivo de una fuente de cd de 5 V a la derecha.](img/cap10/fig-10-13.png)

*Planteo.*
Se escribe $v_o = v_1 + v_2 + v_3$, con un circuito para cada fuente.
Se llama A al nodo de la fuente de corriente (a la izquierda del resistor de 1 Ω) y B al del capacitor (a la derecha), de modo que $v_o = v_A - v_B$.

*Fuente de cd (5 V).*
Con $\omega = 0$ el inductor une A con la fuente de 10 V apagada (es decir, con tierra), el capacitor desaparece, y la fuente de 5 V queda sobre los resistores de 4 Ω y 1 Ω en serie.
Circulan $5/5 = 1$ A de B hacia A, así que el resistor de 1 Ω tiene su extremo B a 1 V por encima del A: $v_1 = -1$ V.

*Fuente de $10\cos 2t$ V.*
Con $\omega = 2$ rad/s, el inductor es $j4\,\Omega$ y el capacitor $-j5\,\Omega$; la fuente de corriente se abre y la de 5 V se pone en corto, de modo que el capacitor queda en paralelo con el resistor de 4 Ω:

$$
\mathbf{Z}_B = (-j5)\parallel 4 = 2.439 - j1.951\,\Omega,
\qquad
\mathbf{V}_2 = 10\angle 0^\circ\,\frac{1}{j4 + 1 + \mathbf{Z}_B} = \frac{10}{3.439 + j2.049} = 2.498\angle{-30.78^\circ}\,\text{V}
$$

El libro escribe $-30.79^\circ$ porque divide con el denominador ya redondeado; sin redondeos intermedios el ángulo es $-30.784^\circ$.

*Fuente de $2\operatorname{sen}5t$ A.*
Con $\omega = 5$ rad/s, el fasor de la fuente es $2\angle{-90^\circ} = -j2$ A, el inductor $j10\,\Omega$ (ahora a tierra, por la fuente de 10 V en corto) y el capacitor $-j2\,\Omega$, en paralelo con 4 Ω: $\mathbf{Z}_1 = (-j2)\parallel 4 = 0.8 - j1.6\,\Omega$.
La fuente ve $j10\,\Omega$ en paralelo con la rama $1 + \mathbf{Z}_1$, así que la tensión del nodo A es

$$
\mathbf{V}_A = -j2\,\bigl[j10 \parallel (1.8 - j1.6)\bigr] = -j2\,(2.439 - j1.382) = 5.607\angle{-119.54^\circ}\,\text{V}
$$

y el resistor de 1 Ω toma su parte con un divisor de tensión:

$$
\mathbf{V}_3 = \mathbf{V}_A\,\frac{1}{1.8 - j1.6} = 2.328\angle{-77.91^\circ}\,\text{V}
$$

*Suma en el tiempo.*

$$
v_o(t) = -1 + 2.498\cos(2t - 30.78^\circ) + 2.328\cos(5t - 77.91^\circ)\,\text{V}
$$

El último término también se escribe $2.328\operatorname{sen}(5t + 12.09^\circ)$ V.

??? example "Código del ejemplo 10.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_6.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_6.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_6.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 10.6, p. 424, dice $\mathbf{V}_3 = 2.328\angle{-80^\circ}$ V y $v_3 = 2.33\operatorname{sen}(5t + 10^\circ)$ V, también en la expresión final de $v_o$; debe decir $2.328\angle{-77.91^\circ}$ V y $v_3 = 2.328\operatorname{sen}(5t + 12.09^\circ)$ V, porque el numerador $j10 \cdot (-j2) = 20$ es real y el ángulo del cociente es sólo el del denominador $1.8 + j8.4$ cambiado de signo, $-\tan^{-1}(8.4/1.8) = -77.91^\circ$.

El cociente del libro es $\mathbf{V}_3 = \dfrac{j10}{1.8 + j8.4}(-j2)$; su módulo, 2.328, está bien.

El módulo impreso es correcto.

*Verificación.*
Una simulación transitoria del circuito original en ngspice (las tres fuentes juntas, 120 s con paso de 1 ms) coincide con la expresión de arriba, una vez extinguido el transitorio, con un error máximo de $3 \times 10^{-6}$ V; con el ángulo de $-80^\circ$ del libro la diferencia llega a 0.085 V.
Como 2 y 5 rad/s tienen el período común $2\pi$ s, la suma es periódica con ese período; en él, $v_o$ va de un mínimo de $-5.423$ V (en $t = 4.714$ s) a un máximo de $3.826$ V (en $t = 0.271$ s), valores que la simulación reproduce.

![Gráfica propia: las tres componentes de v_o y su suma durante un período común de 2π s. La componente de cd es una recta en −1 V; la de 2 rad/s, una senoide de 2.498 V de amplitud; la de 5 rad/s, una senoide de 2.328 V; la suma, una curva irregular que alcanza su máximo, 3.826 V, en t = 0.271 s y su mínimo, −5.423 V, en t = 4.714 s.](img/cap10/grafica-superposicion.png)

*Interpretación.*
Sumar las amplitudes sólo da una cota: $v_o$ queda siempre entre $-1 - 4.826$ y $-1 + 4.826$ V.
El máximo casi alcanza la cota superior (3.826 V), porque en $t = 0.271$ s las dos senoides están a menos de medio grado de su cresta; el mínimo, en cambio, es de $-5.423$ V, lejos de $-5.826$ V, porque con estas fases las dos nunca pasan juntas por su valle.
Los extremos de una suma de senoides de frecuencias distintas dependen de las fases relativas y se obtienen recorriendo la función en el tiempo, no operando con fasores.

#### Problema de práctica 10.6: una fuente de tensión y una de corriente de frecuencias distintas

Se pide $v_o$ en el circuito de la figura 10.15, con el teorema de superposición (p. 424).
Respuesta del libro: $v_o = 4.631\operatorname{sen}(5t - 81.12^\circ) + 1.051\cos(10t - 86.24^\circ)$ V.

![Figura 10.15: a la izquierda, una fuente de 30 sen 5t V con el + arriba y un resistor de 8 Ω hasta el nodo superior; de ese nodo bajan a la referencia un capacitor de 0.2 F con la tensión v_o (+ arriba), un inductor de 1 H y, a la derecha, una fuente de corriente de 2 cos 10t A con la flecha hacia arriba.](img/cap10/fig-10-15.png)

*Planteo.*
Las fuentes tienen frecuencias distintas: hace falta un circuito fasorial para cada una, y las respuestas se suman en el tiempo, $v_o = v_1 + v_2$.
El capacitor y el inductor están en paralelo con la salida, de modo que $v_o$ es la tensión del único nodo que no es la referencia.

*Fuente de $30\operatorname{sen}5t$ V.*
Con $\omega = 5$ rad/s y la fuente de corriente abierta, el fasor es $30\angle{-90^\circ} = -j30$ V, el capacitor $1/(j5 \cdot 0.2) = -j1\,\Omega$ y el inductor $j5\,\Omega$.
La fuente con su resistor de 8 Ω equivale a una de corriente de $-j30/8 = -j3.75$ A con 8 Ω en paralelo, y el nodo tiene la admitancia $0.125 + j1 - j0.2 = 0.125 + j0.8$ S:

$$
\mathbf{V}_1 = \frac{-j3.75}{0.125 + j0.8} = -4.5758 - j0.7150 = 4.631\angle{-171.12^\circ}\,\text{V}
$$

*Fuente de $2\cos 10t$ A.*
Con $\omega = 10$ rad/s y la fuente de tensión en corto, el resistor de 8 Ω queda a la referencia, el capacitor es $-j0.5\,\Omega$ y el inductor $j10\,\Omega$:

$$
\mathbf{V}_2 = \frac{2}{0.125 + j2 - j0.1} = \frac{2}{0.125 + j1.9} = 0.0690 - j1.0481 = 1.050\angle{-86.24^\circ}\,\text{V}
$$

*Solución.*
Cada fasor vuelve al tiempo con su frecuencia; el primero se escribe en seno, como la fuente, con $\cos(\theta) = \operatorname{sen}(\theta + 90^\circ)$:

$$
v_o(t) = 4.631\cos(5t - 171.12^\circ) + 1.050\cos(10t - 86.24^\circ) = 4.631\operatorname{sen}(5t - 81.12^\circ) + 1.050\cos(10t - 86.24^\circ)\,\text{V}
$$

(el libro escribe 1.051 V; la diferencia está en la última cifra: el módulo es 1.0504 V).

*Verificación.*
El primer aporte también es un divisor de tensión: el capacitor y el inductor en paralelo valen $(-j1) \parallel (j5) = -j1.25\,\Omega$, y $\mathbf{V}_1 = -j30 \cdot (-j1.25)/(8 - j1.25) = -4.5758 - j0.7150$ V.
A 10 rad/s la admitancia del inductor, $-j0.1$ S, es pequeña frente a la del capacitor, $j2$ S: la tensión es casi la de la fuente sobre el capacitor solo, $2/(j2) = 1\angle{-90^\circ}$ V, y el resultado, $1.050\angle{-86.24^\circ}$ V, está cerca.
En ngspice, con una copia del circuito para cada fuente (la de 10 rad/s con el inductor y el capacitor escalados para simularla a 5 rad/s), resultan los mismos dos fasores.

??? example "Código del problema de práctica 10.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_6.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_6.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_6.m"
        ```

### Ejemplo propio 10.3: aportes de dos fuentes y una armónica en la red de tres barras

Ejemplo original, con datos supuestos: la red es la de la sección 10.2, y la corriente armónica se eligió para el ejemplo.

- a) Separar la corriente de la línea 1-2 en el aporte del generador y el de la red externa.
- b) Si la red externa pasa de $108\angle 0^\circ$ kV a $108\angle{-3^\circ}$ kV, calcular la nueva corriente de la línea 1-2 sin volver a resolver la red.
- c) Si una carga no lineal (un rectificador) en la barra 2 inyecta en la red una corriente de quinta armónica de 25 A de pico, $i_h(t) = 25\cos(5\omega t)$ A, calcular la tensión de quinta armónica en la barra 2, con el banco de capacitores y sin él.
- d) Escribir la tensión total de la barra 2 en función del tiempo.

*Planteo.*
La red es lineal: cada tensión y cada corriente es la suma de los aportes de las fuentes, cada una con las demás apagadas.
Una fuente de otra frecuencia se resuelve en su propio circuito fasorial, con las impedancias de esa frecuencia, y su aporte se suma en el tiempo.

*a) Aportes a la línea 1-2.*
Con la fuente de la red externa apagada (su fuerza electromotriz en corto, pero su reactancia de $j8\,\Omega$ a tierra sigue en el circuito), sólo queda la inyección $\mathbf{I}_1$; con el generador apagado, sólo $\mathbf{I}_3$.
La matriz es la misma en los dos casos, y

$$
\mathbf{I}_{12}' = 938.92\angle{-73.587^\circ}\,\text{A},
\qquad
\mathbf{I}_{12}'' = 860.79\angle 89.915^\circ\,\text{A},
\qquad
\mathbf{I}_{12}' + \mathbf{I}_{12}'' = 269.54\angle{-8.51^\circ}\,\text{A}
$$

Cada aporte por separado es más de tres veces la corriente real, y los dos están casi en oposición.
Por eso sus ángulos llevan tres decimales: como la suma es mucho menor que cada término, con dos decimales resultaría 269.42 A.
Es lo esperable: cuando se apaga una fuente, su barra queda unida a tierra por una reactancia pequeña, y la otra fuente alimenta ese «casi cortocircuito»; las corrientes parciales no son flujos físicos sino términos de una suma, y sólo la suma lo es.

*b) Cambio de una fuente.*
Si la red externa gira $-3^\circ$, su aporte gira lo mismo, porque es proporcional a $\mathbf{E}_R$; el del generador no cambia:

$$
\mathbf{I}_{12} = \mathbf{I}_{12}' + \mathbf{I}_{12}''\,e^{-j3^\circ} = 314.33\angle{-7.52^\circ}\,\text{A}
$$

Un desfase de sólo 3° en la red externa aumenta un 16.6 % la corriente de la línea 1-2: el generador queda relativamente más adelantado y su potencia tiende a circular por esa línea.
Resolver la red completa con $\mathbf{E}_R = 108\angle{-3^\circ}$ kV da el mismo número, y es el fundamento de los factores de sensibilidad que usan los estudios de redes para estimar, sin resolver de nuevo la red, cómo cambian los flujos cuando cambia una inyección.

*c) La quinta armónica.*
La fuerza electromotriz de un generador es senoidal, de 50 Hz: a 250 Hz las dos fuentes de tensión están apagadas, y la única fuente es la corriente armónica.
El circuito fasorial a 250 Hz tiene las mismas ramas, pero cada reactancia inductiva se multiplica por 5 y la del banco se divide por 5 (su susceptancia, $5 \cdot 1 = 5$ mS); las resistencias se suponen iguales a las de 50 Hz.

![Esquema propio: la red de tres barras a 250 Hz. Las líneas son 9.6 Ω y j160 Ω (1-2), 6 Ω y j100 Ω (2-3) y 14.4 Ω y j240 Ω (1-3, por arriba). Las fuerzas electromotrices están en corto: del nodo 1 baja a tierra sólo la reactancia j125 Ω del generador y del nodo 3 sólo la j40 Ω de la red externa. Del nodo 2 bajan en paralelo la carga, 200 Ω y j300 Ω en serie, el banco de j5 mS y la fuente de corriente del rectificador, I_h = 25∠0° A, con la flecha hacia arriba: inyecta la corriente en la barra 2.](img/cap10/esquema-quinta-armonica.png)
Resolviendo $\mathbf{Y}_{\text{bus}}(5\omega)\,\mathbf{V} = [0,\ 25,\ 0]^T$, la impedancia vista desde la barra 2 y la tensión armónica son

$$
\mathbf{Z}_{22}(5\omega) = 121.225\angle 76.20^\circ\,\Omega,
\qquad
\mathbf{V}_{2(5)} = 25 \cdot \mathbf{Z}_{22}(5\omega) = 3030.6\angle 76.20^\circ\,\text{V}
$$

es decir, un 2.85 % de los 106.27 kV de la tensión fundamental.
Sin el banco, la misma impedancia vale $75.99\angle 81.40^\circ\,\Omega$ y la tensión armónica 1900 V (1.79 %): el banco **amplifica** la armónica un 60 %.

La razón se ve barriendo la frecuencia (gráfica): el banco, en paralelo con la reactancia inductiva de la red, forma un circuito resonante en paralelo, cuya impedancia tiene un pico en el orden armónico $h = 8.28$ (414.1 Hz), con 1166.1 Ω.
Una estimación rápida de ese orden es $h \approx \sqrt{1/(X_{\text{red}}\,B)}$, con la reactancia de la red sola vista desde la barra 2 a 50 Hz ($X_{\text{red}} = 18.66\,\Omega$, sin la carga ni el banco) y la susceptancia del banco: da $h \approx 7.32$, que es prácticamente la resonancia sin la carga (7.321); la rama inductiva de la carga desplaza el pico hasta 8.28 y su resistencia lo amortigua (sin carga el pico llegaría a casi 5000 Ω).
A la quinta armónica la red todavía está por debajo de la resonancia, pero en la zona donde el banco ya la aumenta; una armónica de orden 7 vería $353\,\Omega$.

![Gráfica propia: módulo de la impedancia vista desde la barra 2 en función del orden armónico h, entre 1 y 15, con el banco y sin él. Sin el banco, la curva crece casi en línea recta, de 18.2 Ω en h = 1 a 215.5 Ω en h = 15; con el banco parte de 18.5 Ω, tiene un pico de 1166.1 Ω en h = 8.28 (414.1 Hz) y cae después hasta 96.4 Ω en h = 15. En h = 5 se marcan 121.2 Ω con el banco y 76.0 Ω sin él.](img/cap10/grafica-barrido-armonico.png)

*d) La tensión en el tiempo.*

$$
v_2(t) = 106.27\cos(\omega t - 2.84^\circ)\,\text{kV} + 3.031\cos(5\omega t + 76.20^\circ)\,\text{kV},
\qquad
\omega = 100\pi\,\text{rad/s}
$$

Sumar los dos fasores, con $\mathbf{V}_2$ en la forma rectangular de la sección 10.2, daría $106.89\angle{-1.25^\circ}$ kV, un número sin significado físico (con la forma polar de dos decimales, el ángulo resultaría $-1.24^\circ$).

*Verificación.*
Los aportes de a) se suman exactamente a la corriente de la sección 10.2, y b) coincide con la resolución directa.
En ngspice, el mismo circuito a 250 Hz (fuentes de tensión con amplitud nula y una fuente de corriente de 25 A en la barra 2) da $|\mathbf{V}_2| = 3030.6$ V con $76.20^\circ$; un barrido `.ac` de 50 a 750 Hz con 1 A inyectado encuentra el máximo de $|\mathbf{V}_2|$ en 414.1 Hz, con 1166.1 V, es decir 1166.1 Ω.

*Interpretación.*
Este cálculo, repetido para cada orden armónico, es un **estudio de armónicas**: un circuito fasorial por frecuencia y suma en el tiempo, tal como pide la sección.
Como valor de referencia, la norma IEEE 519 recomienda, para barras de entre 69 y 161 kV, que cada tensión armónica individual no supere el 1.5 % de la fundamental: esta carga lo excedería aun sin el banco (1.79 %), y el banco lleva su armónica casi al doble del límite (2.85 %).
Para la optimización de topología la conclusión es que conectar un banco o abrir una línea cambia también la impedancia armónica de las barras, y puede llevar una resonancia cerca de una armónica presente; una maniobra útil a 50 Hz puede ser perjudicial a 250 Hz.

??? example "Código del ejemplo propio 10.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/propio_10_3.cir"
        ```

    === "Python"

        ```python title="propio_10_3.py"
        --8<-- "src/course/apuntes/cap10/propio_10_3.py"
        ```

    === "Octave"

        ```matlab title="propio_10_3.m"
        --8<-- "src/course/apuntes/cap10/propio_10_3.m"
        ```

*Libro: sección 10.4, ejemplos 10.5 y 10.6, figuras 10.12–10.15, pp. 421–424.*

## 10.5 Transformación de fuentes

### La regla

Una fuente de tensión $\mathbf{V}_s$ con una impedancia $\mathbf{Z}_s$ en serie y una fuente de corriente $\mathbf{I}_s$ con la **misma** impedancia en paralelo son intercambiables, siempre que

$$
\mathbf{V}_s = \mathbf{Z}_s\,\mathbf{I}_s
\qquad\Longleftrightarrow\qquad
\mathbf{I}_s = \frac{\mathbf{V}_s}{\mathbf{Z}_s}
\tag{10.1}
$$

La flecha de la fuente de corriente apunta hacia el borne que en la fuente de tensión es el positivo.

![Figura 10.16: a la izquierda, una fuente de tensión Vs, con el más arriba, en serie con una impedancia Zs entre los terminales a y b, con la leyenda Vs = Zs Is; una flecha doble la vincula con el circuito de la derecha: una fuente de corriente Is, con la flecha hacia arriba, en paralelo con la impedancia Zs entre a y b, con la leyenda Is = Vs/Zs.](img/cap10/fig-10-16.png)

Es la misma regla de la sección 4.4, con impedancias y fasores en lugar de resistencias y números reales.

La relación (10.1) se obtiene al exigir que las dos formas impongan la misma relación entre la tensión $\mathbf{V}$ de los terminales a-b y la corriente $\mathbf{I}$ que sale por a hacia el circuito externo.
En la forma serie, la LTK da la tensión de los terminales como la de la fuente menos la caída en la impedancia; en la forma paralelo, la LCK da la corriente de los terminales como la de la fuente menos la que se desvía por la impedancia:

$$
\text{serie:}\quad \mathbf{V} = \mathbf{V}_s - \mathbf{Z}_s\,\mathbf{I},
\qquad\qquad
\text{paralelo:}\quad \mathbf{I} = \mathbf{I}_s - \frac{\mathbf{V}}{\mathbf{Z}_p}
\;\Rightarrow\;
\mathbf{V} = \mathbf{Z}_p\,\mathbf{I}_s - \mathbf{Z}_p\,\mathbf{I}
$$

Las dos expresiones coinciden para toda corriente $\mathbf{I}$ sólo si $\mathbf{Z}_p = \mathbf{Z}_s$ y $\mathbf{V}_s = \mathbf{Z}_s\mathbf{I}_s$.
Los dos casos extremos lo confirman: a circuito abierto ($\mathbf{I} = 0$) las dos formas dan $\mathbf{V} = \mathbf{V}_s$, y en cortocircuito ($\mathbf{V} = 0$), $\mathbf{I} = \mathbf{V}_s/\mathbf{Z}_s = \mathbf{I}_s$.
Como $\mathbf{Z}_s$ es compleja, la fuente transformada cambia de módulo y también de fase: una fuente de tensión detrás de una reactancia inductiva $jX$ equivale a una fuente de corriente atrasada 90° respecto de ella.

Dos precauciones:

- la equivalencia vale **sólo hacia afuera**: cualquier circuito conectado entre a y b ve la misma tensión y la misma corriente, pero lo que ocurre dentro de cada forma (la corriente en $\mathbf{Z}_s$, la potencia que absorbe) es distinto;
- una fuente ideal no se transforma: una fuente de tensión sin impedancia en serie daría una corriente infinita, y una de corriente sin impedancia en paralelo, una tensión infinita.

La técnica sirve para reducir un circuito paso a paso: se transforma una fuente, se combinan las impedancias que quedaron en paralelo (o en serie), se vuelve a transformar, y así hasta que queda un divisor.
La regla para elegir cada transformación es buscar la combinación que habilita: una fuente de tensión con impedancia en serie se pasa a fuente de corriente cuando a continuación hay una rama en paralelo, y una fuente de corriente con impedancia en paralelo se pasa a fuente de tensión cuando lo que sigue está en serie.
La rama donde está la incógnita no se incluye en ninguna transformación, porque la equivalencia no conserva lo que ocurre dentro de la parte transformada.
Una fuente dependiente también se transforma, con la misma regla, siempre que su variable de control quede fuera de la parte transformada.

### Ejemplo 10.7 del libro: ida y vuelta

Se pide $\mathbf{V}_x$, la tensión del resistor de 10 Ω del circuito de la figura 10.17, con transformaciones de fuentes (p. 425).

![Figura 10.17: a la izquierda, la fuente de 20∠−90° V con el + arriba; arriba, un resistor de 5 Ω hasta un nodo del que baja una rama de 3 Ω y j4 Ω en serie; de ese nodo siguen, arriba, un resistor de 4 Ω y un capacitor de −j13 Ω hasta la rama derecha, donde baja un resistor de 10 Ω con la tensión V_x (+ arriba).](img/cap10/fig-10-17.png)

*Planteo.*
La fuente tiene 5 Ω en serie, y a continuación hay una rama en paralelo, la de $3 + j4\,\Omega$.
Mientras la fuente esté en forma serie, esa rama no se puede combinar con nada; en forma paralelo, los 5 Ω y la rama quedan en paralelo entre sí.
El plan es transformar, combinar el paralelo y volver a transformar, para que todo quede en serie con la rama de la incógnita.

*Primera transformación.*
La fuente de $20\angle{-90^\circ}$ V con 5 Ω en serie equivale a una fuente de corriente con 5 Ω en paralelo:

$$
\mathbf{I}_s = \frac{20\angle{-90^\circ}}{5} = 4\angle{-90^\circ} = -j4\,\text{A}
$$

*Combinación.*
Los 5 Ω quedan en paralelo con la rama de $3 + j4\,\Omega$:

$$
\mathbf{Z}_1 = \frac{5\,(3 + j4)}{5 + 3 + j4} = \frac{15 + j20}{8 + j4} = \frac{(15 + j20)(8 - j4)}{80} = \frac{200 + j100}{80} = 2.5 + j1.25\,\Omega
$$

*Segunda transformación.*
La fuente de corriente con $\mathbf{Z}_1$ en paralelo vuelve a ser una fuente de tensión con $\mathbf{Z}_1$ en serie:

$$
\mathbf{V}_s = \mathbf{I}_s\,\mathbf{Z}_1 = -j4\,(2.5 + j1.25) = 5 - j10\,\text{V}
$$

*Divisor de tensión.*
Queda un solo lazo, con la fuente de $5 - j10$ V y las impedancias $\mathbf{Z}_1$, 4 Ω, $-j13\,\Omega$ y 10 Ω en serie, cuya suma es $16.5 - j11.75\,\Omega$:

$$
\mathbf{V}_x = \frac{10}{16.5 - j11.75}\,(5 - j10) = \frac{10 \cdot 11.180\angle{-63.435^\circ}}{20.256\angle{-35.455^\circ}} = 5.519\angle{-27.98^\circ}\,\text{V}
$$

que el libro redondea a $-28^\circ$; en forma rectangular, $\mathbf{V}_x = 4.874 - j2.589$ V.

*Verificación.*
Una sola ecuación nodal en el circuito original da el mismo resultado sin transformar nada.
Sea $\mathbf{V}_N$ la tensión del nodo donde se unen el resistor de 5 Ω, la rama de $3 + j4\,\Omega$ y la rama serie de $4 - j13 + 10 = 14 - j13\,\Omega$ que termina en el resistor de 10 Ω:

$$
\frac{\mathbf{V}_N - (-j20)}{5} + \frac{\mathbf{V}_N}{3 + j4} + \frac{\mathbf{V}_N}{14 - j13} = 0
$$

Las tres admitancias son $0.2$, $0.12 - j0.16$ y $0.03836 + j0.03562$ S, que suman $0.35836 - j0.12438$ S, y

$$
\mathbf{V}_N = \frac{-j4}{0.35836 - j0.12438} = 3.458 - j9.962\,\text{V},
\qquad
\mathbf{V}_x = \mathbf{V}_N\,\frac{10}{14 - j13} = 4.874 - j2.589\,\text{V}
$$

El numerador $-j4$ A de la ecuación nodal es la corriente $\mathbf{I}_s$ de la primera transformación: escribir la ecuación de un nodo con una fuente de tensión y su impedancia en serie es transformar la fuente de manera implícita, como se dijo en la sección 10.2.

*Lo que la transformación no conserva.*
En el circuito original, por el resistor de 5 Ω circula $(-j20 - \mathbf{V}_N)/5 = -0.692 - j2.008$ A, de 2.12 A de módulo; en la forma transformada, por el mismo resistor en paralelo circula $\mathbf{V}_N/5$, de 2.11 A de módulo pero con otra fase ($-70.86^\circ$ en lugar de $-109.0^\circ$), y en la última forma ese resistor ya no existe por separado.
La tensión $\mathbf{V}_x$, que está fuera de la parte transformada, es la misma en las tres.

??? example "Código del ejemplo 10.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_7.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_7.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_7.m"
        ```

#### Problema de práctica 10.7: dos transformaciones y un divisor de corriente

Se pide $\mathbf{I}_o$ en el circuito de la figura 10.19, con transformaciones de fuentes (p. 426).
Respuesta del libro: $\mathbf{I}_o = 3.288\angle 99.46^\circ$ A.

![Figura 10.19: a la izquierda, una fuente de corriente de 4∠90° A con la flecha hacia arriba; junto a ella baja una rama de 4 Ω y −j3 Ω en serie; arriba, un resistor de 2 Ω y un inductor de j1 Ω en serie llegan a un nodo del que baja un inductor de j5 Ω; a la derecha, una rama de 1 Ω y −j2 Ω en serie por la que baja la corriente I_o.](img/cap10/fig-10-19.png)

*Planteo.*
La fuente de corriente tiene en paralelo la rama de $4 - j3\,\Omega$, y a continuación hay una rama en serie, la de $2 + j1\,\Omega$: conviene pasarla a fuente de tensión.
Después, la fuente de tensión con su impedancia en serie queda frente a dos ramas en paralelo, el inductor de $j5\,\Omega$ y la rama de $\mathbf{I}_o$: conviene volver a la forma de corriente y terminar con un divisor de corriente.
La rama de $1 - j2\,\Omega$, donde está la incógnita, no entra en ninguna transformación.

*Ecuaciones.*
Primera transformación y suma en serie:

$$
\mathbf{V}_s = 4\angle 90^\circ \cdot (4 - j3) = j4\,(4 - j3) = 12 + j16\,\text{V},
\qquad
\mathbf{Z}_s = (4 - j3) + (2 + j1) = 6 - j2\,\Omega
$$

Segunda transformación:

$$
\mathbf{I}_s' = \frac{12 + j16}{6 - j2} = \frac{(12 + j16)(6 + j2)}{40} = 1 + j3\,\text{A}
$$

en paralelo con $6 - j2\,\Omega$, con $j5\,\Omega$ y con la rama de $\mathbf{I}_o$.

*Solución.*
Las dos primeras ramas en paralelo valen $(6 - j2) \parallel j5 = (10 + j30)/(6 + j3) = 3.3333 + j3.3333\,\Omega$, y el divisor de corriente con la rama de $1 - j2\,\Omega$ da

$$
\mathbf{I}_o = (1 + j3)\,\frac{3.3333 + j3.3333}{3.3333 + j3.3333 + 1 - j2} = \frac{-6.6667 + j13.3333}{4.3333 + j1.3333} = -0.5405 + j3.2432 = 3.288\angle 99.46^\circ\,\text{A}
$$

*Verificación.*
En el circuito original, sin transformar, el inductor de $j5\,\Omega$ y la rama de $\mathbf{I}_o$ forman $\mathbf{Z}_b = j5 \parallel (1 - j2) = 2.5 - j2.5\,\Omega$.
La corriente de la fuente se reparte entre la rama de $4 - j3\,\Omega$ y la serie $2 + j1 + \mathbf{Z}_b = 4.5 - j1.5\,\Omega$; por esta última circulan

$$
\mathbf{I}_b = j4\,\frac{4 - j3}{(4 - j3) + (4.5 - j1.5)} = \frac{12 + j16}{8.5 - j4.5} = 0.3243 + j2.0541\,\text{A}
$$

la tensión del nodo del inductor es $\mathbf{I}_b\mathbf{Z}_b = 5.9459 + j4.3243$ V, e $\mathbf{I}_o = (5.9459 + j4.3243)/(1 - j2) = -0.5405 + j3.2432$ A, el mismo fasor.
El numerador $12 + j16$ V del divisor es la fuente de tensión de la primera transformación, igual que en el ejemplo 10.7.

??? example "Código del problema de práctica 10.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_7.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_7.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_7.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_7.m"
        ```

### Ejemplo propio 10.4: el generador como fuente de corriente

Ejemplo original, con los datos supuestos del generador de la red de la sección 10.2.
El generador de la barra 1 se representa con su fuerza electromotriz $\mathbf{E}_G = 112\angle 6^\circ$ kV detrás de una reactancia de $j25\,\Omega$ (que reúne la del generador y la de su transformador elevador), y en la red está entregando su corriente con la barra a $\mathbf{V}_1 = 110.02\angle 1.50^\circ$ kV, es decir $109.9778 + j2.8740$ kV en la forma rectangular de la sección 10.2, que es la que se usa abajo.

- a) Obtener la forma de Norton del generador y dar un significado físico a su corriente.
- b) Comprobar que las dos formas entregan a la barra la misma corriente.
- c) Comparar la corriente por la reactancia en una y otra forma.

![Esquema propio: el generador visto desde la barra 1, en dos formas equivalentes unidas por una flecha doble. A la izquierda, la forma de Thevenin: la fuente E_G = 112∠6° kV, con el + arriba, en serie con la reactancia j25 Ω hasta el borne de la barra 1; la corriente I_G sale hacia la barra y entre el borne y la tierra está la tensión V_1, con el + arriba. A la derecha, la forma de Norton: la fuente de corriente I_N = 4480∠−84° A, con la flecha hacia arriba, en paralelo con la misma reactancia j25 Ω, por la que baja la corriente V_1/j25; al borne de la barra 1 sale la misma I_G con la misma tensión V_1.](img/cap10/esquema-generador-norton.png)

*Planteo.*
La transformación de fuentes reemplaza la fuente de tensión en serie con su impedancia por una fuente de corriente igual al cociente de las dos, en paralelo con la misma impedancia.
Las dos formas son equivalentes en los bornes, pero no en su interior.

*a) Forma de Norton.*
Con (10.1),

$$
\mathbf{I}_N = \frac{\mathbf{E}_G}{j25} = \frac{112\,000\angle 6^\circ}{25\angle 90^\circ} = 4480\angle{-84^\circ}\,\text{A}
$$

en paralelo con $j25\,\Omega$, es decir, una admitancia de $-j40$ mS de la barra a tierra.
Es exactamente lo que se usó al formar $\mathbf{Y}_{\text{bus}}$ en la sección 10.2: $-j40$ mS en el elemento diagonal de la barra 1 e $\mathbf{I}_N$ en el vector de inyecciones.
Su significado: si la barra 1 se uniera a tierra por un cortocircuito franco, toda la corriente de la fuente circularía por el corto y ninguna por la reactancia en paralelo, así que $\mathbf{I}_N$ es la **corriente que el generador aporta a un cortocircuito en sus bornes**: 4480 A de pico, 3168 A eficaces.

*b) Corriente en la barra.*
En la forma de Thevenin,

$$
\mathbf{I}_G = \frac{\mathbf{E}_G - \mathbf{V}_1}{j25} = 357.79\angle{-9.06^\circ}\,\text{A}
$$

En la de Norton, a la corriente de la fuente se le resta la que se desvía por la reactancia en paralelo, $\mathbf{V}_1/(j25) = 114.960 - j4399.112$ A, es decir $4400.6\angle{-88.50^\circ}$ A:

$$
\mathbf{I}_G = \mathbf{I}_N - \frac{\mathbf{V}_1}{j25} = (468.288 - j4455.458) - (114.960 - j4399.112) = 353.328 - j56.346 = 357.79\angle{-9.06^\circ}\,\text{A}
$$

El resultado es el mismo, como debe ser, aunque en la segunda forma sea la diferencia de dos corrientes doce veces mayores.
Por eso la resta se hace en forma rectangular y con tres decimales: con las formas polares, $4480\angle{-84^\circ} - 4400.6\angle{-88.50^\circ}$ da $357.56\angle{-9.07^\circ}$ A, porque las tres milésimas de grado que se pierden al redondear el ángulo de 4400.6 A ya cambian la diferencia en unos 0.23 A.

*c) Lo que ocurre en el interior.*
Por la reactancia circulan 357.8 A en la forma serie y 4400.6 A en la forma paralelo.
Con la potencia compleja del capítulo 11 ($\tfrac{1}{2}\mathbf{V}\mathbf{I}^*$ por fase, con fasores de pico), la reactancia absorbe 4.8 Mvar trifásicos en una forma y 726.2 Mvar en la otra, aunque en los bornes las dos entregan lo mismo, $58.04 + j10.82$ MVA.
Ninguna de las dos formas da información confiable sobre el interior de la máquina: son modelos de lo que ve la red.

*Verificación.*
En ngspice, reemplazando la fuente de tensión del generador y su inductor en serie por una fuente de corriente de $4480\angle{-84^\circ}$ A y el mismo inductor a tierra, las tensiones de las tres barras no cambian en ninguna de sus cifras (110 015 V con 1.497°, 106 274 V con $-2.844^\circ$, 107 943 V con $-0.559^\circ$).

*Interpretación.*
Los programas de redes guardan cada generador en la forma de Norton porque así entra en el análisis nodal sin agregar nodos ni ecuaciones: su admitancia va a la diagonal y su corriente al vector de inyecciones.
En los estudios de cortocircuito, la reactancia que se usa es la llamada subtransitoria del generador, y la corriente de Norton es su aporte inicial a la falla; la red externa de la barra 3 se trata igual, y su $\mathbf{E}_R/(j8) = 13\,500\angle{-90^\circ}$ A muestra que es mucho más «fuerte» que el generador.

??? example "Código del ejemplo propio 10.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/propio_10_4.cir"
        ```

    === "Python"

        ```python title="propio_10_4.py"
        --8<-- "src/course/apuntes/cap10/propio_10_4.py"
        ```

    === "Octave"

        ```matlab title="propio_10_4.m"
        --8<-- "src/course/apuntes/cap10/propio_10_4.m"
        ```

*Libro: sección 10.5, ecuación (10.1), figuras 10.16–10.19, ejemplo 10.7, pp. 424–426.*

## 10.6 Circuitos equivalentes de Thevenin y Norton

### Los dos equivalentes

Visto desde dos terminales a-b, cualquier circuito lineal de ca a una frecuencia se comporta como una fuente de tensión $\mathbf{V}_{\text{Th}}$ en serie con una impedancia $\mathbf{Z}_{\text{Th}}$ (figura 10.20) o como una fuente de corriente $\mathbf{I}_N$ en paralelo con una impedancia $\mathbf{Z}_N$ (figura 10.21).

![Figura 10.20: un bloque rotulado «Circuito lineal» con terminales a y b, y una flecha hacia su equivalente: una fuente de tensión V_Th, con el más arriba, en serie con una impedancia Z_Th que llega al terminal a; el terminal b sale del borne negativo.](img/cap10/fig-10-20.png)

![Figura 10.21: el mismo bloque «Circuito lineal» con terminales a y b, y una flecha hacia su equivalente: una fuente de corriente I_N, con la flecha hacia arriba, en paralelo con una impedancia Z_N entre los terminales a y b.](img/cap10/fig-10-21.png)

Las dos formas son una transformación de fuentes una de la otra:

$$
\mathbf{V}_{\text{Th}} = \mathbf{Z}_N\,\mathbf{I}_N,
\qquad
\mathbf{Z}_{\text{Th}} = \mathbf{Z}_N
\tag{10.2}
$$

$\mathbf{V}_{\text{Th}}$ es la tensión a circuito abierto entre a y b, e $\mathbf{I}_N$ la corriente que circula por un cortocircuito entre a y b (de a hacia b).

La existencia del equivalente es una consecuencia de la superposición.
Si por el terminal a sale una corriente $\mathbf{I}$ hacia un circuito externo cualquiera, la tensión $\mathbf{V}$ entre a y b es la suma de dos aportes: el de las fuentes internas con $\mathbf{I} = 0$, que es la tensión a circuito abierto, y el de la corriente $\mathbf{I}$ con las fuentes internas independientes apagadas, que es proporcional a $\mathbf{I}$:

$$
\mathbf{V} = \mathbf{V}_{\text{Th}} - \mathbf{Z}_{\text{Th}}\,\mathbf{I}
$$

Ésta es la relación entre tensión y corriente de una fuente $\mathbf{V}_{\text{Th}}$ en serie con $\mathbf{Z}_{\text{Th}}$, la misma de la forma serie de la sección 10.5.
De ella se obtienen las tres maneras de obtener la impedancia, como en cd:

- **apagar las fuentes independientes** y combinar las impedancias vistas desde a-b (sólo si no hay fuentes dependientes): con $\mathbf{V}_{\text{Th}} = 0$, el circuito es una impedancia pasiva;
- **conectar una fuente de prueba** entre a y b, con las independientes apagadas y las dependientes activas, y calcular $\mathbf{Z}_{\text{Th}} = \mathbf{V}_{\text{prueba}}/\mathbf{I}_{\text{prueba}}$, con la corriente de prueba **entrando** por a; la fuente puede ser de tensión o de corriente y de cualquier valor, porque sólo interesa el cociente;
- **dividir** $\mathbf{Z}_{\text{Th}} = \mathbf{V}_{\text{Th}}/\mathbf{I}_N$, si ya se tienen las dos: es la relación de arriba con $\mathbf{V} = 0$.

Las fuentes dependientes no se apagan porque no son fuentes del vector de la derecha de las ecuaciones, sino parte de la matriz: modifican la impedancia que se ve desde los terminales.
Con ellas, $\mathbf{Z}_{\text{Th}}$ puede no parecerse a ninguna combinación de las impedancias del circuito (ejemplo 10.9), e incluso tener parte real negativa.

La novedad en ca es que $\mathbf{Z}_{\text{Th}}$ es compleja (puede ser inductiva o capacitiva) y que el equivalente vale **para una sola frecuencia**.
Con fuentes de varias frecuencias hay que calcular un equivalente para cada una (las impedancias cambian con $\omega$), y esos equivalentes no se pueden combinar en uno solo.

Como toda equivalencia de terminales, el equivalente reproduce la tensión y la corriente de cualquier carga conectada entre a y b, pero no lo que ocurre en el interior del circuito reemplazado: la potencia que disipa $\mathbf{Z}_{\text{Th}}$ no es la que disipan los resistores del circuito original.
Conviene usarlo cuando interesa una sola rama y se quiere probar con varias cargas (el ejemplo de la barra, más abajo), y elegir entre Thevenin y Norton según la carga: con una carga en serie conviene la forma de Thevenin (un divisor de tensión), y con una en paralelo, la de Norton (un divisor de corriente).

### Ejemplo 10.8 del libro: un puente visto desde su diagonal

Se pide el equivalente de Thevenin entre a y b en el circuito de la figura 10.22, alimentado con $120\angle 75^\circ$ V (pp. 426–428).

![Figura 10.22: una fuente de 120∠75° V a la izquierda, con su borne positivo unido al nodo d y el negativo al nodo f; entre d y f hay dos ramas en forma de rombo: por la izquierda, −j6 Ω de d a e y 8 Ω de e a f; por la derecha, 4 Ω de d a c y j12 Ω de c a f; el terminal a sale del nodo e y el b del nodo c.](img/cap10/fig-10-22.png)

*Impedancia.*
Con la fuente en corto, d y f son el mismo nodo.
Desde a se ven $-j6\,\Omega$ y $8\,\Omega$ en paralelo (los dos van de e al nodo d-f), y desde b, $4\,\Omega$ y $j12\,\Omega$ en paralelo; los dos paralelos quedan en serie entre a y b:

$$
\mathbf{Z}_{\text{Th}} = (-j6 \parallel 8) + (4 \parallel j12) = (2.88 - j3.84) + (3.6 + j1.2) = 6.48 - j2.64\,\Omega
$$

*Tensión.*
Tomando f como referencia, cada rama del rombo es un divisor de la tensión de la fuente:

$$
\mathbf{V}_e = 120\angle 75^\circ\,\frac{8}{8 - j6} = 96\angle 111.87^\circ\,\text{V},
\qquad
\mathbf{V}_c = 120\angle 75^\circ\,\frac{j12}{4 + j12} = 113.84\angle 93.43^\circ\,\text{V}
$$

$$
\mathbf{V}_{\text{Th}} = \mathbf{V}_e - \mathbf{V}_c = -28.94 - j24.55 = 37.95\angle{-139.70^\circ}\,\text{V}
$$

que es el $37.95\angle 220.31^\circ$ V del libro escrito con el ángulo entre $-180^\circ$ y $180^\circ$ (sin redondeos intermedios, $220.30^\circ$).
El libro llega al mismo número con la LTK por el lazo b-c-d-e-a-b; aquí basta con restar dos divisores.

*Norton y verificación.*
$\mathbf{I}_N = \mathbf{V}_{\text{Th}}/\mathbf{Z}_{\text{Th}} = 5.423\angle{-117.53^\circ}$ A.
En ngspice, con $\omega = 1$ rad/s ($-j6\,\Omega \to 1/6$ F, $j12\,\Omega \to 12$ H), la tensión entre e y c a circuito abierto es $-28.939 - j24.546$ V y la corriente por un corto de a a b es $-2.5066 - j4.8092$ A, los dos valores de arriba.

??? example "Código del ejemplo 10.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_8.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_8.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_8.m"
        ```

#### Problema de práctica 10.8: Thevenin con un resistor en el terminal b

Se pide el equivalente de Thevenin entre los terminales a y b del circuito de la figura 10.24 (p. 428).
Respuesta del libro: $\mathbf{Z}_{\text{Th}} = 12.4 - j3.2\,\Omega$ y $\mathbf{V}_{\text{Th}} = 18.97\angle{-51.57^\circ}$ V.

![Figura 10.24: a la izquierda, una fuente de 30∠20° V con el + arriba; arriba, un resistor de 6 Ω y un inductor de j2 Ω en serie llegan al terminal a, del que baja un capacitor de −j4 Ω a la línea inferior; el terminal b, a la derecha de a, baja por un resistor de 10 Ω hasta la misma línea inferior.](img/cap10/fig-10-24.png)

*Planteo.*
No hay fuentes dependientes: la impedancia se obtiene apagando la fuente y combinando, y la tensión, a circuito abierto.
El resistor de 10 Ω está entre b y la línea inferior; con los terminales abiertos no lo recorre corriente, y b queda a la tensión de esa línea.

*Ecuaciones.*
Con la fuente en corto, desde a se ven la rama de $6 + j2\,\Omega$ y el capacitor en paralelo, hasta la línea inferior, y de allí los 10 Ω hasta b:

$$
\mathbf{Z}_{\text{Th}} = (6 + j2) \parallel (-j4) + 10,
\qquad
\mathbf{V}_{\text{Th}} = 30\angle 20^\circ\,\frac{-j4}{6 + j2 - j4}
$$

*Solución.*

$$
(6 + j2) \parallel (-j4) = \frac{8 - j24}{6 - j2} = \frac{(8 - j24)(6 + j2)}{40} = 2.4 - j3.2\,\Omega,
\qquad
\mathbf{Z}_{\text{Th}} = 12.4 - j3.2\,\Omega
$$

$$
\mathbf{V}_{\text{Th}} = \frac{30\angle 20^\circ \cdot 4\angle{-90^\circ}}{6.3246\angle{-18.43^\circ}} = 18.97\angle{-51.57^\circ}\,\text{V} = 11.7945 - j14.8623\,\text{V}
$$

*Verificación.*
La corriente de un cortocircuito entre a y b, calculada en el circuito original, tiene que ser $\mathbf{V}_{\text{Th}}/\mathbf{Z}_{\text{Th}}$.
Con a y b unidos, el resistor de 10 Ω queda en paralelo con el capacitor: $10 \parallel (-j4) = 1.3793 - j3.4483\,\Omega$.
La tensión de a es $30\angle 20^\circ \cdot (1.3793 - j3.4483)/(7.3793 - j1.4483) = 11.8178 - j8.9360$ V, y por el corto (es decir, por el resistor de 10 Ω) circulan $1.1818 - j0.8936$ A.
El cociente $(11.7945 - j14.8623)/(1.1818 - j0.8936)$ es $12.4 - j3.2\,\Omega$, la impedancia de arriba.

??? example "Código del problema de práctica 10.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_8.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_8.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_8.m"
        ```

### Ejemplo 10.9 del libro: Thevenin con una fuente dependiente

Se pide el equivalente de Thevenin entre a y b del circuito de la figura 10.25, que tiene una fuente de corriente de $15\angle 0^\circ$ A y una fuente de corriente controlada por la corriente $\mathbf{I}_o$ de una de sus ramas (pp. 428–429).

![Figura 10.25: a la izquierda, una fuente de corriente de 15∠0° A con la flecha hacia arriba; de la línea superior baja una rama de 2 Ω y −j4 Ω en serie, por la que baja la corriente I_o; arriba, un resistor de 4 Ω y un inductor de j3 Ω en serie llegan al terminal a; entre a y el terminal b, en la línea inferior, una fuente de corriente controlada 0.5I_o con la flecha hacia abajo.](img/cap10/fig-10-25.png)

*Planteo.*
La fuente controlada impide el primer camino: no se pueden apagar todas las fuentes y combinar impedancias.
Se calcula la tensión a circuito abierto con las leyes de Kirchhoff, y la impedancia, con una fuente de prueba.
La referencia es la línea inferior, que es el terminal b; el nodo superior, donde se unen la fuente de 15 A, la rama de $2 - j4\,\Omega$ y la rama de $4 + j3\,\Omega$, se llama aquí T.

*Tensión de Thevenin.*
Con a y b abiertos, la fuente controlada queda en serie con la rama de $4 + j3\,\Omega$, de modo que esa rama conduce $0.5\,\mathbf{I}_o$ de T hacia a.
La LCK en T reparte los 15 A entre las dos ramas:

$$
15 = \mathbf{I}_o + 0.5\,\mathbf{I}_o
\qquad\Rightarrow\qquad
\mathbf{I}_o = 10\,\text{A}
$$

La tensión de T es la de la rama por la que baja $\mathbf{I}_o$, y la del terminal a es la de T menos la caída en la rama de $4 + j3\,\Omega$:

$$
\mathbf{V}_T = 10\,(2 - j4) = 20 - j40\,\text{V},
\qquad
\mathbf{V}_{\text{Th}} = \mathbf{V}_T - 5\,(4 + j3) = (20 - j40) - (20 + j15) = -j55\,\text{V}
$$

es decir, $55\angle{-90^\circ}$ V.

*Impedancia de Thevenin.*
Se abre la fuente de 15 A y se conecta entre a y b una fuente de corriente de prueba $\mathbf{I}_s$ que entra por a.
El libro elige 3 A porque así la corriente de control resulta entera; cualquier valor da el mismo cociente.
En el terminal a, la corriente de prueba se reparte entre la fuente controlada, que conduce $0.5\,\mathbf{I}_o$ hacia b, y la rama de $4 + j3\,\Omega$; lo que entra por esa rama llega a T y, como la fuente de 15 A está abierta, baja completo por la rama de $2 - j4\,\Omega$: es $\mathbf{I}_o$.

$$
\mathbf{I}_s = \mathbf{I}_o + 0.5\,\mathbf{I}_o
\qquad\Rightarrow\qquad
\mathbf{I}_o = \frac{\mathbf{I}_s}{1.5} = 2\,\text{A}
$$

La tensión de la fuente de prueba es la caída de $\mathbf{I}_o$ en las dos ramas, que quedan en serie:

$$
\mathbf{V}_s = \mathbf{I}_o\,(4 + j3 + 2 - j4) = 2\,(6 - j) = 12 - j2\,\text{V},
\qquad
\mathbf{Z}_{\text{Th}} = \frac{\mathbf{V}_s}{\mathbf{I}_s} = \frac{12 - j2}{3} = 4 - j0.667\,\Omega
$$

Sin la fuente controlada, la impedancia vista desde a-b sería la serie de las dos ramas, $6 - j\,\Omega$.
La fuente controlada desvía un tercio de la corriente de prueba, y por las ramas sólo circulan los dos tercios restantes: la impedancia es $\tfrac{2}{3}(6 - j) = 4 - j0.667\,\Omega$.

*Norton y verificación.*
Con los dos valores, $\mathbf{I}_N = \mathbf{V}_{\text{Th}}/\mathbf{Z}_{\text{Th}} = -j55/(4 - j0.667) = 2.230 - j13.378 = 13.56\angle{-80.54^\circ}$ A.
El tercer camino permite comprobarlo de manera independiente, calculando la corriente de cortocircuito en el circuito original.
Con a y b unidos, el terminal a queda a la tensión de la referencia, y las ramas de $2 - j4\,\Omega$ y $4 + j3\,\Omega$ tienen las dos la tensión $\mathbf{V}_T$: la segunda conduce $\mathbf{I}_o\,(2 - j4)/(4 + j3) = (-0.16 - j0.88)\,\mathbf{I}_o$.
La LCK en T y la LCK en a dan

$$
15 = \mathbf{I}_o + (-0.16 - j0.88)\,\mathbf{I}_o
\qquad\Rightarrow\qquad
\mathbf{I}_o = \frac{15}{0.84 - j0.88} = 8.514 + j8.919\,\text{A}
$$

$$
\mathbf{I}_N = (-0.16 - j0.88)\,\mathbf{I}_o - 0.5\,\mathbf{I}_o = (-0.66 - j0.88)(8.514 + j8.919) = 2.230 - j13.378\,\text{A}
$$

el mismo fasor, y entonces $\mathbf{V}_{\text{Th}}/\mathbf{I}_N = 4 - j0.667\,\Omega$ sin haber usado la fuente de prueba.
La corriente de control vale 10 A a circuito abierto, 2 A con la fuente de prueba y $12.33\angle 46.33^\circ$ A en cortocircuito: cambia con lo que se conecte entre a y b, y por eso la fuente controlada no se puede reemplazar por un valor fijo.

??? example "Código del ejemplo 10.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_9.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_9.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_9.m"
        ```

#### Problema de práctica 10.9: Thevenin con una fuente controlada por tensión

Se pide el equivalente de Thevenin entre los terminales a y b del circuito de la figura 10.27 (p. 429).
Respuesta del libro: $\mathbf{Z}_{\text{Th}} = 4.473\angle{-7.64^\circ}\,\Omega$ y $\mathbf{V}_{\text{Th}} = 7.35\angle 72.9^\circ$ V.

![Figura 10.27: a la izquierda, un nodo del que baja a la línea inferior una rama de −j2 Ω y 4 Ω en serie; de ese nodo, por arriba, un resistor de 8 Ω y un inductor de j4 Ω en serie, con la tensión V_o marcada (+ a la izquierda), llegan a la derecha; por el medio, una fuente de corriente de 5∠0° A con la flecha hacia la derecha une el mismo nodo con el terminal a; del terminal a baja a la línea inferior, que es el terminal b, una fuente de corriente controlada 0.2V_o con la flecha hacia arriba.](img/cap10/fig-10-27.png)

*Planteo.*
Se llama L al nodo de la izquierda; la rama superior y la fuente de 5 A terminan las dos en el terminal a.
Con la línea inferior (el terminal b) como referencia, $\mathbf{Z}_1 = 4 - j2\,\Omega$ es la rama de L a la referencia y $\mathbf{Z}_2 = 8 + j4\,\Omega$ la de L hasta a, con $\mathbf{V}_o = \mathbf{V}_L - \mathbf{V}_a$.
La fuente controlada impide combinar impedancias: $\mathbf{V}_{\text{Th}}$ se obtiene a circuito abierto y $\mathbf{Z}_{\text{Th}}$, con una fuente de prueba.

*Tensión de Thevenin.*
Con a y b abiertos, en el terminal a llegan la corriente de la rama superior, $\mathbf{V}_o/\mathbf{Z}_2$, los 5 A y la corriente de la fuente controlada, y no sale nada:

$$
\frac{\mathbf{V}_o}{\mathbf{Z}_2} + 5 + 0.2\,\mathbf{V}_o = 0
\qquad\Rightarrow\qquad
\mathbf{V}_o = \frac{-5}{0.1 - j0.05 + 0.2} = \frac{-5}{0.3 - j0.05} = -16.2162 - j2.7027\,\text{V}
$$

En la referencia, la corriente que sale por la fuente controlada es la que llega por $\mathbf{Z}_1$: $\mathbf{V}_L/\mathbf{Z}_1 = 0.2\,\mathbf{V}_o$, de modo que

$$
\mathbf{V}_L = 0.2\,(4 - j2)\,\mathbf{V}_o = -14.0541 + j4.3243\,\text{V},
\qquad
\mathbf{V}_{\text{Th}} = \mathbf{V}_L - \mathbf{V}_o = 2.1622 + j7.0270 = 7.352\angle 72.90^\circ\,\text{V}
$$

*Impedancia de Thevenin.*
Se abre la fuente de 5 A y se conecta una fuente de prueba de 1 A que entra por a.
La LCK en a da $1 + \mathbf{V}_o/\mathbf{Z}_2 + 0.2\,\mathbf{V}_o = 0$, es decir $\mathbf{V}_o = -1/(0.3 - j0.05) = -3.2432 - j0.5405$ V.
En L, la corriente que baja por $\mathbf{Z}_1$ es la que llega por la rama superior: $\mathbf{V}_L = -(\mathbf{Z}_1/\mathbf{Z}_2)\,\mathbf{V}_o = -(0.3 - j0.4)\,\mathbf{V}_o$.
La tensión de la fuente de prueba es $\mathbf{V}_a = \mathbf{V}_L - \mathbf{V}_o = -(1.3 - j0.4)\,\mathbf{V}_o$, y con 1 A

$$
\mathbf{Z}_{\text{Th}} = \frac{1.3 - j0.4}{0.3 - j0.05} = 4.4324 - j0.5946 = 4.472\angle{-7.64^\circ}\,\Omega
$$

(el libro escribe $4.473\angle{-7.64^\circ}\,\Omega$; la diferencia está en la última cifra).

*Verificación.*
La corriente de cortocircuito de a hacia b, calculada en el circuito original, tiene que valer $\mathbf{V}_{\text{Th}}/\mathbf{Z}_{\text{Th}}$.
Con a unido a la referencia, $\mathbf{V}_o = \mathbf{V}_L$, y la LCK en L da $\mathbf{V}_L\,(1/\mathbf{Z}_1 + 1/\mathbf{Z}_2) = -5$, es decir $\mathbf{V}_o = -5/(0.3 + j0.05) = -16.2162 + j2.7027$ V.
Por el corto circulan las tres corrientes que llegan a a: $\mathbf{V}_o/\mathbf{Z}_2 + 5 + 0.2\,\mathbf{V}_o = 0.2703 + j1.6216$ A.
El cociente $(2.1622 + j7.0270)/(0.2703 + j1.6216)$ es $4.4324 - j0.5946\,\Omega$, sin haber usado la fuente de prueba.

??? example "Código del problema de práctica 10.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_9.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_9.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_9.m"
        ```

### Ejemplo 10.10 del libro: Norton con una fuente de corriente en el medio

Se pide $\mathbf{I}_o$, la corriente de la rama de $20 + j15\,\Omega$ de la figura 10.28, con el teorema de Norton (pp. 429–430).

![Figura 10.28: a la izquierda, una fuente de 40∠90° V con el más arriba; de su borne superior sube un resistor de 5 Ω hasta la línea superior y sale hacia la derecha una rama de 8 Ω y −j2 Ω en serie hasta un nodo central; de ese nodo sube una fuente de corriente de 3∠0° A con la flecha hacia la línea superior y baja una rama de 10 Ω y j4 Ω hasta la línea inferior; a la derecha, entre los terminales a (línea superior) y b (línea inferior), una rama de 20 Ω y j15 Ω en serie por la que baja la corriente I_o.](img/cap10/fig-10-28.png)

*Impedancia de Norton.*
Con la fuente de tensión en corto y la de corriente abierta, la rama $8 - j2$ y la rama $10 + j4$ forman un lazo cerrado sobre la línea inferior que no toca al terminal a; desde a-b sólo se ven los 5 Ω: $\mathbf{Z}_N = 5\,\Omega$.

*Corriente de Norton.*
El libro la obtiene con tres corrientes de lazo y un superlazo.
Al observar el circuito con a y b en corto, se obtiene de manera más directa: el terminal a queda a potencial de tierra, de modo que el resistor de 5 Ω tiene aplicada la tensión de la fuente, y le entrega al corto $j40/5 = j8$ A; la fuente de corriente le entrega sus 3 A; y lo que circule por las ramas $8 - j2$ y $10 + j4$ no llega al corto.

$$
\mathbf{I}_N = 3 + j8 = 8.544\angle 69.44^\circ\,\text{A}
$$

*La corriente pedida.*
Con el equivalente de Norton conectado a la rama de $20 + j15\,\Omega$, un divisor de corriente:

$$
\mathbf{I}_o = \mathbf{I}_N\,\frac{5}{5 + 20 + j15} = \frac{3 + j8}{5 + j3} = 1.465\angle 38.48^\circ\,\text{A}
$$

*Verificación.*
En ngspice, con $\omega = 1$ rad/s y el circuito original completo, la corriente de la rama de 20 Ω es $1.1471 + j0.9118$ A, es decir $1.465\angle 38.48^\circ$ A.
El equivalente de Thevenin correspondiente es $\mathbf{V}_{\text{Th}} = 5\,\mathbf{I}_N = 15 + j40$ V con 5 Ω.

??? example "Código del ejemplo 10.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_10.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_10.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_10.m"
        ```

#### Problema de práctica 10.10: Norton con una fuente de corriente interior

Se pide el equivalente de Norton entre a y b del circuito de la figura 10.30, y con él la corriente $\mathbf{I}_o$ de la carga (p. 430).
Respuesta del libro: $\mathbf{Z}_N = 3.176 + j0.706\,\Omega$, $\mathbf{I}_N = 8.396\angle{-32.68^\circ}$ A e $\mathbf{I}_o = 1.971\angle{-2.101^\circ}$ A.

![Figura 10.30: a la izquierda, una fuente de 20∠0° V con el + arriba, unida por arriba a un resistor de 4 Ω y un inductor de j2 Ω en serie que llegan al terminal a; del borne + de la fuente, un resistor de 8 Ω va al nodo central, al que entra desde abajo una fuente de corriente de 4∠−90° A con la flecha hacia arriba; del nodo central, un resistor de 1 Ω y un capacitor de −j3 Ω en serie llegan al terminal a, por donde sale I_o hacia la carga de 10 Ω y −j5 Ω en serie, que baja al terminal b en la línea inferior.](img/cap10/fig-10-30.png)

*Planteo.*
Se llaman L al borne + de la fuente de tensión y M al nodo central; la línea inferior es la referencia.
La carga de $10 - j5\,\Omega$ se separa en los terminales a-b; del resto se obtienen $\mathbf{Z}_N$, con las fuentes anuladas, e $\mathbf{I}_N$, con a y b en corto.
Después, la carga conectada al equivalente de Norton forma un divisor de corriente.

*Impedancia de Norton.*
Con la fuente de tensión en corto, L queda en la referencia; con la de corriente abierta, la rama del resistor de 8 Ω y la de $1 - j3\,\Omega$ quedan en serie.
Desde a se ven dos ramas hasta la referencia:

$$
\mathbf{Z}_N = (4 + j2) \parallel (9 - j3) = \frac{42 + j6}{13 - j} = 3.1765 + j0.7059\,\Omega
$$

*Corriente de Norton.*
Con a en corto con b, la rama de $4 + j2\,\Omega$ lleva al corto $20/(4 + j2) = 4 - j2$ A.
La tensión de M sale de su ecuación nodal, con la rama de $1 - j3\,\Omega$ terminada en a, que está a 0 V, y los $4\angle{-90^\circ} = -j4$ A que entran:

$$
\mathbf{V}_M\left(\frac{1}{8} + \frac{1}{1 - j3}\right) = -j4 + \frac{20}{8}
\qquad\Rightarrow\qquad
\mathbf{V}_M = \frac{2.5 - j4}{0.225 + j0.3} = -4.5333 - j11.7333\,\text{V}
$$

y esa rama lleva al corto $\mathbf{V}_M\,(0.1 + j0.3) = 3.0667 - j2.5333$ A:

$$
\mathbf{I}_N = (4 - j2) + (3.0667 - j2.5333) = 7.0667 - j4.5333 = 8.396\angle{-32.68^\circ}\,\text{A}
$$

*La corriente pedida.*
Con la carga conectada al equivalente,

$$
\mathbf{I}_o = \mathbf{I}_N\,\frac{\mathbf{Z}_N}{\mathbf{Z}_N + 10 - j5} = (7.0667 - j4.5333)\,\frac{3.1765 + j0.7059}{13.1765 - j4.2941} = 1.9700 - j0.0723 = 1.971\angle{-2.10^\circ}\,\text{A}
$$

*Verificación.*
Las ecuaciones nodales del circuito completo, con la carga conectada, tienen dos incógnitas, $\mathbf{V}_M$ y $\mathbf{V}_a$:

$$
\begin{bmatrix} 0.225 + j0.3 & -0.1 - j0.3 \\ -0.1 - j0.3 & 0.38 + j0.24 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_M \\ \mathbf{V}_a \end{bmatrix}
=
\begin{bmatrix} 2.5 - j4 \\ 4 - j2 \end{bmatrix}
$$

donde $0.38 + j0.24$ S reúne las admitancias de la rama de M, de la de $4 + j2\,\Omega$ y de la carga.
Resultan $\mathbf{V}_a = 19.3384 - j10.5727$ V e $\mathbf{I}_o = \mathbf{V}_a/(10 - j5) = 1.9700 - j0.0723$ A, el mismo fasor.
La tensión a circuito abierto del equivalente, $\mathbf{Z}_N\mathbf{I}_N = 25.6471 - j9.4118$ V, es la que da el circuito original sin carga.

??? example "Código del problema de práctica 10.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_10.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_10.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_10.m"
        ```

### Ejemplo propio 10.7: el equivalente de Thevenin de una barra y su nivel de cortocircuito

Ejemplo original, con la red de la sección 10.2 (datos supuestos).

- a) Obtener el equivalente de Thevenin de la red vista desde la barra 2 (entre la barra y tierra).
- b) Calcular la corriente de un cortocircuito franco trifásico en la barra 2 y la potencia de cortocircuito.
- c) Con el equivalente, calcular la tensión de la barra 2 si se conecta allí otra carga de $400 + j120\,\Omega$.
- d) Repetir b) con la línea 2-3 abierta, y con la línea 1-3 abierta.

El esquema muestra el equivalente que se obtiene en a), con los valores de abajo, y los dos elementos que se le conectan en b) y c).

![Esquema propio: equivalente de Thevenin de la red vista desde la barra 2. La fuente V_Th = 106.27∠−2.84° kV, con el + arriba, en serie con 5.1157 Ω y j17.8007 Ω (la impedancia de Thevenin, Z_22 de Z_bus), llega al nodo 2. Del nodo 2 bajan a tierra dos ramas: un interruptor que se cierra, la falla del inciso b), por el que baja la corriente I_cc, y la carga nueva del inciso c), 400 Ω y j120 Ω en serie.](img/cap10/esquema-thevenin-barra.png)

*Planteo.*
Vista desde la barra 2, la red es lineal y se reemplaza por una fuente $\mathbf{V}_{\text{Th}}$ en serie con $\mathbf{Z}_{\text{Th}}$.
La primera es la tensión a circuito abierto y la segunda, la impedancia con las fuentes apagadas, que es un elemento de la inversa de $\mathbf{Y}_{\text{bus}}$.

*a) Equivalente.*
La tensión a circuito abierto entre la barra 2 y tierra es la tensión de operación de la barra, porque la carga y el banco son parte de la red que se reemplaza: $\mathbf{V}_{\text{Th}} = \mathbf{V}_2 = 106.27\angle{-2.84^\circ}$ kV.
Para la impedancia, las dos fuerzas electromotrices se apagan; sus reactancias quedan a tierra, y la red pasiva que resulta es la descrita por $\mathbf{Y}_{\text{bus}}$ (por eso conviene haber escrito los generadores en forma de Norton).
Si se inyecta 1 A en la barra 2, las tensiones de las barras son la segunda columna de la matriz de impedancias de barra,

$$
\mathbf{Z}_{\text{bus}} = \mathbf{Y}_{\text{bus}}^{-1} =
\begin{bmatrix}
1.6240 + j14.3340 & 0.8573 + j7.3742 & -0.2516 + j3.3595 \\
0.8573 + j7.3742 & 5.1157 + j17.8007 & 0.3635 + j5.3990 \\
-0.2516 + j3.3595 & 0.3635 + j5.3990 & 0.2776 + j6.8954
\end{bmatrix}\Omega
$$

calculada con la $\mathbf{Y}_{\text{bus}}$ sin redondear: invertir la de cuatro decimales de la sección 10.2 cambia en una unidad la cuarta cifra decimal de $Z_{12}$ y de $Z_{22}$ ($0.8574$ y $j17.8008$), sin que cambie nada de lo que sigue.
La tensión que aparece en la propia barra 2 por cada amperio inyectado es la impedancia vista desde ella:

$$
\mathbf{Z}_{\text{Th}} = Z_{22} = 5.1157 + j17.8007 = 18.52\angle 73.97^\circ\,\Omega
$$

*b) Cortocircuito.*
Un corto franco entre la barra 2 y tierra pone los terminales del equivalente en corto:

$$
\mathbf{I}_{cc} = \frac{\mathbf{V}_{\text{Th}}}{\mathbf{Z}_{\text{Th}}} = 1309.23 - j5586.58\,\text{A} = 5737.9\angle{-76.81^\circ}\,\text{A}
$$

El cociente se hace con $\mathbf{V}_{\text{Th}}$ y $\mathbf{Z}_{\text{Th}}$ sin redondear: para la quinta cifra se necesitan siete en los datos, y con los valores redondeados, $106\,270\angle{-2.84^\circ}\,\text{V}/18.52\angle 73.97^\circ\,\Omega$, resultaría 5738.1 A.
Son 4057 A eficaces, atrasados casi 74° respecto de la tensión previa, porque la red es casi puramente inductiva.
Es la corriente de Norton de la red vista desde la barra 2.
En la práctica se la expresa como **potencia de cortocircuito**, $S_{cc} = \sqrt{3}\,V_{\text{nom}}\,I_{cc}$ (tensión nominal entre fases y corriente eficaz, una definición convencional de los estudios de redes):

$$
S_{cc} = \sqrt{3} \cdot 132\,\text{kV} \cdot 4.057\,\text{kA} = 927.6\,\text{MVA}
$$

*c) Una carga nueva.*
Conectada al equivalente, la carga forma un divisor de tensión:

$$
\mathbf{V}_2' = \mathbf{V}_{\text{Th}}\,\frac{400 + j120}{400 + j120 + 5.1157 + j17.8007} = 106.274\angle{-2.844^\circ} \cdot 0.97593\angle{-2.087^\circ} = 103.716\angle{-4.931^\circ}\,\text{kV}
$$

con $\mathbf{V}_{\text{Th}}$ en forma polar con tres decimales, la que se obtiene de la forma rectangular de la sección 10.2, porque con $106.27\angle{-2.84^\circ}$ resultaría 103.71 kV.
La tensión baja un 2.41 % (es $1 - 0.97593$), y la carga nueva toma $\mathbf{V}_2'/(400 + j120) = 248.35\angle{-21.63^\circ}$ A.
Resolver la red completa con $1/(400 + j120)$ sumado a $Y_{22}$ da el mismo fasor; el equivalente evita resolver de nuevo para cada carga que se prueba.

*d) Cambios de topología.*
Con la línea 2-3 abierta, se quitan $\pm\mathbf{y}_{23}$ de cuatro elementos de $\mathbf{Y}_{\text{bus}}$ y se vuelve a invertir:

| Red | $\mathbf{Z}_{\text{Th}}$ (Ω) | $\mathbf{V}_{\text{Th}}$ (kV) | $\lvert\mathbf{I}_{cc}\rvert$ eficaz (A) | $S_{cc}$ (MVA) |
|:--|:--|:--|:--|:--|
| Completa | $18.52\angle 73.97^\circ$ | $106.27\angle{-2.84^\circ}$ | 4057.3 | 927.6 |
| Sin la línea 1-3 | $18.64\angle 74.01^\circ$ | $106.36\angle{-2.72^\circ}$ | 4035.3 | 922.6 |
| Sin la línea 2-3 | $46.45\angle 65.77^\circ$ | $101.93\angle{-7.65^\circ}$ | 1551.7 | 354.8 |

Como en b), las corrientes se obtienen de $\mathbf{V}_{\text{Th}}$ y $\mathbf{Z}_{\text{Th}}$ sin redondear (con los valores de la tabla, la de la red completa daría 4057.5 A), y $S_{cc}$ se obtiene de la corriente de la tabla, que por eso lleva un decimal: con 4035 A, la red sin la línea 1-3 daría 922.5 MVA.

Abrir la línea 1-3 casi no cambia las condiciones de la barra 2, porque esa línea es un camino largo entre dos barras que ya tienen otros caminos.
Abrir la 2-3, en cambio, separa la barra de la carga de la red externa, la fuente fuerte: la impedancia de Thevenin se multiplica por 2.5, la corriente de cortocircuito cae a menos de la mitad, y la tensión de operación baja al 94.6 % de la nominal.

*Verificación.*
En ngspice, una fuente de 0 V entre la barra 2 y tierra mide $1309.23 - j5586.56$ A, es decir $5737.9\angle{-76.81^\circ}$ A de pico, con la red completa, y $2194.5\angle{-73.42^\circ}$ A sin la línea 2-3; con la carga nueva conectada, la barra 2 queda en 103 716 V con $-4.931^\circ$.

*Interpretación.*
La diagonal de $\mathbf{Z}_{\text{bus}}$ da de una vez la impedancia de Thevenin de todas las barras, y por eso los programas de cortocircuito trabajan con ella (o con la factorización de $\mathbf{Y}_{\text{bus}}$, que es equivalente).
Los estudios de cortocircuito convencionales simplifican el cálculo de b): toman una tensión previa fija (la nominal multiplicada por un factor) y suelen despreciar las cargas; aquí se incluyeron porque son parte de la red del ejemplo.
El inciso d) muestra el compromiso que enfrenta la optimización de topología: abrir una línea puede ser útil para bajar la corriente de cortocircuito de una barra por debajo de la capacidad de sus interruptores, pero debilita la barra: su tensión baja y, con una impedancia de Thevenin mayor, cada carga nueva la reduce más (es el divisor de c).
Por eso una topología candidata se evalúa con los dos criterios: flujos y tensiones en operación normal, y niveles de cortocircuito.

??? example "Código del ejemplo propio 10.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/propio_10_7.cir"
        ```

    === "Python"

        ```python title="propio_10_7.py"
        --8<-- "src/course/apuntes/cap10/propio_10_7.py"
        ```

    === "Octave"

        ```matlab title="propio_10_7.m"
        --8<-- "src/course/apuntes/cap10/propio_10_7.m"
        ```

*Libro: sección 10.6, ecuación (10.2), figuras 10.20–10.30, ejemplos 10.8–10.10, pp. 426–430.*

## 10.7 Circuitos de ca con amplificadores operacionales

Los tres pasos de la sección 10.1 se aplican también a los circuitos con amplificadores operacionales, mientras el amplificador trabaje en su zona lineal (sin saturarse).
Con el modelo ideal del capítulo 5, el análisis se basa en las dos propiedades ya conocidas, que no dependen de la frecuencia:

1. por los terminales de entrada no entra corriente;
2. con retroalimentación negativa (también llamada realimentación), la tensión entre los terminales de entrada es nula.

Lo único nuevo es que las resistencias pasan a ser impedancias.
El amplificador inversor, por ejemplo, tiene la ganancia fasorial

$$
\mathbf{G} = \frac{\mathbf{V}_o}{\mathbf{V}_s} = -\frac{\mathbf{Z}_f}{\mathbf{Z}_i}
$$

que ahora es un número complejo: un módulo (la ganancia en lazo cerrado) y un ángulo (el desplazamiento de fase entre salida y entrada), ambos función de $\omega$.
Con capacitores en la entrada o en la retroalimentación, el circuito deja de ser un simple amplificador y se convierte en un filtro, tema del capítulo 14.

### El inversor y el no inversor con impedancias

La ganancia del inversor se obtiene con las dos propiedades, igual que en el capítulo 5.
La entrada no inversora está a tierra, y por la segunda propiedad la inversora queda también a 0 V (una «tierra virtual»).
La corriente que llega por la impedancia de entrada $\mathbf{Z}_i$ es entonces $\mathbf{V}_s/\mathbf{Z}_i$; por la primera propiedad no entra al amplificador y sigue completa por la impedancia de retroalimentación $\mathbf{Z}_f$ hacia la salida:

$$
\frac{\mathbf{V}_s - 0}{\mathbf{Z}_i} = \frac{0 - \mathbf{V}_o}{\mathbf{Z}_f}
\qquad\Rightarrow\qquad
\frac{\mathbf{V}_o}{\mathbf{V}_s} = -\frac{\mathbf{Z}_f}{\mathbf{Z}_i}
$$

En el amplificador no inversor la fuente va a la entrada no inversora, y la inversora, que queda a la misma tensión $\mathbf{V}_s$, es el punto medio de un divisor de la salida formado por $\mathbf{Z}_f$ (de la salida a la entrada inversora) y $\mathbf{Z}_g$ (de la entrada inversora a tierra):

$$
\mathbf{V}_s = \mathbf{V}_o\,\frac{\mathbf{Z}_g}{\mathbf{Z}_g + \mathbf{Z}_f}
\qquad\Rightarrow\qquad
\frac{\mathbf{V}_o}{\mathbf{V}_s} = 1 + \frac{\mathbf{Z}_f}{\mathbf{Z}_g}
$$

Con resistores, esta última es la ganancia $1 + R_f/R_g$ que usa el oscilador de la sección 10.9.
El signo menos del inversor es un desfase de 180°; a él se suma el ángulo del cociente $\mathbf{Z}_f/\mathbf{Z}_i$, de modo que la salida de un inversor con capacitores puede adelantar o atrasar a la entrada en cualquier ángulo (ejemplo 10.12).

Cuando el circuito no es uno de estos dos bloques, se escribe la LCK en los nodos, con dos reglas propias de los amplificadores operacionales:

- las dos entradas tienen la misma tensión, y por ellas no circula corriente;
- en el nodo de **salida** no se escribe la LCK, porque la corriente que entrega el amplificador es una incógnita más; la tensión de salida se obtiene de las ecuaciones de los otros nodos.

El modelo ideal vale mientras la salida no llegue a la saturación y la frecuencia sea baja frente al ancho de banda del amplificador real; a frecuencias altas la ganancia propia del amplificador disminuye y la segunda propiedad deja de cumplirse (es el límite de 1 MHz del oscilador de la sección 10.9).

### Ejemplo 10.11 del libro: dos nodos y un amplificador

Se pide $v_o(t)$ en el circuito de la figura 10.31, con dos capacitores y $v_s = 3\cos 1000t$ V (p. 431).

![Figura 10.31: a) el circuito en el tiempo: la fuente v_s, con el + arriba, y un resistor de 10 kΩ llegan al nodo 1, del que baja un capacitor de 0.2 µF; del nodo 1, un resistor de 10 kΩ va a la entrada inversora de un amplificador operacional, cuya entrada no inversora está a tierra, y otro de 20 kΩ sube y va a la salida v_o; entre la entrada inversora y la salida hay un capacitor de 0.1 µF. b) El mismo circuito en el dominio de la frecuencia, con la fuente de 3∠0° V, los capacitores como −j5 kΩ y −j10 kΩ, los nodos 1 (V1) y 2 (0 V) y la salida V_o, con flechas que marcan las corrientes de la LCK.](img/cap10/fig-10-31.png)

*Paso 1: el circuito fasorial.*
Con $\omega = 1000$ rad/s, la fuente es $\mathbf{V}_s = 3\angle 0^\circ$ V y los capacitores pasan a

$$
0.2\,\mu\text{F} \;\to\; \frac{1}{j \cdot 1000 \cdot 0.2 \times 10^{-6}} = -j5\,\text{k}\Omega,
\qquad
0.1\,\mu\text{F} \;\to\; -j10\,\text{k}\Omega
$$

Conviene trabajar con las impedancias en kΩ, las tensiones en V y las corrientes en mA, que forman un conjunto coherente de unidades.
El circuito no es un inversor simple, porque tiene dos caminos de retroalimentación (el resistor de 20 kΩ hasta el nodo 1 y el capacitor de 0.1 µF hasta la entrada inversora); se resuelve con la LCK en el nodo 1 y en el nodo 2, la entrada inversora.
Como la entrada no inversora está a tierra, $\mathbf{V}_2 = 0$, y las incógnitas son $\mathbf{V}_1$ y $\mathbf{V}_o$.

*Paso 2: las ecuaciones.*
En el nodo 1, la corriente que llega desde la fuente se reparte entre el capacitor de $-j5$ kΩ, el resistor de 10 kΩ que va al nodo 2 y el de 20 kΩ que va a la salida:

$$
\frac{3 - \mathbf{V}_1}{10} = \frac{\mathbf{V}_1}{-j5} + \frac{\mathbf{V}_1 - 0}{10} + \frac{\mathbf{V}_1 - \mathbf{V}_o}{20}
$$

Al multiplicar por 20, con $20/(-j5) = j4$,

$$
6 - 2\mathbf{V}_1 = j4\,\mathbf{V}_1 + 2\mathbf{V}_1 + \mathbf{V}_1 - \mathbf{V}_o
\qquad\Rightarrow\qquad
6 = (5 + j4)\,\mathbf{V}_1 - \mathbf{V}_o
$$

En el nodo 2 no entra corriente al amplificador, así que la que llega por el resistor de 10 kΩ sigue por el capacitor de $-j10$ kΩ hacia la salida:

$$
\frac{\mathbf{V}_1 - 0}{10} = \frac{0 - \mathbf{V}_o}{-j10}
\qquad\Rightarrow\qquad
\mathbf{V}_1 = -j\,\mathbf{V}_o
$$

*Solución.*
Al sustituir la segunda en la primera, $(5 + j4)(-j) = 4 - j5$, y

$$
6 = (4 - j5)\,\mathbf{V}_o - \mathbf{V}_o = (3 - j5)\,\mathbf{V}_o
\qquad\Rightarrow\qquad
\mathbf{V}_o = \frac{6}{3 - j5} = \frac{6\,(3 + j5)}{34} = 0.5294 + j0.8824 = 1.029\angle 59.04^\circ\,\text{V}
$$

y $\mathbf{V}_1 = -j\,\mathbf{V}_o = 0.8824 - j0.5294 = 1.029\angle{-30.96^\circ}$ V.

*Paso 3: vuelta al tiempo.*

$$
v_o(t) = 1.029\cos(1000t + 59.04^\circ)\,\text{V}
$$

La salida tiene algo más de un tercio de la amplitud de la entrada ($1.029/3 = 0.343$) y la adelanta 59.04°.

*Verificación.*
Los dos fasores son fracciones exactas, $\mathbf{V}_o = (9 + j15)/17$ V y $\mathbf{V}_1 = (15 - j9)/17$ V, y con ellas la LCK del nodo 1 se comprueba sin redondeos.
Las corrientes, en mA, son: desde la fuente, $(3 - \mathbf{V}_1)/10 = (36 + j9)/170$; por el capacitor, $\mathbf{V}_1/(-j5) = (18 + j30)/170$; hacia el nodo 2, $\mathbf{V}_1/10 = (15 - j9)/170$; hacia la salida, $(\mathbf{V}_1 - \mathbf{V}_o)/20 = (3 - j12)/170$.
Las tres que salen suman $(36 + j9)/170 = 0.2118 + j0.0529$ mA, la que entra.
En el nodo 2, la corriente del capacitor de retroalimentación, $(0 - \mathbf{V}_o)/(-j10) = (15 - j9)/170$ mA, es la que llega por el resistor.
En ngspice, con el amplificador como fuente de tensión controlada de ganancia $10^6$, la salida es 1.0290 V con $59.04^\circ$.

??? example "Código del ejemplo 10.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_11.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_11.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_11.m"
        ```

#### Problema de práctica 10.11: un seguidor con dos capacitores

Se piden $v_o$ e $i_o$ en el circuito de la figura 10.32, con $v_s = 2\cos 5000t$ V (p. 432).
Respuesta del libro: $v_o = 0.667\operatorname{sen}5000t$ V e $i_o = 66.67\operatorname{sen}5000t$ µA.

![Figura 10.32: la fuente v_s, con el + arriba, y un resistor de 10 kΩ llegan a un nodo del que sube un capacitor de 10 nF hacia la línea superior, que va a la salida v_o; del mismo nodo, un resistor de 20 kΩ llega a la entrada no inversora del amplificador operacional, de la que baja a tierra un capacitor de 20 nF; la entrada inversora está unida a la salida, y la corriente i_o sale del amplificador hacia v_o.](img/cap10/fig-10-32.png)

*Planteo.*
Con $\omega = 5000$ rad/s, el capacitor de 10 nF es $1/(j \cdot 5000 \cdot 10^{-8}) = -j20$ kΩ y el de 20 nF, $-j10$ kΩ; la fuente es $2\angle 0^\circ$ V.
Se trabaja en kΩ, V y mA.
El amplificador es un seguidor: la entrada inversora está unida a la salida, de modo que $\mathbf{V}_o$ es la tensión de la entrada no inversora, $\mathbf{V}_Y$, y por sus entradas no entra corriente.
Se llama X al nodo del resistor de 10 kΩ; la salida no tiene carga, así que $i_o$ es la corriente del capacitor de 10 nF, de la salida hacia X.

*Ecuaciones.*
En la entrada no inversora, la corriente del resistor de 20 kΩ sigue por el capacitor de 20 nF:

$$
\frac{\mathbf{V}_X - \mathbf{V}_o}{20} = \frac{\mathbf{V}_o}{-j10}
\qquad\Rightarrow\qquad
\mathbf{V}_X = (1 + j2)\,\mathbf{V}_o
$$

En el nodo X, la corriente que llega desde la fuente sale por el capacitor de 10 nF y por el resistor de 20 kΩ:

$$
\frac{2 - \mathbf{V}_X}{10} = \frac{\mathbf{V}_X - \mathbf{V}_o}{-j20} + \frac{\mathbf{V}_X - \mathbf{V}_o}{20}
$$

*Solución.*
Con $\mathbf{V}_X - \mathbf{V}_o = j2\,\mathbf{V}_o$, el lado derecho es $j2\,\mathbf{V}_o\,(0.05 + j0.05) = (-0.1 + j0.1)\,\mathbf{V}_o$; al multiplicar por 10,

$$
2 - (1 + j2)\,\mathbf{V}_o = (-1 + j)\,\mathbf{V}_o
\qquad\Rightarrow\qquad
\mathbf{V}_o = \frac{2}{j3} = -j0.6667 = 0.6667\angle{-90^\circ}\,\text{V}
$$

$$
\mathbf{I}_o = \frac{\mathbf{V}_o - \mathbf{V}_X}{-j20} = \frac{-j2\,\mathbf{V}_o}{-j20} = 0.1\,\mathbf{V}_o = -j0.06667\,\text{mA} = 66.67\angle{-90^\circ}\,\mu\text{A}
$$

En el tiempo, $\cos(5000t - 90^\circ) = \operatorname{sen}5000t$:

$$
v_o(t) = 0.667\operatorname{sen}5000t\,\text{V},
\qquad
i_o(t) = 66.67\operatorname{sen}5000t\,\mu\text{A}
$$

*Verificación.*
Con $\mathbf{V}_X = (1 + j2)(-j0.6667) = 1.3333 - j0.6667$ V, la LCK del nodo X se comprueba con números: desde la fuente llegan $(2 - \mathbf{V}_X)/10 = 0.06667 + j0.06667$ mA; por el resistor de 20 kΩ salen $(\mathbf{V}_X - \mathbf{V}_o)/20 = 0.06667$ mA y por el capacitor de 10 nF, $1.3333/(-j20) = j0.06667$ mA.
En la entrada no inversora, los 0.06667 mA del resistor son la corriente del capacitor de 20 nF, $\mathbf{V}_o/(-j10) = 0.06667$ mA.
En ngspice, con el amplificador como fuente controlada de ganancia $10^9$, la salida es $-j0.6667$ V y la corriente de salida, $-j66.67$ µA.

??? example "Código del problema de práctica 10.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_11.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_11.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_11.m"
        ```

### Ejemplo 10.12 del libro: un inversor que no invierte del todo

Se piden la ganancia en lazo cerrado y el desplazamiento de fase del circuito de la figura 10.33, con $R_1 = R_2 = 10$ kΩ, $C_1 = 2\,\mu$F, $C_2 = 1\,\mu$F y $\omega = 200$ rad/s (p. 432).

![Figura 10.33: la fuente v_s, con el + arriba, alimenta a través de R1 y C1 en serie la entrada inversora de un amplificador operacional cuya entrada no inversora está a tierra; entre la entrada inversora y la salida, R2 y C2 en paralelo; la salida v_o se mide entre el terminal de salida (+) y la tierra (−).](img/cap10/fig-10-33.png)

*Planteo.*
El circuito es un inversor: una impedancia entre la fuente y la entrada inversora, otra entre la entrada inversora y la salida, y la entrada no inversora a tierra.
La impedancia de entrada es la serie de $R_1$ y $C_1$, y la de retroalimentación, el paralelo de $R_2$ y $C_2$:

$$
\mathbf{Z}_i = R_1 + \frac{1}{j\omega C_1} = \frac{1 + j\omega R_1C_1}{j\omega C_1},
\qquad
\mathbf{Z}_f = \frac{R_2 \cdot \dfrac{1}{j\omega C_2}}{R_2 + \dfrac{1}{j\omega C_2}} = \frac{R_2}{1 + j\omega R_2C_2}
$$

*Ganancia en símbolos.*
Con la fórmula del inversor,

$$
\mathbf{G} = \frac{\mathbf{V}_o}{\mathbf{V}_s} = -\frac{\mathbf{Z}_f}{\mathbf{Z}_i} = \frac{-j\omega C_1R_2}{(1 + j\omega R_1C_1)(1 + j\omega R_2C_2)}
$$

La expresión sólo contiene tres productos sin dimensiones: $\omega C_1R_2$, $\omega R_1C_1$ y $\omega R_2C_2$.

*Valores.*
Con los datos, $\omega C_1R_2 = 200 \cdot 2 \times 10^{-6} \cdot 10^4 = 4$, $\omega R_1C_1 = 4$ y $\omega R_2C_2 = 200 \cdot 10^{-6} \cdot 10^4 = 2$:

$$
\mathbf{G} = \frac{-j4}{(1 + j4)(1 + j2)} = \frac{-j4}{-7 + j6} = \frac{4\angle{-90^\circ}}{9.220\angle 139.40^\circ} = 0.434\angle{-229.40^\circ} = 0.434\angle 130.6^\circ
$$

El módulo es $4/\sqrt{85} = 0.4339$, y el ángulo $-229.40^\circ$ se lleva al intervalo habitual sumándole 360°.
La ganancia en lazo cerrado es 0.434 y el desplazamiento de fase, 130.6°: con una entrada $v_s = V_m\cos 200t$, la salida es $v_o = 0.434\,V_m\cos(200t + 130.6^\circ)$.
La salida es menos de la mitad de la entrada y la adelanta 130.6°, no 180° como en un inversor resistivo.

*Verificación.*
Las dos impedancias se pueden calcular con números antes de dividir.
El capacitor $C_1$ tiene $1/(\omega C_1) = 2500\,\Omega$ y el $C_2$, $1/(\omega C_2) = 5000\,\Omega$:

$$
\mathbf{Z}_i = 10\,000 - j2500\,\Omega,
\qquad
\mathbf{Z}_f = \frac{10\,000}{1 + j2} = 2000 - j4000\,\Omega
$$

$$
\mathbf{G} = -\frac{2000 - j4000}{10\,000 - j2500} = -0.2824 + j0.3294 = 0.434\angle 130.6^\circ
$$

En ngspice, con el amplificador como fuente controlada de ganancia $10^6$, resulta 0.4339 con $130.60^\circ$.

*Comportamiento con la frecuencia.*
La expresión en símbolos muestra más que el valor pedido.
En cd ($\omega = 0$) la ganancia es nula, porque $C_1$ bloquea la corriente de entrada; a frecuencias altas también tiende a cero, porque $C_2$ pone en corto la retroalimentación.
Entre los dos extremos hay un máximo: al escribir el denominador como $1 - \omega^2R_1C_1R_2C_2 + j\omega(R_1C_1 + R_2C_2)$ se ve que en $\omega_0 = 1/\sqrt{R_1C_1R_2C_2} = 70.71$ rad/s su parte real se anula y

$$
\mathbf{G}(\omega_0) = -\frac{R_2C_1}{R_1C_1 + R_2C_2} = -\frac{0.02}{0.02 + 0.01} = -\frac{2}{3}
$$

A esa frecuencia el circuito invierte exactamente, con ganancia 0.667, que es su valor máximo; por debajo de ella el ángulo de $\mathbf{G}$ está entre $-90^\circ$ y $-180^\circ$ (la salida atrasa a la entrada), y por encima, como a 200 rad/s, entre 90° y 180° (la salida adelanta).
El circuito deja pasar una banda de frecuencias y atenúa las demás: es un filtro pasabanda, del tipo que estudia el capítulo 14.

??? example "Código del ejemplo 10.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_12.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_12.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_12.m"
        ```

#### Problema de práctica 10.12: un no inversor con un capacitor en la retroalimentación

Se piden la ganancia en lazo cerrado y el desplazamiento de fase del circuito de la figura 10.34, con $R = 10$ kΩ, $C = 1\,\mu$F y $\omega = 1000$ rad/s (p. 432).
Respuesta del libro: 1.015 y $-5.599^\circ$.

![Figura 10.34: la fuente v_s, con el + arriba, va a la entrada no inversora de un amplificador operacional; de la entrada inversora baja un resistor R a tierra, y de esa misma entrada, un capacitor C y un resistor R en paralelo llegan a la salida v_o.](img/cap10/fig-10-34.png)

*Planteo.*
El circuito es un amplificador no inversor con impedancias, con $\mathbf{Z}_g = R$ de la entrada inversora a tierra y $\mathbf{Z}_f = R \parallel 1/(j\omega C)$ de esa entrada a la salida, y su ganancia es $\mathbf{G} = 1 + \mathbf{Z}_f/\mathbf{Z}_g$ (sección 10.7).

*Ecuaciones.*

$$
\mathbf{Z}_f = \frac{R}{1 + j\omega RC},
\qquad
\mathbf{G} = 1 + \frac{1}{1 + j\omega RC} = \frac{2 + j\omega RC}{1 + j\omega RC}
$$

*Solución.*
Con $\omega RC = 1000 \cdot 10^4 \cdot 10^{-6} = 10$,

$$
\mathbf{G} = \frac{2 + j10}{1 + j10} = \frac{10.198\angle 78.69^\circ}{10.050\angle 84.29^\circ} = 1.0147\angle{-5.60^\circ} = 1.0099 - j0.0990
$$

El módulo es $\sqrt{104/101} = 1.01474$ y el ángulo, $78.690^\circ - 84.289^\circ = -5.599^\circ$: la ganancia en lazo cerrado es 1.015 y la salida atrasa $5.599^\circ$ a la entrada.

*Verificación.*
Los casos límite confirman la forma de $\mathbf{G}$: en cd el capacitor es un circuito abierto y el circuito es un no inversor con $R_f = R_g$, de ganancia 2; a frecuencias altas el capacitor pone en corto la retroalimentación y el circuito es un seguidor, de ganancia 1.
A 1000 rad/s la reactancia del capacitor, 1 kΩ, es la décima parte de $R$, y la ganancia queda cerca del segundo límite, como da el cálculo.
En ngspice, con el amplificador como fuente controlada de ganancia $10^9$, resulta $1.0099 - j0.0990$.

??? example "Código del problema de práctica 10.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_12.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_12.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_12.m"
        ```

*Libro: sección 10.7, ejemplos 10.11 y 10.12, figuras 10.31–10.34, pp. 431–432.*

## 10.8 Análisis de ca con el uso de PSpice

### El procedimiento

Un simulador hace el paso 2 sin errores de aritmética compleja.
En PSpice (apéndice D del libro, sección D.5) el análisis de una sola frecuencia es un barrido de ca (*AC Sweep*) de un único punto, con la frecuencia inicial igual a la final, $f = \omega/2\pi$; las fuentes llevan su amplitud y su fase (atributos `ACMAG` y `ACPHASE`), y los resultados se piden en módulo y fase con los seudocomponentes `VPRINT1` e `IPRINT`.
Todas las fuentes del análisis tienen que estar a la misma frecuencia: un circuito con varias frecuencias se simula una vez por frecuencia, como exige la superposición.

En ngspice, que es lo que usan la página de ejercicios y las verificaciones de estos apuntes, lo mismo se escribe en texto:

```spice
* fuente de 8 V de pico con fase de -40 grados, entre el nodo 1 y tierra
V1 1 0 AC 8 -40
* un solo punto de frecuencia: f = 1000/(2 pi) = 159.155 Hz
.ac lin 1 159.155 159.155
.print ac vm(3) vp(3)
```

Tres detalles prácticos:

- una fuente en seno se pasa antes a coseno, porque la fase que se escribe es la del fasor con referencia coseno;
- si el circuito viene dado con impedancias y sin frecuencia, se elige $\omega = 1$ rad/s ($f = 0.159155$ Hz): una reactancia $jX$ es una inductancia de $X$ henrios y una $-jX$, una capacitancia de $1/X$ faradios (el libro lo hace en el ejemplo 10.14, y la página de ejercicios en todos los circuitos de ese tipo);
- en una fuente controlada por corriente (F en SPICE) la corriente de control se mide con una fuente de tensión de 0 V en la rama, y hay que respetar el sentido de las corrientes del circuito original.

El libro insiste en validar siempre el resultado de un simulador por otro camino: sustituir los fasores obtenidos en una ecuación nodal, hacer un balance de potencia o resolver una parte a mano.

### Qué calcula el simulador y cómo se lee su salida

El análisis de ca de un simulador no es un método distinto de los de este capítulo.
Para cada frecuencia pedida, el programa reemplaza cada elemento por su admitancia compleja, forma un sistema de ecuaciones nodales (con una incógnita más por cada fuente de tensión, su corriente, lo que evita los supernodos) y lo resuelve numéricamente.
El resultado son los fasores de todas las tensiones de nodo y de las corrientes de las fuentes de tensión, con la amplitud en las mismas unidades que se dieron a las fuentes: si las fuentes se escribieron con valores de pico, los resultados son de pico.

De ahí se siguen las reglas de uso:

- el análisis es de **estado estable y lineal**: no hay transitorio ni condiciones iniciales, y un elemento no lineal se reemplaza por su comportamiento alrededor del punto de trabajo;
- todas las fuentes de ca actúan **a la frecuencia del análisis**, cualquiera sea la que tengan en el enunciado; por eso un circuito con dos frecuencias se simula dos veces, apagando en cada corrida las fuentes de la otra frecuencia (amplitud de ca nula);
- los nodos se identifican por el nombre que tienen **en el esquema o en la netlist**, que puede no coincidir con los rótulos de la figura del libro.

El archivo de salida de PSpice da una tabla por cada magnitud pedida, con la frecuencia, el módulo (`VM`, `IM`) y la fase en grados (`VP`, `IP`), en notación científica: `1.550E+00` es 1.550 y `-9.518E+01` es $-95.18$.
Los dos ejemplos del libro muestran los dos errores de lectura posibles: un exponente equivocado (ejemplo 10.13) y un nodo del esquema tomado por otro (ejemplo 10.14).

### Ejemplo 10.13 del libro: validar el listado

Se piden $v_o$ e $i_o$ en el circuito de la figura 10.35, alimentado con $8\operatorname{sen}(1000t + 50^\circ)$ V y con una fuente de corriente controlada por $i_o$; el libro lo resuelve con PSpice (pp. 433–434).

![Figura 10.35: a la izquierda, la fuente de 8 sen(1000t + 50°) V con el + arriba; un resistor de 4 kΩ la une con un nodo del que baja un capacitor de 2 µF por el que circula i_o hacia abajo; un inductor de 50 mH une ese nodo con el de salida, del que bajan una fuente de corriente controlada 0.5i_o, con la flecha hacia arriba, y un resistor de 2 kΩ con la tensión v_o (+ arriba).](img/cap10/fig-10-35.png)

*Preparación de la simulación.*
La fuente está en seno y se pasa a coseno, que es la referencia de los fasores:

$$
8\operatorname{sen}(1000t + 50^\circ) = 8\cos(1000t + 50^\circ - 90^\circ) = 8\cos(1000t - 40^\circ)\,\text{V}
\qquad\Rightarrow\qquad
\mathbf{V}_s = 8\angle{-40^\circ}\,\text{V}
$$

El simulador pide la frecuencia en hertz: $f = \omega/2\pi = 1000/2\pi = 159.155$ Hz.
Los elementos se cargan con sus valores en el tiempo (2 µF, 50 mH); el simulador calcula las impedancias.
La fuente controlada por corriente necesita un medidor de la corriente de control: en PSpice, el seudocomponente `IPRINT` en serie con el capacitor, y en la netlist de ngspice de la caja de código, una fuente de tensión de 0 V (`Vm`) en esa rama, a la que la fuente `F1` hace referencia.
`F1` se conecta de la referencia al nodo de salida, para que su corriente entre a ese nodo como indica la flecha de la figura.

*Resultado.*
Con un barrido de un solo punto en 159.155 Hz, el listado del libro da $\mathbf{V}_o = 1.550\angle{-95.18^\circ}$ V, y ngspice, $\mathbf{V}_o = -0.13982 - j1.54371$ V e $\mathbf{I}_o = 3.2573 - j0.2131$ mA, es decir

$$
\mathbf{V}_o = 1.550\angle{-95.18^\circ}\,\text{V},
\qquad
\mathbf{I}_o = 3.264\angle{-3.74^\circ}\,\text{mA}
$$

$$
v_o(t) = 1.550\cos(1000t - 95.18^\circ) = 1.550\operatorname{sen}(1000t - 5.18^\circ)\,\text{V},
\qquad
i_o(t) = 3.264\cos(1000t - 3.74^\circ)\,\text{mA}
$$

*Validación a mano.*
A $\omega = 1000$ rad/s el capacitor es $1/(j\omega C) = -j500\,\Omega$ y el inductor, $j\omega L = j50\,\Omega$.
Sean $\mathbf{V}_A$ la tensión del nodo del capacitor y $\mathbf{V}_o$ la del nodo de salida.
Con las admitancias en mS (0.25 del resistor de 4 kΩ, $j2$ del capacitor, $-j20$ del inductor y 0.5 del resistor de 2 kΩ), las tensiones en V y las corrientes en mA, la corriente de control es $\mathbf{I}_o = j2\,\mathbf{V}_A$, y las dos ecuaciones nodales son

$$
0.25\,(\mathbf{V}_A - \mathbf{V}_s) + j2\,\mathbf{V}_A - j20\,(\mathbf{V}_A - \mathbf{V}_o) = 0
\qquad\Rightarrow\qquad
(0.25 - j18)\,\mathbf{V}_A + j20\,\mathbf{V}_o = 2\angle{-40^\circ}
$$

$$
-j20\,(\mathbf{V}_o - \mathbf{V}_A) + 0.5\,\mathbf{V}_o = 0.5\,(j2\,\mathbf{V}_A)
\qquad\Rightarrow\qquad
j19\,\mathbf{V}_A + (0.5 - j20)\,\mathbf{V}_o = 0
$$

De la segunda, $\mathbf{V}_A = -\dfrac{0.5 - j20}{j19}\,\mathbf{V}_o = (1.05263 + j0.02632)\,\mathbf{V}_o$.
Al sustituir en la primera, el coeficiente de $\mathbf{V}_o$ es $(0.25 - j18)(1.05263 + j0.02632) + j20 = 0.73684 + j1.05921$ mS, y

$$
\mathbf{V}_o = \frac{2\angle{-40^\circ}}{0.73684 + j1.05921} = \frac{2\angle{-40^\circ}}{1.2903\angle 55.18^\circ} = 1.550\angle{-95.18^\circ}\,\text{V}
$$

$$
\mathbf{V}_A = 1.0530\angle 1.43^\circ \cdot 1.550\angle{-95.18^\circ} = 1.632\angle{-93.74^\circ}\,\text{V},
\qquad
\mathbf{I}_o = j2\,\mathbf{V}_A = 3.264\angle{-3.74^\circ}\,\text{mA}
$$

La tensión de salida coincide con el listado, y la corriente, con el módulo del listado pero no con su fase.
El control más corto no requiere resolver nada: $\mathbf{I}_o$ es la corriente de un capacitor, que adelanta 90° a su tensión; como el inductor de $j50\,\Omega$ es pequeño frente a los demás elementos, $\mathbf{V}_A$ es casi igual a $\mathbf{V}_o$, con una fase cercana a $-95^\circ$, y la fase de $\mathbf{I}_o$ tiene que estar cerca de $-5^\circ$, no de $-37^\circ$.

La LCK con los fasores obtenidos confirma el conjunto, en mA: la fuente entrega $(\mathbf{V}_s - \mathbf{V}_A)/4 = 1.55873 - j0.87842$, que es la suma de $\mathbf{I}_o = 3.25728 - j0.21312$ y de la corriente del inductor, $(\mathbf{V}_A - \mathbf{V}_o)/(j0.05) = -1.69855 - j0.66530$; y en el nodo de salida, esa corriente más $0.5\,\mathbf{I}_o = 1.62864 - j0.10656$ da $-0.06991 - j0.77186$, que es $\mathbf{V}_o/2$, la corriente del resistor de 2 kΩ.
Se escriben con cinco decimales porque la corriente del resistor de salida es la diferencia de dos corrientes veinte veces mayores.

??? example "Código del ejemplo 10.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_13.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_13.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_13.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 10.13, pp. 433–434, dice `IP(V_PRINT3) = -3.743E+01` en el listado, y en el texto $\mathbf{I}_o = 3.264\angle{-37.43^\circ}$ mA e $i_o = 3.264\cos(1000t - 37.43^\circ)$ mA; debe decir `-3.743E+00`, $\mathbf{I}_o = 3.264\angle{-3.74^\circ}$ mA e $i_o = 3.264\cos(1000t - 3.74^\circ)$ mA, porque $\mathbf{I}_o$ es la corriente del capacitor de 2 µF, que adelanta 90° a su tensión de $1.632\angle{-93.74^\circ}$ V.

El exponente impreso desplaza la coma un lugar; el módulo y la tensión $\mathbf{V}_o$ del listado son correctos.

#### Problema de práctica 10.13: una fuente de tensión controlada por tensión

Se piden $v_o$ e $i_o$ en el circuito de la figura 10.37; el libro lo resuelve con PSpice (p. 434).
Respuesta del libro: $v_o = 0.2682\cos(3000t - 154.6^\circ)$ V e $i_o = 0.544\cos(3000t - 55.12^\circ)$ mA.

![Figura 10.37: a la izquierda, una fuente rotulada 10 cos 3000t A, con el símbolo de fuente de tensión y el + arriba; un resistor de 2 kΩ la une con el nodo A, del que baja un capacitor de 1 µF; de A, un inductor de 2 H va al nodo B, del que baja un resistor de 1 kΩ con la tensión v_o (+ arriba); de A sube un conductor por el que circula i_o hacia la derecha, a través de un resistor de 3 kΩ, hasta el borne + de una fuente de tensión dependiente 2v_o, a la derecha.](img/cap10/fig-10-37.png)

!!! warning "Errata del libro"
    Problema de práctica 10.13, p. 434, figura 10.37, dice $10\cos 3000t$ A; debe decir $10\cos 3000t$ V, porque la fuente tiene el símbolo de una fuente de tensión y la respuesta del libro, $v_o = 0.2682\cos(3000t - 154.6^\circ)$ V, corresponde a una fuente de 10 V.

*Planteo.*
Con $\omega = 3000$ rad/s, el capacitor es $1/(j \cdot 3000 \cdot 10^{-6}) = -j333.3\,\Omega$ y el inductor $j \cdot 3000 \cdot 2 = j6$ kΩ; la fuente es $10\angle 0^\circ$ V.
Se trabaja en kΩ, mS, V y mA: el capacitor es una admitancia de $j3$ mS y el inductor, de $-j0.1667$ mS.
La fuente dependiente fija su borne en $2\mathbf{V}_B$, porque $v_o$ es la tensión del nodo B; quedan dos incógnitas, $\mathbf{V}_A$ y $\mathbf{V}_B$, e $\mathbf{I}_o = (\mathbf{V}_A - 2\mathbf{V}_B)/3$.

*Ecuaciones.*
En el nodo A salen las corrientes hacia la fuente, por el capacitor, por el inductor y por el resistor de 3 kΩ; en el nodo B, la del inductor hacia A y la del resistor de 1 kΩ:

$$
\frac{\mathbf{V}_A - 10}{2} + j3\,\mathbf{V}_A - j0.1667\,(\mathbf{V}_A - \mathbf{V}_B) + \frac{\mathbf{V}_A - 2\mathbf{V}_B}{3} = 0,
\qquad
-j0.1667\,(\mathbf{V}_B - \mathbf{V}_A) + \mathbf{V}_B = 0
$$

$$
(0.8333 + j2.8333)\,\mathbf{V}_A + (-0.6667 + j0.1667)\,\mathbf{V}_B = 5,
\qquad
j0.1667\,\mathbf{V}_A + (1 - j0.1667)\,\mathbf{V}_B = 0
$$

*Solución.*
De la segunda, $\mathbf{V}_B = \dfrac{-j}{6 - j}\,\mathbf{V}_A = \dfrac{1 - j6}{37}\,\mathbf{V}_A = (0.02703 - j0.16216)\,\mathbf{V}_A$; al sustituir en la primera, el coeficiente de $\mathbf{V}_A$ es $0.84234 + j2.94595$, y

$$
\mathbf{V}_A = \frac{5}{0.84234 + j2.94595} = 0.4486 - j1.5690 = 1.632\angle{-74.04^\circ}\,\text{V}
$$

$$
\mathbf{V}_o = \mathbf{V}_B = -0.2423 - j0.1152 = 0.2683\angle{-154.58^\circ}\,\text{V},
\qquad
\mathbf{I}_o = \frac{\mathbf{V}_A - 2\mathbf{V}_B}{3} = 0.3111 - j0.4462 = 0.5440\angle{-55.12^\circ}\,\text{mA}
$$

$$
v_o(t) = 0.2683\cos(3000t - 154.58^\circ)\,\text{V},
\qquad
i_o(t) = 0.544\cos(3000t - 55.12^\circ)\,\text{mA}
$$

(el libro escribe 0.2682 V; la diferencia está en la última cifra: el módulo es 0.26827 V).

*Verificación.*
La LCK del nodo A con los fasores obtenidos, en mA: la fuente entrega $(10 - \mathbf{V}_A)/2 = 4.7757 + j0.7845$, que es la suma de la corriente del capacitor, $4.7069 + j1.3459$, la del inductor, $-0.2423 - j0.1152$, y la de la rama de 3 kΩ, $0.3111 - j0.4462$.
La corriente del inductor es la del resistor de 1 kΩ, $\mathbf{V}_B/1$, como exige el nodo B.
En ngspice, con la fuente como fuente de tensión de 10 V y un análisis de ca de un solo punto en $3000/2\pi = 477.465$ Hz, resultan los mismos fasores.

??? example "Código del problema de práctica 10.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_13.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_13.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_13.m"
        ```

### Ejemplo 10.14 del libro: un circuito dado con impedancias

Se piden las tensiones $\mathbf{V}_1$ y $\mathbf{V}_2$ del circuito de la figura 10.38, dado con impedancias y sin frecuencia, que tiene una fuente de corriente controlada por la tensión $\mathbf{V}_x$; el libro lo resuelve con PSpice y lo valida con una ecuación nodal (pp. 434–436).

![Figura 10.38: a la izquierda, una fuente de corriente de 3∠0° A con la flecha hacia arriba y un resistor de 1 Ω en paralelo, unidos al nodo 1 (V1), del que baja un capacitor de −j1 Ω con la tensión V_x (+ arriba); entre los nodos 1 y 2 hay tres ramas: un resistor de 2 Ω en serie con un inductor de j2 Ω, una fuente de corriente controlada 0.2V_x con la flecha del nodo 1 al 2 y, arriba, un capacitor de −j2; del nodo 2 (V2) baja otro capacitor de −j1 Ω, y un inductor de j2 Ω y un resistor de 2 Ω en serie lo unen con la fuente de 18∠30° V, con el + arriba, a la derecha.](img/cap10/fig-10-38.png)

*Preparación de la simulación.*
Un simulador necesita valores de inductancia y de capacitancia, y el circuito sólo da reactancias.
Como no hay una frecuencia impuesta, se elige la que simplifica la conversión, $\omega = 1$ rad/s, es decir $f = 1/2\pi = 0.159155$ Hz: con ella $L = X_L/\omega = X_L$ y $C = 1/(\omega X_C) = 1/X_C$.
Cada inductor de $j2\,\Omega$ es de 2 H, cada capacitor de $-j1\,\Omega$ es de 1 F y el de $-j2\,\Omega$, de 0.5 F.
Cualquier otra frecuencia sirve, con los valores de $L$ y $C$ calculados para ella: los fasores del resultado no cambian, porque las impedancias son las mismas.
La fuente controlada es de corriente y la controla una tensión (tipo G en SPICE): conduce $0.2\,\mathbf{V}_x$ del nodo 1 al nodo 2, y $\mathbf{V}_x$ es la tensión del capacitor del nodo 1, es decir $\mathbf{V}_x = \mathbf{V}_1$.

*Las ecuaciones nodales.*
En el nodo 1 entran los 3 A de la fuente y salen cinco corrientes: por el resistor de 1 Ω, por el capacitor de $-j1\,\Omega$, por la rama de $2 + j2\,\Omega$, por la fuente controlada y por el capacitor de $-j2\,\Omega$:

$$
\frac{\mathbf{V}_1}{1} + \frac{\mathbf{V}_1}{-j1} + \frac{\mathbf{V}_1 - \mathbf{V}_2}{2 + j2} + 0.2\,\mathbf{V}_1 + \frac{\mathbf{V}_1 - \mathbf{V}_2}{-j2} = 3
$$

Con $1/(-j1) = j$, $1/(2 + j2) = 0.25 - j0.25$ y $1/(-j2) = j0.5$ S,

$$
(1.45 + j1.25)\,\mathbf{V}_1 - (0.25 + j0.25)\,\mathbf{V}_2 = 3
$$

En el nodo 2 salen las corrientes hacia el nodo 1 por las dos ramas pasivas, la del capacitor de $-j1\,\Omega$ y la de la rama de $2 + j2\,\Omega$ que termina en la fuente de $18\angle 30^\circ$ V, y entra la de la fuente controlada:

$$
\frac{\mathbf{V}_2 - \mathbf{V}_1}{2 + j2} + \frac{\mathbf{V}_2 - \mathbf{V}_1}{-j2} + \frac{\mathbf{V}_2}{-j1} + \frac{\mathbf{V}_2 - 18\angle 30^\circ}{2 + j2} = 0.2\,\mathbf{V}_1
$$

$$
-(0.45 + j0.25)\,\mathbf{V}_1 + (0.5 + j)\,\mathbf{V}_2 = (0.25 - j0.25) \cdot 18\angle 30^\circ = 6.364\angle{-15^\circ} = 6.1471 - j1.6471\,\text{A}
$$

El término de la derecha es la fuente de tensión con su impedancia en serie, convertida en una corriente inyectada, como en la sección 10.2.
La fuente controlada agrega $+0.2$ S al elemento diagonal de la primera fila y $-0.2$ S al elemento fuera de la diagonal de la segunda: la matriz no es simétrica.

*Solución.*
Con la regla de Cramer,

$$
\begin{aligned}
\Delta &= (1.45 + j1.25)(0.5 + j) - (0.25 + j0.25)(0.45 + j0.25) = (-0.525 + j2.075) - (0.05 + j0.175) = -0.575 + j1.9 \\
\Delta_1 &= 3\,(0.5 + j) + (0.25 + j0.25)(6.1471 - j1.6471) = 3.4486 + j4.1250 \\
\Delta_2 &= (1.45 + j1.25)(6.1471 - j1.6471) + 3\,(0.45 + j0.25) = 12.3222 + j6.0456
\end{aligned}
$$

$$
\mathbf{V}_1 = \frac{5.3766\angle 50.104^\circ}{1.9851\angle 106.837^\circ} = 2.708\angle{-56.73^\circ}\,\text{V},
\qquad
\mathbf{V}_2 = \frac{13.7254\angle 26.134^\circ}{1.9851\angle 106.837^\circ} = 6.914\angle{-80.70^\circ}\,\text{V}
$$

En forma rectangular, $\mathbf{V}_1 = 1.4857 - j2.2647$ V y $\mathbf{V}_2 = 1.1169 - j6.8234$ V; ngspice da el mismo resultado (2.7085 V y 6.9142 V).

*Verificación.*
Las cinco corrientes que salen del nodo 1 son $1.4857 - j2.2647$ A (resistor), $2.2647 + j1.4857$ A (capacitor de $-j1\,\Omega$), $1.2319 + j1.0475$ A (rama de $2 + j2\,\Omega$), $0.2971 - j0.4529$ A (fuente controlada) y $-2.2794 + j0.1844$ A (capacitor de $-j2\,\Omega$); suman $3.0000 + j0.0000$ A.
En el nodo 2, las tres corrientes que llegan desde el nodo 1 más la que entrega la fuente de tensión, $(18\angle 30^\circ - \mathbf{V}_2)/(2 + j2) = 7.5737 + j0.3380$ A, suman $6.823 + j1.117$ A, que es $\mathbf{V}_2/(-j1) = j\,\mathbf{V}_2$, la corriente del capacitor de ese nodo.

*El control del libro.*
El libro sustituye sus valores sólo en la ecuación del nodo 1, y obtiene $3 - j0.0003$.
Ese control no distingue entre los valores impresos y los correctos, porque en esa ecuación $\mathbf{V}_2$ está multiplicada por un coeficiente pequeño, $0.25 + j0.25$ S, frente a $1.45 + j1.25$ S de $\mathbf{V}_1$.
En la ecuación del nodo 2, los valores del libro ($2.708\angle{-56.74^\circ}$ y $6.911\angle{-80.72^\circ}$ V) dejan un residuo de 0.0039 A y los de arriba, redondeados a las mismas cifras, uno de 0.0004 A, diez veces menor.
Para validar un sistema hay que comprobar todas sus ecuaciones, o al menos una en la que cada incógnita tenga peso.

??? example "Código del ejemplo 10.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_14.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_14.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_14.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 10.14, p. 436, dice que del listado de PSpice se obtiene $\mathbf{V}_2 = 6.911\angle{-80.72^\circ}$ V; debe decir $6.914\angle{-80.70^\circ}$ V, y el listado no lo contiene, porque su `VM(3)` es la tensión del nodo interno entre R2 y L1 de la rama $2 + j2\,\Omega$ que une los nodos 1 y 2, $4.468\angle{-102.65^\circ}$ V.

En el listado, `VM(3) = 4.468E+00` y `VP(3) = -1.026E+02` son la tensión entre el resistor de 2 Ω (R2) y el inductor de 2 H (L1): $\mathbf{V}_1 - (\mathbf{V}_1 - \mathbf{V}_2)\cdot 2/(2 + j2) = 4.468\angle{-102.65^\circ}$ V.
El listado corresponde al circuito correcto: si G1 o el capacitor de $-j2\,\Omega$ llegaran a ese nodo interno en lugar del nodo 2, también cambiaría `VM(1)`.
El valor $6.911\angle{-80.72^\circ}$ V pasa la comprobación del libro con un residuo pequeño porque la ecuación del nodo 1 es poco sensible a $\mathbf{V}_2$; el texto escribe además $-56.74^\circ$ para $\mathbf{V}_1$, donde el listado y el cálculo dan $-56.73^\circ$.

#### Problema de práctica 10.14: dos fuentes de tensión flotantes y una controlada por corriente

Se piden $\mathbf{V}_x$ e $\mathbf{I}_x$ en el circuito de la figura 10.40, dado con impedancias (p. 437).
Respuesta del libro: $\mathbf{V}_x = 9.842\angle 44.78^\circ$ V e $\mathbf{I}_x = 2.584\angle 158^\circ$ A.

![Figura 10.40: a la izquierda, una fuente de corriente de 4∠60° A con la flecha hacia arriba alimenta un nodo del que baja un resistor de 2 Ω; de ese nodo, I_x circula hacia la derecha por un resistor de 1 Ω y un inductor de j2 Ω hasta el nodo V_x, del que baja un capacitor de −j1 Ω; de V_x, un inductor de j2 Ω y un resistor de 1 Ω llegan al borne + de una fuente de tensión dependiente 4I_x, a la derecha; por arriba, una fuente de 12∠0° V, con el + a la izquierda, une el nodo de la fuente de corriente con un conductor que baja por un capacitor de −j0.25 Ω hasta el borne + de la fuente dependiente.](img/cap10/fig-10-40.png)

*Planteo.*
Se llaman N al nodo de la fuente de corriente, X al de $\mathbf{V}_x$, T al borne derecho de la fuente de 12 V y R al borne + de la fuente dependiente; la línea inferior es la referencia.
La fuente de 12 V une N y T, que forman un supernodo con $\mathbf{V}_T = \mathbf{V}_N - 12$; la dependiente fija $\mathbf{V}_R = 4\mathbf{I}_x$, con $\mathbf{I}_x = (\mathbf{V}_N - \mathbf{V}_x)/(1 + j2)$.
Con $1/(1 + j2) = 0.2 - j0.4$ S, $\mathbf{V}_R = (0.8 - j1.6)(\mathbf{V}_N - \mathbf{V}_x)$, y las incógnitas son $\mathbf{V}_N$ y $\mathbf{V}_x$; el capacitor de $-j0.25\,\Omega$ es una admitancia de $j4$ S.

*Ecuaciones.*
Del supernodo salen las corrientes del resistor de 2 Ω, de la rama de $\mathbf{I}_x$ y del capacitor de $-j0.25\,\Omega$, y entra la de la fuente:

$$
\frac{\mathbf{V}_N}{2} + \mathbf{I}_x + j4\,(\mathbf{V}_N - 12 - \mathbf{V}_R) = 4\angle 60^\circ
$$

En el nodo X llega $\mathbf{I}_x$ y salen las corrientes del capacitor de $-j1\,\Omega$ y de la rama de $1 + j2\,\Omega$ hacia R:

$$
\mathbf{I}_x = \frac{\mathbf{V}_x}{-j1} + \frac{\mathbf{V}_x - \mathbf{V}_R}{1 + j2}
$$

Al reemplazar $\mathbf{I}_x$ y $\mathbf{V}_R$ y agrupar,

$$
\begin{bmatrix} -5.7 + j0.4 & 6.2 + j3.6 \\ 0.28 + j1.04 & -0.08 - j0.44 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_N \\ \mathbf{V}_x \end{bmatrix}
=
\begin{bmatrix} 2 + j51.4641 \\ 0 \end{bmatrix}
$$

donde $2 + j51.4641 = 4\angle 60^\circ + 12 \cdot j4$.

*Solución.*

$$
\mathbf{V}_N = 2.6517 + j3.1092\,\text{V},
\qquad
\mathbf{V}_x = 6.9859 + j6.9317 = 9.841\angle 44.78^\circ\,\text{V}
$$

$$
\mathbf{I}_x = \frac{\mathbf{V}_N - \mathbf{V}_x}{1 + j2} = -2.3958 + j0.9692 = 2.584\angle 157.98^\circ\,\text{A}
$$

(el libro escribe 9.842 V; la diferencia está en la última cifra: el módulo es 9.8413 V).

*Verificación.*
El balance de potencia compleja usa todas las corrientes del circuito, también la de la fuente dependiente, que no intervino en las ecuaciones.
Con $\mathbf{V}_T = -9.3483 + j3.1092$ V y $\mathbf{V}_R = 4\mathbf{I}_x = -9.5834 + j3.8767$ V, el capacitor de $-j0.25\,\Omega$ (y la fuente de 12 V) lleva $j4\,(\mathbf{V}_T - \mathbf{V}_R) = 3.0700 + j0.9403$ A, la rama de X a R lleva $4.5359 - j6.0167$ A, y por la fuente dependiente baja la suma, $7.6059 - j5.0764$ A.
La fuente de corriente entrega $8.04 - j1.48$ VA, la de 12 V entrega $-18.42 + j5.64$ VA (absorbe potencia activa) y la dependiente, $46.28 + j9.58$ VA: en total, $35.90 + j13.74$ VA.
Los elementos pasivos absorben $4.17$ W (2 Ω), $3.34 + j6.68$ VA y $28.39 + j56.77$ VA (las dos ramas de $1 + j2\,\Omega$), $-j48.43$ var y $-j1.29$ var (los capacitores): también $35.90 + j13.74$ VA.

??? example "Código del problema de práctica 10.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_14.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_14.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_14.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_14.m"
        ```

*Libro: sección 10.8, ejemplos 10.13 y 10.14, figuras 10.35–10.40, pp. 433–437.*

## 10.9 Aplicaciones

Las ideas del capítulo se usan en todo lo que sigue (potencia en ca, respuesta en frecuencia, circuitos acoplados, trifásicos, filtros).
El libro elige dos aplicaciones con amplificadores operacionales.

### 10.9.1 Multiplicador de capacitancia

En un circuito integrado, un capacitor grande ocupa mucha superficie.
El **multiplicador de capacitancia** de la figura 10.41 hace que un capacitor pequeño $C$ se vea, desde su entrada, como uno mucho mayor.

![Figura 10.41: la entrada, con tensión Vi y corriente Ii, va a la entrada no inversora (nodo 1) de un primer amplificador A1 conectado como seguidor; su salida, a tensión Vi, pasa por R1 hasta la entrada inversora (nodo 2, a 0 V) de un segundo amplificador A2, cuya entrada no inversora va a tierra y cuya retroalimentación es R2; la salida Vo de A2 vuelve al nodo 1 a través del capacitor C.](img/cap10/fig-10-41.png)

El primer amplificador es un seguidor: copia $\mathbf{V}_i$ sin tomar corriente, y así aísla la entrada del resto.
Sin él, el resistor $R_1$ quedaría conectado directamente a la entrada y tomaría una corriente $\mathbf{V}_i/R_1$, de modo que la entrada se vería como un capacitor en paralelo con un resistor.
El segundo es un inversor de ganancia $-R_2/R_1$.
Como no entra corriente al seguidor, toda la corriente de entrada pasa por el capacitor, que tiene $\mathbf{V}_i$ de un lado y $\mathbf{V}_o$ del otro; con la admitancia $j\omega C$ del capacitor, la LCK del nodo 1 es

$$
\mathbf{I}_i = \frac{\mathbf{V}_i - \mathbf{V}_o}{1/(j\omega C)} = j\omega C\,(\mathbf{V}_i - \mathbf{V}_o)
\tag{10.3}
$$

En el nodo 2, la entrada inversora del segundo amplificador, la tensión es nula y no entra corriente: la que llega por $R_1$ desde la salida del seguidor, que está a $\mathbf{V}_i$, sigue por $R_2$ hacia la salida,

$$
\frac{\mathbf{V}_i - 0}{R_1} = \frac{0 - \mathbf{V}_o}{R_2}
\qquad\Rightarrow\qquad
\mathbf{V}_o = -\frac{R_2}{R_1}\,\mathbf{V}_i
\tag{10.4}
$$

Reemplazando (10.4) en (10.3),

$$
\frac{\mathbf{I}_i}{\mathbf{V}_i} = j\omega\left(1 + \frac{R_2}{R_1}\right)C
\tag{10.5}
$$

que es la admitancia de un capacitor de valor

$$
\mathbf{Z}_i = \frac{\mathbf{V}_i}{\mathbf{I}_i} = \frac{1}{j\omega C_{\text{eq}}},
\qquad
C_{\text{eq}} = \left(1 + \frac{R_2}{R_1}\right)C
\tag{10.6–10.7}
$$

La explicación física: el capacitor tiene aplicada la tensión de entrada más su copia invertida y amplificada, así que conduce $1 + R_2/R_1$ veces más corriente de la que conduciría conectado de la entrada a tierra.
La impedancia de entrada es puramente capacitiva a toda frecuencia, porque el factor $1 + R_2/R_1$ es real: los resistores no agregan parte real a $\mathbf{Z}_i$, sólo fijan la escala.
La contrapartida es el margen de tensión: la salida del inversor es $R_2/R_1$ veces la entrada, y para no saturarlo la entrada tiene que ser tanto más pequeña cuanto mayor sea la multiplicación.
Además, el capacitor equivalente tiene siempre un borne a tierra: el circuito no reemplaza a un capacitor conectado entre dos nodos cualesquiera.
Con la misma idea se simulan inductancias (problema 10.89) y resistencias.

### Ejemplo 10.15 del libro: 1 nF que se ve como 101 nF

Se pide la capacitancia equivalente del multiplicador de la figura 10.41 con $R_1 = 10$ kΩ, $R_2 = 1$ MΩ y $C = 1$ nF (p. 438).

![Figura 10.41 con los valores del ejemplo 10.15: la entrada Vi va a la entrada no inversora del seguidor A1; su salida pasa por R1 = 10 kΩ a la entrada inversora de A2, que tiene R2 = 1 MΩ de retroalimentación y la entrada no inversora a tierra; la salida Vo de A2 vuelve a la entrada por el capacitor C = 1 nF.](img/cap10/fig-10-41.png)

*Solución.*
El inversor tiene ganancia $-R_2/R_1 = -10^6/10^4 = -100$, y con (10.7)

$$
C_{\text{eq}} = \left(1 + \frac{R_2}{R_1}\right)C = (1 + 100) \cdot 1\,\text{nF} = 101\,\text{nF}
$$

*Los pasos intermedios con números.*
Con una entrada de prueba $\mathbf{V}_i = 1\angle 0^\circ$ V a 1 kHz ($\omega = 2\pi \cdot 1000 = 6283.2$ rad/s; datos supuestos, porque el enunciado no fija la señal), la salida del inversor es $\mathbf{V}_o = -100$ V y el capacitor tiene entre sus bornes $\mathbf{V}_i - \mathbf{V}_o = 101$ V.
Con (10.3),

$$
\mathbf{I}_i = j\omega C \cdot 101 = j\,6283.2 \cdot 10^{-9} \cdot 101 = j0.6346\,\text{mA}
$$

que es la corriente que tomaría un capacitor de 101 nF conectado entre la entrada y tierra: su reactancia a 1 kHz es $1/(\omega C_{\text{eq}}) = 1576\,\Omega$, frente a los $159.2$ kΩ del capacitor de 1 nF solo.

*Verificación.*
En ngspice, con amplificadores de ganancia $10^6$ y una entrada de 1 V a 1 kHz, la corriente de entrada es $j0.6345$ mA, que corresponde a 100.99 nF.
La diferencia con 101 nF se debe a la ganancia finita de los amplificadores simulados, y se puede calcular: con ganancia $A$, el seguidor entrega $\mathbf{V}_i\,A/(1 + A)$ y el inversor, $-(R_2/R_1)/\bigl[1 + (1 + R_2/R_1)/A\bigr]$ veces su entrada; con $A = 10^6$ el producto es $-99.990$, y $C_{\text{eq}} = (1 + 99.990) \cdot 1\,\text{nF} = 100.99$ nF.

*El margen de tensión.*
El ejemplo con 1 V de entrada sólo es posible en un cálculo: un amplificador real no entrega 100 V.
Si su salida se satura en unos $\pm 13$ V (dato supuesto, del orden de lo que entrega un amplificador alimentado con $\pm 15$ V), la entrada no puede superar $13/100 = 0.13$ V de pico.
Es el compromiso que señala el libro: cuanto mayor es la multiplicación, menor es la tensión de entrada admisible.

??? example "Código del ejemplo 10.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_15.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_15.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_15.m"
        ```

#### Problema de práctica 10.15: una multiplicación por 1001

Se pide la capacitancia equivalente del multiplicador de la figura 10.41 con $R_1 = 10$ kΩ, $R_2 = 10$ MΩ y $C = 10$ nF (p. 439).
Respuesta del libro: 10 µF.

![Figura 10.41 con los valores del problema de práctica 10.15: la entrada Vi va a la entrada no inversora del seguidor A1; su salida pasa por R1 = 10 kΩ a la entrada inversora de A2, que tiene R2 = 10 MΩ de retroalimentación y la entrada no inversora a tierra; la salida Vo de A2 vuelve a la entrada por el capacitor C = 10 nF.](img/cap10/fig-10-41.png)

*Planteo.*
Es el circuito del ejemplo 10.15 con otros valores; la capacitancia equivalente es la de (10.7), $C_{\text{eq}} = (1 + R_2/R_1)\,C$.

*Ecuaciones.*
El inversor tiene ganancia $-R_2/R_1 = -10^7/10^4 = -1000$, y entonces

$$
C_{\text{eq}} = (1 + 1000) \cdot 10\,\text{nF} = 10\,010\,\text{nF}
$$

*Solución.*
$C_{\text{eq}} = 10.01\,\mu$F, que el libro redondea a 10 µF.
Con un factor de 1001, el capacitor de 10 nF se ve desde la entrada como uno de 10.01 µF conectado a tierra.

*Verificación.*
Con una entrada de prueba de 1 V a 1 kHz (datos supuestos, porque el enunciado no fija la señal), la salida del inversor es $-1000$ V, el capacitor tiene 1001 V entre sus bornes y la corriente de entrada es

$$
\mathbf{I}_i = j\omega C \cdot 1001 = j\,2\pi \cdot 1000 \cdot 10^{-8} \cdot 1001 = j62.89\,\text{mA}
$$

que es la corriente de un capacitor de 10.01 µF a 1 kHz (reactancia de 15.90 Ω).
En ngspice, con amplificadores de ganancia $10^9$, la corriente de entrada es $j62.89$ mA y la capacitancia, 10.01 µF.
Una salida de 1000 V sólo es posible en el cálculo: con la saturación de unos $\pm 13$ V del ejemplo 10.15 (dato supuesto), la entrada no puede superar 13 mV de pico.

??? example "Código del problema de práctica 10.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_15.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_15.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_15.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_15.m"
        ```

### 10.9.2 Osciladores

Un **oscilador** convierte la energía de una fuente de cd en una senoide sostenida, sin que ninguna señal externa lo excite.
Aunque la red pública ya entrega ca, su frecuencia es fija (50 Hz o 60 Hz), y la electrónica y las comunicaciones necesitan frecuencias propias, desde fracciones de hertz hasta gigahertz.

Para que la oscilación se sostenga, el lazo formado por el amplificador y su red de retroalimentación debe cumplir los **criterios de Barkhausen**:

1. la ganancia total del lazo debe ser al menos 1, de modo que el amplificador compense la atenuación de la red de retroalimentación;
2. el desplazamiento de fase total del lazo debe ser cero (o un múltiplo de 360°), para que la señal que vuelve refuerce a la que salió.

Las dos condiciones son una sola igualdad compleja (ganancia del lazo igual a $1\angle 0^\circ$), y como la red de retroalimentación depende de la frecuencia, en general se cumplen a una sola frecuencia: ésa es la frecuencia de oscilación.

El libro estudia el **oscilador de puente de Wien** (figura 10.42), uno de los más usados por debajo de 1 MHz: un amplificador no inversor con dos retroalimentaciones.

![Figura 10.42: amplificador operacional con Rf de la salida a la entrada inversora y Rg de la entrada inversora a tierra (retroalimentación negativa, que controla la ganancia); de la salida vo, un resistor R1 en serie con un capacitor C1 llega a la entrada no inversora, y de ese nodo, con tensión v2, bajan a tierra R2 y C2 en paralelo (retroalimentación positiva, que crea la oscilación).](img/cap10/fig-10-42.png)

La retroalimentación positiva es un divisor entre la rama serie y la rama paralelo:

$$
\mathbf{Z}_s = R_1 + \frac{1}{j\omega C_1},
\qquad
\mathbf{Z}_p = R_2 \parallel \frac{1}{j\omega C_2} = \frac{R_2}{1 + j\omega R_2C_2}
\tag{10.8–10.9}
$$

$$
\frac{\mathbf{V}_2}{\mathbf{V}_o} = \frac{\mathbf{Z}_p}{\mathbf{Z}_s + \mathbf{Z}_p}
= \frac{\omega R_2C_1}{\omega(R_2C_1 + R_1C_1 + R_2C_2) + j(\omega^2R_1C_1R_2C_2 - 1)}
\tag{10.10–10.11}
$$

El paso de (10.10) a (10.11) tiene tres operaciones.
Primero se divide numerador y denominador por $\mathbf{Z}_p$ y se multiplica por $R_2$, con lo que queda $R_2/\bigl[R_2 + \mathbf{Z}_s(1 + j\omega R_2C_2)\bigr]$.
Después se desarrolla el producto, con $\mathbf{Z}_s = R_1 - j/(\omega C_1)$:

$$
\Bigl(R_1 - \frac{j}{\omega C_1}\Bigr)(1 + j\omega R_2C_2) = R_1 + \frac{R_2C_2}{C_1} + j\Bigl(\omega R_1R_2C_2 - \frac{1}{\omega C_1}\Bigr)
$$

Por último se multiplican numerador y denominador por $\omega C_1$, para eliminar las fracciones, y se agrupan las partes real e imaginaria.

El amplificador no inversor no desfasa, porque su ganancia $1 + R_f/R_g$ es real y positiva; todo el desfase del lazo es entonces el de la red.
La condición de fase exige que $\mathbf{V}_2/\mathbf{V}_o$ sea real y positivo, es decir, que se anule la parte imaginaria del denominador, $\omega_o^2R_1C_1R_2C_2 - 1 = 0$:

$$
\omega_o = \frac{1}{\sqrt{R_1R_2C_1C_2}}
\tag{10.12}
$$

A esa frecuencia sólo queda la parte real del denominador, y la razón de retroalimentación vale $R_2C_1/(R_2C_1 + R_1C_1 + R_2C_2)$.
Con la elección habitual $R_1 = R_2 = R$ y $C_1 = C_2 = C$, los tres productos del denominador son iguales a $RC$ y

$$
\omega_o = \frac{1}{RC},
\qquad
f_o = \frac{1}{2\pi RC},
\qquad
\frac{\mathbf{V}_2}{\mathbf{V}_o}\bigg|_{\omega_o} = \frac{RC}{3RC} = \frac{1}{3}
\tag{10.13–10.15}
$$

A esa frecuencia la red de Wien entrega un tercio de la salida, en fase.
El mismo resultado se obtiene con las impedancias: en $\omega_o = 1/(RC)$ la reactancia de cada capacitor es $1/(\omega_oC) = R$, de modo que $\mathbf{Z}_s = R - jR$ y $\mathbf{Z}_p = R(-jR)/(R - jR) = (R - jR)/2$, la mitad de $\mathbf{Z}_s$ con el mismo ángulo, y el divisor da $\tfrac{1}{2}/(1 + \tfrac{1}{2}) = \tfrac{1}{3}$.

Fuera de $\omega_o$ la red atenúa más y desfasa.
Con $R$ y $C$ iguales y $x = \omega RC = \omega/\omega_o$, la expresión (10.11) se reduce a

$$
\frac{\mathbf{V}_2}{\mathbf{V}_o} = \frac{1}{3 + j\,(x - 1/x)}
$$

que vale $0.298\angle 26.57^\circ$ a la mitad de la frecuencia de oscilación ($x = 0.5$) y $0.298\angle{-26.57^\circ}$ al doble ($x = 2$): el módulo es máximo en $\omega_o$ y la fase pasa por cero sólo allí, y por eso el circuito oscila a esa frecuencia y no a otra.

La condición de ganancia exige entonces que el no inversor tenga ganancia 3:

$$
\frac{\mathbf{V}_o}{\mathbf{V}_2} = 1 + \frac{R_f}{R_g} = 3
\qquad\Rightarrow\qquad
R_f = 2R_g
\tag{10.16–10.17}
$$

La ganancia del lazo en $\omega_o$ es el producto de las dos, $(1 + R_f/R_g) \cdot \tfrac{1}{3}$.
Si es menor que 1, cada vuelta por el lazo devuelve una señal menor que la anterior y cualquier oscilación se extingue; si es mayor que 1, la oscilación crece hasta que la saturación del amplificador la limita y la deforma; si es exactamente 1, se mantiene con amplitud constante.
En la práctica se usa una ganancia ligeramente mayor que 3 para que la oscilación se inicie, con algún elemento no lineal que la limite.
El límite de alrededor de 1 MHz lo impone el propio amplificador operacional: su respuesta no es instantánea, y a frecuencias altas ese atraso agrega un desfase que impide cumplir la condición de fase.

El análisis fasorial se aplica aquí a un circuito sin fuente senoidal: lo que se busca no es la respuesta a una excitación, sino la frecuencia a la que una senoide puede circular por el lazo y volver igual a sí misma.

### Ejemplo 10.16 del libro: un oscilador de 100 kHz

Se pide diseñar un oscilador de puente de Wien, el de la figura 10.42, que oscile a 100 kHz (p. 440).

![Figura 10.42 con los valores del diseño del ejemplo 10.16: Rf = 20 kΩ de la salida a la entrada inversora y Rg = 10 kΩ de esa entrada a tierra; de la salida vo, R1 = 10 kΩ en serie con C1 = 159 pF hasta la entrada no inversora, de la que bajan a tierra R2 = 10 kΩ y C2 = 159 pF en paralelo.](img/cap10/fig-10-42.png)

*Planteo.*
Es un problema de diseño: hay una condición de frecuencia y una de ganancia, y cuatro componentes de la red más dos de la ganancia, de modo que hay infinitas soluciones y se eligen valores convenientes.
Con $R_1 = R_2 = R$ y $C_1 = C_2 = C$ quedan dos incógnitas para la frecuencia, $R$ y $C$, ligadas por (10.14).

*Frecuencia.*

$$
RC = \frac{1}{2\pi f_o} = \frac{1}{2\pi \cdot 100 \times 10^3} = 1.592 \times 10^{-6}\,\text{s}
$$

Se fija primero el resistor, porque los capacitores se consiguen en menos valores: con $R = 10$ kΩ,

$$
C = \frac{1.592 \times 10^{-6}}{10 \times 10^3} = 159.2\,\text{pF}
$$

(el libro redondea $RC$ a $1.59 \times 10^{-6}$ s y escribe 159 pF).

*Ganancia.*
La red entrega un tercio de la salida en $f_o$, así que el amplificador no inversor debe tener ganancia 3: $R_f/R_g = 2$, por ejemplo $R_f = 20$ kΩ y $R_g = 10$ kΩ.

*Verificación.*
Con $R = 10$ kΩ y $C = 159.15$ pF, a 100 kHz la reactancia de cada capacitor es $1/(2\pi \cdot 10^5 \cdot 159.15 \times 10^{-12}) = 10$ kΩ, igual a $R$, y entonces

$$
\mathbf{Z}_s = 10 - j10\,\text{k}\Omega,
\qquad
\mathbf{Z}_p = 5 - j5\,\text{k}\Omega,
\qquad
\frac{\mathbf{V}_2}{\mathbf{V}_o} = \frac{5 - j5}{15 - j15} = \frac{1}{3}
$$

real y positivo, como exige la condición de fase; la ganancia del lazo es $3 \cdot \tfrac{1}{3} = 1$.
En ngspice, la red de Wien con esos valores da a 100 kHz $\mathbf{V}_2/\mathbf{V}_o = 0.33333$ con parte imaginaria menor que $10^{-10}$.
Con el capacitor redondeado a 159 pF, la frecuencia resulta $1/(2\pi \cdot 10^4 \cdot 159 \times 10^{-12}) = 100.10$ kHz, un 0.1 % por encima de la pedida: la tolerancia de los componentes reales pesa más que ese redondeo.

??? example "Código del ejemplo 10.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/ejemplo_10_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_16.py"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_16.m"
        --8<-- "src/course/apuntes/cap10/ejemplo_10_16.m"
        ```

#### Problema de práctica 10.16: la frecuencia de un oscilador dado

Se pide la frecuencia $f_o$ del oscilador de puente de Wien de la figura 10.42 con $R_1 = R_2 = 2.5$ kΩ y $C_1 = C_2 = 1$ nF (p. 441).
Respuesta del libro: 63.66 kHz.

![Figura 10.42 con los valores del problema de práctica 10.16: Rf de la salida a la entrada inversora y Rg de esa entrada a tierra; de la salida vo, R1 = 2.5 kΩ en serie con C1 = 1 nF hasta la entrada no inversora, de la que bajan a tierra R2 = 2.5 kΩ y C2 = 1 nF en paralelo.](img/cap10/fig-10-42.png)

*Planteo.*
Es el cálculo inverso del ejemplo 10.16: los componentes de la red de Wien están dados y se pide la frecuencia a la que se cumple la condición de fase, (10.12); con resistores y capacitores iguales, (10.14).

*Ecuaciones.*

$$
f_o = \frac{1}{2\pi RC},
\qquad
RC = 2.5 \times 10^3 \cdot 10^{-9} = 2.5\,\mu\text{s}
$$

*Solución.*

$$
f_o = \frac{1}{2\pi \cdot 2.5 \times 10^{-6}} = 63\,662\,\text{Hz} = 63.66\,\text{kHz}
$$

Para que la oscilación se sostenga, el no inversor necesita además ganancia 3, $R_f = 2R_g$, que el enunciado no pide.

*Verificación.*
En $f_o$ la reactancia de cada capacitor es $1/(2\pi f_o C) = RC/C = R = 2.5$ kΩ, de modo que $\mathbf{Z}_s = 2.5 - j2.5$ kΩ y $\mathbf{Z}_p = 2.5 \parallel (-j2.5) = 1.25 - j1.25$ kΩ, y la red entrega $\mathbf{Z}_p/(\mathbf{Z}_s + \mathbf{Z}_p) = 1/3$, real y positivo, como exige la condición de fase.
En ngspice, la red de Wien con esos valores da a 63 662 Hz $\mathbf{V}_2/\mathbf{V}_o = 0.33333$, con parte imaginaria menor que $10^{-16}$.

??? example "Código del problema de práctica 10.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_16.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_10_16.py"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_16.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_10_16.m"
        --8<-- "src/course/apuntes/cap10/problema_de_practica_10_16.m"
        ```

*Libro: sección 10.9, ecuaciones (10.3)–(10.17), figuras 10.41 y 10.42, ejemplos 10.15 y 10.16, pp. 437–441.*

## 10.10 Resumen

| Idea | Fórmula o regla | Libro |
|:--|:--|:--|
| Análisis nodal | $\mathbf{Y}\mathbf{V} = \mathbf{I}$; $Y_{kk}$ = suma de admitancias del nodo, $Y_{km}$ = $-$admitancia entre $k$ y $m$ | 10.2 |
| Análisis de lazo | $\mathbf{Z}\mathbf{I} = \mathbf{V}$; $Z_{kk}$ = suma de impedancias del lazo, $Z_{km}$ = $-$impedancia compartida | 10.3 |
| Superposición, una frecuencia | se suman los fasores parciales | 10.4 |
| Superposición, varias frecuencias | un circuito fasorial por frecuencia; se suman las respuestas en el tiempo | 10.4 |
| Transformación de fuentes | $\mathbf{V}_s = \mathbf{Z}_s\mathbf{I}_s$, misma $\mathbf{Z}_s$ en serie o en paralelo | (10.1) |
| Thevenin y Norton | $\mathbf{V}_{\text{Th}} = \mathbf{Z}_N\mathbf{I}_N$, $\mathbf{Z}_{\text{Th}} = \mathbf{Z}_N = \mathbf{V}_{\text{ca}}/\mathbf{I}_{cc}$ | (10.2) |
| Inversor con impedancias | $\mathbf{V}_o/\mathbf{V}_s = -\mathbf{Z}_f/\mathbf{Z}_i$ | 10.7 |
| Multiplicador de capacitancia | $C_{\text{eq}} = (1 + R_2/R_1)\,C$ | (10.7) |
| Oscilador de Wien | $\omega_o = 1/\sqrt{R_1R_2C_1C_2}$; con $R$ y $C$ iguales, $f_o = 1/(2\pi RC)$ y $R_f = 2R_g$ | (10.12)–(10.17) |
| Red de potencia | $\mathbf{Z}_{\text{bus}} = \mathbf{Y}_{\text{bus}}^{-1}$, $\mathbf{Z}_{\text{Th},k} = Z_{kk}$, $\mathbf{I}_{cc,k} = \mathbf{V}_k/Z_{kk}$ | ejemplos propios |

Ideas que conviene retener:

- En estado estable senoidal, todo método de cd se aplica en ca: se cambian resistencias por impedancias y números reales por complejos, y el resto del razonamiento no cambia.
- Un circuito fasorial vale para una frecuencia; con varias, superposición y suma en el tiempo, y un equivalente de Thevenin distinto para cada frecuencia.
- La transformación de fuentes y los equivalentes de Thevenin y Norton sólo describen lo que se ve desde los terminales; lo que ocurre dentro de cada modelo no representa el interior real.
- Un simulador resuelve la aritmética, pero sus resultados se validan siempre, al menos con una ecuación nodal (en dos ejemplos del libro, el listado o su lectura tienen errores).
- En una red de potencia, el análisis nodal es $\mathbf{Y}_{\text{bus}}\mathbf{V} = \mathbf{I}$, los generadores entran en forma de Norton, cada línea interviene en cuatro elementos de la matriz, la diagonal de $\mathbf{Z}_{\text{bus}}$ da el equivalente de Thevenin y el nivel de cortocircuito de cada barra, y las armónicas se estudian con una $\mathbf{Y}_{\text{bus}}$ por frecuencia.

## Para practicar

Problemas del libro (pp. 443–455), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 10.2 Análisis nodal | [10.1](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-1), [10.7](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-7), [10.14](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-14), [10.17](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-17), [10.21](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-21) | 10.1 a 10.23 |
| 10.3 Análisis de lazo | [10.24](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-24), [10.26](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-26), [10.34](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-34), [10.37](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-37) | 10.24 a 10.39 |
| 10.4 Teorema de superposición | [10.40](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-40), [10.41](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-41), [10.45](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-45) | 10.40 a 10.48 |
| 10.5 Transformación de fuentes | [10.49](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-49), [10.52](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-52), [10.54](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-54) | 10.49 a 10.54 |
| 10.6 Circuitos equivalentes de Thevenin y Norton | [10.55](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-55), [10.57](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-57), [10.66](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-66), [10.68](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-68) | 10.55 a 10.68 |
| 10.7 Circuitos de ca con amplificadores operacionales | [10.69](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-69), [10.73](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-73), [10.75](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-75) | 10.69 a 10.80 |
| 10.8 Análisis de ca con el uso de PSpice | [10.81](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-81), [10.82](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-82), [10.87](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-87) | 10.81 a 10.88 |
| 10.9 Aplicaciones | [10.89](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-89), [10.90](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-90), [10.93](../respuestas/cap10-analisis-senoidal-en-estado-estable.md#p10-93) | 10.89 a 10.96 |

Ningún problema del capítulo está marcado con asterisco, y el capítulo no tiene grupo de problemas de mayor extensión.
Varios problemas piden resolver con otro método un circuito ya resuelto, y sirven de verificación cruzada: el 10.33 repite el 10.15 con lazos, el 10.34 y el 10.35 resuelven con lazos el ejemplo 10.10 y el problema de práctica 10.10, el 10.54 repite el 10.7 con transformación de fuentes y el 10.82 el 10.19 con PSpice.
El 10.41 y el 10.45 tienen fuentes de dos frecuencias, como el ejemplo 10.6; el 10.21 pide el comportamiento en $\omega = 0$, $\omega \to \infty$ y en la resonancia, el mismo razonamiento del barrido armónico de la sección 10.4.
Las preguntas de repaso de las pp. 441–442, con sus respuestas, sirven como autoevaluación rápida.

Los ejemplos 10.1 a 10.4 y los problemas de práctica 10.1 a 10.4 están resueltos, con netlists de SPICE para simular en el navegador y programas en Python y Octave, en la [página de ejercicios del capítulo 10](../exercises/sadiku-cap10.md).
