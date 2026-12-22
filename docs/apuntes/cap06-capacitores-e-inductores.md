# Capítulo 6: Capacitores e inductores

Los capítulos 1 a 5 trabajaron con elementos cuya tensión y corriente se relacionan en el mismo instante: lo que pasa en un resistor ahora no depende de lo que pasó antes.
Este capítulo agrega los dos elementos pasivos que faltan, el **capacitor** y el **inductor**, que se comportan de otra manera: relacionan la tensión con la *velocidad de cambio* de la corriente, o al revés, y por eso guardan energía y recuerdan su historia.
Con ellos las ecuaciones de un circuito dejan de ser algebraicas y pasan a ser diferenciales; el capítulo presenta para ello las relaciones de cada elemento, su energía, las combinaciones en serie y en paralelo y su comportamiento en cd.
Al final, un capacitor en el lazo de retroalimentación de un amplificador operacional permite integrar y derivar señales, y con integradores se construye una computadora analógica que resuelve ecuaciones diferenciales.

En una red de potencia los dos elementos están presentes en casi todos los componentes.
Una línea de transmisión es, a la vez, un inductor (el lazo que forman sus conductores encierra campo magnético) y un capacitor (sus conductores y la tierra están separados por aire); su modelo más usado es una inductancia en serie con capacitancias hacia tierra en los extremos.
Los transformadores, los reactores limitadores de corriente y los reactores en derivación son inductores; los bancos de compensación y los filtros de armónicos son capacitores.
En régimen senoidal, a partir del capítulo 9, cada inductor y cada capacitor se convierte en una reactancia; en la aproximación de flujo de potencia de cd, que es la que usa la mayoría de las formulaciones de optimización de topología, cada línea queda representada sólo por su reactancia serie, que es la inductancia de este capítulo multiplicada por la frecuencia angular.
Además, cuando la red cambia de topología (un interruptor abre o cierra), lo que fija las sobretensiones y las corrientes de conexión es la energía guardada en esas inductancias y capacitancias, que no puede cambiar bruscamente.

## Objetivos

Al terminar el capítulo se puede:

- escribir las relaciones entre tensión, corriente, carga y flujo de un capacitor y de un inductor, con la convención pasiva de signos, en forma derivada y en forma integral;
- calcular la potencia instantánea y la energía almacenada en cada elemento, y explicar por qué la potencia media de un elemento ideal en régimen periódico es cero;
- usar las dos reglas de continuidad (la tensión del capacitor y la corriente del inductor no saltan) y los equivalentes en cd (circuito abierto y cortocircuito);
- combinar capacitores e inductores en serie y en paralelo, incluidas las condiciones iniciales;
- repartir la tensión entre capacitores en serie a partir de la carga común;
- reconocer los modelos de un capacitor y de un inductor reales (resistencia de fuga, resistencia y capacitancia del devanado);
- analizar integradores y diferenciadores con amplificadores operacionales, y explicar por qué el integrador necesita un resistor en paralelo y el diferenciador amplifica el ruido;
- plantear el diagrama de una computadora analógica que resuelve una ecuación diferencial lineal con condiciones iniciales.

## 6.1 Introducción

El resistor convierte energía eléctrica en calor y no la devuelve.
El capacitor y el inductor ideales, en cambio, no transforman nada: toman energía del circuito, la guardan en un campo (eléctrico el capacitor, magnético el inductor) y la devuelven más tarde.
De ahí su nombre: **elementos de almacenamiento**.
Ningún teorema nuevo hace falta para analizarlos: las leyes de Kirchhoff y los métodos de los capítulos 3 y 4 siguen valiendo, sólo cambia la relación entre tensión y corriente dentro de cada elemento.

El capítulo sigue este recorrido:

```mermaid
flowchart LR
    C[Capacitor:<br/>q = Cv, i = C dv/dt] --> CS[Capacitores en<br/>serie y en paralelo]
    L[Inductor:<br/>v = L di/dt] --> LS[Inductores en<br/>serie y en paralelo]
    C --> E[Energía, continuidad,<br/>equivalentes en cd]
    L --> E
    CS --> A[Aplicaciones con AO:<br/>integrador, diferenciador,<br/>computadora analógica]
    E --> T[Capítulos 7 y 8:<br/>respuesta transitoria]
```

Hay una dualidad que conviene tener presente desde el principio: todo lo que se dice del capacitor se traduce al inductor intercambiando tensión con corriente y capacitancia con inductancia.
La tabla de la sección 6.5 la muestra completa.

*Libro: sección 6.1, p. 216.*

## 6.2 Capacitores

### Carga y capacitancia

Un capacitor son dos conductores separados por un aislante (el **dieléctrico**).
Al conectarlo a una fuente de tensión $v$, la fuente lleva carga de una placa a la otra: una queda con $+q$ y la otra con $-q$.
Cuanto mayor es la tensión, más carga se acumula, y la relación es lineal:

$$
q = C\,v
\tag{6.1}
$$

La constante $C$ es la **capacitancia**, y se mide en farads: $1\,\text{F} = 1\,\text{C/V}$.
Es una propiedad de la geometría y del material, no de la tensión ni de la carga.
Para dos placas paralelas de área $A$ separadas una distancia $d$ por un dieléctrico de permitividad $\varepsilon$ vale

$$
C = \frac{\varepsilon A}{d}
\tag{6.2}
$$

La fórmula sólo es exacta para placas planas, pero muestra las tres maneras de aumentar la capacitancia de cualquier capacitor: más área, menos separación, un dieléctrico de mayor permitividad.
La segunda tiene una contrapartida: con placas más cercanas, el campo eléctrico en el dieléctrico es mayor para la misma tensión y el aislante se perfora antes.
Por eso, a igual tamaño, un capacitor de mayor capacitancia suele tener menor tensión nominal, y en alta tensión se forman bancos con muchas unidades en serie (sección 6.3).

Los valores comerciales van de picofarads a microfarads; los electrolíticos llegan a miles de microfarads.
Un farad es una unidad muy grande: un capacitor de 1 F a 12 V guarda 12 C, la carga que una corriente de 1 A transporta en 12 s.
La fórmula (6.2) da la misma escala: dos placas de 1 m² separadas 1 mm por aire, cuya permitividad es prácticamente la del vacío, $\varepsilon_0 = 8.854 \times 10^{-12}\,\text{F/m}$, tienen $C = 8.854 \times 10^{-12} \cdot 1 / 10^{-3} = 8.854\,\text{nF}$, y para llegar a 1 F con esa separación haría falta un área de 113 km².
Un dieléctrico de permitividad relativa 4 lleva el mismo par de placas a 35.4 nF.

Los capacitores se clasifican por su dieléctrico (poliéster, cerámica, mica, electrolítico) y por ser fijos o variables.
En un circuito cumplen funciones que se deducen de las propiedades de esta sección: bloquean la cd y dejan pasar la ca, desplazan la fase, guardan energía, ponen en marcha motores y atenúan el ruido.

### Relación entre tensión y corriente

La corriente es la variación de la carga, $i = dq/dt$ (6.3).
Derivando (6.1) con $C$ constante:

$$
i = \frac{dq}{dt} = \frac{d(Cv)}{dt} = C\,\frac{dv}{dt}
\tag{6.4}
$$

con la convención pasiva de signos: $i$ entra por el terminal marcado $+$ de $v$.
El motivo del signo es que $q$ es la carga de la placa unida al terminal $+$: una corriente que entra por ese terminal aumenta $q$ y, con ella, $v$.
Si la referencia de la corriente se toma al revés, aparece un signo menos; es la fuente de error más común en este capítulo.
El paso $d(Cv)/dt = C\,dv/dt$ exige que $C$ no dependa del tiempo ni de la tensión.

La lectura física es inmediata: **por un capacitor sólo circula corriente mientras su tensión cambia**.
Una tensión constante, por grande que sea, no produce corriente; una tensión que cambia rápido produce mucha.
Un capacitor que cumple (6.4) con $C$ constante es **lineal**; el libro supone siempre capacitores lineales.
La figura 6.6 del libro lo representa con una recta que pasa por el origen en el plano de $i$ en función de $dv/dt$, cuya pendiente es $C$; en un capacitor no lineal esa gráfica no es una recta, porque la capacitancia cambia con la tensión.

La forma integral se obtiene despejando $dv = \frac{1}{C}\,i\,dt$ en (6.4) e integrando desde un pasado remoto en el que el capacitor no tenía carga, $v(-\infty) = 0$:

$$
v(t) = \frac{1}{C}\int_{-\infty}^{t} i(\tau)\,d\tau
\tag{6.5}
$$

La integral se parte en un instante $t_0$ a partir del cual se conoce la corriente:

$$
v(t) = \frac{1}{C}\int_{-\infty}^{t_0} i(\tau)\,d\tau + \frac{1}{C}\int_{t_0}^{t} i(\tau)\,d\tau
$$

El primer término es la carga acumulada hasta $t_0$ dividida por $C$, es decir, la tensión en ese instante:

$$
v(t) = \frac{1}{C}\int_{t_0}^{t} i(\tau)\,d\tau + v(t_0)
\tag{6.6}
$$

donde $v(t_0) = q(t_0)/C$ resume toda la historia anterior.
Ésa es la **memoria** del capacitor: para conocer su tensión en un instante no basta con la corriente de ese instante, hace falta la tensión inicial.
Un error típico es olvidar $v(t_0)$ al integrar.
La integral de (6.6) es la carga que entró entre $t_0$ y $t$, el área bajo la curva de la corriente: la tensión cambia en esa carga dividida por $C$.

### Potencia y energía

La potencia que recibe el capacitor es

$$
p = v\,i = C\,v\,\frac{dv}{dt}
\tag{6.7}
$$

Es positiva cuando $|v|$ crece (el capacitor se carga y toma energía) y negativa cuando $|v|$ decrece (se descarga y la devuelve).
Con la convención pasiva, el criterio se lee en los signos: si $v$ e $i$ tienen el mismo signo, el capacitor se está cargando; si tienen signos opuestos, se está descargando.

La energía es la integral de la potencia.
Como $v\,\frac{dv}{dt}\,dt = v\,dv$, la integral en el tiempo se convierte en una integral en la tensión, cuyos límites son las tensiones inicial y final; equivale a observar que $v\,\frac{dv}{dt} = \frac{d}{dt}\left(\tfrac{1}{2}v^2\right)$.
Integrando desde un instante en que el capacitor estaba descargado,

$$
w = \int_{-\infty}^{t} p\,d\tau = C\int_{v(-\infty)}^{v(t)} v\,dv = \frac{1}{2}\,C v^2 \Big|_{v(-\infty)}^{v(t)}
\tag{6.8}
$$

Entre dos instantes cualesquiera, el mismo cálculo da la energía intercambiada, $\tfrac{1}{2}C\left(v_2^2 - v_1^2\right)$, que no es $\tfrac{1}{2}C(v_2 - v_1)^2$: llevar un capacitor de 10 µF de 100 a 200 V requiere 0.15 J, el triple de los 0.05 J que requiere llevarlo de 0 a 100 V.
Con $v(-\infty) = 0$:

$$
w = \frac{1}{2}\,C\,v^2
\tag{6.9}
$$

o bien, usando (6.1),

$$
w = \frac{q^2}{2C}
\tag{6.10}
$$

La energía depende sólo de la tensión en ese instante, no del camino por el que se llegó a ella: el capacitor ideal no tiene pérdidas en el proceso.

!!! warning "Errata del libro"
    (6.9), p. 219, dice $w = \frac{1}{2} = Cv^2$; debe decir $w = \frac{1}{2}\,Cv^2$, porque el signo igual del medio no corresponde, como muestra el último término de (6.8).

### Cuatro propiedades

1. **En cd es un circuito abierto.**
   Si la tensión no cambia, (6.4) da corriente nula.
   El libro lo resume en un recuadro: «Un capacitor es un circuito abierto para la cd» (p. 219).
   Se debe tener en cuenta que eso vale *después* de que la tensión dejó de cambiar; mientras se carga, la corriente existe.
2. **Su tensión no puede saltar.**
   Un salto finito de $v$ en un tiempo nulo exigiría $dv/dt$ infinita y, por (6.4), corriente infinita; dicho con la energía, exigiría entregar $\tfrac{1}{2}C\,\Delta(v^2)$ en un instante.
   La corriente, en cambio, sí puede saltar.
   Un cambio rápido es posible, pero tiene un costo en corriente: para que la tensión de un capacitor de 1 µF cambie 1 V en 1 µs hace falta 1 A, y para que lo haga en 1 ns, 1000 A.
   La figura 6.7 del libro contrasta las dos formas de onda: una tensión con vértices es admisible, porque en un vértice sólo salta la pendiente, y una con escalones no lo es.
   Esta regla es la que, en los capítulos 7 y 8, da las condiciones iniciales después de una maniobra.
3. **No hay pérdidas en el capacitor ideal.**
   Toda la energía que toma la devuelve.
4. **El capacitor real tiene pérdidas pequeñas.**
   El dieléctrico no es un aislante perfecto: el modelo de la figura 6.8 agrega una **resistencia de fuga** en paralelo, que puede llegar a unos 100 MΩ y casi siempre se desprecia.
   Por ella el capacitor desconectado se descarga solo, lentamente.

![Modelo de un capacitor real: una capacitancia ideal con una resistencia de fuga conectada en paralelo entre los mismos dos terminales.](img/cap06/fig-6-08.png)

En los capacitores de potencia el fabricante agrega a propósito resistores de descarga internos, mucho menores que la fuga natural, para que una unidad desconectada no quede cargada a tensión peligrosa durante horas.

### Ejemplo 6.1 del libro: carga y energía de un capacitor

Un capacitor de 3 pF tiene 20 V entre sus placas; se piden la carga almacenada y la energía (p. 220).

*Planteo.*
Los dos datos, $C$ y $v$, determinan el estado del capacitor en ese instante: no interviene el tiempo ni hace falta conocer cómo se llegó a esa tensión.
La carga resulta de (6.1) y la energía, de (6.9).

*Ecuaciones.*

$$
q = C\,v,
\qquad
w = \tfrac{1}{2}\,C\,v^2
$$

*Solución.*

$$
q = 3 \times 10^{-12} \cdot 20 = 60 \times 10^{-12}\,\text{C} = 60\,\text{pC}
$$

$$
w = \tfrac{1}{2} \cdot 3 \times 10^{-12} \cdot 20^2 = 600 \times 10^{-12}\,\text{J} = 600\,\text{pJ}
$$

Las unidades acompañan al cálculo: farads por volts son coulombs, y farads por volts al cuadrado, joules.
La carga es de $+60\,\text{pC}$ en una placa y $-60\,\text{pC}$ en la otra; equivale a unos $3.7 \times 10^8$ electrones trasladados de una placa a la otra.

*Verificación.*
La forma (6.10), que no usa la tensión, da $w = q^2/(2C) = (60 \times 10^{-12})^2 / (2 \cdot 3 \times 10^{-12}) = 600\,\text{pJ}$.
También $w = \tfrac{1}{2}\,q\,v = \tfrac{1}{2} \cdot 60\,\text{pC} \cdot 20\,\text{V} = 600\,\text{pJ}$, el área del triángulo bajo la recta $v = q/C$ entre 0 y 60 pC: cada porción de carga $dq$ se traslada contra la tensión que hay en ese momento, que crece de 0 a 20 V, y por eso la energía es la mitad de $q\,v$ y no $q\,v$.
Con el doble de tensión, 40 V, la carga se duplica (120 pC) y la energía se cuadruplica (2400 pJ).

??? example "Código del ejemplo 6.1"

    === "Python"

        ```python title="ejemplo_6_1.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_1.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_1.m"
        ```

!!! warning "Errata del libro"
    La solución del ejemplo 6.1, p. 220, dice $a = 3 \times 10^{-12} \times 20 = 60$ pC; debe decir $q = \ldots$, porque es la carga de (6.1), no una variable nueva.

#### Problema de práctica 6.1: tensión y energía a partir de la carga

Un capacitor de 3 µF tiene una carga de 0.12 mC en una de sus placas; se piden su tensión y la energía almacenada (p. 220).
Respuesta del libro: 40 V y 2.4 mJ.

*Planteo.*
Es el ejemplo 6.1 recorrido en sentido inverso: el dato es la carga y la incógnita, la tensión.
La tensión resulta de (6.1) despejada, y la energía, de (6.10), que usa la carga y la capacitancia sin pasar por la tensión.

*Ecuaciones.*

$$
v = \frac{q}{C},
\qquad
w = \frac{q^2}{2C}
$$

*Solución.*

$$
v = \frac{0.12 \times 10^{-3}}{3 \times 10^{-6}} = 40\,\text{V},
\qquad
w = \frac{(0.12 \times 10^{-3})^2}{2 \cdot 3 \times 10^{-6}} = 2.4 \times 10^{-3}\,\text{J} = 2.4\,\text{mJ}
$$

*Verificación.*
Con la tensión ya calculada, (6.9) da $w = \tfrac{1}{2} \cdot 3 \times 10^{-6} \cdot 40^2 = 2.4\,\text{mJ}$, y la forma $\tfrac{1}{2}\,q\,v = \tfrac{1}{2} \cdot 0.12 \times 10^{-3} \cdot 40 = 2.4\,\text{mJ}$ da lo mismo.
La otra placa tiene $-0.12\,\text{mC}$: la carga neta del capacitor es nula.

??? example "Código del problema de práctica 6.1"

    === "Python"

        ```python title="problema_de_practica_6_1.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_1.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_1.m"
        ```

### Ejemplo 6.2 del libro: corriente con tensión senoidal

La tensión de un capacitor de 5 µF es $v(t) = 10\cos 6000t$ V; se pide su corriente (p. 220).

![Esquema del ejemplo 6.2: una fuente senoidal v = 10 cos 6000t V, con el + arriba, conectada a un capacitor de 5 µF; la tensión v del capacitor tiene el + arriba y la corriente i baja por el capacitor, entrando por su +.](img/cap06/esquema-capacitor-5uf-coseno.png)

*Planteo.*
El dato es la tensión y se busca la corriente: corresponde la forma derivada (6.4), con la convención pasiva de signos.
La tensión es un coseno de amplitud $V_m = 10\,\text{V}$ y frecuencia angular $\omega = 6000\,\text{rad/s}$, es decir, 954.9 Hz, con un período de 1.047 ms.

*Ecuaciones.*
La derivada de $\cos\omega t$ es $-\omega\,\text{sen}\,\omega t$ (regla de la cadena: la derivada del coseno por la derivada de su argumento):

$$
i = C\,\frac{dv}{dt} = C\,\frac{d}{dt}\left(V_m\cos\omega t\right) = -\omega C V_m\,\text{sen}\,\omega t
$$

*Solución.*
La amplitud es $\omega C V_m = 6000 \cdot 5 \times 10^{-6} \cdot 10 = 0.3\,\text{A}$:

$$
i(t) = -0.3\,\text{sen}\,6000t\ \text{A} = 0.3\cos(6000t + 90^\circ)\ \text{A}
$$

La segunda forma muestra el desfase: la corriente adelanta a la tensión un cuarto de período, 0.262 ms.
Cuando la tensión está en su pico, su pendiente es nula y no circula corriente; cuando pasa por cero, cambia con la mayor rapidez y la corriente es máxima.
La amplitud es proporcional a la frecuencia: la misma tensión a 12 000 rad/s produciría 0.6 A.

*Verificación.*
Se recorre el camino inverso con la forma integral (6.6), desde $t_0 = 0$ y con $v(0) = 10\,\text{V}$:

