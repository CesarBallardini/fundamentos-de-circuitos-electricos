# Capítulo 12: Circuitos trifásicos

Hasta el capítulo 11 cada circuito tuvo una sola fuente senoidal o varias de la misma fase; las redes reales, en cambio, generan, transmiten y distribuyen la energía con **tres** tensiones de igual amplitud y frecuencia, desfasadas 120° entre sí.
El capítulo muestra que ese sistema, aunque tiene el triple de fuentes y de conductores, se resuelve con el mismo trabajo que un circuito monofásico mientras esté **balanceado** (también se dice equilibrado): basta analizar una fase y obtener las otras dos girando los fasores 120°.
Recorre las cuatro maneras de conectar fuente y carga (estrella o delta en cada extremo), calcula la potencia total, que resulta constante en el tiempo, trata los sistemas desbalanceados con las herramientas del capítulo 10 y cierra con la medición de potencia y la instalación domiciliaria.

Para el curso de optimización de topología de redes, éste es el capítulo que fija el modelo de todas las redes que siguen.
Un estudio de flujo de potencia trabaja con el **equivalente por fase** de la sección 12.3: cada barra tiene una sola tensión compleja, que es la tensión de fase de la red trifásica balanceada; cada línea es una impedancia por fase; cada carga es una potencia compleja que, sumada sobre las tres fases, vale $\sqrt{3}\,V_L I_L\angle\theta$.
Las tensiones nominales se dan como tensiones de línea (13.2 kV, 132 kV, 500 kV), y pasar de ellas a la tensión por fase con el factor $\sqrt{3}$ y el giro de 30° es un paso que aparece en cada cálculo.
Los desbalances (cargas monofásicas mal repartidas, un conductor abierto, un cortocircuito entre una fase y tierra) quedan fuera de ese modelo; la sección 12.8 los resuelve fase por fase, y estos apuntes agregan una introducción a las **componentes simétricas**, la herramienta con la que la ingeniería de potencia los trata.
Los ejemplos originales usan tensiones de la red argentina (220/380 V en baja tensión, 13.2 kV en media tensión, 50 Hz), citadas como valores de referencia; el libro usa los valores de Estados Unidos (120/208 V y 120/240 V, 60 Hz).

!!! note "Desde este capítulo los fasores son eficaces"
    En los capítulos 9 y 10 el módulo de un fasor era el valor de **pico**: $\mathbf{V} = V_m\angle\phi$ representaba $V_m\cos(\omega t + \phi)$.
    En este capítulo el libro cambia de convención, como es costumbre en la ingeniería de potencia: una nota al margen de la p. 507 avisa que, salvo indicación en contrario, las tensiones y corrientes se dan «en valores rms».
    Así, $V_p = |\mathbf{V}_{an}|$ es el valor eficaz, la senoide es $v_{an}(t) = \sqrt{2}\,V_p\cos(\omega t + \phi)$, y la potencia compleja de una fase es $\mathbf{S} = \mathbf{V}\mathbf{I}^*$, sin el factor $\tfrac12$ que llevaba con fasores de pico.
    Una red de «220 V» tiene una tensión de pico de $220\sqrt{2} = 311.1\,\text{V}$.
    La única parte del capítulo que vuelve al dominio del tiempo es la potencia instantánea de la sección 12.7, donde el factor $\sqrt{2}$ aparece explícito.
    Para las bases de los fasores y la impedancia, ver los [apuntes del capítulo 9](cap09-senoides-y-fasores.md).

```mermaid
flowchart LR
    A["12.2 Tensiones balanceadas<br/>secuencia abc o acb"] --> B["12.3 Y-Y<br/>equivalente por fase"]
    B --> C["12.4 Y-Δ<br/>ZY = ZΔ/3"]
    B --> D["12.5 Δ-Δ"]
    B --> E["12.6 Δ-Y<br/>fuente Δ → fuente Y"]
    C --> F["12.7 Potencia<br/>S = √3 VL IL ∠θ"]
    D --> F
    E --> F
    F --> G["12.10 Medición:<br/>dos y tres wattímetros"]
    A --> H["12.8 Desbalanceados:<br/>mallas, nodos, neutro"]
    H --> I["Más allá del libro:<br/>componentes simétricas"]
    H --> J["12.9 PSpice"]
```

## Objetivos

Al terminar el capítulo se puede:

- reconocer un conjunto de tensiones trifásicas balanceadas y decir su secuencia de fases;
- distinguir tensión de fase y tensión de línea, corriente de fase y corriente de línea, y pasar de unas a otras en cada conexión (factor $\sqrt{3}$ y giro de 30°);
- reducir cualquier sistema balanceado (Y-Y, Y-Δ, Δ-Δ, Δ-Y) a su circuito monofásico equivalente y reconstruir las tres fases a partir de una;
- calcular la potencia activa, reactiva, aparente y compleja de una carga trifásica balanceada, y explicar por qué la potencia instantánea total es constante;
- dimensionar un banco de capacitores trifásico en delta o en estrella para corregir el factor de potencia;
- resolver un sistema desbalanceado por mallas o por nodos, con y sin neutro, y calcular la corriente de neutro o el corrimiento del neutro;
- descomponer un conjunto de fasores desbalanceado en componentes simétricas (cero, positiva y negativa);
- simular un sistema trifásico en SPICE, incluida una fuente en delta;
- medir la potencia trifásica con tres o con dos wattímetros, y deducir de las dos lecturas la potencia reactiva y el factor de potencia;
- describir la instalación domiciliaria monofásica de tres conductores y el papel del neutro y de la tierra de protección.

## 12.1 Introducción

### Monofásico, bifásico y trifásico

Un sistema **monofásico** de dos conductores lleva una fuente a una carga por un par de conductores (figura 12.1a del libro).
El monofásico de **tres conductores** (figura 12.1b) tiene dos fuentes iguales en serie, con el punto medio como neutro: entre cada vivo y el neutro hay $V_p$, y entre los dos vivos, $2V_p$.
Es el sistema domiciliario de Estados Unidos (120 V entre vivo y neutro, 240 V entre vivos), que vuelve en la sección 12.10.2.

Un sistema es **polifásico** si sus fuentes tienen la misma frecuencia y fases distintas.
El **bifásico** (figura 12.2) usa dos tensiones a 90°, generadas por dos bobinas perpendiculares; el **trifásico** (figura 12.3), tres tensiones a 120°, y en su forma de cuatro conductores lleva tres líneas y un neutro.

### Por qué trifásico

El libro da tres motivos:

- **casi toda la energía se genera y distribuye así**, a 50 Hz ($\omega = 314\,\text{rad/s}$) o 60 Hz ($\omega = 377\,\text{rad/s}$); las cargas monofásicas toman una fase del sistema trifásico, y si un proceso necesita más fases (el libro menciona 48 en la fundición de aluminio), se obtienen con transformadores a partir de las tres;
- **la potencia instantánea total puede ser constante** (sección 12.7): un generador o un motor trifásico recibe un par constante en vez de uno pulsante, y vibra menos;
- **para la misma potencia y la misma tensión de línea, necesita menos conductor** que un sistema monofásico (sección 12.7, ecuación 12.58).

*Libro: sección 12.1, figuras 12.1–12.3, pp. 504–505.*

## 12.2 Tensiones trifásicas balanceadas

### El generador trifásico

El generador (o alternador) de la figura 12.4 del libro tiene un **rotor**, un imán (en la práctica, un electroimán alimentado con cd) que gira, y un **estator** fijo con tres bobinas, $a$-$a'$, $b$-$b'$ y $c$-$c'$, separadas 120° en el espacio.
El campo del rotor barre las tres bobinas una tras otra, de modo que las tres tensiones inducidas tienen la misma amplitud y la misma frecuencia, pero cada una llega a su máximo un tercio de vuelta después que la anterior: están desfasadas 120° en el tiempo (figura 12.5).
Cada bobina es por sí sola una fuente monofásica, y por eso el mismo generador alimenta cargas monofásicas y trifásicas.

Las tres fuentes se pueden conectar en **estrella** (Y), con un extremo de cada bobina unido en el **neutro** $n$, o en **delta** (Δ, también llamada conexión en triángulo), con las tres bobinas en un lazo cerrado (figura 12.6).
Las fuentes trifásicas de corriente son poco frecuentes; en todo el capítulo las fuentes son de tensión.

### Tensiones balanceadas y secuencia de fases

En la estrella, $\mathbf{V}_{an}$, $\mathbf{V}_{bn}$ y $\mathbf{V}_{cn}$, medidas de cada línea al neutro, son las **tensiones de fase**.
Están **balanceadas** si tienen el mismo módulo y están separadas 120°, lo que implica

$$
\mathbf{V}_{an} + \mathbf{V}_{bn} + \mathbf{V}_{cn} = 0
\tag{12.1}
$$

$$
|\mathbf{V}_{an}| = |\mathbf{V}_{bn}| = |\mathbf{V}_{cn}|
\tag{12.2}
$$

Con 120° de separación quedan dos órdenes posibles.
En la **secuencia abc** o **positiva** (figura 12.7a),

$$
\mathbf{V}_{an} = V_p\angle 0^\circ,
\qquad
\mathbf{V}_{bn} = V_p\angle{-120^\circ},
\qquad
\mathbf{V}_{cn} = V_p\angle{-240^\circ} = V_p\angle +120^\circ
\tag{12.3}
$$

donde $V_p$ es el valor eficaz de la tensión de fase: $\mathbf{V}_{an}$ adelanta a $\mathbf{V}_{bn}$, que adelanta a $\mathbf{V}_{cn}$.
En la **secuencia acb** o **negativa** (figura 12.7b) se intercambian los papeles de $b$ y $c$:

$$
\mathbf{V}_{an} = V_p\angle 0^\circ,
\qquad
\mathbf{V}_{cn} = V_p\angle{-120^\circ},
\qquad
\mathbf{V}_{bn} = V_p\angle{-240^\circ} = V_p\angle +120^\circ
\tag{12.4}
$$

Que las tres sumen cero se comprueba sumando las partes reales e imaginarias:

$$
V_p\angle 0^\circ + V_p\angle{-120^\circ} + V_p\angle 120^\circ = V_p\,(1 - 0.5 - j0.866 - 0.5 + j0.866) = 0
\tag{12.5}
$$

Gráficamente, los tres fasores forman un triángulo equilátero cerrado si se los pone uno a continuación del otro.

La **secuencia de fases** indica en qué orden pasan por su máximo las tensiones de fase.
En el diagrama fasorial, con los fasores girando en sentido antihorario, es el orden en que cruzan una recta fija: en la secuencia positiva pasan $a, b, c, a, b, c, \dots$, y por eso $abc$, $bca$ y $cab$ son la misma secuencia.
En el generador de la figura 12.4, la secuencia positiva corresponde al rotor girando en sentido antihorario y la negativa al sentido contrario.

!!! tip "La secuencia se invierte intercambiando dos conductores"
    Si se cruzan dos líneas cualesquiera entre la fuente y la carga, la carga ve la secuencia opuesta.
    Un motor trifásico gira en el sentido que le impone la secuencia, y la manera práctica de invertir su giro es intercambiar dos de sus tres conexiones.
    Por eso la secuencia de fases se verifica (con un secuencímetro) antes de conectar un motor o de poner en paralelo un generador con la red.

### Cargas en estrella y en delta

Una carga trifásica también se conecta en estrella (figura 12.8a: tres impedancias unidas en un nodo neutro $N$, que puede o no estar conectado al neutro de la fuente) o en delta (figura 12.8b: tres impedancias en lazo, sin neutro posible).
La carga está **balanceada** si las tres impedancias de fase son iguales en módulo y en ángulo:

$$
\mathbf{Z}_1 = \mathbf{Z}_2 = \mathbf{Z}_3 = \mathbf{Z}_Y
\tag{12.6}
$$

$$
\mathbf{Z}_a = \mathbf{Z}_b = \mathbf{Z}_c = \mathbf{Z}_\Delta
\tag{12.7}
$$

y, por la transformación estrella-delta del capítulo 9 (ecuación 9.69),

$$
\mathbf{Z}_\Delta = 3\mathbf{Z}_Y
\qquad\text{o}\qquad
\mathbf{Z}_Y = \tfrac13\mathbf{Z}_\Delta
\tag{12.8}
$$

Una delta balanceada se puede reemplazar siempre por una estrella balanceada con un tercio de la impedancia por rama, y al revés.

Combinando fuente y carga hay cuatro conexiones: **Y-Y**, **Y-Δ**, **Δ-Δ** y **Δ-Y** (la primera letra es la fuente).
En la práctica predominan las fuentes en estrella (un generador o el secundario de un transformador en estrella, con el neutro accesible) y las cargas en delta, por dos razones que da el libro:

- en una carga en delta cada rama está entre dos líneas, y se agrega o se quita una carga en una fase sin necesidad de llegar a un neutro;
- en una fuente en delta, si las tres tensiones no suman exactamente cero, la diferencia hace circular una corriente por el lazo de la delta, que sólo limitan las impedancias internas de las bobinas.

### Ejemplo 12.1 del libro: la secuencia de tres senoides

Se pide la secuencia de fases de tres tensiones de 200 V de amplitud cuyas fases son 10° ($v_{an}$), −230° ($v_{bn}$) y −110° ($v_{cn}$) (p. 508).
El ejemplo no tiene circuito: se resuelve con los ángulos.

**Planteo.**
La secuencia es el orden en que las tres tensiones llegan a su máximo.
Una senoide $V_m\cos(\omega t + \phi)$ tiene su máximo cuando $\omega t = -\phi$, de modo que llega primero la de mayor ángulo de fase.
Para comparar los tres ángulos hay que llevarlos antes a un mismo intervalo, por ejemplo entre −180° y 180°, sumando o restando 360°.

**Ecuaciones.**
Los fasores son

$$
\mathbf{V}_{an} = 200\angle 10^\circ\,\text{V},
\qquad
\mathbf{V}_{bn} = 200\angle{-230^\circ} = 200\angle 130^\circ\,\text{V},
\qquad
\mathbf{V}_{cn} = 200\angle{-110^\circ}\,\text{V}
$$

y las diferencias de fase entre ellos, tomadas siempre de la que adelanta a la que atrasa,

$$
\angle\mathbf{V}_{an} - \angle\mathbf{V}_{cn} = 10^\circ - (-110^\circ) = 120^\circ,
\qquad
\angle\mathbf{V}_{cn} - \angle\mathbf{V}_{bn} = -110^\circ - 130^\circ = -240^\circ = 120^\circ
$$

**Solución.**
$\mathbf{V}_{an}$ adelanta 120° a $\mathbf{V}_{cn}$, y $\mathbf{V}_{cn}$ adelanta 120° a $\mathbf{V}_{bn}$: los máximos se suceden en el orden $a$, $c$, $b$, y la secuencia es **acb** (negativa).
Es la forma de la ecuación (12.4) con todo el conjunto girado 10°.

**Verificación.**
Los instantes de máximo, expresados como ángulo $\omega t$ dentro de un período, son $-(-110^\circ) = 110^\circ$ para $v_{cn}$, $-130^\circ + 360^\circ = 230^\circ$ para $v_{bn}$ y $-10^\circ + 360^\circ = 350^\circ$ para $v_{an}$: están separados 120° y, leídos en forma cíclica a partir de $a$, dan $a$, $c$, $b$.
El conjunto es además balanceado: los tres módulos son iguales y la suma de los fasores, $(196.96 + j34.73) + (-128.56 + j153.21) + (-68.40 - j187.94)$, es nula.
Sin normalizar el ángulo de $\mathbf{V}_{bn}$, la comparación directa de 10° con −230° da que $\mathbf{V}_{an}$ adelanta 240° a $\mathbf{V}_{bn}$, que es lo mismo que atrasarla 120°; sólo la segunda forma permite leer el orden.

??? example "Código del ejemplo 12.1"

    === "Python"

        ```python title="ejemplo_12_1.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_1.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_1.m"
        ```

#### Problema de práctica 12.1: las otras dos tensiones de fase

Se da $\mathbf{V}_{bn} = 110\angle 30^\circ$ V en secuencia positiva (abc) y se piden $\mathbf{V}_{an}$ y $\mathbf{V}_{cn}$ (p. 508).
Respuesta del libro: $\mathbf{V}_{an} = 110\angle 150^\circ$ V y $\mathbf{V}_{cn} = 110\angle{-90^\circ}$ V.
El problema no tiene circuito: se resuelve con los ángulos, como el ejemplo 12.1.

*Planteo.*
En secuencia abc las tensiones llegan a su máximo en el orden $a$, $b$, $c$, separadas 120°: $\mathbf{V}_{an}$ adelanta 120° a $\mathbf{V}_{bn}$, y $\mathbf{V}_{cn}$ atrasa 120° respecto de $\mathbf{V}_{bn}$.
Las tres tensiones de un conjunto balanceado tienen el mismo módulo, 110 V.

*Ecuaciones.*

$$
\mathbf{V}_{an} = \mathbf{V}_{bn}\angle 120^\circ,
\qquad
\mathbf{V}_{cn} = \mathbf{V}_{bn}\angle{-120^\circ}
$$

*Solución.*

$$
\mathbf{V}_{an} = 110\angle(30^\circ + 120^\circ) = 110\angle 150^\circ\,\text{V},
\qquad
\mathbf{V}_{cn} = 110\angle(30^\circ - 120^\circ) = 110\angle{-90^\circ}\,\text{V}
$$

*Verificación.*
Leídos de mayor a menor ángulo, 150° ($a$), 30° ($b$) y −90° ($c$), los fasores se suceden cada 120° en el orden $a$, $b$, $c$: la secuencia es la positiva.
En forma rectangular, $(-95.263 + j55) + (95.263 + j55) + (0 - j110) = 0$: el conjunto es balanceado.

??? example "Código del problema de práctica 12.1"

    === "Python"

        ```python title="problema_de_practica_12_1.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_1.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_1.m"
        ```

*Libro: sección 12.2, ecuaciones (12.1)–(12.8), figuras 12.4–12.8, ejemplo 12.1, pp. 505–508.*

## 12.3 Conexión estrella-estrella balanceada

El libro empieza por el sistema Y-Y porque todo sistema balanceado se puede llevar a él (transformando las deltas en estrellas), y entonces resolver el Y-Y es resolver todos.

### Las impedancias de cada fase

En el sistema Y-Y de cuatro conductores de la figura 12.9, cada fase tiene en serie la impedancia interna del devanado del generador $\mathbf{Z}_s$, la de la línea $\mathbf{Z}_\ell$ y la de la carga $\mathbf{Z}_L$; el neutro tiene su propia impedancia $\mathbf{Z}_n$.
La impedancia total por fase es

$$
\mathbf{Z}_Y = \mathbf{Z}_s + \mathbf{Z}_\ell + \mathbf{Z}_L
\tag{12.9}
$$

y, cuando no se dan $\mathbf{Z}_s$ ni $\mathbf{Z}_\ell$, se toma $\mathbf{Z}_Y = \mathbf{Z}_L$.
Agrupadas las impedancias, queda el circuito de la figura 12.10 del libro: tres fuentes en estrella, tres impedancias $\mathbf{Z}_Y$ en estrella y el neutro.

![Figura 12.9: fuente en estrella con las tensiones Van, Vbn y Vcn unidas en el neutro n, cada una con su impedancia interna Zs; tres impedancias de línea Zℓ llevan los terminales a, b y c a los terminales A, B y C de una carga en estrella con tres impedancias ZL unidas en el neutro N; una impedancia Zn une n con N.](img/cap12/fig-12-09.png)

### Tensiones de fase y tensiones de línea

Con secuencia positiva, las tensiones de fase (o tensiones línea-neutro) son

$$
\mathbf{V}_{an} = V_p\angle 0^\circ,
\qquad
\mathbf{V}_{bn} = V_p\angle{-120^\circ},
\qquad
\mathbf{V}_{cn} = V_p\angle +120^\circ
\tag{12.10}
$$

Las **tensiones de línea** (o línea-línea) son diferencias de tensiones de fase.
Recorriendo de $a$ a $b$ a través del neutro,

$$
\mathbf{V}_{ab} = \mathbf{V}_{an} + \mathbf{V}_{nb} = \mathbf{V}_{an} - \mathbf{V}_{bn} = V_p\angle 0^\circ - V_p\angle{-120^\circ} = V_p\left(1 + \frac12 + j\frac{\sqrt3}{2}\right) = \sqrt3\,V_p\angle 30^\circ
\tag{12.11a}
$$

$$
\mathbf{V}_{bc} = \mathbf{V}_{bn} - \mathbf{V}_{cn} = \sqrt3\,V_p\angle{-90^\circ}
\tag{12.11b}
$$

$$
\mathbf{V}_{ca} = \mathbf{V}_{cn} - \mathbf{V}_{an} = \sqrt3\,V_p\angle{-210^\circ}
\tag{12.11c}
$$

!!! warning "Errata del libro"
    (12.11a), p. 510, dice $\mathbf{V}_{bc} = \mathbf{V}_{an} + \mathbf{V}_{nb} = \dots$; debe decir $\mathbf{V}_{ab}$ en el primer miembro, porque la expresión que sigue es $\mathbf{V}_{an} - \mathbf{V}_{bn}$, la tensión entre $a$ y $b$, y su resultado $\sqrt3\,V_p\angle 30^\circ$ es el de $\mathbf{V}_{ab}$.

Cada paso de (12.11a) tiene su razón.
El primero es la LTK: la tensión entre $a$ y $b$ es la suma de las tensiones del camino $a \to n \to b$.
El segundo usa que invertir los subíndices cambia el signo, $\mathbf{V}_{nb} = -\mathbf{V}_{bn}$.
El tercero pasa a forma rectangular, $1\angle{-120^\circ} = -\tfrac12 - j\tfrac{\sqrt3}{2}$, y resta.
El último vuelve a forma polar: el módulo de $\tfrac32 + j\tfrac{\sqrt3}{2}$ es $\sqrt{\tfrac94 + \tfrac34} = \sqrt3$ y su ángulo, $\tan^{-1}(1/\sqrt3) = 30^\circ$.
Las otras dos se obtienen igual, o girando el resultado, porque restar dos fasores girados 120° da la resta girada 120°:

$$
\mathbf{V}_{bc} = V_p\left[\left(-\frac12 - j\frac{\sqrt3}{2}\right) - \left(-\frac12 + j\frac{\sqrt3}{2}\right)\right] = -j\sqrt3\,V_p,
\qquad
\mathbf{V}_{ca} = V_p\left[\left(-\frac12 + j\frac{\sqrt3}{2}\right) - 1\right] = V_p\left(-\frac32 + j\frac{\sqrt3}{2}\right)
$$

El ángulo de $\mathbf{V}_{ca}$ es 150°, que el libro escribe −210°; las dos formas nombran el mismo fasor.

El módulo de las tensiones de línea, $V_L$, es $\sqrt3$ veces el de las de fase, $V_p$:

$$
V_L = \sqrt3\,V_p
\tag{12.12}
$$

$$
V_p = |\mathbf{V}_{an}| = |\mathbf{V}_{bn}| = |\mathbf{V}_{cn}|
\tag{12.13}
$$

$$
V_L = |\mathbf{V}_{ab}| = |\mathbf{V}_{bc}| = |\mathbf{V}_{ca}|
\tag{12.14}
$$

y, en secuencia positiva, cada tensión de línea **adelanta 30°** a la tensión de fase de su primer subíndice ($\mathbf{V}_{ab}$ a $\mathbf{V}_{an}$, $\mathbf{V}_{bc}$ a $\mathbf{V}_{bn}$, $\mathbf{V}_{ca}$ a $\mathbf{V}_{cn}$).
Las tres tensiones de línea forman a su vez un conjunto balanceado de la misma secuencia, y también suman cero (figura 12.11 del libro).
De ahí se obtienen los pares de tensiones nominales, que aquí se citan como valores de referencia: 220/380 V en la red argentina ($220\sqrt3 = 381$, que se redondea a 380), 120/208 V en la de Estados Unidos, 7.62/13.2 kV en media tensión.

![Gráfica propia: diagrama fasorial de una red de 220/380 V en secuencia abc. Las tensiones de fase Van, Vbn y Vcn, de 220 V, salen del origen a 0°, −120° y 120°. Las tensiones de línea Vab, Vbc y Vca, de 381.1 V, forman un triángulo equilátero que une las puntas de las tensiones de fase; trasladadas al origen quedan a 30°, −90° y 150°. Un arco marca los 30° entre Van y Vab.](img/cap12/grafica-fasores-fase-linea.png)

!!! warning "En secuencia negativa el giro es el opuesto"
    Con secuencia acb, $\mathbf{V}_{bn} = V_p\angle 120^\circ$ y $\mathbf{V}_{ab} = \mathbf{V}_{an} - \mathbf{V}_{bn} = \sqrt3\,V_p\angle{-30^\circ}$: la tensión de línea **atrasa** 30° respecto de la de fase.
    El módulo sigue siendo $\sqrt3\,V_p$; lo que cambia de signo es el ángulo.
    Lo mismo vale para las relaciones entre corrientes de fase y de línea de la delta (sección 12.4) y para la tabla 12.1, que el libro escribe sólo para la secuencia positiva.

### Corrientes de línea y corriente de neutro

La LTK en cada fase de la figura 12.10 da las **corrientes de línea**:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y},
\qquad
\mathbf{I}_b = \frac{\mathbf{V}_{bn}}{\mathbf{Z}_Y} = \frac{\mathbf{V}_{an}\angle{-120^\circ}}{\mathbf{Z}_Y} = \mathbf{I}_a\angle{-120^\circ},
\qquad
\mathbf{I}_c = \frac{\mathbf{V}_{cn}}{\mathbf{Z}_Y} = \mathbf{I}_a\angle{-240^\circ}
\tag{12.15}
$$

La segunda igualdad de cada una usa que la impedancia es la misma en las tres fases: dividir por el mismo $\mathbf{Z}_Y = Z\angle\theta$ atrasa las tres tensiones el mismo ángulo $\theta$ y conserva los 120° que las separan.
Las tres corrientes tienen el mismo módulo $V_p/Z$ y están a 120°, de modo que suman cero por el mismo cálculo de la ecuación (12.5),

$$
\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = 0
\tag{12.16}
$$

y por el neutro no circula corriente, cualquiera sea su impedancia:

$$
\mathbf{I}_n = -(\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c) = 0
\tag{12.17a}
$$

$$
\mathbf{V}_{nN} = \mathbf{Z}_n\mathbf{I}_n = 0
\tag{12.17b}
$$

El neutro de la carga queda al mismo potencial que el de la fuente, y el conductor de neutro se puede quitar sin que cambie nada.
Las líneas de transmisión largas aprovechan esto: llevan sólo tres conductores (o múltiplos de tres, en las líneas de varios circuitos), y la tierra sirve de retorno para la pequeña parte que no se cancela; los neutros se ponen a tierra en los puntos críticos por seguridad.

Conviene fijar los nombres: la **corriente de línea** es la que circula por cada conductor de línea, y la **corriente de fase**, la que circula por cada fase de la fuente o de la carga.
En la estrella son la misma corriente.
Las corrientes de línea se escriben con un solo subíndice ($\mathbf{I}_a$) y se suponen dirigidas de la fuente a la carga.

### El equivalente por fase

Como las tres fases son copias desfasadas, basta resolver una.
El **circuito monofásico equivalente** de la figura 12.12 del libro es la fuente $\mathbf{V}_{an}$ en serie con $\mathbf{Z}_Y$, con el neutro como retorno, y da

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y}
\tag{12.18}
$$

Las otras dos corrientes se obtienen girando $\mathbf{I}_a$ −120° y +120° (en secuencia positiva).
El método vale aunque el sistema no tenga neutro: el conductor de retorno del equivalente es ficticio, y representa la igualdad de potencial entre $n$ y $N$ de la ecuación (12.17b).

!!! note "El equivalente por fase es el modelo de un flujo de potencia"
    Un programa de flujo de potencia resuelve este circuito, con una red de muchas barras en lugar de una sola fuente y una sola carga.
    Cada tensión de barra es una tensión de fase; cada línea, una impedancia serie por fase (más, en las líneas largas, las admitancias en derivación); cada carga, la potencia de una fase o, lo que es igual, un tercio de la potencia trifásica.
    Lo que el modelo supone es lo que supone esta sección: fuentes balanceadas, cargas balanceadas y líneas iguales en las tres fases (en una línea real, transpuesta).

### Ejemplo 12.2 del libro: un Y-Y de tres conductores con impedancia de línea

Cada fase de la figura 12.13 tiene una fuente de 110 V eficaces, una línea de $5 - j2\,\Omega$ y una carga de $10 + j8\,\Omega$, en secuencia positiva y sin neutro; se piden las corrientes de línea (pp. 511–512).

![Figura 12.13: fuente en estrella con 110∠0° V en la fase a, 110∠−120° V en la b y 110∠−240° V en la c; cada terminal a, b, c pasa por una impedancia de línea de 5 − j2 Ω hasta los terminales A, B, C, y cada uno de éstos llega por una impedancia de 10 + j8 Ω a un nodo común; no hay conductor de neutro.](img/cap12/fig-12-13.png)

**Planteo.**
Las tres fuentes tienen el mismo módulo y están a 120°, y las tres fases tienen las mismas impedancias: el sistema está balanceado.
Aunque no tiene neutro, el equivalente por fase vale, porque el nodo común de la carga queda al potencial del neutro de la fuente.
Se resuelve la fase $a$, con $\mathbf{V}_{an} = 110\angle 0^\circ$ V de referencia y la corriente $\mathbf{I}_a$ dirigida de la fuente a la carga; la fuente de la fase $c$, rotulada −240°, está a +120°.

**Ecuaciones.**
En el circuito de la fase $a$ (fuente, línea, carga y retorno ficticio por el neutro) la LTK da

$$
-\mathbf{V}_{an} + (5 - j2)\,\mathbf{I}_a + (10 + j8)\,\mathbf{I}_a = 0
$$

La línea y la carga llevan la misma corriente, de modo que están en serie y la impedancia total de la fase es su suma:

$$
\mathbf{Z}_Y = (5 - j2) + (10 + j8) = 15 + j6 = 16.155\angle 21.80^\circ\,\Omega
$$

El módulo es $\sqrt{15^2 + 6^2} = \sqrt{261}$ y el ángulo, $\tan^{-1}(6/15)$.

**Solución.**
Dividir dos fasores es dividir los módulos y restar los ángulos:

