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

### Qué cambia y qué no respecto de cd

Las leyes de Kirchhoff, la ley de Ohm fasorial, los divisores, la combinación serie y paralelo y la linealidad son las mismas; por eso las técnicas también lo son.
Lo que cambia es la aritmética: cada ecuación tiene coeficientes complejos, y un sistema de $n$ ecuaciones complejas equivale a $2n$ ecuaciones reales.
A mano, conviene la forma rectangular para sumar y la polar para multiplicar y dividir; con más de dos incógnitas, lo razonable es escribir el sistema en forma matricial y resolverlo con una computadora (NumPy, Octave, MATLAB), que trabaja con complejos de manera nativa.

Dos advertencias válidas para todo el capítulo:

- el método sólo da la respuesta **de estado estable**, la que queda cuando el transitorio se extinguió; las condiciones iniciales no intervienen;
- un circuito fasorial vale para **una sola frecuencia**; si hay fuentes de frecuencias distintas, hay que resolver un circuito por frecuencia (sección 10.4).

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

### La matriz de admitancias por inspección

Si el circuito sólo tiene fuentes de corriente independientes, las ecuaciones de todos los nodos se escriben de una vez como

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

Los ejemplos 10.1 (una fuente controlada por corriente que vuelve asimétrica la matriz) y 10.2 (un supernodo) del libro, con sus problemas de práctica, están resueltos con SPICE, Python y Octave en la [página de ejercicios del capítulo](../exercises/sadiku-cap10.md), con la misma notación de estos apuntes.
En pocas líneas:

- **Ejemplo 10.1 del libro** (p. 414): con $\omega = 4$ rad/s, el capacitor de 0.1 F es $-j2.5\,\Omega$ y los inductores de 1 H y 0.5 H, $j4\,\Omega$ y $j2\,\Omega$; la corriente de control es la del capacitor, $\mathbf{I}_x = \mathbf{V}_1/(-j2.5) = j0.4\,\mathbf{V}_1$, y al llevar la fuente $2\mathbf{I}_x$ a la ecuación del nodo 2 queda un término $-j0.8\,\mathbf{V}_1$ fuera de la diagonal que rompe la simetría.
  Las dos LCK dan $\mathbf{V}_1 = 18.97\angle 18.43^\circ$ V y $\mathbf{V}_2 = 13.91\angle{-161.57^\circ}$ V, y entonces $\mathbf{I}_x = 7.59\angle 108.43^\circ$ A, es decir $i_x = 7.59\cos(4t + 108.43^\circ)$ A.

![Figura 10.1: a la izquierda, la fuente de 20 cos 4t V con el + arriba; un resistor de 10 Ω la une con el nodo 1, del que baja un capacitor de 0.1 F por el que circula i_x hacia abajo; un inductor de 1 H une el nodo 1 con el nodo 2, del que bajan una fuente de corriente controlada 2i_x, con la flecha hacia arriba, y un inductor de 0.5 H; la línea inferior es la referencia.](img/cap10/fig-10-01.png)