$$
v(t) = 10 + \frac{1}{5 \times 10^{-6}}\int_0^t \left(-0.3\,\text{sen}\,6000\tau\right)d\tau
= 10 + \frac{0.3}{6000 \cdot 5 \times 10^{-6}}\left(\cos 6000t - 1\right) = 10\cos 6000t\ \text{V}
$$

porque $0.3/(6000 \cdot 5 \times 10^{-6}) = 10$.
En números, en $t = 0.1\,\text{ms}$ el argumento vale 0.6 rad: $v = 8.253\,\text{V}$ e $i = -0.1694\,\text{A}$; la carga que salió del capacitor hasta ese instante es $8.733\,\mu\text{C}$, que dividida por 5 µF da los 1.747 V que bajó la tensión desde 10 V.
El signo negativo de la corriente en ese tramo es coherente: la tensión es positiva y decrece, de modo que el capacitor se descarga.
La potencia es $p = v\,i = -1.5\,\text{sen}\,12\,000t$ W, de valor medio nulo, y la energía oscila entre 0 y $\tfrac{1}{2} \cdot 5 \times 10^{-6} \cdot 10^2 = 250\,\mu\text{J}$.

??? example "Código del ejemplo 6.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_2.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_2.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_2.m"
        ```

#### Problema de práctica 6.2: corriente con tensión senoidal

Un capacitor de 10 µF está conectado a una fuente $v(t) = 50\,\text{sen}\,2000t$ V; se pide su corriente (p. 220).
Respuesta del libro: $i(t) = \cos 2000t$ A.

![Esquema del problema de práctica 6.2: una fuente senoidal v = 50 sen 2000t V, con el + arriba, conectada a un capacitor de 10 µF; la tensión v del capacitor tiene el + arriba y la corriente i baja por el capacitor, entrando por su +.](img/cap06/esquema-capacitor-10uf-seno.png)

*Planteo.*
Como en el ejemplo 6.2, el dato es la tensión y corresponde la forma derivada (6.4), con la convención pasiva: la corriente entra al capacitor por el terminal $+$.
La tensión es un seno de amplitud $V_m = 50\,\text{V}$ y frecuencia angular $\omega = 2000\,\text{rad/s}$, es decir, 318.3 Hz.

*Ecuaciones.*
La derivada de $\text{sen}\,\omega t$ es $\omega\cos\omega t$:

$$
i = C\,\frac{dv}{dt} = \omega C V_m\cos\omega t
$$

*Solución.*
La amplitud es $\omega C V_m = 2000 \cdot 10 \times 10^{-6} \cdot 50 = 1\,\text{A}$:

$$
i(t) = \cos 2000t\ \text{A}
$$

La corriente adelanta 90° a la tensión: es máxima en $t = 0$, cuando la tensión pasa por cero creciendo.

*Verificación.*
Se recorre el camino inverso con la forma integral (6.6), desde $t_0 = 0$ y con $v(0) = 0$:

$$
v(t) = \frac{1}{10 \times 10^{-6}}\int_0^t \cos 2000\tau\,d\tau = \frac{\text{sen}\,2000t}{2000 \cdot 10 \times 10^{-6}} = 50\,\text{sen}\,2000t\ \text{V}
$$

En números, en $t = 0.5\,\text{ms}$ el argumento vale 1 rad: $v = 50\,\text{sen}\,1 = 42.07\,\text{V}$ e $i = \cos 1 = 0.5403\,\text{A}$.
La simulación en ngspice del capacitor conectado a la fuente (código de este problema) da una corriente de pico de 1 A.

??? example "Código del problema de práctica 6.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_2.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_2.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_2.m"
        ```

### Ejemplo 6.3 del libro: tensión a partir de la corriente

Por un capacitor de 2 µF, inicialmente descargado, circula $i(t) = 6e^{-3000t}$ mA; se pide su tensión (pp. 220–221).

![Esquema del ejemplo 6.3: una fuente de corriente i = 6e^(−3000t) mA, con la flecha hacia arriba, inyecta la corriente en el terminal superior de un capacitor de 2 µF, descargado en t = 0, cuya tensión v tiene el + arriba.](img/cap06/esquema-capacitor-2uf-exponencial.png)

*Planteo.*
Ahora el dato es la corriente, así que corresponde la forma integral (6.6), con $t_0 = 0$ y $v(0) = 0$.
La corriente va en miliamperes: conviene pasarla a amperes antes de dividir por la capacitancia en farads.

*Ecuaciones.*

$$
v(t) = \frac{1}{C}\int_0^t i(\tau)\,d\tau + v(0)
= \frac{1}{2 \times 10^{-6}}\int_0^t 6 \times 10^{-3}\,e^{-3000\tau}\,d\tau
$$

La integral de la exponencial es $\int_0^t e^{-3000\tau}\,d\tau = \frac{1}{3000}\left(1 - e^{-3000t}\right)$.

*Solución.*
El factor $6 \times 10^{-3}/3000 = 2 \times 10^{-6}\,\text{C}$ es la carga total que entrega la corriente; dividido por $2 \times 10^{-6}\,\text{F}$ da 1 V:

$$
v(t) = \left(1 - e^{-3000t}\right)\ \text{V}
$$

La tensión comienza en cero, como exige el dato inicial, y crece sin saltos hacia 1 V: vale 0.632 V en $t = 1/3000\,\text{s} = 0.333\,\text{ms}$ y 0.950 V en 1 ms.
La corriente, en cambio, salta de 0 a 6 mA en $t = 0$; el capacitor lo admite.

*Verificación.*
Derivando el resultado se recupera el dato: $C\,dv/dt = 2 \times 10^{-6} \cdot 3000\,e^{-3000t} = 6 \times 10^{-3}\,e^{-3000t}$ A.
Por la energía: la que entra por los terminales es $\int_0^\infty v\,i\,dt = 6 \times 10^{-3}\left(\frac{1}{3000} - \frac{1}{6000}\right) = 1\,\mu\text{J}$, igual a la almacenada al final, $\tfrac{1}{2} \cdot 2 \times 10^{-6} \cdot 1^2 = 1\,\mu\text{J}$.

??? example "Código del ejemplo 6.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_3.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_3.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_3.m"
        ```

#### Problema de práctica 6.3: tensión a partir de una corriente senoidal

Por un capacitor de 100 µF circula $i(t) = 50\,\text{sen}\,120\pi t$ mA, con $v(0) = 0$; se pide su tensión en $t = 1$ ms y en $t = 5$ ms (p. 221).
Respuesta del libro: 93.14 mV y 1.736 V.

![Esquema del problema de práctica 6.3: una fuente de corriente i = 50 sen 120πt mA, con la flecha hacia arriba, inyecta la corriente en el terminal superior de un capacitor de 100 µF, con v(0) = 0, cuya tensión v tiene el + arriba.](img/cap06/esquema-capacitor-100uf.png)

*Planteo.*
El dato es la corriente: corresponde la forma integral (6.6), con $t_0 = 0$ y $v(0) = 0$, como en el ejemplo 6.3.
La frecuencia angular es $\omega = 120\pi = 377.0\,\text{rad/s}$, es decir, 60 Hz, con un período de 16.67 ms; los dos instantes caen en la primera mitad del ciclo, mientras la corriente es positiva y el capacitor se carga.

*Ecuaciones.*

$$
v(t) = \frac{1}{C}\int_0^t I_m\,\text{sen}\,\omega\tau\,d\tau = \frac{I_m}{\omega C}\left(1 - \cos\omega t\right)
$$

*Solución.*
El factor es $I_m/(\omega C) = 0.05/(120\pi \cdot 100 \times 10^{-6}) = 1.3263\,\text{V}$:

$$
v(1\,\text{ms}) = 1.3263\,\bigl(1 - \cos 0.37699\bigr) = 1.3263 \cdot 0.070224 = 0.09314\,\text{V} = 93.14\,\text{mV}
$$

$$
v(5\,\text{ms}) = 1.3263\,\bigl(1 - \cos 1.88496\bigr) = 1.3263 \cdot 1.30902 = 1.736\,\text{V}
$$

La tensión no oscila alrededor de cero: va de 0 a $2 \cdot 1.3263 = 2.653\,\text{V}$ y vuelve, porque el capacitor comienza descargado y la corriente comienza positiva.

*Verificación.*
Derivando el resultado se recupera el dato: $C\,dv/dt = 100 \times 10^{-6} \cdot 1.3263 \cdot 377.0\,\text{sen}\,\omega t = 0.05\,\text{sen}\,\omega t$ A.
La simulación en ngspice de la fuente de corriente sobre el capacitor descargado da 93.137 mV en 1 ms y 1.7361 V en 5 ms.

??? example "Código del problema de práctica 6.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_3.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_3.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_3.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_3.m"
        ```

### Ejemplo 6.4 del libro: tensión triangular, corriente rectangular

La tensión de la figura 6.9 se aplica a un capacitor de 200 µF; se pide la forma de onda de la corriente (p. 221).

![Figura 6.9 del ejemplo 6.4: tensión v(t) en función de t, triangular: sube en línea recta de 0 a 50 V entre t = 0 y 1, baja a −50 V en t = 3 cruzando el cero en t = 2, y vuelve a 0 en t = 4.](img/cap06/fig-6-09.png)

*Planteo.*
La tensión está formada por tramos rectos.
En cada uno, $dv/dt$ es la pendiente de la recta, una constante, y la corriente $i = C\,dv/dt$ también lo es.
Basta entonces con escribir la ecuación de cada tramo, a partir de los dos puntos que lo limitan, y derivarla.

*Ecuaciones.*
Los vértices son $(0, 0)$, $(1\,\text{s}, 50\,\text{V})$, $(3\,\text{s}, -50\,\text{V})$ y $(4\,\text{s}, 0)$, de modo que las pendientes son $50$, $-100/2 = -50$ y $50\,\text{V/s}$:

$$
v(t) =
\begin{cases}
50t\ \text{V} & 0 < t < 1\,\text{s} \\
100 - 50t\ \text{V} & 1 < t < 3\,\text{s} \\
-200 + 50t\ \text{V} & 3 < t < 4\,\text{s} \\
0 & \text{en otro caso}
\end{cases}
$$

*Solución.*
Con $C\,dv/dt = 200 \times 10^{-6} \cdot (\pm 50) = \pm 10\,\text{mA}$:

$$
i(t) =
\begin{cases}
10\ \text{mA} & 0 < t < 1\,\text{s} \\
-10\ \text{mA} & 1 < t < 3\,\text{s} \\
10\ \text{mA} & 3 < t < 4\,\text{s} \\
0 & \text{en otro caso}
\end{cases}
$$

Es la onda rectangular de la figura 6.10: la corriente sigue la pendiente de la tensión, no su valor, y salta en 1, 3 y 4 s, donde la pendiente cambia.
En $t = 2\,\text{s}$ la tensión es nula y la corriente vale $-10\,\text{mA}$.

![Figura 6.10 del ejemplo 6.4: corriente i en mA en función de t, rectangular: 10 mA entre 0 y 1, −10 mA entre 1 y 3, 10 mA entre 3 y 4, y cero después.](img/cap06/fig-6-10.png)

*Verificación.*
Se reconstruye la tensión a partir de la carga, el área bajo la corriente.
En el primer segundo entran $10\,\text{mA} \cdot 1\,\text{s} = 10\,\text{mC}$, que sobre 200 µF dan 50 V; en los dos segundos siguientes se retiran 20 mC y la tensión baja 100 V, hasta $-50\,\text{V}$; en el último entran 10 mC y la tensión vuelve a cero.
La carga neta entre 0 y 4 s es nula, como corresponde a una tensión que empieza y termina en cero.
La energía almacenada alcanza su máximo, $\tfrac{1}{2} \cdot 200 \times 10^{-6} \cdot 50^2 = 0.25\,\text{J}$, en $t = 1\,\text{s}$ y en $t = 3\,\text{s}$; en $t = 1\,\text{s}$ la potencia salta de $50\,\text{V} \cdot 10\,\text{mA} = 0.5\,\text{W}$ a $-0.5\,\text{W}$, el instante en que el capacitor pasa de cargarse a descargarse.

??? example "Código del ejemplo 6.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_4.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_4.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_4.m"
        ```

#### Problema de práctica 6.4: tensión con una corriente en rampa

Por un capacitor de 1 mF, inicialmente descargado, circula la corriente de la figura 6.11; se pide su tensión en $t = 2$ ms y en $t = 5$ ms (p. 221).
Respuesta del libro: 100 mV y 400 mV.

![Figura 6.11 del problema de práctica 6.4: corriente i en mA en función de t en ms: sube en línea recta de 0 a 100 mA entre 0 y 2 ms y se mantiene en 100 mA hasta 6 ms.](img/cap06/fig-6-11.png)

*Planteo.*
La tensión de un capacitor descargado es la carga acumulada dividida por la capacitancia, y la carga es el área bajo la curva de la corriente, (6.6) con $v(0) = 0$.
La corriente tiene dos tramos: una rampa de pendiente $100\,\text{mA}/2\,\text{ms} = 50\,\text{A/s}$ y luego un valor constante.

*Ecuaciones.*

$$
v(t) =
\begin{cases}
\dfrac{1}{C}\displaystyle\int_0^t 50\tau\,d\tau = \dfrac{25t^2}{C} & 0 < t < 2\,\text{ms} \\[2ex]
v(2\,\text{ms}) + \dfrac{0.1\,(t - 0.002)}{C} & t > 2\,\text{ms}
\end{cases}
$$

*Solución.*

$$
v(2\,\text{ms}) = \frac{25 \cdot (0.002)^2}{10^{-3}} = 0.1\,\text{V} = 100\,\text{mV},
\qquad
v(5\,\text{ms}) = 0.1 + \frac{0.1 \cdot 0.003}{10^{-3}} = 0.4\,\text{V} = 400\,\text{mV}
$$

La tensión crece como una parábola mientras la corriente es una rampa, y en línea recta, a 100 V/s, cuando la corriente es constante.

*Verificación.*
Por las áreas: el triángulo de 0 a 2 ms vale $\tfrac{1}{2} \cdot 0.1 \cdot 0.002 = 100\,\mu\text{C}$ y el rectángulo de 2 a 5 ms, $0.1 \cdot 0.003 = 300\,\mu\text{C}$; los 400 µC divididos por 1 mF dan 0.4 V.
La energía almacenada en 5 ms es $\tfrac{1}{2} \cdot 10^{-3} \cdot 0.4^2 = 80\,\mu\text{J}$.
La simulación en ngspice, con la corriente de la figura como fuente, da 100 mV y 400 mV.

??? example "Código del problema de práctica 6.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_4.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_4.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_4.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_4.m"
        ```

### Ejemplo 6.5 del libro: energía de dos capacitores en cd

Se piden las energías almacenadas en los capacitores de 2 mF y 4 mF de la figura 6.12a) cuando el circuito, alimentado por una fuente de 6 mA, está en régimen de cd (p. 222).

![Figura 6.12 del ejemplo 6.5: a) a la izquierda, una fuente de corriente de 6 mA que inyecta hacia arriba y un resistor de 3 kΩ, los dos entre el nodo izquierdo y el conductor inferior; un resistor de 2 kΩ, con un capacitor de 2 mF en paralelo, lleva al nodo derecho, del que bajan una rama de 5 kΩ en serie con un capacitor de 4 mF y un resistor de 4 kΩ; b) el mismo circuito en cd, con los capacitores abiertos: v1 en los terminales del capacitor de 2 mF (el + a la izquierda) y v2 en los del capacitor de 4 mF, debajo del resistor de 5 kΩ (el + arriba), con la corriente i que sale del resistor de 2 kΩ hacia el de 4 kΩ.](img/cap06/fig-6-12.png)

*Planteo.*
En cd las tensiones no cambian y por los capacitores no circula corriente: se los reemplaza por circuitos abiertos (figura 6.12b).
Queda un circuito resistivo en el que la rama de 5 kΩ termina en un circuito abierto y no lleva corriente.
Los resistores de 2 kΩ y 4 kΩ quedan en serie, y ese camino, en paralelo con el resistor de 3 kΩ.
Las incógnitas son $v_1$, la tensión del resistor de 2 kΩ (que está en paralelo con el capacitor de 2 mF), y $v_2$, la del capacitor de 4 mF.

*Ecuaciones.*
El divisor de corriente da la corriente $i$ del camino de 2 kΩ y 4 kΩ:

$$
i = \frac{3}{3 + (2 + 4)} \cdot 6\,\text{mA}
$$

Como el resistor de 5 kΩ no tiene caída de tensión, la tensión del capacitor de 4 mF es la del resistor de 4 kΩ:

$$
v_1 = 2\,\text{k}\Omega \cdot i,
\qquad
v_2 = 4\,\text{k}\Omega \cdot i
$$

*Solución.*

$$
i = 2\,\text{mA},
\qquad
v_1 = 4\,\text{V},
\qquad
v_2 = 8\,\text{V}
$$

$$
w_1 = \tfrac{1}{2}(2 \times 10^{-3})(4^2) = 16\,\text{mJ},
\qquad
w_2 = \tfrac{1}{2}(4 \times 10^{-3})(8^2) = 128\,\text{mJ}
$$

El capacitor de 4 mF tiene el doble de capacitancia y el doble de tensión, y por eso ocho veces la energía.

*Verificación.*
Por análisis nodal del circuito de la figura 6.12b), con $v_a$ en el nodo izquierdo y $v_b$ en el derecho (conductancias en mS, corrientes en mA):

$$
\begin{bmatrix} \tfrac{1}{3} + \tfrac{1}{2} & -\tfrac{1}{2} \\ -\tfrac{1}{2} & \tfrac{1}{2} + \tfrac{1}{4} \end{bmatrix}
\begin{bmatrix} v_a \\ v_b \end{bmatrix}
=
\begin{bmatrix} 6 \\ 0 \end{bmatrix}
\;\Rightarrow\;
v_a = 12\,\text{V},\quad v_b = 8\,\text{V}
$$

de donde $v_1 = v_a - v_b = 4\,\text{V}$ y $v_2 = v_b = 8\,\text{V}$.
Por el balance de potencia: la fuente entrega $12\,\text{V} \cdot 6\,\text{mA} = 72\,\text{mW}$, y los resistores disipan $3\,\text{k}\Omega \cdot (4\,\text{mA})^2 = 48\,\text{mW}$, $2\,\text{k}\Omega \cdot (2\,\text{mA})^2 = 8\,\text{mW}$ y $4\,\text{k}\Omega \cdot (2\,\text{mA})^2 = 16\,\text{mW}$, que suman 72 mW; el resistor de 5 kΩ y los capacitores no toman potencia en cd.
Las energías de los capacitores no entran en ese balance: se acumularon durante el transitorio de carga, que el régimen de cd no describe.