$$
\mathbf{I}_a = \frac{110\angle 0^\circ}{16.155\angle 21.80^\circ} = 6.809\angle{-21.80^\circ}\,\text{A}
$$

La corriente atrasa porque la impedancia total es inductiva: la reactancia de la carga ($+8\,\Omega$) supera a la de la línea ($-2\,\Omega$).
Las otras dos corrientes se obtienen restando y sumando 120° al ángulo, en secuencia positiva:

$$
\mathbf{I}_b = 6.809\angle{-141.80^\circ}\,\text{A},
\qquad
\mathbf{I}_c = 6.809\angle 98.20^\circ\,\text{A}
$$

El libro escribe $\mathbf{I}_c$ primero como $6.81\angle{-261.8^\circ}$ A, que es el mismo fasor: $-261.8^\circ + 360^\circ = 98.2^\circ$.

**Lo que el ejemplo no pregunta.**
La tensión que queda en cada fase de la carga es $\mathbf{V}_{AN} = \mathbf{I}_a(10 + j8) = 87.20\angle 16.86^\circ\,\text{V}$: de los 110 V de la fuente llegan 87.2 V, y la tensión de línea en la carga es $\sqrt3 \cdot 87.20 = 151.0\,\text{V}$ en lugar de 190.5 V.
La línea de este ejemplo no es realista (su resistencia es la mitad de la de la carga), pero muestra que las impedancias en serie se suman como números complejos y no por sus módulos: con una línea capacitiva y una carga inductiva, el módulo de $\mathbf{Z}_Y$ (16.16 Ω) es menor que la suma de los módulos de la carga (12.81 Ω) y de la línea (5.39 Ω), 18.20 Ω.

**Verificación.**
Las tensiones de la fase $a$ cierran la LTK: la caída en la línea es $\mathbf{I}_a(5 - j2) = 26.55 - j25.29$ V y la tensión de la carga, $83.45 + j25.29$ V; suman $110 + j0$ V, la tensión de la fuente.
En rectangulares, $\mathbf{I}_a = 6.32 - j2.53$, $\mathbf{I}_b = -5.35 - j4.21$ e $\mathbf{I}_c = -0.97 + j6.74$ A, cuya suma es nula: la LCK en el nodo común de la carga se cumple sin conductor de neutro.
La LTK en el lazo que recorre las fases $a$ y $b$ completas, sin pasar por el equivalente por fase, también se cumple: $(\mathbf{I}_a - \mathbf{I}_b)\,\mathbf{Z}_Y = 165.00 + j95.26 = 190.53\angle 30^\circ$ V, que es $\mathbf{V}_{an} - \mathbf{V}_{bn}$.
En ngspice, con las tres fuentes de 110 V a 0°, −120° y 120°, y las impedancias realizadas a $\omega = 1\,\text{rad/s}$ ($f = 1/2\pi$ Hz, 8 H para $j8$ y 0.5 F para $-j2$), la corriente de cada fuente es 6.809 A a −21.80°, −141.80° y 98.20°, y la tensión del nodo común de la carga respecto del neutro de la fuente es nula (del orden de $10^{-14}$ V) aunque no haya conductor que los una.
El balance de potencia de este mismo circuito es el ejemplo 12.6 del libro (sección 12.7).

??? example "Código del ejemplo 12.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_2.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_2.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_2.m"
        ```

#### Problema de práctica 12.2: un Y-Y con impedancia interna, de línea y de carga

Un generador en estrella balanceado, con $0.4 + j0.3\,\Omega$ por fase, alimenta por una línea de $0.6 + j0.7\,\Omega$ por fase una carga en estrella de $24 + j19\,\Omega$ por fase; la secuencia es positiva y $\mathbf{V}_{an} = 120\angle 30^\circ$ V.
Se piden las tensiones de línea y las corrientes de línea (p. 512).
Respuesta del libro: a) $207.85\angle 60^\circ$, $207.85\angle{-60^\circ}$ y $207.85\angle{-180^\circ}$ V; b) $3.75\angle{-8.66^\circ}$, $3.75\angle{-128.66^\circ}$ y $3.75\angle{-111.34^\circ}$ A.

![Esquema propio del problema de práctica 12.2: a la izquierda, tres fuentes con el − en el neutro común n y el + hacia la derecha, de 120∠30° V en la fase a, 120∠−90° V en la b y 120∠150° V en la c; en cada fase siguen la impedancia interna del generador, 0.4 Ω en serie con j0.3 Ω, hasta el borne a, b o c; la línea, 0.6 Ω en serie con j0.7 Ω, con la corriente Ia, Ib o Ic hacia la derecha, hasta A, B o C; y la carga, 24 Ω en serie con j19 Ω, hasta el neutro común N de la carga, sin conductor de neutro.](img/cap12/esquema-practica-12-2.png)

*Planteo.*
Las fuentes tienen el mismo módulo y están a 120°, y las tres fases tienen las mismas impedancias: el sistema está balanceado, y el equivalente por fase vale aunque no haya neutro.
En la fase $a$ quedan en serie la impedancia interna $\mathbf{Z}_s$, la de línea $\mathbf{Z}_\ell$ y la de carga $\mathbf{Z}_L$, como en la ecuación (12.9).
Las tensiones de línea que pide el problema son las de la fuente, diferencias de las tensiones de fase: $\mathbf{V}_{ab} = \mathbf{V}_{an} - \mathbf{V}_{bn}$, y las otras dos giradas −120° y 120°.

*Ecuaciones.*

$$
\mathbf{V}_{ab} = \sqrt3\,\mathbf{V}_{an}\angle 30^\circ,
\qquad
\mathbf{Z}_Y = \mathbf{Z}_s + \mathbf{Z}_\ell + \mathbf{Z}_L,
\qquad
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y}
$$

*Solución.*
Las tensiones de línea, con $\sqrt3 \cdot 120 = 207.85$ V:

$$
\mathbf{V}_{ab} = 207.85\angle 60^\circ\,\text{V},
\qquad
\mathbf{V}_{bc} = 207.85\angle{-60^\circ}\,\text{V},
\qquad
\mathbf{V}_{ca} = 207.85\angle 180^\circ\,\text{V}
$$

La impedancia por fase es $\mathbf{Z}_Y = (0.4 + 0.6 + 24) + j(0.3 + 0.7 + 19) = 25 + j20 = 32.016\angle 38.66^\circ\,\Omega$, y

$$
\mathbf{I}_a = \frac{120\angle 30^\circ}{32.016\angle 38.66^\circ} = 3.748\angle{-8.66^\circ}\,\text{A},
\qquad
\mathbf{I}_b = 3.748\angle{-128.66^\circ}\,\text{A},
\qquad
\mathbf{I}_c = 3.748\angle 111.34^\circ\,\text{A}
$$

El libro redondea el módulo a 3.75 A.
Las tensiones de línea del libro son las de las fuentes ideales; en los bornes del generador, después de la caída en $\mathbf{Z}_s$, la tensión de fase es $\mathbf{V}_{an} - \mathbf{I}_a\mathbf{Z}_s = 118.13\angle 30.03^\circ$ V y la de línea, $204.60\angle 60.03^\circ$ V.

!!! warning "Errata del libro"
    Problema de práctica 12.2, p. 512, dice que la tercera corriente de línea es $3.75\angle{-111.34^\circ}$ A; debe decir $3.75\angle +111.34^\circ$ A, porque en secuencia positiva $\mathbf{I}_c = \mathbf{I}_a\angle 120^\circ$ con $\mathbf{I}_a = 3.75\angle{-8.66^\circ}$ A; con −111.34° las tres corrientes no sumarían cero.

*Verificación.*
La LTK en la fase $a$ cierra: las caídas en la impedancia interna ($1.651 + j0.886$ V), en la línea ($2.618 + j2.255$ V) y en la carga ($99.653 + j56.859$ V) suman $103.923 + j60.000$ V, que es $120\angle 30^\circ$ V.
En el lazo que recorre las fases $a$ y $b$ completas, $(\mathbf{I}_a - \mathbf{I}_b)\,\mathbf{Z}_Y = 207.85\angle 60^\circ$ V, la tensión de línea $\mathbf{V}_{ab}$, y las tres corrientes suman cero, como exige el nodo común de la carga sin neutro.
En ngspice, con las tres fuentes y las impedancias realizadas a $\omega = 1$ rad/s, las corrientes de línea son $3.748\angle{-8.66^\circ}$, $3.748\angle{-128.66^\circ}$ y $3.748\angle 111.34^\circ$ A.

??? example "Código del problema de práctica 12.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_2.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_2.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_2.m"
        ```

### Ejemplo propio 12.2: el equivalente por fase de un alimentador de 13.2 kV

Un alimentador de media tensión sale de una subestación cuya barra se mantiene en 13.2 kV de línea, 50 Hz, y recorre 8 km de línea aérea hasta una planta industrial.
Datos supuestos: la línea tiene $0.30 + j0.38\,\Omega/\text{km}$ por fase, y la planta se representa como una carga balanceada en estrella de impedancia constante, que a 13.2 kV tomaría 3 MVA con factor de potencia 0.9 inductivo.
Se piden la corriente de línea, la tensión en la planta, la caída de tensión, las pérdidas en la línea y el rendimiento de la transmisión.

![Esquema propio del equivalente por fase: la fuente Van de 7621.0∠0° V, con el + arriba, representa la barra de 13.2 kV y 50 Hz entre el terminal a y el neutro n; la corriente Ia recorre hacia la derecha la línea de 8 km, un resistor de 2.40 Ω en serie con una bobina de j3.04 Ω (datos supuestos), hasta el terminal A de la planta; la planta, de 3 MVA con fp 0.9 a 13.2 kV, es un resistor de 52.27 Ω en serie con una bobina de j25.32 Ω entre A y su neutro N, con la tensión VAN marcada + arriba y − abajo; un conductor inferior une N con n, el retorno del equivalente por fase.](img/cap12/esquema-alimentador.png)

**Planteo.**
Se trabaja con la fase $a$ y la tensión de fase de la barra como referencia:

$$
\mathbf{V}_{an} = \frac{13\,200}{\sqrt3}\angle 0^\circ = 7621.0\angle 0^\circ\,\text{V}
$$

La impedancia de la línea es $\mathbf{Z}_\ell = 8(0.30 + j0.38) = 2.40 + j3.04\,\Omega$ por fase.
Para la carga, cada fase toma un tercio de la potencia con la tensión de fase, $|\mathbf{Z}_Y| = V_p^2/(S/3) = V_L^2/S$:

$$
|\mathbf{Z}_Y| = \frac{(13.2\,\text{kV})^2}{3\,\text{MVA}} = 58.08\,\Omega,
\qquad
\theta = \cos^{-1}0.9 = 25.84^\circ,
\qquad
\mathbf{Z}_Y = 52.27 + j25.32\,\Omega
$$

**Solución.**
La impedancia total por fase es $54.67 + j28.36 = 61.59\angle 27.41^\circ\,\Omega$, y

$$
\mathbf{I}_a = \frac{7621.0\angle 0^\circ}{61.59\angle 27.41^\circ} = 123.74\angle{-27.41^\circ}\,\text{A}
$$

$$
\mathbf{V}_{AN} = \mathbf{I}_a\mathbf{Z}_Y = 7186.9\angle{-1.57^\circ}\,\text{V},
\qquad
V_L = \sqrt3 \cdot 7186.9 = 12\,448\,\text{V}
$$

La tensión en la planta es 5.70 % menor que la de la barra (6.04 % si se la refiere a la tensión de la planta).
La potencia que recibe la planta, la que entrega la barra y la que se pierde en la línea son

$$
\mathbf{S}_{\text{carga}} = 3\mathbf{V}_{AN}\mathbf{I}_a^* = 2401.2 + j1162.9\,\text{kVA},
\qquad
\mathbf{S}_{\text{barra}} = 3\mathbf{V}_{an}\mathbf{I}_a^* = 2511.4 + j1302.6\,\text{kVA}
$$

$$
P_\ell = 3|\mathbf{I}_a|^2 R_\ell = 3(123.74)^2(2.40) = 110.2\,\text{kW},
\qquad
Q_\ell = 3|\mathbf{I}_a|^2 X_\ell = 139.6\,\text{kvar}
$$

La transmisión tiene un rendimiento de $2401.2/2511.4 = 95.6\,\%$, y las pérdidas son el 4.6 % de la potencia útil.
La planta no recibe sus 3 MVA nominales sino 2.67 MVA, porque una impedancia constante toma una potencia proporcional al cuadrado de la tensión: $3(12\,448/13\,200)^2 = 2.67$.

**Verificación.**
La diferencia entre la potencia de la barra y la de la carga es exactamente la de la línea: con los valores sin redondear, $(2511.40 - 2401.16) + j(1302.58 - 1162.93) = 110.25 + j139.64\,\text{kVA}$, igual a $3|\mathbf{I}_a|^2\mathbf{Z}_\ell$.
En ngspice, con las fuentes de 7621.0 V, la línea como 2.4 Ω en serie con 9.677 mH y la carga como 52.27 Ω en serie con 80.58 mH, la corriente de cada fase es 123.74 A a −27.41°, la tensión de fase de la carga 7186.9 V a −1.57°, la de línea 12 448 V a 28.43°, y el neutro de la carga queda a potencial nulo.

??? example "Código del ejemplo propio 12.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/propio_12_2.cir"
        ```

    === "Python"

        ```python title="propio_12_2.py"
        --8<-- "src/course/apuntes/cap12/propio_12_2.py"
        ```

    === "Octave"

        ```matlab title="propio_12_2.m"
        --8<-- "src/course/apuntes/cap12/propio_12_2.m"
        ```

!!! tip "La caída de tensión aproximada: $(RP + XQ)/V^2$"
    Para una línea corta, la caída relativa se estima con las potencias trifásicas de la carga y su tensión de línea: $\Delta V/V \approx (R_\ell P + X_\ell Q)/V_L^2$.
    Aquí da $(2.40 \cdot 2401.2\,\text{k} + 3.04 \cdot 1162.9\,\text{k})/12\,448^2 = 6.00\,\%$, frente al 6.04 % exacto referido a la carga.
    La fórmula muestra por qué la potencia reactiva influye tanto en la tensión de una red: en las líneas aéreas $X$ suele ser del orden de $R$ o mayor (en transmisión, varias veces mayor), y reducir $Q$ con capacitores junto a la carga (ejemplo propio 12.4) eleva la tensión.

*Libro: sección 12.3, ecuaciones (12.9)–(12.18), figuras 12.9–12.13, ejemplo 12.2, pp. 509–512.*

## 12.4 Conexión estrella-delta balanceada

El sistema Y-Δ tiene la fuente en estrella y la carga en delta (figura 12.14); el libro lo considera quizá el más práctico, porque las fuentes suelen estar en estrella y las cargas en delta.
No hay neutro que unir: la delta no tiene ese nodo.

![Figura 12.14: fuente en estrella con Van, Vbn y Vcn unidas en n; las líneas a, b y c, con las corrientes Ia, Ib e Ic hacia la derecha, llegan a los vértices A, B y C de una carga en delta con tres impedancias ZΔ; las corrientes de fase IAB, IBC e ICA circulan por las ramas AB, BC y CA.](img/cap12/fig-12-14.png)

### Corrientes de fase

Con las tensiones de fase de la ecuación (12.19), iguales a las de la (12.10), las tensiones de línea son

$$
\mathbf{V}_{ab} = \sqrt3\,V_p\angle 30^\circ = \mathbf{V}_{AB},
\qquad
\mathbf{V}_{bc} = \sqrt3\,V_p\angle{-90^\circ} = \mathbf{V}_{BC},
\qquad
\mathbf{V}_{ca} = \sqrt3\,V_p\angle{-210^\circ} = \mathbf{V}_{CA}
\tag{12.20}
$$

!!! warning "Errata del libro"
    (12.20), p. 512, dice $\mathbf{V}_{ca} = \sqrt3\,V_p\angle{-150^\circ}$; debe decir $\sqrt3\,V_p\angle{-210^\circ}$, porque $\mathbf{V}_{ca} = \mathbf{V}_{cn} - \mathbf{V}_{an}$ está a $+150^\circ = -210^\circ$, como en (12.11c), y con −150° las tres tensiones de línea no sumarían cero.

Las letras mayúsculas nombran los vértices de la carga y las minúsculas los terminales de la fuente; sin impedancia de línea, $A$ y $a$ son el mismo nodo, y de ahí las igualdades $\mathbf{V}_{ab} = \mathbf{V}_{AB}$.
Cada rama de la delta tiene entonces aplicada una tensión de línea completa, y las **corrientes de fase** de la carga son

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{AB}}{\mathbf{Z}_\Delta},
\qquad
\mathbf{I}_{BC} = \frac{\mathbf{V}_{BC}}{\mathbf{Z}_\Delta},
\qquad
\mathbf{I}_{CA} = \frac{\mathbf{V}_{CA}}{\mathbf{Z}_\Delta}
\tag{12.21}
$$

de igual módulo y a 120° entre sí.
Lo mismo se obtiene de la LTK en el lazo $aABbna$: $-\mathbf{V}_{an} + \mathbf{Z}_\Delta\mathbf{I}_{AB} + \mathbf{V}_{bn} = 0$, es decir

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{an} - \mathbf{V}_{bn}}{\mathbf{Z}_\Delta} = \frac{\mathbf{V}_{ab}}{\mathbf{Z}_\Delta} = \frac{\mathbf{V}_{AB}}{\mathbf{Z}_\Delta}
\tag{12.22}
$$

que es la forma que sigue siendo válida cuando la carga no está balanceada.

### Corrientes de línea

La LCK en los vértices $A$, $B$ y $C$ da las corrientes de línea como diferencias de corrientes de fase:

$$
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA},
\qquad
\mathbf{I}_b = \mathbf{I}_{BC} - \mathbf{I}_{AB},
\qquad
\mathbf{I}_c = \mathbf{I}_{CA} - \mathbf{I}_{BC}
\tag{12.23}
$$

En el vértice $A$ entra la corriente de línea $\mathbf{I}_a$ y la de la rama $CA$, y sale la de la rama $AB$: $\mathbf{I}_a + \mathbf{I}_{CA} = \mathbf{I}_{AB}$; los otros dos vértices se escriben igual.
Sumadas, las tres ecuaciones (12.23) dan $\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = 0$ cualquiera sea la carga: una delta no tiene por dónde devolver corriente si no es por las líneas.
Las tres corrientes de fase siguen la secuencia de las tensiones que las producen, y la de la rama $CA$ es la de la rama $AB$ atrasada 240°.
Con $\mathbf{I}_{CA} = \mathbf{I}_{AB}\angle{-240^\circ}$,

$$
\mathbf{I}_a = \mathbf{I}_{AB}(1 - 1\angle{-240^\circ}) = \mathbf{I}_{AB}(1 + 0.5 - j0.866) = \mathbf{I}_{AB}\sqrt3\angle{-30^\circ}
\tag{12.24}
$$

Es el mismo cálculo que el de las tensiones de la estrella, con el signo del ángulo cambiado: el módulo de la corriente de línea es $\sqrt3$ veces el de la de fase, y en secuencia positiva la corriente de línea **atrasa 30°** respecto de la corriente de fase correspondiente (figura 12.15 del libro):

$$
I_L = \sqrt3\,I_p
\tag{12.25}
$$

$$
I_L = |\mathbf{I}_a| = |\mathbf{I}_b| = |\mathbf{I}_c|
\tag{12.26}
$$

$$
I_p = |\mathbf{I}_{AB}| = |\mathbf{I}_{BC}| = |\mathbf{I}_{CA}|
\tag{12.27}
$$

### Por fase, con la delta transformada

El camino más corto es reemplazar la delta por su estrella equivalente,

$$
\mathbf{Z}_Y = \frac{\mathbf{Z}_\Delta}{3}
\tag{12.28}
$$

y resolver el equivalente por fase de la figura 12.16 del libro: $\mathbf{I}_a = \mathbf{V}_{an}/(\mathbf{Z}_\Delta/3)$.
Así se obtienen sólo las corrientes de línea; las de fase de la delta se recuperan con la ecuación (12.25) y el adelanto de 30°.
Si además hay impedancia de línea, este camino es el único directo: la tensión sobre la delta ya no es la de la fuente, y en el equivalente por fase la línea queda en serie con $\mathbf{Z}_\Delta/3$.

### Ejemplo 12.3 del libro: una carga en delta, por los dos caminos

Una fuente en estrella de secuencia abc con $\mathbf{V}_{an} = 100\angle 10^\circ\,\text{V}$ alimenta una delta balanceada de $8 + j4\,\Omega$ por fase; se piden las corrientes de fase y de línea.
El libro no dibuja este circuito; el esquema es propio.

![Esquema propio del ejemplo 12.3: a la izquierda, tres fuentes con el − en el neutro común n y el + en los terminales a, b y c: Van = 100∠10° V, Vbn = 100∠−110° V y Vcn = 100∠130° V; las líneas a, b y c, con las corrientes Ia, Ib e Ic hacia la derecha, llegan a los vértices A, B y C de una delta dibujada en escalera: la rama AB (8 Ω en serie con j4 Ω) baja de A a B con la corriente IAB, la rama BC baja de B a C con IBC, y la rama CA sube por la derecha de C a A con ICA; las tres ramas son iguales.](img/cap12/esquema-ejemplo-12-3.png)

**Planteo.**
No hay impedancia de línea, de modo que los vértices $A$, $B$ y $C$ de la delta están a las tensiones de los terminales $a$, $b$ y $c$ de la fuente.
Las incógnitas son las tres corrientes de fase, con las referencias $A \to B$, $B \to C$ y $C \to A$, y las tres de línea, de la fuente a la carga.
Hay dos caminos: calcular primero las corrientes de las ramas con la tensión de línea y obtener de ellas las de línea, o reemplazar la delta por su estrella equivalente y obtener las de línea directamente.
Se siguen los dos y se comparan.

**Ecuaciones.**
Por la delta, la ley de Ohm en la rama $AB$ y la LCK en el vértice $A$:

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{AB}}{\mathbf{Z}_\Delta} = \frac{\mathbf{V}_{an}\sqrt3\angle 30^\circ}{\mathbf{Z}_\Delta},
\qquad
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA} = \mathbf{I}_{AB}\sqrt3\angle{-30^\circ}
$$

Por fase, la ecuación (12.18) con la estrella equivalente de la (12.28):

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_\Delta/3}
$$

Las dos expresiones de $\mathbf{I}_a$ son la misma: en la primera, los factores $\sqrt3\angle 30^\circ$ y $\sqrt3\angle{-30^\circ}$ se multiplican y dan 3.

**Solución por la delta.**
$\mathbf{Z}_\Delta = 8 + j4 = 8.944\angle 26.57^\circ\,\Omega$ y la tensión de línea es la de fase multiplicada por $\sqrt3\angle 30^\circ$:

$$
\mathbf{V}_{AB} = 100\sqrt3\angle 40^\circ = 173.2\angle 40^\circ\,\text{V},
\qquad
\mathbf{I}_{AB} = \frac{173.2\angle 40^\circ}{8.944\angle 26.57^\circ} = 19.36\angle 13.43^\circ\,\text{A}
$$

$$
\mathbf{I}_{BC} = 19.36\angle{-106.57^\circ}\,\text{A},
\qquad
\mathbf{I}_{CA} = 19.36\angle 133.43^\circ\,\text{A}
$$

$$
\mathbf{I}_a = \sqrt3 \cdot 19.36\angle(13.43^\circ - 30^\circ) = 33.54\angle{-16.57^\circ}\,\text{A},
\qquad
\mathbf{I}_b = 33.54\angle{-136.57^\circ},
\qquad
\mathbf{I}_c = 33.54\angle 103.43^\circ\,\text{A}
$$

Las corrientes de las ramas $BC$ y $CA$ son la de $AB$ girada −120° y +120°, y lo mismo vale para las de línea respecto de $\mathbf{I}_a$.
El módulo de la corriente de línea se calcula con la corriente de fase sin redondear, 19.365 A: $\sqrt3 \cdot 19.365 = 33.54$ A (el libro, que multiplica el valor redondeado 19.36, escribe 33.53 A por este camino y 33.54 A por fase).

**Solución por fase.**
Con $\mathbf{Z}_\Delta/3 = 2.667 + j1.333 = 2.981\angle 26.57^\circ\,\Omega$, $\mathbf{I}_a = 100\angle 10^\circ/2.981\angle 26.57^\circ = 33.54\angle{-16.57^\circ}\,\text{A}$, el mismo resultado sin pasar por la delta.
El ángulo de la corriente de línea respecto de la tensión de fase de la fuente es el de la impedancia, $10^\circ - (-16.57^\circ) = 26.57^\circ$, como en cualquier circuito monofásico.

**Verificación.**
La LCK en el vértice $A$ se comprueba en forma rectangular, sin usar el factor $\sqrt3\angle{-30^\circ}$: $\mathbf{I}_{AB} - \mathbf{I}_{CA} = (18.835 + j4.499) - (-13.314 + j14.062) = 32.149 - j9.563 = 33.54\angle{-16.57^\circ}$ A.
La potencia de las tres ramas de la delta, $3|\mathbf{I}_{AB}|^2\mathbf{Z}_\Delta = 3(19.365)^2(8 + j4) = 9000 + j4500\,\text{VA}$, es igual a la que entrega la fuente según el equivalente por fase, $3\mathbf{V}_{an}\mathbf{I}_a^* = 3(100\angle 10^\circ)(33.54\angle 16.57^\circ) = 9000 + j4500\,\text{VA}$.
En ngspice ($\omega = 1$, 4 H para $j4$), la corriente de la rama $AB$ es 19.365 A a 13.43° y la de la fuente de la fase $a$ es 33.54 A a −16.57°.

??? example "Código del ejemplo 12.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_3.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_3.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_3.m"
        ```

#### Problema de práctica 12.3: una delta con la tensión de línea dada

Una fuente en estrella balanceada, en secuencia abc, tiene la tensión de línea $\mathbf{V}_{AB} = 180\angle{-20^\circ}$ V y alimenta una carga en delta de $20\angle 40^\circ\,\Omega$ por rama; se piden las corrientes de fase y de línea (p. 514).
Respuesta del libro: $9\angle{-60^\circ}$, $9\angle{-180^\circ}$ y $9\angle 60^\circ$ A (de fase); $15.59\angle{-90^\circ}$, $15.59\angle{-150^\circ}$ y $15.59\angle 30^\circ$ A (de línea).

![Esquema propio del problema de práctica 12.3: a la izquierda, tres fuentes Van, Vbn y Vcn con el − en el neutro común n y el + en a, b y c; las líneas, sin impedancia, con las corrientes Ia, Ib e Ic hacia la derecha, llegan a los vértices A, B y C de una carga en delta con una impedancia de 20∠40° Ω en cada rama: AB y BC en una vertical, CA por la derecha; las corrientes de fase IAB, IBC e ICA circulan de A a B, de B a C y de C a A; una nota indica VAB = 180∠−20° V.](img/cap12/esquema-practica-12-3.png)

*Planteo.*
Como no hay impedancia de línea, cada rama de la delta tiene aplicada una tensión de línea, y la de $AB$ es el dato.
Las otras dos tensiones de línea son $\mathbf{V}_{BC} = \mathbf{V}_{AB}\angle{-120^\circ}$ y $\mathbf{V}_{CA} = \mathbf{V}_{AB}\angle 120^\circ$, en secuencia abc.
Las corrientes de línea salen de la LCK en los vértices, ecuación (12.23), o del equivalente por fase con la delta transformada en estrella, $\mathbf{Z}_Y = \mathbf{Z}_\Delta/3$.

*Ecuaciones.*

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{AB}}{\mathbf{Z}_\Delta},
\qquad
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA} = \sqrt3\,\mathbf{I}_{AB}\angle{-30^\circ}
$$

*Solución.*

$$
\mathbf{I}_{AB} = \frac{180\angle{-20^\circ}}{20\angle 40^\circ} = 9\angle{-60^\circ}\,\text{A},
\qquad
\mathbf{I}_{BC} = 9\angle 180^\circ\,\text{A},
\qquad
\mathbf{I}_{CA} = 9\angle 60^\circ\,\text{A}
$$

$$
\mathbf{I}_a = (4.5 - j7.794) - (4.5 + j7.794) = -j15.588 = 15.588\angle{-90^\circ}\,\text{A},
\qquad
\mathbf{I}_b = 15.588\angle 150^\circ\,\text{A},
\qquad
\mathbf{I}_c = 15.588\angle 30^\circ\,\text{A}
$$

El libro escribe 15.59 A, y $9\angle{-180^\circ}$ A, que es el mismo fasor que $9\angle 180^\circ$ A.

!!! warning "Errata del libro"
    Problema de práctica 12.3, p. 514, dice que la segunda corriente de línea es $15.59\angle{-150^\circ}$ A; debe decir $15.59\angle 150^\circ$ A, porque en secuencia abc $\mathbf{I}_b = \mathbf{I}_a\angle{-120^\circ}$ con $\mathbf{I}_a = 15.59\angle{-90^\circ}$ A; con −150° las tres corrientes no sumarían cero.

*Verificación.*
Por fase: la tensión de fase de la fuente es $\mathbf{V}_{an} = \mathbf{V}_{AB}/(\sqrt3\angle 30^\circ) = 103.92\angle{-50^\circ}$ V y la estrella equivalente, $\mathbf{Z}_Y = 6.667\angle 40^\circ\,\Omega$, de modo que $\mathbf{I}_a = 103.92\angle{-50^\circ}/6.667\angle 40^\circ = 15.588\angle{-90^\circ}$ A, el mismo valor.
La potencia compleja de la delta, $3\mathbf{V}_{AB}\mathbf{I}_{AB}^* = 4860\angle 40^\circ = 3723.0 + j3123.9$ VA, tiene el módulo $\sqrt3\,V_LI_L = \sqrt3\,(180)(15.588) = 4860$ VA.
En ngspice, con la fuente en estrella de 103.92 V a −50°, −170° y 70°, y cada rama como $15.3209\,\Omega$ en serie con $j12.8558\,\Omega$, las seis corrientes coinciden con las de arriba.