??? example "Código del ejemplo 10.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_1.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_1.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_1.m"
        ```

- **Ejemplo 10.2 del libro** (p. 416): la fuente de $10\angle 45^\circ$ V entre los nodos 1 y 2, con el + del lado del nodo 1, forma un supernodo; el resistor de 4 Ω en paralelo con ella no cambia las tensiones.
  La LCK del supernodo, $3 = \mathbf{V}_1/(-j3) + \mathbf{V}_2/(j6) + \mathbf{V}_2/12$, con $\mathbf{V}_1 = \mathbf{V}_2 + 10\angle 45^\circ$, da $\mathbf{V}_2 = 31.41\angle{-87.18^\circ}$ V y $\mathbf{V}_1 = 25.78\angle{-70.48^\circ}$ V.

![Figura 10.4: a la izquierda, una fuente de corriente de 3∠0° A con la flecha hacia arriba alimenta el nodo 1 (V1), del que baja un capacitor de −j3 Ω; un resistor de 4 Ω une los nodos 1 y 2, y por arriba una fuente de 10∠45° V, con el + del lado del nodo 1, une los mismos nodos; del nodo 2 (V2) bajan un inductor de j6 Ω y un resistor de 12 Ω hasta la referencia.](img/cap10/fig-10-04.png)

??? example "Código del ejemplo 10.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_2.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_2.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_2.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 10.1, p. 415, dice $\mathbf{V}_2 = 13.91\angle 198.3^\circ$ V; debe decir $13.91\angle 198.43^\circ$ V, es decir $13.91\angle{-161.57^\circ}$ V, porque $\mathbf{V}_2 = -220/(15 - j5)$ tiene el ángulo de $15 - j5$ ($-18.43^\circ$) cambiado de signo y corrido $180^\circ$ por el signo menos.

$\mathbf{I}_x$ y la respuesta final no dependen de $\mathbf{V}_2$ y son correctos.

### Ejemplo: una red de tres barras como $\mathbf{Y}_{\text{bus}}\mathbf{V} = \mathbf{I}$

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

Las fuentes de corriente se tratan como en cd.
Si una fuente de corriente pertenece a un solo lazo, fija directamente esa corriente de lazo (con el signo que corresponda a su flecha).
Si está entre dos lazos, se forma un **superlazo**: se escribe la LTK por el contorno que rodea a los dos, evitando la rama de la fuente, y se agrega la ecuación que relaciona las dos corrientes con la de la fuente.
Las fuentes dependientes, como en el análisis nodal, rompen la simetría de la matriz.

Una limitación que el libro recuerda: el análisis de mallas, con lazos que son las «ventanas» del dibujo, sólo sirve para circuitos planos, los que se pueden dibujar sin que se crucen ramas; en palabras del libro, el método, por su naturaleza misma, «debe aplicarse a circuitos planares» (p. 417).

### Nodos o lazos

En un circuito pequeño la elección depende de cuál da menos ecuaciones y cuál se adapta mejor a las fuentes presentes: el nodal conviene con fuentes de corriente y muchas ramas en paralelo, el de lazo con fuentes de tensión y ramas en serie.
Un circuito conexo con $b$ ramas y $n$ nodos (contando la referencia) tiene $n - 1$ ecuaciones nodales y $b - n + 1$ ecuaciones de lazo independientes.
En la red de tres barras de la sección anterior hay 7 ramas (tres líneas, dos fuentes con su reactancia, la carga y el banco) y 4 nodos: 3 ecuaciones nodales frente a 4 de lazo.

Los programas de redes de potencia usan siempre el análisis nodal, por razones que van más allá del número de ecuaciones: las tensiones de barra son lo que se mide y se controla, la matriz se forma barra por barra sin buscar lazos, la red no tiene por qué ser plana (las líneas se cruzan en el mapa sin tocarse), y cada elemento conectado a tierra (un generador, una carga, un banco) agrega una ecuación de lazo pero ninguna nodal.
El análisis de lazo reaparece, en cambio, en el estudio de corrientes que circulan por un lazo de la red, como la corriente de circulación del transformador desfasador del capítulo 9.

### Ejemplos del libro

Los ejemplos 10.3 (tres lazos, uno de ellos con una fuente de corriente propia) y 10.4 (un superlazo, resuelto por eliminación y con MATLAB), y los problemas de práctica 10.3 y 10.4, están resueltos con SPICE, Python y Octave en la [página de ejercicios del capítulo](../exercises/sadiku-cap10.md).
Allí se ve también la comprobación que conviene hacer siempre: con las corrientes de lazo se reconstruyen las tensiones de los nodos, y con ellas el balance de potencia compleja del circuito.

- **Ejemplo 10.3 del libro** (p. 417): con tres corrientes de lazo en sentido horario, la fuente de 5 A pertenece sólo al lazo 3 y lo resuelve directamente, $\mathbf{I}_3 = 5$ A; quedan dos ecuaciones, $(8 + j8)\mathbf{I}_1 + j2\,\mathbf{I}_2 = j50$ y $j2\,\mathbf{I}_1 + (4 - j4)\mathbf{I}_2 = -j30$, de las que $\mathbf{I}_2 = 6.12\angle{-35.22^\circ}$ A.
  La corriente pedida circula contra $\mathbf{I}_2$: $\mathbf{I}_o = -\mathbf{I}_2 = 6.12\angle 144.78^\circ$ A.

![Figura 10.7: tres lazos con sus corrientes I1, I2 e I3 en sentido horario. Arriba a la izquierda, una fuente de corriente de 5∠0° A con la flecha hacia arriba (lazo 3); abajo a la izquierda, un resistor de 8 Ω (lazo 1); un inductor de j10 Ω separa los lazos 1 y 3; en la rama central, dos capacitores de −j2 Ω, uno entre los lazos 3 y 2 y otro entre los lazos 1 y 2; a la derecha, un resistor de 4 Ω arriba y una fuente de 20∠90° V con el + arriba, junto a la cual sube la corriente I_o.](img/cap10/fig-10-07.png)

??? example "Código del ejemplo 10.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_3.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_3.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_3.m"
        ```