??? example "Código del ejemplo 6.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_5.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_5.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_5.m"
        ```

#### Problema de práctica 6.5: energía de dos capacitores en cd

Se pide, en régimen de cd, la energía almacenada en cada capacitor del circuito de la figura 6.13 (p. 222).
Respuesta del libro: 405 µJ y 90 µJ.

![Figura 6.13 del problema de práctica 6.5: una fuente de 10 V, con el + arriba, alimenta por un resistor de 1 kΩ un nodo del que baja un capacitor de 10 µF al conductor inferior; de ese nodo sale hacia la derecha un resistor de 3 kΩ con un capacitor de 20 µF en paralelo, que llega a otro nodo del que baja un resistor de 6 kΩ.](img/cap06/fig-6-13.png)

*Planteo.*
En cd por los capacitores no circula corriente y se los reemplaza por circuitos abiertos, como en el ejemplo 6.5.
Queda un único lazo con la fuente y los resistores de 1, 3 y 6 kΩ en serie.
El capacitor de 10 µF tiene la tensión del nodo $a$, al que se conecta, y el de 20 µF, la del resistor de 3 kΩ, con el que está en paralelo.

*Ecuaciones.*

$$
i = \frac{10}{1 + 3 + 6}\ \text{mA},
\qquad
v_{10} = (3 + 6)\,\text{k}\Omega \cdot i,
\qquad
v_{20} = 3\,\text{k}\Omega \cdot i
$$

*Solución.*

$$
i = 1\,\text{mA},
\qquad
v_{10} = 9\,\text{V},
\qquad
v_{20} = 3\,\text{V}
$$

$$
w_{10} = \tfrac{1}{2}(10 \times 10^{-6})(9^2) = 405\,\mu\text{J},
\qquad
w_{20} = \tfrac{1}{2}(20 \times 10^{-6})(3^2) = 90\,\mu\text{J}
$$

*Verificación.*
Por análisis nodal, con $v_a$ en el nodo del capacitor de 10 µF y $v_b$ en el del resistor de 6 kΩ (en kΩ y mA): en $b$, $(v_b - v_a)/3 + v_b/6 = 0$ da $v_b = \tfrac{2}{3}\,v_a$; en $a$, $(v_a - 10)/1 + (v_a - v_b)/3 = 0$ da $\tfrac{10}{9}\,v_a = 10$, es decir, $v_a = 9\,\text{V}$ y $v_b = 6\,\text{V}$.
De ahí $v_{10} = 9\,\text{V}$ y $v_{20} = v_a - v_b = 3\,\text{V}$.
La fuente entrega $10\,\text{V} \cdot 1\,\text{mA} = 10\,\text{mW}$, que es lo que disipan los resistores: 1, 3 y 6 mW.
El análisis `.op` en ngspice del circuito original da las mismas tensiones.

??? example "Código del problema de práctica 6.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_5.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_5.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_5.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_5.m"
        ```

### Ejemplo propio 6.1: una unidad de un banco de capacitores a 50 Hz

Una unidad de capacitor de 5 µF de un banco de compensación está conectada entre fase y neutro de una red de 13.2 kV, 50 Hz.
La tensión de fase eficaz es $13.2/\sqrt{3} = 7.621\,\text{kV}$ y su valor de pico, $V_m = 7.621\sqrt{2} = 10.778\,\text{kV}$, de modo que $v(t) = V_m\cos\omega t$ con $\omega = 2\pi \cdot 50 = 314.16\,\text{rad/s}$.
Calcular la carga máxima, la corriente, la energía almacenada y la potencia instantánea.

![Esquema de la unidad del banco: a la izquierda, la red de 13.2 kV y 50 Hz como fuente senoidal v = Vm cos ωt, con el + arriba, entre el nodo neutro (abajo) y el nodo fase (arriba); a la derecha, el capacitor C = 5 µF entre fase y neutro, con su tensión v (el + arriba); la corriente i sale de la fase y entra al capacitor por su +.](img/cap06/esquema-unidad-banco.png)

*Carga.*
De (6.1), la carga oscila entre $\pm C V_m = \pm 5 \times 10^{-6} \cdot 10\,778 = \pm 53.9\,\text{mC}$.

*Corriente.*
De (6.4),

$$
i(t) = C\,\frac{dv}{dt} = -\omega C V_m\,\text{sen}\,\omega t,
\qquad
I_m = 314.16 \cdot 5 \times 10^{-6} \cdot 10\,778 = 16.93\,\text{A}
$$

(11.97 A eficaces).
La corriente es máxima cuando la tensión pasa por cero y nula cuando la tensión está en su pico: está desplazada un cuarto de período, 5 ms.

*Energía.*
De (6.9),

$$
w(t) = \tfrac{1}{2} C V_m^2 \cos^2\omega t,
\qquad
W_{\max} = \tfrac{1}{2} \cdot 5 \times 10^{-6} \cdot 10\,778^2 = 290.4\,\text{J}
$$

La energía va de 0 a 290.4 J y vuelve a 0 dos veces por ciclo, cien veces por segundo; su valor medio es 145.2 J.

*Potencia.*
El producto $v\,i$ da

$$
p(t) = -\tfrac{1}{2}\,\omega C V_m^2\,\text{sen}\,2\omega t,
\qquad
p_{\max} = \omega\,W_{\max} = 91.23\,\text{kW}
$$

La potencia oscila al doble de la frecuencia de la red y su valor medio en un ciclo es exactamente cero: la unidad toma 290 J en un cuarto de ciclo y los devuelve en el siguiente.

*Verificación.*
La derivada numérica de $v(t)$ en un ciclo, multiplicada por $C$, reproduce $I_m = 16.93\,\text{A}$ (código de este ejemplo), y la integral de $p$ en un ciclo es nula porque $\text{sen}\,2\omega t$ completa en él dos períodos.
La simulación en ngspice de la unidad conectada a la fuente da los mismos picos: 16.93 A, 290.4 J y 91.23 kW.
El número $\omega C V_{\text{ef}}^2 = 91.2 \times 10^3$ coincide con $p_{\max}$; es el que se usa para especificar una unidad así, 91 kvar: la **potencia reactiva** que se estudia en el capítulo 11, y este ejemplo muestra su origen.
La energía se intercambia entre la red y el capacitor sin consumirse; lo que sí ocupa es capacidad de las líneas, que tienen que transportar esos 12 A de ida y vuelta.

Una consecuencia práctica: si la unidad se desconecta cuando la corriente pasa por cero (que es cuando los interruptores cortan), la tensión está en su pico y el capacitor queda cargado a 10.8 kV con 290 J.
Por eso las unidades llevan los resistores de descarga mencionados junto a la figura 6.8, que ocupan en el modelo el lugar de la resistencia de fuga.

??? example "Código del ejemplo propio 6.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/propio_6_1.cir"
        ```

    === "Python"

        ```python title="propio_6_1.py"
        --8<-- "src/course/apuntes/cap06/propio_6_1.py"
        ```

    === "Octave"

        ```matlab title="propio_6_1.m"
        --8<-- "src/course/apuntes/cap06/propio_6_1.m"
        ```

*Libro: sección 6.2, ecuaciones (6.1)–(6.10), figuras 6.1–6.13, ejemplos 6.1–6.5, pp. 216–222.*

## 6.3 Capacitores en serie y en paralelo

### En paralelo: se suman

Capacitores en paralelo comparten la tensión $v$.
La LCK en el nodo superior suma sus corrientes, y cada una es $C_k\,dv/dt$:

$$
i = i_1 + i_2 + \cdots + i_N
\tag{6.11}
$$

$$
i = \left(\sum_{k=1}^{N} C_k\right)\frac{dv}{dt} = C_{\text{eq}}\,\frac{dv}{dt}
\tag{6.12}
$$

$$
C_{\text{eq}} = C_1 + C_2 + \cdots + C_N
\tag{6.13}
$$

Es lo esperable físicamente: conectar capacitores en paralelo equivale a agrandar el área de las placas.
El paso de (6.11) a (6.12) usa que la derivada $dv/dt$ es la misma para todos, porque comparten la tensión, y por eso se extrae como factor común.
El equivalente reproduce la relación entre $v$ e $i$ en los terminales, que es lo único que el resto del circuito percibe.

La carga total es la suma de las cargas, $q = \sum C_k v = C_{\text{eq}}\,v$, y cada capacitor guarda una parte proporcional a su capacitancia:

$$
q_k = C_k\,v = \frac{C_k}{C_{\text{eq}}}\,q
$$

Del mismo modo se reparte la corriente, $i_k = (C_k/C_{\text{eq}})\,i$: el capacitor mayor toma la mayor parte.

### En serie: se suman las inversas

Capacitores en serie llevan la misma corriente y, por lo tanto, desde que se conectaron, reciben **la misma carga**.
La LTK suma sus tensiones,

$$
v = v_1 + v_2 + \cdots + v_N
\tag{6.14}
$$

y cada una es $v_k(t) = \frac{1}{C_k}\int_{t_0}^{t} i\,d\tau + v_k(t_0)$, de modo que

$$
v(t) = \left(\sum_{k=1}^{N}\frac{1}{C_k}\right)\int_{t_0}^{t} i\,d\tau + \sum_{k=1}^{N} v_k(t_0)
\tag{6.15}
$$

$$
\frac{1}{C_{\text{eq}}} = \frac{1}{C_1} + \frac{1}{C_2} + \cdots + \frac{1}{C_N}
\tag{6.16}
$$

Las tensiones iniciales se suman y dan la del equivalente.
Para dos capacitores,

$$
C_{\text{eq}} = \frac{C_1 C_2}{C_1 + C_2}
\tag{6.17}
$$

La serie siempre da menos que el menor de los capacitores, como si se alejaran las placas.

!!! tip "Regla mnemotécnica"
    Los capacitores se combinan como las **conductancias**: en paralelo se suman, en serie se combinan como resistores en paralelo.
    El motivo es que en ambos casos la corriente es proporcional a la constante del elemento ($i = Gv$, $i = C\,dv/dt$).

### Cómo se reparte la tensión en serie

Si los capacitores en serie estaban inicialmente descargados, todos tienen la misma carga $q = C_{\text{eq}}\,v$ y la tensión de cada uno es

$$
v_k = \frac{q}{C_k} = \frac{C_{\text{eq}}}{C_k}\,v
$$

La tensión se reparte en proporción **inversa** a la capacitancia: el capacitor menor recibe la mayor tensión.
Es lo contrario de lo que ocurre en el divisor resistivo, donde el resistor más grande toma más tensión, y es un error frecuente aplicar la fórmula del divisor resistivo con las capacitancias en el lugar de las resistencias.

El mismo resultado se obtiene de (6.15) sin mencionar la carga: con tensiones iniciales nulas, $v_k(t) = \frac{1}{C_k}\int_{t_0}^{t} i\,d\tau$ y $v(t) = \frac{1}{C_{\text{eq}}}\int_{t_0}^{t} i\,d\tau$ contienen la misma integral, y su cociente es $C_{\text{eq}}/C_k$ en todo instante, cualquiera sea la forma de la corriente.
Para dos capacitores, con $C_{\text{eq}}$ de (6.17), en cada fórmula aparece la capacitancia del *otro* capacitor:

$$
v_1 = \frac{C_2}{C_1 + C_2}\,v,
\qquad
v_2 = \frac{C_1}{C_1 + C_2}\,v
$$

Tiene la forma del divisor de corriente de dos resistores, no la del divisor de tensión.
Con 1 µF y 3 µF en serie sobre 12 V, el de 1 µF recibe $12 \cdot 3/4 = 9\,\text{V}$ y el de 3 µF, $12 \cdot 1/4 = 3\,\text{V}$; la carga de ambos es la misma, 9 µC.

Dos salvedades:

- si alguno tenía carga inicial, a la tensión anterior se suma su tensión inicial;
- en cd sostenida, la corriente de fuga de la figura 6.8 termina por determinar el reparto: después de mucho tiempo la tensión se reparte según las resistencias de fuga, no según las capacitancias.
  Por eso los capacitores en serie de alta tensión llevan resistores de ecualización en paralelo.

### Ejemplo 6.6 del libro: capacitancia equivalente

Se pide la capacitancia vista entre los terminales $a$ y $b$ de la red de cinco capacitores de la figura 6.16 (p. 224).

![Figura 6.16 del ejemplo 6.6: entre los terminales a (arriba) y b (abajo), un capacitor de 60 µF en serie lleva a un nodo del que bajan un capacitor de 20 µF y uno de 6 µF; del nodo del de 6 µF sale hacia la izquierda un capacitor de 5 µF en serie con otro de 20 µF que cierra contra el conductor inferior; la flecha Ceq indica la capacitancia vista desde a y b.](img/cap06/fig-6-16.png)

*Planteo.*
La red se reduce desde el extremo más alejado de los terminales, como una red de resistores, pero con las reglas de las conductancias.
Antes de combinar dos capacitores se comprueba cómo están conectados: están en serie si al nodo que los une no se conecta ninguna otra rama, y en paralelo si comparten sus dos nodos.
Los capacitores de 5 µF y 20 µF de la rama lateral están en serie; esa rama queda entre el nodo interno y el conductor inferior, igual que los capacitores de 6 µF y 20 µF; el conjunto queda en serie con el de 60 µF del terminal $a$.

*Ecuaciones.*
Serie de dos, con (6.17); paralelo, con (6.13):

$$
C_s = \frac{20 \cdot 5}{20 + 5},
\qquad
C_p = C_s + 6 + 20,
\qquad
C_{\text{eq}} = \frac{C_p \cdot 60}{C_p + 60}
$$

*Solución.*

$$
C_s = 4\,\mu\text{F},
\qquad
C_p = 30\,\mu\text{F},
\qquad
C_{\text{eq}} = \frac{30 \cdot 60}{90} = 20\,\mu\text{F}
$$

Cada resultado parcial cumple la regla de control: la serie da menos que el menor (4 < 5 y 20 < 30) y el paralelo, más que el mayor.

*Verificación.*
Se aplican 60 V entre $a$ y $b$ (dato supuesto) y se reparte la carga con la red completa, sin usar el equivalente más que para la carga total.
La red toma $q = 20\,\mu\text{F} \cdot 60\,\text{V} = 1200\,\mu\text{C}$, que es la carga del capacitor de 60 µF: su tensión es $1200/60 = 20\,\text{V}$ y el bloque en paralelo recibe los 40 V restantes.
Con 40 V, el capacitor de 6 µF guarda 240 µC, el de 20 µF, 800 µC, y la rama serie de 4 µF, 160 µC, que suman los 1200 µC.
Dentro de la rama serie, los 160 µC dan $160/20 = 8\,\text{V}$ y $160/5 = 32\,\text{V}$, que suman 40 V.
La energía confirma el resultado: capacitor por capacitor, $12 + 4.8 + 16 + 0.64 + 2.56 = 36\,\text{mJ}$ (el de 60 µF, el de 6 µF, el de 20 µF en paralelo, el de 20 µF en serie y el de 5 µF), igual a la del equivalente, $\tfrac{1}{2} \cdot 20 \times 10^{-6} \cdot 60^2 = 36\,\text{mJ}$.

??? example "Código del ejemplo 6.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_6.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_6.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_6.m"
        ```

#### Problema de práctica 6.6: capacitancia equivalente

Se pide la capacitancia equivalente vista desde los terminales del circuito de la figura 6.17 (p. 225).
Respuesta del libro: 40 µF.

![Figura 6.17 del problema de práctica 6.6: desde el terminal superior, un capacitor de 50 µF en paralelo con uno de 70 µF lleva a un nodo del que baja un capacitor de 20 µF al conductor inferior; de ese nodo sale hacia la derecha un capacitor de 60 µF en serie con uno de 120 µF que cierra contra el conductor inferior; la flecha Ceq indica la capacitancia vista desde los terminales.](img/cap06/fig-6-17.png)

*Planteo.*
La red se reduce desde el extremo opuesto a los terminales, con las reglas de la sección: en paralelo las capacitancias se suman y en serie se suman sus inversas.
Los capacitores de 60 µF y 120 µF están en serie, porque al nodo que los une no llega ninguna otra rama.
Esa rama comparte sus dos nodos con el capacitor de 20 µF y queda en paralelo con él.
Los de 50 µF y 70 µF, entre el terminal y el nodo interno, están en paralelo, y el conjunto queda en serie con el resto.

*Ecuaciones.*

$$
C_s = \frac{60 \cdot 120}{60 + 120},
\qquad
C_{p2} = 20 + C_s,
\qquad
C_{p1} = 50 + 70,
\qquad
C_{\text{eq}} = \frac{C_{p1}\,C_{p2}}{C_{p1} + C_{p2}}
$$

*Solución.*

$$
C_s = 40\,\mu\text{F},
\qquad
C_{p2} = 60\,\mu\text{F},
\qquad
C_{p1} = 120\,\mu\text{F},
\qquad
C_{\text{eq}} = \frac{120 \cdot 60}{180} = 40\,\mu\text{F}
$$

*Verificación.*
Se aplican 60 V entre los terminales (dato supuesto) y se reparte la carga en la red completa.
La red toma $40\,\mu\text{F} \cdot 60\,\text{V} = 2400\,\mu\text{C}$, que es la carga del bloque de entrada de 120 µF: su tensión es 20 V, y el resto de la red recibe 40 V.
Con 40 V, el capacitor de 20 µF guarda 800 µC y la rama serie de 40 µF, 1600 µC, que suman los 2400 µC; dentro de la rama, los 1600 µC dan $26.67\,\text{V}$ en el de 60 µF y $13.33\,\text{V}$ en el de 120 µF, que suman 40 V.
La energía de los cinco capacitores, $10 + 14 + 16 + 21.33 + 10.67 = 72\,\text{mJ}$ (50, 70, 20, 60 y 120 µF), es la del equivalente, $\tfrac{1}{2} \cdot 40 \times 10^{-6} \cdot 60^2 = 72\,\text{mJ}$.
La simulación en ngspice, con una rampa de 1 V/s entre los terminales, da una corriente de 40 µA, es decir, 40 µF.

??? example "Código del problema de práctica 6.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_6.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_6.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_6.m"
        ```

### Ejemplo 6.7 del libro: tensiones en una red serie-paralelo

Una fuente de 30 V alimenta, en serie, un capacitor de 20 mF, uno de 30 mF y el paralelo de 40 mF con 20 mF; se piden las tres tensiones, con todos los capacitores inicialmente descargados (p. 225).

![Ejemplo 6.7: fuente de 30 V en serie con capacitores de 20 mF (tensión v1) y 30 mF (tensión v2), y luego dos capacitores en paralelo de 40 mF y 20 mF con tensión v3.](img/cap06/fig-6-18.png)

*Planteo.*
El paralelo vale $40 + 20 = 60\,\text{mF}$ y queda en serie con los otros dos, así que los tres bloques (20, 30 y 60 mF) llevan la misma carga.

*Solución.*

$$
\frac{1}{C_{\text{eq}}} = \frac{1}{20} + \frac{1}{30} + \frac{1}{60} = \frac{6}{60}\ \text{mF}^{-1}
\;\Rightarrow\;
C_{\text{eq}} = 10\,\text{mF},
\qquad
q = 10 \times 10^{-3} \cdot 30 = 0.3\,\text{C}
$$

$$
v_1 = \frac{0.3}{20\,\text{mF}} = 15\,\text{V},
\qquad
v_2 = \frac{0.3}{30\,\text{mF}} = 10\,\text{V},
\qquad
v_3 = \frac{0.3}{60\,\text{mF}} = 5\,\text{V}
$$

Las tensiones suman 30 V, como exige la LTK.
Dentro del paralelo, la carga se reparte en proporción a la capacitancia: 0.2 C en el de 40 mF y 0.1 C en el de 20 mF.

*Verificación por energía.*
La energía que entregó la fuente y quedó almacenada debe ser la del equivalente, $\tfrac{1}{2}\,C_{\text{eq}}\,v^2 = \tfrac{1}{2} \cdot 0.01 \cdot 30^2 = 4.5\,\text{J}$.
Sumando capacitor por capacitor:

$$
\tfrac{1}{2}(0.02)(15^2) + \tfrac{1}{2}(0.03)(10^2) + \tfrac{1}{2}(0.04)(5^2) + \tfrac{1}{2}(0.02)(5^2)
= 2.25 + 1.5 + 0.5 + 0.25 = 4.5\,\text{J}
$$

*Verificación por nodos.*
Llamando $v_a$ a la tensión del nodo entre los capacitores de 20 y 30 mF, y $v_b$ a la del nodo superior del paralelo, la carga neta de cada nodo aislado es nula (estaban inicialmente descargados).
Escribiendo $q = C\,\Delta v$ en cada capacitor que toca el nodo, se obtiene un sistema con la misma forma que el análisis nodal, con capacitancias en el lugar de las conductancias:

$$
\begin{bmatrix} 50 & -30 \\ -30 & 90 \end{bmatrix}
\begin{bmatrix} v_a \\ v_b \end{bmatrix}
=
\begin{bmatrix} 20 \cdot 30 \\ 0 \end{bmatrix}
\;\Rightarrow\;
v_a = 15\,\text{V},\quad v_b = 5\,\text{V}
$$

(capacitancias en mF).
De ahí $v_1 = 30 - v_a = 15\,\text{V}$, $v_2 = v_a - v_b = 10\,\text{V}$ y $v_3 = v_b = 5\,\text{V}$.

??? example "Código del ejemplo 6.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_7.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_7.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_7.m"
        ```