??? example "Código del problema de práctica 12.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_3.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_3.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_3.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_3.m"
        ```

*Libro: sección 12.4, ecuaciones (12.19)–(12.28), figuras 12.14–12.16, ejemplo 12.3, pp. 512–514.*

## 12.5 Conexión delta-delta balanceada

En el sistema Δ-Δ (figura 12.17) la fuente y la carga están en delta, y ninguna de las dos tiene neutro.

![Figura 12.17: fuente en delta con las tensiones Vab, Vbc y Vca en los lados del triángulo abc; las líneas a, b y c, con las corrientes Ia, Ib e Ic, llegan a los vértices A, B y C de una carga en delta con tres impedancias ZΔ, por las que circulan IAB, IBC e ICA.](img/cap12/fig-12-17.png)

En secuencia positiva, las tensiones de fase de la fuente en delta son

$$
\mathbf{V}_{ab} = V_p\angle 0^\circ,
\qquad
\mathbf{V}_{bc} = V_p\angle{-120^\circ},
\qquad
\mathbf{V}_{ca} = V_p\angle +120^\circ
\tag{12.29}
$$

!!! warning "Errata del libro"
    (12.29), p. 515, dice $\mathbf{V}_{ca} = \angle +120^\circ$; debe decir $\mathbf{V}_{ca} = V_p\angle +120^\circ$, porque las tres tensiones de una fuente balanceada tienen el mismo módulo $V_p$; falta el módulo, el ángulo es correcto.

En la delta cada bobina de la fuente está entre dos líneas, de modo que la tensión de fase de la fuente **es** una tensión de línea: $V_L = V_p$.
Sin impedancia de línea, la tensión de cada rama de la carga es la de la bobina de la fuente que está entre los mismos dos conductores:

$$
\mathbf{V}_{ab} = \mathbf{V}_{AB},
\qquad
\mathbf{V}_{bc} = \mathbf{V}_{BC},
\qquad
\mathbf{V}_{ca} = \mathbf{V}_{CA}
\tag{12.30}
$$

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{AB}}{\mathbf{Z}_\Delta} = \frac{\mathbf{V}_{ab}}{\mathbf{Z}_\Delta},
\qquad
\mathbf{I}_{BC} = \frac{\mathbf{V}_{BC}}{\mathbf{Z}_\Delta} = \frac{\mathbf{V}_{bc}}{\mathbf{Z}_\Delta},
\qquad
\mathbf{I}_{CA} = \frac{\mathbf{V}_{CA}}{\mathbf{Z}_\Delta} = \frac{\mathbf{V}_{ca}}{\mathbf{Z}_\Delta}
\tag{12.31}
$$

La carga es la misma delta de la sección anterior, así que valen sus relaciones entre corrientes:

$$
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA},
\qquad
\mathbf{I}_b = \mathbf{I}_{BC} - \mathbf{I}_{AB},
\qquad
\mathbf{I}_c = \mathbf{I}_{CA} - \mathbf{I}_{BC}
\tag{12.32}
$$

$$
I_L = \sqrt3\,I_p
\tag{12.33}
$$

con cada corriente de línea atrasada 30° respecto de su corriente de fase.
Si hay impedancias de línea, lo práctico es convertir la fuente y la carga en estrellas equivalentes ($\mathbf{Z}_Y = \mathbf{Z}_\Delta/3$ para la carga, y la conversión de la fuente de la sección siguiente) y resolver por fase.

### Ejemplo 12.4 del libro: una delta capacitiva alimentada por una fuente en delta

Un generador en delta de secuencia positiva, con $\mathbf{V}_{ab} = 330\angle 0^\circ$ V, alimenta una delta balanceada de $20 - j15\,\Omega$ por rama; se piden las corrientes de fase de la carga y las de línea (pp. 515–516).
El libro no dibuja el circuito; el esquema es propio.

![Esquema propio del ejemplo 12.4: una fuente en delta dibujada en escalera, con Vab = 330∠0° V entre a y b (+ en a), Vbc = 330∠−120° V entre b y c (+ en b) y Vca = 330∠120° V por la izquierda entre c y a (+ en c); las líneas a, b y c, con Ia, Ib e Ic hacia la derecha, llegan a los vértices A, B y C de una delta de tres ramas iguales de 20 Ω en serie con un capacitor de −j15 Ω: AB baja de A a B con IAB, BC baja de B a C con IBC y CA sube por la derecha de C a A con ICA.](img/cap12/esquema-ejemplo-12-4.png)

**Planteo.**
La fuente y la carga están en delta y no hay impedancia de línea: cada rama de la carga queda conectada entre los mismos dos conductores que una de las fuentes y recibe su tensión, ecuación (12.30).
Las tres tensiones son $330\angle 0^\circ$, $330\angle{-120^\circ}$ y $330\angle 120^\circ$ V, que aquí son a la vez tensiones de fase y de línea.
Las incógnitas son las corrientes de las ramas, con las referencias $A \to B$, $B \to C$ y $C \to A$, y las de línea, de la fuente a la carga.

**Ecuaciones.**
La ley de Ohm en cada rama, ecuación (12.31), y la LCK en cada vértice, ecuación (12.32):

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{ab}}{\mathbf{Z}_\Delta},
\qquad
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA} = \mathbf{I}_{AB}\sqrt3\angle{-30^\circ}
$$

con $\mathbf{Z}_\Delta = 20 - j15 = 25\angle{-36.87^\circ}\,\Omega$ (módulo $\sqrt{20^2 + 15^2} = 25$, ángulo $-\tan^{-1}(15/20)$).

**Solución.**
La corriente de la rama $AB$ y, girándola ∓120°, las de las otras dos:

$$
\mathbf{I}_{AB} = \frac{330\angle 0^\circ}{25\angle{-36.87^\circ}} = 13.2\angle 36.87^\circ\,\text{A},
\qquad
\mathbf{I}_{BC} = 13.2\angle{-83.13^\circ}\,\text{A},
\qquad
\mathbf{I}_{CA} = 13.2\angle 156.87^\circ\,\text{A}
$$

Cada corriente adelanta 36.87° a la tensión de su rama, porque la carga es capacitiva.
Las de línea tienen $\sqrt3$ veces ese módulo y atrasan 30° respecto de la corriente de fase correspondiente:

$$
\mathbf{I}_a = \sqrt3\,(13.2)\angle(36.87^\circ - 30^\circ) = 22.86\angle 6.87^\circ\,\text{A},
\qquad
\mathbf{I}_b = 22.86\angle{-113.13^\circ}\,\text{A},
\qquad
\mathbf{I}_c = 22.86\angle 126.87^\circ\,\text{A}
$$

**Verificación.**
La LCK en el vértice $A$, en forma rectangular y sin el factor $\sqrt3\angle{-30^\circ}$: $\mathbf{I}_{AB} - \mathbf{I}_{CA} = (10.560 + j7.920) - (-12.139 + j5.185) = 22.699 + j2.735 = 22.86\angle 6.87^\circ$ A.
Por el otro camino, el equivalente por fase: la fuente en delta equivale a una estrella con $\mathbf{V}_{an} = (330/\sqrt3)\angle{-30^\circ} = 190.53\angle{-30^\circ}$ V (sección 12.6) y la carga a una estrella de $\mathbf{Z}_\Delta/3 = 8.333\angle{-36.87^\circ}\,\Omega$, de modo que $\mathbf{I}_a = 190.53\angle{-30^\circ}/8.333\angle{-36.87^\circ} = 22.86\angle 6.87^\circ$ A.
Por potencia: las tres ramas absorben $3|\mathbf{I}_{AB}|^2\mathbf{Z}_\Delta = 3(13.2)^2(20 - j15) = 10\,454.4 - j7840.8$ VA, y con magnitudes de línea, $\sqrt3\,V_LI_L = \sqrt3(330)(22.863) = 13\,068$ VA con $\cos\theta = 0.8$ en adelanto, es decir $13\,068(0.8 - j0.6)$, el mismo valor.
En ngspice la delta de fuentes necesita los dos recursos de la sección 12.9 (1 µΩ en serie con cada fuente y tres resistores de 1 MΩ en estrella a tierra), y cada fuente lleva 13.2 A, la misma corriente que la rama de la carga conectada entre sus terminales.

??? example "Código del ejemplo 12.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_4.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_4.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_4.m"
        ```

#### Problema de práctica 12.4: de la corriente de línea a la tensión de la delta

Una fuente en delta balanceada, en secuencia positiva, alimenta una carga en delta balanceada de $18 + j12\,\Omega$ por rama; con $\mathbf{I}_a = 22.5\angle 35^\circ$ A se piden $\mathbf{I}_{AB}$ y $\mathbf{V}_{AB}$ (p. 516).
Respuesta del libro: $\mathbf{I}_{AB} = 13\angle 65^\circ$ A y $\mathbf{V}_{AB} = 281.5\angle 98.69^\circ$ V.

![Esquema propio del problema de práctica 12.4: a la izquierda, una fuente en delta dibujada en escalera, Vab entre a y b y Vbc entre b y c con el + arriba, y Vca por la izquierda con el + abajo; las líneas, sin impedancia, con las corrientes Ia = 22.5∠35° A, Ib e Ic hacia la derecha, llegan a los vértices A, B y C de una carga en delta con 18 Ω en serie con j12 Ω en cada rama; las corrientes de fase IAB, IBC e ICA circulan de A a B, de B a C y de C a A.](img/cap12/esquema-practica-12-4.png)

*Planteo.*
En una delta balanceada, cada corriente de línea es $\sqrt3$ veces la de fase y la atrasa 30°, ecuación (12.25): el dato $\mathbf{I}_a$ da la corriente de fase $\mathbf{I}_{AB}$.
La tensión de la rama $AB$ es esa corriente por la impedancia de la rama; sin impedancia de línea, es también la tensión $\mathbf{V}_{ab}$ de la fuente.

*Ecuaciones.*

$$
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA} = \mathbf{I}_{AB}(1 - 1\angle 120^\circ) = \sqrt3\,\mathbf{I}_{AB}\angle{-30^\circ},
\qquad
\mathbf{V}_{AB} = \mathbf{I}_{AB}\mathbf{Z}_\Delta
$$

*Solución.*

$$
\mathbf{I}_{AB} = \frac{22.5\angle 35^\circ}{\sqrt3\angle{-30^\circ}} = 12.990\angle 65^\circ\,\text{A}
$$

Con $\mathbf{Z}_\Delta = 18 + j12 = 21.633\angle 33.69^\circ\,\Omega$,

$$
\mathbf{V}_{AB} = (12.990\angle 65^\circ)(21.633\angle 33.69^\circ) = 281.02\angle 98.69^\circ\,\text{V}
$$

El libro redondea la corriente a 13 A, y su tensión, 281.5 V, no se obtiene ni con ese redondeo (13 · 21.633 = 281.2 V).

!!! warning "Errata del libro"
    Problema de práctica 12.4, p. 516, dice $\mathbf{V}_{AB} = 281.5\angle 98.69^\circ$ V; debe decir $281.0\angle 98.69^\circ$ V, porque $|\mathbf{I}_{AB}| = 22.5/\sqrt3 = 12.99$ A y $|\mathbf{Z}_\Delta| = |18 + j12| = 21.63\,\Omega$, cuyo producto es 281.0 V.

*Verificación.*
La LCK en el vértice $A$ reconstruye el dato: con $\mathbf{I}_{CA} = \mathbf{I}_{AB}\angle 120^\circ = 12.990\angle{-175^\circ} = -12.941 - j1.132$ A, $\mathbf{I}_{AB} - \mathbf{I}_{CA} = (5.490 + j11.773) - (-12.941 - j1.132) = 18.431 + j12.905 = 22.5\angle 35^\circ$ A.
La potencia de la carga, $3|\mathbf{I}_{AB}|^2\mathbf{Z}_\Delta = 3(168.75)(18 + j12) = 9112.5 + j6075$ VA, tiene el módulo $\sqrt3\,V_LI_L = \sqrt3\,(281.02)(22.5) = 10\,951.9$ VA.
En ngspice, con la fuente en delta de 281.02 V (a 98.69°, −21.31° y −141.31°, 1 µΩ en serie con cada fuente) y la carga de 18 Ω en serie con 12 H a $\omega = 1$ rad/s, la corriente de la línea $a$ es $22.5\angle 35^\circ$ A y la de la rama $AB$, $12.990\angle 65^\circ$ A.

??? example "Código del problema de práctica 12.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_4.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_4.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_4.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_4.m"
        ```

*Libro: sección 12.5, ecuaciones (12.29)–(12.33), figura 12.17, ejemplo 12.4, pp. 514–516.*

## 12.6 Conexión delta-estrella balanceada

En el sistema Δ-Y (figura 12.18) la fuente en delta alimenta una carga en estrella.
Las tensiones de la fuente son otra vez

$$
\mathbf{V}_{ab} = V_p\angle 0^\circ,
\qquad
\mathbf{V}_{bc} = V_p\angle{-120^\circ},
\qquad
\mathbf{V}_{ca} = V_p\angle +120^\circ
\tag{12.34}
$$

y son a la vez tensiones de fase de la fuente y tensiones de línea.

![Figura 12.18: fuente en delta con Vab, Vbc y Vca en los lados del triángulo abc; las líneas a, b y c, con las corrientes Ia, Ib e Ic, llegan a una carga en estrella de tres impedancias ZY unidas en el neutro N.](img/cap12/fig-12-18.png)

### Las corrientes por la LTK

La LTK en el lazo $aANBba$ da $-\mathbf{V}_{ab} + \mathbf{Z}_Y\mathbf{I}_a - \mathbf{Z}_Y\mathbf{I}_b = 0$, es decir $\mathbf{Z}_Y(\mathbf{I}_a - \mathbf{I}_b) = \mathbf{V}_{ab}$, y

$$
\mathbf{I}_a - \mathbf{I}_b = \frac{V_p\angle 0^\circ}{\mathbf{Z}_Y}
\tag{12.35}
$$

!!! warning "Errata del libro"
    Paso anterior a (12.35), p. 516, dice $\mathbf{Z}_Y(\mathbf{I}_a + \mathbf{I}_b) = \mathbf{V}_{ab}$; debe decir $\mathbf{Z}_Y(\mathbf{I}_a - \mathbf{I}_b) = \mathbf{V}_{ab}$, porque así se agrupan los términos $+\mathbf{Z}_Y\mathbf{I}_a - \mathbf{Z}_Y\mathbf{I}_b$ de la LTK que lo precede, y es lo que usa (12.35).

En secuencia positiva $\mathbf{I}_b = \mathbf{I}_a\angle{-120^\circ}$, y

$$
\mathbf{I}_a - \mathbf{I}_b = \mathbf{I}_a(1 - 1\angle{-120^\circ}) = \mathbf{I}_a\left(1 + \frac12 + j\frac{\sqrt3}{2}\right) = \mathbf{I}_a\sqrt3\angle 30^\circ
\tag{12.36}
$$

$$
\mathbf{I}_a = \frac{(V_p/\sqrt3)\angle{-30^\circ}}{\mathbf{Z}_Y}
\tag{12.37}
$$

Las otras dos se obtienen girando $\mp 120^\circ$, y como la carga está en estrella, son también las corrientes de fase.

### La fuente en delta como fuente en estrella

El otro camino reemplaza la fuente por una estrella equivalente (figura 12.19): una estrella cuyas tensiones de línea sean las de la delta.
Como en la estrella la tensión de línea adelanta 30° y es $\sqrt3$ veces mayor que la de fase, cada tensión de fase de la estrella equivalente es la tensión de línea dividida por $\sqrt3$ y atrasada 30°:

$$
\mathbf{V}_{an} = \frac{V_p}{\sqrt3}\angle{-30^\circ},
\qquad
\mathbf{V}_{bn} = \frac{V_p}{\sqrt3}\angle{-150^\circ},
\qquad
\mathbf{V}_{cn} = \frac{V_p}{\sqrt3}\angle +90^\circ
\tag{12.38}
$$

![Figura 12.19: el triángulo de fuentes Vab, Vbc y Vca de una delta, con una estrella dibujada a trazos en su interior: las fuentes equivalentes Van, Vbn y Vcn van de cada vértice a un neutro ficticio n en el centro.](img/cap12/fig-12-19.png)

Si cada bobina de la delta tiene una impedancia interna $\mathbf{Z}_s$, la estrella equivalente tiene $\mathbf{Z}_s/3$ por fase (ecuación 9.69).
Con la fuente en estrella, el sistema es un Y-Y y el equivalente por fase de la figura 12.20 del libro da otra vez

$$
\mathbf{I}_a = \frac{(V_p/\sqrt3)\angle{-30^\circ}}{\mathbf{Z}_Y}
\tag{12.39}
$$

El neutro de la estrella equivalente es un punto que no existe en la fuente real; es útil porque el neutro de una carga en estrella balanceada queda a su mismo potencial.
El tercer camino, convertir la carga en delta y resolver un Δ-Δ, también es válido; la tensión de fase de la carga es entonces

$$
\mathbf{V}_{AN} = \mathbf{I}_a\mathbf{Z}_Y = \frac{V_p}{\sqrt3}\angle{-30^\circ},
\qquad
\mathbf{V}_{BN} = \mathbf{V}_{AN}\angle{-120^\circ},
\qquad
\mathbf{V}_{CN} = \mathbf{V}_{AN}\angle +120^\circ
\tag{12.40}
$$

!!! tip "El giro de 30° no se pierde"
    Al pasar de una delta a una estrella (o de tensiones de línea a tensiones de fase) el ángulo cambia 30°.
    En un sistema aislado es equivalente elegir la referencia en $\mathbf{V}_{ab}$ o en $\mathbf{V}_{an}$, pero hay que elegir una y mantenerla: mezclar un ángulo medido respecto de una tensión de línea con otro medido respecto de una de fase es el error más común del capítulo.
    El mismo desfase de 30° aparece entre los dos lados de un transformador Δ-Y, y los programas de flujo de potencia lo tienen en cuenta.

### Resumen de las cuatro conexiones

La tabla 12.1 del libro reúne las fórmulas; ésta es la misma información ordenada por lo que cada conexión cambia (secuencia positiva, $\mathbf{V}_{an}$ o $\mathbf{V}_{ab}$ de referencia como en el libro):

| Conexión | Tensiones | Corrientes | Equivalente por fase |
|:--|:--|:--|:--|
| Y-Y | $\mathbf{V}_{ab} = \sqrt3\,V_p\angle 30^\circ$ (línea adelanta 30° a fase) | $\mathbf{I}_a$ de línea = de fase | $\mathbf{I}_a = \mathbf{V}_{an}/\mathbf{Z}_Y$ |
| Y-Δ | $\mathbf{V}_{AB} = \mathbf{V}_{ab} = \sqrt3\,V_p\angle 30^\circ$ | $\mathbf{I}_{AB} = \mathbf{V}_{AB}/\mathbf{Z}_\Delta$, $\mathbf{I}_a = \mathbf{I}_{AB}\sqrt3\angle{-30^\circ}$ | $\mathbf{I}_a = \mathbf{V}_{an}/(\mathbf{Z}_\Delta/3)$ |
| Δ-Δ | $\mathbf{V}_{AB} = \mathbf{V}_{ab} = V_p\angle 0^\circ$ (fase = línea) | $\mathbf{I}_{AB} = \mathbf{V}_{ab}/\mathbf{Z}_\Delta$, $\mathbf{I}_a = \mathbf{I}_{AB}\sqrt3\angle{-30^\circ}$ | $\mathbf{I}_a = \dfrac{(V_p/\sqrt3)\angle{-30^\circ}}{\mathbf{Z}_\Delta/3}$ |
| Δ-Y | $\mathbf{V}_{ab} = V_p\angle 0^\circ$, $\mathbf{V}_{AN} = (V_p/\sqrt3)\angle{-30^\circ}$ | $\mathbf{I}_a$ de línea = de fase | $\mathbf{I}_a = \dfrac{(V_p/\sqrt3)\angle{-30^\circ}}{\mathbf{Z}_Y}$ |

En todas las filas, $\mathbf{I}_b = \mathbf{I}_a\angle{-120^\circ}$ e $\mathbf{I}_c = \mathbf{I}_a\angle +120^\circ$, y lo mismo para las tensiones.
El libro recomienda no memorizar la tabla: cada fila se obtiene de la LTK y la LCK en una o dos líneas, o de pasar todo a Y-Y.

### Ejemplo 12.5 del libro: una estrella alimentada por una fuente en delta

Una fuente en delta de secuencia positiva y 210 V de línea alimenta una estrella balanceada de $40 + j25\,\Omega$ por fase; se piden las corrientes de fase, con $\mathbf{V}_{ab}$ como referencia (p. 519).
El libro no dibuja el circuito; el esquema es propio.

![Esquema propio del ejemplo 12.5: una fuente en delta dibujada en escalera, con Vab = 210∠0° V entre a y b (+ en a), Vbc = 210∠−120° V entre b y c (+ en b) y Vca = 210∠120° V por la izquierda entre c y a (+ en c); las líneas a, b y c, con Ia, Ib e Ic hacia la derecha, llegan a los terminales A, B y C de una estrella balanceada: cada fase es un resistor de 40 Ω en serie con una bobina de j25 Ω que termina en el neutro común N.](img/cap12/esquema-ejemplo-12-5.png)

**Planteo.**
La carga está en estrella, de modo que sus corrientes de fase son las de línea: hay tres incógnitas, $\mathbf{I}_a$, $\mathbf{I}_b$ e $\mathbf{I}_c$, y basta calcular una.
La fuente da tensiones de línea, y cada rama de la carga recibe una tensión de fase que la fuente no tiene: se la obtiene reemplazando la delta de fuentes por su estrella equivalente, ecuación (12.38).
La referencia de ángulos es $\mathbf{V}_{ab} = 210\angle 0^\circ$ V, no $\mathbf{V}_{an}$; todos los ángulos del resultado quedan medidos respecto de esa tensión de línea.

**Ecuaciones.**
La tensión de fase equivalente y el circuito por fase:

$$
\mathbf{V}_{an} = \frac{\mathbf{V}_{ab}}{\sqrt3}\angle{-30^\circ},
\qquad
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y}
$$

con $\mathbf{Z}_Y = 40 + j25 = 47.17\angle 32.01^\circ\,\Omega$ (módulo $\sqrt{40^2 + 25^2} = \sqrt{2225}$, ángulo $\tan^{-1}(25/40)$).

**Solución.**

$$
\mathbf{V}_{an} = \frac{210}{\sqrt3}\angle{-30^\circ} = 121.24\angle{-30^\circ}\,\text{V}
$$

$$
\mathbf{I}_a = \frac{121.24\angle{-30^\circ}}{47.17\angle 32.01^\circ} = 2.570\angle{-62.0^\circ}\,\text{A}
$$

$$
\mathbf{I}_b = \mathbf{I}_a\angle{-120^\circ} = 2.570\angle{-182.0^\circ} = 2.570\angle 178.0^\circ\,\text{A},
\qquad
\mathbf{I}_c = \mathbf{I}_a\angle 120^\circ = 2.570\angle 58.0^\circ\,\text{A}
$$

Los −62° de $\mathbf{I}_a$ reúnen dos atrasos distintos: 30° por pasar de la tensión de línea a la de fase y 32.01° por la impedancia inductiva.
Respecto de su propia tensión de fase, cada corriente atrasa sólo 32.01°, y ése es el ángulo del factor de potencia, $\cos 32.01^\circ = 0.848$.

**Verificación.**
La LTK en el lazo $aANBba$, que es la ecuación (12.35) sin transformar la fuente: $\mathbf{I}_a - \mathbf{I}_b = (1.2065 - j2.2696) - (-2.5688 + j0.0899) = 3.7753 - j2.3596$ A, y $(3.7753 - j2.3596)(40 + j25) = 210.0 + j0.0$ V, la tensión $\mathbf{V}_{ab}$ de la fuente.
Por el tercer camino, con la carga convertida en una delta de $3\mathbf{Z}_Y = 141.51\angle 32.01^\circ\,\Omega$: $\mathbf{I}_{AB} = 210\angle 0^\circ/141.51\angle 32.01^\circ = 1.484\angle{-32.01^\circ}$ A e $\mathbf{I}_a = \sqrt3(1.484)\angle(-32.01^\circ - 30^\circ) = 2.570\angle{-62.0^\circ}$ A.
Por potencia: $3|\mathbf{I}_a|^2\mathbf{Z}_Y = 3(6.6067)(40 + j25) = 792.8 + j495.5$ VA, de módulo 934.9 VA, igual a $\sqrt3\,V_LI_L = \sqrt3(210)(2.5704)$.
En ngspice, con la fuente en delta (1 µΩ en serie) y el neutro de la carga a tierra por 1 GΩ, la tensión de la carga $\mathbf{V}_{aN}$ es 121.24 V a −30° y las corrientes de las tres ramas coinciden.

??? example "Código del ejemplo 12.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_5.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_5.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_5.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 12.5, p. 519, dice $\mathbf{I}_a = 121.2\angle{-30^\circ}/47.12\angle 32^\circ$ e $\mathbf{I}_b = 2.57\angle{-178^\circ}$ A; debe decir $47.17\angle 32^\circ$, el módulo de $40 + j25$ que el mismo ejemplo calcula antes, e $\mathbf{I}_b = 2.57\angle 178^\circ$ A, porque $\mathbf{I}_a\angle{-120^\circ} = 2.57\angle{-182^\circ}$; la respuesta del problema de práctica 12.5 tiene el mismo error de signo ($-173.66^\circ$ por $173.66^\circ$).

#### Problema de práctica 12.5: una estrella alimentada por una fuente en delta

En un circuito Δ-Y balanceado, $\mathbf{V}_{ab} = 240\angle 15^\circ$ V y $\mathbf{Z}_Y = 12 + j15\,\Omega$; se piden las corrientes de línea (p. 519).
Respuesta del libro: $7.21\angle{-66.34^\circ}$, $7.21\angle{-173.66^\circ}$ y $7.21\angle 53.66^\circ$ A.

![Esquema propio del problema de práctica 12.5: a la izquierda, una fuente en delta dibujada en escalera, Vab = 240∠15° V entre a y b y Vbc entre b y c con el + arriba, y Vca por la izquierda con el + abajo; las líneas, sin impedancia, con las corrientes Ia, Ib e Ic hacia la derecha, llegan a los terminales A, B y C de una carga en estrella con 12 Ω en serie con j15 Ω en cada fase, unidas en el neutro N.](img/cap12/esquema-practica-12-5.png)

*Planteo.*
El enunciado no da la secuencia; se toma la abc, la del ejemplo 12.5, que es también la de la respuesta del libro (su tercera corriente está 120° adelante de la primera).
La fuente en delta se reemplaza por su estrella equivalente, ecuación (12.37): cada tensión de fase tiene $1/\sqrt3$ del módulo de la de línea y la atrasa 30°.
Con la estrella equivalente, el circuito es un Y-Y y se resuelve por fase.

*Ecuaciones.*

$$
\mathbf{V}_{an} = \frac{\mathbf{V}_{ab}}{\sqrt3\angle 30^\circ},
\qquad
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y},
\qquad
\mathbf{I}_b = \mathbf{I}_a\angle{-120^\circ},
\qquad
\mathbf{I}_c = \mathbf{I}_a\angle 120^\circ
$$

*Solución.*
$\mathbf{V}_{an} = 138.56\angle{-15^\circ}$ V y $\mathbf{Z}_Y = 19.209\angle 51.34^\circ\,\Omega$:

$$
\mathbf{I}_a = \frac{138.56\angle{-15^\circ}}{19.209\angle 51.34^\circ} = 7.213\angle{-66.34^\circ}\,\text{A},
\qquad
\mathbf{I}_b = 7.213\angle 173.66^\circ\,\text{A},
\qquad
\mathbf{I}_c = 7.213\angle 53.66^\circ\,\text{A}
$$

!!! warning "Errata del libro"
    Problema de práctica 12.5, p. 519, dice que la segunda corriente de línea es $7.21\angle{-173.66^\circ}$ A; debe decir $7.21\angle 173.66^\circ$ A, porque en secuencia abc $\mathbf{I}_b = \mathbf{I}_a\angle{-120^\circ}$ con $\mathbf{I}_a = 7.21\angle{-66.34^\circ}$ A; con −173.66° las tres corrientes no sumarían cero.

*Verificación.*
En el circuito original, el lazo formado por la fuente $\mathbf{V}_{ab}$ y las fases $a$ y $b$ de la estrella cumple la LTK: $(\mathbf{I}_a - \mathbf{I}_b)\,\mathbf{Z}_Y = (10.064 - j7.404)(12 + j15) = 240\angle 15^\circ$ V.
En rectangulares, $(2.895 - j6.607) + (-7.169 + j0.797) + (4.274 + j5.810) = 0$.
La potencia de la carga, $3|\mathbf{I}_a|^2\mathbf{Z}_Y = 1873.2 + j2341.5$ VA, tiene el módulo $\sqrt3\,(240)(7.213) = 2998.5$ VA.
En ngspice, con la fuente en delta (1 µΩ en serie con cada fuente) y la estrella de 12 Ω en serie con 15 H a $\omega = 1$ rad/s, las corrientes de línea son las de arriba y la tensión de la fase $a$ de la carga, $138.56\angle{-15^\circ}$ V.

??? example "Código del problema de práctica 12.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_5.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_5.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_5.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_5.m"
        ```

*Libro: sección 12.6, ecuaciones (12.34)–(12.40), figuras 12.18–12.20, tabla 12.1, ejemplo 12.5, pp. 516–519.*

## 12.7 Potencia en un sistema balanceado

### La potencia instantánea total es constante

Para ver la potencia instantánea hay que volver al dominio del tiempo, y como $V_p$ e $I_p$ son valores eficaces, aparece el factor $\sqrt2$.
En una carga en estrella con $\mathbf{Z}_Y = Z\angle\theta$,

$$
v_{AN} = \sqrt2\,V_p\cos\omega t,
\qquad
v_{BN} = \sqrt2\,V_p\cos(\omega t - 120^\circ),
\qquad
v_{CN} = \sqrt2\,V_p\cos(\omega t + 120^\circ)
\tag{12.41}
$$

$$
i_a = \sqrt2\,I_p\cos(\omega t - \theta),
\qquad
i_b = \sqrt2\,I_p\cos(\omega t - \theta - 120^\circ),
\qquad
i_c = \sqrt2\,I_p\cos(\omega t - \theta + 120^\circ)
\tag{12.42}
$$

La potencia total es la suma de las tres potencias de fase:

$$
p = v_{AN}i_a + v_{BN}i_b + v_{CN}i_c = 2V_pI_p\bigl[\cos\omega t\cos(\omega t - \theta) + \cos(\omega t - 120^\circ)\cos(\omega t - \theta - 120^\circ) + \cos(\omega t + 120^\circ)\cos(\omega t - \theta + 120^\circ)\bigr]
\tag{12.43}
$$