- **Ejemplo 10.4 del libro** (p. 419): con cuatro corrientes de lazo, la fuente de 3 A está en un solo lazo y fija su corriente, $\mathbf{I}_2 = -3$ A, y la de 4 A queda entre los lazos 3 y 4, que forman un superlazo con $\mathbf{I}_4 - \mathbf{I}_3 = 4$ A.
  Con las otras dos ecuaciones, $\mathbf{I}_1 = 3.618\angle 274.48^\circ$ A y $\mathbf{V}_o = -j2(\mathbf{I}_1 - \mathbf{I}_2) = -7.2138 - j6.5655 = 9.754\angle 222.31^\circ$ V.
  El libro escribe $9.756\angle 222.32^\circ$ V porque opera con $\mathbf{I}_1$ redondeado a $3.618\angle 274.5^\circ$ A; su resultado con MATLAB es el exacto.

![Figura 10.9: a la izquierda, un capacitor de −j4 Ω arriba y una fuente de 10∠0° V con el + arriba abajo; un resistor de 8 Ω une la rama izquierda con el nodo central; en la rama central, una fuente de corriente de 4∠0° A con la flecha hacia arriba y, abajo, un capacitor de −j2 Ω con la tensión V_o (+ arriba); un inductor de j5 Ω une el nodo central con la rama derecha, que tiene un resistor de 6 Ω arriba y una fuente de corriente de 3∠0° A con la flecha hacia arriba abajo.](img/cap10/fig-10-09.png)

??? example "Código del ejemplo 10.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_4.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_4.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_4.m"
        ```

*Libro: sección 10.3, ejemplos 10.3 y 10.4, figuras 10.7–10.11, pp. 417–421.*

## 10.4 Teorema de superposición

### Fuentes de una misma frecuencia

Un circuito de ca con elementos lineales es lineal, y la superposición vale como en cd: la respuesta a varias fuentes independientes es la suma de las respuestas a cada una actuando sola, con las demás **apagadas** (una fuente de tensión apagada es un cortocircuito, una de corriente apagada es un circuito abierto; las fuentes dependientes nunca se apagan).
Si todas las fuentes tienen la misma frecuencia, las respuestas parciales son fasores de esa frecuencia y se suman como fasores.

En ese caso la superposición rara vez es el camino más corto: el ejemplo 10.5 del libro resuelve con ella el circuito del ejemplo 10.3, y llega al mismo resultado con el doble de trabajo.
Su utilidad es otra: muestra **cuánto aporta cada fuente**, que es lo que interesa cuando se quiere saber qué resulta si una de ellas cambia.

### Fuentes de frecuencias distintas

Aquí la superposición deja de ser una alternativa y pasa a ser el **único** método.
Las impedancias dependen de la frecuencia, así que no existe un único circuito fasorial: hay uno por cada frecuencia, con sus propias reactancias.
Se resuelve cada uno por separado, cada resultado se lleva al dominio del tiempo, y sólo entonces se suman.
Una fuente de cd es el caso $\omega = 0$: el inductor es un cortocircuito ($j\omega L = 0$) y el capacitor un circuito abierto ($1/j\omega C \to \infty$).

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
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_6.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_6.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_6.m"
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

- Ejemplo 10.5 (p. 421): para el circuito de la figura 10.7, la fuente de $j20$ V sola da $\mathbf{I}_o' = j20/(4 - j2 + \mathbf{Z}) = -2.353 + j2.353$ A, con $\mathbf{Z} = (-j2)\parallel(8 + j10) = 0.25 - j2.25\,\Omega$; la de 5 A sola, con tres corrientes de lazo, $\mathbf{I}_o'' = -2.647 + j1.176$ A; la suma, $-5 + j3.529 = 6.12\angle 144.78^\circ$ A, es la del ejemplo 10.3.

![Figura 10.12: los dos circuitos parciales del ejemplo 10.5. a) Con la fuente de corriente abierta: la fuente de j20 V, con el + arriba, a la derecha, el resistor de 4 Ω arriba y los dos capacitores de −j2 Ω en la rama central; el inductor de j10 Ω y el resistor de 8 Ω quedan en una rama colgada de la unión de los capacitores; I_o' sube junto a la fuente. b) Con la fuente de tensión en corto: la fuente de 5 A, con la flecha hacia arriba, en el lazo 3, el inductor de j10 Ω, el resistor de 8 Ω, los dos capacitores y el resistor de 4 Ω, con las corrientes de lazo I1, I2 e I3 e I_o'' subiendo por el corto de la derecha.](img/cap10/fig-10-12.png)

??? example "Código del ejemplo 10.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_5.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_5.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_5.m"
        ```