#### Problema de práctica 6.7: tensiones en una red serie-paralelo

Una fuente de 60 V alimenta los cuatro capacitores de la figura 6.20, descargados al conectarla; se piden sus tensiones (p. 225).
Respuesta del libro: $v_1 = 30$ V, $v_2 = 30$ V, $v_3 = 10$ V y $v_4 = 20$ V.

![Figura 6.20 del problema de práctica 6.7: una fuente de 60 V, con el + arriba, alimenta un capacitor de 40 µF en serie, con tensión v1, que llega a un nodo; de ese nodo baja un capacitor de 20 µF con tensión v2 y sale un capacitor de 60 µF con tensión v3 hacia otro nodo, del que baja un capacitor de 30 µF con tensión v4; todas las tensiones tienen el + a la izquierda o arriba.](img/cap06/fig-6-20.png)

*Planteo.*
Los capacitores de 60 µF y 30 µF están en serie y llevan la misma carga; su rama queda en paralelo con el de 20 µF, y el conjunto, en serie con el de 40 µF.
Como todos parten descargados, los elementos en serie toman la misma carga, como en el ejemplo 6.7.
La carga del capacitor de 40 µF es la de toda la red.

*Ecuaciones.*

$$
C_s = \frac{60 \cdot 30}{90},
\qquad
C_p = 20 + C_s,
\qquad
C_{\text{eq}} = \frac{40\,C_p}{40 + C_p},
\qquad
q = C_{\text{eq}} \cdot 60\,\text{V}
$$

$$
v_1 = \frac{q}{40\,\mu\text{F}},
\qquad
v_2 = 60 - v_1,
\qquad
v_3 = \frac{C_s\,v_2}{60\,\mu\text{F}},
\qquad
v_4 = \frac{C_s\,v_2}{30\,\mu\text{F}}
$$

*Solución.*
$C_s = 20\,\mu\text{F}$, $C_p = 40\,\mu\text{F}$, $C_{\text{eq}} = 20\,\mu\text{F}$ y $q = 1200\,\mu\text{C}$:

$$
v_1 = 30\,\text{V},
\qquad
v_2 = 30\,\text{V},
\qquad
v_3 = \frac{600\,\mu\text{C}}{60\,\mu\text{F}} = 10\,\text{V},
\qquad
v_4 = \frac{600\,\mu\text{C}}{30\,\mu\text{F}} = 20\,\text{V}
$$

La rama de 60 µF y 30 µF guarda $20\,\mu\text{F} \cdot 30\,\text{V} = 600\,\mu\text{C}$, y en serie el capacitor menor toma la tensión mayor.

*Verificación.*
El nodo entre los capacitores de 40, 20 y 60 µF estaba aislado y sin carga, y lo sigue estando: $-1200 + 600 + 600 = 0\,\mu\text{C}$ (la placa del de 40 µF y las del de 20 µF y el de 60 µF).
Las tensiones cumplen la LTK: $v_1 + v_2 = 60\,\text{V}$ y $v_3 + v_4 = v_2$.
Por energía: $18 + 9 + 3 + 6 = 36\,\text{mJ}$ (40, 20, 60 y 30 µF), igual a $\tfrac{1}{2} \cdot 20 \times 10^{-6} \cdot 60^2 = 36\,\text{mJ}$.
La simulación en ngspice, con la fuente subiendo de 0 a 60 V en 1 ms, da las cuatro tensiones.

??? example "Código del problema de práctica 6.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_7.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_7.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_7.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_7.m"
        ```

### Ejemplo propio 6.3: desbalance en un banco de capacitores de 33 kV

Cada fase de un banco de compensación conectado en estrella a una red de 33 kV tiene dos grupos en serie, A y B, y cada grupo, cuatro unidades de 5 µF en paralelo.
Cada unidad tiene su fusible: si una falla, su fusible la desconecta del grupo.
Calcular la tensión sobre cada grupo y la capacitancia de la fase en servicio normal, con una unidad fuera en el grupo A y con dos.

![Esquema de una fase del banco: del nodo fase, a la izquierda, al nodo neutro, a la derecha, el grupo A y el grupo B en serie; cada grupo tiene cuatro ramas en paralelo, y cada rama es un fusible en serie con una unidad de 5 µF; vA es la tensión del grupo A y vB la del grupo B, las dos con el + del lado de la fase.](img/cap06/esquema-banco-desbalance.png)

*Servicio normal.*
Cada grupo vale $4 \cdot 5 = 20\,\mu\text{F}$ y la fase, $20 \cdot 20 / 40 = 10\,\mu\text{F}$.
La tensión de fase es $33/\sqrt{3} = 19.05\,\text{kV}$ eficaces y, como los grupos son iguales, cada uno recibe la mitad: 9.53 kV.
El reparto vale en cada instante, y por lo tanto también para los valores eficaces, porque la misma corriente carga a los dos grupos desde cero.

*Una unidad fuera de servicio en el grupo A.*
El grupo A pasa a $3 \cdot 5 = 15\,\mu\text{F}$, mientras B sigue con 20 µF.
Con el reparto inverso a la capacitancia:

$$
v_A = 19.05 \cdot \frac{20}{15 + 20} = 10.89\,\text{kV},
\qquad
v_B = 19.05 \cdot \frac{15}{35} = 8.17\,\text{kV}
$$

Las tres unidades que quedan en A trabajan a $10.89/9.53 = 1.143$ veces su tensión normal, un 14.3 % de sobretensión permanente.
La fase baja a $15 \cdot 20 / 35 = 8.57\,\mu\text{F}$ ($-14.3\,\%$), y su corriente baja en la misma proporción.

*Dos unidades fuera en el grupo A.*
Con A en 10 µF, $v_A = 19.05 \cdot 20/30 = 12.70\,\text{kV}$, un 33 % por encima de lo normal, y la fase queda en 6.67 µF.

*Verificación.*
En los tres casos la carga de A coincide con la de B (con valores eficaces, $15\,\mu\text{F} \cdot 10.89\,\text{kV} = 20\,\mu\text{F} \cdot 8.17\,\text{kV} = 0.163\,\text{C}$) y $v_A + v_B$ es la tensión de fase.
El análisis de ca a 50 Hz en ngspice de las tres variantes de la fase da las mismas tensiones y capacitancias (código de este ejemplo).

*Interpretación.*
La falla de una unidad no se advierte desde el exterior (el banco sigue funcionando con algo menos de capacitancia), pero sobrecarga a sus vecinas, que pueden fallar a su vez en cascada.
Por eso los bancos grandes tienen **protección de desbalance**: compara la corriente o la tensión de dos mitades del banco que deberían ser iguales y da alarma con la primera unidad perdida, o dispara el banco antes de que la sobretensión en las sanas supere lo que admiten (del orden del 10 % en régimen permanente, un valor típico de las normas de capacitores de potencia, no un dato del libro).
En este banco pequeño la primera unidad perdida ya supera ese límite y obliga a sacarlo de servicio; por eso los bancos reales ponen muchas más unidades en paralelo por grupo.
Con 12 unidades por grupo, perder una deja a las otras 11 a $2 \cdot 12/23 = 1.043$ veces su tensión normal, un 4.3 %, y el banco puede seguir en servicio con una alarma.
Toda la protección se basa en el reparto inverso a la capacitancia de esta sección.

??? example "Código del ejemplo propio 6.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/propio_6_3.cir"
        ```

    === "Python"

        ```python title="propio_6_3.py"
        --8<-- "src/course/apuntes/cap06/propio_6_3.py"
        ```

    === "Octave"

        ```matlab title="propio_6_3.m"
        --8<-- "src/course/apuntes/cap06/propio_6_3.m"
        ```

*Libro: sección 6.3, ecuaciones (6.11)–(6.17), figuras 6.14–6.20, ejemplos 6.6 y 6.7, pp. 222–225.*

## 6.4 Inductores

### Qué es y de qué depende la inductancia

Un inductor es un conductor arrollado en bobina.
La corriente que lo recorre crea un campo magnético, y el flujo de ese campo que abraza a las espiras (el **flujo concatenado**, $\lambda$) es proporcional a la corriente: $\lambda = L\,i$, el dual de $q = Cv$.
Cuando la corriente cambia, el flujo cambia y, por la ley de Faraday, aparece en los terminales una tensión $v = d\lambda/dt$.
Con la convención pasiva de signos:

$$
v = L\,\frac{di}{dt}
\tag{6.18}
$$

$L$ es la **inductancia**, medida en henrys: $1\,\text{H} = 1\,\text{V·s/A}$.
Para un solenoide de $N$ espiras, largo $\ell$ y sección $A$, con núcleo de permeabilidad $\mu$,

$$
L = \frac{N^2 \mu A}{\ell}
\tag{6.19}
$$

En ella, la inductancia aumenta con más espiras, con un núcleo de mayor permeabilidad, con más sección o con una bobina más corta.
La dependencia con $N^2$ es la más fuerte: duplicar las espiras cuadruplica la inductancia.
El cuadrado tiene una explicación: el campo que produce la corriente es proporcional a $N$, y ese campo atraviesa las $N$ espiras, de modo que el flujo concatenado lleva el factor $N$ dos veces.
Un solenoide con núcleo de aire ($\mu_0 = 4\pi \times 10^{-7}\,\text{H/m}$) de 100 espiras, 1 cm² de sección y 5 cm de largo tiene $L = 100^2 \cdot 4\pi \times 10^{-7} \cdot 10^{-4}/0.05 = 25.1\,\mu\text{H}$; con 200 espiras, 100.5 µH.
Como (6.2), la fórmula vale para una geometría particular; las de otras formas se encuentran en los manuales.
Un núcleo de hierro multiplica $\mu$ por cientos o miles, pero sólo mientras no se sature; con corrientes grandes $\mu$ cae y la inductancia deja de ser constante.
El libro supone inductores **lineales**, con $L$ independiente de la corriente.
La saturación existe en la red y tiene consecuencias conocidas: la corriente de conexión de los transformadores y la saturación de los transformadores de corriente durante una falla con componente de cd.

Todo conductor tiene algo de inductancia, no sólo las bobinas: una línea aérea tiene del orden de 1 mH por kilómetro (valor típico de las líneas de transmisión, no un dato del libro).
Los valores van de microhenrys en circuitos de comunicaciones a decenas de henrys en equipos de potencia.
Como sinónimos de inductor se usan **bobina** y **reactor**; el libro (p. 226) escribe «reactancia», pero en este material ese nombre queda para $\omega L$, la oposición del inductor a la corriente senoidal, que aparece en el capítulo 9.

### Forma integral, memoria y energía

De (6.18) se despeja $di = \frac{1}{L}\,v\,dt$, y la integración desde un pasado remoto da

$$
i(t) = \frac{1}{L}\int_{-\infty}^{t} v(\tau)\,d\tau
\tag{6.20}
$$

Como en el capacitor, la integral se parte en un instante $t_0$ y lo anterior queda resumido en un solo número:

$$
i(t) = \frac{1}{L}\int_{t_0}^{t} v(\tau)\,d\tau + i(t_0)
\tag{6.21}
$$

La corriente inicial $i(t_0)$ cumple el papel de la tensión inicial del capacitor: resume la historia.
Se toma $i(-\infty) = 0$: todo inductor estuvo alguna vez desconectado, sin corriente.
La integral de (6.21) es el área bajo la curva de la tensión, en volt-segundos, que es el cambio del flujo concatenado: $\int v\,dt = \Delta\lambda = L\,\Delta i$.
Aplicar 12 V durante 0.5 s a un inductor de 2 H aumenta su corriente en $12 \cdot 0.5/2 = 3\,\text{A}$, cualquiera sea la corriente que ya tenía.
Olvidar $i(t_0)$ al integrar es el mismo error típico que olvidar $v(t_0)$ en el capacitor.

La potencia y la energía se obtienen del mismo modo que en el capacitor.
La potencia que recibe el inductor es

$$
p = v\,i = L\,i\,\frac{di}{dt}
\tag{6.22}
$$

positiva mientras $|i|$ crece y negativa mientras decrece.
Como $i\,\frac{di}{dt}\,dt = i\,di$, la integral de la potencia en el tiempo pasa a ser una integral en la corriente:

$$
w = \int_{-\infty}^{t} p\,d\tau = L\int_{i(-\infty)}^{i(t)} i\,di = \tfrac{1}{2}L\,i^2(t) - \tfrac{1}{2}L\,i^2(-\infty)
\tag{6.23}
$$

y con $i(-\infty) = 0$:

$$
w = \tfrac{1}{2}\,L\,i^2
\tag{6.24}
$$

La energía se guarda en el campo magnético y depende sólo de la corriente de ese instante.
Entre dos estados, la energía intercambiada es $\tfrac{1}{2}L\left(i_2^2 - i_1^2\right)$: llevar un inductor de 2 H de 1 A a 3 A requiere $\tfrac{1}{2} \cdot 2 \cdot (9 - 1) = 8\,\text{J}$.

### Cuatro propiedades, duales de las del capacitor

1. **En cd es un cortocircuito.**
   Con corriente constante, (6.18) da tensión nula, sea cual sea el valor de la corriente.
2. **Su corriente no puede saltar.**
   Un salto de corriente exigiría tensión infinita.
   Con la energía: un salto de $i$ cambiaría $\tfrac{1}{2}Li^2$ en un tiempo nulo, lo que requiere una potencia infinita.
   Un cambio rápido tiene su costo en tensión: variar 1 A en 1 ms la corriente de un inductor de 1 H requiere 1000 V.
   La tensión, en cambio, puede cambiar bruscamente.
   En palabras del libro, el inductor presenta «oposición al cambio en la corriente que fluye por él» (p. 228).
3. **No hay pérdidas en el inductor ideal.**
   Toma energía mientras $|i|$ crece y la devuelve mientras decrece.
4. **El inductor real tiene resistencia y capacitancia.**
   El alambre tiene una **resistencia de devanado** $R_w$ en serie, y las espiras vecinas forman una pequeña **capacitancia de devanado** $C_w$ en paralelo con el conjunto (figura 6.26).
   $R_w$ hace que el inductor real también disipe; $C_w$ sólo importa a frecuencias altas.

![Modelo de un inductor real: la inductancia L en serie con la resistencia de devanado Rw, y una capacitancia Cw, dibujada con línea de trazos, en paralelo con el conjunto.](img/cap06/fig-6-26.png)

| | Capacitor | Inductor |
|:--|:--|:--|
| Variable que no salta | tensión $v$ | corriente $i$ |
| En cd | circuito abierto | cortocircuito |
| Energía | $\tfrac{1}{2}Cv^2$ | $\tfrac{1}{2}Li^2$ |
| Modelo real | $R$ de fuga en paralelo | $R_w$ en serie, $C_w$ en paralelo |

!!! warning "Un error típico en cd"
    Que el inductor se comporte como un cortocircuito en cd no quiere decir que su corriente sea cero, sino que su *tensión* lo es; la corriente es la que fije el resto del circuito.
    Del mismo modo, el capacitor abierto en cd puede tener una tensión grande.

### Ejemplo 6.8 del libro: tensión y energía de un inductor

Por un inductor de 0.1 H circula $i(t) = 10te^{-5t}$ A; se piden su tensión y la energía almacenada (pp. 228–229).

![Esquema del ejemplo 6.8: una fuente de corriente i = 10te^(−5t) A, con la flecha hacia arriba, hace circular la corriente por un inductor de 0.1 H de arriba hacia abajo; la tensión v del inductor tiene el + arriba.](img/cap06/esquema-inductor-0-1h.png)

*Planteo.*
El dato es la corriente: la tensión resulta de la forma derivada (6.18) y la energía, de (6.24).
La corriente es el producto de $10t$ por $e^{-5t}$, así que se deriva con la regla del producto.
Es el dual del ejemplo 6.2, con los papeles de la tensión y la corriente intercambiados.

*Ecuaciones.*

$$
\frac{di}{dt} = 10e^{-5t} + 10t\,(-5)\,e^{-5t} = 10e^{-5t}(1 - 5t)\ \text{A/s}
$$

*Solución.*

$$
v = L\,\frac{di}{dt} = 0.1 \cdot 10e^{-5t}(1 - 5t) = e^{-5t}(1 - 5t)\ \text{V}
$$

$$
w = \tfrac{1}{2}Li^2 = \tfrac{1}{2}(0.1)\left(10te^{-5t}\right)^2 = 5t^2e^{-10t}\ \text{J}
$$

La tensión vale 1 V en $t = 0$, se anula en $t = 0.2\,\text{s}$ y después es negativa, con un mínimo de $-0.135\,\text{V}$ en $t = 0.4\,\text{s}$.
El cambio de signo ocurre en el instante en que la corriente pasa por su máximo, $i(0.2) = 0.736\,\text{A}$, porque allí $di/dt = 0$; la energía también es máxima en ese instante, 27.07 mJ.
Desde entonces la tensión y la corriente tienen signos opuestos, la potencia es negativa y el inductor devuelve energía al circuito.

*Verificación.*
Por la energía: la integral de la potencia $p = v\,i$ entre 0 y 0.2 s, calculada numéricamente, da 27.067 mJ, que es $w(0.2)$; entre 0.2 y 0.4 s da $-12.415\,\text{mJ}$, y la suma, 14.652 mJ, coincide con $w(0.4) = 5 \cdot 0.4^2\,e^{-4}$.
Por el área de la tensión: $\int_0^{0.2} v\,dt = 73.58\,\text{mV·s}$, igual a $L\,i(0.2) = 0.1 \cdot 0.7358$; el área negativa desde 0.2 s en adelante vale lo mismo, porque la corriente vuelve a cero.