!!! warning "Errata del libro"
    (12.43), p. 520, dice $v_{CN}i_c + 2V_pI_p[\cos\omega t\cos(\omega t - \theta) \dots$; debe decir $v_{CN}i_c = 2V_pI_p[\cos\omega t\cos(\omega t - \theta) \dots$, porque el segundo renglón es la misma suma con las senoides de (12.41) y (12.42) sustituidas, no un término que se agrega.

El factor 2 es el producto de los dos $\sqrt2$ de cada tensión y cada corriente.
En las tres fases el ángulo entre tensión y corriente es el mismo $\theta$, el de la impedancia; lo que cambia de una fase a otra es el desfase de ±120° que llevan a la vez la tensión y la corriente.
Con la identidad

$$
\cos A\cos B = \tfrac12\bigl[\cos(A + B) + \cos(A - B)\bigr]
\tag{12.44}
$$

cada producto da un término constante y uno de frecuencia doble.
En la fase $a$, $A = \omega t$ y $B = \omega t - \theta$: la diferencia es $\theta$ y la suma, $2\omega t - \theta$.
En la fase $b$ los dos argumentos llevan −120°: la diferencia sigue siendo $\theta$ y la suma es $2\omega t - \theta - 240^\circ$.
En la fase $c$, con +120°, la suma es $2\omega t - \theta + 240^\circ$.
Los tres términos constantes son iguales, $\tfrac12\cos\theta$, y se suman; los tres de frecuencia doble quedan a ∓240° entre sí, que es lo mismo que ±120°.
Llamando $\alpha = 2\omega t - \theta$,

$$
p = V_pI_p\bigl[3\cos\theta + \cos\alpha + \cos(\alpha - 240^\circ) + \cos(\alpha + 240^\circ)\bigr] = V_pI_p\bigl[3\cos\theta + \cos\alpha + 2\cos\alpha\cos 240^\circ\bigr] = 3V_pI_p\cos\theta
\tag{12.45}
$$

El paso intermedio usa $\cos(\alpha \mp 240^\circ) = \cos\alpha\cos 240^\circ \pm \operatorname{sen}\alpha\operatorname{sen}240^\circ$: los términos en $\operatorname{sen}\alpha$ se cancelan y quedan dos en $\cos\alpha$, que con $\cos 240^\circ = -\tfrac12$ suman $-\cos\alpha$ y anulan al tercero.
Los tres términos de frecuencia $2\omega$ forman un conjunto balanceado (tres cosenos de igual amplitud a 120°) y se cancelan, igual que las tres tensiones de fase.
La potencia de cada fase pulsa entre $V_pI_p(\cos\theta - 1)$ y $V_pI_p(\cos\theta + 1)$, como la de cualquier carga monofásica, pero la suma no pulsa: la potencia instantánea total es constante e igual a la potencia promedio, con la carga en estrella o en delta.
Para una máquina eso significa un par constante en el eje, y es la segunda ventaja del sistema trifásico.

![Gráfica propia en dos paneles, con la carga del ejemplo del banco de capacitores (220/380 V, 50 Hz, 150 kW, fp 0.75). Arriba, las tres tensiones de fase entre 0 y 40 ms, senoides de 311.1 V de pico desfasadas un tercio de período (6.67 ms). Abajo, la potencia instantánea de cada fase, que oscila a 100 Hz entre −16.67 kW y 116.67 kW alrededor de su promedio de 50 kW, y la potencia total, una recta horizontal en 150 kW.](img/cap12/grafica-potencia-instantanea.png)

### Potencias por fase y totales

Como la potencia total es $3V_pI_p\cos\theta$, cada fase aporta un tercio, en estrella o en delta:

$$
P_p = V_pI_p\cos\theta
\tag{12.46}
$$

$$
Q_p = V_pI_p\operatorname{sen}\theta
\tag{12.47}
$$

$$
S_p = V_pI_p
\tag{12.48}
$$

$$
\mathbf{S}_p = P_p + jQ_p = \mathbf{V}_p\mathbf{I}_p^*
\tag{12.49}
$$

donde $\mathbf{V}_p$ e $\mathbf{I}_p$ son la tensión y la corriente de una fase de la carga.
Los totales son tres veces los de una fase y se escriben también con magnitudes de línea, que son las que se miden:

$$
P = P_a + P_b + P_c = 3P_p = 3V_pI_p\cos\theta = \sqrt3\,V_LI_L\cos\theta
\tag{12.50}
$$

$$
Q = 3V_pI_p\operatorname{sen}\theta = 3Q_p = \sqrt3\,V_LI_L\operatorname{sen}\theta
\tag{12.51}
$$

$$
\mathbf{S} = 3\mathbf{S}_p = 3\mathbf{V}_p\mathbf{I}_p^* = 3I_p^2\mathbf{Z}_p = \frac{3V_p^2}{\mathbf{Z}_p^*}
\tag{12.52}
$$

$$
\mathbf{S} = P + jQ = \sqrt3\,V_LI_L\angle\theta
\tag{12.53}
$$

El paso a magnitudes de línea vale para las dos conexiones porque el producto $V_pI_p$ es el mismo: en estrella $I_L = I_p$ y $V_L = \sqrt3\,V_p$; en delta $V_L = V_p$ e $I_L = \sqrt3\,I_p$; en ambos casos $3V_pI_p = \sqrt3\,V_LI_L$.
$\mathbf{Z}_p$ es la impedancia por fase ($\mathbf{Z}_Y$ o $\mathbf{Z}_\Delta$).

!!! warning "El ángulo θ es el de la impedancia de carga"
    En (12.50)–(12.53), $\theta$ es el ángulo entre la tensión de **fase** y la corriente de **fase** de la carga, es decir, el ángulo de $\mathbf{Z}_p$.
    No es el ángulo entre una tensión de línea y una corriente de línea, que en un sistema balanceado difiere de $\theta$ en 30°.
    Calcular $\sqrt3\,V_LI_L\cos(\angle\mathbf{V}_{ab} - \angle\mathbf{I}_a)$ da un resultado equivocado; el método de los dos wattímetros (sección 12.10) aprovecha esa diferencia de 30°.

### Menos conductor para la misma potencia

El libro compara un sistema monofásico de dos conductores con uno trifásico de tres conductores, con la misma potencia $P_L$, la misma tensión de línea $V_L$, carga resistiva y conductores del mismo material y la misma longitud $\ell$ (figura 12.21).
En el monofásico $I_L = P_L/V_L$ y en el trifásico $I'_L = P_L/(\sqrt3\,V_L)$; las pérdidas son

$$
P_{\text{pérdida}} = 2I_L^2R = 2R\frac{P_L^2}{V_L^2}
\tag{12.54}
$$

$$
P'_{\text{pérdida}} = 3(I'_L)^2R' = 3R'\frac{P_L^2}{3V_L^2} = R'\frac{P_L^2}{V_L^2}
\tag{12.55}
$$

$$
\frac{P_{\text{pérdida}}}{P'_{\text{pérdida}}} = \frac{2R}{R'}
\tag{12.56}
$$

!!! warning "Errata del libro"
    (12.56), p. 521, dice $P_{\text{pérdida}}/V_{\text{pérdida}} = 2R/R'$; debe decir $P_{\text{pérdida}}/P'_{\text{pérdida}}$, porque se comparan las pérdidas de (12.54) y (12.55); ninguna tensión interviene, y (12.57) ya escribe el cociente correcto.

Con $R = \rho\ell/\pi r^2$ y $R' = \rho\ell/\pi r'^2$ (radios $r$ y $r'$),

$$
\frac{P_{\text{pérdida}}}{P'_{\text{pérdida}}} = \frac{2r'^2}{r^2}
\tag{12.57}
$$

Si se exigen las mismas pérdidas, $r^2 = 2r'^2$, y la razón de volúmenes de conductor es

$$
\frac{\text{material monofásico}}{\text{material trifásico}} = \frac{2(\pi r^2\ell)}{3(\pi r'^2\ell)} = \frac{2r^2}{3r'^2} = \frac23(2) = 1.333
\tag{12.58}
$$

!!! warning "Errata del libro"
    (12.58), p. 522, dice $2(\pi r^2\ell)/3(\pi r'^2\ell) = 2r^2/2r'^2$; debe decir $2r^2/3r'^2$, porque al simplificar $\pi\ell$ quedan los dos conductores del monofásico sobre los tres del trifásico, y sólo con el 3 se llega a $\tfrac23(2) = 1.333$.

El razonamiento tiene tres pasos.
Para la misma potencia y la misma tensión entre conductores, la corriente del trifásico es $\sqrt3$ veces menor, de modo que cada conductor pierde un tercio de $I_L^2R'$.
Con tres conductores en lugar de dos, la pérdida total del trifásico es $R'P_L^2/V_L^2$, la mitad de la del monofásico si los conductores fueran iguales.
Esa ventaja se puede tomar como menores pérdidas o, lo que hace el libro, como conductores más delgados para las mismas pérdidas: la mitad de la sección en cada uno, y tres conductores de media sección suman 1.5 secciones contra las 2 del monofásico.
El resultado depende de las hipótesis: la misma tensión **entre conductores**, la misma potencia, carga resistiva y la misma longitud.
El monofásico usa un 33 % más de conductor; dicho al revés, el trifásico usa el 75 % del conductor del monofásico equivalente.
Ésta es la razón económica de fondo por la que las redes de transmisión son trifásicas.

### Ejemplo 12.6 del libro: el balance de potencia del ejemplo 12.2

Con el circuito del ejemplo 12.2 (figura 12.13) se piden las potencias activa, reactiva y compleja totales en la fuente y en la carga (p. 522).

![Figura 12.13, el circuito del ejemplo 12.6: fuente en estrella con 110∠0° V en la fase a, 110∠−120° V en la b y 110∠−240° V en la c; cada terminal pasa por una impedancia de línea de 5 − j2 Ω hasta A, B y C, y cada uno de éstos llega por una impedancia de carga de 10 + j8 Ω a un nodo común; no hay conductor de neutro.](img/cap12/fig-12-13.png)

**Planteo.**
El sistema está balanceado, así que se calcula una fase y se multiplica por tres.
Del ejemplo 12.2 se conocen la tensión de fase de la fuente, $\mathbf{V}_{an} = 110\angle 0^\circ$ V, y la corriente de línea, $\mathbf{I}_a = 6.809\angle{-21.80^\circ}$ A, que es también la de fase de la fuente, de la línea y de la carga.
El libro escribe la potencia de la fuente con signo menos, como potencia absorbida; aquí se calcula la que **entrega**, que es positiva, y se compara con la que absorben la carga y la línea.

**Ecuaciones.**
Para la fuente se usa la tensión y la corriente conjugada; para las impedancias, la forma $I^2\mathbf{Z}$ de la ecuación (12.52), que no requiere calcular antes la tensión de cada una:

$$
\mathbf{S}_s = 3\mathbf{V}_{an}\mathbf{I}_a^*,
\qquad
\mathbf{S}_L = 3|\mathbf{I}_a|^2(10 + j8),
\qquad
\mathbf{S}_\ell = 3|\mathbf{I}_a|^2(5 - j2)
$$

La conservación de la potencia compleja exige $\mathbf{S}_s = \mathbf{S}_L + \mathbf{S}_\ell$.

**Solución.**
Conjugar la corriente cambia el signo de su ángulo:

$$
\mathbf{S}_s = 3(110\angle 0^\circ)(6.8088\angle 21.80^\circ) = 2246.9\angle 21.80^\circ = 2086.2 + j834.5\,\text{VA}
$$

Con $|\mathbf{I}_a|^2 = 6.8088^2 = 46.360\,\text{A}^2$ y $3|\mathbf{I}_a|^2 = 139.08\,\text{A}^2$,

$$
\mathbf{S}_L = 139.08\,(10 + j8) = 1390.8 + j1112.6\,\text{VA},
\qquad
\mathbf{S}_\ell = 139.08\,(5 - j2) = 695.4 - j278.2\,\text{VA}
$$

La fuente entrega 2086.2 W y 834.5 var; la carga absorbe 1390.8 W y 1112.6 var.
La línea absorbe 695.4 W y, por ser capacitiva, entrega 278.2 var en vez de absorberlos: la carga recibe más potencia reactiva que la que entrega la fuente.
El libro, que redondea la corriente a 6.81 A, da 2087, 1391.7 y 695.6 W.

**Verificación.**
La suma de lo absorbido es $139.08\,(15 + j6) = 2086.2 + j834.5$ VA, lo que entrega la fuente.
La potencia de la carga se confirma con su tensión, calculada en el ejemplo 12.2: $3\mathbf{V}_{AN}\mathbf{I}_a^* = 3(87.196\angle 16.86^\circ)(6.8088\angle 21.80^\circ) = 1781.1\angle 38.66^\circ$ VA, cuyo ángulo es el de la impedancia $10 + j8\,\Omega$ y cuyo módulo coincide con $\sqrt3\,V_LI_L = \sqrt3(151.03)(6.8088)$.
Como la línea y la carga llevan la misma corriente, el rendimiento es el cociente de resistencias, $10/15 = 66.7\,\%$, igual a $1390.8/2086.2$.
En ngspice, que mide la corriente de la fuente entrando por su borne positivo, $3(110)\,\mathbf{I}^*$ con esa corriente da $-2086.2 - j834.5\,\text{VA}$, el valor del libro.

??? example "Código del ejemplo 12.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_6.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_6.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_6.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 12.6, p. 522, dice «−2 087 Ω» y $\mathbf{S}_L = (1\,392 = j1\,113)$ VA; debe decir −2 087 W y $(1\,392 + j1\,113)$ VA, porque es una potencia activa y un número complejo cuya parte imaginaria es la reactiva de 1 113 var.

#### Problema de práctica 12.6: el balance de potencia del problema de práctica 12.2

Con el circuito Y-Y del problema de práctica 12.2 se piden las potencias complejas en la fuente y en la carga (p. 523).
Respuesta del libro: $-(1054 + j843.3)$ VA en la fuente y $1012 + j801.6$ VA en la carga.

![Esquema propio del problema de práctica 12.6, el circuito del problema de práctica 12.2: tres fuentes de 120∠30°, 120∠−90° y 120∠150° V con el − en el neutro n; en cada fase, la impedancia interna de 0.4 Ω en serie con j0.3 Ω, la línea de 0.6 Ω en serie con j0.7 Ω, con las corrientes Ia, Ib e Ic, y la carga de 24 Ω en serie con j19 Ω, unida al neutro N sin conductor de neutro.](img/cap12/esquema-practica-12-2.png)

*Planteo.*
El sistema está balanceado: se calcula una fase y se multiplica por tres.
Del problema de práctica 12.2, $\mathbf{I}_a = 3.7482\angle{-8.66^\circ}$ A, la misma corriente en la fuente, la línea y la carga de la fase $a$.
Como en el ejemplo 12.6, el libro da la potencia de la fuente como potencia absorbida, con signo menos; la fuente es la tensión ideal $\mathbf{V}_{an}$, y la impedancia interna del generador absorbe su parte como la línea.

*Ecuaciones.*

$$
\mathbf{S}_s = -3\mathbf{V}_{an}\mathbf{I}_a^*,
\qquad
\mathbf{S}_L = 3|\mathbf{I}_a|^2\mathbf{Z}_L,
\qquad
\mathbf{S}_{Z_s} = 3|\mathbf{I}_a|^2\mathbf{Z}_s,
\qquad
\mathbf{S}_\ell = 3|\mathbf{I}_a|^2\mathbf{Z}_\ell
$$

*Solución.*
Con $|\mathbf{I}_a|^2 = 14.0488\,\text{A}^2$ y $3|\mathbf{I}_a|^2 = 42.146\,\text{A}^2$,

$$
\mathbf{S}_s = -3(120\angle 30^\circ)(3.7482\angle 8.66^\circ) = -1349.34\angle 38.66^\circ = -(1053.66 + j842.93)\,\text{VA}
$$

$$
\mathbf{S}_L = 42.146\,(24 + j19) = 1011.51 + j800.78\,\text{VA}
$$

El libro, con la corriente redondeada a 3.75 A, obtiene $-(1054 + j843.3)$ y $1012 + j801.6$ VA.

*Verificación.*
Las otras dos impedancias absorben $\mathbf{S}_{Z_s} = 42.146\,(0.4 + j0.3) = 16.86 + j12.64$ VA y $\mathbf{S}_\ell = 42.146\,(0.6 + j0.7) = 25.29 + j29.50$ VA; con la de la carga suman $1053.66 + j842.93$ VA, y la suma de las cuatro potencias absorbidas es nula.
La potencia de la carga se confirma con su tensión: $\mathbf{V}_{AN} = \mathbf{I}_a\mathbf{Z}_L = 114.73\angle 29.71^\circ$ V y $3\mathbf{V}_{AN}\mathbf{I}_a^* = 1290.12\angle 38.37^\circ$ VA, el ángulo de $24 + j19\,\Omega$.
En ngspice, con la corriente de cada fuente medida entrando por su borne positivo, las cuatro potencias son las de arriba.

??? example "Código del problema de práctica 12.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_6.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_6.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_6.m"
        ```

### Ejemplo 12.7 del libro: el factor de potencia de un motor

Un motor trifásico, que se trata como una carga balanceada en estrella, toma 5.6 kW con 220 V y 18.2 A de línea; se pide su factor de potencia (p. 523).
El ejemplo no tiene circuito.

**Planteo.**
Los tres datos son magnitudes que se miden desde afuera del motor: la potencia activa total, la tensión entre líneas y la corriente de una línea.
No se conoce la impedancia ni hace falta: el factor de potencia es el cociente entre la potencia activa y la aparente, y la aparente se obtiene de las magnitudes de línea.

**Ecuaciones.**
De las ecuaciones (12.50) y (12.53),

$$
S = \sqrt3\,V_LI_L,
\qquad
\text{fp} = \cos\theta = \frac{P}{S}
$$

**Solución.**

$$
S = \sqrt3\,(220)(18.2) = 6935.1\,\text{VA},
\qquad
\text{fp} = \frac{5600}{6935.1} = 0.8075
$$

El ángulo es $\theta = \cos^{-1}0.8075 = 36.15^\circ$ y la potencia reactiva, $Q = S\operatorname{sen}\theta = 4091$ var.
Los datos no dicen si el factor de potencia es atrasado o adelantado; un motor de inducción es una carga inductiva y lo tiene atrasado.

**Verificación.**
Se reconstruye la estrella equivalente y se recalcula la potencia por otro camino.
La tensión de fase es $220/\sqrt3 = 127.02$ V y la impedancia por fase, $127.02/18.2 = 6.979\,\Omega$ con ángulo 36.15°: $\mathbf{Z}_Y = 5.635 + j4.117\,\Omega$.
La potencia disipada en las tres resistencias es $3I_L^2R = 3(18.2)^2(5.635) = 5600$ W, el dato.
El mismo cociente $P/(\sqrt3\,V_LI_L)$ vale si el motor está conectado en delta, porque $\sqrt3\,V_LI_L$ es la potencia aparente de cualquier carga balanceada.

??? example "Código del ejemplo 12.7"

    === "Python"

        ```python title="ejemplo_12_7.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_7.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_7.m"
        ```

#### Problema de práctica 12.7: la corriente de línea de un motor

Se pide la corriente de línea de un motor trifásico de 30 kW con factor de potencia 0.85 atrasado, conectado a una fuente balanceada de 440 V de línea (p. 523).
Respuesta del libro: 46.31 A.
El problema no tiene circuito: como el ejemplo 12.7, relaciona magnitudes medidas desde afuera del motor.

*Planteo.*
La potencia activa de una carga balanceada, cualquiera sea su conexión, es $\sqrt3\,V_LI_L\cos\theta$, ecuación (12.50); de los tres factores se conocen dos y la potencia.

*Ecuaciones.*

$$
P = \sqrt3\,V_LI_L\,\text{fp}
\qquad\Rightarrow\qquad
I_L = \frac{P}{\sqrt3\,V_L\,\text{fp}}
$$

*Solución.*

$$
I_L = \frac{30\,000}{\sqrt3\,(440)(0.85)} = \frac{30\,000}{647.79} = 46.31\,\text{A}
$$

*Verificación.*
La potencia aparente es $S = P/\text{fp} = 35.294$ kVA, igual a $\sqrt3\,(440)(46.31) = 35.29$ kVA, y la reactiva, $Q = S\operatorname{sen}(31.79^\circ) = 18.59$ kvar.
Con el motor representado como una estrella equivalente, $V_p = 254.03$ V y $Z_Y = 254.03/46.31 = 5.485\,\Omega$ con ángulo 31.79°; las tres resistencias disipan $3(46.31)^2(5.485 \cdot 0.85) = 30.00$ kW, el dato.

??? example "Código del problema de práctica 12.7"

    === "Python"

        ```python title="problema_de_practica_12_7.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_7.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_7.m"
        ```

### Ejemplo 12.8 del libro: dos cargas en paralelo y un banco de capacitores en delta

Dos cargas balanceadas están conectadas a una línea de 240 kV eficaces, 60 Hz, en secuencia abc: la carga 1 toma 30 kW con factor de potencia 0.6 atrasado y la carga 2, 45 kvar con factor de potencia 0.8 atrasado (pp. 523–525).
Se piden la potencia compleja del conjunto, las corrientes de línea, y la potencia y la capacitancia de tres capacitores en delta que lleven el factor de potencia a 0.9 atrasado.

![Figura 12.22 del ejemplo 12.8, en dos partes. a) Tres conductores horizontales de los que se derivan, con puntos de conexión, dos cajas de carga balanceada (el libro rotula «Carga balanceada 1» las dos; la de la derecha es la carga 2). b) Las dos cargas reunidas en una caja «Carga combinada», y a la derecha tres capacitores C en delta: uno entre el conductor superior y el del medio, otro entre el del medio y el inferior, y el tercero entre el superior y el inferior.](img/cap12/fig-12-22.png)

**Planteo.**
Las cargas están en paralelo sobre las mismas tres líneas, y no se sabe ni importa cómo está conectada cada una: se suman sus potencias complejas, como en el capítulo 11.
De cada carga se da una potencia distinta (la activa de una, la reactiva de la otra) y el factor de potencia; con el triángulo de potencias se completan las otras dos.
La corriente de línea se obtiene de la potencia aparente total con $S = \sqrt3\,V_LI_L$, y su ángulo se mide respecto de la tensión de fase $\mathbf{V}_{an}$, que se toma como referencia.
El banco es una carga más en paralelo, puramente reactiva.

**Ecuaciones.**

$$
S_1 = \frac{P_1}{\cos\theta_1},
\qquad
S_2 = \frac{Q_2}{\operatorname{sen}\theta_2},
\qquad
\mathbf{S} = \mathbf{S}_1 + \mathbf{S}_2,
\qquad
I_L = \frac{S}{\sqrt3\,V_L}
$$

$$
Q_C = P(\tan\theta_{\text{antiguo}} - \tan\theta_{\text{nuevo}}),
\qquad
C = \frac{Q_C/3}{\omega V_L^2}
$$

La última usa la tensión de línea porque, en delta, cada capacitor está conectado entre dos líneas.

**Solución.**

- a) Con $\cos\theta_1 = 0.6$, $\operatorname{sen}\theta_1 = 0.8$: $S_1 = 30/0.6 = 50$ kVA y $Q_1 = 50(0.8) = 40$ kvar.
  Con $\cos\theta_2 = 0.8$, $\operatorname{sen}\theta_2 = 0.6$: $S_2 = 45/0.6 = 75$ kVA y $P_2 = 75(0.8) = 60$ kW.

$$
\mathbf{S} = (30 + j40) + (60 + j45) = 90 + j85 = 123.79\angle 43.36^\circ\,\text{kVA}
$$

El conjunto toma 90 kW y 85 kvar, con factor de potencia $\cos 43.36^\circ = 0.727$ atrasado.

- b) La corriente de línea y, con $\mathbf{V}_{an}$ de referencia, sus tres fasores:

$$
I_L = \frac{123\,790}{\sqrt3\,(240\,000)} = 297.8\,\text{mA},
\qquad
\mathbf{I}_a = 297.8\angle{-43.36^\circ}\,\text{mA}
$$

$$
\mathbf{I}_b = 297.8\angle{-163.36^\circ}\,\text{mA},
\qquad
\mathbf{I}_c = 297.8\angle 76.64^\circ\,\text{mA}
$$

La corriente es de una fracción de ampere porque las cargas son pequeñas para una línea de 240 kV.

- c) Con $\theta_{\text{nuevo}} = \cos^{-1}0.9 = 25.84^\circ$, $\tan 43.36^\circ = 0.9444$ y $\tan 25.84^\circ = 0.4843$:

$$
Q_C = 90\,(0.9444 - 0.4843) = 41.41\,\text{kvar},
\qquad
\frac{Q_C}{3} = 13.80\,\text{kvar por capacitor}
$$

$$
C = \frac{13\,804}{(2\pi \cdot 60)(240\,000)^2} = 635.7\,\text{pF}
$$

(el libro redondea $Q_C/3$ a 13.8 kvar y escribe 635.5 pF).

**Verificación.**
Las corrientes de las dos cargas, calculadas por separado, deben sumar la del conjunto: $I_{L1} = 50\,000/(\sqrt3 \cdot 240\,000) = 120.28$ mA a −53.13° e $I_{L2} = 180.42$ mA a −36.87°, es decir $(72.17 - j96.23) + (144.34 - j108.25) = 216.51 - j204.48 = 297.8\angle{-43.36^\circ}$ mA.
Con el banco, la potencia reactiva baja a $85 - 41.41 = 43.59$ kvar y la potencia compleja es $90 + j43.59 = 100.0\angle 25.84^\circ$ kVA, con $\cos 25.84^\circ = 0.9$.
La corriente de línea baja a $100\,000/(\sqrt3 \cdot 240\,000) = 240.6$ mA.
Lo mismo se obtiene con corrientes: cada capacitor, de reactancia $1/(\omega C) = 4.1728\,\text{M}\Omega$, lleva $240\,000/4.1728\,\text{M}\Omega = 57.515$ mA, y el banco toma de cada línea $\sqrt3(57.515) = 99.62$ mA adelantados 90° respecto de $\mathbf{V}_{an}$; sumados a la corriente de las cargas, $216.51 - j204.48 + j99.62 = 216.51 - j104.86 = 240.6\angle{-25.84^\circ}$ mA.
El mismo banco en estrella necesitaría $3C = 1907$ pF por rama, a la tensión de fase de 138.6 kV.
En ngspice, con cada carga representada como una estrella de impedancia constante que a 240 kV toma su potencia ($\mathbf{Z} = V_p^2/\mathbf{S}^*$ por fase: $691.2 + j921.6$ kΩ para la carga 1 y $614.4 + j460.8$ kΩ para la carga 2, a 60 Hz), la fuente entrega $90.000 + j85.000$ kVA con 297.80 mA de línea a −43.36°; con el banco de 635.68 pF por capacitor, la potencia reactiva baja 41.41 kvar y el factor de potencia resulta 0.9000.

??? example "Código del ejemplo 12.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_8.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_8.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_8.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 12.8, p. 524, dice que cada corriente de línea se atrasa 53.13° (y 36.87°) de la tensión de línea; debe decir de la tensión de fase $\mathbf{V}_{an}$, porque $\theta$ es el ángulo de la impedancia y respecto de $\mathbf{V}_{ab}$ el atraso es $\theta + 30^\circ$.

!!! warning "Errata del libro"
    Ejemplo 12.8, p. 525, dice $C = 13\,800/[(2\pi 60)(240\,000)]$; debe decir $(240\,000)^2$ en el denominador, porque $Q = \omega CV^2$ y los 635.5 pF del libro se obtienen con el cuadrado.

!!! warning "Errata del libro"
    Figura 12.22a, p. 524, dice «Carga balanceada 1» en la caja de la derecha; debe decir «Carga balanceada 2», porque el ejemplo 12.8 tiene dos cargas distintas, la de 30 kW con fp 0.6 y la de 45 kvar con fp 0.8.

#### Problema de práctica 12.8: dos cargas a 840 V y el factor de potencia unitario

Las dos cargas balanceadas de la figura 12.22a se alimentan con una línea de 840 V eficaces a 60 Hz, en secuencia abc: la carga 1 es una estrella de $30 + j40\,\Omega$ por fase y la carga 2, un motor que toma 48 kW con factor de potencia 0.8 atrasado.
Se piden la potencia compleja del conjunto, la potencia reactiva de cada uno de los tres capacitores en delta que llevan el factor de potencia a la unidad, y la corriente de línea con factor de potencia unitario (p. 525).
Respuesta del libro: a) $56.47 + j47.29$ kVA; b) 15.7 kvar; c) 38.813 A.

![Figura 12.22 del problema de práctica 12.8, en dos partes. a) Tres conductores de 840 V de los que se derivan dos cajas de carga balanceada: la carga 1, una estrella de 30 + j40 Ω por fase, y la carga 2, el motor de 48 kW con fp 0.8 (el libro rotula «Carga balanceada 1» las dos). b) Las dos cargas reunidas en una caja «Carga combinada» y, a la derecha, tres capacitores C en delta entre los conductores.](img/cap12/fig-12-22.png)

*Planteo.*
De la carga 1 se conoce la impedancia: su potencia es la de una estrella con la tensión de fase $V_p = 840/\sqrt3 = 484.97$ V, $\mathbf{S}_1 = 3V_p^2/\mathbf{Z}_1^* = V_L^2/\mathbf{Z}_1^*$.
De la carga 2 se conocen la potencia activa y el factor de potencia, y el triángulo de potencias da la reactiva.
Para llevar el factor de potencia a la unidad, el banco entrega toda la potencia reactiva del conjunto; en delta, cada capacitor tiene aplicada la tensión de línea.

*Ecuaciones.*

$$
\mathbf{S}_1 = \frac{V_L^2}{\mathbf{Z}_1^*},
\qquad
\mathbf{S}_2 = P_2 + jP_2\tan\theta_2,
\qquad
Q_C = \frac{Q_1 + Q_2}{3}\ \text{por capacitor},
\qquad
I_L = \frac{P}{\sqrt3\,V_L}
$$

*Solución.*

- a) $\mathbf{S}_1 = 840^2/(30 - j40) = 705\,600\,(30 + j40)/2500 = 8467.2 + j11\,289.6$ VA y $\mathbf{S}_2 = 48 + j48(0.75) = 48 + j36$ kVA:

$$
\mathbf{S} = \mathbf{S}_1 + \mathbf{S}_2 = 56.467 + j47.290 = 73.654\angle 39.95^\circ\,\text{kVA}
$$

El factor de potencia del conjunto es $\cos 39.95^\circ = 0.7667$ atrasado.

- b) Los tres capacitores entregan los 47.290 kvar, $Q_C = 47.290/3 = 15.763$ kvar cada uno (el libro escribe 15.7 kvar).
  Cada capacitor tiene 840 V, de modo que $C = 15\,763/[(2\pi \cdot 60)(840)^2] = 59.26\,\mu\text{F}$.
- c) Con el banco, la potencia aparente es la activa, 56.467 kVA:

$$
I_L = \frac{56\,467}{\sqrt3\,(840)} = 38.811\,\text{A}
$$

(el libro escribe 38.813 A), frente a $73\,654/(\sqrt3 \cdot 840) = 50.62$ A sin el banco.

*Verificación.*
Con corrientes, $\mathbf{V}_{an} = 484.97\angle 0^\circ$ V de referencia: la carga 1 toma $\mathbf{V}_{an}/\mathbf{Z}_1 = 9.700\angle{-53.13^\circ}$ A y el motor, $(\mathbf{S}_2/3\mathbf{V}_{an})^* = 41.239\angle{-36.87^\circ}$ A, que suman $38.811 - j32.503 = 50.62\angle{-39.95^\circ}$ A.
Cada capacitor, de reactancia $1/(\omega C) = 44.76\,\Omega$, lleva $840/44.76 = 18.77$ A, y el banco toma de cada línea $\sqrt3\,(18.77) = 32.50$ A adelantados 90° respecto de $\mathbf{V}_{an}$: la corriente de línea queda en $38.811\angle 0^\circ$ A.
En ngspice, con la carga 1 como 30 Ω en serie con 106.10 mH y el motor como una estrella de impedancia constante de $9.408 + j7.056\,\Omega$ (18.717 mH), la potencia es $56.467 + j47.290$ kVA y, con tres capacitores de 59.259 µF en delta, la corriente de línea es 38.811 A.

??? example "Código del problema de práctica 12.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_8.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_8.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_8.m"
        ```

### Ejemplo propio 12.4: un banco de capacitores en delta y su equivalente en estrella

Una planta alimentada en 220/380 V, 50 Hz, toma 150 kW con factor de potencia 0.75 inductivo (datos supuestos).
Se quiere llevar el factor de potencia a 0.95 con un banco trifásico de capacitores conectado en bornes de la planta.
Se pide la potencia del banco, la capacitancia por fase si se lo conecta en delta y si se lo conecta en estrella, y el efecto sobre la corriente de línea.

![Esquema propio del equivalente por fase del banco: la fuente Van de 219.4∠0° V, con el + arriba, representa la barra de 220/380 V y 50 Hz; la corriente de línea IL llega al nodo A, donde se divide entre el banco, un capacitor CY de 1829 µF que lleva la corriente IC hacia el neutro N, y la planta de 150 kW con fp 0.75, un resistor de 0.5415 Ω en serie con una bobina de j0.4776 Ω que lleva la corriente IP; un conductor inferior cierra el circuito por el neutro (datos supuestos).](img/cap12/esquema-banco-por-fase.png)

**Planteo.**
La potencia reactiva que hay que compensar se calcula como en el capítulo 11, con potencias trifásicas:

$$
Q_1 = P\tan\theta_1 = 150\tan 41.41^\circ = 132.29\,\text{kvar},
\qquad
Q_2 = P\tan\theta_2 = 150\tan 18.19^\circ = 49.30\,\text{kvar}
$$

$$
Q_C = Q_1 - Q_2 = 82.98\,\text{kvar},
\qquad
\text{por rama: } 27.66\,\text{kvar}
$$

Cada capacitor entrega $Q = \omega CV^2$ con la tensión que tiene aplicada, y ésa es la diferencia entre las dos conexiones.

![Esquema propio de las dos conexiones del banco. A la izquierda, en delta: de los terminales a, b y c salen tres conductores; un capacitor de 609.8 µF une a con b, otro une b con c, y el tercero une c con a por la derecha, de modo que cada uno queda entre dos líneas, a 380 V. A la derecha, en estrella: de cada terminal a, b y c sale un capacitor de 1829 µF hasta el neutro común N del banco, y cada uno queda a 219.4 V.](img/cap12/esquema-banco-conexiones.png)

**Solución.**
En **delta**, cada capacitor está entre dos líneas, a 380 V:

$$
C_\Delta = \frac{27\,660}{2\pi(50)(380)^2} = 609.8\,\mu\text{F},
\qquad
X_\Delta = 5.220\,\Omega,
\qquad
I_{\text{capacitor}} = \frac{380}{5.220} = 72.79\,\text{A}
$$

En **estrella**, cada capacitor está entre una línea y el neutro del banco, a $380/\sqrt3 = 219.4\,\text{V}$:

$$
C_Y = \frac{27\,660}{2\pi(50)(219.4)^2} = 1829\,\mu\text{F} = 3C_\Delta,
\qquad
X_Y = 1.740\,\Omega = \frac{X_\Delta}{3},
\qquad
I_{\text{capacitor}} = 126.08\,\text{A}
$$

La estrella necesita el triple de capacitancia, como predice $\mathbf{Z}_Y = \mathbf{Z}_\Delta/3$, pero cada unidad soporta sólo la tensión de fase.
Las dos versiones toman de la línea la misma corriente, 126.08 A, adelantada 90° respecto de la tensión de fase (en la delta, $\sqrt3 \cdot 72.79 = 126.08$ A).
El cálculo muestra el compromiso entre las dos: la delta necesita un tercio de la capacitancia, pero cada unidad debe soportar la tensión de línea; la estrella la reduce a la de fase, lo que importa más cuanto más alta es la tensión de la red.

La corriente de línea de la planta baja de

$$
I_{L1} = \frac{150\,\text{k}/0.75}{\sqrt3 \cdot 380} = \frac{200\,\text{kVA}}{658.2\,\text{V}} = 303.87\,\text{A}
\qquad\text{a}\qquad
I_{L2} = \frac{157.89\,\text{kVA}}{658.2\,\text{V}} = 239.90\,\text{A}
$$

y las pérdidas en el alimentador que llega a la planta, proporcionales a $I_L^2$, se multiplican por $(239.90/303.87)^2 = 0.623$: bajan un 38 % sin que cambie la potencia útil.

**Verificación.**
En el equivalente por fase, la planta es una impedancia en estrella $\mathbf{Z}_Y = V_p^2/\mathbf{S}_p^* = 0.5415 + j0.4776\,\Omega$, que con 219.4 V toma $303.87\angle{-41.41^\circ}$ A; el banco suma $j126.08$ A, y la corriente total es $227.90 - j74.91 = 239.90\angle{-18.19^\circ}$ A, con el factor de potencia buscado ($\cos 18.19^\circ = 0.95$).
En ngspice, con la planta como tres ramas *RL* en estrella y el banco como tres capacitores de 609.8 µF en delta o de 1829 µF en estrella, la corriente de línea es en los dos casos 239.90 A a −18.19° (y 303.87 A a −41.41° sin el banco).

??? example "Código del ejemplo propio 12.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/propio_12_4.cir"
        ```

    === "Python"

        ```python title="propio_12_4.py"
        --8<-- "src/course/apuntes/cap12/propio_12_4.py"
        ```

    === "Octave"

        ```matlab title="propio_12_4.m"
        --8<-- "src/course/apuntes/cap12/propio_12_4.m"
        ```

!!! note "El banco en el modelo de la red"
    En un flujo de potencia el banco es una susceptancia en derivación en la barra: $B = \omega C_Y = 1/X_Y = 0.5747\,\text{S}$ por fase, y su potencia trifásica es $Q = BV_L^2 = 0.5747 \cdot 380^2 = 82.98\,\text{kvar}$.
    La fórmula muestra una propiedad que importa al operar una red: un banco entrega una potencia reactiva proporcional al cuadrado de la tensión, de modo que aporta menos cuando la tensión baja y más se la necesita.

*Libro: sección 12.7, ecuaciones (12.41)–(12.58), figuras 12.21 y 12.22, ejemplos 12.6–12.8, pp. 519–525.*

## 12.8 Sistemas trifásicos desbalanceados

Un sistema queda **desbalanceado** por una de dos causas: las tensiones de la fuente no son iguales en módulo o no están separadas exactamente 120°, o las impedancias de carga no son iguales.
El libro trata el segundo caso, fuente balanceada y carga desbalanceada, que es el habitual en distribución: las cargas monofásicas de un barrio nunca se reparten exactamente igual entre las tres fases.
Sin simetría no hay equivalente por fase; el circuito se resuelve entero, con las herramientas del capítulo 10.

### Con neutro

En una carga en estrella desbalanceada con neutro (figura 12.23 del libro), si el neutro y las líneas tienen impedancia nula, cada impedancia tiene aplicada su tensión de fase y la ley de Ohm da las corrientes de línea:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{AN}}{\mathbf{Z}_A},
\qquad
\mathbf{I}_b = \frac{\mathbf{V}_{BN}}{\mathbf{Z}_B},
\qquad
\mathbf{I}_c = \frac{\mathbf{V}_{CN}}{\mathbf{Z}_C}
\tag{12.59}
$$

Ya no suman cero, y la diferencia circula por el neutro; la LCK en $N$ da

$$
\mathbf{I}_n = -(\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c)
\tag{12.60}
$$

con $\mathbf{I}_n$ dirigida hacia el nodo $N$ de la carga.

### Sin neutro: el corrimiento del neutro

Sin conductor de neutro, la LCK impone $\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = 0$, y el neutro de la carga deja de estar al potencial del de la fuente.
El libro resuelve este caso por mallas; por nodos es más corto, porque la única incógnita es la tensión $\mathbf{V}_{Nn}$ del neutro de la carga respecto del de la fuente.
La LCK en $N$, $\sum_k(\mathbf{V}_{kn} - \mathbf{V}_{Nn})\mathbf{Y}_k = 0$, da

$$
\mathbf{V}_{Nn} = \frac{\mathbf{Y}_A\mathbf{V}_{an} + \mathbf{Y}_B\mathbf{V}_{bn} + \mathbf{Y}_C\mathbf{V}_{cn}}{\mathbf{Y}_A + \mathbf{Y}_B + \mathbf{Y}_C}
$$

con $\mathbf{Y}_k = 1/\mathbf{Z}_k$ (es el teorema de Millman; si hay un neutro de admitancia $\mathbf{Y}_n$, se suma en el denominador).
Con la carga balanceada el numerador es $\mathbf{Y}(\mathbf{V}_{an} + \mathbf{V}_{bn} + \mathbf{V}_{cn}) = 0$ y se recupera $\mathbf{V}_{Nn} = 0$.
Cada fase de la carga queda con $\mathbf{V}_{kN} = \mathbf{V}_{kn} - \mathbf{V}_{Nn}$, y su corriente es $\mathbf{Y}_k\mathbf{V}_{kN}$.
Lo mismo se hace con las otras conexiones de tres conductores (Y-Δ, Δ-Δ, Δ-Y): las tensiones de línea las fija la fuente, y las corrientes se obtienen por mallas o por nodos.

La potencia de un sistema desbalanceado es la suma de las potencias de las tres fases, calculadas una por una con (12.46) o (12.49); ya no es el triple de una de ellas.

### Ejemplo 12.9 del libro: una estrella desbalanceada con neutro

La carga en estrella de la figura 12.23 tiene $\mathbf{Z}_A = 15\,\Omega$, $\mathbf{Z}_B = 10 + j5\,\Omega$ y $\mathbf{Z}_C = 6 - j8\,\Omega$, y recibe tensiones balanceadas de 100 V en secuencia acb; se piden las corrientes de línea y la de neutro (p. 526).

![Figura 12.23, la carga del ejemplo 12.9: cuatro terminales a la izquierda, por los que entran Ia, In, Ib e Ic; la impedancia ZA baja del terminal A al neutro N, ZB va de N al terminal B y ZC de N al terminal C; el conductor de neutro, con In, llega a N; las flechas VAN, VBN y VCN marcan las tensiones de fase de la carga; las fuentes no se dibujan.](img/cap12/fig-12-23.png)

**Planteo.**
El conductor de neutro, sin impedancia, mantiene el nodo $N$ al potencial del neutro de la fuente: cada impedancia tiene aplicada su tensión de fase, y las tres ramas se resuelven por separado.
En secuencia acb, con $\mathbf{V}_{AN}$ de referencia, la fase $c$ atrasa 120° y la $b$ adelanta 120°:

$$
\mathbf{V}_{AN} = 100\angle 0^\circ\,\text{V},
\qquad
\mathbf{V}_{BN} = 100\angle 120^\circ\,\text{V},
\qquad
\mathbf{V}_{CN} = 100\angle{-120^\circ}\,\text{V}
$$

Las corrientes de línea se toman hacia la carga y la de neutro, como en la figura, también hacia el nodo $N$.

**Ecuaciones.**
La ley de Ohm en cada rama, ecuación (12.59), y la LCK en $N$, ecuación (12.60): las cuatro corrientes entran a $N$ y su suma es nula.

$$
\mathbf{I}_a = \frac{\mathbf{V}_{AN}}{\mathbf{Z}_A},
\qquad
\mathbf{I}_b = \frac{\mathbf{V}_{BN}}{\mathbf{Z}_B},
\qquad
\mathbf{I}_c = \frac{\mathbf{V}_{CN}}{\mathbf{Z}_C},
\qquad
\mathbf{I}_n = -(\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c)
$$

**Solución.**
Con $\mathbf{Z}_B = 11.180\angle 26.57^\circ\,\Omega$ y $\mathbf{Z}_C = 10\angle{-53.13^\circ}\,\Omega$,

$$
\mathbf{I}_a = \frac{100\angle 0^\circ}{15} = 6.667\angle 0^\circ\,\text{A},
\qquad
\mathbf{I}_b = \frac{100\angle 120^\circ}{11.180\angle 26.57^\circ} = 8.944\angle 93.43^\circ\,\text{A}
$$

$$
\mathbf{I}_c = \frac{100\angle{-120^\circ}}{10\angle{-53.13^\circ}} = 10\angle{-66.87^\circ}\,\text{A}
$$

(el libro redondea la última cifra del ángulo de $\mathbf{I}_b$ y escribe 93.44°).
Para sumarlas se pasan a forma rectangular:

$$
\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = 6.667 + (-0.536 + j8.928) + (3.928 - j9.196) = 10.059 - j0.268\,\text{A}
$$

$$
\mathbf{I}_n = -10.059 + j0.268 = 10.06\angle 178.47^\circ\,\text{A}
$$

(el libro, que suma valores de dos decimales, escribe 178.4°).
Las tres corrientes tienen módulos distintos y no están a 120°: la corriente de neutro es mayor que la de cualquiera de las líneas.

**Verificación.**
La potencia compleja de la carga se calcula de dos maneras independientes.
Con las tensiones y las corrientes, $\sum\mathbf{V}_{kN}\mathbf{I}_k^* = 666.7 + (800 + j400) + (600 - j800) = 2066.7 - j400$ VA.
Con las impedancias, $|\mathbf{I}_a|^2(15) + |\mathbf{I}_b|^2(10 + j5) + |\mathbf{I}_c|^2(6 - j8) = 44.444(15) + 80.00(10 + j5) + 100(6 - j8)$, el mismo valor.
Si se quitara el neutro, el de la carga se correría a $\mathbf{V}_{Nn} = 47.80\angle{-12.48^\circ}$ V, según la fórmula de Millman con $\sum\mathbf{Y}_k = 0.2067 + j0.0400$ S; el numerador de esa fórmula es la suma de las tres corrientes calculadas arriba.
La secuencia influye en el resultado: con las mismas impedancias y secuencia abc, la corriente de neutro sería de 11.36 A.
Las tres lecturas de wattímetro de esta carga son el ejemplo 12.13.

??? example "Código del ejemplo 12.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_9.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_9.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_9.m"
        ```

#### Problema de práctica 12.9: una delta desbalanceada con tensiones de línea balanceadas

La carga en delta desbalanceada de la figura 12.24 se alimenta con tensiones de línea balanceadas de 200 V en secuencia positiva; se piden las corrientes de línea, con $\mathbf{V}_{ab}$ de referencia (p. 526).
Respuesta del libro: $18.05\angle{-41.06^\circ}$, $29.15\angle{-139.8^\circ}$ y $31.87\angle 74.27^\circ$ A.

![Figura 12.24 del problema de práctica 12.9: tres terminales a la izquierda con las corrientes Ia, Ib e Ic hacia la derecha llegan a los vértices A, B y C de una delta desbalanceada: de A a B, un resistor de 10 Ω en serie con un capacitor de −j5 Ω; de A a C, un resistor de 8 Ω en serie con una bobina de j6 Ω; de B a C, un resistor de 16 Ω.](img/cap12/fig-12-24.png)

*Planteo.*
Sin impedancia de línea, cada rama de la delta tiene aplicada una de las tensiones de línea, que son balanceadas aunque la carga no lo sea: $\mathbf{V}_{AB} = 200\angle 0^\circ$, $\mathbf{V}_{BC} = 200\angle{-120^\circ}$ y $\mathbf{V}_{CA} = 200\angle 120^\circ$ V.
Cada corriente de fase es su tensión sobre su impedancia, y la LCK en los vértices da las corrientes de línea, como en las ecuaciones (12.23).
El equivalente por fase no sirve: las tres ramas son distintas.

*Ecuaciones.*

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{AB}}{10 - j5},
\qquad
\mathbf{I}_{BC} = \frac{\mathbf{V}_{BC}}{16},
\qquad
\mathbf{I}_{CA} = \frac{\mathbf{V}_{CA}}{8 + j6}
$$

$$
\mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA},
\qquad
\mathbf{I}_b = \mathbf{I}_{BC} - \mathbf{I}_{AB},
\qquad
\mathbf{I}_c = \mathbf{I}_{CA} - \mathbf{I}_{BC}
$$

*Solución.*
Con $10 - j5 = 11.180\angle{-26.57^\circ}$ y $8 + j6 = 10\angle 36.87^\circ\,\Omega$,

$$
\mathbf{I}_{AB} = 17.889\angle 26.57^\circ = 16 + j8\,\text{A},
\qquad
\mathbf{I}_{BC} = 12.5\angle{-120^\circ} = -6.25 - j10.825\,\text{A},
\qquad
\mathbf{I}_{CA} = 20\angle 83.13^\circ = 2.392 + j19.856\,\text{A}
$$

$$
\mathbf{I}_a = 13.608 - j11.856 = 18.048\angle{-41.07^\circ}\,\text{A},
\qquad
\mathbf{I}_b = -22.25 - j18.825 = 29.145\angle{-139.77^\circ}\,\text{A}
$$

$$
\mathbf{I}_c = 8.642 + j30.682 = 31.876\angle 74.27^\circ\,\text{A}
$$

El libro redondea la última cifra y escribe 18.05 A a −41.06° y 31.87 A.

*Verificación.*
Las tres corrientes de línea suman cero, como exige una carga de tres conductores: $(13.608 - 22.25 + 8.642) + j(-11.856 - 18.825 + 30.682) = 0$.
El balance de potencia cierra: la carga absorbe $\mathbf{V}_{AB}\mathbf{I}_{AB}^* + \mathbf{V}_{BC}\mathbf{I}_{BC}^* + \mathbf{V}_{CA}\mathbf{I}_{CA}^* = (3200 - j1600) + 2500 + (3200 + j2400) = 8900 + j800$ VA, y una fuente en estrella con esas tensiones de línea ($\mathbf{V}_{an} = 115.47\angle{-30^\circ}$ V) entrega $\sum\mathbf{V}_{kn}\mathbf{I}_k^* = 8900 + j800$ VA.
Las potencias activas son las de los resistores: $17.889^2(10) = 3200$ W, $12.5^2(16) = 2500$ W y $20^2(8) = 3200$ W.
En ngspice, con esa fuente en estrella y la delta a $\omega = 1$ rad/s, las corrientes de fase y de línea coinciden con las de arriba.

??? example "Código del problema de práctica 12.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_9.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_9.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_9.m"
        ```

### Ejemplo 12.10 del libro: una estrella de tres conductores con L, R y C

La estrella de la figura 12.25 tiene $j5\,\Omega$ en la fase $A$, $10\,\Omega$ en la $B$ y $-j10\,\Omega$ en la $C$, sin neutro, alimentada con 120 V eficaces en secuencia abc (pp. 527–528).
Se piden las corrientes de línea, la potencia compleja de la carga y la de la fuente.

![Figura 12.25: fuente en estrella con 120∠0° V rms en la fase a, 120∠−120° V rms en la b y 120∠120° V rms en la c, unidas en n; las líneas llegan a una carga en estrella sin neutro con j5 Ω en la rama A, 10 Ω en la B y −j10 Ω en la C, unidas en N; las corrientes de malla I1 (lazo de las fases a y b) e I2 (lazo de las fases b y c) giran en sentido horario.](img/cap12/fig-12-25.png)

**Planteo.**
El libro escribe dos ecuaciones de malla; aquí se resuelve por nodos, con la tensión del neutro de la carga como única incógnita, y se comparan los resultados.
Las admitancias son $\mathbf{Y}_A = 1/j5 = -j0.2$, $\mathbf{Y}_B = 0.1$ y $\mathbf{Y}_C = 1/(-j10) = j0.1\,\text{S}$, que suman $0.1 - j0.1\,\text{S}$.
La referencia es el neutro $n$ de la fuente, donde las tres tensiones de fase son conocidas; las corrientes de línea van de la fuente a la carga.

**Ecuaciones.**
Sin conductor de neutro, las tres corrientes de línea llegan al nodo $N$ y su suma es nula.
Cada una es la admitancia de su rama por la tensión que la rama tiene aplicada, que ya no es la de la fuente sino la diferencia con $\mathbf{V}_{Nn}$:

$$
\mathbf{Y}_A(\mathbf{V}_{an} - \mathbf{V}_{Nn}) + \mathbf{Y}_B(\mathbf{V}_{bn} - \mathbf{V}_{Nn}) + \mathbf{Y}_C(\mathbf{V}_{cn} - \mathbf{V}_{Nn}) = 0
$$

Es una ecuación con una incógnita, y despejada es la fórmula de Millman de esta sección.

**Solución.**
El numerador de Millman es $-j0.2(120) + 0.1(120\angle{-120^\circ}) + j0.1(120\angle 120^\circ) = -16.392 - j40.392$, y

$$
\mathbf{V}_{Nn} = \frac{-16.392 - j40.392}{0.1 - j0.1} = 120 - j283.92 = 308.24\angle{-67.09^\circ}\,\text{V}
$$

$$
\mathbf{I}_a = \frac{120 - \mathbf{V}_{Nn}}{j5} = \frac{j283.92}{j5} = 56.78\angle 0^\circ\,\text{A}
$$

$$
\mathbf{I}_b = \frac{120\angle{-120^\circ} - \mathbf{V}_{Nn}}{10} = -18 + j18 = 25.46\angle 135^\circ\,\text{A},
\qquad
\mathbf{I}_c = \frac{120\angle 120^\circ - \mathbf{V}_{Nn}}{-j10} = 42.76\angle{-155.10^\circ}\,\text{A}
$$

que son las corrientes que el libro obtiene por mallas ($\mathbf{I}_a = \mathbf{I}_1$, $\mathbf{I}_b = \mathbf{I}_2 - \mathbf{I}_1$, $\mathbf{I}_c = -\mathbf{I}_2$, con $\mathbf{I}_1 = 56.78$ A e $\mathbf{I}_2 = 42.76\angle 24.90^\circ$ A).
La carga absorbe

$$
\mathbf{S}_A = |\mathbf{I}_a|^2(j5) = j16\,122,
\qquad
\mathbf{S}_B = |\mathbf{I}_b|^2(10) = 6480,
\qquad
\mathbf{S}_C = |\mathbf{I}_c|^2(-j10) = -j18\,282\,\text{VA}
$$

$$
\mathbf{S}_L = 6480 - j2160\,\text{VA}
$$

y las fuentes, con la convención del libro de potencia absorbida ($\mathbf{S} = -\mathbf{V}\mathbf{I}^*$), $\mathbf{S}_a = -6814.2$, $\mathbf{S}_b = 790.6 - j2950.6$ y $\mathbf{S}_c = -456.5 + j5110.6\,\text{VA}$, que suman $-6480 + j2160\,\text{VA}$: se cumple la conservación de la potencia compleja.

**Lo que muestra el ejemplo.**
El neutro de la carga se corre 308 V, más que la tensión de la fuente, y las tres ramas quedan con 283.9 V, 254.6 V y 427.6 V en lugar de 120 V: la inductancia y la capacitancia de dos fases forman con la resistencia un circuito casi resonante.
Además, la fuente de la fase $b$ **absorbe** 790.6 W: en un sistema desbalanceado una fuente puede recibir potencia activa mientras las otras dos la entregan.

**Verificación.**
El camino del libro, por mallas, da las mismas corrientes.
Con $\mathbf{I}_1$ en el lazo de las fases $a$ y $b$ e $\mathbf{I}_2$ en el de las fases $b$ y $c$, las dos en sentido horario, la LTK da

$$
\begin{bmatrix} 10 + j5 & -10 \\ -10 & 10 - j10 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\begin{bmatrix} \mathbf{V}_{an} - \mathbf{V}_{bn} \\ \mathbf{V}_{bn} - \mathbf{V}_{cn} \end{bmatrix}
=
\begin{bmatrix} 207.85\angle 30^\circ \\ 207.85\angle{-90^\circ} \end{bmatrix}
$$

Los segundos miembros son tensiones de línea, y el resistor de 10 Ω de la fase $b$ es el elemento compartido.
Por Cramer, $\Delta = (10 + j5)(10 - j10) - 100 = 50 - j50$, $\Delta_1 = 2839.2 - j2839.2$ y $\Delta_2 = 2839.2 - j1039.2$, de donde $\mathbf{I}_1 = 56.78\angle 0^\circ$ A e $\mathbf{I}_2 = 38.78 + j18.00 = 42.76\angle 24.90^\circ$ A (el libro redondea la última cifra y escribe 42.75 A).
En ngspice ($\omega = 1$, 5 H y 0.1 F), las corrientes de las tres fuentes son 56.78 A, 25.46 A y 42.76 A con los ángulos de arriba, y el nodo neutro de la carga queda a 308.24 V con −67.09°.
El libro, que redondea las corrientes, da $j16\,120$, $-j18\,276$ y $6480 - j2156$ VA.

??? example "Código del ejemplo 12.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_10.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_10.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_10.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 12.10, p. 528, dice $\mathbf{S}_c = -\mathbf{V}_{bn}\mathbf{I}_c^*$; debe decir $\mathbf{S}_c = -\mathbf{V}_{cn}\mathbf{I}_c^*$, porque es la potencia de la fuente de la fase $c$; el valor que usa, $120\angle 120^\circ$, es el de $\mathbf{V}_{cn}$, y el resultado es correcto.

#### Problema de práctica 12.10: una fuente en delta y una delta desbalanceada

Se piden las corrientes de línea del circuito desbalanceado de la figura 12.26 y la potencia activa que absorbe la carga (p. 528).
Respuesta del libro: $64\angle 80.1^\circ$, $38.1\angle{-60^\circ}$ y $42.5\angle 225^\circ$ A; 4.84 kW.

![Figura 12.26 del problema de práctica 12.10: a la izquierda, una fuente en delta con los vértices a arriba, c abajo a la izquierda y b abajo a la derecha: entre a y b, una fuente de 220∠0° V eficaces con el + del lado de a; entre a y c, una de 220∠−120° V con el + del lado de c; entre c y b, una de 220∠120° V con el + del lado de b. Un conductor superior une a con el vértice A de la carga, uno intermedio une b con B y uno inferior une c con C. La carga es una delta: un capacitor de −j5 Ω de A a B, un resistor de 10 Ω de A a C y una bobina de j10 Ω de B a C.](img/cap12/fig-12-26.png)

*Planteo.*
Las polaridades de la figura dan $\mathbf{V}_{ab} = 220\angle 0^\circ$, $\mathbf{V}_{bc} = 220\angle 120^\circ$ y $\mathbf{V}_{ca} = 220\angle{-120^\circ}$ V: suman cero, y la secuencia es la negativa (acb).
Los conductores no tienen impedancia, así que cada rama de la carga tiene aplicada una tensión de la fuente: la de $AB$, $\mathbf{V}_{ab}$; la de $BC$, $\mathbf{V}_{bc}$; la de $AC$, $\mathbf{V}_{ac} = -\mathbf{V}_{ca} = 220\angle 60^\circ$ V.
Las corrientes de línea salen de la LCK en los vértices de la carga, con las corrientes de rama de $A$ a $B$, de $B$ a $C$ y de $A$ a $C$.

*Ecuaciones.*

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{ab}}{-j5},
\qquad
\mathbf{I}_{BC} = \frac{\mathbf{V}_{bc}}{j10},
\qquad
\mathbf{I}_{AC} = \frac{\mathbf{V}_{ac}}{10}
$$

$$
\mathbf{I}_a = \mathbf{I}_{AB} + \mathbf{I}_{AC},
\qquad
\mathbf{I}_b = \mathbf{I}_{BC} - \mathbf{I}_{AB},
\qquad
\mathbf{I}_c = -\mathbf{I}_{AC} - \mathbf{I}_{BC}
$$

*Solución.*

$$
\mathbf{I}_{AB} = 44\angle 90^\circ = j44\,\text{A},
\qquad
\mathbf{I}_{BC} = 22\angle 30^\circ = 19.053 + j11\,\text{A},
\qquad
\mathbf{I}_{AC} = 22\angle 60^\circ = 11 + j19.053\,\text{A}
$$

$$
\mathbf{I}_a = 11 + j63.053 = 64.00\angle 80.10^\circ\,\text{A},
\qquad
\mathbf{I}_b = 19.053 - j33 = 38.11\angle{-60^\circ}\,\text{A},
\qquad
\mathbf{I}_c = -30.053 - j30.053 = 42.50\angle{-135^\circ}\,\text{A}
$$

El ángulo −135° es el 225° del libro.
Sólo la rama de 10 Ω absorbe potencia activa:

$$
P = |\mathbf{I}_{AC}|^2(10) = 22^2(10) = 4840\,\text{W}
$$

*Verificación.*
Las tres corrientes de línea suman cero: $(11 + 19.053 - 30.053) + j(63.053 - 33 - 30.053) = 0$.
La potencia compleja de la carga, $\mathbf{V}_{ab}\mathbf{I}_{AB}^* + \mathbf{V}_{bc}\mathbf{I}_{BC}^* + \mathbf{V}_{ac}\mathbf{I}_{AC}^* = -j9680 + j4840 + 4840 = 4840 - j4840$ VA, tiene la misma parte real; el capacitor entrega 9680 var y la bobina absorbe 4840.
En ngspice, con las tres fuentes en delta (1 µΩ en serie con cada una, el vértice $c$ como referencia) y la carga a $\omega = 1$ rad/s, las corrientes de línea son las de arriba y la potencia del resistor, 4840 W.

??? example "Código del problema de práctica 12.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_10.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_10.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_10.m"
        ```

### Ejemplo propio 12.6: una carga desbalanceada de cuatro hilos y el neutro cortado

Un tablero de 220/380 V, 50 Hz, de cuatro conductores alimenta tres grupos de cargas monofásicas conectadas entre fase y neutro (datos supuestos): en la fase $a$, 4.4 kW resistivos; en la $b$, 2.2 kW resistivos; en la $c$, 3.3 kVA con factor de potencia 0.8 inductivo, todos a 220 V.
Se desprecian las impedancias de los conductores y se toma $\mathbf{V}_{an} = 220\angle 0^\circ$ V en secuencia abc.
Se pide la corriente de neutro y lo que sucede si el neutro se corta entre el tablero y las cargas.

![Esquema propio de la carga de cuatro hilos: a la izquierda, tres fuentes con el − en el neutro n del tablero y el + en a, b y c, de 220∠0°, 220∠−120° y 220∠120° V; las líneas, con Ia, Ib e Ic hacia la derecha, llegan a las cargas A, B y C, que terminan en el neutro común N: en la fase a un resistor de 11 Ω (4.4 kW), en la b uno de 22 Ω (2.2 kW) y en la c un resistor de 11.73 Ω en serie con una bobina de j8.80 Ω (3.3 kVA con fp 0.8); un conductor inferior, el neutro, vuelve de N a n con la corriente Ia + Ib + Ic y tiene un interruptor abierto rotulado «corte», que representa la segunda parte del ejemplo (datos supuestos).](img/cap12/esquema-cuatro-hilos.png)

**Planteo.**
Las impedancias se obtienen de $|\mathbf{Z}| = V_p^2/S$ por fase: $\mathbf{Z}_A = 220^2/4400 = 11\,\Omega$, $\mathbf{Z}_B = 22\,\Omega$ y $\mathbf{Z}_C = (220^2/3300)\angle 36.87^\circ = 14.67\angle 36.87^\circ = 11.73 + j8.80\,\Omega$.

**Solución con neutro.**
Cada carga tiene su tensión de fase:

$$
\mathbf{I}_a = \frac{220\angle 0^\circ}{11} = 20\angle 0^\circ,
\qquad
\mathbf{I}_b = \frac{220\angle{-120^\circ}}{22} = 10\angle{-120^\circ},
\qquad
\mathbf{I}_c = \frac{220\angle 120^\circ}{14.67\angle 36.87^\circ} = 15\angle 83.13^\circ\,\text{A}
$$

$$
\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = 16.79 + j6.23 = 17.91\angle 20.36^\circ\,\text{A}
$$

es la corriente que vuelve al tablero por el neutro: del mismo orden que las de fase, y por eso el neutro de una red de baja tensión no puede tratarse como un conductor auxiliar de menor sección.
La potencia total es $4400 + 2200 + (2640 + j1980) = 9240 + j1980\,\text{VA}$.

**Solución con el neutro cortado.**
Ahora $\mathbf{V}_{Nn}$ se obtiene de Millman con $\mathbf{Y}_A = 1/11$, $\mathbf{Y}_B = 1/22$ e $\mathbf{Y}_C = 1/(11.73 + j8.80)\,\text{S}$:

$$
\mathbf{V}_{Nn} = 91.75\angle 32.45^\circ\,\text{V}
$$

$$
\mathbf{V}_{AN} = 150.8\angle{-19.05^\circ},
\qquad
\mathbf{V}_{BN} = 304.3\angle{-128.01^\circ},
\qquad
\mathbf{V}_{CN} = 234.7\angle 142.99^\circ\,\text{V}
$$

Las corrientes pasan a 13.71 A, 13.83 A y 16.00 A (ahora suman cero), y las potencias a 2068 W, 4210 W y 3005 W.
La fase menos cargada (la de mayor impedancia, $b$) recibe la mayor tensión: 304 V, un 38 % más que la nominal, y sus artefactos disipan casi el doble de su potencia; la más cargada queda con 151 V.
Las tensiones **entre líneas** no cambian (siguen siendo de 380 V), porque el corrimiento del neutro es el mismo para las tres fases y se cancela en las diferencias: sólo resultan afectadas las cargas conectadas entre fase y neutro.
Por eso es práctica habitual que el neutro de una red de distribución no lleve fusibles ni interruptores que lo abran solo: un neutro cortado deja a los artefactos de las fases menos cargadas con una sobretensión que puede dañarlos.

![Gráfica propia: diagrama fasorial del ejemplo del neutro cortado. Desde el neutro de la fuente n salen las tensiones de fase de 220 V a 0°, −120° y 120°, cuyas puntas a, b y c forman el triángulo de las tensiones de línea de 381 V. El neutro de la carga N está corrido 91.75 V a 32.45° respecto de n; desde N, las tensiones de las cargas llegan a los mismos vértices: 150.8 V hacia a, 304.3 V hacia b y 234.7 V hacia c.](img/cap12/grafica-neutro-cortado.png)

**Verificación.**
Con el neutro, la suma de las tres corrientes de fase iguala la corriente de un generador de 0 V puesto en el conductor de neutro en ngspice (17.91 A a 20.36°).
Sin el neutro (el nodo $N$ unido a tierra por 1 GΩ), ngspice da $\mathbf{V}_{Nn} = 91.75\angle 32.45^\circ$ V y las tres tensiones de carga de arriba.
La potencia total de la carga con el neutro cortado, $9282.9 + j2253.7\,\text{VA}$, es la suma de $|\mathbf{V}_{kN}|^2\mathbf{Y}_k^*$ de las tres fases.

??? example "Código del ejemplo propio 12.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/propio_12_6.cir"
        ```

    === "Python"

        ```python title="propio_12_6.py"
        --8<-- "src/course/apuntes/cap12/propio_12_6.py"
        ```

    === "Octave"

        ```matlab title="propio_12_6.m"
        --8<-- "src/course/apuntes/cap12/propio_12_6.m"
        ```

### Más allá del libro: componentes simétricas

Una nota al margen de la p. 525 menciona el método de las **componentes simétricas** como la técnica especial para los sistemas desbalanceados, fuera del alcance del libro.
Es la herramienta con que la ingeniería de potencia calcula los cortocircuitos asimétricos y mide el desbalance, y su fundamento se resume en una página.

**El operador $a$.**
Se define $a = 1\angle 120^\circ = -\tfrac12 + j\tfrac{\sqrt3}{2}$, el número que gira un fasor 120° sin cambiar su módulo.
Cumple $a^2 = 1\angle 240^\circ = 1\angle{-120^\circ}$, $a^3 = 1$ y

$$
1 + a + a^2 = 0
$$

que es la ecuación (12.5) escrita con el operador.
Un conjunto balanceado de secuencia positiva es $(\mathbf{V}, a^2\mathbf{V}, a\mathbf{V})$; uno de secuencia negativa, $(\mathbf{V}, a\mathbf{V}, a^2\mathbf{V})$.

**La descomposición.**
El teorema de Fortescue dice que tres fasores cualesquiera $\mathbf{I}_a$, $\mathbf{I}_b$, $\mathbf{I}_c$ son, de una sola manera, la suma de tres conjuntos simétricos: uno de **secuencia cero** (tres fasores iguales, $\mathbf{I}_0$), uno de **secuencia positiva** (abc, a partir de $\mathbf{I}_1$) y uno de **secuencia negativa** (acb, a partir de $\mathbf{I}_2$):

$$
\begin{bmatrix} \mathbf{I}_a \\ \mathbf{I}_b \\ \mathbf{I}_c \end{bmatrix}
=
\begin{bmatrix} 1 & 1 & 1 \\ 1 & a^2 & a \\ 1 & a & a^2 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_0 \\ \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix},
\qquad
\begin{bmatrix} \mathbf{I}_0 \\ \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\frac13
\begin{bmatrix} 1 & 1 & 1 \\ 1 & a & a^2 \\ 1 & a^2 & a \end{bmatrix}
\begin{bmatrix} \mathbf{I}_a \\ \mathbf{I}_b \\ \mathbf{I}_c \end{bmatrix}
$$

La inversa se obtiene de $1 + a + a^2 = 0$: al multiplicar las dos matrices, los productos cruzados son sumas $1 + a + a^2$ y se anulan.
Tres consecuencias son inmediatas:

- $\mathbf{I}_0 = (\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c)/3$, de modo que la corriente de neutro es $3\mathbf{I}_0$: el neutro (o la tierra) es el único camino de la secuencia cero, y un sistema de tres conductores no puede llevarla;
- un sistema balanceado de secuencia positiva sólo tiene $\mathbf{I}_1$; el equivalente por fase de la sección 12.3 es, en este lenguaje, la **red de secuencia positiva**;
- la secuencia negativa produce en los motores un campo que gira al revés y los calienta; el cociente $|\mathbf{I}_2|/|\mathbf{I}_1|$ (o $|\mathbf{V}_2|/|\mathbf{V}_1|$ para las tensiones) es la medida habitual del desbalance.

### Ejemplo propio 12.7: las componentes simétricas de la carga de cuatro hilos

Se descomponen las corrientes del ejemplo propio 12.6, primero con el neutro y después con el neutro cortado.

**Planteo.**
Las tensiones del tablero forman un conjunto balanceado de secuencia positiva, y el desbalance está sólo en las corrientes.
Cada conjunto de tres corrientes de fase se multiplica por la matriz inversa de Fortescue: $\mathbf{I}_0$ es el promedio de las tres, y $\mathbf{I}_1$ e $\mathbf{I}_2$ son los promedios después de girar $\mathbf{I}_b$ e $\mathbf{I}_c$ con $a$ y $a^2$ en un orden o en el otro.
Con el neutro cortado se descomponen también las tensiones de las cargas, para ver cómo aparece el corrimiento del neutro.

**Con neutro.**
Con $\mathbf{I}_a = 20\angle 0^\circ$, $\mathbf{I}_b = 10\angle{-120^\circ}$ e $\mathbf{I}_c = 15\angle 83.13^\circ$ A,

$$
\mathbf{I}_0 = 5.971\angle 20.36^\circ,
\qquad
\mathbf{I}_1 = 14.318\angle{-12.09^\circ} = 14 - j3,
\qquad
\mathbf{I}_2 = 1.006\angle 66.46^\circ\,\text{A}
$$

$3\mathbf{I}_0 = 17.91\angle 20.36^\circ$ A es la corriente de neutro calculada antes.
La componente positiva tiene una interpretación directa: como las tensiones de la fuente son puramente de secuencia positiva, sólo $\mathbf{I}_1$ transporta potencia, y $3\mathbf{V}_{an}\mathbf{I}_1^* = 3(220)(14 + j3) = 9240 + j1980\,\text{VA}$ es la potencia total de la carga.
El desbalance de corriente es $|\mathbf{I}_2|/|\mathbf{I}_1| = 7.0\,\%$.

La gráfica forma cada corriente de fase punta con cola: primero $\mathbf{I}_0$, igual en las tres fases; después $\mathbf{I}_1$, girada 0°, −120° o 120°; al final $\mathbf{I}_2$, girada en sentido opuesto y apenas visible.

![Gráfica propia: las corrientes de la carga de cuatro hilos con neutro, Ia de 20 A, Ib de 10 A e Ic de 15 A, dibujadas a trazos desde el origen, y cada una reconstruida punta con cola como suma de tres fasores: la componente de secuencia cero I0 de 5.97 A a 20.36°, común a las tres fases; la de secuencia positiva I1 de 14.32 A, girada 0°, −120° o 120° según la fase; y la de secuencia negativa I2 de 1.01 A, muy corta, girada en sentido opuesto.](img/cap12/grafica-componentes-simetricas.png)

**Con el neutro cortado.**
Las corrientes de carga dan $\mathbf{I}_0 = 0$ (no hay camino para ella), $\mathbf{I}_1 = 14.474\angle{-13.65^\circ}$ e $\mathbf{I}_2 = 1.531\angle{-136.11^\circ}$ A.
Las tensiones de las cargas, $\mathbf{V}_{AN}$, $\mathbf{V}_{BN}$, $\mathbf{V}_{CN}$, tienen $\mathbf{V}_1 = 220\angle 0^\circ$, $\mathbf{V}_2 = 0$ y $\mathbf{V}_0 = 91.75\angle{-147.55^\circ} = -\mathbf{V}_{Nn}$: el corrimiento del neutro es una tensión de secuencia cero pura, que se suma igual a las tres fases y desaparece de las tensiones de línea.

**Verificación.**
En Python, con la matriz de Fortescue y su inversa: $A^{-1}A$ es la identidad, la reconstrucción devuelve las tres corrientes originales, un conjunto abc de 10 A da $(0, 10, 0)$ y uno acb da $(0, 0, 10)$.
Los valores de las componentes se obtienen de las corrientes que ngspice confirmó en el ejemplo propio 12.6.

??? example "Código del ejemplo propio 12.7"

    === "Python"

        ```python title="propio_12_7.py"
        --8<-- "src/course/apuntes/cap12/propio_12_7.py"
        ```

    === "Octave"

        ```matlab title="propio_12_7.m"
        --8<-- "src/course/apuntes/cap12/propio_12_7.m"
        ```

!!! note "Para qué sirven en una red"
    En el análisis de fallas cada componente tiene su propia red: la de secuencia positiva es el modelo por fase habitual, la negativa es similar (las líneas tienen la misma impedancia para las dos secuencias, no así los generadores), y la de secuencia cero depende de cómo estén puestos a tierra los neutros y de las conexiones de los transformadores (una delta la bloquea).
    Un cortocircuito de una fase a tierra conecta las tres redes en serie; uno trifásico involucra sólo la positiva.

*Libro: sección 12.8, ecuaciones (12.59) y (12.60), figuras 12.23–12.26, ejemplos 12.9 y 12.10, pp. 525–528; componentes simétricas, nota al margen de la p. 525 (el desarrollo es de estos apuntes).*

## 12.9 PSpice para circuitos trifásicos

Un circuito trifásico se simula como cualquier circuito de ca de una frecuencia: cada fuente de fase es una fuente de tensión senoidal con su módulo y su fase, y se hace un barrido de ca de un solo punto en la frecuencia de la red.
En ngspice, que es el simulador de estos apuntes, la fuente de 100 V a −120° se escribe `Vb b 0 AC 100 -120`, y el análisis es `ac lin 1 60 60`; las tensiones y corrientes se obtienen como números complejos (parte real e imaginaria).

Una fuente en delta presenta dos problemas, y el libro da la solución de cada uno:

- las tres fuentes forman un lazo de fuentes de tensión, que el simulador no admite (la corriente del lazo queda indeterminada); se pone en serie con cada fuente una resistencia despreciable, por ejemplo 1 µΩ;
- la delta no tiene un nodo natural para la tierra (nodo 0); se agregan tres resistencias grandes en estrella, por ejemplo de 1 MΩ, desde los vértices hasta el nodo 0.

!!! warning "Los nombres de nodos no distinguen mayúsculas"
    En SPICE el nodo `A` y el nodo `a` son el mismo.
    La notación del libro ($a$ en la fuente, $A$ en la carga) cortocircuita las líneas si se copia sin cambios en una netlist; hay que nombrar distinto los nodos de la carga (`xa`, `xb`, `xc`).

Cuando las impedancias se dan como números y no como inductancias y capacitancias, el libro simula a $\omega = 1\,\text{rad/s}$ ($f = 1/2\pi = 0.159155$ Hz), donde $L = X_L$ en henrys y $C = 1/|X_C|$ en faradios.

### Ejemplo 12.11 del libro: un Y-Δ a 60 Hz

El ejemplo simula un Y-Δ con fuentes de 100 V, líneas de 1 Ω y una delta de 100 Ω en serie con 0.2 H por rama, y pide $\mathbf{I}_{aA}$, $\mathbf{V}_{AB}$ e $\mathbf{I}_{AC}$ (pp. 529–530).

![Figura 12.27 del ejemplo 12.11: tres fuentes de 100∠0°, 100∠−120° y 100∠120° V con el − en el neutro n y el + hacia los terminales a, b y c; cada línea tiene un resistor de 1 Ω hasta A, B y C; la delta está dibujada en escalera: 100 Ω en serie con 0.2 H de A a B, lo mismo de B a C, y la tercera rama, 100 Ω en serie con 0.2 H, une A con C por la derecha.](img/cap12/fig-12-27.png)

**Planteo.**
Cada fuente de fase es una fuente de ca con su módulo y su ángulo, y el análisis es un barrido de un solo punto en 60 Hz.
A esa frecuencia el inductor de 0.2 H tiene una reactancia $\omega L = 2\pi(60)(0.2) = 75.40\,\Omega$, pero al simulador se le da la inductancia.
Las tres magnitudes pedidas tienen cada una su referencia: $\mathbf{I}_{aA}$ va de la fuente a la carga por la línea $a$; $\mathbf{V}_{AB}$ es la tensión entre dos vértices de la carga, después de la caída en las líneas; $\mathbf{I}_{AC}$ recorre la tercera rama de $A$ hacia $C$, en sentido opuesto a la $\mathbf{I}_{CA}$ de la sección 12.4.
Los vértices de la carga se nombran `xa`, `xb` y `xc`, para que no coincidan con los terminales de la fuente.

**Ecuaciones.**
El simulador plantea y resuelve las ecuaciones nodales del circuito completo.
Como el sistema está balanceado, el resultado se puede anticipar por fase, con la delta convertida en estrella y la línea en serie:

$$
\mathbf{I}_{aA} = \frac{\mathbf{V}_{an}}{1 + \mathbf{Z}_\Delta/3},
\qquad
\mathbf{V}_{AB} = \bigl(\mathbf{V}_{an} - 1\,\Omega \cdot \mathbf{I}_{aA}\bigr)\sqrt3\angle 30^\circ,
\qquad
\mathbf{I}_{AC} = -\mathbf{I}_{CA} = -\frac{\mathbf{V}_{AB}\angle 120^\circ}{\mathbf{Z}_\Delta}
$$

**Solución.**
Ésta es la netlist de ngspice equivalente al esquema de la figura 12.28 del libro:

```text
* Ejemplo 12.11: sistema Y-Δ balanceado a 60 Hz
* fuente en estrella, neutro en el nodo 0
Va a 0 AC 100 0
Vb b 0 AC 100 -120
Vc c 0 AC 100 120
* líneas de 1 ohm (nodos de la carga: xa, xb, xc)
R1 a xa 1
R2 b xb 1
R3 c xc 1
* delta de 100 ohm en serie con 0.2 H
RAB xa m1 100
LAB m1 xb 0.2
RBC xb m2 100
LBC m2 xc 0.2
RAC xa m3 100
LAC m3 xc 0.2
.control
ac lin 1 60 60
print -i(va) v(xa,xb) i(lac)
.endc
.end
```

La corriente de una fuente de ngspice se mide entrando por su borne positivo, y por eso la de línea es `-i(va)`.
La salida es $1.8964 - j1.3882$ A, $145.95 + j87.04$ V y $0.5475 - j1.2416$ A, es decir $\mathbf{I}_{aA} = 2.350\angle{-36.20^\circ}$ A, $\mathbf{V}_{AB} = 169.94\angle 30.81^\circ$ V e $\mathbf{I}_{AC} = 1.357\angle{-66.20^\circ}$ A, los valores del listado del libro.

**Verificación.**
A mano, por fase: $\mathbf{Z}_\Delta = 100 + j75.40 = 125.24\angle 37.02^\circ\,\Omega$, $\mathbf{Z}_\Delta/3 + 1 = 34.33 + j25.13 = 42.55\angle 36.20^\circ\,\Omega$, e $\mathbf{I}_a = 100/(34.33 + j25.13) = 2.350\angle{-36.20^\circ}$ A; la tensión de fase de la carga, $\mathbf{I}_a\mathbf{Z}_\Delta/3$, multiplicada por $\sqrt3\angle 30^\circ$ da $\mathbf{V}_{AB}$.
Con números: la tensión de fase en la carga es la de la fuente menos la caída en 1 Ω, $100 - (1.896 - j1.388) = 98.10 + j1.39 = 98.11\angle 0.81^\circ$ V, y $\mathbf{V}_{AB} = \sqrt3\,(98.11)\angle(0.81^\circ + 30^\circ) = 169.94\angle 30.81^\circ$ V.
La corriente de la rama $AB$ es $169.94\angle 30.81^\circ/125.24\angle 37.02^\circ = 1.357\angle{-6.20^\circ}$ A, que es $\mathbf{I}_{aA}$ dividida por $\sqrt3$ y adelantada 30°; la de la rama $CA$ está 120° más adelante, a 113.80°, y cambiarle el sentido resta 180°: $\mathbf{I}_{AC} = 1.357\angle{-66.20^\circ}$ A.
El balance de potencia activa también se cumple: las fuentes entregan $3(100)(2.3502)\cos 36.20^\circ = 568.92$ W, las líneas disipan $3(2.3502)^2(1) = 16.57$ W y la delta $3(1.3569)^2(100) = 552.35$ W.

??? example "Código del ejemplo 12.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_11.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_11.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_11.m"
        ```

#### Problema de práctica 12.11: un Y-Y balanceado a 100 Hz

En el circuito Y-Y balanceado de la figura 12.29, a 100 Hz, se piden la corriente de línea $\mathbf{I}_{bB}$ y la tensión de fase $\mathbf{V}_{AN}$; el libro pide hacerlo con PSpice (p. 530).
Respuesta del libro: $\mathbf{V}_{AN} = 100.9\angle 60.87^\circ$ V e $\mathbf{I}_{bB} = 8.547\angle{-91.27^\circ}$ A.

![Figura 12.29 del problema de práctica 12.11: a la izquierda, tres fuentes con el − en el neutro común n, de 120∠60° V en la fase a, 120∠−60° V en la b y 120∠180° V en la c; cada una llega a su borne a, b o c y sigue por una línea de 2 Ω en serie con 1.6 mH; en la fase a la línea llega a A, y de A baja hasta el neutro N una rama de 10 Ω en serie con 10 mH; en la fase b la línea llega a B, y una rama horizontal de 10 Ω en serie con 10 mH une B con N; en la fase c, la línea llega a C, y de C sube hasta N otra rama de 10 Ω en serie con 10 mH.](img/cap12/fig-12-29.png)

*Planteo.*
Las fuentes tienen el mismo módulo y están a 60°, −60° y 180°: cada una atrasa 120° respecto de la anterior, en secuencia abc, y las tres fases tienen las mismas impedancias.
El sistema está balanceado y se resuelve por fase; el resultado se confirma después con ngspice, como pide el libro.
A 100 Hz, $\omega = 628.32$ rad/s: la línea es $\mathbf{Z}_\ell = 2 + j(628.32)(0.0016) = 2 + j1.0053\,\Omega$ y la carga, $\mathbf{Z}_L = 10 + j6.2832 = 11.810\angle 32.14^\circ\,\Omega$.

*Ecuaciones.*

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_\ell + \mathbf{Z}_L},
\qquad
\mathbf{I}_{bB} = \mathbf{I}_a\angle{-120^\circ},
\qquad
\mathbf{V}_{AN} = \mathbf{I}_a\mathbf{Z}_L
$$

*Solución.*
La impedancia por fase es $12 + j7.2885 = 14.040\angle 31.27^\circ\,\Omega$:

$$
\mathbf{I}_a = \frac{120\angle 60^\circ}{14.040\angle 31.27^\circ} = 8.547\angle 28.73^\circ\,\text{A},
\qquad
\mathbf{I}_{bB} = 8.547\angle{-91.27^\circ}\,\text{A}
$$

$$
\mathbf{V}_{AN} = (8.547\angle 28.73^\circ)(11.810\angle 32.14^\circ) = 100.94\angle 60.87^\circ\,\text{V}
$$

*Verificación.*
La LTK en la fase $a$: la caída en la línea, $\mathbf{I}_a\mathbf{Z}_\ell = 10.860 + j15.751$ V, más la tensión de la carga, $49.140 + j88.172$ V, da $60 + j103.923$ V, que es $120\angle 60^\circ$ V.
Calculada directamente con la fuente de la fase $b$, $\mathbf{I}_{bB} = 120\angle{-60^\circ}/14.040\angle 31.27^\circ = 8.547\angle{-91.27^\circ}$ A, el mismo valor.
En ngspice, con el análisis `.ac` en el punto de 100 Hz y los valores de la figura en henrys, $\mathbf{I}_{bB} = 8.547\angle{-91.27^\circ}$ A y $\mathbf{V}_{AN} = 100.94\angle 60.87^\circ$ V.

??? example "Código del problema de práctica 12.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_11.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_11.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_11.m"
        ```

### Ejemplo 12.12 del libro: un Δ-Δ desbalanceado y la corriente dentro de la fuente

La figura 12.30 del libro es una fuente en delta ($\mathbf{V}_{ab} = 208\angle 10^\circ$, $\mathbf{V}_{bc} = 208\angle{-110^\circ}$, $\mathbf{V}_{ca} = 208\angle 130^\circ$ V) con líneas de $2 + j5\,\Omega$ y una delta desbalanceada de $50\,\Omega$ ($AB$), $j30\,\Omega$ ($BC$) y $-j40\,\Omega$ ($CA$); se piden la corriente de la fuente $\mathbf{I}_{ab}$, la de línea $\mathbf{I}_{bB}$ y la de fase $\mathbf{I}_{BC}$.

![Figura 12.30 del ejemplo 12.12: una fuente en delta dibujada en escalera, con 208∠10° V entre a y b (+ arriba), 208∠−110° V entre b y c (+ arriba) y 208∠130° V por la izquierda entre c y a (+ abajo); cada línea tiene 2 Ω en serie con j5 Ω hasta A, B y C; la carga es una delta desbalanceada con 50 Ω de A a B, j30 Ω de B a C y un capacitor de −j40 Ω que une A con C por la derecha.](img/cap12/fig-12-30.png)

**Planteo.**
La carga es desbalanceada y las líneas tienen impedancia: no hay equivalente por fase, y el circuito se resuelve entero.
El libro lo simula en PSpice y lo comprueba por mallas; aquí se plantean las mallas y se confirma con ngspice.
Se toman tres corrientes de lazo en sentido horario: $\mathbf{I}_1$ en el lazo $aABb$ (fuente $\mathbf{V}_{ab}$, línea $a$, rama $AB$, línea $b$), $\mathbf{I}_2$ en el lazo $bBCc$ (fuente $\mathbf{V}_{bc}$, línea $b$, rama $BC$, línea $c$) e $\mathbf{I}_3$ en el lazo de la delta de carga.
Con esos lazos, $\mathbf{I}_{aA} = \mathbf{I}_1$, $\mathbf{I}_{bB} = \mathbf{I}_2 - \mathbf{I}_1$, $\mathbf{I}_{cC} = -\mathbf{I}_2$ e $\mathbf{I}_{BC} = \mathbf{I}_2 - \mathbf{I}_3$.
La corriente $\mathbf{I}_{ab}$, que circula dentro de la fuente de $a$ hacia $b$, no queda determinada por estos tres lazos y se trata aparte.

**Ecuaciones.**
La impedancia propia de cada lazo es la suma de las que recorre: $2(2 + j5) + 50 = 54 + j10\,\Omega$ en el lazo 1, $2(2 + j5) + j30 = 4 + j40\,\Omega$ en el 2 y $50 + j30 - j40 = 50 - j10\,\Omega$ en el 3.
Las compartidas son la línea $b$ entre los lazos 1 y 2, la rama $AB$ entre el 1 y el 3 y la rama $BC$ entre el 2 y el 3:

$$
\begin{bmatrix} 54 + j10 & -(2 + j5) & -50 \\ -(2 + j5) & 4 + j40 & -j30 \\ -50 & -j30 & 50 - j10 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} 208\angle 10^\circ \\ 208\angle{-110^\circ} \\ 0 \end{bmatrix}
$$

Para la corriente dentro de la fuente hace falta una hipótesis más.
Con fuentes ideales cualquier corriente que circule por el lazo de la delta cumple la LTK, porque las tres tensiones suman cero.
Lo que la fija es suponer que las tres fuentes tienen la misma impedancia interna; entonces la LTK en el lazo exige $\mathbf{I}_{ab} + \mathbf{I}_{bc} + \mathbf{I}_{ca} = 0$.
La LCK en $b$ da $\mathbf{I}_{bc} = \mathbf{I}_{ab} - \mathbf{I}_{bB}$ y en $a$, $\mathbf{I}_{ca} = \mathbf{I}_{ab} + \mathbf{I}_{aA}$; sustituidas en la suma,

$$
\mathbf{I}_{ab} = \frac{\mathbf{I}_{bB} - \mathbf{I}_{aA}}{3}
$$

**Solución.**
Con $208\angle 10^\circ = 204.84 + j36.12$ V y $208\angle{-110^\circ} = -71.14 - j195.46$ V, el sistema resuelto con NumPy da

$$
\mathbf{I}_1 = 8.9327 + j2.6992\,\text{A},
\qquad
\mathbf{I}_2 = 0.0099 + j4.5184\,\text{A},
\qquad
\mathbf{I}_3 = 5.4621 + j3.7976\,\text{A}
$$

$$
\mathbf{I}_{bB} = \mathbf{I}_2 - \mathbf{I}_1 = -8.923 + j1.819 = 9.106\angle 168.48^\circ\,\text{A},
\qquad
\mathbf{I}_{BC} = \mathbf{I}_2 - \mathbf{I}_3 = -5.452 + j0.721 = 5.500\angle 172.47^\circ\,\text{A}
$$

$$
\mathbf{I}_{ab} = \frac{(-8.9228 + j1.8192) - (8.9327 + j2.6992)}{3} = -5.952 - j0.293 = 5.959\angle{-177.18^\circ}\,\text{A}
$$

El libro obtiene 5.958 A con 0.01 Ω en cada fuente y un cuarto lazo alrededor de la delta de fuentes.
Las corrientes de línea y de carga no dependen de cómo se reparta la corriente dentro de la fuente, pero $\mathbf{I}_{ab}$ sí: con 1 Ω en cada fuente, que ya no es despreciable frente a las líneas, ngspice da 5.912 A.

**Verificación.**
Con 1 mΩ en serie con cada fuente y el vértice $c$ como nodo de referencia, ngspice da $\mathbf{I}_{bB} = 9.106\angle 168.48^\circ$ A, $\mathbf{I}_{BC} = 5.500\angle 172.47^\circ$ A e $\mathbf{I}_{ab} = 5.959\angle{-177.18^\circ}$ A, las mismas corrientes de línea y de carga que las tres mallas.
El balance de potencia compleja cierra.
Las fuentes entregan $\mathbf{V}_{ab}\mathbf{I}_1^* + \mathbf{V}_{bc}\mathbf{I}_2^* = 1043.4 + j89.2$ VA; una corriente que circule por la delta de fuentes no cambia esa suma, porque queda multiplicada por $\mathbf{V}_{ab} + \mathbf{V}_{bc} + \mathbf{V}_{ca} = 0$.
Las líneas, con 9.3316 A, 9.1064 A y 4.5184 A, absorben $(87.079 + 82.927 + 20.416)(2 + j5) = 380.8 + j952.1$ VA.
La carga, con 3.6402 A en la rama $AB$, 5.4997 A en la $BC$ y 6.6526 A en la $CA$, absorbe $50(13.2514) + j30(30.2463) - j40(44.2565) = 662.6 - j862.9$ VA, donde cada paréntesis es el cuadrado de la corriente de la rama.
La suma de las dos, $1043.4 + j89.2$ VA, es lo que entregan las fuentes.

??? example "Código del ejemplo 12.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_12.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_12.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_12.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 12.12, p. 532, dice $I_{ab} = 5.595\angle{-177.2^\circ}$ A; debe decir $5.959\angle{-177.2^\circ}$ A, porque es el valor de la salida de PSpice impresa arriba (IM = 5.959) y el que confirma la comprobación por mallas de la p. 534 (5.958 A); además, en la p. 533 el texto anuncia $I_{bB}$ cuando calcula $I_{ab}$.

#### Problema de práctica 12.12: la corriente de una fuente en delta

En el circuito desbalanceado de la figura 12.32 se piden la corriente $\mathbf{I}_{ca}$ del generador, la corriente de línea $\mathbf{I}_{cC}$ y la corriente de fase $\mathbf{I}_{AB}$; el libro pide hacerlo con PSpice (p. 534).
Respuesta del libro: $\mathbf{I}_{ca} = 24.68\angle{-90^\circ}$ A, $\mathbf{I}_{cC} = 37.25\angle 83.8^\circ$ A e $\mathbf{I}_{AB} = 15.556\angle{-75^\circ}$ A.

![Figura 12.32 del problema de práctica 12.12: a la izquierda, una fuente en delta dibujada en escalera: una fuente de 220∠−30° V entre a y b con el + del lado de a, otra de 220∠−150° V entre b y c con el + del lado de b, y por la izquierda una de 220∠90° V entre a y c con el + del lado de c; tres conductores sin impedancia unen a con A, b con B y c con C; la carga es una delta desbalanceada: de A a B, 10 Ω en serie con j10 Ω; de B a C, 10 Ω en serie con −j10 Ω; y de A a C, por la derecha, 10 Ω.](img/cap12/fig-12-32.png)

*Planteo.*
Las polaridades de la figura dan $\mathbf{V}_{ab} = 220\angle{-30^\circ}$, $\mathbf{V}_{bc} = 220\angle{-150^\circ}$ y $\mathbf{V}_{ca} = 220\angle 90^\circ$ V, que suman cero (secuencia abc).
Sin impedancia de línea, cada rama de la carga tiene una tensión de la fuente, y las corrientes de fase y de línea se obtienen como en el problema de práctica 12.9.
La corriente dentro de la fuente necesita, como en el ejemplo 12.12, una hipótesis: las tres fuentes tienen la misma impedancia interna, de modo que $\mathbf{I}_{ab} + \mathbf{I}_{bc} + \mathbf{I}_{ca} = 0$, con cada corriente dirigida dentro de su fuente del primer subíndice al segundo.

*Ecuaciones.*

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{ab}}{10 + j10},
\qquad
\mathbf{I}_{BC} = \frac{\mathbf{V}_{bc}}{10 - j10},
\qquad
\mathbf{I}_{CA} = \frac{\mathbf{V}_{ca}}{10}
$$

$$
\mathbf{I}_{aA} = \mathbf{I}_{AB} - \mathbf{I}_{CA},
\qquad
\mathbf{I}_{bB} = \mathbf{I}_{BC} - \mathbf{I}_{AB},
\qquad
\mathbf{I}_{cC} = \mathbf{I}_{CA} - \mathbf{I}_{BC}
$$

La LCK en los vértices de la fuente da $\mathbf{I}_{ca} = \mathbf{I}_{ab} + \mathbf{I}_{aA}$ (en $a$) e $\mathbf{I}_{bc} = \mathbf{I}_{ab} - \mathbf{I}_{bB}$ (en $b$); con la suma nula,

$$
\mathbf{I}_{ab} = \frac{\mathbf{I}_{bB} - \mathbf{I}_{aA}}{3},
\qquad
\mathbf{I}_{ca} = \mathbf{I}_{ab} + \mathbf{I}_{aA}
$$

*Solución.*

$$
\mathbf{I}_{AB} = \frac{220\angle{-30^\circ}}{14.142\angle 45^\circ} = 15.556\angle{-75^\circ}\,\text{A},
\qquad
\mathbf{I}_{BC} = 15.556\angle{-105^\circ}\,\text{A},
\qquad
\mathbf{I}_{CA} = 22\angle 90^\circ\,\text{A}
$$

$$
\mathbf{I}_{aA} = 4.026 - j37.026\,\text{A},
\qquad
\mathbf{I}_{bB} = -8.053\,\text{A},
\qquad
\mathbf{I}_{cC} = 4.026 + j37.026 = 37.24\angle 83.79^\circ\,\text{A}
$$

$$
\mathbf{I}_{ab} = \frac{-8.053 - (4.026 - j37.026)}{3} = -4.026 + j12.342\,\text{A},
\qquad
\mathbf{I}_{ca} = -j24.684 = 24.68\angle{-90^\circ}\,\text{A}
$$

El libro redondea la última cifra y escribe 37.25 A a 83.8°.

*Verificación.*
Las corrientes de la fuente suman cero: $\mathbf{I}_{bc} = \mathbf{I}_{ab} - \mathbf{I}_{bB} = 4.026 + j12.342$ A, y $(-4.026 + 4.026) + j(12.342 + 12.342 - 24.684) = 0$.
El balance de potencia cierra con las corrientes dentro de la fuente: $\mathbf{V}_{ab}\mathbf{I}_{ab}^* + \mathbf{V}_{bc}\mathbf{I}_{bc}^* + \mathbf{V}_{ca}\mathbf{I}_{ca}^* = -9680$ VA (la fuente absorbe −9680 VA, es decir, entrega 9680 W), y la carga absorbe $15.556^2(10) + 15.556^2(10) + 22^2(10) = 9680$ W, con las reactivas de $j10$ y $-j10\,\Omega$ canceladas.
En ngspice, con 1 mΩ en serie con cada fuente y el vértice $c$ como nodo de referencia, $\mathbf{I}_{ca} = 24.68\angle{-90^\circ}$ A, $\mathbf{I}_{cC} = 37.24\angle 83.79^\circ$ A e $\mathbf{I}_{AB} = 15.556\angle{-75^\circ}$ A.

??? example "Código del problema de práctica 12.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_12.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_12.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_12.m"
        ```

*Libro: sección 12.9, figuras 12.27–12.32, ejemplos 12.11 y 12.12, pp. 529–534.*

## 12.10 Aplicaciones

Cada conexión tiene su campo de aplicación.
La estrella se usa en la transmisión a distancia: para la misma tensión de las bobinas, da una tensión de línea $\sqrt3$ veces mayor que la delta, y con ella una corriente $\sqrt3$ veces menor para la misma potencia, lo que reduce las pérdidas $I^2R$ a un tercio; además ofrece un neutro para poner a tierra.
La delta sirve cuando de una fuente trifásica se quieren tres circuitos monofásicos entre líneas, y el libro la asocia con la instalación domiciliaria; la potencia trifásica, a su vez, es la de la industria.
En los motores de inducción se usan las dos conexiones, y un mismo motor se puede preparar para dos tensiones cambiando la conexión de sus bobinas.

!!! warning "Errata del libro"
    Sección 12.10, p. 535, dice que hay fabricantes que preparan un mismo motor para 220 V en delta y para 440 V en estrella; debe decir en estrella para 380 V, porque cada bobina debe quedar con la misma tensión y al pasar de delta a estrella la tensión de línea admisible se multiplica por $\sqrt3$ ($220\sqrt3 = 381$ V), no por 2; una razón 1:2 entre las dos tensiones de un motor corresponde a otra reconexión, con las mitades de cada bobina en serie o en paralelo.

### 12.10.1 Medición de la potencia trifásica

El wattímetro de la sección 11.9 mide la potencia promedio de un circuito monofásico: su bobina de corriente lleva una corriente $\mathbf{I}$ y su bobina de tensión tiene aplicada una tensión $\mathbf{V}$, y lee $\operatorname{Re}(\mathbf{V}\mathbf{I}^*)$.
En un sistema balanceado con neutro accesible basta uno, conectado a una fase, y la potencia total es el triple de su lectura.
Con desbalance se necesitan dos o tres.

**Tres wattímetros.**
En la figura 12.33 cada wattímetro lleva la corriente de una línea y su bobina de tensión va de esa línea a un punto común $o$:

$$
P_T = P_1 + P_2 + P_3
\tag{12.61}
$$

![Figura 12.33: tres wattímetros W1, W2 y W3 en las líneas a, b y c que van a una carga trifásica (en estrella o en delta, balanceada o desbalanceada); la bobina de corriente de cada uno está en serie con su línea y la de tensión va desde su línea hasta un punto común o; los terminales ± marcan la polaridad.](img/cap12/fig-12-33.png)

El método es válido con cualquier carga y en cualquier conexión, y el libro destaca que el punto $o$ se puede elegir libremente.
La demostración es breve: si $\mathbf{V}_{ko} = \mathbf{V}_{kn} - \mathbf{V}_{on}$, la suma de las lecturas es

$$
\sum_k \operatorname{Re}(\mathbf{V}_{ko}\mathbf{I}_k^*) = \sum_k \operatorname{Re}(\mathbf{V}_{kn}\mathbf{I}_k^*) - \operatorname{Re}\Bigl(\mathbf{V}_{on}\sum_k\mathbf{I}_k^*\Bigr)
$$

y el último término es nulo cuando las tres corrientes de línea suman cero, es decir, en un sistema de tres conductores.
En uno de cuatro conductores, $\sum\mathbf{I}_k$ es la corriente de neutro y el punto $o$ tiene que ser el neutro.

**Dos wattímetros.**
Si el punto común se pone sobre una de las líneas, por ejemplo $b$, el wattímetro de esa línea lee cero y no es necesario: en un sistema de tres conductores dos wattímetros miden la potencia total, cualquiera sea la carga (figura 12.34).
Cada uno lleva la corriente de una línea, y su bobina de tensión va de esa línea a la tercera, con el terminal ± del lado de la línea de su bobina de corriente:

$$
P_T = P_1 + P_2
\tag{12.62}
$$

![Figura 12.34: dos wattímetros, W1 en la línea a y W2 en la línea c, entre la fuente y una carga trifásica (en estrella o en delta, balanceada o desbalanceada); las bobinas de tensión de los dos van a la línea b, que no tiene wattímetro.](img/cap12/fig-12-34.png)

Las lecturas individuales ya no son las potencias de ninguna fase; sólo su suma tiene significado directo.
Con carga balanceada, además, dan más información.
En la carga en estrella de la figura 12.35, con secuencia abc e impedancia $Z_Y\angle\theta$, $\mathbf{I}_a$ atrasa $\theta$ respecto de $\mathbf{V}_{an}$ y $\mathbf{V}_{ab}$ adelanta 30° a $\mathbf{V}_{an}$, de modo que entre $\mathbf{V}_{ab}$ e $\mathbf{I}_a$ hay $\theta + 30^\circ$; en el otro wattímetro, entre $\mathbf{V}_{cb}$ e $\mathbf{I}_c$, hay $\theta - 30^\circ$.
El segundo ángulo se obtiene con $\mathbf{V}_{an} = V_p\angle 0^\circ$ de referencia.
La tensión que mide el segundo wattímetro es $\mathbf{V}_{cb} = -\mathbf{V}_{bc}$, y como $\mathbf{V}_{bc} = \sqrt3\,V_p\angle{-90^\circ}$ por (12.11b), $\mathbf{V}_{cb} = \sqrt3\,V_p\angle 90^\circ$.
La corriente $\mathbf{I}_c$ atrasa $\theta$ respecto de $\mathbf{V}_{cn} = V_p\angle 120^\circ$ y está a $120^\circ - \theta$.
La diferencia de ángulos es $90^\circ - (120^\circ - \theta) = \theta - 30^\circ$.
El signo distinto en los dos wattímetros se debe a que la tensión de línea de uno adelanta 30° a la tensión de fase de su corriente y la del otro la atrasa 30°:

$$
P_1 = \operatorname{Re}(\mathbf{V}_{ab}\mathbf{I}_a^*) = V_{ab}I_a\cos(\theta + 30^\circ) = V_LI_L\cos(\theta + 30^\circ)
\tag{12.63}
$$

$$
P_2 = \operatorname{Re}(\mathbf{V}_{cb}\mathbf{I}_c^*) = V_{cb}I_c\cos(\theta - 30^\circ) = V_LI_L\cos(\theta - 30^\circ)
\tag{12.64}
$$

![Figura 12.35: carga en estrella balanceada de tres impedancias ZY alimentada por las líneas a, b y c; el wattímetro W1 lleva la corriente Ia de la línea a y su bobina de tensión mide Vab; el W2 lleva la corriente Ic de la línea c y su bobina de tensión mide Vcb; la línea b, con la corriente Ib, es la común.](img/cap12/fig-12-35.png)

Con

$$
\cos(A + B) = \cos A\cos B - \operatorname{sen}A\operatorname{sen}B,
\qquad
\cos(A - B) = \cos A\cos B + \operatorname{sen}A\operatorname{sen}B
\tag{12.65}
$$

la suma y la diferencia de las lecturas son

$$
P_1 + P_2 = V_LI_L\bigl[\cos(\theta + 30^\circ) + \cos(\theta - 30^\circ)\bigr] = V_LI_L\,2\cos 30^\circ\cos\theta = \sqrt3\,V_LI_L\cos\theta
\tag{12.66}
$$

$$
P_T = P_1 + P_2
\tag{12.67}
$$

$$
P_1 - P_2 = V_LI_L\bigl[\cos(\theta + 30^\circ) - \cos(\theta - 30^\circ)\bigr] = -V_LI_L\,2\operatorname{sen}30^\circ\operatorname{sen}\theta,
\qquad
P_2 - P_1 = V_LI_L\operatorname{sen}\theta
\tag{12.68}
$$

!!! warning "Errata del libro"
    (12.68), p. 537, dice $P_1 - P_2 = V_LI_L[\cos(\theta + 30^\circ) + \cos(\theta - 30^\circ)] = V_LI_L\,2\operatorname{sen}30^\circ\operatorname{sen}\theta$; debe decir $\cos(\theta + 30^\circ) - \cos(\theta - 30^\circ)$ y $-V_LI_L\,2\operatorname{sen}30^\circ\operatorname{sen}\theta$, porque se resta $P_2$ y sólo así se llega a $P_2 - P_1 = V_LI_L\operatorname{sen}\theta$.

!!! warning "Errata del libro"
    (12.68), p. 537, dice «$V_1I_L$» en el segundo renglón; debe decir $V_LI_L$, porque es el producto de la tensión y la corriente de línea, como en el primero.

Comparando con (12.50) y (12.51), la suma es la potencia activa total y la diferencia, multiplicada por $\sqrt3$, la reactiva:

$$
Q_T = \sqrt3\,(P_2 - P_1)
\tag{12.69}
$$

$$
S_T = \sqrt{P_T^2 + Q_T^2}
\tag{12.70}
$$

$$
\tan\theta = \frac{Q_T}{P_T} = \sqrt3\,\frac{P_2 - P_1}{P_2 + P_1}
\tag{12.71}
$$

Con esta disposición y secuencia abc, $P_2 = P_1$ indica carga resistiva, $P_2 > P_1$ carga inductiva y $P_2 < P_1$ carga capacitiva; el resultado vale igual para una carga balanceada en delta.
Si el factor de potencia es menor que 0.5 ($\theta > 60^\circ$), $\cos(\theta + 30^\circ)$ es negativo y $P_1$ también: en un instrumento de aguja hay que invertir su bobina de tensión y restar la lectura.
Con corriente por el neutro, en cambio, dos wattímetros no son suficientes (el ejemplo propio 12.9, más abajo, muestra la magnitud del error); en un sistema de cuatro conductores se usan tres, con el punto común en el neutro.

### Ejemplo 12.13 del libro: tres wattímetros en la carga desbalanceada

Tres wattímetros, uno por línea, miden la potencia de la carga en estrella desbalanceada del ejemplo 12.9 (figura 12.36); se piden las tres lecturas y la potencia total absorbida (pp. 537–538).

![Figura 12.36 del ejemplo 12.13: la carga del ejemplo 12.9 (15 Ω de A a N; 10 Ω en serie con j5 Ω de N a B; 6 Ω en serie con −j8 Ω de N a C) alimentada por cuatro terminales con Ia, In, Ib e Ic; el wattímetro W1 está en la línea a, W2 en la b y W3 en la c, y las bobinas de tensión de los tres van al conductor de neutro, de modo que miden VAN, VBN y VCN.](img/cap12/fig-12-36.png)

**Planteo.**
La carga tiene conductor de neutro, así que el punto común de las tres bobinas de tensión es el neutro: cada wattímetro mide la tensión de fase y la corriente de línea de su rama, y su lectura es la potencia activa de esa rama.
Las tensiones y las corrientes son las del ejemplo 12.9, en secuencia acb: $\mathbf{V}_{AN} = 100\angle 0^\circ$, $\mathbf{V}_{BN} = 100\angle 120^\circ$ y $\mathbf{V}_{CN} = 100\angle{-120^\circ}$ V; $\mathbf{I}_a = 6.667\angle 0^\circ$, $\mathbf{I}_b = 8.944\angle 93.43^\circ$ e $\mathbf{I}_c = 10\angle{-66.87^\circ}$ A.

**Ecuaciones.**
Cada lectura es el producto de los dos valores eficaces por el coseno del ángulo entre la tensión y la corriente, que es el ángulo de la impedancia de la rama:

$$
P_k = \operatorname{Re}(\mathbf{V}_{kN}\mathbf{I}_k^*) = V_{kN}I_k\cos(\theta_{V_{kN}} - \theta_{I_k}),
\qquad
P_T = P_1 + P_2 + P_3
$$

**Solución.**

$$
P_1 = 100(6.667)\cos(0^\circ - 0^\circ) = 666.7\,\text{W}
$$

$$
P_2 = 100(8.944)\cos(120^\circ - 93.43^\circ) = 100(8.944)\cos 26.57^\circ = 800\,\text{W}
$$

$$
P_3 = 100(10)\cos(-120^\circ + 66.87^\circ) = 100(10)\cos 53.13^\circ = 600\,\text{W}
$$

$$
P_T = 666.7 + 800 + 600 = 2066.7\,\text{W}
$$

**Verificación.**
Sólo los resistores absorben potencia activa: $6.667^2(15) + 8.944^2(10) + 10^2(6) = 666.7 + 800 + 600 = 2066.7$ W, las mismas tres lecturas.
En esta carga no se puede usar el método de los dos wattímetros, porque las corrientes de línea no suman cero.
Con el punto común en la línea $b$, los dos instrumentos restantes leerían $\operatorname{Re}(\mathbf{V}_{AB}\mathbf{I}_a^*) = 1000.0$ W y $\operatorname{Re}(\mathbf{V}_{CB}\mathbf{I}_c^*) = 1592.8$ W, que suman 2592.8 W.
El exceso, de 526 W, es $\operatorname{Re}(\mathbf{V}_{BN}\mathbf{I}_n^*) = 100(10.06)\cos(120^\circ - 178.47^\circ)$, el término de la demostración de esta sección que sólo se anula sin corriente de neutro.

??? example "Código del ejemplo 12.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_13.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_13.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_13.m"
        ```

#### Problema de práctica 12.13: tres wattímetros en la delta desbalanceada

Se repite el ejemplo 12.13 con la carga en delta de la figura 12.24 (la del problema de práctica 12.9) y el punto común $o$ de los tres wattímetros de la figura 12.33 conectado a la línea $B$; se piden las tres lecturas y la potencia total (p. 538).
Respuesta del libro: a) 2722 W, 0 W y 6177 W; b) 8899 W.

![Figura 12.24 del problema de práctica 12.13: la delta desbalanceada del problema de práctica 12.9, con 10 Ω en serie con −j5 Ω de A a B, 8 Ω en serie con j6 Ω de A a C y 16 Ω de B a C, alimentada por las líneas con Ia, Ib e Ic.](img/cap12/fig-12-24.png)

![Figura 12.33 del problema de práctica 12.13: tres wattímetros W1, W2 y W3 en las líneas a, b y c que van a la carga; la bobina de corriente de cada uno está en serie con su línea y la de tensión va desde su línea hasta el punto común o, que en este problema se conecta a la línea B.](img/cap12/fig-12-33.png)

*Planteo.*
Las corrientes de línea son las del problema de práctica 12.9: $\mathbf{I}_a = 18.048\angle{-41.07^\circ}$, $\mathbf{I}_b = 29.145\angle{-139.77^\circ}$ e $\mathbf{I}_c = 31.876\angle 74.27^\circ$ A, con $\mathbf{V}_{ab} = 200\angle 0^\circ$ V en secuencia abc.
Con el punto común en $B$, el wattímetro de la línea $a$ mide $\mathbf{V}_{AB}$, el de la $c$ mide $\mathbf{V}_{CB} = -\mathbf{V}_{BC} = 200\angle 60^\circ$ V, y el de la $b$ tiene su bobina de tensión en cortocircuito.
Como la carga es de tres conductores, la suma de las lecturas es la potencia total para cualquier punto común, sección 12.10.1.

*Ecuaciones.*

$$
P_1 = \operatorname{Re}(\mathbf{V}_{AB}\mathbf{I}_a^*),
\qquad
P_2 = \operatorname{Re}(\mathbf{V}_{BB}\mathbf{I}_b^*) = 0,
\qquad
P_3 = \operatorname{Re}(\mathbf{V}_{CB}\mathbf{I}_c^*),
\qquad
P_T = P_1 + P_2 + P_3
$$

*Solución.*

$$
P_1 = 200(18.048)\cos(0^\circ + 41.07^\circ) = 2721.5\,\text{W},
\qquad
P_2 = 0,
\qquad
P_3 = 200(31.876)\cos(60^\circ - 74.27^\circ) = 6178.5\,\text{W}
$$

$$
P_T = 2721.5 + 0 + 6178.5 = 8900.0\,\text{W}
$$

El libro, que arrastra el redondeo de las corrientes, escribe 2722 W, 6177 W y 8899 W.

*Verificación.*
La potencia que absorben los resistores de la delta, calculada en el problema de práctica 12.9, es $3200 + 2500 + 3200 = 8900$ W, la suma de las lecturas.
Con el punto común en el neutro de una fuente en estrella, las tres lecturas cambian (2045.3, 3311.9 y 3542.8 W) pero su suma sigue siendo 8900.0 W, como predice la demostración de la sección 12.10.1.
En ngspice, con la fuente en estrella del problema de práctica 12.9, las lecturas calculadas como $\operatorname{Re}(\mathbf{V}\mathbf{I}^*)$ son 2721.5, 0 y 6178.5 W.

??? example "Código del problema de práctica 12.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_13.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_13.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_13.m"
        ```

### Ejemplo 12.14 del libro: la carga a partir de las dos lecturas

El método de los dos wattímetros da $P_1 = 1560$ W y $P_2 = 2100$ W en una carga conectada en delta, con 220 V de línea; se piden la potencia activa y la reactiva por fase, el factor de potencia y la impedancia de fase (pp. 538–539).
El ejemplo no tiene circuito propio: la disposición de los instrumentos es la de la figura 12.34, con la carga en delta.

![Figura 12.34, la disposición del ejemplo 12.14: dos wattímetros, W1 en la línea a y W2 en la línea c, entre la fuente y la carga trifásica, aquí una delta balanceada con 220 V de línea; las bobinas de tensión de los dos van a la línea b; las lecturas son P1 = 1560 W y P2 = 2100 W.](img/cap12/fig-12-34.png)

**Planteo.**
El enunciado no dice que la carga sea balanceada, pero las fórmulas de la potencia reactiva y del ángulo sólo valen si lo es, y pedir valores «por fase» lo supone.
Las dos lecturas alcanzan para conocer la carga completa: su suma es la potencia activa y su diferencia, multiplicada por $\sqrt3$, la reactiva.
Como $P_2 > P_1$, la carga es inductiva.
En delta, la tensión de cada impedancia es la de línea, 220 V.

**Ecuaciones.**
De (12.62), (12.69) y (12.71), y de la potencia de una fase, $P_p = V_pI_p\cos\theta$:

$$
P_T = P_1 + P_2,
\qquad
Q_T = \sqrt3\,(P_2 - P_1),
\qquad
\tan\theta = \frac{Q_T}{P_T},
\qquad
I_p = \frac{P_p}{V_p\cos\theta},
\qquad
Z_p = \frac{V_p}{I_p}
$$

**Solución.**

- a) $P_T = 1560 + 2100 = 3660$ W, y por fase $P_p = 3660/3 = 1220$ W.
- b) $Q_T = \sqrt3\,(2100 - 1560) = \sqrt3\,(540) = 935.3$ var, y por fase $Q_p = 311.8$ var.
- c) $\theta = \tan^{-1}(935.3/3660) = 14.34^\circ$ y $\cos\theta = 0.9689$, atrasado.
- d) $I_p = 1220/(220 \cdot 0.9689) = 5.724$ A y $Z_p = 220/5.724 = 38.44\,\Omega$, con el ángulo de la carga: $\mathbf{Z}_p = 38.44\angle 14.34^\circ = 37.24 + j9.52\,\Omega$.