### Ejemplo: aportes de dos fuentes y una armónica en la red de tres barras

Ejemplo original, con datos supuestos: la red es la de la sección 10.2, y la corriente armónica se eligió para el ejemplo.

- a) Separar la corriente de la línea 1-2 en el aporte del generador y el de la red externa.
- b) Si la red externa pasa de $108\angle 0^\circ$ kV a $108\angle{-3^\circ}$ kV, calcular la nueva corriente de la línea 1-2 sin volver a resolver la red.
- c) Si una carga no lineal (un rectificador) en la barra 2 inyecta en la red una corriente de quinta armónica de 25 A de pico, $i_h(t) = 25\cos(5\omega t)$ A, calcular la tensión de quinta armónica en la barra 2, con el banco de capacitores y sin él.
- d) Escribir la tensión total de la barra 2 en función del tiempo.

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
Dos precauciones:

- la equivalencia vale **sólo hacia afuera**: cualquier circuito conectado entre a y b ve la misma tensión y la misma corriente, pero lo que ocurre dentro de cada forma (la corriente en $\mathbf{Z}_s$, la potencia que absorbe) es distinto;
- una fuente ideal no se transforma: una fuente de tensión sin impedancia en serie daría una corriente infinita, y una de corriente sin impedancia en paralelo, una tensión infinita.

La técnica sirve para reducir un circuito paso a paso: se transforma una fuente, se combinan las impedancias que quedaron en paralelo (o en serie), se vuelve a transformar, y así hasta que queda un divisor.

- Ejemplo 10.7 (p. 425): la fuente de $20\angle{-90^\circ}$ V con 5 Ω pasa a $-j4$ A en paralelo con 5 Ω; el paralelo de 5 Ω con $3 + j4\,\Omega$ es $2.5 + j1.25\,\Omega$; de vuelta a fuente de tensión, $-j4(2.5 + j1.25) = 5 - j10$ V; y el divisor con el resto del lazo da $\mathbf{V}_x = 10(5 - j10)/(16.5 - j11.75) = 5.519\angle{-27.98^\circ}$ V, que el libro redondea a $-28^\circ$.

![Figura 10.17: a la izquierda, la fuente de 20∠−90° V con el + arriba; arriba, un resistor de 5 Ω hasta un nodo del que baja una rama de 3 Ω y j4 Ω en serie; de ese nodo siguen, arriba, un resistor de 4 Ω y un capacitor de −j13 Ω hasta la rama derecha, donde baja un resistor de 10 Ω con la tensión V_x (+ arriba).](img/cap10/fig-10-17.png)

??? example "Código del ejemplo 10.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_7.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_7.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_7.m"
        ```

### Ejemplo: el generador como fuente de corriente

Ejemplo original, con los datos del generador de la red de la sección 10.2.
El generador de la barra 1 se representa con su fuerza electromotriz $\mathbf{E}_G = 112\angle 6^\circ$ kV detrás de una reactancia de $j25\,\Omega$ (que reúne la del generador y la de su transformador elevador), y en la red está entregando su corriente con la barra a $\mathbf{V}_1 = 110.02\angle 1.50^\circ$ kV, es decir $109.9778 + j2.8740$ kV en la forma rectangular de la sección 10.2, que es la que se usa abajo.

- a) Obtener la forma de Norton del generador y dar un significado físico a su corriente.
- b) Comprobar que las dos formas entregan a la barra la misma corriente.
- c) Comparar la corriente por la reactancia en una y otra forma.

![Esquema propio: el generador visto desde la barra 1, en dos formas equivalentes unidas por una flecha doble. A la izquierda, la forma de Thevenin: la fuente E_G = 112∠6° kV, con el + arriba, en serie con la reactancia j25 Ω hasta el borne de la barra 1; la corriente I_G sale hacia la barra y entre el borne y la tierra está la tensión V_1, con el + arriba. A la derecha, la forma de Norton: la fuente de corriente I_N = 4480∠−84° A, con la flecha hacia arriba, en paralelo con la misma reactancia j25 Ω, por la que baja la corriente V_1/j25; al borne de la barra 1 sale la misma I_G con la misma tensión V_1.](img/cap10/esquema-generador-norton.png)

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
Para la impedancia hay tres caminos, como en cd:

- **apagar las fuentes independientes** y combinar las impedancias vistas desde a-b (sólo si no hay fuentes dependientes);
- **conectar una fuente de prueba** entre a y b, con las independientes apagadas y las dependientes activas, y calcular $\mathbf{Z}_{\text{Th}} = \mathbf{V}_{\text{prueba}}/\mathbf{I}_{\text{prueba}}$;
- **dividir** $\mathbf{Z}_{\text{Th}} = \mathbf{V}_{\text{Th}}/\mathbf{I}_N$, si ya se tienen las dos.

La novedad en ca es que $\mathbf{Z}_{\text{Th}}$ es compleja (puede ser inductiva o capacitiva) y que el equivalente vale **para una sola frecuencia**.
Con fuentes de varias frecuencias hay que calcular un equivalente para cada una (las impedancias cambian con $\omega$), y esos equivalentes no se pueden combinar en uno solo.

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
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_8.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_8.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_8.m"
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
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_10.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_10.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_10.m"
        ```