??? example "Código del ejemplo 6.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_8.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_8.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_8.m"
        ```

#### Problema de práctica 6.8: tensión y energía de un inductor

Por un inductor de 1 mH circula $i(t) = 20\cos 100t$ mA; se piden su tensión y la energía almacenada (p. 229).
Respuesta del libro: $v = -2\,\text{sen}\,100t$ mV y $w = 0.2\cos^2 100t$ µJ.

![Esquema del problema de práctica 6.8: una fuente de corriente i = 20 cos 100t mA, con la flecha hacia arriba, hace circular la corriente por un inductor de 1 mH de arriba hacia abajo; la tensión v del inductor tiene el + arriba.](img/cap06/esquema-inductor-1mh.png)

*Planteo.*
Es el dual del problema de práctica 6.2: el dato es la corriente del inductor, y la tensión resulta de la forma derivada (6.18); la energía, de (6.24).

*Ecuaciones.*

$$
v = L\,\frac{di}{dt} = -\omega L I_m\,\text{sen}\,\omega t,
\qquad
w = \tfrac{1}{2}\,L\,i^2 = \tfrac{1}{2}\,L I_m^2\cos^2\omega t
$$

*Solución.*
Con $\omega L I_m = 100 \cdot 10^{-3} \cdot 0.02 = 2 \times 10^{-3}\,\text{V}$ y $\tfrac{1}{2}\,L I_m^2 = \tfrac{1}{2} \cdot 10^{-3} \cdot 0.02^2 = 0.2 \times 10^{-6}\,\text{J}$:

$$
v(t) = -2\,\text{sen}\,100t\ \text{mV},
\qquad
w(t) = 0.2\cos^2 100t\ \mu\text{J}
$$

La tensión atrasa 90° respecto de la corriente; la energía oscila entre 0 y 0.2 µJ al doble de la frecuencia, $w = 0.1\,(1 + \cos 200t)\ \mu\text{J}$.

*Verificación.*
La potencia que recibe el inductor, $p = v\,i = -2\,\text{sen}\,100t \cdot 20\cos 100t = -20\,\text{sen}\,200t\ \mu\text{W}$ (mV por mA), es la derivada de la energía: $dw/dt = 0.1 \cdot (-200)\,\text{sen}\,200t = -20\,\text{sen}\,200t\ \mu\text{W}$.
La simulación en ngspice, con una fuente de corriente sobre el inductor, da una tensión mínima de $-2.000\,\text{mV}$ y una energía máxima de 0.2 µJ.

??? example "Código del problema de práctica 6.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_8.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_8.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_8.m"
        ```

### Ejemplo 6.9 del libro: corriente y energía a partir de la tensión

Un inductor de 5 H sin corriente inicial recibe $v(t) = 30t^2$ V para $t > 0$ (y cero antes); se piden la corriente y la energía almacenada a los 5 s (p. 229).

![Esquema del ejemplo 6.9: una fuente de tensión v = 30t² V, con el + arriba, conectada a un inductor de 5 H con i(0) = 0; la tensión v del inductor tiene el + arriba y la corriente i baja por el inductor, entrando por su +.](img/cap06/esquema-inductor-5h.png)

*Planteo.*
El dato es la tensión: corresponde la forma integral (6.21), con $t_0 = 0$ e $i(0) = 0$.
La energía se obtiene por dos caminos independientes, la integral de la potencia y la fórmula (6.24), que deben coincidir porque la energía inicial es nula.

*Ecuaciones.*

$$
i(t) = \frac{1}{L}\int_0^t v(\tau)\,d\tau + i(0) = \frac{1}{5}\int_0^t 30\tau^2\,d\tau + 0
$$

$$
p = v\,i,
\qquad
w(5) = \int_0^5 p\,dt
$$

*Solución.*
La integral de $30\tau^2$ es $10t^3$:

$$
i(t) = \frac{10t^3}{5} = 2t^3\ \text{A},
\qquad
i(5) = 250\,\text{A}
$$

$$
p = 30t^2 \cdot 2t^3 = 60t^5\ \text{W},
\qquad
w(5) = \int_0^5 60t^5\,dt = 10 \cdot 5^6 = 156\,250\,\text{J} = 156.25\,\text{kJ}
$$

*Verificación.*
Con (6.24), $w(5) = \tfrac{1}{2} \cdot 5 \cdot 250^2 = 156.25\,\text{kJ}$.
Por el área de la tensión: entre 0 y 5 s se acumulan $10 \cdot 5^3 = 1250\,\text{V·s}$, que divididos por 5 H dan los 250 A.
En $t = 5\,\text{s}$ la tensión es de 750 V y la potencia, $750 \cdot 250 = 187.5\,\text{kW}$, igual a $60 \cdot 5^5$ W.
La corriente y la energía crecen sin límite porque la tensión aplicada no deja de aumentar: un inductor real se saturaría o superaría su corriente admisible mucho antes.

??? example "Código del ejemplo 6.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_9.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_9.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_9.m"
        ```

!!! warning "Errata del libro"
    El enunciado del ejemplo 6.9, p. 229, dice «Suponga $i(v) > 0$»; debe decir $i(0) = 0$, porque la solución suma una corriente inicial nula.

!!! warning "Errata del libro"
    La verificación del ejemplo 6.9, p. 229, dice $(1/2)Li(0)$; debe decir $(1/2)Li^2(0)$, porque es la energía inicial, que también vale cero.

#### Problema de práctica 6.9: corriente y energía a partir de la tensión

La tensión de un inductor de 2 H es $v = 10(1 - t)$ V, con $i(0) = 2$ A; se piden la corriente y la energía almacenada en $t = 4$ s (p. 229).
Respuesta del libro: $-18$ A y 320 J.

![Esquema del problema de práctica 6.9: una fuente de tensión v = 10(1 − t) V, con el + arriba, conectada a un inductor de 2 H con i(0) = 2 A; la tensión v del inductor tiene el + arriba y la corriente i baja por el inductor, entrando por su +.](img/cap06/esquema-inductor-2h.png)

*Planteo.*
Como en el ejemplo 6.9, el dato es la tensión y corresponde la forma integral (6.21), ahora con una corriente inicial de 2 A.
La energía resulta de (6.24) con la corriente en $t = 4\,\text{s}$.

*Ecuaciones.*

$$
i(t) = i(0) + \frac{1}{L}\int_0^t v(\tau)\,d\tau = 2 + \frac{1}{2}\int_0^t 10(1 - \tau)\,d\tau = 2 + 5t - 2.5t^2\ \text{A}
$$

*Solución.*

$$
i(4) = 2 + 20 - 40 = -18\,\text{A},
\qquad
w(4) = \tfrac{1}{2} \cdot 2 \cdot (-18)^2 = 324\,\text{J}
$$

La corriente crece mientras la tensión es positiva, hasta 4.5 A en $t = 1\,\text{s}$, y después decrece, pasa por cero en $t = 2.34\,\text{s}$ y cambia de sentido.

*Verificación.*
Por el área de la tensión: $\int_0^4 10(1 - t)\,dt = 40 - 80 = -40\,\text{V·s}$, que divididos por 2 H dan un cambio de $-20\,\text{A}$ desde los 2 A iniciales.
Por la potencia: el inductor recibe $\int_0^4 v\,i\,dt = 10\int_0^4 (2 + 3t - 7.5t^2 + 2.5t^3)\,dt = 10\,(8 + 24 - 160 + 160) = 320\,\text{J}$, que sumados a los $\tfrac{1}{2} \cdot 2 \cdot 2^2 = 4\,\text{J}$ iniciales dan los 324 J.
La simulación en ngspice da $-18\,\text{A}$ y 324 J.

??? example "Código del problema de práctica 6.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_9.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_9.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_9.m"
        ```

!!! warning "Errata del libro"
    La respuesta del problema de práctica 6.9, p. 229, dice 320 J; debe decir 324 J, porque $i(4) = -18$ A y $(1/2) \cdot 2 \cdot 18^2 = 324$ J.

El valor impreso coincide con la energía que el inductor recibe entre 0 y 4 s, sin los 4 J que ya tenía en $t = 0$.

### Ejemplo 6.10 del libro: energía almacenada en cd

Un circuito con fuente de 12 V tiene un resistor de 1 Ω en serie, luego una rama de 4 Ω en serie con 1 F hacia tierra y otra de 5 Ω en serie con 2 H; se piden, en cd, la corriente de la fuente, $v_C$, $i_L$ y las dos energías (p. 230).

![Ejemplo 6.10: a) fuente de 12 V, resistor de 1 Ω con corriente i, nodo del que bajan 4 Ω en serie con un capacitor de 1 F (tensión vC) y sale un resistor de 5 Ω hacia un inductor de 2 H con corriente iL; b) el mismo circuito en cd, con el capacitor abierto y el inductor en cortocircuito.](img/cap06/fig-6-27.png)

*Planteo.*
En cd el capacitor se abre y el inductor se cambia por un tramo de conductor ideal (figura 6.27b).
La rama del capacitor no lleva corriente, de modo que por el resistor de 4 Ω no circula corriente y no cae tensión: $v_C$ es igual a la tensión del nodo central.

*Solución.*
Queda un solo lazo, la fuente con 1 Ω y 5 Ω en serie:

$$
i = i_L = \frac{12}{1 + 5} = 2\,\text{A},
\qquad
v_C = 5\,\Omega \cdot 2\,\text{A} = 10\,\text{V}
$$

$$
w_C = \tfrac{1}{2}(1)(10^2) = 50\,\text{J},
\qquad
w_L = \tfrac{1}{2}(2)(2^2) = 4\,\text{J}
$$

*Verificación.*
Balance de potencia: la fuente entrega $12 \cdot 2 = 24\,\text{W}$ y los resistores disipan $1 \cdot 2^2 + 5 \cdot 2^2 = 4 + 20 = 24\,\text{W}$; el capacitor y el inductor, en cd, no toman potencia.
Un análisis `.op` en ngspice del circuito original (sin abrir ni cortocircuitar nada a mano) da el mismo punto de operación, 10 V en el nodo y 2 A en el inductor: el simulador aplica por sí solo los equivalentes de cd.

??? example "Código del ejemplo 6.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_10.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_10.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_10.m"
        ```

#### Problema de práctica 6.10: energía almacenada en cd

Se piden, en régimen de cd, $v_C$, $i_L$ y las energías del capacitor y del inductor del circuito de la figura 6.28 (p. 230).
Respuesta del libro: 3 V, 3 A, 9 J y 1.125 J.

![Figura 6.28 del problema de práctica 6.10: una fuente de corriente de 4 A, con la flecha hacia arriba, y un resistor de 3 Ω en paralelo; del nodo superior sale un inductor de 0.25 H, con la corriente iL hacia la derecha, hasta un nodo del que bajan un resistor de 1 Ω y un capacitor de 2 F con tensión vC, el + arriba.](img/cap06/fig-6-28.png)

*Planteo.*
En cd el inductor se reemplaza por un cortocircuito y el capacitor por un circuito abierto, como en el ejemplo 6.10.
Quedan los resistores de 3 Ω y 1 Ω en paralelo con la fuente de 4 A: la corriente del inductor es la del resistor de 1 Ω, y $v_C$, su tensión.

*Ecuaciones.*
Divisor de corriente:

$$
i_L = \frac{3}{3 + 1} \cdot 4\,\text{A},
\qquad
v_C = 1\,\Omega \cdot i_L
$$

*Solución.*

$$
i_L = 3\,\text{A},
\qquad
v_C = 3\,\text{V},
\qquad
w_C = \tfrac{1}{2}(2)(3^2) = 9\,\text{J},
\qquad
w_L = \tfrac{1}{2}(0.25)(3^2) = 1.125\,\text{J}
$$

*Verificación.*
El resistor de 3 Ω lleva el resto, 1 A, y tiene 3 V, la misma tensión que el de 1 Ω, porque el inductor en cd no tiene caída.
La fuente entrega $4\,\text{A} \cdot 3\,\text{V} = 12\,\text{W}$, igual a $3 \cdot 1^2 + 1 \cdot 3^2 = 12\,\text{W}$ en los resistores.
El análisis `.op` en ngspice del circuito original da 3 V y 3 A.

??? example "Código del problema de práctica 6.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_10.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_10.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_10.m"
        ```

### Ejemplo propio 6.5: la bobina de un contactor en un sistema de 110 V cd

La bobina de un contactor de una subestación, alimentada por la batería de 110 V cd, tiene $L = 1.5\,\text{H}$ y una resistencia de devanado $R_w = 220\,\Omega$ (el modelo de la figura 6.26, sin $C_w$).

- a) Calcular la corriente y la energía en régimen de cd.
- b) Calcular la velocidad de crecimiento de la corriente en el instante de conectarla.
- c) Estimar la tensión que aparece si el contacto que la alimenta corta la corriente en 50 µs, y explicar para qué sirve un diodo en paralelo con la bobina.

![Esquema del contactor: la batería de 110 V, con el + arriba, alimenta a través de un contacto la bobina, dibujada como Rw = 220 Ω en serie con L = 1.5 H, recorrida por la corriente i de arriba hacia abajo; entre el contacto y la bobina, un diodo de rueda libre en paralelo con ella, con el cátodo hacia el + de la batería, de modo que no conduce mientras el contacto está cerrado.](img/cap06/esquema-bobina-contactor.png)

*a) Régimen de cd.*
La inductancia es un cortocircuito y sólo limita $R_w$:

$$
I_0 = \frac{110}{220} = 0.5\,\text{A},
\qquad
W_0 = \tfrac{1}{2}(1.5)(0.5^2) = 0.1875\,\text{J}
$$

*b) Al conectar.*
Inmediatamente antes la corriente es cero y no puede saltar, así que inmediatamente después también es cero; la caída en $R_w$ es nula y los 110 V quedan aplicados por completo a la inductancia:

$$
\frac{di}{dt}\Big|_{0^+} = \frac{110\,\text{V}}{1.5\,\text{H}} = 73.3\,\text{A/s}
$$

Si la corriente siguiera creciendo a ese ritmo, llegaría a 0.5 A en 6.8 ms.
En realidad crece cada vez más despacio, porque a medida que aumenta, $R_w$ toma parte de la tensión; a los 5 ms vale 0.26 A y no por los 0.37 A de la rampa.
Esa curva exponencial, con constante de tiempo $L/R_w = 6.8\,\text{ms}$, es el tema del capítulo 7.

*c) Al cortar.*
Si el contacto lleva la corriente de 0.5 A a cero en 50 µs, la tensión media sobre la inductancia durante el corte es

$$
v_L \approx L\,\frac{\Delta i}{\Delta t} = 1.5 \cdot \frac{0.5}{50 \times 10^{-6}} = 15\,\text{kV}
$$

con el signo que tiende a mantener la corriente.
Ninguna instalación de 110 V soporta esa tensión: la tensión salta entre los contactos en forma de arco (que es por donde los 0.19 J terminan de descargarse) o perfora la aislación del cableado o de los equipos electrónicos vecinos.
Cuanto más rápido es el corte, mayor es la tensión: con 1 ms serían 750 V.

Un **diodo de rueda libre** conectado en paralelo con la bobina, en inversa respecto de la batería, no conduce en servicio normal.
Al abrir el contacto, la corriente de la bobina, que no puede cambiar bruscamente, encuentra un camino por el diodo y sigue circulando por el lazo bobina-diodo, decreciendo a medida que $R_w$ disipa la energía.
La tensión queda limitada a la caída del diodo (menos de 1 V), y los 0.1875 J se convierten en calor en el devanado.

*Verificación.*
La integral numérica de $R_w\,i^2$ con la corriente exponencial del lazo con diodo ideal da 0.1875 J, la energía inicial (código de este ejemplo).
La simulación en ngspice del mismo lazo da 0.18749 J, y la de la conexión, 0.2598 A a los 5 ms y 0.5 A en régimen.
La contrapartida del diodo es que el contactor tarda más en soltar, porque la corriente decae en milisegundos en lugar de microsegundos.

??? example "Código del ejemplo propio 6.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/propio_6_5.cir"
        ```

    === "Python"

        ```python title="propio_6_5.py"
        --8<-- "src/course/apuntes/cap06/propio_6_5.py"
        ```

    === "Octave"

        ```matlab title="propio_6_5.m"
        --8<-- "src/course/apuntes/cap06/propio_6_5.m"
        ```

*Libro: sección 6.4, ecuaciones (6.18)–(6.24), figuras 6.21–6.28, ejemplos 6.8–6.10, pp. 226–230.*

## 6.5 Inductores en serie y en paralelo

### En serie: se suman

Inductores en serie llevan la misma corriente.
La LTK suma sus tensiones y cada una es $L_k\,di/dt$:

$$
v = v_1 + v_2 + \cdots + v_N
\tag{6.25}
$$

$$
v = \left(\sum_{k=1}^{N} L_k\right)\frac{di}{dt} = L_{\text{eq}}\,\frac{di}{dt}
\tag{6.26}
$$

$$
L_{\text{eq}} = L_1 + L_2 + \cdots + L_N
\tag{6.27}
$$

### En paralelo: se suman las inversas

Inductores en paralelo comparten la tensión.
La LCK suma sus corrientes, cada una con su valor inicial:

$$
i = i_1 + i_2 + \cdots + i_N
\tag{6.28}
$$

$$
i(t) = \left(\sum_{k=1}^{N}\frac{1}{L_k}\right)\int_{t_0}^{t} v\,d\tau + \sum_{k=1}^{N} i_k(t_0)
\tag{6.29}
$$

$$
\frac{1}{L_{\text{eq}}} = \frac{1}{L_1} + \frac{1}{L_2} + \cdots + \frac{1}{L_N}
\tag{6.30}
$$

Las corrientes iniciales se suman y dan la del equivalente.
Para dos inductores,

$$
L_{\text{eq}} = \frac{L_1 L_2}{L_1 + L_2}
\tag{6.31}
$$

Los inductores se combinan igual que los resistores, sin ninguna inversión.
El motivo es el mismo que explica la regla de los capacitores: en el resistor y en el inductor la *tensión* es proporcional a la constante del elemento ($v = Ri$, $v = L\,di/dt$), mientras que en el capacitor lo es la corriente.
Las conversiones delta-estrella de la sección 2.7 sirven también para redes hechas sólo de capacitores o sólo de inductores, no para redes que los mezclan.
Con inductores se usan las fórmulas de los resistores con $L$ en el lugar de $R$; con capacitores, con $1/C$ en el lugar de $R$.

### Cómo se reparte la corriente en paralelo

De (6.29), lo que *cambia* la corriente de cada inductor desde $t_0$ es $\frac{1}{L_k}\int v\,d\tau$, igual para todos salvo el factor $1/L_k$.
Los **cambios** de corriente se reparten en proporción inversa a la inductancia, como en un divisor de corriente resistivo; las corrientes totales, no, porque cada una incluye su valor inicial.
El ejemplo 6.12 lo muestra con números.

Para dos inductores sin corriente inicial, dividiendo $i_k = \frac{1}{L_k}\int v\,d\tau$ por $i = \frac{1}{L_{\text{eq}}}\int v\,d\tau$ y usando (6.31):

$$
i_1 = \frac{L_2}{L_1 + L_2}\,i,
\qquad
i_2 = \frac{L_1}{L_1 + L_2}\,i
$$

que es el divisor de corriente de dos resistores con $L$ en el lugar de $R$.
En serie, la tensión se reparte en proporción directa a la inductancia, $v_k = (L_k/L_{\text{eq}})\,v$, porque todas las tensiones llevan el mismo factor $di/dt$; esta regla no depende de las condiciones iniciales.

El reparto en paralelo tiene un equivalente directo en la red de potencia: cuando dos líneas están en paralelo entre las mismas barras, un aumento de la transferencia se reparte entre ellas en proporción inversa a sus reactancias, que en régimen senoidal son $\omega L$.
Es lo que expresan los factores de distribución del flujo de potencia de cd, y la razón de que abrir o cerrar una línea redistribuya los flujos de toda la red.

### Resumen de los tres elementos

La tabla 6.1 del libro reúne las relaciones de los tres elementos pasivos (convención pasiva de signos):

| Relación | Resistor | Capacitor | Inductor |
|:--|:--|:--|:--|
| $v$ en función de $i$ | $v = iR$ | $v = \frac{1}{C}\int_{t_0}^{t} i\,d\tau + v(t_0)$ | $v = L\,\dfrac{di}{dt}$ |
| $i$ en función de $v$ | $i = v/R$ | $i = C\,\dfrac{dv}{dt}$ | $i = \frac{1}{L}\int_{t_0}^{t} v\,d\tau + i(t_0)$ |
| Potencia o energía | $p = i^2R = v^2/R$ | $w = \tfrac{1}{2}Cv^2$ | $w = \tfrac{1}{2}Li^2$ |
| Dos en serie | $R_1 + R_2$ | $\dfrac{C_1C_2}{C_1 + C_2}$ | $L_1 + L_2$ |
| Dos en paralelo | $\dfrac{R_1R_2}{R_1 + R_2}$ | $C_1 + C_2$ | $\dfrac{L_1L_2}{L_1 + L_2}$ |
| En cd | igual | circuito abierto | cortocircuito |
| No puede saltar | (nada) | $v$ | $i$ |

### Ejemplo 6.11 del libro: inductancia equivalente

Se pide la inductancia vista desde los terminales de la red de seis inductores de la figura 6.31 (p. 232).

![Figura 6.31 del ejemplo 6.11: desde los dos terminales de la izquierda, por donde se mira Leq, un inductor de 4 H en el conductor superior y uno de 8 H en el inferior llegan a un inductor vertical de 7 H; a su derecha, un inductor de 20 H arriba, uno de 12 H vertical y uno de 10 H abajo forman una rama en serie en paralelo con el de 7 H.](img/cap06/fig-6-31.png)

*Planteo.*
Los inductores se combinan como los resistores, y la red se reduce desde el extremo opuesto a los terminales.
Los inductores de 20 H, 12 H y 10 H forman un único camino, sin derivaciones: están en serie.
Ese camino empieza y termina en los dos nodos del inductor de 7 H, de modo que queda en paralelo con él.
Los inductores de 4 H y 8 H llevan la corriente de los terminales, uno a la ida y otro a la vuelta, y quedan en serie con el conjunto.

*Ecuaciones.*
Con (6.27) para las series y (6.31) para el paralelo:

$$
L_s = 20 + 12 + 10,
\qquad
L_p = \frac{7\,L_s}{7 + L_s},
\qquad
L_{\text{eq}} = 4 + L_p + 8
$$

*Solución.*

$$
L_s = 42\,\text{H},
\qquad
L_p = \frac{7 \cdot 42}{49} = 6\,\text{H},
\qquad
L_{\text{eq}} = 18\,\text{H}
$$

El paralelo da menos que el menor de los dos (6 H frente a 7 H), como en los resistores.

*Verificación.*
Se impone en los terminales una corriente que crece a razón de 1 A/s (dato supuesto) y se recorre la red completa.
Los inductores de 4 H y 8 H tienen 4 V y 8 V.
En el paralelo, la corriente de 7 H crece a $x$ A/s y la de la rama de 42 H a $1 - x$; como comparten la tensión, $7x = 42(1 - x)$, de donde $x = 6/7$ y la tensión del paralelo es $7 \cdot 6/7 = 6\,\text{V}$.
La tensión total es $4 + 6 + 8 = 18\,\text{V}$ para 1 A/s, es decir, 18 H.
Dentro de la rama serie, los 6 V se reparten en proporción directa a la inductancia: $2.857$, $1.714$ y $1.429\,\text{V}$ en los inductores de 20, 12 y 10 H.
Por la energía: cuando la corriente de los terminales llega a 1 A desde cero, por el inductor de 7 H circulan $6/7 = 0.8571\,\text{A}$ y por la rama serie, $1/7 = 0.1429\,\text{A}$; la suma $2 + 4 + 2.571 + 0.429 = 9\,\text{J}$ (los inductores de 4 H, 8 H y 7 H, y la rama de 42 H) es igual a $\tfrac{1}{2} \cdot 18 \cdot 1^2 = 9\,\text{J}$.

??? example "Código del ejemplo 6.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_11.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_11.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_11.m"
        ```