El libro redondea la última cifra y escribe 14.33° y 5.723 A.

**Verificación.**
Se recalculan las lecturas a partir de la impedancia obtenida, con (12.63) y (12.64).
La corriente de línea es $I_L = \sqrt3\,(5.7237) = 9.914$ A y $V_LI_L = 2181.0$ VA:

$$
P_1 = 2181.0\cos(14.34^\circ + 30^\circ) = 2181.0\,(0.71527) = 1560.0\,\text{W},
\qquad
P_2 = 2181.0\cos(14.34^\circ - 30^\circ) = 2181.0\,(0.96286) = 2100.0\,\text{W}
$$

La potencia de las tres resistencias, $3(5.7237)^2(37.24) = 3660$ W, es la suma de las lecturas.
En ngspice, con la delta de $37.2402 + j9.51667\,\Omega$ por rama alimentada con 220 V de línea en secuencia abc y las lecturas calculadas como $\operatorname{Re}(\mathbf{V}_{ab}\mathbf{I}_a^*)$ y $\operatorname{Re}(\mathbf{V}_{cb}\mathbf{I}_c^*)$, la suma de las lecturas es 3660.0 W, $\sqrt3\,(P_2 - P_1) = 935.31$ var y la corriente de cada rama, 5.7237 A.

??? example "Código del ejemplo 12.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_14.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_14.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_14.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 12.14, p. 538, dice «$P_1 = 1\,560\,\Omega$ y $P_2 = 2\,100\,\Omega$»; debe decir 1 560 W y 2 100 W, porque un wattímetro mide potencia.