- Ejemplo 10.9 (p. 428): con una fuente dependiente $0.5\mathbf{I}_o$ no se pueden combinar impedancias; la LCK da $\mathbf{I}_o = 10$ A y la LTK $\mathbf{V}_{\text{Th}} = 10(2 - j4) - 5(4 + j3) = -j55$ V; con una fuente de prueba de 3 A en a-b, $\mathbf{I}_o = 2$ A, $\mathbf{V}_s = 2(6 - j)$ V y $\mathbf{Z}_{\text{Th}} = 4 - j0.667\,\Omega$.
  El Norton equivalente es $\mathbf{I}_N = -j55/(4 - j0.667) = 13.56\angle{-80.54^\circ}$ A.

![Figura 10.25: a la izquierda, una fuente de corriente de 15∠0° A con la flecha hacia arriba; de la línea superior baja una rama de 2 Ω y −j4 Ω en serie, por la que baja la corriente I_o; arriba, un resistor de 4 Ω y un inductor de j3 Ω en serie llegan al terminal a; entre a y el terminal b, en la línea inferior, una fuente de corriente controlada 0.5I_o con la flecha hacia abajo.](img/cap10/fig-10-25.png)

??? example "Código del ejemplo 10.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_9.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_9.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_9.m"
        ```

### Ejemplo: el equivalente de Thevenin de una barra y su nivel de cortocircuito

Ejemplo original, con la red de la sección 10.2 (datos supuestos).

- a) Obtener el equivalente de Thevenin de la red vista desde la barra 2 (entre la barra y tierra).
- b) Calcular la corriente de un cortocircuito franco trifásico en la barra 2 y la potencia de cortocircuito.
- c) Con el equivalente, calcular la tensión de la barra 2 si se conecta allí otra carga de $400 + j120\,\Omega$.
- d) Repetir b) con la línea 2-3 abierta, y con la línea 1-3 abierta.

El esquema muestra el equivalente que se obtiene en a), con los valores de abajo, y los dos elementos que se le conectan en b) y c).

![Esquema propio: equivalente de Thevenin de la red vista desde la barra 2. La fuente V_Th = 106.27∠−2.84° kV, con el + arriba, en serie con 5.1157 Ω y j17.8007 Ω (la impedancia de Thevenin, Z_22 de Z_bus), llega al nodo 2. Del nodo 2 bajan a tierra dos ramas: un interruptor que se cierra, la falla del inciso b), por el que baja la corriente I_cc, y la carga nueva del inciso c), 400 Ω y j120 Ω en serie.](img/cap10/esquema-thevenin-barra.png)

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

- Ejemplo 10.11 (p. 431), con $v_s = 3\cos 1000t$ V: con $\omega = 1000$ rad/s, los capacitores de 0.2 µF y 0.1 µF son $-j5$ kΩ y $-j10$ kΩ; la LCK en el nodo 1 da $6 = (5 + j4)\mathbf{V}_1 - \mathbf{V}_o$ (con impedancias en kΩ), y en el nodo de la entrada inversora, a 0 V, $\mathbf{V}_1 = -j\mathbf{V}_o$; entonces $\mathbf{V}_o = 6/(3 - j5) = 1.029\angle 59.04^\circ$ V y $v_o = 1.029\cos(1000t + 59.04^\circ)$ V.
  En ngspice, con cada amplificador como fuente de tensión controlada de ganancia $10^6$, la salida es 1.0290 V con $59.04^\circ$.

![Figura 10.31: a) el circuito en el tiempo: la fuente v_s, con el + arriba, y un resistor de 10 kΩ llegan al nodo 1, del que baja un capacitor de 0.2 µF; del nodo 1, un resistor de 10 kΩ va a la entrada inversora de un amplificador operacional, cuya entrada no inversora está a tierra, y otro de 20 kΩ sube y va a la salida v_o; entre la entrada inversora y la salida hay un capacitor de 0.1 µF. b) El mismo circuito en el dominio de la frecuencia, con la fuente de 3∠0° V, los capacitores como −j5 kΩ y −j10 kΩ, los nodos 1 (V1) y 2 (0 V) y la salida V_o, con flechas que marcan las corrientes de la LCK.](img/cap10/fig-10-31.png)

??? example "Código del ejemplo 10.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_11.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_11.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_11.m"
        ```