#### Problema de práctica 6.11: inductancia de una red en escalera

Se pide la inductancia equivalente de la red en escalera de la figura 6.32 (p. 232).
Respuesta del libro: 25 mH.

![Figura 6.32 del problema de práctica 6.11: entre los dos terminales de la izquierda, por donde se mira Leq, un inductor de 50 mH; por el conductor superior siguen 20 mH hasta un nodo con 40 mH al conductor inferior, 100 mH hasta otro nodo con 30 mH al conductor inferior, y 40 mH en serie con 20 mH, que cierra la escalera.](img/cap06/fig-6-32.png)

*Planteo.*
Los inductores se combinan como los resistores, y la escalera se reduce desde el extremo opuesto a los terminales, como en el ejemplo 6.11.
Los inductores de 40 mH y 20 mH del final están en serie; el conjunto queda en paralelo con el de 30 mH, y así sucesivamente hacia los terminales.

*Ecuaciones.*
Con $L_a \parallel L_b = L_a L_b/(L_a + L_b)$, en mH:

$$
L_1 = (40 + 20) \parallel 30,
\qquad
L_2 = (100 + L_1) \parallel 40,
\qquad
L_{\text{eq}} = (20 + L_2) \parallel 50
$$

*Solución.*

$$
L_1 = \frac{60 \cdot 30}{90} = 20\,\text{mH},
\qquad
L_2 = \frac{120 \cdot 40}{160} = 30\,\text{mH},
\qquad
L_{\text{eq}} = \frac{50 \cdot 50}{100} = 25\,\text{mH}
$$

*Verificación.*
Se impone en los terminales una corriente que crece a 1 A/s (dato supuesto): la tensión de entrada debe ser 25 mV.
El inductor de 50 mH toma 0.5 A/s y la escalera otros 0.5 A/s, que producen 10 mV en el de 20 mH y dejan 15 mV en el resto.
Con 15 mV, el de 40 mH toma 0.375 A/s y la rama de 120 mH, 0.125 A/s, que da 12.5 mV en el de 100 mH y deja 2.5 mV en el último paralelo: 0.0833 A/s en el de 30 mH y 0.0417 A/s en la rama de 60 mH, que suman los 0.125 A/s.
La simulación en ngspice con esa rampa da 25 mV, es decir, 25 mH.

??? example "Código del problema de práctica 6.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_11.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_11.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_11.m"
        ```

### Ejemplo 6.12 del libro: inductores con corrientes iniciales

Un inductor de 2 H alimenta el paralelo de 4 H y 12 H; la corriente total es $i(t) = 4(2 - e^{-10t})$ mA y la del inductor de 12 H tiene el valor inicial $i_2(0) = -1\,\text{mA}$ (p. 233).
Se piden $i_1(0)$, las tres tensiones y las corrientes de las dos ramas.

![Ejemplo 6.12: la corriente i entra por un inductor de 2 H con tensión v1 y se divide entre un inductor de 4 H (corriente i1) y uno de 12 H (corriente i2), en paralelo, con tensión v2; la tensión total en los terminales es v.](img/cap06/fig-6-33.png)

*Planteo.*
La corriente total es dato, y con ella la tensión de toda la red: $v = L_{\text{eq}}\,di/dt$.
Las corrientes de las ramas en paralelo no se reparten por un divisor, porque tienen valores iniciales propios; cada una se obtiene integrando la tensión común $v_2$ con (6.21) desde su propio valor inicial.

*a) Corriente inicial de la rama de 4 H.*
$i(0) = 4(2 - 1) = 4\,\text{mA}$, y por la LCK, $i_1(0) = 4 - (-1) = 5\,\text{mA}$.
Las corrientes de los dos inductores en paralelo circulan en sentidos opuestos: hay una corriente de 1 mA que circula por el lazo 4 H–12 H sin pasar por los terminales.

*b) Tensiones.*
El paralelo equivale a $4 \cdot 12/16 = 3\,\text{H}$ y el total, a $2 + 3 = 5\,\text{H}$.
Con $di/dt = 40e^{-10t}$ mA/s:

$$
v = 5 \cdot 40e^{-10t} = 200e^{-10t}\,\text{mV},
\qquad
v_1 = 2 \cdot 40e^{-10t} = 80e^{-10t}\,\text{mV},
\qquad
v_2 = 3 \cdot 40e^{-10t} = 120e^{-10t}\,\text{mV}
$$

*c) Corrientes de las ramas.*
Con (6.21) y $\int_0^t 120e^{-10\tau}\,d\tau = 12(1 - e^{-10t})$:

$$
i_1(t) = 5 + \frac{12(1 - e^{-10t})}{4} = 8 - 3e^{-10t}\,\text{mA},
\qquad
i_2(t) = -1 + \frac{12(1 - e^{-10t})}{12} = -e^{-10t}\,\text{mA}
$$

Su suma es $8 - 4e^{-10t}$, que es $i(t)$.
Los cambios desde $t = 0$ son 3 mA en la rama de 4 H y 1 mA en la de 12 H, en proporción 12 a 4, inversa a las inductancias; los valores finales (8 mA y 0) no lo están.

*Verificación por energía.*
La energía almacenada en los tres inductores pasa de $\tfrac{1}{2}(2)(4^2) + \tfrac{1}{2}(4)(5^2) + \tfrac{1}{2}(12)(1^2) = 72\,\mu\text{J}$ en $t = 0$ a $\tfrac{1}{2}(2)(8^2) + \tfrac{1}{2}(4)(8^2) + 0 = 192\,\mu\text{J}$ cuando $t \to \infty$ (mA² por H da µJ).
La energía que entra por los terminales es $\int_0^\infty v\,i\,dt = \int_0^\infty 200e^{-10t} \cdot 4(2 - e^{-10t})\,dt = 160 - 40 = 120\,\mu\text{J}$, exactamente la diferencia.
Los inductores ideales no tienen pérdidas.

??? example "Código del ejemplo 6.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_12.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_12.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_12.m"
        ```

#### Problema de práctica 6.12: inductores con una corriente de rama dada

En el circuito de la figura 6.34, $i_1(t) = 0.6e^{-2t}$ A e $i(0) = 1.4$ A; se piden a) $i_2(0)$, b) $i_2(t)$ e $i(t)$, y c) $v_1(t)$, $v_2(t)$ y $v(t)$ (p. 233).
Respuesta del libro: a) 0.8 A; b) $(-0.4 + 1.2e^{-2t})$ A y $(-0.4 + 1.8e^{-2t})$ A; c) $-36e^{-2t}$, $-7.2e^{-2t}$ y $-28.8e^{-2t}$ V, con los valores permutados (ver la errata al final).

![Figura 6.34 del problema de práctica 6.12: la corriente i entra por el terminal superior izquierdo al paralelo de un inductor de 3 H, con corriente i2, y uno de 6 H, con corriente i1, ambas hacia la derecha; la tensión del paralelo es v1, con el + a la izquierda; sigue un inductor de 8 H con tensión v2, el + arriba, que vuelve al terminal inferior; v es la tensión entre los terminales.](img/cap06/fig-6-34.png)

*Planteo.*
Es la situación inversa del ejemplo 6.12: el dato es la corriente de una rama del paralelo, $i_1$, que fija la tensión común $v_1 = 6\,di_1/dt$.
La corriente de la otra rama se obtiene integrando esa tensión con (6.21) desde su valor inicial, que da la LCK en $t = 0$.
La corriente total es la suma, y la tensión del inductor de 8 H resulta de su derivada.

*Ecuaciones.*

$$
i_2(0) = i(0) - i_1(0),
\qquad
v_1 = 6\,\frac{di_1}{dt},
\qquad
i_2(t) = i_2(0) + \frac{1}{3}\int_0^t v_1\,d\tau,
\qquad
i = i_1 + i_2,
\qquad
v_2 = 8\,\frac{di}{dt}
$$

*Solución.*
a) $i_2(0) = 1.4 - 0.6 = 0.8\,\text{A}$.

b) Con $v_1 = 6 \cdot (-1.2e^{-2t}) = -7.2e^{-2t}$ V y $\int_0^t -7.2e^{-2\tau}\,d\tau = -3.6\,(1 - e^{-2t})$:

$$
i_2(t) = 0.8 - 1.2\,(1 - e^{-2t}) = -0.4 + 1.2e^{-2t}\ \text{A},
\qquad
i(t) = -0.4 + 1.8e^{-2t}\ \text{A}
$$

c) Con $di/dt = -3.6e^{-2t}$ A/s:

$$
v_1 = -7.2e^{-2t}\ \text{V},
\qquad
v_2 = -28.8e^{-2t}\ \text{V},
\qquad
v = v_1 + v_2 = -36e^{-2t}\ \text{V}
$$

Al final, $i_1 \to 0$ y por el inductor de 3 H y el de 8 H queda circulando $-0.4\,\text{A}$.

*Verificación.*
La rama de 3 H tiene que dar la misma tensión: $3\,di_2/dt = 3 \cdot (-2.4e^{-2t}) = -7.2e^{-2t}$ V.
Con el equivalente: el paralelo vale $3 \cdot 6/9 = 2\,\text{H}$ y el total, 10 H, de modo que $v = 10\,di/dt = -36e^{-2t}$ V.
La simulación en ngspice impone la corriente $i(t)$ con las corrientes iniciales de cada inductor y obtiene en el de 6 H, en $t = 0.5\,\text{s}$, 0.2207 A, que es el dato $0.6e^{-1}$; la tensión total en ese instante es $-13.24\,\text{V}$.

??? example "Código del problema de práctica 6.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_12.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_12.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_12.m"
        ```

!!! warning "Errata del libro"
    Problema de práctica 6.12, p. 233, la respuesta c) dice $v_1 = -36e^{-2t}$, $v_2 = -7.2e^{-2t}$ y $v = -28.8e^{-2t}$ V; debe decir $v_1 = -7.2e^{-2t}$, $v_2 = -28.8e^{-2t}$ y $v = -36e^{-2t}$ V, porque en la figura 6.34 $v_1$ es la tensión del paralelo de 3 H y 6 H y $v_2$ la del inductor de 8 H: los valores están bien, pero permutados.

*Libro: sección 6.5, ecuaciones (6.25)–(6.31), tabla 6.1, figuras 6.29–6.34, ejemplos 6.11 y 6.12, pp. 230–233.*

## 6.6 Aplicaciones

### Para qué sirven los elementos de almacenamiento

Los capacitores se fabrican sin dificultad dentro de un circuito integrado; los inductores de valor apreciable, no: son discretos, grandes y caros.
Por eso la electrónica de señal prefiere los capacitores, y los inductores quedan para donde no tienen reemplazo (relés, motores, transformadores, fuentes de alimentación, reactores de la red).
Tres propiedades explican casi todos sus usos:

1. **Guardan energía**, así que pueden entregar durante un tiempo breve una corriente o una tensión grande (el flash de una cámara, el capacitor de arranque de un motor).
2. **Se oponen a los cambios bruscos**: el capacitor a los de tensión, el inductor a los de corriente.
   Con ello se suavizan tensiones pulsantes y se apagan chispas, como el diodo de la sección 6.4.
3. **Dependen de la frecuencia**: dejan pasar unas frecuencias y atenúan otras.
   Ésta es la base de los filtros y del análisis senoidal de los capítulos 9 a 14.

En cd interesan las dos primeras; la tercera es la que importa en ca.
El libro presenta aquí tres circuitos con capacitores y amplificadores operacionales.

### 6.6.1 Integrador

El integrador de la figura 6.35b) es el amplificador inversor de la figura 6.35a) con un capacitor en el lugar de $R_f$.

![Figura 6.35: a) amplificador inversor con resistor de entrada R1 y resistor de retroalimentación Rf; b) integrador: el resistor de entrada R lleva la corriente iR al nodo a, la entrada inversora, y el capacitor C, conectado entre el nodo a y la salida, lleva la corriente iC; la entrada no inversora está a tierra.](img/cap06/fig-6-35.png)

El análisis usa las dos reglas del amplificador operacional ideal del capítulo 5: no entra corriente por sus terminales de entrada y la tensión entre ellos es nula.
Como la entrada no inversora está a tierra, el nodo $a$ es una tierra virtual, $v_a = 0$.
La corriente del resistor, del lado de la señal hacia $a$, es entonces $i_R = (v_i - 0)/R = v_i/R$.
La corriente del capacitor, de $a$ hacia la salida, es $C$ por la derivada de la tensión entre esos dos puntos, $v_a - v_o = -v_o$: de ahí el signo menos, $i_C = -C\,dv_o/dt$.
Como no entra corriente al amplificador, la LCK en $a$ da

$$
i_R = i_C
\tag{6.32}
$$

$$
\frac{v_i}{R} = -C\,\frac{dv_o}{dt}
\tag{6.33a}
$$

Despejando el diferencial de la salida,

$$
dv_o = -\frac{1}{RC}\,v_i\,dt
\tag{6.33b}
$$

e integrando entre 0 y $t$,

$$
v_o(t) - v_o(0) = -\frac{1}{RC}\int_0^t v_i(\tau)\,d\tau
\tag{6.34}
$$

Con el capacitor descargado al empezar, $v_o(0) = 0$:

$$
v_o(t) = -\frac{1}{RC}\int_0^t v_i(\tau)\,d\tau
\tag{6.35}
$$

$RC$ tiene unidades de tiempo y fija la escala: con $RC = 1\,\text{s}$, una entrada constante de 1 V hace bajar la salida a razón de 1 V por segundo.
La salida es una integral con el signo cambiado; si hace falta el signo positivo, se agrega un inversor.
La salida es también, cambiada de signo, la tensión del capacitor: el circuito carga a $C$ con una corriente $v_i/R$ que no depende de la tensión que el capacitor ya tiene, porque la tierra virtual mantiene fijo el extremo del resistor.
Un circuito pasivo con $R$ y $C$ no lo consigue: a medida que el capacitor se carga, la corriente disminuye (capítulo 7).
La relación vale mientras el amplificador trabaja en su zona lineal, con la salida lejos de la tensión de alimentación.
Con varias entradas, cada una con su resistor, se obtiene un **integrador sumador**: $v_o = -\frac{1}{C}\int\left(\frac{v_1}{R_1} + \frac{v_2}{R_2} + \cdots\right)dt$.
Cada entrada tiene su propio peso, $1/(R_kC)$, porque las corrientes $v_k/R_k$ se suman en la tierra virtual sin influirse entre sí.
El ejemplo 6.13, más abajo, lo aplica con dos entradas.

!!! warning "El integrador real llega a la saturación"
    Cualquier tensión continua en la entrada, aunque sea la tensión de desplazamiento de unos milivoltios del propio amplificador, se integra sin límite y la salida termina en la saturación.
    Por eso en la práctica se pone un resistor grande $R_f$ en paralelo con el capacitor: en cd el circuito pasa a ser un inversor de ganancia $-R_f/R$, finita, mientras que a las frecuencias de trabajo el capacitor domina y el circuito sigue integrando.
    Además, el capacitor se descarga (con un interruptor en paralelo) antes de empezar a integrar, para que $v_o(0) = 0$.

### Ejemplo 6.13 del libro: integrador sumador

En el circuito de la figura 6.36, $v_1 = 10\cos 2t$ mV entra por 3 MΩ y $v_2 = 0.5t$ mV por 100 kΩ, con un capacitor de 2 µF inicialmente descargado en la retroalimentación; se pide $v_o$ (p. 235).

![Figura 6.36 del ejemplo 6.13: la entrada v1 pasa por un resistor de 3 MΩ y la entrada v2 por uno de 100 kΩ; los dos se unen en la entrada inversora del amplificador operacional, y un capacitor de 2 µF va de esa entrada a la salida vo; la entrada no inversora está a tierra.](img/cap06/fig-6-36.png)

*Planteo.*
Es el integrador de la figura 6.35b) con dos resistores de entrada.
La entrada inversora es una tierra virtual: cada fuente aporta la corriente $v_k/R_k$, sin que la otra influya, y la suma de las dos circula por el capacitor.
Con el capacitor descargado, $v_o(0) = 0$.

*Ecuaciones.*
La LCK en la entrada inversora, con la corriente del capacitor escrita como en (6.33a):

$$
\frac{v_1}{R_1} + \frac{v_2}{R_2} = -C\,\frac{dv_o}{dt}
\;\Rightarrow\;
v_o(t) = -\frac{1}{R_1C}\int_0^t v_1\,d\tau - \frac{1}{R_2C}\int_0^t v_2\,d\tau
$$

Las constantes son $R_1C = 3 \times 10^6 \cdot 2 \times 10^{-6} = 6\,\text{s}$ y $R_2C = 100 \times 10^3 \cdot 2 \times 10^{-6} = 0.2\,\text{s}$: los pesos son $1/6\,\text{s}^{-1}$ y $5\,\text{s}^{-1}$, y la segunda entrada pesa treinta veces más que la primera.

*Solución.*
Las integrales son $\int_0^t 10\cos 2\tau\,d\tau = 5\,\text{sen}\,2t$ y $\int_0^t 0.5\tau\,d\tau = 0.25t^2$ (en mV·s):

$$
v_o(t) = -\frac{5}{6}\,\text{sen}\,2t - 5 \cdot 0.25\,t^2 = -0.833\,\text{sen}\,2t - 1.25t^2\ \text{mV}
$$

El primer término oscila con 0.833 mV de amplitud; el segundo crece sin límite, porque la rampa $v_2$ no cambia de signo.
En $t = 1\,\text{s}$ la salida vale $-2.008\,\text{mV}$ y en $t = 2\,\text{s}$, $-4.369\,\text{mV}$.

*Verificación.*
Derivando el resultado: $dv_o/dt = -1.667\cos 2t - 2.5t$ mV/s, que es $-v_1/(R_1C) - v_2/(R_2C)$; en $t = 1\,\text{s}$ vale $-1.806\,\text{mV/s}$, el mismo valor que $-(i_1 + i_2)/C$ con $i_1 = 10\cos 2 \cdot 10^{-3}/(3 \times 10^6)$ A e $i_2 = 5\,\text{nA}$.
La integración numérica de la ecuación diferencial en Python da los mismos $-2.008$ y $-4.369\,\text{mV}$.
Las corrientes son de nanoamperes (3.33 nA de pico por $R_1$), y por eso el ejemplo sólo funciona con un amplificador de corriente de entrada despreciable.
Si la rampa continuara, el término parabólico llevaría la salida a 12 V, una tensión de saturación supuesta, en unos 98 s: es el límite de validez del resultado.

??? example "Código del ejemplo 6.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_13.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_13.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_13.m"
        ```