!!! warning "Errata del libro"
    Ejemplo 12.14, p. 539, dice c) en el inciso de la impedancia de fase; debe decir d), porque la c) ya rotula el del ángulo de potencia.

#### Problema de práctica 12.14: la carga a partir de una lectura negativa

En el sistema balanceado de la figura 12.35, con $V_L = 208$ V, los wattímetros leen $P_1 = -560$ W y $P_2 = 800$ W; se piden la potencia activa total, la reactiva total, el factor de potencia, la impedancia de fase y si es inductiva o capacitiva (p. 539).
Respuesta del libro: a) 240 W; b) 2355.6 var; c) 0.1014; d) $18.25\angle 84.18^\circ\,\Omega$, inductiva.

![Figura 12.35 del problema de práctica 12.14: carga en estrella balanceada de tres impedancias ZY alimentada por las líneas a, b y c con 208 V de línea; el wattímetro W1 lleva la corriente Ia de la línea a y su bobina de tensión mide Vab; el W2 lleva la corriente Ic de la línea c y su bobina de tensión mide Vcb; las lecturas son P1 = −560 W y P2 = 800 W.](img/cap12/fig-12-35.png)

*Planteo.*
La carga es balanceada y en estrella; con la disposición de la figura 12.35 y secuencia abc valen las ecuaciones (12.62) a (12.71).
La lectura negativa no es un error: indica que $\theta + 30^\circ > 90^\circ$, es decir, factor de potencia menor que 0.5.
Como $P_2 > P_1$, la carga es inductiva.