- Ejemplo 10.12 (p. 432): un inversor con $\mathbf{Z}_i = R_1 + 1/(j\omega C_1)$ y $\mathbf{Z}_f = R_2 \parallel 1/(j\omega C_2)$ tiene $\mathbf{G} = -j\omega C_1R_2/\bigl[(1 + j\omega R_1C_1)(1 + j\omega R_2C_2)\bigr]$; con $R_1 = R_2 = 10$ kΩ, $C_1 = 2\,\mu$F, $C_2 = 1\,\mu$F y $\omega = 200$ rad/s, $\omega R_1C_1 = 4$ y $\omega R_2C_2 = 2$, y $\mathbf{G} = -j4/(-7 + j6) = 0.434\angle 130.6^\circ$.
  La salida es menos de la mitad de la entrada y la adelanta 130.6°, no 180° como en un inversor resistivo; ngspice da 0.4339 con $130.60^\circ$.

![Figura 10.33: la fuente v_s, con el + arriba, alimenta a través de R1 y C1 en serie la entrada inversora de un amplificador operacional cuya entrada no inversora está a tierra; entre la entrada inversora y la salida, R2 y C2 en paralelo; la salida v_o se mide entre el terminal de salida (+) y la tierra (−).](img/cap10/fig-10-33.png)

??? example "Código del ejemplo 10.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_12.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_12.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_12.m"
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

### Ejemplos del libro, resueltos en una línea

- Ejemplo 10.13 (p. 433): la fuente $8\operatorname{sen}(1000t + 50^\circ)$ V es el fasor $8\angle{-40^\circ}$ V; a $f = 159.155$ Hz el capacitor de 2 µF es $-j500\,\Omega$ y el inductor de 50 mH, $j50\,\Omega$.
  Con las dos ecuaciones nodales (el nodo entre el resistor de 4 kΩ y el inductor, y el de salida, donde entra la fuente controlada $0.5\mathbf{I}_o$), $\mathbf{V}_o = 1.550\angle{-95.18^\circ}$ V, como en el libro, y la tensión del capacitor es $1.632\angle{-93.74^\circ}$ V, de modo que $\mathbf{I}_o = 1.632\angle{-93.74^\circ}/(500\angle{-90^\circ}) = 3.264\angle{-3.74^\circ}$ mA.
  ngspice da $\mathbf{V}_o = -0.13982 - j1.54371$ V e $\mathbf{I}_o = 3.2573 - j0.2131$ mA, los mismos fasores.

![Figura 10.35: a la izquierda, la fuente de 8 sen(1000t + 50°) V con el + arriba; un resistor de 4 kΩ la une con un nodo del que baja un capacitor de 2 µF por el que circula i_o hacia abajo; un inductor de 50 mH une ese nodo con el de salida, del que bajan una fuente de corriente controlada 0.5i_o, con la flecha hacia arriba, y un resistor de 2 kΩ con la tensión v_o (+ arriba).](img/cap10/fig-10-35.png)

??? example "Código del ejemplo 10.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_13.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_13.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_13.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 10.13, pp. 433–434, dice `IP(V_PRINT3) = -3.743E+01` en el listado, y en el texto $\mathbf{I}_o = 3.264\angle{-37.43^\circ}$ mA e $i_o = 3.264\cos(1000t - 37.43^\circ)$ mA; debe decir `-3.743E+00`, $\mathbf{I}_o = 3.264\angle{-3.74^\circ}$ mA e $i_o = 3.264\cos(1000t - 3.74^\circ)$ mA, porque $\mathbf{I}_o$ es la corriente del capacitor de 2 µF, que adelanta 90° a su tensión de $1.632\angle{-93.74^\circ}$ V.