#### Problema de práctica 6.13: integrador con entrada constante

El integrador de la figura 6.35b) tiene $R = 25$ kΩ y $C = 10$ µF; en $t = 0$ se aplica a su entrada una tensión de cd de 10 mV, con el capacitor descargado, y se pide la tensión de salida (p. 235).
Respuesta del libro: $-40t$ mV.

![Figura 6.35b del problema de práctica 6.13: integrador: la entrada vi pasa por el resistor R hasta el nodo a, la entrada inversora del amplificador operacional; el capacitor C va del nodo a a la salida vo, y la entrada no inversora está a tierra.](img/cap06/fig-6-35b.png)

*Planteo.*
Vale (6.35) con $v_o(0) = 0$, porque el amplificador comienza con el capacitor descargado.
La integral de una constante es una rampa: la salida baja en línea recta, con una pendiente fijada por $RC = 25 \times 10^3 \cdot 10 \times 10^{-6} = 0.25\,\text{s}$.

*Ecuaciones.*

$$
v_o(t) = -\frac{1}{RC}\int_0^t v_i\,d\tau = -\frac{v_i}{RC}\,t
$$

*Solución.*

$$
v_o(t) = -\frac{10\,\text{mV}}{0.25\,\text{s}}\,t = -40t\ \text{mV}
$$

En $t = 1\,\text{s}$ la salida vale $-40\,\text{mV}$; con una saturación supuesta de 12 V, llegaría a ella en 300 s.

*Verificación.*
Por las corrientes: por el resistor circulan $10\,\text{mV}/25\,\text{k}\Omega = 0.4\,\mu\text{A}$ constantes, que cargan el capacitor a razón de $0.4 \times 10^{-6}/10 \times 10^{-6} = 0.04\,\text{V/s}$; la tensión del capacitor, del nodo $a$ hacia la salida, es $-v_o$, que crece 40 mV por segundo.
La simulación en ngspice, con un amplificador de ganancia $10^6$, da $-40\,\text{mV}$ en $t = 1\,\text{s}$.

??? example "Código del problema de práctica 6.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_13.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_13.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_13.m"
        ```

### Ejemplo propio 6.7: el integrador de una bobina de Rogowski

Una bobina de Rogowski es un arrollamiento sin núcleo de hierro que rodea al conductor cuya corriente se quiere medir.
Su tensión de salida es proporcional a la derivada de esa corriente, $v = M\,di/dt$, donde $M$ es una constante de la bobina (la inductancia mutua del capítulo 13).
Como no tiene hierro no se satura, y por eso se usa para medir corrientes de falla y en protecciones; a cambio, necesita un integrador que recupere $i$ a partir de $di/dt$.

Datos: $M = 1\,\mu\text{H}$, corriente nominal de 1 kA eficaces a 50 Hz, $i(t) = I_m\,\text{sen}\,\omega t$ con $I_m = 1414\,\text{A}$.
Se usa el integrador de la figura 6.35b) con $R = 40\,\text{k}\Omega$ y $C = 100\,\text{nF}$, alimentado con $\pm 15\,\text{V}$ (salida útil hasta unos $\pm 12\,\text{V}$).

- a) Calcular la tensión de la bobina y la salida del integrador a corriente nominal y con una falla de 40 kA de pico.
- b) El amplificador tiene una tensión de desplazamiento de 1 mV. Calcular el tiempo que tarda la salida en saturarse.
- c) Analizar el efecto de un resistor $R_f = 10\,\text{M}\Omega$ en paralelo con el capacitor.

![Esquema del integrador de Rogowski: la bobina, dibujada como una fuente v = M di/dt con el + arriba y el − a tierra, alimenta el resistor R = 40 kΩ que llega al nodo a, la entrada inversora del amplificador operacional; el capacitor C = 100 nF va del nodo a a la salida vo, y por encima, en línea de trazos porque sólo se agrega en la parte c), el resistor Rf = 10 MΩ en paralelo con él; la entrada no inversora está a tierra.](img/cap06/esquema-integrador-rogowski.png)

*a) Escala de la medición.*
La bobina entrega $v = M\omega I_m\cos\omega t$, de pico $10^{-6} \cdot 314.16 \cdot 1414 = 0.444\,\text{V}$.
Con (6.35) y $RC = 40 \times 10^3 \cdot 100 \times 10^{-9} = 4\,\text{ms}$:

$$
v_o(t) = -\frac{1}{RC}\int_0^t M\,\frac{di}{d\tau}\,d\tau = -\frac{M}{RC}\,\bigl(i(t) - i(0)\bigr) = -\frac{M}{RC}\,i(t)
$$

porque $i(0) = 0$.
El factor de escala es $M/RC = 10^{-6}/(4 \times 10^{-3}) = 0.25\,\text{mV/A} = 0.25\,\text{V/kA}$: la salida reproduce la forma de la corriente (con el signo cambiado), con 0.354 V de pico a corriente nominal y 10 V con la falla de 40 kA, dentro del rango lineal.
El integrador invierte la derivación que realiza la bobina: la cadena completa es proporcional a la corriente, cualquiera sea su forma, incluida la componente de cd que acompaña a muchas fallas.

*b) Deriva por la tensión de desplazamiento.*
El desplazamiento equivale a una fuente de 1 mV en serie con la entrada no inversora.
La entrada inversora queda a 1 mV, por $R$ circula una corriente constante $10^{-3}/(40 \times 10^3) = 25\,\text{nA}$ que circula hacia el capacitor, y la salida cambia a razón de

$$
\frac{1\,\text{mV}}{RC} = \frac{10^{-3}}{4 \times 10^{-3}} = 0.25\,\text{V/s}
$$

Llega a 12 V en unos 48 s, aunque no circule ninguna corriente por el conductor.
Un integrador ideal no sirve para medir en forma permanente.

*c) Con $R_f$ en paralelo.*
En cd el capacitor es un circuito abierto y queda un amplificador no inversor para el desplazamiento: la salida se estabiliza en $1\,\text{mV} \cdot (1 + R_f/R) = 1\,\text{mV} \cdot 251 = 0.251\,\text{V}$, un error fijo y acotado en lugar de una rampa.
A 50 Hz, en cambio, el capacitor conduce mucha más corriente que $R_f$: la relación entre ambas corrientes es $\omega R_f C = 314$, así que $R_f$ casi no influye.
La simulación lo confirma: con $R_f$, la amplitud de la salida en régimen difiere de la del integrador ideal en 5 partes por millón (0.35355 V en ambos casos, con cinco cifras), y el desfase adicional es de 0.18°.

*Verificación.*
Con $R_f$, la ecuación del integrador es $C\,dv_o/dt + v_o/R_f = -v_i/R$; en régimen senoidal, su amplitud es la del integrador ideal multiplicada por $1/\sqrt{1 + 1/(\omega R_f C)^2} = 1 - 5.07 \times 10^{-6}$, y el desfase adicional es $\arctan\bigl(1/(\omega R_f C)\bigr) = 0.18^\circ$, los valores de la simulación.
La netlist del código de este ejemplo comprueba las tres partes por separado: el integrador ideal da 0.3536 V de salida a los 5 ms, cuando la corriente es máxima; con el desplazamiento, la salida sube 0.25 V/s; y en cd, con $R_f$, queda en 0.251 V.
La contrapartida de $R_f$ es que el efecto de una condición inicial tarda algunos segundos en extinguirse; los integradores comerciales de Rogowski eligen $R_f$ como compromiso entre esa lentitud y el error en cd.

??? example "Código del ejemplo propio 6.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/propio_6_7.cir"
        ```

    === "Python"

        ```python title="propio_6_7.py"
        --8<-- "src/course/apuntes/cap06/propio_6_7.py"
        ```

    === "Octave"

        ```matlab title="propio_6_7.m"
        --8<-- "src/course/apuntes/cap06/propio_6_7.m"
        ```

### 6.6.2 Diferenciador

El diferenciador de la figura 6.37 hace el cambio simétrico: el capacitor va en la entrada del inversor y el resistor queda en la retroalimentación.

![Diferenciador: la señal vi entra por un capacitor C hasta el nodo a, la entrada inversora; un resistor R va del nodo a a la salida; la entrada no inversora está a tierra.](img/cap06/fig-6-37.png)

Con el nodo $a$ como tierra virtual, la tensión del capacitor es la de la entrada, $v_i - 0$, y por él llega al nodo $i_C = C\,dv_i/dt$.
Esa corriente sigue por el resistor, de $a$ hacia la salida: $i_R = (0 - v_o)/R = -v_o/R$.
Igualando las dos:

$$
i_R = i_C
\tag{6.36}
$$

$$
v_o = -RC\,\frac{dv_i}{dt}
\tag{6.37}
$$

El circuito no tiene memoria en la salida: $v_o$ depende de la pendiente de la entrada en ese mismo instante, y ninguna condición inicial interviene en (6.37).
La memoria está en el capacitor, cuya tensión es la de la entrada.
Un escalón en la entrada, de pendiente infinita, llevaría la salida a la saturación.

### Ejemplo 6.14 del libro: diferenciador con entrada triangular

El diferenciador de la figura 6.38a), con un capacitor de 0.2 µF y un resistor de 5 kΩ, recibe la onda triangular de la figura 6.38b); se pide la forma de onda de la salida (p. 236).

![Figura 6.38a del ejemplo 6.14: la fuente vi, con el + arriba, alimenta un capacitor de 0.2 µF que llega a la entrada inversora del amplificador operacional; un resistor de 5 kΩ va de esa entrada a la salida; la entrada no inversora está a tierra y la salida vo se mide sobre un resistor de carga, con el + arriba.](img/cap06/fig-6-38a.png)

![Figura 6.38b del ejemplo 6.14: tensión de entrada en V en función de t en ms, triangular: sube de 0 a 4 V entre 0 y 2 ms, baja a 0 en 4 ms, y repite el ciclo hasta 8 ms; el eje vertical está rotulado vo (V), una errata del libro.](img/cap06/fig-6-38b.png)

*Planteo.*
Es el circuito de la figura 6.37 con valores, de modo que vale (6.37) con $RC = 5 \times 10^3 \cdot 0.2 \times 10^{-6} = 10^{-3}\,\text{s} = 1\,\text{ms}$.
La entrada está formada por tramos rectos, como la tensión del ejemplo 6.4: en cada tramo la derivada es la pendiente, y la salida, una constante.

*Ecuaciones.*
La entrada sube de 0 a 4 V en 2 ms y vuelve a 0 en otros 2 ms, con pendientes de $\pm 4/0.002 = \pm 2000\,\text{V/s}$, y se repite cada 4 ms:

$$
v_i(t) =
\begin{cases}
2000t\ \text{V} & 0 < t < 2\,\text{ms} \\
8 - 2000t\ \text{V} & 2 < t < 4\,\text{ms}
\end{cases}
$$

*Solución.*

$$
v_o = -RC\,\frac{dv_i}{dt} =
\begin{cases}
-10^{-3} \cdot 2000 = -2\ \text{V} & 0 < t < 2\,\text{ms} \\
-10^{-3} \cdot (-2000) = 2\ \text{V} & 2 < t < 4\,\text{ms}
\end{cases}
$$

La salida es la onda cuadrada de la figura 6.39: $-2$ V mientras la entrada sube y $+2$ V mientras baja, con un salto en cada vértice de la entrada (2, 4, 6 y 8 ms).
Es el par de formas de onda del ejemplo 6.4, con el signo invertido por la configuración inversora.

![Figura 6.39 del ejemplo 6.14: tensión de salida vo en V en función de t en ms, cuadrada: −2 V entre 0 y 2 ms, 2 V entre 2 y 4 ms, −2 V entre 4 y 6 ms y 2 V entre 6 y 8 ms.](img/cap06/fig-6-39.png)

*Verificación.*
Por las corrientes: mientras la entrada sube, por el capacitor circulan $C\,dv_i/dt = 0.2 \times 10^{-6} \cdot 2000 = 0.4\,\text{mA}$, que siguen por el resistor de 5 kΩ y producen una caída de 2 V desde la tierra virtual hacia la salida, es decir, $v_o = -2\,\text{V}$.
Por el camino inverso: integrando la salida con el mismo $RC$ se recupera la entrada, $-\frac{1}{RC}\int_0^{2\,\text{ms}} (-2)\,dt = 4\,\text{V}$ al cabo de 2 ms, y con $+2$ V en los 2 ms siguientes vuelve a 0.
La carga del capacitor en el pico, $0.2\,\mu\text{F} \cdot 4\,\text{V} = 0.8\,\mu\text{C}$, coincide con $0.4\,\text{mA} \cdot 2\,\text{ms}$.

??? example "Código del ejemplo 6.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_14.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_14.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_14.m"
        ```

!!! warning "Errata del libro"
    La figura 6.38b), p. 236, rotula el eje vertical $v_o$ (V); debe decir $v_i$ (V), porque es la forma de onda de la entrada del ejemplo 6.14, y la salida es la de la figura 6.39.

#### Problema de práctica 6.14: diferenciador con entrada en rampa

El diferenciador de la figura 6.37 tiene $R = 10$ kΩ y $C = 2$ µF; con $v_i = 3t$ V, se pide la salida $v_o$ (p. 236).
Respuesta del libro: $-60$ mV.

![Figura 6.37 del problema de práctica 6.14: diferenciador: la señal vi entra por un capacitor C hasta el nodo a, la entrada inversora; un resistor R va del nodo a a la salida vo; la entrada no inversora está a tierra.](img/cap06/fig-6-37.png)

*Planteo.*
Vale (6.37), con $RC = 10 \times 10^3 \cdot 2 \times 10^{-6} = 20\,\text{ms}$.
La entrada es una rampa de pendiente constante, 3 V/s, así que la salida es una constante, como en cada tramo del ejemplo 6.14.

*Ecuaciones.*

$$
v_o = -RC\,\frac{dv_i}{dt}
$$

*Solución.*

$$
v_o = -0.02 \cdot 3 = -0.06\,\text{V} = -60\,\text{mV}
$$

para todo $t > 0$.

*Verificación.*
Por las corrientes: el capacitor tiene la tensión de la entrada, y por él circulan $C\,dv_i/dt = 2 \times 10^{-6} \cdot 3 = 6\,\mu\text{A}$, que siguen por el resistor desde la tierra virtual hacia la salida: $v_o = 0 - 10\,\text{k}\Omega \cdot 6\,\mu\text{A} = -60\,\text{mV}$.
La simulación en ngspice, con un amplificador de ganancia $10^6$, da $-60\,\text{mV}$ en $t = 0.5\,\text{s}$.

??? example "Código del problema de práctica 6.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_14.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_14.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_14.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_14.m"
        ```

### El diferenciador y el ruido

El libro advierte que el diferenciador casi no se usa porque amplifica el ruido.
El cálculo lo muestra: derivar $A\,\text{sen}\,\omega t$ da $\omega A\cos\omega t$, de modo que la salida de cada componente crece en proporción a su frecuencia.
Con $RC = 1\,\text{ms}$, una señal de 1 V a 50 Hz con un 1 % de ruido a 5 kHz (10 mV) aparece en la salida como 0.314 V de señal y 0.314 V de ruido: el ruido pasó del 1 % al 100 %.
El integrador hace lo contrario (divide por la frecuencia): con la misma entrada y el mismo $RC$, la señal resulta de 3.18 V y el ruido con 0.32 mV, un 0.01 %.
Ésa es la razón de que la computadora analógica de la sección siguiente use integradores y nunca diferenciadores.

### 6.6.3 Computadora analógica

La idea de la computadora analógica es construir un circuito cuyas tensiones obedezcan la misma ecuación diferencial que se quiere resolver: las tensiones de los nodos *son* la solución y sus derivadas.
Los bloques son los de este capítulo y el anterior: integradores (con o sin suma), sumadores e inversores.
Para una ecuación de segundo orden

$$
a\,\frac{d^2x}{dt^2} + b\,\frac{dx}{dt} + c\,x = f(t)
\tag{6.38}
$$

el procedimiento es:

1. despejar la derivada de mayor orden,
   $$
   \frac{d^2x}{dt^2} = \frac{f(t)}{a} - \frac{b}{a}\,\frac{dx}{dt} - \frac{c}{a}\,x
   \tag{6.39}
   $$