*Ecuaciones.*

$$
P_T = P_1 + P_2,
\qquad
Q_T = \sqrt3\,(P_2 - P_1),
\qquad
\tan\theta = \frac{Q_T}{P_T},
\qquad
I_L = \frac{\sqrt{P_T^2 + Q_T^2}}{\sqrt3\,V_L},
\qquad
Z_p = \frac{V_L/\sqrt3}{I_L}
$$

*Solución.*

- a) $P_T = -560 + 800 = 240$ W.
- b) $Q_T = \sqrt3\,(800 + 560) = \sqrt3\,(1360) = 2355.6$ var.
- c) $\tan\theta = 2355.6/240 = 9.8150$, $\theta = 84.18^\circ$ y $\text{fp} = \cos 84.18^\circ = 0.1014$ atrasado.
- d) $S_T = \sqrt{240^2 + 2355.6^2} = 2367.8$ VA, $I_L = 2367.8/(\sqrt3 \cdot 208) = 6.5723$ A y, con $V_p = 120.09$ V,

$$
\mathbf{Z}_p = \frac{120.09}{6.5723}\angle 84.18^\circ = 18.27\angle 84.18^\circ = 1.852 + j18.178\,\Omega
$$

La impedancia es inductiva.
El libro escribe 18.25 Ω, que es lo que se obtiene con la corriente redondeada a 6.58 A ($120.09/6.58 = 18.25$).