El exponente impreso desplaza la coma un lugar; el módulo y la tensión $\mathbf{V}_o$ del listado son correctos.

- Ejemplo 10.14 (p. 434): el circuito está dado con impedancias, así que se simula con $\omega = 1$ rad/s; una sola ecuación nodal, la del nodo 1, sirve para validar el resultado: $(1.45 + j1.25)\mathbf{V}_1 - (0.25 + j0.25)\mathbf{V}_2 = 3$.
  Resolviendo las dos ecuaciones nodales completas (la del nodo 2 incluye la fuente de 18∠30° V con su impedancia $2 + j2\,\Omega$ en serie y la fuente controlada $0.2\mathbf{V}_x$, con $\mathbf{V}_x = \mathbf{V}_1$), $\mathbf{V}_1 = 2.708\angle{-56.73^\circ}$ V y $\mathbf{V}_2 = 6.914\angle{-80.70^\circ}$ V; ngspice da el mismo resultado (2.7085 V y 6.9142 V).

![Figura 10.38: a la izquierda, una fuente de corriente de 3∠0° A con la flecha hacia arriba y un resistor de 1 Ω en paralelo, unidos al nodo 1 (V1), del que baja un capacitor de −j1 Ω con la tensión V_x (+ arriba); entre los nodos 1 y 2 hay tres ramas: un resistor de 2 Ω en serie con un inductor de j2 Ω, una fuente de corriente controlada 0.2V_x con la flecha del nodo 1 al 2 y, arriba, un capacitor de −j2; del nodo 2 (V2) baja otro capacitor de −j1 Ω, y un inductor de j2 Ω y un resistor de 2 Ω en serie lo unen con la fuente de 18∠30° V, con el + arriba, a la derecha.](img/cap10/fig-10-38.png)

??? example "Código del ejemplo 10.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_14.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_14.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_14.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 10.14, p. 436, dice que del listado de PSpice se obtiene $\mathbf{V}_2 = 6.911\angle{-80.72^\circ}$ V; debe decir $6.914\angle{-80.70^\circ}$ V, y el listado no lo contiene, porque su `VM(3)` es la tensión del nodo interno entre R2 y L1 de la rama $2 + j2\,\Omega$ que une los nodos 1 y 2, $4.468\angle{-102.65^\circ}$ V.

En el listado, `VM(3) = 4.468E+00` y `VP(3) = -1.026E+02` son la tensión entre el resistor de 2 Ω (R2) y el inductor de 2 H (L1): $\mathbf{V}_1 - (\mathbf{V}_1 - \mathbf{V}_2)\cdot 2/(2 + j2) = 4.468\angle{-102.65^\circ}$ V.
El listado corresponde al circuito correcto: si G1 o el capacitor de $-j2\,\Omega$ llegaran a ese nodo interno en lugar del nodo 2, también cambiaría `VM(1)`.
El valor $6.911\angle{-80.72^\circ}$ V pasa la comprobación del libro con un residuo pequeño porque la ecuación del nodo 1 es poco sensible a $\mathbf{V}_2$; el texto escribe además $-56.74^\circ$ para $\mathbf{V}_1$, donde el listado y el cálculo dan $-56.73^\circ$.

*Libro: sección 10.8, ejemplos 10.13 y 10.14, figuras 10.35–10.40, pp. 433–437.*

## 10.9 Aplicaciones

Las ideas del capítulo se usan en todo lo que sigue (potencia en ca, respuesta en frecuencia, circuitos acoplados, trifásicos, filtros).
El libro elige dos aplicaciones con amplificadores operacionales.

### 10.9.1 Multiplicador de capacitancia

En un circuito integrado, un capacitor grande ocupa mucha superficie.
El **multiplicador de capacitancia** de la figura 10.41 hace que un capacitor pequeño $C$ se vea, desde su entrada, como uno mucho mayor.

![Figura 10.41: la entrada, con tensión Vi y corriente Ii, va a la entrada no inversora (nodo 1) de un primer amplificador A1 conectado como seguidor; su salida, a tensión Vi, pasa por R1 hasta la entrada inversora (nodo 2, a 0 V) de un segundo amplificador A2, cuya entrada no inversora va a tierra y cuya retroalimentación es R2; la salida Vo de A2 vuelve al nodo 1 a través del capacitor C.](img/cap10/fig-10-41.png)