2. suponer que esa derivada está disponible en un nodo e integrarla dos veces para obtener $dx/dt$ y $x$ (cada integrador cambia el signo, y los inversores lo corrigen donde haga falta);
3. cerrar el lazo: llevar $x$, $dx/dt$ y $f(t)$, con los pesos de (6.39), a la entrada del primer integrador;
4. cargar los capacitores de los integradores con las condiciones iniciales antes de iniciar la integración.

```mermaid
flowchart LR
    F["-f(t)/a"] -->|"peso 1"| S1
    S1["Integrador sumador<br/>salida dx/dt"] --> I2["Integrador<br/>salida -x"]
    I2 --> INV["Inversor<br/>salida x"]
    INV -->|"peso c/a"| S1
    S1 -->|"peso b/a"| S1
    INV --> OUT[Osciloscopio:<br/>x, dx/dt]
```

Los valores de $R$ y $C$ se eligen según la amplitud de cada variable: ninguna salida debe acercarse a la alimentación mientras dure la solución; si hace falta, las variables se escalan (por ejemplo, 1 V representa 10 unidades de $x$).

En las décadas de 1950 y 1960 las computadoras analógicas, primero con válvulas y después con transistores, fueron la herramienta de cálculo para estudiar la dinámica de máquinas y sistemas de control.
En la ingeniería de potencia tuvieron un equivalente cercano, el **analizador de redes**, un modelo a escala de la red hecho de resistores, inductores y capacitores, con el que se calculaban flujos de carga y cortocircuitos antes de que existieran los programas digitales.

### Ejemplo 6.15 del libro: una computadora analógica de segundo orden

Se pide (pp. 237–240) un circuito que resuelva

$$
\frac{d^2v_o}{dt^2} + 2\,\frac{dv_o}{dt} + v_o = 10\,\text{sen}\,4t,
\qquad
v_o(0) = -4\,\text{V},
\quad
v_o'(0) = 1\,\text{V/s}
$$

*Planteo.*
Despejando, $v_o'' = 10\,\text{sen}\,4t - 2v_o' - v_o$.
El primer integrador (figura 6.40a) es sumador, con $RC = 1\,\text{s}$ para las entradas de 1 MΩ y $RC = 0.5\,\text{s}$ para la de 0.5 MΩ; sus entradas son $-10\,\text{sen}\,4t$, $v_o$ y $v_o'$:

$$
\text{salida} = -\int_0^t \left(-10\,\text{sen}\,4\tau + v_o + 2v_o'\right)d\tau + v_o'(0) = \int_0^t v_o''\,d\tau + v_o'(0) = v_o'
$$

Los pesos de las tres entradas son $1/(RC)$ con el capacitor de 1 µF: $1/(10^6 \cdot 10^{-6}) = 1\,\text{s}^{-1}$ para las de 1 MΩ y $1/(0.5 \times 10^6 \cdot 10^{-6}) = 2\,\text{s}^{-1}$ para la de 0.5 MΩ.
El coeficiente 2 de la ecuación se obtiene, entonces, con un resistor de la mitad del valor.

El segundo integrador (figura 6.40b) recibe $v_o'$ y entrega $-v_o$; un inversor de ganancia $-1$ devuelve $v_o$, que se realimenta al primero:

$$
-\int_0^t v_o'\,d\tau - v_o(0) = -v_o(t),
\qquad
-\frac{1\,\text{M}\Omega}{1\,\text{M}\Omega}\,\bigl(-v_o\bigr) = v_o
$$

*Solución.*
El lazo queda cerrado: las tres tensiones que el primer integrador necesita en sus entradas son la fuente y dos salidas del propio circuito.
En $t = 0$ la suma ponderada de esas entradas, cambiada de signo, es $v_o''(0) = 10\,\text{sen}\,0 - 2 \cdot 1 - (-4) = 2\,\text{V/s}^2$: la derivada primera comienza creciendo.
Las condiciones iniciales se fijan con una batería y un interruptor sobre cada capacitor: como la entrada inversora está a 0 V, la salida de cada integrador comienza con la tensión del capacitor medida desde la salida.
La del primero se carga a 1 V con el $+$ hacia la salida ($v_o'(0) = 1$) y la del segundo a 4 V, también con el $+$ hacia la salida, para que $-v_o(0) = 4$, es decir $v_o(0) = -4\,\text{V}$.
En $t = 0$ las baterías se desconectan y la integración comienza.

![Figura 6.40: a) integrador sumador con entradas −10 sen(4t), vo y dvo/dt por resistores de 1 MΩ, 1 MΩ y 0.5 MΩ, capacitor de 1 µF y batería de 1 V con interruptor para la condición inicial; salida dvo/dt; b) integrador de 1 MΩ y 1 µF con batería de 4 V que da −vo, seguido de un inversor de 1 MΩ y 1 MΩ que da vo; c) los dos circuitos conectados, con la salida vo y dvo/dt realimentadas a la entrada del primero.](img/cap06/fig-6-40.png)

??? example "Código del ejemplo 6.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/ejemplo_6_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_6_15.py"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_6_15.m"
        --8<-- "src/course/apuntes/cap06/ejemplo_6_15.m"
        ```

!!! warning "Errata del libro"
    Figura 6.40c), p. 239, dice «10 sen (4t)» con el $+$ arriba; debe decir $-10\,\text{sen}\,4t$, como en la figura 6.40a), porque con $+10\,\text{sen}\,4t$ el circuito resolvería la ecuación con el término forzante cambiado de signo.

!!! warning "Errata del libro"
    Figura 6.40c), p. 239, dice «1 V» junto al capacitor de 1 µF del primer integrador; debe decir sólo 1 µF, porque el 1 V es la batería de arriba.

La simulación lo confirma: con la fuente de c) la salida en $t = 1\,\text{s}$ es $-4.12$ V en lugar de $-1.03$ V.

!!! warning "Errata del libro"
    Ejemplo 6.15, p. 238, dice que $v_o$ se obtiene «integrando $dv_o(0)/dt$»; debe decir $dv_o/dt$, porque se integra la derivada en cada instante, y la de $t = 0$ es una constante.

!!! warning "Errata del libro"
    (6.15.3), p. 238, dice «$+\,v(0)$» al final; debe decir $+\,v_o(0)$, porque la constante es la condición inicial de la salida.

*Verificación por la solución exacta.*
La ecuación característica, $s^2 + 2s + 1 = (s + 1)^2$, tiene una raíz doble en $-1$; la solución particular para la entrada $10\,\text{sen}\,4t$ es $A\,\text{sen}\,4t + B\cos 4t$, y sustituyendo,

$$
-15A - 8B = 10,
\quad
8A - 15B = 0
\;\Rightarrow\;
A = -\frac{150}{289} = -0.519,
\quad
B = -\frac{80}{289} = -0.277
$$

Con las condiciones iniciales,

$$
v_o(t) = (-3.723 - 0.647\,t)\,e^{-t} - 0.519\,\text{sen}\,4t - 0.277\cos 4t\ \text{V}
$$

que vale $-2.811$ V en $t = 0.5\,\text{s}$, $-1.034$ V en 1 s, $-1.152$ V en 2 s y $-0.634$ V en 5 s.
La parte transitoria se extingue en unos 5 a 10 s y queda una oscilación de amplitud $\sqrt{A^2 + B^2} = 10/17 = 0.588\,\text{V}$.

*Verificación por simulación.*
El circuito de la figura 6.40c), con la fuente de a), simulado en ngspice con amplificadores de ganancia $10^6$ y los capacitores cargados con las condiciones iniciales, da exactamente esos valores ($-2.8112$, $-1.0340$, $-1.1522$ y $-0.6337$ V).
También permite comprobar la saturación: las salidas de los tres amplificadores son $v_o'$, $-v_o$ y $v_o$, y en los primeros 10 s $|v_o'|$ no pasa de 4.2 V ni $|v_o|$ de 4 V, dentro del rango de un amplificador alimentado con $\pm 15\,\text{V}$.
La derivada segunda llega a 10.5 V, pero no aparece como tensión en ningún nodo: el primer integrador recibe sus términos por separado y los suma como corrientes en la tierra virtual.

El libro valida el circuito de otra manera, recorriéndolo de la salida hacia la entrada y comprobando que cada etapa realiza la operación prevista.
Es una práctica recomendable, pero no detecta un error de signo en una fuente; la simulación o la solución exacta, sí.

#### Problema de práctica 6.15: una computadora analógica para otra ecuación

Se pide un circuito de computadora analógica que resuelva

$$
\frac{d^2v_o}{dt^2} + 3\,\frac{dv_o}{dt} + 2v_o = 4\cos 10t,
\qquad
v_o(0) = 2\,\text{V},
\quad
v_o'(0) = 0
$$

para $t > 0$ (p. 240).
Respuesta del libro: el circuito de la figura 6.41, con $RC = 1$ s.

![Figura 6.41 del problema de práctica 6.15: un integrador con R y C recibe d²vo/dt² y entrega −dvo/dt; un segundo integrador con R y C, cuyo capacitor se carga con una batería de 2 V y un interruptor que se abre en t = 0, entrega vo; un inversor con R y R cambia −dvo/dt en dvo/dt y otro cambia la fuente cos(10t) en −cos(10t); un sumador con R en la realimentación recibe vo por R/2, dvo/dt por R/3 y −cos(10t) por R/4, y su salida, d²vo/dt², vuelve a la entrada del primer integrador.](img/cap06/fig-6-41.png)

*Planteo.*
Se sigue el procedimiento de la sección 6.6.3 con otra organización que la del ejemplo 6.15: la derivada segunda se forma explícitamente a la salida de un sumador y luego se integra dos veces.
Despejando, $v_o'' = 4\cos 10t - 3v_o' - 2v_o$.
Un sumador inversor con $R$ en la realimentación y entradas por $R/2$, $R/3$ y $R/4$ tiene ganancias $-2$, $-3$ y $-4$; si recibe $v_o$, $v_o'$ y $-\cos 10t$, su salida es $v_o''$.
Dos integradores con $RC = 1\,\text{s}$ convierten $v_o''$ en $-v_o'$ y luego en $v_o$; dos inversores dan $v_o'$ y $-\cos 10t$.
Las condiciones iniciales van en los capacitores: el del primer integrador, descargado ($v_o'(0) = 0$); el del segundo, cargado a 2 V con la batería, para que $v_o(0) = 2\,\text{V}$.

*Ecuaciones.*
El sumador y los dos integradores:

$$
-\left(\frac{R}{R/2}\,v_o + \frac{R}{R/3}\,v_o' + \frac{R}{R/4}\,(-\cos 10t)\right) = 4\cos 10t - 3v_o' - 2v_o = v_o''
$$

$$
-\frac{1}{RC}\int_0^t v_o''\,d\tau = -v_o',
\qquad
-\frac{1}{RC}\int_0^t (-v_o')\,d\tau + v_o(0) = v_o
$$

*Solución.*
El circuito es el de la figura 6.41; con $R = 1\,\text{M}\Omega$ y $C = 1\,\mu\text{F}$ (datos supuestos), $RC = 1\,\text{s}$, y los resistores de entrada del sumador son de 500, 333.3 y 250 kΩ.
Para comprobarlo se calcula la solución exacta de la ecuación.
La ecuación característica, $s^2 + 3s + 2 = (s + 1)(s + 2)$, tiene raíces $-1$ y $-2$; la solución particular para $4\cos 10t$ es $A\cos 10t + B\,\text{sen}\,10t$, y sustituyendo,

$$
-98A + 30B = 4,
\quad
-30A - 98B = 0
\;\Rightarrow\;
A = -\frac{49}{1313} = -0.03732,
\quad
B = \frac{15}{1313} = 0.01142
$$

Con $v_o(0) = c_1 + c_2 + A = 2$ y $v_o'(0) = -c_1 - 2c_2 + 10B = 0$ resultan $c_1 = 400/101 = 3.9604$ y $c_2 = -25/13 = -1.9231$:

$$
v_o(t) = 3.9604\,e^{-t} - 1.9231\,e^{-2t} - 0.03732\cos 10t + 0.01142\,\text{sen}\,10t\ \text{V}
$$

que vale 1.6731 V en $t = 0.5\,\text{s}$, 1.2218 V en 1 s, 0.4960 V en 2 s y 0.1754 V en 3 s.
El transitorio se extingue en unos 5 a 8 s y queda una oscilación de amplitud $4/\sqrt{98^2 + 30^2} = 0.0390\,\text{V}$: la ecuación filtra con fuerza la excitación de 10 rad/s.

*Verificación.*
El circuito de la figura 6.41, simulado en ngspice con amplificadores de ganancia $10^6$ y el capacitor del segundo integrador cargado a 2 V, da 1.6731, 1.2218, 0.4960 y 0.1754 V en los mismos instantes.
En los primeros 10 s, $|v_o|$ no pasa de 2 V, $|v_o'|$ de 1.35 V ni $|v_o''|$ de 5.32 V: ninguna salida se acerca a la saturación de un amplificador alimentado con $\pm 15\,\text{V}$.
A diferencia del ejemplo 6.15, aquí la derivada segunda sí aparece como tensión de un nodo, la salida del sumador.

??? example "Código del problema de práctica 6.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_15.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_6_15.py"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_6_15.m"
        --8<-- "src/course/apuntes/cap06/problema_de_practica_6_15.m"
        ```

*Libro: sección 6.6, ecuaciones (6.32)–(6.39) y (6.15.1)–(6.15.3), figuras 6.35–6.41, ejemplos 6.13–6.15, pp. 233–240.*

## 6.7 Resumen

| Idea | Capacitor | Inductor | Libro |
|:--|:--|:--|:--|
| Constante | $q = Cv$; $C = \varepsilon A/d$ | $\lambda = Li$; $L = N^2\mu A/\ell$ | (6.1), (6.2), (6.19) |
| Relación derivada | $i = C\,dv/dt$ | $v = L\,di/dt$ | (6.4), (6.18) |
| Relación integral | $v = \frac{1}{C}\int_{t_0}^{t} i\,d\tau + v(t_0)$ | $i = \frac{1}{L}\int_{t_0}^{t} v\,d\tau + i(t_0)$ | (6.6), (6.21) |
| Energía | $\tfrac{1}{2}Cv^2 = q^2/(2C)$ | $\tfrac{1}{2}Li^2$ | (6.9), (6.10), (6.24) |
| En cd | circuito abierto | cortocircuito | 6.2, 6.4 |
| No salta | $v$ | $i$ | 6.2, 6.4 |
| Serie | $1/C_{\text{eq}} = \sum 1/C_k$ | $L_{\text{eq}} = \sum L_k$ | (6.16), (6.27) |
| Paralelo | $C_{\text{eq}} = \sum C_k$ | $1/L_{\text{eq}} = \sum 1/L_k$ | (6.13), (6.30) |
| Reparto | tensión en serie: inversa a $C$ | cambio de corriente en paralelo: inverso a $L$ | 6.3, 6.5 |
| Modelo real | $R$ de fuga en paralelo | $R_w$ en serie, $C_w$ en paralelo | figs. 6.8, 6.26 |

| Circuito con AO | Relación | Libro |
|:--|:--|:--|
| Integrador | $v_o = -\frac{1}{RC}\int_0^t v_i\,d\tau + v_o(0)$ | (6.34), (6.35) |
| Diferenciador | $v_o = -RC\,dv_i/dt$ | (6.37) |
| Computadora analógica | despejar la derivada mayor, integrar hasta $x$, realimentar | (6.38), (6.39) |

Ideas que conviene retener:

- El capacitor y el inductor relacionan una variable con la *derivada* de la otra; por eso tienen memoria, y por eso su análisis exige condiciones iniciales.
- La tensión del capacitor y la corriente del inductor son las variables de estado del circuito: no pueden saltar, y su valor resume toda la historia.
- En cd el capacitor se abre y el inductor se cortocircuita; la energía almacenada se calcula con el circuito resistivo que queda.
- Los elementos ideales no disipan: en régimen periódico toman y devuelven energía, con potencia media nula; de ahí proviene la potencia reactiva.
- En serie, la tensión de los capacitores se reparte al revés que en los resistores; en paralelo, los cambios de corriente de los inductores se reparten como en los resistores.
- Cortar bruscamente la corriente de un inductor produce una sobretensión de valor $L\,\Delta i/\Delta t$; hay que darle un camino (un diodo, un arco, un descargador).
- El integrador con amplificador operacional necesita una resistencia en paralelo para no derivar a saturación; el diferenciador amplifica el ruido en proporción a la frecuencia.

*Libro: sección 6.7, pp. 240–241.*

## Para practicar

Problemas del libro (pp. 242–252), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 6.2 Capacitores | [6.1](../respuestas/cap06-capacitores-e-inductores.md#p6-1), [6.5](../respuestas/cap06-capacitores-e-inductores.md#p6-5), [6.9](../respuestas/cap06-capacitores-e-inductores.md#p6-9), [6.13](../respuestas/cap06-capacitores-e-inductores.md#p6-13) | 6.1 a 6.13 |
| 6.3 Capacitores en serie y en paralelo | [6.14](../respuestas/cap06-capacitores-e-inductores.md#p6-14), [6.25](../respuestas/cap06-capacitores-e-inductores.md#p6-25), [6.26](../respuestas/cap06-capacitores-e-inductores.md#p6-26), [6.32](../respuestas/cap06-capacitores-e-inductores.md#p6-32) | 6.14 a 6.33 |
| 6.4 Inductores | [6.34](../respuestas/cap06-capacitores-e-inductores.md#p6-34), [6.39](../respuestas/cap06-capacitores-e-inductores.md#p6-39), [6.42](../respuestas/cap06-capacitores-e-inductores.md#p6-42), [6.46](../respuestas/cap06-capacitores-e-inductores.md#p6-46) | 6.34 a 6.48 |
| 6.5 Inductores en serie y en paralelo | [6.50](../respuestas/cap06-capacitores-e-inductores.md#p6-50), [6.53](../respuestas/cap06-capacitores-e-inductores.md#p6-53), [6.59](../respuestas/cap06-capacitores-e-inductores.md#p6-59), [6.62](../respuestas/cap06-capacitores-e-inductores.md#p6-62) | 6.49 a 6.66 |
| 6.6 Aplicaciones | [6.67](../respuestas/cap06-capacitores-e-inductores.md#p6-67), [6.68](../respuestas/cap06-capacitores-e-inductores.md#p6-68), [6.74](../respuestas/cap06-capacitores-e-inductores.md#p6-74), [6.78](../respuestas/cap06-capacitores-e-inductores.md#p6-78) | 6.67 a 6.82 |
| Problemas de mayor extensión | [6.83](../respuestas/cap06-capacitores-e-inductores.md#p6-83), [6.86](../respuestas/cap06-capacitores-e-inductores.md#p6-86) | 6.83 a 6.86 |

El problema 6.25 pide demostrar la regla de reparto de tensión entre capacitores en serie de la sección 6.3, y el 6.59, su versión para inductores.
El 6.83 es un problema de diseño de un banco serie-paralelo con unidades de tensión nominal limitada, de la misma familia que el ejemplo propio 6.3, el banco de 33 kV.
El 6.68 pide el tiempo de saturación de un integrador con entrada constante, como la parte b) del ejemplo propio 6.7, la bobina de Rogowski, y el 6.64, con un interruptor que conmuta un inductor, adelanta el capítulo 7.
Los problemas de computadora analógica (6.78 a 6.81) se pueden verificar simulando el circuito en ngspice, como en el ejemplo 6.15.
Los problemas marcados con asterisco (6.28, 6.44, 6.57, 6.77) son los de mayor dificultad.
Las preguntas de repaso de las pp. 241–242 sirven como autoevaluación rápida.