*Verificación.*
Se recalculan las lecturas con la impedancia hallada: $V_LI_L = 208(6.5723) = 1367.04$ VA, $P_1 = 1367.04\cos(84.18^\circ + 30^\circ) = 1367.04\,(-0.40964) = -560.0$ W y $P_2 = 1367.04\cos(84.18^\circ - 30^\circ) = 1367.04\,(0.58521) = 800.0$ W.
Las tres resistencias disipan $3(6.5723)^2(1.852) = 240.0$ W y las tres reactancias absorben $3(6.5723)^2(18.178) = 2355.6$ var.
En ngspice, con la estrella de $1.85205 + j18.1778\,\Omega$ a 208 V, las lecturas calculadas como $\operatorname{Re}(\mathbf{V}_{ab}\mathbf{I}_a^*)$ y $\operatorname{Re}(\mathbf{V}_{cb}\mathbf{I}_c^*)$ son −560.0 W y 800.0 W.

??? example "Código del problema de práctica 12.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_14.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_14.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_14.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_14.m"
        ```

### Ejemplo 12.15 del libro: las lecturas a partir de la carga

La carga balanceada en estrella de la figura 12.35 tiene $\mathbf{Z}_Y = 8 + j6\,\Omega$ por fase y se conecta a líneas de 208 V; se piden las lecturas de $W_1$ y $W_2$, y $P_T$ y $Q_T$ (p. 540).

![Figura 12.35, el circuito del ejemplo 12.15: carga en estrella balanceada de tres impedancias ZY = 8 + j6 Ω alimentada por las líneas a, b y c con 208 V de línea; el wattímetro W1 lleva la corriente Ia de la línea a y su bobina de tensión mide Vab; el W2 lleva la corriente Ic de la línea c y su bobina de tensión mide Vcb; la línea b es la común.](img/cap12/fig-12-35.png)

**Planteo.**
Es el problema inverso del ejemplo 12.14: se conoce la carga y se predicen las lecturas.
La figura 12.35 define los instrumentos: $W_1$ lleva $\mathbf{I}_a$ y mide $\mathbf{V}_{ab}$; $W_2$ lleva $\mathbf{I}_c$ y mide $\mathbf{V}_{cb}$.
La impedancia es $8 + j6 = 10\angle 36.87^\circ\,\Omega$, inductiva, y la secuencia se supone abc, como en la deducción de (12.63) y (12.64).

**Ecuaciones.**

$$
I_L = \frac{V_L/\sqrt3}{Z_Y},
\qquad
P_1 = V_LI_L\cos(\theta + 30^\circ),
\qquad
P_2 = V_LI_L\cos(\theta - 30^\circ)
$$

$$
P_T = P_1 + P_2,
\qquad
Q_T = \sqrt3\,(P_2 - P_1)
$$

**Solución.**
La tensión de fase es $208/\sqrt3 = 120.09$ V y la corriente de línea, $I_L = 120.09/10 = 12.009$ A, de modo que $V_LI_L = 2497.85$ VA.

$$
P_1 = 2497.85\cos 66.87^\circ = 2497.85\,(0.39282) = 981.2\,\text{W},
\qquad
P_2 = 2497.85\cos 6.87^\circ = 2497.85\,(0.99282) = 2479.9\,\text{W}
$$

$$
P_T = 981.2 + 2479.9 = 3461.1\,\text{W},
\qquad
Q_T = \sqrt3\,(2479.9 - 981.2) = \sqrt3\,(1498.7) = 2595.8\,\text{var}
$$

El libro redondea $I_L$ a 12 A y obtiene 980.48 W, 2478.1 W y 3.459 kW.
La lectura menor corresponde al instrumento con el ángulo $\theta + 30^\circ$, y $P_2 > P_1$ confirma la carga inductiva.

**Verificación.**
La potencia compleja calculada con la impedancia, sin wattímetros, es $3I_L^2\mathbf{Z}_Y = 3(144.213)(8 + j6) = 3461.1 + j2595.8$ VA.
Las lecturas también se obtienen con los fasores, sin las fórmulas de los cosenos: con $\mathbf{V}_{ab} = 208\angle 30^\circ = 180.13 + j104.00$ V e $\mathbf{I}_a = 12.009\angle{-66.87^\circ} = 9.607 - j7.205$ A, $P_1 = 180.13(9.607) + 104.00(-7.205) = 981.2$ W; con $\mathbf{V}_{cb} = j208$ V e $\mathbf{I}_c = 12.009\angle 83.13^\circ = 1.4364 + j11.9227$ A, $P_2 = 208(11.9227) = 2479.9$ W.
El cociente $Q_T/P_T = 0.75$ es $\tan 36.87^\circ = 6/8$, el de la impedancia.

??? example "Código del ejemplo 12.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/ejemplo_12_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_12_15.py"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_12_15.m"
        --8<-- "src/course/apuntes/cap12/ejemplo_12_15.m"
        ```

!!! warning "Errata del libro"
    Problema 12.70, p. 552, dice «$P_1 = 1200\,\Omega$»; debe decir 1200 W, porque un wattímetro mide potencia.

#### Problema de práctica 12.15: las lecturas con una carga capacitiva en delta

La carga de la figura 12.35 se conecta en delta, con $\mathbf{Z}_p = 30 - j40\,\Omega$ por rama y $V_L = 440$ V; se piden las lecturas de $W_1$ y $W_2$, y $P_T$ y $Q_T$ (p. 540).
Respuesta del libro: 6.166 kW, 0.8021 kW, 6.968 kW y −9.291 kvar.

![Esquema propio del problema de práctica 12.15: tres terminales a, b y c a la izquierda; el wattímetro W1, un círculo con la letra W, está en serie con la línea a y el W2 con la línea c, cada uno con la marca ± en la entrada de su bobina de corriente; sus bobinas de tensión bajan y suben hasta la línea b, que no tiene instrumento; las líneas, con Ia, Ib e Ic hacia la derecha, llegan a los vértices A, B y C de una carga en delta balanceada con 30 Ω en serie con −j40 Ω en cada rama, con las corrientes de fase IAB, IBC e ICA; una nota indica 440 V de línea y secuencia abc.](img/cap12/esquema-practica-12-15.png)

*Planteo.*
Las ecuaciones (12.63) y (12.64) valen también para una delta balanceada, con $\theta$ el ángulo de la impedancia de fase y la secuencia abc.
En delta, cada rama tiene la tensión de línea, y la corriente de línea es $\sqrt3$ veces la de fase.
La impedancia es $30 - j40 = 50\angle{-53.13^\circ}\,\Omega$: capacitiva, de modo que se espera $P_1 > P_2$ y $Q_T < 0$.

*Ecuaciones.*

$$
I_p = \frac{V_L}{Z_p},
\qquad
I_L = \sqrt3\,I_p,
\qquad
P_1 = V_LI_L\cos(\theta + 30^\circ),
\qquad
P_2 = V_LI_L\cos(\theta - 30^\circ)
$$

$$
P_T = P_1 + P_2,
\qquad
Q_T = \sqrt3\,(P_2 - P_1)
$$

*Solución.*
$I_p = 440/50 = 8.8$ A, $I_L = \sqrt3\,(8.8) = 15.242$ A y $V_LI_L = 6706.5$ VA:

$$
P_1 = 6706.5\cos(-23.13^\circ) = 6706.5\,(0.91962) = 6167.4\,\text{W},
\qquad
P_2 = 6706.5\cos(-83.13^\circ) = 6706.5\,(0.11962) = 802.2\,\text{W}
$$

$$
P_T = 6167.4 + 802.2 = 6969.6\,\text{W},
\qquad
Q_T = \sqrt3\,(802.2 - 6167.4) = -9292.8\,\text{var}
$$

El libro, con la corriente redondeada a 15.24 A, escribe 6.166 kW, 0.8021 kW, 6.968 kW y −9.291 kvar.

*Verificación.*
Con la impedancia, sin wattímetros: $3I_p^2\mathbf{Z}_p = 3(77.44)(30 - j40) = 6969.6 - j9292.8$ VA, la suma de las lecturas y la reactiva de (12.69).
El cociente $Q_T/P_T = -1.3333$ es $\tan(-53.13^\circ) = -40/30$, el de la impedancia.
En ngspice, con una fuente en estrella de $440/\sqrt3$ V y la delta de 30 Ω en serie con un capacitor de 1/40 F a $\omega = 1$ rad/s, las lecturas son 6167.4 W y 802.2 W.

??? example "Código del problema de práctica 12.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_15.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_12_15.py"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_12_15.m"
        --8<-- "src/course/apuntes/cap12/problema_de_practica_12_15.m"
        ```

### Ejemplo propio 12.9: los dos wattímetros en la planta y en la carga de cuatro hilos

Se miden con dos wattímetros, dispuestos como en la figura 12.34 (W1 en la línea $a$, W2 en la $c$, línea común $b$, secuencia abc), la planta de 150 kW del ejemplo propio 12.4 y la carga desbalanceada del ejemplo propio 12.6.
Se piden las lecturas y lo que se deduce de ellas.

![Esquema propio de los dos wattímetros: a la izquierda, tres fuentes de 220∠0°, 220∠−120° y 220∠120° V con el − en el neutro n y el + en a, b y c; el wattímetro W1, un círculo con la letra W, está en serie con la línea a y el W2 con la línea c, cada uno con la marca ± en la entrada de su bobina de corriente; sus bobinas de tensión salen del instrumento, con la marca ± de ese lado, y llegan juntas a la línea b, que no tiene instrumento; las líneas, con Ia, Ib e Ic, alimentan la carga de cuatro hilos de la sección 12.8 (11 Ω en la fase a, 22 Ω en la b, 11.73 Ω en serie con j8.80 Ω en la c, unidas en N); un neutro a trazos une N con n, presente sólo en el caso de cuatro hilos. La planta se mide con la misma disposición, sin neutro.](img/cap12/esquema-dos-wattimetros.png)

**La planta, antes y después del banco.**
Antes de compensar, $V_LI_L = 380(303.87) = 115.47\,\text{kVA}$ y $\theta = 41.41^\circ$:

$$
P_1 = 115.47\cos 71.41^\circ = 36.81\,\text{kW},
\qquad
P_2 = 115.47\cos 11.41^\circ = 113.19\,\text{kW}
$$

La suma es 150.00 kW; $Q_T = \sqrt3(113.19 - 36.81) = 132.29\,\text{kvar}$ y $\tan\theta = 0.8819$, es decir fp 0.75, el valor supuesto.
Con el banco en servicio, $V_LI_L = 380(239.90) = 91.16\,\text{kVA}$ y $\theta = 18.19^\circ$: $P_1 = 60.77$ kW, $P_2 = 89.23$ kW, la suma sigue siendo 150 kW (el banco no consume potencia activa) y $Q_T = \sqrt3(28.46) = 49.30\,\text{kvar}$.
Las lecturas se acercan entre sí a medida que el factor de potencia sube; con fp 1 serían iguales.

**Un motor en vacío.**
Un motor de la misma planta que en vacío toma 12 kW con fp 0.3 (datos supuestos) tiene $I_L = 12\,000/(\sqrt3 \cdot 380 \cdot 0.3) = 60.77$ A y $\theta = 72.54^\circ$: $P_1 = 380(60.77)\cos 102.54^\circ = -5.02$ kW y $P_2 = 17.02$ kW.
La lectura negativa no es un error de conexión: la suma, 12.00 kW, es la potencia del motor, y $Q_T = \sqrt3(22.03) = 38.16\,\text{kvar}$.

**La carga de cuatro hilos.**
Con el neutro conectado, $\mathbf{I}_a = 20\angle 0^\circ$, $\mathbf{I}_c = 15\angle 83.13^\circ$ A, $\mathbf{V}_{ab} = 381.05\angle 30^\circ$ V y $\mathbf{V}_{cb} = 381.05\angle 90^\circ$ V:

$$
P_1 = \operatorname{Re}(\mathbf{V}_{ab}\mathbf{I}_a^*) = 6600\,\text{W},
\qquad
P_2 = \operatorname{Re}(\mathbf{V}_{cb}\mathbf{I}_c^*) = 5674.7\,\text{W}
$$

La suma, 12 274.7 W, no es la potencia de la carga, que es 9240 W.
El error, 3034.7 W, es exactamente $-\operatorname{Re}(\mathbf{V}_{bn}\mathbf{I}_n^*)$ con $\mathbf{I}_n = \mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c$: el término que la demostración del método anulaba porque las corrientes de línea sumaban cero.
Tres wattímetros con el punto común en el neutro leen 4400, 2200 y 2640 W, que sí suman 9240 W.
Con el neutro cortado la carga vuelve a ser de tres conductores, y dos wattímetros leen 3424.7 W y 5858.3 W, cuya suma, 9282.9 W, es la potencia de la carga en esa condición.

**Verificación.**
Las lecturas se calcularon como $\operatorname{Re}(\mathbf{V}\mathbf{I}^*)$ con las tensiones y corrientes de ngspice de cuatro copias de los circuitos de los ejemplos propios 12.4 y 12.6: 36.81 y 113.19 kW sin banco, 60.77 y 89.23 kW con el banco en delta, 6600 y 5674.7 W en la carga de cuatro hilos y 3424.7 y 5858.3 W con el neutro cortado; en todos los casos coinciden con las fórmulas (12.63) y (12.64) o con el cálculo fasorial directo.
El error de la suma con neutro, calculado en ngspice con la corriente del conductor de neutro, es 3034.7 W.

??? example "Código del ejemplo propio 12.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap12/propio_12_9.cir"
        ```

    === "Python"

        ```python title="propio_12_9.py"
        --8<-- "src/course/apuntes/cap12/propio_12_9.py"
        ```

    === "Octave"

        ```matlab title="propio_12_9.m"
        --8<-- "src/course/apuntes/cap12/propio_12_9.m"
        ```

*Libro: sección 12.10.1, ecuaciones (12.61)–(12.71), figuras 12.33–12.36, ejemplos 12.13–12.15, pp. 534–540.*

### 12.10.2 Instalación eléctrica residencial

En Estados Unidos las viviendas reciben corriente alterna monofásica de 120 V, 60 Hz, por un sistema de **tres conductores**.
Un transformador de distribución reduce la tensión de la red primaria (el libro da como ejemplo 12 000 V) a 120/240 V; su secundario tiene una derivación central que se conecta a tierra y forma el neutro (figura 12.37 del libro).
Los dos vivos (rojo y negro, en el código de colores que cita el libro) están en oposición de fase respecto del neutro (blanco): $\mathbf{V}_W = 0$, $\mathbf{V}_B = 120\angle 0^\circ$ y $\mathbf{V}_R = 120\angle 180^\circ = -\mathbf{V}_B$, y entre ellos hay

$$
\mathbf{V}_{BR} = \mathbf{V}_B - \mathbf{V}_R = \mathbf{V}_B - (-\mathbf{V}_B) = 2\mathbf{V}_B = 240\angle 0^\circ
\tag{12.72}
$$

Es el sistema monofásico de tres conductores de la sección 12.1: la iluminación y los artefactos pequeños van entre un vivo y el neutro (120 V), repartidos entre las dos mitades, y los de gran consumo (acondicionadores de aire, hornos, lavarropas) entre los dos vivos (240 V); todos quedan en paralelo.
Si las dos mitades están igual de cargadas, la corriente de neutro es nula, igual que en un trifásico balanceado.

![Figura 12.38: el secundario de un transformador con derivación central; el conductor superior, marcado N y «Negro (vivo)», está a +120 V; la derivación central, marcada B y «Blanco (neutro)», está conectada a tierra; el inferior, marcado R y «Rojo (vivo)», está a +120 V en sentido opuesto; dentro de la casa, focos y aparatos de 120 V van entre cada vivo y el neutro, y un aparato de 240 V entre los dos vivos; los tres conductores siguen hacia otras casas.](img/cap12/fig-12-38.png)

Los rótulos de la figura 12.38 son las iniciales en español (N negro, B blanco, R rojo), mientras que el texto usa las del inglés ($\mathbf{V}_B$ para el negro, *black*, y $\mathbf{V}_W$ para el blanco, *white*): la «B» de la figura es el neutro y la $\mathbf{V}_B$ del texto, un vivo.

**Seguridad.**
La instalación está reglamentada (en Estados Unidos, por el *National Electrical Code* y las normas locales) y usa aislación, puesta a tierra, fusibles e interruptores.
Los códigos actuales piden un tercer conductor, el de **tierra de protección**, que normalmente no lleva corriente y une las carcasas de los artefactos con la tierra.
El neutro, en cambio, sí lleva la corriente de retorno de las cargas conectadas entre un vivo y el neutro.

!!! warning "Errata del libro"
    Sección 12.10.2, p. 541, dice «Como el conductor neutro, el conductor de tierra no conduce electricidad»; debe decir que sólo el de tierra no lleva corriente, porque el neutro lleva el retorno de las cargas conectadas entre un vivo y el neutro y sólo se anula con las dos mitades igual de cargadas.

El neutro se pone a tierra en varios puntos (figura 12.40).
La tierra de protección sirve para cumplir el reglamento, para dar un camino a las descargas atmosféricas que caen sobre la línea y, sobre todo, para que una falla de aislación haga circular la corriente por el conductor y no por una persona.
El cuerpo se comporta como una resistencia, y la corriente que lo atraviesa es

$$
I = \frac{V}{R}
\tag{12.73}
$$

con $R$ muy variable (mucho menor con la piel mojada); el daño depende de la corriente, de su recorrido por el cuerpo y del tiempo.
Según el libro, menos de 1 mA puede no causar daño y más de 10 mA puede producir un choque severo.
El **interruptor de falla a tierra** (GFCI) abre el circuito cuando la suma de las corrientes de sus conductores no es nula, $i_R + i_W + i_B \neq 0$, es decir, cuando parte de la corriente vuelve por un camino que no es la instalación; es la LCK aplicada como protección.
El libro cierra con reglas prácticas de seguridad: comprobar siempre que un circuito está sin tensión, usar protección y calzado aislante, no trabajar con las dos manos sobre circuitos de alta tensión ni con el cuerpo mojado, desconfiar de los capacitores grandes aun desconectados y no trabajar solo.

!!! note "Valores de referencia en la Argentina"
    Como valores de referencia, no tomados del libro: la red argentina de baja tensión es de 3 × 380/220 V y 50 Hz con neutro puesto a tierra; una vivienda recibe en general una fase y el neutro (220 V monofásico), y los consumos grandes las tres fases y el neutro; no se usa el esquema de 120/240 V con derivación central.
    El dispositivo de protección que cumple el papel del GFCI en las instalaciones argentinas es el **interruptor diferencial**, que se basa en el mismo principio: compara la corriente que entra por la fase con la que vuelve por el neutro.
    Las cargas monofásicas repartidas entre las tres fases de un edificio son la situación del ejemplo propio 12.6 de la sección 12.8.

*Libro: sección 12.10.2, ecuaciones (12.72) y (12.73), figuras 12.37–12.40, pp. 540–542.*

## Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Tensiones balanceadas | $\mathbf{V}_{an} + \mathbf{V}_{bn} + \mathbf{V}_{cn} = 0$, módulos iguales | (12.1), (12.2) |
| Secuencia abc | $\mathbf{V}_{bn} = \mathbf{V}_{an}\angle{-120^\circ}$, $\mathbf{V}_{cn} = \mathbf{V}_{an}\angle +120^\circ$ | (12.3) |
| Estrella-delta equilibrada | $\mathbf{Z}_\Delta = 3\mathbf{Z}_Y$ | (12.8) |
| Estrella: tensiones | $V_L = \sqrt3\,V_p$, $\mathbf{V}_{ab} = \sqrt3\,\mathbf{V}_{an}\angle 30^\circ$; $I_L = I_p$ | (12.11)–(12.14) |
| Delta: corrientes | $I_L = \sqrt3\,I_p$, $\mathbf{I}_a = \sqrt3\,\mathbf{I}_{AB}\angle{-30^\circ}$; $V_L = V_p$ | (12.24), (12.25) |
| Equivalente por fase | $\mathbf{I}_a = \mathbf{V}_{an}/\mathbf{Z}_Y$ (con $\mathbf{Z}_Y = \mathbf{Z}_\Delta/3$ si hace falta) | (12.18), (12.28) |
| Fuente Δ como fuente Y | $\mathbf{V}_{an} = (\mathbf{V}_{ab}/\sqrt3)\angle{-30^\circ}$, $\mathbf{Z}_s \to \mathbf{Z}_s/3$ | (12.38) |
| Potencia instantánea | $p = 3V_pI_p\cos\theta$, constante | (12.45) |
| Potencia trifásica | $\mathbf{S} = 3\mathbf{V}_p\mathbf{I}_p^* = \sqrt3\,V_LI_L\angle\theta$ | (12.50)–(12.53) |
| Material conductor | monofásico / trifásico $= 4/3$ | (12.58) |
| Neutro (con desbalance) | $\mathbf{I}_n = -(\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c) = -3\mathbf{I}_0$ | (12.60) |
| Corrimiento del neutro | $\mathbf{V}_{Nn} = \sum\mathbf{Y}_k\mathbf{V}_{kn}/\sum\mathbf{Y}_k$ | (apuntes) |
| Componentes simétricas | $\mathbf{I}_0 = \tfrac13\sum\mathbf{I}_k$, $\mathbf{I}_1 = \tfrac13(\mathbf{I}_a + a\mathbf{I}_b + a^2\mathbf{I}_c)$, $\mathbf{I}_2 = \tfrac13(\mathbf{I}_a + a^2\mathbf{I}_b + a\mathbf{I}_c)$ | (apuntes) |
| Tres wattímetros | $P_T = P_1 + P_2 + P_3$ | (12.61) |
| Dos wattímetros | $P_T = P_1 + P_2$, $Q_T = \sqrt3(P_2 - P_1)$ | (12.62), (12.69) |
| Monofásico de tres hilos | $\mathbf{V}_{BR} = 2\mathbf{V}_B$ | (12.72) |

Ideas que conviene retener:

- Desde este capítulo los fasores son eficaces; la potencia compleja de una fase es $\mathbf{V}\mathbf{I}^*$, sin el $\tfrac12$.
- Un sistema balanceado es tres copias de un circuito monofásico desfasadas 120°: se resuelve una fase y las demás se obtienen girando; el neutro no lleva corriente y puede faltar.
- Las tensiones nominales son de línea; la de fase es $\sqrt3$ veces menor y está girada 30°, y el ángulo $\theta$ de las fórmulas de potencia es siempre el de fase.
- La potencia instantánea total de un sistema balanceado no pulsa, y el sistema trifásico transmite la misma potencia con el 75 % del conductor de uno monofásico.
- Con desbalance no hay simplificación por fase: se resuelve por nodos o mallas; sin neutro, el neutro de la carga se corre y las fases menos cargadas reciben sobretensión.
- Las componentes simétricas convierten un desbalance en tres conjuntos balanceados; el equivalente por fase de un flujo de potencia es la red de secuencia positiva.
- Dos wattímetros miden la potencia de cualquier carga de tres conductores; con carga balanceada dan también $Q$ y el factor de potencia; con neutro hacen falta tres.

!!! warning "Errata del libro"
    Resumen, p. 543, punto 10, dice «120/240° V»; debe decir 120/240 V, porque son dos tensiones y no un ángulo.

*Libro: sección 12.11, p. 543.*

## Para practicar

Problemas del libro (pp. 544–554), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 12.2 Tensiones trifásicas balanceadas | [12.1](../respuestas/cap12-circuitos-trifasicos.md#p12-1), [12.3](../respuestas/cap12-circuitos-trifasicos.md#p12-3), [12.5](../respuestas/cap12-circuitos-trifasicos.md#p12-5) | 12.1 a 12.5 |
| 12.3 Conexión estrella-estrella balanceada | [12.6](../respuestas/cap12-circuitos-trifasicos.md#p12-6), [12.8](../respuestas/cap12-circuitos-trifasicos.md#p12-8), [12.9](../respuestas/cap12-circuitos-trifasicos.md#p12-9) | 12.6 a 12.10 |
| 12.4 Conexión estrella-delta balanceada | [12.11](../respuestas/cap12-circuitos-trifasicos.md#p12-11), [12.13](../respuestas/cap12-circuitos-trifasicos.md#p12-13), [12.16](../respuestas/cap12-circuitos-trifasicos.md#p12-16) | 12.11 a 12.18 |
| 12.5 Conexión delta-delta balanceada | [12.19](../respuestas/cap12-circuitos-trifasicos.md#p12-19), [12.21](../respuestas/cap12-circuitos-trifasicos.md#p12-21), [12.24](../respuestas/cap12-circuitos-trifasicos.md#p12-24) | 12.19 a 12.24 |
| 12.6 Conexión delta-estrella balanceada | [12.25](../respuestas/cap12-circuitos-trifasicos.md#p12-25), [12.27](../respuestas/cap12-circuitos-trifasicos.md#p12-27) | 12.25 a 12.28 |
| 12.7 Potencia en un sistema balanceado | [12.29](../respuestas/cap12-circuitos-trifasicos.md#p12-29), [12.31](../respuestas/cap12-circuitos-trifasicos.md#p12-31), [12.36](../respuestas/cap12-circuitos-trifasicos.md#p12-36), [12.45](../respuestas/cap12-circuitos-trifasicos.md#p12-45), [12.47](../respuestas/cap12-circuitos-trifasicos.md#p12-47) | 12.29 a 12.50 |
| 12.8 Sistemas trifásicos desbalanceados | [12.51](../respuestas/cap12-circuitos-trifasicos.md#p12-51), [12.52](../respuestas/cap12-circuitos-trifasicos.md#p12-52), [12.54](../respuestas/cap12-circuitos-trifasicos.md#p12-54) | 12.51 a 12.57 |
| 12.9 PSpice para circuitos trifásicos | [12.58](../respuestas/cap12-circuitos-trifasicos.md#p12-58), [12.61](../respuestas/cap12-circuitos-trifasicos.md#p12-61), [12.63](../respuestas/cap12-circuitos-trifasicos.md#p12-63) | 12.58 a 12.65 |
| 12.10 Aplicaciones | [12.66](../respuestas/cap12-circuitos-trifasicos.md#p12-66), [12.68](../respuestas/cap12-circuitos-trifasicos.md#p12-68), [12.71](../respuestas/cap12-circuitos-trifasicos.md#p12-71), [12.75](../respuestas/cap12-circuitos-trifasicos.md#p12-75) | 12.66 a 12.76 |
| Problemas de mayor extensión | [12.79](../respuestas/cap12-circuitos-trifasicos.md#p12-79), [12.82](../respuestas/cap12-circuitos-trifasicos.md#p12-82), [12.86](../respuestas/cap12-circuitos-trifasicos.md#p12-86) | 12.77 a 12.87 |

Los problemas marcados con asterisco son el 12.67 (una línea de cuatro conductores con un motor balanceado y cargas de iluminación desiguales en cada fase: lecturas de tres wattímetros y corriente de neutro) y el 12.84 (un motor en delta, un capacitor entre dos líneas y una carga de iluminación entre una línea y el neutro: las cuatro corrientes, incluida la de neutro).
Los más cercanos a los ejemplos originales de estos apuntes son el 12.36, el 12.44, el 12.45 y el 12.82 (una línea con impedancia que alimenta una carga, como el alimentador de 13.2 kV), el 12.47 y el 12.81 (varias cargas en paralelo sumadas por su potencia compleja), el 12.31 y el 12.78 (capacitores para corregir el factor de potencia, como el banco de la planta), el 12.52 y el 12.67 (corriente de neutro con carga desbalanceada) y el 12.70 y el 12.71 (dos wattímetros).
Los sistemas de ecuaciones de mallas, como los del 12.12 y el 12.13, se pueden resolver con NumPy; los de la sección 12.9 se pueden simular en ngspice con la netlist de la sección 12.9 de estos apuntes como modelo, sin olvidar que los nodos $A$ y $a$ son el mismo para SPICE.
Las preguntas de repaso de las pp. 543–544 sirven como autoevaluación rápida.

!!! warning "Errata del libro"
    Pregunta de repaso 12.1, p. 543, dice $\mathbf{V}_{AN} = 220\angle{-100^\circ}$ V y $\mathbf{V}_{BN} = 220\angle{-140^\circ}$ V; debe decir $\mathbf{V}_{BN} = 220\angle 140^\circ$ V ($= -220^\circ$), porque con −140° las dos tensiones están a 40° y no forman parte de un conjunto balanceado; con 140°, $\mathbf{V}_{AN}$ adelanta 120° a $\mathbf{V}_{BN}$ y vale la respuesta abc de la p. 544.

!!! warning "Errata del libro"
    Pregunta de repaso 12.3 b), p. 543, dice $\mathbf{I}_a = \mathbf{I}_b = \mathbf{I}_c = 0$; debe decir $\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = 0$, porque las corrientes de línea suman cero, no son nulas.

!!! warning "Errata del libro"
    Pregunta de repaso 12.3 c), p. 543, dice $\mathbf{V}_{an} = \mathbf{V}_{bn} + \mathbf{V}_{cn} = 0$; debe decir $\mathbf{V}_{an} + \mathbf{V}_{bn} + \mathbf{V}_{cn} = 0$, porque las tensiones de fase suman cero, ecuación (12.1).

Con los dos signos corregidos, las cinco opciones de la pregunta 12.3 se cumplen en un sistema balanceado. La respuesta c de la p. 544 se entiende así: la suma nula de las tensiones es una consecuencia de a) y d), no una condición aparte.
Lo mismo vale para b), que es consecuencia de las demás.