El primer amplificador es un seguidor: copia $\mathbf{V}_i$ sin tomar corriente, y así aísla la entrada del resto.
El segundo es un inversor de ganancia $-R_2/R_1$.
Como no entra corriente al seguidor, toda la corriente de entrada pasa por el capacitor, que tiene $\mathbf{V}_i$ de un lado y $\mathbf{V}_o$ del otro:

$$
\mathbf{I}_i = j\omega C\,(\mathbf{V}_i - \mathbf{V}_o)
\tag{10.3}
$$

$$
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
La contrapartida es el margen de tensión: la salida del inversor es $R_2/R_1$ veces la entrada, y para no saturarlo la entrada tiene que ser tanto más pequeña cuanto mayor sea la multiplicación.
Con la misma idea se simulan inductancias (problema 10.89) y resistencias.

- Ejemplo 10.15 (p. 438), sobre el circuito de la figura 10.41: con $R_1 = 10$ kΩ, $R_2 = 1$ MΩ y $C = 1$ nF, $C_{\text{eq}} = (1 + 100) \cdot 1\,\text{nF} = 101$ nF.
  En ngspice, con amplificadores de ganancia $10^6$ y una entrada de 1 V a 1 kHz, la corriente de entrada es $j0.6345$ mA, que corresponde a 100.99 nF.

??? example "Código del ejemplo 10.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_10_15.py"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_10_15.m"
        --8<-- "docs/apuntes/src/cap10/ejemplo_10_15.m"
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

El amplificador no inversor no desfasa, así que la condición de fase exige que $\mathbf{V}_2/\mathbf{V}_o$ sea real, es decir, que se anule la parte imaginaria del denominador:

$$
\omega_o = \frac{1}{\sqrt{R_1R_2C_1C_2}}
\tag{10.12}
$$

Con la elección habitual $R_1 = R_2 = R$ y $C_1 = C_2 = C$,

$$
\omega_o = \frac{1}{RC},
\qquad
f_o = \frac{1}{2\pi RC},
\qquad
\frac{\mathbf{V}_2}{\mathbf{V}_o}\bigg|_{\omega_o} = \frac{1}{3}
\tag{10.13–10.15}
$$

A esa frecuencia la red de Wien entrega un tercio de la salida, en fase.
La condición de ganancia exige entonces que el no inversor tenga ganancia 3:

$$
\frac{\mathbf{V}_o}{\mathbf{V}_2} = 1 + \frac{R_f}{R_g} = 3
\qquad\Rightarrow\qquad
R_f = 2R_g
\tag{10.16–10.17}
$$

En la práctica se usa una ganancia ligeramente mayor que 3 para que la oscilación se inicie, con algún elemento no lineal que la limite.
El límite de alrededor de 1 MHz lo impone el propio amplificador operacional: su respuesta no es instantánea, y a frecuencias altas ese atraso agrega un desfase que impide cumplir la condición de fase.

- Ejemplo 10.16 (p. 440), el oscilador de la figura 10.42 con $R_1 = R_2 = R$ y $C_1 = C_2 = C$: para $f_o = 100$ kHz, $RC = 1/(2\pi \cdot 10^5) = 1.592\,\mu\text{s}$; con $R = 10$ kΩ, $C = 159.2$ pF (el libro redondea a 159 pF), y para la ganancia, $R_f = 20$ kΩ y $R_g = 10$ kΩ.
  En ngspice, la red de Wien con esos valores da a 100 kHz $\mathbf{V}_2/\mathbf{V}_o = 0.33333$ con parte imaginaria menor que $10^{-10}$.

    ??? example "Código del ejemplo 10.16"

        === "SPICE (Interactivo)"

            ```spice
            --8<-- "docs/apuntes/src/cap10/ejemplo_10_16.cir"
            ```

        === "Python"

            ```python title="ejemplo_10_16.py"
            --8<-- "docs/apuntes/src/cap10/ejemplo_10_16.py"
            ```

        === "Octave"

            ```matlab title="ejemplo_10_16.m"
            --8<-- "docs/apuntes/src/cap10/ejemplo_10_16.m"
            ```

- Problema de práctica 10.16: con $R = 2.5$ kΩ y $C = 1$ nF, $f_o = 1/(2\pi \cdot 2.5 \times 10^{-6}) = 63.66$ kHz.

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
