# Capítulo 9: Senoides y fasores

Hasta el capítulo 8 las fuentes fueron constantes (cd, también llamada corriente continua) o se conectaban bruscamente; desde aquí son **senoidales**, y el interés pasa del transitorio al régimen que queda cuando el transitorio se apagó: el **estado estable senoidal**.
El capítulo construye la herramienta que hace manejable ese régimen, el **fasor**: un número complejo que guarda la amplitud y la fase de una senoide y deja de lado la variable tiempo.
Con fasores, las derivadas y las integrales se vuelven productos y cocientes por $j\omega$, cada elemento pasivo se describe con una **impedancia** que cumple una ley de Ohm compleja, y las leyes de Kirchhoff siguen valiendo tal como se las escribió en cd.
El resultado es que un circuito de ca se resuelve con el álgebra de los circuitos resistivos, sólo que con números complejos.
El capítulo cierra con dos aplicaciones: los circuitos desfasadores y los puentes de ca.

Para quien se prepara en redes eléctricas de potencia, éste es probablemente el capítulo más importante del libro.
Una red de transmisión en operación normal está en estado estable senoidal a 50 Hz o 60 Hz, y todo lo que se calcula sobre ella (un flujo de potencia, una corriente de cortocircuito simétrica, la carga de una línea) se calcula con fasores.
La tensión de cada barra es un fasor; cada línea es una impedancia serie con admitancias en derivación; un banco de capacitores es una susceptancia; la diferencia de ángulo entre dos barras es lo que hace circular potencia activa por la línea que las une.
La matriz de admitancias de barra, $\mathbf{Y}_{\text{bus}}$, que es el objeto central de la optimización de topología (abrir o cerrar una línea cambia sus elementos), es la versión matricial de la suma de admitancias en paralelo de la sección 9.7.
Los ejemplos originales de estos apuntes usan barras, líneas, bancos de capacitores y transformadores desfasadores; los valores son de pico, como en el libro.

## Objetivos

Al terminar el capítulo se puede:

- leer en una senoide su amplitud, su frecuencia angular, su período, su frecuencia y su fase, y pasar entre $\omega$, $f$ y $T$;
- llevar dos senoides a la misma forma (coseno con amplitud positiva) para decir cuál adelanta a cuál y en cuánto;
- operar con números complejos en forma rectangular, polar y exponencial, y elegir la forma que conviene a cada operación;
- pasar de una senoide a su fasor y de vuelta, con la convención de referencia coseno del libro;
- reemplazar derivadas e integrales por productos y cocientes por $j\omega$ y obtener la solución de estado estable de una ecuación integrodiferencial;
- escribir la relación fasorial de tensión y corriente de *R*, *L* y *C*, y dibujar su diagrama fasorial;
- calcular impedancias y admitancias, separarlas en resistencia y reactancia, o en conductancia y susceptancia, y reconocer si un circuito es inductivo o capacitivo;
- aplicar la LTK, la LCK, las combinaciones serie y paralelo, los divisores de tensión y corriente y la transformación estrella-delta a circuitos de ca;
- analizar un desfasador *RC* o *RL* y un puente de ca;
- calcular, para una red de potencia, el fasor de tensión de una barra, la impedancia serie de una línea, la admitancia de un banco de capacitores y el efecto de un transformador desfasador.

## 9.1 Introducción

### De la cd a la ca

El libro dejó la ca para después por razones didácticas e históricas: hacia fines del siglo XIX la cd era el sistema establecido, y la ca se impuso porque transmitir energía a gran distancia resultaba más eficiente y económico con ella (el transformador permite elevar la tensión y reducir la corriente y las pérdidas).
Se llama **senoide** a cualquier función del tiempo que se escribe con un seno o un coseno.
Una corriente senoidal cambia de sentido dos veces por ciclo, y de ahí su nombre de **corriente alterna** (ca); los circuitos alimentados por fuentes senoidales son **circuitos de ca**.

### Por qué senoides

El libro da cuatro motivos, que conviene tener presentes porque justifican todo lo que sigue:

- **aparecen en la naturaleza**: la respuesta natural de un sistema de segundo orden subamortiguado (capítulo 8) es una senoide amortiguada, como la de un péndulo o una cuerda;
- **son fáciles de generar y transmitir**: un generador sincrónico que gira a velocidad constante produce una tensión senoidal, y es la forma de onda de todas las redes públicas;
- **cualquier señal periódica es una suma de senoides** (análisis de Fourier, capítulo 17), de modo que saber resolver un circuito con una senoide permite resolverlo con cualquier excitación periódica;
- **se derivan y se integran sin cambiar de forma**: la derivada de una senoide es otra senoide de la misma frecuencia, desplazada 90°.

El último motivo es el fundamento de los fasores.

### Respuesta natural y respuesta de estado estable

Cuando se conecta una fuente senoidal a un circuito con elementos de almacenamiento, la respuesta tiene, como en los capítulos 7 y 8, dos partes: la **natural**, que decae con las constantes de tiempo del circuito, y la **forzada**, que en este caso es una senoide de la misma frecuencia que la fuente.
Pasadas algunas constantes de tiempo, la natural se hace despreciable y queda sólo la forzada: el circuito está en **estado estable senoidal**.
Todo el capítulo (y los capítulos 10 a 14) trata sólo esa parte; el ejemplo de la corriente de cortocircuito del capítulo 7 muestra lo que se pierde al ignorar la otra.

```mermaid
flowchart LR
    A["Senoide v(t) = Vm cos(ωt + φ)"] --> B["9.3 Fasor V = Vm∠φ"]
    B --> C["9.4 Relaciones de R, L, C:<br/>V = RI, V = jωLI, V = I/(jωC)"]
    C --> D["9.5 Impedancia Z = V/I<br/>Admitancia Y = 1/Z"]
    D --> E["9.6 LTK y LCK con fasores"]
    E --> F["9.7 Serie, paralelo, divisores, Y-Δ"]
    F --> G["9.8 Desfasadores y puentes"]
    F --> H["Capítulo 10: nodos, lazos, Thevenin en ca"]
```

*Libro: sección 9.1, pp. 370–371.*

## 9.2 Senoides

### Amplitud, frecuencia y período

La senoide básica del libro es

$$
v(t) = V_m \operatorname{sen}\omega t
\tag{9.1}
$$

donde $V_m$ es la **amplitud** (el valor máximo), $\omega$ la **frecuencia angular** en rad/s y $\omega t$ el **argumento**.
La función se repite cada vez que el argumento avanza $2\pi$; el tiempo que tarda en hacerlo es el **período** $T$:

$$
\omega T = 2\pi,
\qquad
T = \frac{2\pi}{\omega}
\tag{9.2}
$$

Reemplazando $t$ por $t + T$ se comprueba que la función vuelve al mismo valor,

$$
v(t + T) = V_m \operatorname{sen}\omega\!\left(t + \frac{2\pi}{\omega}\right) = V_m \operatorname{sen}(\omega t + 2\pi) = v(t)
\tag{9.3}
$$

$$
v(t + T) = v(t)
\tag{9.4}
$$

y por eso se dice que $v$ es **periódica**: una función es periódica si $f(t) = f(t + nT)$ para todo $t$ y todo entero $n$.
La cantidad de ciclos por segundo es la **frecuencia** (cíclica) $f$, en hertz (Hz):

$$
f = \frac{1}{T}
\tag{9.5}
$$

$$
\omega = 2\pi f
\tag{9.6}
$$

Hay dos «frecuencias» y conviene no mezclarlas: $\omega$ en rad/s, que es la que aparece en las fórmulas de los circuitos, y $f$ en Hz, que es la que se mide y se especifica.
Una red de 50 Hz tiene $\omega = 100\pi = 314.16\,\text{rad/s}$ y $T = 20\,\text{ms}$; una de 60 Hz, $\omega = 376.99\,\text{rad/s}$ y $T = 16.67\,\text{ms}$.
El 377 que aparece en tantos problemas del libro es la frecuencia angular de las redes de 60 Hz.

La figura 9.1 del libro dibuja la misma curva con dos ejes horizontales.
En función del argumento $\omega t$, un ciclo ocupa $2\pi$ rad, cualquiera sea la frecuencia; en función del tiempo, ocupa $T$ segundos.
Las dos lecturas se relacionan por una proporción que se usa en todo el capítulo: un ángulo $\alpha$ del ciclo equivale a un tiempo $(\alpha/360^\circ)\,T$ o, con $\alpha$ en radianes, $\alpha/\omega$.
A 50 Hz, un cuarto de ciclo (90°) son 5 ms y un grado son 0.0556 ms.

### Fase, adelanto y atraso

La forma general agrega una **fase** $\phi$:

$$
v(t) = V_m \operatorname{sen}(\omega t + \phi)
\tag{9.7}
$$

El argumento es $\omega t + \phi$; la fase se puede dar en radianes o en grados, pero en el argumento hay que sumar cantidades de la misma unidad (en $\omega t + \phi$, $\omega t$ está en radianes, y la costumbre de escribir $\phi$ en grados obliga a convertir antes de evaluar).

Dadas dos senoides de la **misma frecuencia**,

$$
v_1(t) = V_m \operatorname{sen}\omega t,
\qquad
v_2(t) = V_m \operatorname{sen}(\omega t + \phi)
\tag{9.8}
$$

con $\phi > 0$, $v_2$ pasa por cada máximo, cada cero y cada mínimo $\phi/\omega$ segundos antes que $v_1$: $v_2$ **adelanta** a $v_1$ en $\phi$ o, lo que es igual, $v_1$ **se atrasa** $\phi$ respecto de $v_2$.
Si $\phi = 0$ están **en fase**; si no, están **desfasadas**.

El adelanto se justifica al escribir $v_2(t) = V_m\operatorname{sen}\omega(t + \phi/\omega)$: es la curva de $v_1$ desplazada $\phi/\omega$ segundos hacia tiempos anteriores.
En la gráfica en función del tiempo (figura 9.2 del libro), la senoide adelantada es entonces la que queda corrida hacia la **izquierda**; tomar por adelantada la que está más a la derecha es un error de lectura frecuente.
Como la senoide se repite cada 360°, un adelanto de $\phi$ es también un atraso de $360^\circ - \phi$; se informa el desfase de módulo menor que 180°.
La comparación sólo tiene sentido entre senoides de igual frecuencia (las amplitudes pueden ser distintas): con frecuencias distintas, la diferencia de fase cambia con el tiempo.

### Pasar de seno a coseno

Para comparar dos senoides hay que escribirlas de la misma forma, las dos en seno o las dos en coseno, y con amplitud positiva.
Las herramientas son las fórmulas de suma de ángulos,

$$
\begin{aligned}
\operatorname{sen}(A \pm B) &= \operatorname{sen}A\cos B \pm \cos A\operatorname{sen}B \\
\cos(A \pm B) &= \cos A\cos B \mp \operatorname{sen}A\operatorname{sen}B
\end{aligned}
\tag{9.9}
$$

y sus consecuencias para ángulos de 180° y 90°:

$$
\begin{aligned}
\operatorname{sen}(\omega t \pm 180^\circ) &= -\operatorname{sen}\omega t \\
\cos(\omega t \pm 180^\circ) &= -\cos\omega t \\
\operatorname{sen}(\omega t \pm 90^\circ) &= \pm\cos\omega t \\
\cos(\omega t \pm 90^\circ) &= \mp\operatorname{sen}\omega t
\end{aligned}
\tag{9.10}
$$

Cada línea de (9.10) resulta de (9.9) con $A = \omega t$ y $B$ igual a 180° o a 90°, porque $\cos 180^\circ = -1$, $\operatorname{sen}180^\circ = 0$, $\cos 90^\circ = 0$ y $\operatorname{sen}90^\circ = 1$.
Por ejemplo,

$$
\cos(\omega t - 90^\circ) = \cos\omega t\cos 90^\circ + \operatorname{sen}\omega t\operatorname{sen}90^\circ = \operatorname{sen}\omega t
$$

$$
\cos(\omega t \pm 180^\circ) = \cos\omega t\cos 180^\circ \mp \operatorname{sen}\omega t\operatorname{sen}180^\circ = -\cos\omega t
$$

En la gráfica, sumar o restar 180° al argumento desplaza la curva medio ciclo, lo que la invierte; restar 90° la atrasa un cuarto de ciclo, que es la distancia entre el máximo del coseno y el del seno.

En la práctica bastan tres reglas, que se deducen de (9.10):

- un signo menos delante equivale a sumar o restar 180° a la fase: $-\cos x = \cos(x \pm 180^\circ)$;
- un seno es un coseno atrasado 90°: $\operatorname{sen}x = \cos(x - 90^\circ)$;
- un coseno es un seno adelantado 90°: $\cos x = \operatorname{sen}(x + 90^\circ)$.

!!! warning "Sumar o restar 180°"
    Las dos elecciones de $\pm 180^\circ$ dan la misma senoide ($-10\cos(\omega t + 50^\circ)$ es $10\cos(\omega t - 130^\circ)$ y también $10\cos(\omega t + 230^\circ)$).
    Conviene elegir la que deja la fase entre $-180^\circ$ y $180^\circ$: así la diferencia de fase entre dos senoides se lee directamente y no aparecen adelantos de 330° que en realidad son atrasos de 30°.

### El método gráfico

El libro ofrece una alternativa a las identidades: unos ejes en los que el horizontal es el coseno y el vertical, **hacia abajo**, el seno, con los ángulos medidos en sentido antihorario desde el eje del coseno (figura 9.3).
En esos ejes, $\operatorname{sen}\omega t$ es el coseno girado $-90^\circ$, y cambiar de signo es girar 180°.

El mismo dibujo sirve para sumar un coseno y un seno de igual frecuencia: $A$ se lleva sobre el eje del coseno, $B$ sobre el del seno, y la hipotenusa da la amplitud y la fase del resultado,

$$
A\cos\omega t + B\operatorname{sen}\omega t = C\cos(\omega t - \theta)
\tag{9.11}
$$

$$
C = \sqrt{A^2 + B^2},
\qquad
\theta = \tan^{-1}\frac{B}{A}
\tag{9.12}
$$

La identidad se demuestra también sin el dibujo, al desarrollar el miembro derecho con (9.9):

$$
C\cos(\omega t - \theta) = C\cos\theta\,\cos\omega t + C\operatorname{sen}\theta\,\operatorname{sen}\omega t
$$

Para que esta expresión coincida con $A\cos\omega t + B\operatorname{sen}\omega t$ en todo instante deben cumplirse $A = C\cos\theta$ y $B = C\operatorname{sen}\theta$.
Al elevar las dos igualdades al cuadrado y sumarlas se obtiene $C^2 = A^2 + B^2$; al dividir la segunda por la primera, $\tan\theta = B/A$.
$A$ y $B$ son entonces los catetos de un triángulo rectángulo de hipotenusa $C$, que es el triángulo de la figura 9.4 del libro.

Por ejemplo,

$$
3\cos\omega t - 4\operatorname{sen}\omega t = 5\cos(\omega t + 53.1^\circ)
\tag{9.13}
$$

porque $C = \sqrt{9 + 16} = 5$ y $\theta = \tan^{-1}(-4/3) = -53.1^\circ$.
El arcotangente devuelve ángulos entre $-90^\circ$ y $90^\circ$: si $A < 0$, el ángulo correcto es el que da la calculadora más 180°, y el dibujo muestra en qué cuadrante cae.
Así, en $-3\cos\omega t + 4\operatorname{sen}\omega t$ la calculadora da $\tan^{-1}\bigl(4/(-3)\bigr) = -53.13^\circ$, pero como $A = C\cos\theta$ es negativo y $B = C\operatorname{sen}\theta$ positivo, $\theta$ está en el segundo cuadrante: $\theta = -53.13^\circ + 180^\circ = 126.87^\circ$, y la suma es $5\cos(\omega t - 126.87^\circ)$.

!!! tip "El método gráfico es un adelanto de los fasores"
    La identidad (9.11) dice que $A\cos\omega t + B\operatorname{sen}\omega t$ es la parte real de $(A - jB)\,e^{j\omega t}$, y $C\angle{-\theta}$ es el número complejo $A - jB$ en forma polar.
    Los ejes de la figura 9.3, con el seno hacia abajo, son el plano complejo con el eje imaginario invertido: por eso el libro advierte que no hay que confundirlos con los ejes de los números complejos de la sección siguiente.
    Con fasores se hace el mismo cálculo sin dibujos ni ejes invertidos (ejemplo 9.6 del libro).

### Ejemplo 9.1 del libro: los parámetros de una senoide

De la tensión $v(t) = 12\cos(50t + 10^\circ)$ V se piden la amplitud, la fase, el período y la frecuencia (p. 375).

*Planteo.*
La expresión ya tiene la forma general $V_m\cos(\omega t + \phi)$, con amplitud positiva, de modo que cada parámetro se lee por su posición: el factor que multiplica al coseno, el coeficiente de $t$ y el ángulo que se suma.
El período y la frecuencia no figuran en la expresión: se calculan a partir de $\omega$.

*Ecuaciones.*
Las de la sección: $T = 2\pi/\omega$ (9.2) y $f = 1/T$ (9.5).

*Solución.*
Se leen $V_m = 12\,\text{V}$, $\phi = 10^\circ$ y $\omega = 50\,\text{rad/s}$, y de ellos

$$
T = \frac{2\pi}{50} = 0.12566\,\text{s} \approx 0.1257\,\text{s},
\qquad
f = \frac{1}{T} = \frac{1}{0.12566} = 7.958\,\text{Hz}
$$

*Verificación.*
La frecuencia se obtiene también sin pasar por el período, con (9.6): $f = \omega/2\pi = 50/6.2832 = 7.958\,\text{Hz}$.
La periodicidad se comprueba en dos instantes: $v(0) = 12\cos 10^\circ = 11.82\,\text{V}$ y $v(T) = 12\cos(360^\circ + 10^\circ) = 11.82\,\text{V}$; medio período después del origen, $v(T/2) = 12\cos 190^\circ = -11.82\,\text{V}$.

*Interpretación.*
La fase no interviene en $T$ ni en $f$: desplaza la curva en el tiempo.
El máximo de 12 V no ocurre en $t = 0$, sino cuando el argumento se anula, $50t + 10^\circ = 0$: como 10° son $10/360$ de período, eso sucede $(10/360) \cdot 125.66\,\text{ms} = 3.49\,\text{ms}$ antes del origen.
Los dos errores típicos son tomar el 50 por la frecuencia en hertz (es $\omega$, en rad/s) y evaluar el argumento sumando $50t$ en radianes con los 10 grados sin convertirlos.

??? example "Código del ejemplo 9.1"

    === "Python"

        ```python title="ejemplo_9_1.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_1.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_1.m"
        ```

#### Problema de práctica 9.1: los parámetros de una senoide en seno

De la senoide $5\operatorname{sen}(4\pi t - 60^\circ)$ se piden la amplitud, la fase, la frecuencia angular, el período y la frecuencia (p. 375).
Respuesta del libro: 5, $-60^\circ$, 12.57 rad/s, 0.5 s y 2 Hz.

*Planteo.*
La expresión tiene la forma $V_m\operatorname{sen}(\omega t + \phi)$ con amplitud positiva, de modo que los parámetros se leen igual que en el ejemplo 9.1; la fase que pide el libro es la del seno, tal como está escrita.
El enunciado no da unidad, de modo que la amplitud queda sin ella.

*Ecuaciones.*
$T = 2\pi/\omega$ (9.2) y $f = 1/T$ (9.5); para pasar a coseno, $\operatorname{sen}x = \cos(x - 90^\circ)$.

*Solución.*
Se leen la amplitud, 5, la fase, $-60^\circ$, y $\omega = 4\pi = 12.566\,\text{rad/s}$; de ellos,

$$
T = \frac{2\pi}{4\pi} = 0.5\,\text{s},
\qquad
f = \frac{1}{T} = 2\,\text{Hz}
$$

En la referencia coseno de los fasores la misma senoide es $5\cos(4\pi t - 150^\circ)$, con fase $-150^\circ$.

*Verificación.*
La frecuencia se obtiene también con (9.6), $f = \omega/2\pi = 4\pi/2\pi = 2\,\text{Hz}$.
Las dos formas coinciden en $t = 0$: $5\operatorname{sen}(-60^\circ) = -4.330$ y $5\cos(-150^\circ) = -4.330$; un período después, en $t = 0.5\,\text{s}$, el argumento aumentó $4\pi \cdot 0.5 = 2\pi$ y el valor se repite.

??? example "Código del problema de práctica 9.1"

    === "Python"

        ```python title="problema_de_practica_9_1.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_1.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_1.m"
        ```

### Ejemplo 9.2 del libro: cuál de dos senoides adelanta

Se pide el ángulo de fase entre $v_1 = -10\cos(\omega t + 50^\circ)$ y $v_2 = 12\operatorname{sen}(\omega t - 10^\circ)$, y cuál de las dos adelanta (pp. 375–376).

*Planteo.*
Las dos tensiones tienen la misma frecuencia, así que la comparación tiene sentido, pero no se pueden restar las fases tal como están escritas: $v_1$ tiene amplitud negativa y es un coseno; $v_2$ es un seno.
Primero hay que llevarlas a la misma función con amplitud positiva.
El libro lo hace de tres maneras: las dos en coseno, las dos en seno, y con el método gráfico.

*Ecuaciones.*
Las reglas que se deducen de (9.10): $-\cos x = \cos(x \pm 180^\circ)$, $\operatorname{sen}x = \cos(x - 90^\circ)$ y $-\cos x = \operatorname{sen}(x - 90^\circ)$.

*Solución.*
En coseno, el signo de $v_1$ se absorbe restando 180° y el seno de $v_2$ se convierte restando 90°:

$$
v_1 = 10\cos(\omega t + 50^\circ - 180^\circ) = 10\cos(\omega t - 130^\circ)
$$

$$
v_2 = 12\cos(\omega t - 10^\circ - 90^\circ) = 12\cos(\omega t - 100^\circ)
$$

Las fases son $-130^\circ$ y $-100^\circ$, y su diferencia, $-100^\circ - (-130^\circ) = 30^\circ$: **$v_2$ adelanta a $v_1$ en 30°**.
En seno, sólo hay que convertir $v_1$:

$$
v_1 = 10\operatorname{sen}(\omega t + 50^\circ - 90^\circ) = 10\operatorname{sen}(\omega t - 40^\circ)
$$

y frente a $v_2 = 12\operatorname{sen}(\omega t - 10^\circ)$ la diferencia vuelve a ser $-10^\circ - (-40^\circ) = 30^\circ$ a favor de $v_2$.
Si para $v_1$ se hubiera elegido sumar 180°, $v_1 = 10\cos(\omega t + 230^\circ)$, la resta daría $-100^\circ - 230^\circ = -330^\circ$, que es el mismo adelanto de 30° más una vuelta completa: por eso conviene mantener las fases entre $-180^\circ$ y $180^\circ$.

Con el método gráfico (figura 9.5), $v_1$ es $-\cos\omega t$ girado $+50^\circ$ y $v_2$ es $\operatorname{sen}\omega t$ girado $-10^\circ$.
Entre el semieje de $-\cos\omega t$ y el de $\operatorname{sen}\omega t$ hay 90°; la flecha de $v_1$ ocupa 50° de ese cuadrante y la de $v_2$ otros 10°, de modo que entre las dos quedan $90^\circ - 50^\circ - 10^\circ = 30^\circ$, y la de $v_2$ está más adelante en el sentido antihorario.

![Figura 9.5: ejes del método gráfico, con cos ωt hacia la derecha y sen ωt hacia abajo; la flecha v1 está 50° por debajo del semieje horizontal izquierdo, el de −cos ωt, y la flecha v2, 10° a la izquierda del eje sen ωt; entre ambas hay 30°.](img/cap09/fig-9-05.png)

*Verificación.*
Con los fasores de la sección 9.3, la comparación es un cociente: $\mathbf{V}_2/\mathbf{V}_1 = (12\angle{-100^\circ})/(10\angle{-130^\circ}) = 1.2\angle 30^\circ$, y el ángulo del cociente es el adelanto de $v_2$ sobre $v_1$.
Sin transformar nada, muestreando las dos expresiones originales en un ciclo (Python, NumPy), el máximo de $v_2$ se encuentra en $\omega t = 100^\circ$ y el de $v_1$ en $\omega t = 130^\circ$: $v_2$ llega a su máximo 30° antes.

*Interpretación.*
Las amplitudes, 10 V y 12 V, no intervienen en el desfase.
En tiempo, 30° son un doceavo de período: a 50 Hz, 1.67 ms.

??? example "Código del ejemplo 9.2"

    === "Python"

        ```python title="ejemplo_9_2.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_2.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_2.m"
        ```

#### Problema de práctica 9.2: un desfase mayor que 90°

Se pide el ángulo de fase entre $i_1 = -4\operatorname{sen}(377t + 25^\circ)$ e $i_2 = 5\cos(377t - 40^\circ)$, y si $i_1$ adelanta o atrasa respecto de $i_2$ (p. 376).
Respuesta del libro: 155°, $i_1$ adelanta a $i_2$.

*Planteo.*
Como en el ejemplo 9.2, las dos corrientes se llevan a coseno con amplitud positiva antes de restar las fases.
$i_2$ ya está en esa forma; $i_1$ tiene el signo menos y el seno.

*Ecuaciones.*
De (9.10), $-\operatorname{sen}x = \cos(x + 90^\circ)$, que absorbe el signo y cambia la función en un solo paso.

*Solución.*

$$
i_1 = 4\cos(377t + 25^\circ + 90^\circ) = 4\cos(377t + 115^\circ),
\qquad
i_2 = 5\cos(377t - 40^\circ)
$$

La diferencia de fases es $115^\circ - (-40^\circ) = 155^\circ$: **$i_1$ adelanta a $i_2$ en 155°**.
El enunciado no da unidades para las dos corrientes, y el desfase no depende de ellas.

*Verificación.*
En seno: $i_2 = 5\operatorname{sen}(377t + 50^\circ)$ e $i_1 = 4\operatorname{sen}(377t + 25^\circ - 180^\circ) = 4\operatorname{sen}(377t - 155^\circ)$; la diferencia, $-155^\circ - 50^\circ = -205^\circ$, más una vuelta, es otra vez $155^\circ$.
Con fasores, $\mathbf{I}_1/\mathbf{I}_2 = (4\angle 115^\circ)/(5\angle{-40^\circ}) = 0.8\angle 155^\circ$.
En el tiempo, el máximo de $i_1$ ocurre cuando $377t = -115^\circ$ y el de $i_2$ cuando $377t = 40^\circ$: el de $i_1$ llega 155° antes.

??? example "Código del problema de práctica 9.2"

    === "Python"

        ```python title="problema_de_practica_9_2.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_2.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_2.m"
        ```

*Libro: sección 9.2, ecuaciones (9.1)–(9.13), figuras 9.1–9.5, ejemplos 9.1 y 9.2, pp. 371–376.*

## 9.3 Fasores

El **fasor** de una senoide es el complejo cuyo módulo es su amplitud y cuyo ángulo es su fase.
La idea de analizar circuitos de ca con números complejos se debe a Charles Steinmetz (1893), y es la que volvió practicable el cálculo de las redes de ca: sin ella, cada problema sería un sistema de ecuaciones diferenciales.
Antes de definirlo hace falta repasar los números complejos (el apéndice B del libro tiene un resumen más completo).

### Números complejos

Un número complejo se puede escribir de tres maneras:

$$
z = x + jy
\tag{9.14a}
$$

$$
z = r\angle\phi = re^{j\phi}
\tag{9.14b}
$$

$$
z = x + jy \;\text{(rectangular)},
\qquad
z = r\angle\phi \;\text{(polar)},
\qquad
z = re^{j\phi} \;\text{(exponencial)}
\tag{9.15}
$$

con $j = \sqrt{-1}$ (en circuitos se usa $j$ y no $i$, que queda para la corriente), $x$ la parte real, $y$ la parte imaginaria, $r$ el **módulo** (o magnitud) y $\phi$ el **ángulo** (o fase).
Las conversiones entre la forma rectangular y la polar son las del triángulo rectángulo de la figura 9.6:

$$
r = \sqrt{x^2 + y^2},
\qquad
\phi = \tan^{-1}\frac{y}{x}
\tag{9.16a}
$$

$$
x = r\cos\phi,
\qquad
y = r\operatorname{sen}\phi
\tag{9.16b}
$$

$$
z = x + jy = r\angle\phi = r(\cos\phi + j\operatorname{sen}\phi)
\tag{9.17}
$$

Con $\tan^{-1}$ vale la misma advertencia que en (9.12): si $x < 0$ hay que sumar 180° al resultado de la calculadora ($-3 + j4$ está en el segundo cuadrante, a $126.87^\circ$, no a $-53.13^\circ$).
En Python, `cmath.phase` o `numpy.angle` determinan el cuadrante.

Cada operación tiene su forma conveniente: sumar y restar en rectangular, multiplicar y dividir en polar.
Con $z_1 = x_1 + jy_1 = r_1\angle\phi_1$ y $z_2 = x_2 + jy_2 = r_2\angle\phi_2$:

| Operación | Fórmula | Ec. |
|:--|:--|:--|
| Suma | $z_1 + z_2 = (x_1 + x_2) + j(y_1 + y_2)$ | (9.18a) |
| Resta | $z_1 - z_2 = (x_1 - x_2) + j(y_1 - y_2)$ | (9.18b) |
| Producto | $z_1 z_2 = r_1 r_2\angle(\phi_1 + \phi_2)$ | (9.18c) |
| Cociente | $\dfrac{z_1}{z_2} = \dfrac{r_1}{r_2}\angle(\phi_1 - \phi_2)$ | (9.18d) |
| Inverso | $\dfrac{1}{z} = \dfrac{1}{r}\angle{-\phi}$ | (9.18e) |
| Raíz cuadrada | $\sqrt{z} = \sqrt{r}\angle(\phi/2)$ | (9.18f) |
| Conjugado | $z^* = x - jy = r\angle{-\phi} = re^{-j\phi}$ | (9.18g) |
| Inverso de $j$ | $\dfrac{1}{j} = -j$ | (9.18h) |

Las fórmulas del producto, el cociente, el inverso y la raíz resultan de la forma exponencial y de las reglas de los exponentes:

$$
z_1 z_2 = r_1 e^{j\phi_1}\,r_2 e^{j\phi_2} = r_1 r_2\,e^{j(\phi_1 + \phi_2)},
\qquad
\sqrt{z} = \bigl(re^{j\phi}\bigr)^{1/2} = \sqrt{r}\,e^{j\phi/2}
$$

Los módulos se multiplican y los ángulos se suman; en el cociente, los módulos se dividen y los ángulos se restan.
Para la suma no existe una regla equivalente en polar: se suman las partes reales y las imaginarias, como las componentes de dos vectores.
La (9.18h) es el caso $z = j = 1\angle 90^\circ$ de (9.18e), $1/j = 1\angle{-90^\circ} = -j$, y se comprueba también al multiplicar numerador y denominador por $j$: $1/j = j/j^2 = -j$.
La (9.18f) da una de las dos raíces cuadradas de $z$, la principal; la otra es su opuesta, girada 180°.

Dos hechos de uso frecuente: multiplicar por $j = 1\angle 90^\circ$ gira 90° en sentido antihorario sin cambiar el módulo, y multiplicar por $-j$ gira 90° en sentido horario.
Multiplicar por $e^{j\alpha} = 1\angle\alpha$ gira un ángulo $\alpha$ cualquiera: es exactamente lo que hace un transformador desfasador ideal (sección 9.8).

### De la senoide al fasor

La conexión entre senoides y complejos es la **identidad de Euler**,

$$
e^{\pm j\phi} = \cos\phi \pm j\operatorname{sen}\phi
\tag{9.19}
$$

que dice que el coseno y el seno son la parte real y la imaginaria de $e^{j\phi}$:

$$
\cos\phi = \operatorname{Re}(e^{j\phi})
\tag{9.20a}
$$

$$
\operatorname{sen}\phi = \operatorname{Im}(e^{j\phi})
\tag{9.20b}
$$

Aplicada a una senoide en coseno,

$$
v(t) = V_m\cos(\omega t + \phi) = \operatorname{Re}\bigl(V_m e^{j(\omega t + \phi)}\bigr)
\tag{9.21}
$$

$$
v(t) = \operatorname{Re}\bigl(V_m e^{j\phi}\,e^{j\omega t}\bigr)
\tag{9.22}
$$

$$
v(t) = \operatorname{Re}\bigl(\mathbf{V}\,e^{j\omega t}\bigr)
\tag{9.23}
$$

$$
\mathbf{V} = V_m e^{j\phi} = V_m\angle\phi
\tag{9.24}
$$

$\mathbf{V}$ es el **fasor** de $v(t)$.
El factor $e^{j\omega t}$ es común a todas las tensiones y corrientes de un circuito alimentado a una sola frecuencia, y el fasor es lo que queda al quitarlo: la parte de la senoide que distingue a una de otra.

La figura 9.7 da la imagen geométrica.
El complejo $\mathbf{V}e^{j\omega t}$ (el libro lo llama **sinor**) es una flecha de largo $V_m$ que gira en sentido antihorario a $\omega$ rad/s; su proyección sobre el eje real, en cada instante, es el valor de $v(t)$.
El fasor es esa flecha en el instante $t = 0$.
En la figura el plano está girado (el eje real vertical y el imaginario horizontal hacia la izquierda) para que la proyección se pueda dibujar al lado como una gráfica en función del tiempo.
Cada vez que se escribe un fasor, el factor $e^{j\omega t}$ queda implícito: el fasor no registra la frecuencia, que debe anotarse aparte, y dos fasores de frecuencias distintas no pueden sumarse ni dibujarse en un mismo diagrama.

![Figura 9.7: a) en el plano complejo, con el eje Re vertical y el eje Im horizontal apuntando a la izquierda, una flecha de largo Vm forma un ángulo φ con el eje real y gira en sentido antihorario a ω rad/s sobre un círculo; se marca también su posición en t = t0. b) A la derecha, la proyección sobre el eje real dibujada en función de t: una senoide v(t) = Re(V e^{jωt}) que oscila entre Vm y −Vm, con líneas punteadas que unen la flecha con su valor en t = 0 y en t0.](img/cap09/fig-9-07.png)

La transformación, en resumen:

$$
v(t) = V_m\cos(\omega t + \phi)
\quad\Longleftrightarrow\quad
\mathbf{V} = V_m\angle\phi
\tag{9.25}
$$

a la izquierda, la representación en el **dominio temporal**; a la derecha, en el **dominio fasorial** o **frecuencial** (se lo llama así porque, aunque $\omega$ no figura en el fasor, el resultado de un circuito depende de ella).

| Dominio temporal | Dominio fasorial |
|:--|:--|
| $V_m\cos(\omega t + \phi)$ | $V_m\angle\phi$ |
| $V_m\operatorname{sen}(\omega t + \phi)$ | $V_m\angle(\phi - 90^\circ)$ |
| $I_m\cos(\omega t + \theta)$ | $I_m\angle\theta$ |
| $I_m\operatorname{sen}(\omega t + \theta)$ | $I_m\angle(\theta - 90^\circ)$ |

(Es la tabla 9.1 del libro, p. 380.)
El procedimiento es siempre el mismo: llevar la senoide a la forma coseno con amplitud positiva, y leer el módulo y el ángulo.
Para volver, se escribe un coseno con el módulo del fasor como amplitud y su ángulo como fase, a la frecuencia que se conoce por el contexto.

!!! note "La referencia coseno"
    Se podría definir el fasor con el seno, $v(t) = \operatorname{Im}(\mathbf{V}e^{j\omega t})$, y el método sería igualmente válido; lo que no se puede es mezclar las dos convenciones en un mismo problema.
    El libro y la página de ejercicios del capítulo 10 usan la referencia coseno, y estos apuntes también.
    Un análisis `.ac` de SPICE trabaja directamente con fasores: la fase que se escribe en la fuente es el ángulo del fasor, y el resultado se lee con la misma convención.

Los fasores se dibujan como flechas en el plano complejo: es el **diagrama fasorial** (figura 9.8).
Un fasor con ángulo mayor está **adelantado**: si se imagina todo el diagrama girando a $\omega$ en sentido antihorario, llega antes a cualquier posición.

![Figura 9.8: diagrama fasorial con ejes real e imaginario; el fasor V, de largo Vm, forma un ángulo φ positivo con el eje real, en la dirección de adelanto; el fasor I, de largo Im, forma un ángulo −θ, por debajo del eje real, en la dirección de retardo; dos flechas curvas marcan que ambos giran a ω en sentido antihorario.](img/cap09/fig-9-08.png)

!!! note "Fasores de pico y fasores eficaces"
    En el libro, el módulo del fasor es la **amplitud** (valor de pico) de la senoide; estos apuntes y la página de ejercicios del capítulo 10 siguen esa convención.
    En los sistemas de potencia, en cambio, se usa como módulo el **valor eficaz** (rms), $V_m/\sqrt{2}$, que el libro presenta en el capítulo 11: una barra «de 132 kV» tiene 132 kV eficaces entre fases y $132/\sqrt{3} = 76.21\,\text{kV}$ eficaces entre fase y neutro, que son $107.78\,\text{kV}$ de pico.
    Las leyes de Kirchhoff, las impedancias y los divisores no cambian, porque son lineales y el factor $\sqrt{2}$ aparece en los dos miembros; sólo cambian las fórmulas de potencia, que con fasores de pico llevan un $\tfrac{1}{2}$ que con fasores eficaces desaparece.
    Al leer datos de una red hay que preguntar siempre cuál de las dos convenciones se usa, y si la tensión es entre fases o entre fase y neutro.

### Derivar e integrar con fasores

Derivando (9.23),

$$
\frac{dv}{dt} = -\omega V_m\operatorname{sen}(\omega t + \phi) = \omega V_m\cos(\omega t + \phi + 90^\circ) = \operatorname{Re}\bigl(\omega V_m e^{j\omega t}e^{j\phi}e^{j90^\circ}\bigr) = \operatorname{Re}\bigl(j\omega\mathbf{V}e^{j\omega t}\bigr)
\tag{9.26}
$$

es decir, el fasor de la derivada es $j\omega$ veces el fasor de la función:

$$
\frac{dv}{dt}
\quad\Longleftrightarrow\quad
j\omega\mathbf{V}
\tag{9.27}
$$

El mismo resultado se obtiene en un paso si se deriva dentro de la parte real, lo que es válido porque $\mathbf{V}$ es constante y $\operatorname{Re}$ es lineal: $\dfrac{d}{dt}\operatorname{Re}(\mathbf{V}e^{j\omega t}) = \operatorname{Re}(j\omega\mathbf{V}e^{j\omega t})$.

El fasor de la integral es el cociente por $j\omega$ (la constante de integración se descarta, porque en estado estable senoidal no hay términos constantes):

$$
\int v\,dt
\quad\Longleftrightarrow\quad
\frac{\mathbf{V}}{j\omega}
\tag{9.28}
$$

El libro lo enuncia sin desarrollarlo; los pasos son los de (9.26), con un atraso de 90° en lugar de un adelanto:

$$
\int v\,dt = \frac{V_m}{\omega}\operatorname{sen}(\omega t + \phi) = \frac{V_m}{\omega}\cos(\omega t + \phi - 90^\circ) = \operatorname{Re}\Bigl(\frac{V_m}{\omega}\,e^{j\phi}e^{-j90^\circ}e^{j\omega t}\Bigr) = \operatorname{Re}\Bigl(\frac{\mathbf{V}}{j\omega}\,e^{j\omega t}\Bigr)
$$

porque $e^{-j90^\circ} = -j = 1/j$.

En el plano complejo, derivar es multiplicar el módulo por $\omega$ y girar $+90^\circ$; integrar es dividir el módulo por $\omega$ y girar $-90^\circ$.
Con (9.27) y (9.28), una ecuación integrodiferencial lineal con excitación senoidal se convierte en una ecuación **algebraica** con coeficientes complejos, y su solución es directamente la respuesta de estado estable, sin condiciones iniciales (ejemplo 9.7 del libro).

El otro uso inmediato es **sumar senoides de la misma frecuencia**: como $\operatorname{Re}$ es lineal, el fasor de una suma es la suma de los fasores.

$$
v_1 + v_2 = \operatorname{Re}(\mathbf{V}_1 e^{j\omega t}) + \operatorname{Re}(\mathbf{V}_2 e^{j\omega t}) = \operatorname{Re}\bigl[(\mathbf{V}_1 + \mathbf{V}_2)\,e^{j\omega t}\bigr]
$$

El paso exige que el factor $e^{j\omega t}$ sea el mismo en los dos términos, es decir, la misma frecuencia.
La suma es otra senoide de esa frecuencia, cuya amplitud no es, en general, la suma de las amplitudes (ejemplo 9.6 del libro).
Esto es lo que hace que las leyes de Kirchhoff valgan para fasores (sección 9.6).

### Tres diferencias entre $v(t)$ y $\mathbf{V}$

El libro las enumera y conviene repetirlas, porque son la fuente de los errores más comunes:

- $v(t)$ es la representación en el dominio del tiempo; $\mathbf{V}$, en el dominio fasorial;
- $v(t)$ depende del tiempo; $\mathbf{V}$, no: escribir $\mathbf{V}(t)$ o «$\mathbf{V} = 10\angle 30^\circ\cos 4t$» mezcla los dos dominios;
- $v(t)$ es siempre real; $\mathbf{V}$ es, en general, complejo.

Se agrega una condición: los fasores sólo sirven para senoides de **una misma frecuencia** conocida.
Dos fuentes de frecuencias distintas se tratan por superposición, un circuito fasorial para cada frecuencia (capítulo 10).

### Ejemplo propio 9.1: el fasor de la tensión de una barra de 50 Hz

Datos supuestos: la tensión nominal y la medición de la barra B se eligieron para el ejemplo, no provienen de una red real.
La barra A de una subestación es de 132 kV (tensión eficaz nominal entre fases), en una red de 50 Hz, y su tensión de fase se toma como referencia de ángulos: $v_A(t) = V_{mA}\cos\omega t$.
En la barra B, al otro extremo de una línea, una unidad de medición fasorial (PMU, sincronizada por GPS con la de la barra A) registra la tensión de la misma fase como $v_B(t) = 105.2\operatorname{sen}(\omega t + 78^\circ)$ kV.

- a) Calcular $\omega$, $T$ y la amplitud $V_{mA}$, y escribir los fasores $\mathbf{V}_A$ y $\mathbf{V}_B$.
- b) Determinar cuál de las dos tensiones adelanta y en cuánto, en grados y en milisegundos.
- c) Calcular $v_B$ en $t = 2\,\text{ms}$ con el fasor y con la expresión original.
- d) Calcular el fasor de $v_A - v_B$, la tensión que queda aplicada a la línea, y compararlo con la diferencia de las amplitudes.

![Esquema del ejemplo propio 9.1: a la izquierda, la fuente de la barra A, v_A = V_mA cos ωt, con el + arriba, entre tierra y el nodo A; a la derecha, la fuente de la barra B, v_B = 105.2 sen(ωt + 78°) kV, medida por una PMU, con el + arriba, entre tierra y el nodo B. Entre A y B, la línea, dibujada como una impedancia, con la tensión v_A − v_B: el + del lado de A y el − del lado de B. La barra A es de 132 kV entre fases, 50 Hz.](img/cap09/esquema-dos-barras.png)

*Planteo.*
Las dos tensiones tienen la misma frecuencia, de modo que se comparan con sus fasores: la de A es la referencia de ángulos y la de B se lleva a coseno con amplitud positiva.
La amplitud de A se obtiene de la tensión nominal: la tensión eficaz entre fases se divide por $\sqrt{3}$ para pasar a la de fase y se multiplica por $\sqrt{2}$ para pasar a la de pico.

*a) Fasores.*
$\omega = 2\pi \cdot 50 = 314.16\,\text{rad/s}$ y $T = 1/50 = 20\,\text{ms}$.
La tensión de fase eficaz es $132/\sqrt{3} = 76.21\,\text{kV}$, y su amplitud,

$$
V_{mA} = \sqrt{2}\cdot\frac{132}{\sqrt{3}} = 107.78\,\text{kV}
\qquad\Rightarrow\qquad
\mathbf{V}_A = 107.78\angle 0^\circ\,\text{kV}
$$

La tensión de B está en seno; se pasa a coseno restando 90°:

$$
v_B = 105.2\operatorname{sen}(\omega t + 78^\circ) = 105.2\cos(\omega t - 12^\circ)\,\text{kV}
\qquad\Rightarrow\qquad
\mathbf{V}_B = 105.2\angle{-12^\circ}\,\text{kV}
$$

*b) Adelanto.*
El cociente $\mathbf{V}_A/\mathbf{V}_B = 1.0245\angle 12^\circ$ tiene ángulo positivo: **$v_A$ adelanta a $v_B$ en 12°**.
En tiempo, 12° son $12/360$ de período, $\Delta t = (12/360) \cdot 20\,\text{ms} = 0.667\,\text{ms}$: cada máximo de $v_B$ llega 0.667 ms después que el de $v_A$.

*c) Un valor instantáneo.*
En $t = 2\,\text{ms}$, $\omega t = 0.2\pi\,\text{rad} = 36^\circ$, y

$$
v_B(2\,\text{ms}) = 105.2\cos(36^\circ - 12^\circ) = 105.2\cos 24^\circ = 96.10\,\text{kV}
$$

La expresión original da el mismo resultado: $105.2\operatorname{sen}(36^\circ + 78^\circ) = 105.2\operatorname{sen}114^\circ = 96.10\,\text{kV}$.
El error típico es evaluar $\omega t$ en radianes y sumarle la fase en grados.

![Gráfica propia en dos paneles. A la izquierda, el plano complejo con un círculo de radio 105.2 kV y dos flechas que giran en sentido antihorario: en t = 0, a −12°, y en t = 2 ms, a +24°, con sus proyecciones sobre el eje real. A la derecha, v_B(t) entre 0 y 25 ms, una senoide de 105.2 kV de amplitud con los puntos 102.90 kV en t = 0 y 96.10 kV en t = 2 ms.](img/cap09/grafica-fasor-giratorio.png)

La gráfica muestra el mismo cálculo con la imagen de la figura 9.7: la flecha $\mathbf{V}_B e^{j\omega t}$ parte de $-12^\circ$, gira 36° en 2 ms, y su proyección sobre el eje real pasa de 102.90 kV a 96.10 kV.

*d) La diferencia.*
En rectangular, $\mathbf{V}_B = 105.2(\cos 12^\circ - j\operatorname{sen}12^\circ) = 102.90 - j21.87\,\text{kV}$, y

$$
\mathbf{V}_A - \mathbf{V}_B = (107.78 - 102.90) + j21.87 = 4.88 + j21.87 = 22.41\angle 77.43^\circ\,\text{kV}
$$

La tensión que cae a lo largo de la línea tiene una amplitud de 22.41 kV, aunque las amplitudes de las dos barras difieren en sólo $107.78 - 105.2 = 2.58\,\text{kV}$.
Casi toda la diferencia proviene del **ángulo**: es la parte imaginaria, $V_{mB}\operatorname{sen}12^\circ$.

![Gráfica propia: diagrama fasorial con V_A de 107.78 kV sobre el eje real, V_B de 105.2 kV a −12°, el ángulo δ de 12° entre ellos, y el fasor diferencia V_A − V_B, de 22.41 kV a 77.43°, que une la punta de V_B con la de V_A y es casi vertical.](img/cap09/grafica-dos-barras.png)

*Verificación.*
Muestreando $v_A(t) - v_B(t)$ en dos períodos con las expresiones originales (Python, NumPy), el máximo es 22.409 kV, la amplitud del fasor diferencia.
En eficaces, la barra B está a $105.2/\sqrt{2} = 74.388\,\text{kV}$ de fase, es decir, $74.388\sqrt{3} = 128.84\,\text{kV}$ entre fases, el 97.6 % de la nominal.

*Interpretación.*
En una red de transmisión los módulos de las tensiones de barra se mantienen cerca del nominal (en general dentro de ±5 %, un valor de referencia habitual en los códigos de red), pero los ángulos difieren en varios grados, o en decenas de grados entre los extremos de un sistema extenso.
Como el ejemplo muestra, la corriente de una línea la determina sobre todo la diferencia de ángulos y no la de módulos; con la potencia compleja del capítulo 11 se puede demostrar que, en una línea de reactancia $X$ y resistencia despreciable, la potencia activa transportada es $V_A V_B\operatorname{sen}\delta/X$ (con valores eficaces), donde $\delta$ es esa diferencia de ángulos.
Las PMU tienen por función medir esos ángulos en tiempo real, y lo que miden son fasores en el sentido de esta sección, pero con módulo eficaz (como referencia, la norma IEEE C37.118 define así el sincrofasor, con referencia coseno).

??? example "Código del ejemplo propio 9.1"

    === "Python"

        ```python title="propio_9_1.py"
        --8<-- "src/course/apuntes/cap09/propio_9_1.py"
        ```

    === "Octave"

        ```matlab title="propio_9_1.m"
        --8<-- "src/course/apuntes/cap09/propio_9_1.m"
        ```

### Ejemplo 9.3 del libro: operaciones con números complejos

Se piden dos números complejos (pp. 381–382):

- a) $\bigl(40\angle 50^\circ + 20\angle{-30^\circ}\bigr)^{1/2}$;
- b) $\dfrac{10\angle{-30^\circ} + (3 - j4)}{(2 + j4)(3 - j5)^*}$.

*Planteo.*
Cada operación se hace en la forma que le conviene.
En a) hay una suma, que se hace en rectangular, y después una raíz, que se extrae en polar: son dos conversiones.
En b) el numerador es una suma (rectangular); el denominador es un producto de dos números dados en rectangular con partes enteras, que se multiplica directamente con $j^2 = -1$; el cociente final se hace en polar.

*Ecuaciones.*
Las conversiones (9.16a) y (9.16b) y las operaciones (9.18a), (9.18d), (9.18f) y (9.18g).

*Solución.*
a) Los dos sumandos pasan a rectangular con (9.16b):

$$
40\angle 50^\circ = 40\cos 50^\circ + j40\operatorname{sen}50^\circ = 25.71 + j30.64,
\qquad
20\angle{-30^\circ} = 17.32 - j10
$$

$$
40\angle 50^\circ + 20\angle{-30^\circ} = 43.03 + j20.64
$$

La suma está en el primer cuadrante, de modo que el arcotangente no necesita corrección:

$$
r = \sqrt{43.03^2 + 20.64^2} = 47.72,
\qquad
\phi = \tan^{-1}\frac{20.64}{43.03} = 25.63^\circ
$$

La raíz se obtiene con (9.18f), raíz del módulo y mitad del ángulo:

$$
\bigl(47.72\angle 25.63^\circ\bigr)^{1/2} = \sqrt{47.72}\,\angle\frac{25.63^\circ}{2} = 6.91\angle 12.81^\circ
$$

b) En el numerador, $10\angle{-30^\circ} = 8.66 - j5$, y

$$
10\angle{-30^\circ} + (3 - j4) = 11.66 - j9 = 14.73\angle{-37.66^\circ}
$$

en el cuarto cuadrante.
En el denominador, el conjugado cambia el signo de la parte imaginaria, $(3 - j5)^* = 3 + j5$, y

$$
(2 + j4)(3 + j5) = 6 + j10 + j12 + j^2\,20 = -14 + j22 = 26.08\angle 122.47^\circ
$$

Este número está en el segundo cuadrante: la calculadora da $\tan^{-1}(22/(-14)) = -57.53^\circ$, y hay que sumarle 180°.
El cociente, con (9.18d):

$$
\frac{14.73\angle{-37.66^\circ}}{26.08\angle 122.47^\circ} = \frac{14.73}{26.08}\angle(-37.66^\circ - 122.47^\circ) = 0.565\angle{-160.13^\circ}
$$

*Verificación.*
a) En rectangular, la raíz es $6.91\angle 12.81^\circ = 6.736 + j1.532$, y su cuadrado, $(6.736^2 - 1.532^2) + j(2 \cdot 6.736 \cdot 1.532) = 43.03 + j20.64$, devuelve la suma.
b) El mismo cociente sin pasar por la forma polar, multiplicando numerador y denominador por el conjugado del denominador:

$$
\frac{(11.66 - j9)(-14 - j22)}{14^2 + 22^2} = \frac{-361.24 - j130.52}{680} = -0.5312 - j0.1919
$$

un número del tercer cuadrante, de módulo $\sqrt{0.5312^2 + 0.1919^2} = 0.565$ y ángulo $19.86^\circ - 180^\circ = -160.14^\circ$, que coincide con el resultado salvo el redondeo de las partes.

*Interpretación.*
El resultado de b) se puede escribir también con ángulo $199.87^\circ$; se prefiere el valor entre $-180^\circ$ y $180^\circ$.
Dos de los tres ángulos del inciso caen fuera del intervalo que devuelve $\tan^{-1}$: la identificación del cuadrante es el paso donde se producen la mayoría de los errores.

??? example "Código del ejemplo 9.3"

    === "Python"

        ```python title="ejemplo_9_3.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_3.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_3.m"
        ```

#### Problema de práctica 9.3: operaciones con complejos

Se piden los complejos a) $\bigl[(5 + j2)(-1 + j4) - 5\angle 60^\circ\bigr]^*$ y b) $\dfrac{10 + j5 + 3\angle 40^\circ}{-3 + j4} + 10\angle 30^\circ$ (p. 382).
Respuesta del libro: a) $-15.5 - j13.67$; b) $8.293 + j2.2$.

*Planteo.*
Como en el ejemplo 9.3, cada operación se hace en la forma que le conviene: el producto de dos números con partes enteras, directamente con $j^2 = -1$; las sumas y las restas, en rectangular; el cociente, en polar.

*Ecuaciones.*
Las conversiones (9.16) y las operaciones (9.18a), (9.18b), (9.18d) y (9.18g).

*Solución.*
a) El producto es $(5 + j2)(-1 + j4) = -5 + j20 - j2 + j^2\,8 = -13 + j18$, y $5\angle 60^\circ = 2.5 + j4.330$:

$$
\bigl[(-13 + j18) - (2.5 + j4.330)\bigr]^* = (-15.5 + j13.670)^* = -15.5 - j13.67
$$

b) Con $3\angle 40^\circ = 2.298 + j1.928$, el numerador es $12.298 + j6.928 = 14.116\angle 29.40^\circ$, y el denominador $-3 + j4 = 5\angle 126.87^\circ$ está en el segundo cuadrante:

$$
\frac{14.116\angle 29.40^\circ}{5\angle 126.87^\circ} = 2.8231\angle{-97.47^\circ} = -0.3672 - j2.7991
$$

$$
-0.3672 - j2.7991 + (8.660 + j5) = 8.293 + j2.201
$$

*Verificación.*
a) El conjugado se puede aplicar antes de operar, porque conjuga cada factor y cada término: $(5 - j2)(-1 - j4) - 5\angle{-60^\circ} = (-13 - j18) - (2.5 - j4.330) = -15.5 - j13.67$.
b) El cociente sin pasar a polar, multiplicando por el conjugado del denominador:

$$
\frac{(12.298 + j6.928)(-3 - j4)}{25} = \frac{-9.181 - j69.978}{25} = -0.3672 - j2.7991
$$

??? example "Código del problema de práctica 9.3"

    === "Python"

        ```python title="problema_de_practica_9_3.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_3.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_3.m"
        ```

### Ejemplo 9.4 del libro: de la senoide al fasor

Se piden los fasores de $i = 6\cos(50t - 40^\circ)$ A y de $v = -4\operatorname{sen}(30t + 50^\circ)$ V (p. 382).

*Planteo.*
El procedimiento de la tabla 9.1 tiene dos pasos: llevar la senoide a coseno con amplitud positiva, y leer el módulo y el ángulo.
La corriente ya está en esa forma.
La tensión reúne las dos dificultades: el signo menos y el seno.

*Ecuaciones.*
De (9.10), $-\operatorname{sen}x = \cos(x + 90^\circ)$, que absorbe el signo y cambia la función en un solo paso.

*Solución.*
a) El fasor de la corriente se lee directamente:

$$
\mathbf{I} = 6\angle{-40^\circ}\,\text{A}
$$

b) Con $x = 30t + 50^\circ$,

$$
v = -4\operatorname{sen}(30t + 50^\circ) = 4\cos(30t + 50^\circ + 90^\circ) = 4\cos(30t + 140^\circ)\,\text{V}
\qquad\Rightarrow\qquad
\mathbf{V} = 4\angle 140^\circ\,\text{V}
$$

*Verificación.*
Por el otro camino, en dos pasos: el seno resta 90° y el signo menos suma 180°, $50^\circ - 90^\circ + 180^\circ = 140^\circ$.
Además, el fasor debe reproducir la función en $t = 0$, donde $e^{j\omega t} = 1$: la parte real de $\mathbf{V}$ es $4\cos 140^\circ = -3.064\,\text{V}$, y la expresión original da $v(0) = -4\operatorname{sen}50^\circ = -3.064\,\text{V}$.

*Interpretación.*
Las frecuencias, 50 rad/s y 30 rad/s, no quedan en los fasores.
Como son distintas, estos dos fasores no pueden sumarse, dividirse ni dibujarse en un mismo diagrama fasorial: el ejemplo sólo ejercita la conversión.

??? example "Código del ejemplo 9.4"

    === "Python"

        ```python title="ejemplo_9_4.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_4.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_4.m"
        ```

#### Problema de práctica 9.4: de la senoide al fasor

Se piden los fasores de a) $v = -7\cos(2t + 40^\circ)$ V y b) $i = 4\operatorname{sen}(10t + 10^\circ)$ A (p. 382).
Respuesta del libro: a) $\mathbf{V} = 7\angle 220^\circ$ V; b) $\mathbf{I} = 4\angle{-80^\circ}$ A.

*Planteo.*
Las dos senoides se llevan a coseno con amplitud positiva, como en el ejemplo 9.4: en a) hay que absorber el signo menos, y en b), cambiar el seno por un coseno.

*Ecuaciones.*
$-\cos x = \cos(x + 180^\circ)$ y $\operatorname{sen}x = \cos(x - 90^\circ)$, de (9.10).

*Solución.*

$$
v = 7\cos(2t + 40^\circ + 180^\circ) = 7\cos(2t + 220^\circ)\,\text{V}
\quad\Rightarrow\quad
\mathbf{V} = 7\angle 220^\circ\,\text{V} = 7\angle{-140^\circ}\,\text{V}
$$

$$
i = 4\cos(10t + 10^\circ - 90^\circ) = 4\cos(10t - 80^\circ)\,\text{A}
\quad\Rightarrow\quad
\mathbf{I} = 4\angle{-80^\circ}\,\text{A}
$$

Los dos ángulos de a) representan el mismo fasor; el libro da $220^\circ$ y el intervalo de $-180^\circ$ a $180^\circ$ da $-140^\circ$.

*Verificación.*
La parte real de cada fasor es el valor de la senoide en $t = 0$: $7\cos 220^\circ = -5.362\,\text{V}$ y $-7\cos 40^\circ = -5.362\,\text{V}$; $4\cos(-80^\circ) = 0.6946\,\text{A}$ y $4\operatorname{sen}10^\circ = 0.6946\,\text{A}$.
Como en el ejemplo 9.4, las frecuencias (2 rad/s y 10 rad/s) son distintas y los dos fasores no se pueden combinar.

??? example "Código del problema de práctica 9.4"

    === "Python"

        ```python title="problema_de_practica_9_4.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_4.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_4.m"
        ```

### Ejemplo 9.5 del libro: del fasor a la senoide

Se piden las senoides que corresponden a $\mathbf{I} = -3 + j4$ A y a $\mathbf{V} = j8e^{-j20^\circ}$ V (p. 383).

*Planteo.*
Es el camino inverso del ejemplo 9.4.
Hace falta el fasor en forma polar, porque el módulo es la amplitud y el ángulo es la fase del coseno.
La frecuencia no está en el fasor; como el enunciado no la da, el resultado queda en función de $\omega$.

*Ecuaciones.*
La conversión (9.16a) para a), el producto (9.18c) para b) y la transformación (9.25) de vuelta al tiempo.

*Solución.*
a) El módulo es $\sqrt{3^2 + 4^2} = 5$.
La parte real es negativa y la imaginaria positiva: el número está en el segundo cuadrante, y al valor $\tan^{-1}(4/(-3)) = -53.13^\circ$ de la calculadora se le suman 180°:

$$
\mathbf{I} = 5\angle 126.87^\circ\,\text{A}
\qquad\Rightarrow\qquad
i(t) = 5\cos(\omega t + 126.87^\circ)\,\text{A}
$$

b) La $j$ que multiplica es $1\angle 90^\circ$, un giro de 90°:

$$
\mathbf{V} = (1\angle 90^\circ)(8\angle{-20^\circ}) = 8\angle 70^\circ\,\text{V}
\qquad\Rightarrow\qquad
v(t) = 8\cos(\omega t + 70^\circ)\,\text{V}
$$

*Verificación.*
a) La senoide debe valer $\operatorname{Re}(\mathbf{I}e^{j\omega t})$ en cada instante.
En $\omega t = 0$, $5\cos 126.87^\circ = -3.000\,\text{A}$, la parte real de $\mathbf{I}$; un cuarto de ciclo después, en $\omega t = 90^\circ$, $5\cos 216.87^\circ = -4.000\,\text{A}$, que es la parte real de $j\,\mathbf{I} = -4 - j3$.
b) En rectangular, $j8(\cos 20^\circ - j\operatorname{sen}20^\circ) = 8\operatorname{sen}20^\circ + j8\cos 20^\circ = 2.736 + j7.518$, y $8\angle 70^\circ = 8\cos 70^\circ + j8\operatorname{sen}70^\circ$ es el mismo número.

*Interpretación.*
Con el ángulo sin corregir, $-53.13^\circ$, la senoide de a) sería la del fasor $3 - j4$, que es la opuesta de la pedida.
La parte imaginaria de un fasor no es un valor que se observe en $t = 0$: es el valor, cambiado de signo, que la senoide toma un cuarto de ciclo después.

??? example "Código del ejemplo 9.5"

    === "Python"

        ```python title="ejemplo_9_5.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_5.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_5.m"
        ```

#### Problema de práctica 9.5: del fasor a la senoide

Se piden las senoides de a) $\mathbf{V} = -10\angle 30^\circ$ V y b) $\mathbf{I} = j(5 - j12)$ A (p. 383).
Respuesta del libro: a) $v(t) = 10\cos(\omega t + 210^\circ)$ V; b) $i(t) = 13\cos(\omega t + 22.62^\circ)$ A.

*Planteo.*
Cada fasor se escribe en polar con módulo positivo y se vuelve al tiempo con (9.25); la frecuencia no se da y queda $\omega$.

*Ecuaciones.*
$-1 = 1\angle 180^\circ$, $j = 1\angle 90^\circ$ y $j^2 = -1$.

*Solución.*
a) El signo menos es un giro de 180°:

$$
\mathbf{V} = (1\angle 180^\circ)(10\angle 30^\circ) = 10\angle 210^\circ\,\text{V}
\quad\Rightarrow\quad
v(t) = 10\cos(\omega t + 210^\circ)\,\text{V}
$$

que es también $10\cos(\omega t - 150^\circ)$ V.

b) Se distribuye el producto: $j(5 - j12) = j5 - j^2\,12 = 12 + j5$, en el primer cuadrante, con módulo $\sqrt{144 + 25} = 13$ y ángulo $\tan^{-1}(5/12) = 22.62^\circ$:

$$
\mathbf{I} = 13\angle 22.62^\circ\,\text{A}
\quad\Rightarrow\quad
i(t) = 13\cos(\omega t + 22.62^\circ)\,\text{A}
$$

*Verificación.*
a) En rectangular, $-10\angle 30^\circ = -8.660 - j5$ y $10\angle 210^\circ = 10\cos 210^\circ + j10\operatorname{sen}210^\circ = -8.660 - j5$.
b) En polar, $5 - j12 = 13\angle{-67.38^\circ}$, y el producto por $1\angle 90^\circ$ da $13\angle 22.62^\circ$.

??? example "Código del problema de práctica 9.5"

    === "Python"

        ```python title="problema_de_practica_9_5.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_5.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_5.m"
        ```

### Ejemplo 9.6 del libro: la suma de dos corrientes

Se pide la suma de $i_1(t) = 4\cos(\omega t + 30^\circ)$ A e $i_2(t) = 5\operatorname{sen}(\omega t - 20^\circ)$ A (pp. 383–384).

*Planteo.*
Las dos corrientes tienen la misma frecuencia, de modo que el fasor de la suma es la suma de los fasores.
Antes hay que llevar $i_2$ a coseno; después se suma en rectangular y se vuelve al tiempo.

*Ecuaciones.*

$$
\mathbf{I} = \mathbf{I}_1 + \mathbf{I}_2,
\qquad
\mathbf{I}_1 = 4\angle 30^\circ\,\text{A},
\qquad
i_2 = 5\cos(\omega t - 20^\circ - 90^\circ)
\;\Rightarrow\;
\mathbf{I}_2 = 5\angle{-110^\circ}\,\text{A}
$$

*Solución.*

$$
\mathbf{I}_1 = 4\cos 30^\circ + j4\operatorname{sen}30^\circ = 3.464 + j2,
\qquad
\mathbf{I}_2 = 5\cos 110^\circ - j5\operatorname{sen}110^\circ = -1.710 - j4.698
$$

$$
\mathbf{I} = 1.754 - j2.698 = 3.218\angle{-56.97^\circ}\,\text{A}
\qquad\Rightarrow\qquad
i(t) = 3.218\cos(\omega t - 56.97^\circ)\,\text{A}
$$

La suma está en el cuarto cuadrante, donde el arcotangente no necesita corrección.

*Verificación.*
Sin fasores, con las identidades (9.9) y la suma (9.11) de la sección 9.2.
Al desarrollar cada corriente,

$$
i_1 = 4\cos 30^\circ\cos\omega t - 4\operatorname{sen}30^\circ\operatorname{sen}\omega t = 3.464\cos\omega t - 2\operatorname{sen}\omega t
$$

$$
i_2 = 5\cos 20^\circ\operatorname{sen}\omega t - 5\operatorname{sen}20^\circ\cos\omega t = 4.698\operatorname{sen}\omega t - 1.710\cos\omega t
$$

la suma es $1.754\cos\omega t + 2.698\operatorname{sen}\omega t$, y con (9.12), $C = \sqrt{1.754^2 + 2.698^2} = 3.218$ y $\theta = \tan^{-1}(2.698/1.754) = 56.97^\circ$: el mismo coseno, $3.218\cos(\omega t - 56.97^\circ)$.
Los coeficientes $A$ y $B$ son la parte real de $\mathbf{I}$ y su parte imaginaria cambiada de signo, como anticipa la nota sobre el método gráfico de la sección 9.2.
Muestreada en un ciclo (Python, NumPy), la suma de las dos funciones originales tiene un máximo de 3.218 A.

*Interpretación.*
Las amplitudes no se suman: $4 + 5 = 9\,\text{A}$, y el resultado tiene 3.218 A, menos que cualquiera de las dos corrientes.
Los dos fasores están separados $30^\circ - (-110^\circ) = 140^\circ$, casi en oposición, y se cancelan en parte; es el mismo fenómeno por el que un banco de capacitores reduce la corriente de un alimentador (ejemplo propio 9.5).

??? example "Código del ejemplo 9.6"

    === "Python"

        ```python title="ejemplo_9_6.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_6.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_6.m"
        ```

#### Problema de práctica 9.6: la suma de dos tensiones

Con $v_1 = -10\operatorname{sen}(\omega t + 30^\circ)$ V y $v_2 = 20\cos(\omega t - 45^\circ)$ V, se pide $v = v_1 + v_2$ (p. 384).
Respuesta del libro: $v(t) = 10.66\cos(\omega t - 30.95^\circ)$ V.

*Planteo.*
Las dos tensiones tienen la misma frecuencia: como en el ejemplo 9.6, se suman sus fasores.
Antes, $v_1$ se lleva a coseno con amplitud positiva.

*Ecuaciones.*
$-\operatorname{sen}x = \cos(x + 90^\circ)$, de modo que $v_1 = 10\cos(\omega t + 120^\circ)$ V y $\mathbf{V} = \mathbf{V}_1 + \mathbf{V}_2$.

*Solución.*

$$
\mathbf{V}_1 = 10\angle 120^\circ = -5 + j8.660,
\qquad
\mathbf{V}_2 = 20\angle{-45^\circ} = 14.142 - j14.142
$$

$$
\mathbf{V} = 9.142 - j5.482 = 10.66\angle{-30.95^\circ}\,\text{V}
\quad\Rightarrow\quad
v(t) = 10.66\cos(\omega t - 30.95^\circ)\,\text{V}
$$

*Verificación.*
Sin fasores, con las identidades (9.9): $v_1 = -8.660\operatorname{sen}\omega t - 5\cos\omega t$ y $v_2 = 14.142\cos\omega t + 14.142\operatorname{sen}\omega t$, de modo que $v = 9.142\cos\omega t + 5.482\operatorname{sen}\omega t$.
Con (9.12), $C = \sqrt{9.142^2 + 5.482^2} = 10.66$ y $\theta = \tan^{-1}(5.482/9.142) = 30.95^\circ$: el mismo coseno.
La amplitud de la suma, 10.66 V, es menor que la de $v_2$, porque los dos fasores están separados 165°.

??? example "Código del problema de práctica 9.6"

    === "Python"

        ```python title="problema_de_practica_9_6.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_6.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_6.m"
        ```

### Ejemplo 9.7 del libro: una ecuación integrodiferencial

Se pide, con el método fasorial, la corriente $i(t)$ de un circuito descrito por $4i + 8\int i\,dt - 3\,di/dt = 50\cos(2t + 75^\circ)$ (p. 384).

*Planteo.*
La excitación es un coseno de $\omega = 2\,\text{rad/s}$, con fasor $50\angle 75^\circ$.
En estado estable, $i(t)$ es otro coseno de la misma frecuencia, con un fasor $\mathbf{I}$ desconocido.
Cada término de la ecuación se traduce con (9.27) y (9.28), y queda una ecuación algebraica en $\mathbf{I}$.

*Ecuaciones.*

$$
4\mathbf{I} + \frac{8\mathbf{I}}{j\omega} - 3j\omega\,\mathbf{I} = 50\angle 75^\circ
$$

Con $\omega = 2$, $8/(j2) = -j4$ (porque $1/j = -j$) y $-3 \cdot j2 = -j6$:

$$
\mathbf{I}\,(4 - j4 - j6) = 50\angle 75^\circ
$$

*Solución.*
El coeficiente es $4 - j10 = 10.77\angle{-68.2^\circ}$, en el cuarto cuadrante, y

$$
\mathbf{I} = \frac{50\angle 75^\circ}{10.77\angle{-68.2^\circ}} = \frac{50}{10.77}\angle(75^\circ + 68.2^\circ) = 4.642\angle 143.2^\circ\,\text{A}
$$

$$
i(t) = 4.642\cos(2t + 143.2^\circ)\,\text{A}
$$

*Verificación.*
Se sustituye $i(t)$ en la ecuación original, en el dominio del tiempo.
Los tres términos del miembro izquierdo son

$$
4i = 18.57\cos(2t + 143.2^\circ)
$$

$$
8\int i\,dt = \frac{8 \cdot 4.642}{2}\operatorname{sen}(2t + 143.2^\circ) = 18.57\cos(2t + 53.2^\circ)
$$

$$
-3\frac{di}{dt} = 3 \cdot 2 \cdot 4.642\operatorname{sen}(2t + 143.2^\circ) = 27.85\cos(2t + 53.2^\circ)
$$

Los dos últimos están en fase y suman $46.42\cos(2t + 53.2^\circ)$; el primero está adelantado 90° respecto de ellos.
Dos cosenos en cuadratura se combinan como los catetos de un triángulo: la amplitud es $\sqrt{18.57^2 + 46.42^2} = 50.00$ y la fase, $53.2^\circ + \tan^{-1}(18.57/46.42) = 53.2^\circ + 21.8^\circ = 75.0^\circ$, que es el miembro derecho, $50\cos(2t + 75^\circ)$.
Evaluada numéricamente en varios instantes (Python, NumPy), la diferencia entre los dos miembros es nula hasta el redondeo de la máquina.

*Interpretación.*
No hizo falta ninguna condición inicial, porque el método sólo da la respuesta forzada; la respuesta natural del circuito, que depende de esas condiciones, queda fuera.
En cada término se ve la regla de la sección: el término proporcional a $i$ conserva la fase, y los de la integral y la derivada quedan a 90° de él.

??? example "Código del ejemplo 9.7"

    === "Python"

        ```python title="ejemplo_9_7.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_7.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_7.m"
        ```

#### Problema de práctica 9.7: una ecuación integrodiferencial en tensión

Con el método fasorial se pide la tensión $v(t)$ de un circuito descrito por $2\,dv/dt + 5v + 10\int v\,dt = 20\cos(5t - 30^\circ)$ (p. 384).
Respuesta del libro: $v(t) = 2.12\cos(5t - 88^\circ)$ V.

*Planteo.*
La excitación es un coseno de $\omega = 5\,\text{rad/s}$ con fasor $20\angle{-30^\circ}$; en estado estable $v(t)$ es otro coseno de la misma frecuencia.
Como en el ejemplo 9.7, la derivada pasa a $j\omega\mathbf{V}$ y la integral a $\mathbf{V}/j\omega$.

*Ecuaciones.*

$$
2j\omega\,\mathbf{V} + 5\mathbf{V} + \frac{10\,\mathbf{V}}{j\omega} = 20\angle{-30^\circ}
\quad\Rightarrow\quad
\mathbf{V}\,(5 + j10 - j2) = 20\angle{-30^\circ}
$$

porque $2 \cdot j5 = j10$ y $10/(j5) = -j2$.

*Solución.*
El coeficiente es $5 + j8 = 9.434\angle 57.99^\circ$, y

$$
\mathbf{V} = \frac{20\angle{-30^\circ}}{9.434\angle 57.99^\circ} = 2.120\angle{-87.99^\circ}\,\text{V}
\quad\Rightarrow\quad
v(t) = 2.12\cos(5t - 88.0^\circ)\,\text{V}
$$

*Verificación.*
Se sustituye $v(t)$ en la ecuación, término por término: $5v = 10.60\cos(5t - 87.99^\circ)$, $2\,dv/dt = 21.20\cos(5t + 2.01^\circ)$ y $10\int v\,dt = 4.24\cos(5t - 177.99^\circ)$.
Los dos últimos están en oposición y suman $16.96\cos(5t + 2.01^\circ)$; el primero está 90° detrás de esa suma.
En cuadratura, la amplitud es $\sqrt{10.60^2 + 16.96^2} = 20.00$ y la fase, $2.01^\circ - \tan^{-1}(10.60/16.96) = 2.01^\circ - 32.01^\circ = -30.0^\circ$: el miembro derecho.

??? example "Código del problema de práctica 9.7"

    === "Python"

        ```python title="problema_de_practica_9_7.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_7.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_7.m"
        ```

*Libro: sección 9.3, ecuaciones (9.14)–(9.28), figuras 9.6–9.8, tabla 9.1, ejemplos 9.3–9.7, pp. 376–384.*

## 9.4 Relaciones fasoriales de elementos de circuitos

Para resolver circuitos en el dominio fasorial falta traducir la relación entre tensión y corriente de cada elemento pasivo.
Se usa la convención pasiva de signos, como en los capítulos anteriores: la corriente entra por el terminal marcado con $+$.

### Resistor

Si $i = I_m\cos(\omega t + \phi)$, la ley de Ohm da

$$
v = iR = RI_m\cos(\omega t + \phi)
\tag{9.29}
$$

$$
\mathbf{V} = RI_m\angle\phi
\tag{9.30}
$$

$$
\mathbf{V} = R\mathbf{I}
\tag{9.31}
$$

La ley de Ohm conserva su forma, y tensión y corriente están **en fase** (figura 9.10 del libro).

### Inductor

Con la misma corriente, $v = L\,di/dt$ da

$$
v = L\frac{di}{dt} = -\omega LI_m\operatorname{sen}(\omega t + \phi)
\tag{9.32}
$$

$$
v = \omega LI_m\cos(\omega t + \phi + 90^\circ)
\tag{9.33}
$$

$$
\mathbf{V} = \omega LI_m e^{j(\phi + 90^\circ)} = \omega LI_m e^{j\phi}e^{j90^\circ} = \omega LI_m\angle(\phi + 90^\circ)
\tag{9.34}
$$

y como $e^{j90^\circ} = j$,

$$
\mathbf{V} = j\omega L\,\mathbf{I}
\tag{9.35}
$$

La tensión es $\omega L$ veces mayor que la corriente y está **adelantada 90°**; en forma equivalente, que es la que usa el libro, la corriente se atrasa 90° respecto de la tensión.
Es (9.27) aplicada a $v = L\,di/dt$: derivar es multiplicar por $j\omega$.

### Capacitor

Con $v = V_m\cos(\omega t + \phi)$ e $i = C\,dv/dt$,

$$
i = C\frac{dv}{dt}
\tag{9.36}
$$

El libro remite a los pasos del inductor; son los mismos, con los papeles de la tensión y la corriente intercambiados.
Al derivar y aplicar $-\operatorname{sen}A = \cos(A + 90^\circ)$,

$$
i = -\omega CV_m\operatorname{sen}(\omega t + \phi) = \omega CV_m\cos(\omega t + \phi + 90^\circ)
$$

cuyo fasor es $\omega CV_m e^{j\phi}e^{j90^\circ}$, es decir, $j\omega C$ veces el de la tensión:

$$
\mathbf{I} = j\omega C\,\mathbf{V}
\quad\Rightarrow\quad
\mathbf{V} = \frac{\mathbf{I}}{j\omega C}
\tag{9.37}
$$

La corriente está **adelantada 90°** respecto de la tensión, y su amplitud es $\omega C$ veces la de la tensión.
La frecuencia actúa en sentido opuesto en los dos elementos: para una misma tensión, la corriente del capacitor crece con $\omega$ ($I_m = \omega CV_m$) y la del inductor decrece ($I_m = V_m/\omega L$).
Las dos cantidades $\omega L$ y $1/(\omega C)$ se miden en ohms, como una resistencia, pero relacionan amplitudes de senoides que no están en fase: de ahí la $j$ que las acompaña.

Los diagramas fasoriales de las figuras 9.10, 9.12 y 9.14 del libro resumen los tres casos: en el resistor, $\mathbf{V}$ e $\mathbf{I}$ son colineales; en el inductor, $\mathbf{I}$ está 90° detrás de $\mathbf{V}$ en el sentido de giro antihorario; en el capacitor, 90° delante.

### Resumen de los tres elementos

| Elemento | Dominio temporal | Dominio fasorial | Fase de $\mathbf{I}$ respecto de $\mathbf{V}$ |
|:--|:--|:--|:--|
| $R$ | $v = Ri$ | $\mathbf{V} = R\mathbf{I}$ | en fase |
| $L$ | $v = L\,\dfrac{di}{dt}$ | $\mathbf{V} = j\omega L\,\mathbf{I}$ | atrasada 90° |
| $C$ | $i = C\,\dfrac{dv}{dt}$ | $\mathbf{V} = \dfrac{\mathbf{I}}{j\omega C}$ | adelantada 90° |

(Es la tabla 9.2 del libro, p. 386, con la columna de fases agregada.)
Para no confundir cuál adelanta en cada caso basta recordar la ecuación temporal: en el capacitor, la corriente es la derivada de la tensión, y derivar adelanta 90°; en el inductor, la tensión es la derivada de la corriente.

!!! warning "Adelanto y atraso dependen de cuál es la referencia"
    «La corriente del inductor se atrasa 90°» y «la tensión del inductor se adelanta 90°» dicen lo mismo.
    Las preguntas de repaso del libro se basan en esa equivalencia (la 9.5 es verdadera).
    En los sistemas de potencia la costumbre es decir el ángulo de la corriente respecto de la tensión: una carga **inductiva** toma corriente **atrasada** y una capacitiva, adelantada.

En los sistemas de potencia el inductor como equipo se llama **reactor**: hay reactores en serie, que limitan corrientes de cortocircuito, y reactores en derivación, que absorben el exceso de reactivo de las líneas largas en vacío.
Un reactor ideal en derivación conectado a una barra toma una corriente $\mathbf{I} = \mathbf{V}/(j\omega L)$, atrasada exactamente 90°, y no consume potencia activa: en cada ciclo guarda energía en su campo magnético y la devuelve.

### Ejemplo 9.8 del libro: la corriente de un inductor

La tensión $v = 12\cos(60t + 45^\circ)$ V se aplica a un inductor de 0.1 H; se pide la corriente de estado estable (p. 386).
El ejemplo no tiene figura en el libro; éste es su circuito:

![Esquema propio: una fuente senoidal de 12 cos(60t + 45°) V, con el + arriba, conectada a un inductor de 0.1 H; la tensión v del inductor tiene el + arriba, y la corriente i sale por el + de la fuente y entra al inductor por arriba.](img/cap09/esquema-inductor.png)

*Planteo.*
La tensión ya está en coseno con amplitud positiva: su fasor es $\mathbf{V} = 12\angle 45^\circ$ V, y la frecuencia, $\omega = 60\,\text{rad/s}$.
Con la convención pasiva, la corriente $i$ entra al inductor por el terminal marcado con el $+$ de $v$.

*Ecuaciones.*
La relación fasorial del inductor (9.35), despejada para la corriente:

$$
\mathbf{I} = \frac{\mathbf{V}}{j\omega L},
\qquad
j\omega L = j\,60 \cdot 0.1 = j6\,\Omega = 6\angle 90^\circ\,\Omega
$$

*Solución.*

$$
\mathbf{I} = \frac{12\angle 45^\circ}{6\angle 90^\circ} = 2\angle{-45^\circ}\,\text{A}
\qquad\Rightarrow\qquad
i(t) = 2\cos(60t - 45^\circ)\,\text{A}
$$

*Verificación.*
En el dominio del tiempo, sin fasores, la corriente obtenida debe reproducir la tensión aplicada al derivarla:

$$
v = L\frac{di}{dt} = 0.1 \cdot \bigl[-2 \cdot 60\operatorname{sen}(60t - 45^\circ)\bigr] = -12\operatorname{sen}(60t - 45^\circ) = 12\cos(60t + 45^\circ)\,\text{V}
$$

que es la tensión del enunciado.
El análisis `.ac` de la caja de código, a $f = 60/2\pi = 9.549\,\text{Hz}$, da el mismo fasor.

*Interpretación.*
La amplitud de la corriente es la de la tensión dividida por $\omega L = 6\,\Omega$, y su fase está 90° detrás: un cuarto del período $T = 2\pi/60 = 104.7\,\text{ms}$, es decir, 26.2 ms.
Con el doble de frecuencia, la misma tensión produciría la mitad de la corriente.
El resultado es sólo la respuesta forzada: al conectar la fuente aparece además un término transitorio que depende del instante de conexión (capítulo 7), y que en un inductor ideal, sin resistencia, no se extingue.

??? example "Código del ejemplo 9.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/ejemplo_9_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_9_8.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_8.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_8.m"
        ```

#### Problema de práctica 9.8: la corriente de un capacitor

La tensión $v = 6\cos(100t - 30^\circ)$ V se aplica a un capacitor de 50 µF; se pide su corriente (p. 386).
Respuesta del libro: $30\cos(100t + 60^\circ)$ mA.

*Planteo.*
Es el caso dual del ejemplo 9.8: con la convención pasiva, la corriente del capacitor es su admitancia por la tensión.
La tensión ya está en coseno: $\mathbf{V} = 6\angle{-30^\circ}$ V, con $\omega = 100\,\text{rad/s}$.

*Ecuaciones.*
La relación fasorial del capacitor (9.37): $\mathbf{I} = j\omega C\,\mathbf{V}$, con $\omega C = 100 \cdot 50 \times 10^{-6} = 5\,\text{mS}$.

*Solución.*

$$
\mathbf{I} = (0.005\angle 90^\circ)(6\angle{-30^\circ}) = 0.03\angle 60^\circ\,\text{A}
\quad\Rightarrow\quad
i(t) = 30\cos(100t + 60^\circ)\,\text{mA}
$$

La corriente adelanta 90° a la tensión.

*Verificación.*
En el tiempo, $i = C\,dv/dt = 50 \times 10^{-6} \cdot \bigl[-6 \cdot 100\operatorname{sen}(100t - 30^\circ)\bigr] = -0.03\operatorname{sen}(100t - 30^\circ) = 0.03\cos(100t + 60^\circ)$ A.
Con la impedancia, $\mathbf{Z}_C = 1/(j\omega C) = -j200\,\Omega$ y $\mathbf{I} = (6\angle{-30^\circ})/(200\angle{-90^\circ}) = 0.03\angle 60^\circ$ A.

??? example "Código del problema de práctica 9.8"

    === "Python"

        ```python title="problema_de_practica_9_8.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_8.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_8.m"
        ```

*Libro: sección 9.4, ecuaciones (9.29)–(9.37), figuras 9.9–9.14, tabla 9.2, ejemplo 9.8, pp. 385–386.*

## 9.5 Impedancia y admitancia

### La ley de Ohm fasorial

Las tres relaciones de la sección anterior,

$$
\mathbf{V} = R\mathbf{I},
\qquad
\mathbf{V} = j\omega L\,\mathbf{I},
\qquad
\mathbf{V} = \frac{\mathbf{I}}{j\omega C}
\tag{9.38}
$$

tienen la misma forma si se escribe el cociente entre la tensión y la corriente:

$$
\frac{\mathbf{V}}{\mathbf{I}} = R,
\qquad
\frac{\mathbf{V}}{\mathbf{I}} = j\omega L,
\qquad
\frac{\mathbf{V}}{\mathbf{I}} = \frac{1}{j\omega C}
\tag{9.39}
$$

Ese cociente es la **impedancia**, y con ella cualquier elemento pasivo (o cualquier red de ellos vista desde dos terminales) cumple la ley de Ohm en forma fasorial:

$$
\mathbf{Z} = \frac{\mathbf{V}}{\mathbf{I}}
\qquad\text{o}\qquad
\mathbf{V} = \mathbf{Z}\mathbf{I}
\tag{9.40}
$$

Se mide en ohms y depende de la frecuencia.
El libro hace una aclaración que evita una confusión frecuente: «Aunque es la relación entre dos fasores, la impedancia no es un fasor, porque no corresponde a una cantidad que varíe senoidalmente» (p. 387).
Un fasor representa una función del tiempo; $\mathbf{Z}$ es un número complejo que relaciona dos de ellas, y $\mathbf{Z}e^{j\omega t}$ carece de significado.
(El libro escribe $\mathbf{Z}$ en negrita, como los fasores, por ser complejo.)

| Elemento | Impedancia | Admitancia |
|:--|:--|:--|
| $R$ | $\mathbf{Z} = R$ | $\mathbf{Y} = 1/R$ |
| $L$ | $\mathbf{Z} = j\omega L$ | $\mathbf{Y} = 1/(j\omega L) = -j/(\omega L)$ |
| $C$ | $\mathbf{Z} = 1/(j\omega C) = -j/(\omega C)$ | $\mathbf{Y} = j\omega C$ |

(Tabla 9.3 del libro, p. 387.)

### Los dos extremos de frecuencia

La impedancia del inductor crece con la frecuencia y la del capacitor decrece:

- con $\omega = 0$ (cd), $\mathbf{Z}_L = 0$ y $\mathbf{Z}_C \to \infty$: el inductor es un cortocircuito y el capacitor un circuito abierto, como se estableció en los capítulos 6 y 7;
- con $\omega \to \infty$, $\mathbf{Z}_L \to \infty$ y $\mathbf{Z}_C \to 0$: a frecuencias muy altas el inductor es un circuito abierto y el capacitor un cortocircuito (figura 9.15 del libro).

Ésta es la base de los filtros (capítulo 14) y de una regla útil para controlar resultados: un circuito resuelto en ca tiene que reproducir el de cd cuando se hace $\omega = 0$.

### Resistencia y reactancia

Como número complejo,

$$
\mathbf{Z} = R + jX
\tag{9.41}
$$

$$
\mathbf{Z} = |\mathbf{Z}|\angle\theta
\tag{9.42}
$$

donde $R = \operatorname{Re}\mathbf{Z}$ es la **resistencia** y $X = \operatorname{Im}\mathbf{Z}$ la **reactancia**, ambas en ohms.
Las dos formas se relacionan como en cualquier número complejo:

$$
\mathbf{Z} = R + jX = |\mathbf{Z}|\angle\theta
\tag{9.43}
$$

$$
|\mathbf{Z}| = \sqrt{R^2 + X^2},
\qquad
\theta = \tan^{-1}\frac{X}{R}
\tag{9.44}
$$

$$
R = |\mathbf{Z}|\cos\theta,
\qquad
X = |\mathbf{Z}|\operatorname{sen}\theta
\tag{9.45}
$$

$R$ y $X$ son los catetos de un triángulo rectángulo cuya hipotenusa es $|\mathbf{Z}|$ y cuyo ángulo en el origen es $\theta$: el triángulo de impedancias.
El módulo y el ángulo tienen cada uno su significado, que resulta de escribir $\mathbf{V} = \mathbf{Z}\mathbf{I}$ en polar, con $\mathbf{V} = V_m\angle\phi_v$ e $\mathbf{I} = I_m\angle\phi_i$:

$$
V_m = |\mathbf{Z}|\,I_m,
\qquad
\phi_v = \phi_i + \theta
$$

El módulo de la impedancia es el cociente de las amplitudes, y su ángulo, el adelanto de la tensión sobre la corriente.
Si $X > 0$ la impedancia es **inductiva** (o de retardo): la corriente se atrasa respecto de la tensión un ángulo $\theta$ entre 0 y 90°.
Si $X < 0$ es **capacitiva** (o de adelanto).
La reactancia de un inductor es $X_L = \omega L$ y la de un capacitor $X_C = -1/(\omega C)$; muchos textos de potencia llaman $X_C$ al valor positivo $1/(\omega C)$ y escriben $-jX_C$, así que conviene verificar qué signo usa cada fuente.
La resistencia $R$ de una impedancia no es necesariamente la de un resistor del circuito: en una red de elementos, $R$ y $X$ dependen ambas de la frecuencia (por eso el resumen del libro escribe $R(\omega)$ y $X(\omega)$).

### Admitancia, conductancia y susceptancia

La **admitancia** es la inversa de la impedancia, en siemens (S):

$$
\mathbf{Y} = \frac{1}{\mathbf{Z}} = \frac{\mathbf{I}}{\mathbf{V}}
\tag{9.46}
$$

$$
\mathbf{Y} = G + jB
\tag{9.47}
$$

con $G = \operatorname{Re}\mathbf{Y}$ la **conductancia** y $B = \operatorname{Im}\mathbf{Y}$ la **susceptancia**.
De $\mathbf{Y} = 1/\mathbf{Z}$, multiplicando por el conjugado,

$$
G + jB = \frac{1}{R + jX}
\tag{9.48}
$$

$$
G + jB = \frac{1}{R + jX}\cdot\frac{R - jX}{R - jX} = \frac{R - jX}{R^2 + X^2}
\tag{9.49}
$$

$$
G = \frac{R}{R^2 + X^2},
\qquad
B = -\frac{X}{R^2 + X^2}
\tag{9.50}
$$

Dos consecuencias:

- **$G \ne 1/R$** salvo que $X = 0$: la conductancia de una impedancia depende también de su reactancia;
- **la susceptancia tiene el signo opuesto al de la reactancia**: una carga inductiva tiene $B < 0$ y un capacitor, $B = \omega C > 0$.

Por ejemplo, la impedancia $\mathbf{Z} = 5 - j2.5\,\Omega$ del ejemplo 9.9 tiene $R^2 + X^2 = 31.25\,\Omega^2$, de modo que $G = 5/31.25 = 0.16\,\text{S}$ y $B = +2.5/31.25 = 0.08\,\text{S}$.
La conductancia no es $1/R = 0.2\,\text{S}$, y la susceptancia es positiva porque la reactancia es negativa.
En polar la inversión es directa con (9.18e): el módulo se invierte y el ángulo cambia de signo, $\mathbf{Y} = (1/5.590)\angle{+26.57^\circ} = 0.1789\angle 26.57^\circ\,\text{S}$.

La admitancia es la magnitud natural para todo lo que está **en paralelo** (sección 9.7), y en los sistemas de potencia lo está casi todo: cargas, bancos de capacitores y reactores se conectan a las barras, y las barras se describen con la matriz de admitancias.

### Ejemplo 9.9 del libro: un circuito *RC* serie

En el ejemplo 9.9 del libro (p. 389), una fuente $v_s = 10\cos 4t$ V alimenta un resistor de 5 Ω en serie con un capacitor de 0.1 F; se piden la corriente $i(t)$ y la tensión $v(t)$ del capacitor.

![Figura 9.16: fuente vs = 10 cos 4t a la izquierda; la corriente i circula hacia la derecha por un resistor de 5 Ω y vuelve por un capacitor de 0.1 F, cuya tensión v tiene el más arriba.](img/cap09/fig-9-16.png)

*Planteo.*
Con $\omega = 4\,\text{rad/s}$, el capacitor tiene impedancia $1/(j4 \cdot 0.1) = -j2.5\,\Omega$, y la fuente es el fasor $10\angle 0^\circ$ V.
El circuito es un solo lazo con impedancia total

$$
\mathbf{Z} = 5 - j2.5\,\Omega = 5.590\angle{-26.57^\circ}\,\Omega
$$

capacitiva: la corriente adelantará a la fuente 26.57°.

*Ecuaciones.*
La LTK del lazo, con la ley de Ohm fasorial en cada elemento, da la corriente; la tensión pedida es la del capacitor:

$$
\mathbf{V}_s = (5 - j2.5)\,\mathbf{I},
\qquad
\mathbf{V} = \mathbf{Z}_C\,\mathbf{I} = -j2.5\,\mathbf{I}
$$

*Solución.*

$$
\mathbf{I} = \frac{10\angle 0^\circ}{5.590\angle{-26.57^\circ}} = 1.789\angle 26.57^\circ\,\text{A} = 1.6 + j0.8\,\text{A}
$$

El libro obtiene luego la tensión del capacitor multiplicando $\mathbf{I}$ por $\mathbf{Z}_C$; aquí se usa el divisor de tensión (9.61) de la sección 9.7, que la da sin pasar por la corriente:

$$
\mathbf{V} = \frac{-j2.5}{5 - j2.5}\cdot 10\angle 0^\circ = \frac{2.5\angle{-90^\circ}}{5.590\angle{-26.57^\circ}}\cdot 10 = 4.472\angle{-63.43^\circ}\,\text{V}
$$

$$
i(t) = 1.789\cos(4t + 26.57^\circ)\,\text{A},
\qquad
v(t) = 4.472\cos(4t - 63.43^\circ)\,\text{V}
$$

La corriente adelanta exactamente 90° a la tensión del capacitor, como corresponde.

*Verificación.*
La tensión del resistor es $5\mathbf{I} = 8 + j4 = 8.944\angle 26.57^\circ$ V, y $\mathbf{V}_R + \mathbf{V} = (8 + j4) + (2 - j4) = 10 + j0$: se cumple la LTK con fasores.
Los módulos, en cambio, no se suman: $8.944 + 4.472 = 13.4 \ne 10$, porque las dos tensiones están en cuadratura ($8.944^2 + 4.472^2 = 100$).
Un análisis `.ac` en ngspice a $f = 4/2\pi = 0.6366\,\text{Hz}$ da $\mathbf{V} = 2 - j4$ V y una corriente de fuente de $1.6 + j0.8$ A.

??? example "Código del ejemplo 9.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/ejemplo_9_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_9_9.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_9.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_9.m"
        ```

#### Problema de práctica 9.9: un circuito *RL* serie

En el circuito de la figura 9.17, una fuente $v_s = 5\operatorname{sen}10t$ V alimenta un resistor de 4 Ω en serie con un inductor de 0.2 H; se piden la tensión $v(t)$ del inductor y la corriente $i(t)$ (p. 389).
Respuesta del libro: $v = 2.236\operatorname{sen}(10t + 63.43^\circ)$ V, $i = 1.118\operatorname{sen}(10t - 26.57^\circ)$ A.

![Figura 9.17: la fuente vs = 5 sen 10t, con el + arriba, a la izquierda; la corriente i circula hacia la derecha por un resistor de 4 Ω y vuelve por un inductor de 0.2 H, cuya tensión v tiene el + arriba.](img/cap09/fig-9-17.png)

*Planteo.*
Es el ejemplo 9.9 con un inductor en lugar del capacitor y una fuente en seno.
En la referencia coseno, $5\operatorname{sen}10t = 5\cos(10t - 90^\circ)$ y $\mathbf{V}_s = 5\angle{-90^\circ}$ V; a $\omega = 10\,\text{rad/s}$ el inductor es $j\omega L = j2\,\Omega$.
El circuito es un solo lazo con $\mathbf{Z} = 4 + j2 = 4.472\angle 26.57^\circ\,\Omega$, inductiva: la corriente se atrasará 26.57° respecto de la fuente.

*Ecuaciones.*

$$
\mathbf{I} = \frac{\mathbf{V}_s}{4 + j2},
\qquad
\mathbf{V} = j2\,\mathbf{I}
$$

*Solución.*

$$
\mathbf{I} = \frac{5\angle{-90^\circ}}{4.472\angle 26.57^\circ} = 1.118\angle{-116.57^\circ}\,\text{A} = -0.5 - j1\,\text{A},
\qquad
\mathbf{V} = (2\angle 90^\circ)(1.118\angle{-116.57^\circ}) = 2.236\angle{-26.57^\circ}\,\text{V}
$$

En el dominio del tiempo, $i = 1.118\cos(10t - 116.57^\circ)$ A y $v = 2.236\cos(10t - 26.57^\circ)$ V; como $\cos x = \operatorname{sen}(x + 90^\circ)$, en seno, que es como las da el libro,

$$
i(t) = 1.118\operatorname{sen}(10t - 26.57^\circ)\,\text{A},
\qquad
v(t) = 2.236\operatorname{sen}(10t + 63.43^\circ)\,\text{V}
$$

La tensión del inductor adelanta 90° a la corriente.

*Verificación.*
LTK con fasores: la tensión del resistor es $4\mathbf{I} = -2 - j4$ V, la del inductor $\mathbf{V} = 2 - j1$ V, y su suma, $-j5 = 5\angle{-90^\circ}$ V, es la fuente.
Balance de potencia (capítulo 11): la fuente entrega $\tfrac{1}{2}\operatorname{Re}(\mathbf{V}_s\mathbf{I}^*) = \tfrac{1}{2}\operatorname{Re}\bigl[(-j5)(-0.5 + j1)\bigr] = 2.5\,\text{W}$, y el resistor absorbe $\tfrac{1}{2} \cdot 4 \cdot 1.118^2 = 2.5\,\text{W}$; el inductor no absorbe potencia media.
El análisis `.ac` de la caja de código, a $f = 10/2\pi = 1.5915\,\text{Hz}$ y con la fuente de fase $-90^\circ$, da los mismos dos fasores.

??? example "Código del problema de práctica 9.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_9_9.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_9.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_9.m"
        ```

### Ejemplo propio 9.3: la impedancia serie de una línea de 132 kV

Datos supuestos: la longitud y los parámetros por kilómetro se eligieron del orden de los de una línea aérea de 132 kV, como valores de referencia típicos, no de una línea real.
Las barras A y B del ejemplo propio 9.1 están unidas por una línea de 132 kV y 80 km, cuyo conductor tiene, a 50 Hz, una resistencia de 0.12 Ω/km y una reactancia inductiva de 0.40 Ω/km por fase.
La línea es suficientemente corta para representarla sólo con su impedancia serie (el modelo de **línea corta**, que desprecia la capacitancia entre conductores y tierra).

- a) Calcular la impedancia serie por fase en forma rectangular y polar, la inductancia por kilómetro y total, y la relación $X/R$.
- b) Calcular la admitancia serie $\mathbf{Y} = G + jB$ y comparar $G$ con $1/R$.
- c) Con las tensiones de barra del ejemplo propio 9.1, $\mathbf{V}_A = 107.78\angle 0^\circ$ kV y $\mathbf{V}_B = 105.2\angle{-12^\circ}$ kV, calcular la corriente de la línea y las caídas de tensión en su resistencia y en su reactancia.

![Esquema del ejemplo propio 9.3: la fuente V_A = 107.78∠0° kV, con el + arriba, entre tierra y el nodo A; de A a B, la línea de 132 kV y 80 km como un resistor R = 9.6 Ω en serie con un inductor jX = j32 Ω, cada uno con su + a la izquierda; la corriente I circula de A hacia B; la fuente V_B = 105.2∠−12° kV, con el + arriba, entre tierra y el nodo B.](img/cap09/esquema-linea.png)

*Planteo.*
Con el modelo de línea corta, la línea es una impedancia serie, y los parámetros por kilómetro se multiplican por la longitud.
Su admitancia es la inversa de esa impedancia, y la corriente es la tensión aplicada a la línea, $\mathbf{V}_A - \mathbf{V}_B$, dividida por ella.

*a) Impedancia.*
Los parámetros por kilómetro se multiplican por la longitud, porque 80 tramos de 1 km están en serie (9.59):

$$
\mathbf{Z} = (0.12 + j0.40) \cdot 80 = 9.6 + j32\,\Omega = 33.41\angle 73.30^\circ\,\Omega
$$

La inductancia se obtiene de $X = \omega L$: $L = 0.40/(100\pi) = 1.273\,\text{mH/km}$, 101.9 mH en total.
La relación $X/R = 32/9.6 = 3.33$ indica una línea predominantemente inductiva, con un ángulo de impedancia de 73.3°; en tensiones más altas los conductores son más gruesos y $X/R$ es todavía mayor.

*b) Admitancia.*
Con (9.50), y $R^2 + X^2 = 9.6^2 + 32^2 = 1116.16\,\Omega^2$,

$$
G = \frac{9.6}{1116.16} = 8.601\,\text{mS},
\qquad
B = -\frac{32}{1116.16} = -28.67\,\text{mS}
$$

La conductancia es doce veces menor que $1/R = 104.2\,\text{mS}$: como la reactancia domina, la admitancia de la línea es casi una susceptancia pura, negativa por ser inductiva.
Ésta es la admitancia que la línea aporta a la matriz $\mathbf{Y}_{\text{bus}}$ de la red, sumada en los elementos diagonales de las dos barras y restada en los fuera de la diagonal.

*c) Corriente y caídas.*
La tensión aplicada a la línea es la diferencia ya calculada en el ejemplo propio 9.1, $\mathbf{V}_A - \mathbf{V}_B = 22.41\angle 77.43^\circ$ kV, y

$$
\mathbf{I} = \frac{\mathbf{V}_A - \mathbf{V}_B}{\mathbf{Z}} = \frac{22\,410\angle 77.43^\circ}{33.41\angle 73.30^\circ} = 670.8\angle 4.13^\circ\,\text{A}
$$

es decir $i(t) = 670.8\cos(314.16t + 4.13^\circ)$ A, que son 474.3 A eficaces.
Las caídas son

$$
\mathbf{V}_R = 9.6\,\mathbf{I} = 6.44\angle 4.13^\circ\,\text{kV},
\qquad
\mathbf{V}_X = j32\,\mathbf{I} = 21.46\angle 94.13^\circ\,\text{kV}
$$

en fase con la corriente la primera y adelantada 90° la segunda; su suma vuelve a dar $22.41\angle 77.43^\circ$ kV, aunque sus módulos suman 27.9 kV.

*Verificación.*
Un análisis `.ac` a 50 Hz en ngspice (netlist de la caja de código) con las dos barras como fuentes de tensión ideales (107 777.5 V con fase 0° y 105 200 V con fase −12°), un resistor de 9.6 Ω y un inductor de 101.86 mH da una corriente de fuente de $669.0 + j48.3$ A (ngspice la informa con signo cambiado, porque mide la corriente que entra por el terminal positivo), es decir $670.8\angle 4.13^\circ$ A, y una tensión en el resistor de $6.423 + j0.464$ kV.

*Interpretación.*
La corriente está casi en fase con $\mathbf{V}_A$ y adelanta 16.1° a $\mathbf{V}_B$; circula de A hacia B porque A está adelantada.
La caída en la reactancia es más de tres veces la de la resistencia, y por eso los cálculos rápidos de flujos (el «flujo de potencia de cd» que usan muchas formulaciones de optimización de topología) desprecian la resistencia y tratan cada línea como una reactancia pura.
A 60 Hz, la misma línea tendría $X = 0.40 \cdot (60/50) \cdot 80 = 38.4\,\Omega$: la reactancia es proporcional a la frecuencia, y un dato de reactancia sin su frecuencia está incompleto.

??? example "Código del ejemplo propio 9.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/propio_9_3.cir"
        ```

    === "Python"

        ```python title="propio_9_3.py"
        --8<-- "src/course/apuntes/cap09/propio_9_3.py"
        ```

    === "Octave"

        ```matlab title="propio_9_3.m"
        --8<-- "src/course/apuntes/cap09/propio_9_3.m"
        ```

*Libro: sección 9.5, ecuaciones (9.38)–(9.50), figura 9.15, tabla 9.3, ejemplo 9.9, pp. 387–389.*

## 9.6 Las leyes de Kirchhoff en el dominio frecuencial

Las leyes de Kirchhoff se cumplen en cada instante; falta mostrar que se cumplen también entre fasores.
Si $v_1, \dots, v_n$ son las tensiones que se encuentran al recorrer un lazo, la LTK dice que

$$
v_1 + v_2 + \dots + v_n = 0
\tag{9.51}
$$

En estado estable senoidal, todas son cosenos de la misma frecuencia,

$$
V_{m1}\cos(\omega t + \theta_1) + V_{m2}\cos(\omega t + \theta_2) + \dots + V_{mn}\cos(\omega t + \theta_n) = 0
\tag{9.52}
$$

y por la linealidad de $\operatorname{Re}$,

$$
\operatorname{Re}\bigl[(V_{m1}e^{j\theta_1} + V_{m2}e^{j\theta_2} + \dots + V_{mn}e^{j\theta_n})\,e^{j\omega t}\bigr] = 0
\tag{9.53}
$$

$$
\operatorname{Re}\bigl[(\mathbf{V}_1 + \mathbf{V}_2 + \dots + \mathbf{V}_n)\,e^{j\omega t}\bigr] = 0
\tag{9.54}
$$

Esto tiene que valer en **todo** instante.
Si la suma de los fasores fuera un número $\mathbf{S} = S\angle\sigma$ distinto de cero, (9.54) diría que $S\cos(\omega t + \sigma) = 0$ para todo $t$, lo que es imposible; luego

$$
\mathbf{V}_1 + \mathbf{V}_2 + \dots + \mathbf{V}_n = 0
\tag{9.55}
$$

(El libro justifica el paso con $e^{j\omega t} \ne 0$; el argumento completo necesita que la igualdad valga para todo $t$, porque en un instante aislado la parte real de un complejo no nulo puede anularse.)
Del mismo modo, para las corrientes que salen de un nodo o de una superficie cerrada,

$$
i_1 + i_2 + \dots + i_n = 0
\tag{9.56}
$$

$$
\mathbf{I}_1 + \mathbf{I}_2 + \dots + \mathbf{I}_n = 0
\tag{9.57}
$$

Con la LTK, la LCK y la ley de Ohm fasorial (9.40) se dispone de todo lo necesario: las combinaciones de impedancias, los divisores, el análisis nodal y de lazo, la superposición, las transformaciones de fuente y los teoremas de Thevenin y Norton se trasladan sin cambios a la ca (capítulo 10).

!!! warning "Se suman los fasores, no los módulos"
    La LTK vale para los fasores, no para las amplitudes ni para los valores que lee un voltímetro.
    En la pregunta de repaso 9.9, un circuito *RC* serie con $|\mathbf{V}_R| = 12\,\text{V}$ y $|\mathbf{V}_C| = 5\,\text{V}$ tiene una tensión de alimentación de 13 V, no de 17 V: las dos tensiones están a 90° y se combinan como los catetos de un triángulo rectángulo.
    El ejemplo propio 9.3 mostró lo mismo con los números de una línea de transmisión.

*Libro: sección 9.6, ecuaciones (9.51)–(9.57), pp. 389–390.*

## 9.7 Combinaciones de impedancias

### Serie y divisor de tensión

$N$ impedancias en serie llevan la misma corriente; la LTK da

$$
\mathbf{V} = \mathbf{V}_1 + \mathbf{V}_2 + \dots + \mathbf{V}_N = \mathbf{I}(\mathbf{Z}_1 + \mathbf{Z}_2 + \dots + \mathbf{Z}_N)
\tag{9.58}
$$

$$
\mathbf{Z}_{\text{eq}} = \mathbf{Z}_1 + \mathbf{Z}_2 + \dots + \mathbf{Z}_N
\tag{9.59}
$$

Con dos impedancias,

$$
\mathbf{I} = \frac{\mathbf{V}}{\mathbf{Z}_1 + \mathbf{Z}_2}
\tag{9.60}
$$

$$
\mathbf{V}_1 = \frac{\mathbf{Z}_1}{\mathbf{Z}_1 + \mathbf{Z}_2}\,\mathbf{V},
\qquad
\mathbf{V}_2 = \frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}\,\mathbf{V}
\tag{9.61}
$$

que es el **divisor de tensión**.
A diferencia del caso resistivo, el factor del divisor es complejo: puede cambiar la fase y, si hay inductores y capacitores, puede tener módulo mayor que 1: una tensión parcial mayor que la total (el mismo fenómeno hace que el extremo abierto de una línea larga quede a más tensión que el extremo alimentado, el llamado efecto Ferranti).

### Paralelo y divisor de corriente

$N$ impedancias en paralelo tienen la misma tensión; la LCK da

$$
\mathbf{I} = \mathbf{I}_1 + \mathbf{I}_2 + \dots + \mathbf{I}_N = \mathbf{V}\left(\frac{1}{\mathbf{Z}_1} + \frac{1}{\mathbf{Z}_2} + \dots + \frac{1}{\mathbf{Z}_N}\right)
\tag{9.62}
$$

$$
\frac{1}{\mathbf{Z}_{\text{eq}}} = \frac{\mathbf{I}}{\mathbf{V}} = \frac{1}{\mathbf{Z}_1} + \frac{1}{\mathbf{Z}_2} + \dots + \frac{1}{\mathbf{Z}_N}
\tag{9.63}
$$

$$
\mathbf{Y}_{\text{eq}} = \mathbf{Y}_1 + \mathbf{Y}_2 + \dots + \mathbf{Y}_N
\tag{9.64}
$$

En serie se suman impedancias; en paralelo, admitancias.
Con dos impedancias,

$$
\mathbf{Z}_{\text{eq}} = \frac{1}{\mathbf{Y}_1 + \mathbf{Y}_2} = \frac{1}{1/\mathbf{Z}_1 + 1/\mathbf{Z}_2} = \frac{\mathbf{Z}_1\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}
\tag{9.65}
$$

y como $\mathbf{V} = \mathbf{I}\mathbf{Z}_{\text{eq}} = \mathbf{I}_1\mathbf{Z}_1 = \mathbf{I}_2\mathbf{Z}_2$,

$$
\mathbf{I}_1 = \frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}\,\mathbf{I},
\qquad
\mathbf{I}_2 = \frac{\mathbf{Z}_1}{\mathbf{Z}_1 + \mathbf{Z}_2}\,\mathbf{I}
\tag{9.66}
$$

que es el **divisor de corriente**: cada rama recibe la fracción que indica la impedancia de la **otra**.
Dos líneas en paralelo entre las mismas barras se reparten la corriente así, y por eso la línea de menor impedancia (la más corta, en general) se carga más; el ejemplo propio 9.7 muestra cómo se modifica ese reparto.

### Estrella y delta

Las conversiones del capítulo 2 valen con impedancias.
Con la delta $\mathbf{Z}_a$, $\mathbf{Z}_b$, $\mathbf{Z}_c$ y la estrella $\mathbf{Z}_1$, $\mathbf{Z}_2$, $\mathbf{Z}_3$ superpuestas como en la figura 9.22 del libro (cada rama de la estrella va del centro $n$ a un vértice; $\mathbf{Z}_a$ es la rama de la delta opuesta al vértice de $\mathbf{Z}_1$, $\mathbf{Z}_b$ la opuesta al de $\mathbf{Z}_2$ y $\mathbf{Z}_c$ la opuesta al de $\mathbf{Z}_3$),

$$
\mathbf{Z}_a = \frac{\mathbf{Z}_1\mathbf{Z}_2 + \mathbf{Z}_2\mathbf{Z}_3 + \mathbf{Z}_3\mathbf{Z}_1}{\mathbf{Z}_1},
\qquad
\mathbf{Z}_b = \frac{\mathbf{Z}_1\mathbf{Z}_2 + \mathbf{Z}_2\mathbf{Z}_3 + \mathbf{Z}_3\mathbf{Z}_1}{\mathbf{Z}_2},
\qquad
\mathbf{Z}_c = \frac{\mathbf{Z}_1\mathbf{Z}_2 + \mathbf{Z}_2\mathbf{Z}_3 + \mathbf{Z}_3\mathbf{Z}_1}{\mathbf{Z}_3}
\tag{9.67}
$$

$$
\mathbf{Z}_1 = \frac{\mathbf{Z}_b\mathbf{Z}_c}{\mathbf{Z}_a + \mathbf{Z}_b + \mathbf{Z}_c},
\qquad
\mathbf{Z}_2 = \frac{\mathbf{Z}_c\mathbf{Z}_a}{\mathbf{Z}_a + \mathbf{Z}_b + \mathbf{Z}_c},
\qquad
\mathbf{Z}_3 = \frac{\mathbf{Z}_a\mathbf{Z}_b}{\mathbf{Z}_a + \mathbf{Z}_b + \mathbf{Z}_c}
\tag{9.68}
$$

Para recordarlas: una rama de la estrella es el producto de las dos ramas de la delta que tocan su vértice, dividido por la suma de las tres; una rama de la delta es la suma de los productos de a pares de la estrella, dividida por la rama de la estrella del vértice opuesto.
Si las tres ramas son iguales, la red está **equilibrada**, y

$$
\mathbf{Z}_\Delta = 3\mathbf{Z}_Y
\qquad\text{o}\qquad
\mathbf{Z}_Y = \tfrac{1}{3}\mathbf{Z}_\Delta
\tag{9.69}
$$

El factor 3 resulta de cualquiera de las dos conversiones: con las tres ramas de la delta iguales a $\mathbf{Z}_\Delta$, (9.68) da $\mathbf{Z}_1 = \mathbf{Z}_\Delta^2/(3\mathbf{Z}_\Delta) = \mathbf{Z}_\Delta/3$; con las tres de la estrella iguales a $\mathbf{Z}_Y$, (9.67) da $\mathbf{Z}_a = 3\mathbf{Z}_Y^2/\mathbf{Z}_Y = 3\mathbf{Z}_Y$.
Como el factor es real, la conversión equilibrada no cambia el ángulo de la impedancia; en el caso general, en cambio, cada rama convertida combina las tres originales y su ángulo es otro (en el ejemplo 9.12, la rama $\mathbf{Z}_{an} = 1.6 + j0.8\,\Omega$ de la estrella proviene de las ramas $j4\,\Omega$ y $2 - j4\,\Omega$ de la delta, divididas por la suma de las tres).

Este caso equilibrado es el de casi todas las cargas y bancos trifásicos del capítulo 12: un banco de capacitores conectado en delta equivale a uno en estrella con un tercio de la impedancia por rama, es decir, con el triple de capacitancia.

### Ejemplo 9.10 del libro: impedancia de entrada

Se pide la impedancia de entrada del circuito de la figura 9.23 a $\omega = 50\,\text{rad/s}$ (p. 393).

![Figura 9.23: entre los terminales de entrada, por donde se mide Z_ent, un capacitor de 2 mF en serie; después, en derivación, la rama de un resistor de 3 Ω en serie con un capacitor de 10 mF, y en paralelo con ella la rama de un inductor de 0.2 H en serie con un resistor de 8 Ω.](img/cap09/fig-9-23.png)

*Planteo.*
El circuito se reduce desde el extremo opuesto a los terminales, como una red de resistores.
Se distinguen tres bloques: $\mathbf{Z}_1$, el capacitor de 2 mF, en serie con la entrada; $\mathbf{Z}_2$, la rama del resistor de 3 Ω con el capacitor de 10 mF; y $\mathbf{Z}_3$, la rama del inductor de 0.2 H con el resistor de 8 Ω.
Las ramas 2 y 3 están en paralelo, y su combinación, en serie con $\mathbf{Z}_1$:

$$
\mathbf{Z}_{\text{ent}} = \mathbf{Z}_1 + \mathbf{Z}_2 \parallel \mathbf{Z}_3
$$

*Ecuaciones.*
Las impedancias de cada elemento a 50 rad/s (tabla 9.3) y la serie dentro de cada rama (9.59):

$$
\mathbf{Z}_1 = \frac{1}{j50 \cdot 2 \times 10^{-3}} = -j10\,\Omega,
\qquad
\mathbf{Z}_2 = 3 + \frac{1}{j50 \cdot 10 \times 10^{-3}} = 3 - j2\,\Omega,
\qquad
\mathbf{Z}_3 = 8 + j50 \cdot 0.2 = 8 + j10\,\Omega
$$

*Solución.*
El paralelo es el producto sobre la suma (9.65).
El producto es $(3 - j2)(8 + j10) = 24 + j30 - j16 + 20 = 44 + j14$, y la suma, $11 + j8$; el cociente se hace real en el denominador al multiplicar por el conjugado:

$$
\mathbf{Z}_2 \parallel \mathbf{Z}_3 = \frac{44 + j14}{11 + j8} = \frac{(44 + j14)(11 - j8)}{11^2 + 8^2} = \frac{596 - j198}{185} = 3.22 - j1.07\,\Omega
$$

$$
\mathbf{Z}_{\text{ent}} = -j10 + 3.22 - j1.07 = 3.22 - j11.07\,\Omega = 11.53\angle{-73.77^\circ}\,\Omega
$$

*Verificación.*
El paralelo se calcula de nuevo con admitancias, que en paralelo se suman (9.64).
Con (9.49), $\mathbf{Y}_2 = (3 + j2)/13 = 0.2308 + j0.1538\,\text{S}$ e $\mathbf{Y}_3 = (8 - j10)/164 = 0.0488 - j0.0610\,\text{S}$; la suma es $0.2796 + j0.0928\,\text{S}$, y su inversa,

$$
\frac{0.2796 - j0.0928}{0.2796^2 + 0.0928^2} = \frac{0.2796 - j0.0928}{0.08679} = 3.22 - j1.07\,\Omega
$$

el mismo valor.
La netlist de la caja de código lo comprueba de una tercera manera: inyecta una corriente de prueba de $1\angle 0^\circ$ A por los terminales y lee la tensión, que en volts es $\mathbf{Z}_{\text{ent}}$ en ohms.

*Interpretación.*
La impedancia de entrada es capacitiva, con un ángulo de $-73.77^\circ$: la corriente que tome el circuito adelantará 73.77° a la tensión aplicada.
A esta frecuencia, y sólo a ella, el circuito equivale a un resistor de 3.22 Ω en serie con un capacitor de $1/(50 \cdot 11.07) = 1.807\,\text{mF}$.
La parte real, 3.22 Ω, no es ninguno de los resistores del circuito: es la $R(\omega)$ de la red completa.

??? example "Código del ejemplo 9.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/ejemplo_9_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_9_10.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_10.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_10.m"
        ```

#### Problema de práctica 9.10: impedancia de entrada a 10 rad/s

Se pide la impedancia de entrada del circuito de la figura 9.24 a $\omega = 10\,\text{rad/s}$ (p. 394).
Respuesta del libro: $32.38 - j73.76\,\Omega$.

![Figura 9.24: desde los terminales de entrada, por donde se mide Z_ent, un capacitor de 2 mF y un resistor de 20 Ω en serie llevan a un nodo; de él baja un capacitor de 4 mF a la línea inferior y sigue un inductor de 2 H en serie hasta un resistor de 50 Ω que también baja a la línea inferior.](img/cap09/fig-9-24.png)

*Planteo.*
Como en el ejemplo 9.10, el circuito se reduce desde el extremo opuesto a la entrada.
En serie con la entrada están el capacitor de 2 mF ($\mathbf{Z}_1$) y el resistor de 20 Ω; después, el capacitor de 4 mF ($\mathbf{Z}_2$) queda en paralelo con la rama del inductor de 2 H y el resistor de 50 Ω ($\mathbf{Z}_3$):

$$
\mathbf{Z}_{\text{ent}} = \mathbf{Z}_1 + 20 + \mathbf{Z}_2 \parallel \mathbf{Z}_3
$$

*Ecuaciones.*
Las impedancias a 10 rad/s:

$$
\mathbf{Z}_1 = \frac{1}{j10 \cdot 2 \times 10^{-3}} = -j50\,\Omega,
\qquad
\mathbf{Z}_2 = \frac{1}{j10 \cdot 4 \times 10^{-3}} = -j25\,\Omega,
\qquad
\mathbf{Z}_3 = 50 + j10 \cdot 2 = 50 + j20\,\Omega
$$

*Solución.*
El producto es $(-j25)(50 + j20) = 500 - j1250$ y la suma, $50 - j5$:

$$
\mathbf{Z}_2 \parallel \mathbf{Z}_3 = \frac{500 - j1250}{50 - j5} = \frac{(500 - j1250)(50 + j5)}{50^2 + 5^2} = \frac{31\,250 - j60\,000}{2525} = 12.376 - j23.762\,\Omega
$$

$$
\mathbf{Z}_{\text{ent}} = -j50 + 20 + 12.376 - j23.762 = 32.38 - j73.76\,\Omega = 80.56\angle{-66.30^\circ}\,\Omega
$$

*Verificación.*
El paralelo con admitancias: $\mathbf{Y}_2 = j0.04\,\text{S}$ e $\mathbf{Y}_3 = (50 - j20)/2900 = 0.017241 - j0.006897\,\text{S}$; la suma, $0.017241 + j0.033103\,\text{S}$, tiene inversa $12.376 - j23.762\,\Omega$, el mismo valor.
La netlist de la caja de código inyecta $1\angle 0^\circ$ A por los terminales y lee la tensión, que en volts es $\mathbf{Z}_{\text{ent}}$ en ohms: $32.376 - j73.762$.

??? example "Código del problema de práctica 9.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_9_10.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_10.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_10.m"
        ```

### Ejemplo 9.11 del libro: un divisor de tensión

Se pide $v_o(t)$, la tensión sobre el inductor del circuito de la figura 9.25, cuya fuente es $20\cos(4t - 15^\circ)$ V (p. 394).

![Figura 9.25: la fuente 20 cos(4t − 15°), con el + arriba, alimenta por un resistor de 60 Ω en serie un capacitor de 10 mF y un inductor de 5 H en paralelo; la salida v_o se toma sobre el inductor, con el + arriba.](img/cap09/fig-9-25.png)

*Planteo.*
El primer paso es pasar el circuito al dominio fasorial (figura 9.26 del libro): la fuente es $\mathbf{V}_s = 20\angle{-15^\circ}$ V, con $\omega = 4\,\text{rad/s}$, y cada elemento se reemplaza por su impedancia.
El capacitor y el inductor están en paralelo, y la salida es la tensión de ese paralelo; con el resistor en serie forman un divisor de tensión.

*Ecuaciones.*

$$
10\,\text{mF}:\; \frac{1}{j4 \cdot 10 \times 10^{-3}} = -j25\,\Omega,
\qquad
5\,\text{H}:\; j4 \cdot 5 = j20\,\Omega
$$

$$
\mathbf{Z}_1 = 60\,\Omega,
\qquad
\mathbf{Z}_2 = \frac{(-j25)(j20)}{-j25 + j20} = \frac{500}{-j5} = j100\,\Omega,
\qquad
\mathbf{V}_o = \frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}\,\mathbf{V}_s
$$

*Solución.*
El factor del divisor se calcula en polar, con $60 + j100 = 116.62\angle 59.04^\circ\,\Omega$:

$$
\frac{j100}{60 + j100} = \frac{100\angle 90^\circ}{116.62\angle 59.04^\circ} = 0.8575\angle 30.96^\circ
$$

$$
\mathbf{V}_o = (0.8575\angle 30.96^\circ)(20\angle{-15^\circ}) = 17.15\angle 15.96^\circ\,\text{V}
\qquad\Rightarrow\qquad
v_o(t) = 17.15\cos(4t + 15.96^\circ)\,\text{V}
$$

*Verificación.*
Con una ecuación de nodo en lugar del divisor.
La LCK en el nodo de salida, con las corrientes que salen por el resistor, el capacitor y el inductor, es

$$
\frac{\mathbf{V}_o - \mathbf{V}_s}{60} + \frac{\mathbf{V}_o}{-j25} + \frac{\mathbf{V}_o}{j20} = 0
$$

Como $1/(-j25) = j0.04\,\text{S}$ y $1/(j20) = -j0.05\,\text{S}$, al multiplicar por 60 queda $\mathbf{V}_o(1 - j0.6) = \mathbf{V}_s$, y $1/(1 - j0.6) = 1/(1.1662\angle{-30.96^\circ}) = 0.8575\angle 30.96^\circ$, el factor del divisor.
Las corrientes de las ramas confirman la LCK: por el resistor entra $(\mathbf{V}_s - \mathbf{V}_o)/60 = 0.1715\angle{-74.04^\circ}$ A; por el capacitor sale $0.6860\angle 105.96^\circ$ A y por el inductor, $0.8575\angle{-74.04^\circ}$ A.
Las dos últimas están en oposición, y su suma es $(0.8575 - 0.6860)\angle{-74.04^\circ} = 0.1715\angle{-74.04^\circ}$ A.

*Interpretación.*
El paralelo de un capacitor y un inductor resulta inductivo porque domina la rama de menor impedancia, la del inductor.
Su impedancia, $j100\,\Omega$, es mayor que la de cualquiera de las dos ramas: las reactancias, de signos opuestos, casi se cancelan en el denominador de (9.65), lo que anticipa la resonancia en paralelo del capítulo 14.
Por la misma razón, las corrientes del capacitor y del inductor son cuatro y cinco veces la de la fuente: circulan sobre todo entre los dos elementos.
La salida adelanta 30.96° a la fuente, con el 86 % de su amplitud.

??? example "Código del ejemplo 9.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/ejemplo_9_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_9_11.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_11.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_11.m"
        ```

#### Problema de práctica 9.11: un divisor con un paralelo *RL*

Se pide $v_o$ en el circuito de la figura 9.27 (p. 394).
Respuesta del libro: $v_o(t) = 7.071\cos(10t - 60^\circ)$ V.

![Figura 9.27: la fuente 10 cos(10t + 75°), con el + arriba, alimenta un inductor de 0.5 H en paralelo con un resistor de 10 Ω, en serie con un capacitor de 1/20 F que baja a la línea inferior; la salida v_o se toma sobre el capacitor, con el + arriba.](img/cap09/fig-9-27.png)

*Planteo.*
A $\omega = 10\,\text{rad/s}$ la fuente es $\mathbf{V}_s = 10\angle 75^\circ$ V.
El paralelo del inductor y el resistor está en serie con el capacitor, y la salida es la tensión del capacitor: es un divisor de tensión, como en el ejemplo 9.11.

*Ecuaciones.*

$$
0.5\,\text{H}:\; j10 \cdot 0.5 = j5\,\Omega,
\qquad
\tfrac{1}{20}\,\text{F}:\; \frac{1}{j10/20} = -j2\,\Omega
$$

$$
\mathbf{Z}_p = \frac{j5 \cdot 10}{10 + j5} = \frac{j50\,(10 - j5)}{125} = 2 + j4\,\Omega,
\qquad
\mathbf{V}_o = \frac{-j2}{\mathbf{Z}_p - j2}\,\mathbf{V}_s
$$

*Solución.*
El factor del divisor es

$$
\frac{-j2}{2 + j2} = \frac{2\angle{-90^\circ}}{2.828\angle 45^\circ} = 0.7071\angle{-135^\circ}
$$

$$
\mathbf{V}_o = (0.7071\angle{-135^\circ})(10\angle 75^\circ) = 7.071\angle{-60^\circ}\,\text{V}
\quad\Rightarrow\quad
v_o(t) = 7.071\cos(10t - 60^\circ)\,\text{V}
$$

*Verificación.*
Con una ecuación de nodo en la salida: $(\mathbf{V}_o - \mathbf{V}_s)(1/10 + 1/j5) + j0.5\,\mathbf{V}_o = 0$, con $1/10 + 1/j5 = 0.1 - j0.2\,\text{S}$, da

$$
\mathbf{V}_o = \frac{0.1 - j0.2}{0.1 + j0.3}\,\mathbf{V}_s = \frac{(0.1 - j0.2)(0.1 - j0.3)}{0.1}\,\mathbf{V}_s = (-0.5 - j0.5)\,\mathbf{V}_s
$$

y $-0.5 - j0.5 = 0.7071\angle{-135^\circ}$ es el mismo factor.
El análisis `.ac` de la caja de código da $\mathbf{V}_o = 3.5355 - j6.1237$ V, es decir $7.071\angle{-60^\circ}$ V.

??? example "Código del problema de práctica 9.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_9_11.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_11.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_11.m"
        ```

### Ejemplo 9.12 del libro: una delta dentro de la red

En el ejemplo 9.12 del libro (p. 395), una fuente de $50\angle 0^\circ$ V alimenta, a través de 12 Ω, una red de tres nodos $a$, $b$, $c$: entre $a$ y $b$ hay $j4\,\Omega$, entre $a$ y $c$ la serie de 2 Ω y $-j4\,\Omega$, entre $b$ y $c$ 8 Ω; del nodo $b$ a tierra hay $-j3\,\Omega$, y del nodo $c$ a tierra, $j6\,\Omega$ en serie con 8 Ω.
Se pide la corriente $\mathbf{I}$ de la fuente.

![Figura 9.28: la fuente de 50∠0° V con un resistor de 12 Ω en serie llega al nodo a; de a salen j4 Ω hacia el nodo b y, por arriba, 2 Ω en serie con −j4 Ω hacia el nodo c; entre b y c hay 8 Ω; de b a la línea inferior baja un capacitor de −j3 Ω y de c bajan j6 Ω y 8 Ω en serie; la corriente I sale de la fuente hacia el resistor de 12 Ω.](img/cap09/fig-9-28.png)

*Planteo.*
No hay ningún par de impedancias en serie o en paralelo para combinar: las tres ramas entre $a$, $b$ y $c$ forman una delta.
Convertida en estrella con (9.68), el circuito se reduce con serie y paralelo (figura 9.29 del libro).

*Ecuaciones.*
La estrella tiene un nodo nuevo, el centro $n$, y tres ramas, $\mathbf{Z}_{an}$, $\mathbf{Z}_{bn}$ y $\mathbf{Z}_{cn}$.
Después de la conversión, la fuente ve el resistor de 12 Ω en serie con $\mathbf{Z}_{an}$ y con el paralelo de los dos caminos que van de $n$ a la línea inferior, uno por $b$ y otro por $c$:

$$
\mathbf{Z} = 12 + \mathbf{Z}_{an} + (\mathbf{Z}_{bn} - j3) \parallel (\mathbf{Z}_{cn} + j6 + 8),
\qquad
\mathbf{I} = \frac{50\angle 0^\circ}{\mathbf{Z}}
$$

*Solución con la conversión.*
La suma de las tres ramas de la delta es $j4 + (2 - j4) + 8 = 10\,\Omega$, y cada rama de la estrella es el producto de las dos ramas que llegan a su vértice dividido por 10:

$$
\mathbf{Z}_{an} = \frac{j4(2 - j4)}{10} = 1.6 + j0.8\,\Omega,
\qquad
\mathbf{Z}_{bn} = \frac{j4 \cdot 8}{10} = j3.2\,\Omega,
\qquad
\mathbf{Z}_{cn} = \frac{8(2 - j4)}{10} = 1.6 - j3.2\,\Omega
$$

Desde el centro $n$ hay dos caminos a tierra: por $b$, $\mathbf{Z}_{bn} - j3 = j0.2\,\Omega$, y por $c$, $\mathbf{Z}_{cn} + 8 + j6 = 9.6 + j2.8\,\Omega$.
Su paralelo es

$$
\frac{j0.2\,(9.6 + j2.8)}{9.6 + j3.0} = 0.0038 + j0.1988\,\Omega
$$

y la impedancia total vista por la fuente,

$$
\mathbf{Z} = 12 + (1.6 + j0.8) + (0.0038 + j0.1988) = 13.604 + j0.999\,\Omega = 13.64\angle 4.20^\circ\,\Omega
$$

$$
\mathbf{I} = \frac{50\angle 0^\circ}{13.64\angle 4.20^\circ} = 3.666\angle{-4.20^\circ}\,\text{A}
$$

El libro redondea el paralelo a $j0.2$ y la impedancia a $13.6 + j1\,\Omega$, y da el ángulo como 4.204°; sin redondear es 4.199°.

*Verificación por análisis nodal.*
Sin convertir nada, las ecuaciones de nodo en $a$, $b$ y $c$ (la del nodo $a$ con la fuente a través de 12 Ω) dan

$$
\mathbf{V}_a = 6.926\angle 27.71^\circ\,\text{V},
\qquad
\mathbf{V}_b = 10.93\angle{-95.29^\circ}\,\text{V},
\qquad
\mathbf{V}_c = 0.729\angle 105.32^\circ\,\text{V}
$$

e $\mathbf{I} = (50 - \mathbf{V}_a)/12 = 3.666\angle{-4.20^\circ}$ A, lo mismo.
La potencia compleja que entrega la fuente, $\tfrac{1}{2}\mathbf{V}\mathbf{I}^* = 91.39 + j6.71$ VA, coincide con la suma de las que absorben las seis impedancias (capítulo 11).
En ngspice, con el recurso de $\omega = 1\,\text{rad/s}$ de la página de ejercicios del capítulo 10 ($j4\,\Omega \to 4$ H, $-j4\,\Omega \to 0.25$ F, $-j3\,\Omega \to 1/3$ F, $j6\,\Omega \to 6$ H), el análisis `.ac` a $f = 1/2\pi$ Hz da la misma corriente y las mismas tensiones de nodo.

*Interpretación.*
La tensión del nodo $b$, 10.93 V, es mayor que la del nodo $a$, 6.93 V, que es el que lo alimenta.
En el camino de $n$ a tierra por $b$, el inductor equivalente de $j3.2\,\Omega$ y el capacitor de $-j3\,\Omega$ casi se cancelan ($j0.2\,\Omega$): están cerca de la resonancia serie (capítulo 14), y la corriente grande que circula por ellos produce tensiones parciales grandes.
En una red de ca, a diferencia de una de cd con resistores, una tensión interna puede superar a la de la fuente.

??? example "Código del ejemplo 9.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/ejemplo_9_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_9_12.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_12.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_12.m"
        ```

#### Problema de práctica 9.12: otra delta dentro de la red

Se pide la corriente $\mathbf{I}$ de la fuente en el circuito de la figura 9.30 (p. 396).
Respuesta del libro: $6.364\angle 3.802^\circ$ A.

![Figura 9.30: la fuente de 30∠0° V, con el + arriba, entrega la corriente I al vértice superior de un rombo; del vértice superior bajan j4 Ω hacia el vértice izquierdo y −j3 Ω hacia el derecho; entre los vértices izquierdo y derecho hay 8 Ω en serie con j5 Ω; del vértice izquierdo al inferior, 5 Ω en serie con −j2 Ω, y del derecho al inferior, 10 Ω; el vértice inferior vuelve a la fuente.](img/cap09/fig-9-30.png)

*Planteo.*
Se llama $a$ al vértice superior, $b$ al izquierdo, $c$ al derecho y referencia al inferior.
Como en el ejemplo 9.12, ningún par de impedancias está en serie o en paralelo: las ramas $a$-$b$ ($j4\,\Omega$), $a$-$c$ ($-j3\,\Omega$) y $b$-$c$ ($8 + j5\,\Omega$) forman una delta, que se convierte en una estrella de centro $n$ con (9.68).
Después, la fuente ve $\mathbf{Z}_{an}$ en serie con el paralelo de los caminos de $n$ a la referencia por $b$ y por $c$.

*Ecuaciones.*

$$
\mathbf{Z} = \mathbf{Z}_{an} + (\mathbf{Z}_{bn} + 5 - j2) \parallel (\mathbf{Z}_{cn} + 10),
\qquad
\mathbf{I} = \frac{30\angle 0^\circ}{\mathbf{Z}}
$$

*Solución.*
La suma de las ramas de la delta es $j4 - j3 + 8 + j5 = 8 + j6 = 10\angle 36.87^\circ\,\Omega$, y

$$
\mathbf{Z}_{an} = \frac{j4\,(-j3)}{8 + j6} = 0.96 - j0.72\,\Omega,
\qquad
\mathbf{Z}_{bn} = \frac{j4\,(8 + j5)}{8 + j6} = 0.32 + j3.76\,\Omega,
\qquad
\mathbf{Z}_{cn} = \frac{-j3\,(8 + j5)}{8 + j6} = -0.24 - j2.82\,\Omega
$$

La parte real negativa de $\mathbf{Z}_{cn}$ no corresponde a ningún elemento: la estrella es un equivalente matemático, válido sólo para los tres vértices.
Los dos caminos son $0.32 + j3.76 + 5 - j2 = 5.32 + j1.76\,\Omega$ y $-0.24 - j2.82 + 10 = 9.76 - j2.82\,\Omega$; su paralelo,

$$
\frac{(5.32 + j1.76)(9.76 - j2.82)}{15.08 - j1.06} = 3.7437 + j0.4074\,\Omega
$$

$$
\mathbf{Z} = 0.96 - j0.72 + 3.7437 + j0.4074 = 4.7037 - j0.3126\,\Omega = 4.7141\angle{-3.802^\circ}\,\Omega
$$

$$
\mathbf{I} = \frac{30\angle 0^\circ}{4.7141\angle{-3.802^\circ}} = 6.364\angle 3.802^\circ\,\text{A}
$$

*Verificación.*
Sin conversión, por análisis nodal con $\mathbf{V}_a = 30$ V: las ecuaciones de los nodos $b$ y $c$ dan $\mathbf{V}_b = 23.031\angle{-30.09^\circ}$ V y $\mathbf{V}_c = 23.590\angle 26.13^\circ$ V, y la corriente que sale de $a$ por las dos ramas, $(30 - \mathbf{V}_b)/j4 + (30 - \mathbf{V}_c)/(-j3) = 6.364\angle 3.802^\circ$ A.
La potencia compleja que entrega la fuente, $\tfrac{1}{2}\mathbf{V}\mathbf{I}^* = 95.25 - j6.33$ VA, es la suma de las que absorben las cinco ramas (capítulo 11).
El análisis `.ac` de la caja de código usa el recurso de $\omega = 1\,\text{rad/s}$ del ejemplo 9.12 ($j4\,\Omega \to 4$ H, $-j3\,\Omega \to 1/3$ F, $j5\,\Omega \to 5$ H, $-j2\,\Omega \to 0.5$ F) y da $\mathbf{I} = 6.3499 + j0.4220$ A.

??? example "Código del problema de práctica 9.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_9_12.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_12.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_12.m"
        ```

### Ejemplo propio 9.5: una carga con un banco de capacitores en derivación

Datos supuestos: la tensión de la barra y la impedancia de la carga se eligieron para el ejemplo.
Una barra de 13.2 kV, 50 Hz, alimenta una carga industrial que, por fase (en su estrella equivalente), se comporta como una impedancia de $40 + j30\,\Omega$.
Se quiere instalar en la misma barra un banco de capacitores en estrella que haga que la corriente que llega por el alimentador quede en fase con la tensión.

- a) Calcular la admitancia de la carga y la capacitancia por fase del banco.
- b) Calcular los fasores de corriente de la carga, del banco y del alimentador, tomando como referencia la tensión de fase.
- c) Calcular en cuánto se reducen la corriente del alimentador y sus pérdidas.

![Esquema del ejemplo propio 9.5, por fase: la fuente V = V_m∠0°, la tensión de fase de la barra de 13.2 kV y 50 Hz, con el + arriba, entrega por el alimentador la corriente I_alim hacia la barra; de la barra bajan a tierra el banco, un capacitor C recorrido por I_banco, y la carga, un resistor de 40 Ω en serie con un inductor de j30 Ω, recorrida por I_carga.](img/cap09/esquema-banco.png)

*Planteo.*
La corriente del alimentador queda en fase con la tensión cuando la admitancia total de la barra es real: el banco, en paralelo con la carga, debe anular su susceptancia.
Con la tensión de fase como referencia, la corriente de cada rama es esa tensión por la admitancia de la rama.

*a) Admitancia y capacitancia.*
Con (9.50),

$$
\mathbf{Y}_{\text{carga}} = \frac{1}{40 + j30} = \frac{40 - j30}{2500} = 0.016 - j0.012\,\text{S}
$$

Carga y banco están en paralelo, así que sus admitancias se suman (9.64).
Para que la suma sea real, el banco debe aportar una susceptancia $+0.012$ S:

$$
\omega C = 0.012\,\text{S}
\qquad\Rightarrow\qquad
C = \frac{0.012}{100\pi} = 38.20\,\mu\text{F}
$$

y entonces $\mathbf{Y}_{\text{eq}} = 0.016\,\text{S}$, es decir, $\mathbf{Z}_{\text{eq}} = 62.5\,\Omega$ resistivos.

*b) Corrientes.*
La tensión de fase tiene amplitud $V_m = \sqrt{2}\cdot 13.2/\sqrt{3} = 10.778\,\text{kV}$; con ella como referencia,

$$
\mathbf{I}_{\text{carga}} = 10\,778\,(0.016 - j0.012) = 172.4 - j129.3\,\text{A} = 215.6\angle{-36.87^\circ}\,\text{A}
$$

$$
\mathbf{I}_{\text{banco}} = 10\,778 \cdot j0.012 = j129.3\,\text{A} = 129.3\angle 90^\circ\,\text{A}
$$

$$
\mathbf{I}_{\text{alim}} = \mathbf{I}_{\text{carga}} + \mathbf{I}_{\text{banco}} = 172.4\angle 0^\circ\,\text{A}
$$

En valores eficaces, 152.4 A, 91.5 A y 121.9 A.
La corriente de la carga tiene una componente en fase con la tensión (172.4 A) y otra atrasada 90° (129.3 A); el banco produce una corriente adelantada 90° de igual módulo, y el alimentador sólo lleva la componente en fase.

![Gráfica propia: diagrama fasorial con la tensión V de referencia sobre el eje real; I carga, de 215.6 A a −36.87°; desde su punta, I banco, de 129.3 A, vertical hacia arriba; la suma, I alim, de 172.4 A, queda sobre el eje real, en fase con V.](img/cap09/grafica-banco.png)

*c) Reducción.*
La corriente del alimentador baja de 215.6 A a 172.4 A, un 20 %.
Las pérdidas en el alimentador son proporcionales al cuadrado de la corriente: pasan a ser el $0.8^2 = 64\,\%$ de las que había, un 36 % menos.

*Verificación.*
Con el divisor de corriente (9.66) aplicado a la corriente del alimentador, $172.4 \cdot \mathbf{Z}_{\text{banco}}/(\mathbf{Z}_{\text{carga}} + \mathbf{Z}_{\text{banco}})$ devuelve $215.6\angle{-36.87^\circ}$ A para la carga, y el complemento, $129.3\angle 90^\circ$ A para el banco.
Un análisis `.ac` a 50 Hz en ngspice (netlist de la caja de código: fuente de 10 777.75 V, carga de 40 Ω en serie con 95.49 mH, capacitor de 38.197 µF) da $172.444 - j129.333$ A en la carga, $j129.333$ A en el banco y 172.444 A, con parte imaginaria nula, en la fuente.
Las corrientes de las ramas suman 344.9 A en módulo y la del alimentador es 172.4 A: la LCK vale para fasores, no para módulos.

*Interpretación.*
El banco entrega en el lugar la corriente reactiva que la carga necesita, y el alimentador deja de transportarla; en el lenguaje del capítulo 11, es un banco de $3 \cdot (7.621\,\text{kV})^2 \cdot 0.012\,\text{S} = 2.09\,\text{Mvar}$ que compensa el factor de potencia de la carga hasta la unidad.
En una red, conectar o desconectar bancos de capacitores en derivación es una de las maniobras discretas que un problema de optimización puede decidir, junto con abrir o cerrar líneas: cada banco suma su susceptancia $\omega C$ al elemento diagonal de su barra en $\mathbf{Y}_{\text{bus}}$.

??? example "Código del ejemplo propio 9.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/propio_9_5.cir"
        ```

    === "Python"

        ```python title="propio_9_5.py"
        --8<-- "src/course/apuntes/cap09/propio_9_5.py"
        ```

    === "Octave"

        ```matlab title="propio_9_5.m"
        --8<-- "src/course/apuntes/cap09/propio_9_5.m"
        ```

*Libro: sección 9.7, ecuaciones (9.58)–(9.69), figuras 9.18–9.29, ejemplos 9.10–9.12, pp. 390–396.*

## 9.8 Aplicaciones

Los circuitos *RC*, *RL* y *RLC* tienen en ca muchos usos (acoplamiento, filtros, resonancia, transformadores); el libro elige por ahora los dos más simples, los desfasadores y los puentes, y deja los demás para capítulos posteriores.

### 9.8.1 Desfasadores

Un **desfasador** produce una tensión de salida corrida en fase respecto de la de entrada, para compensar un desfase no deseado o para obtener uno buscado.
El más simple es un *RC* serie (figura 9.31): como la impedancia es capacitiva, la corriente adelanta a la tensión de entrada un ángulo $\theta$ entre 0 y 90°.

![Figura 9.31: a) entre los terminales de entrada, con tensión Vi, un capacitor C en serie con un resistor R; la salida Vo se toma sobre el resistor; b) el mismo circuito con R y C intercambiados y la salida Vo tomada sobre el capacitor; en ambos, la corriente I entra por el terminal superior.](img/cap09/fig-9-31.png)

Con $\mathbf{Z} = R + jX_C$ y $X_C = -1/(\omega C)$, el ángulo de la corriente respecto de $\mathbf{V}_i$ es

$$
\theta = \tan^{-1}\frac{-X_C}{R} = \tan^{-1}\frac{1}{\omega RC}
\tag{9.70}
$$

!!! warning "Errata del libro"
    (9.70), p. 396, dice $\theta = \tan^{-1}(X_C/R)$ con $X_C = -1/(\omega C)$; debe decir $\theta = \tan^{-1}(-X_C/R) = \tan^{-1}\bigl(1/(\omega RC)\bigr)$, porque con $X_C$ negativo la fórmula impresa da un ángulo negativo, mientras que el texto, con razón, afirma que la corriente adelanta un ángulo $0 < \theta < 90^\circ$.

La fórmula impresa es correcta sólo si se entiende $X_C$ como el valor absoluto de la reactancia.

Las dos salidas se obtienen con el divisor de tensión:

- **salida sobre el resistor** (figura 9.31a): $\mathbf{V}_o/\mathbf{V}_i = R/(R + 1/j\omega C) = j\omega RC/(1 + j\omega RC)$, en fase con la corriente, es decir **adelantada** $\theta$; su módulo es $\cos\theta$;
- **salida sobre el capacitor** (figura 9.31b): $\mathbf{V}_o/\mathbf{V}_i = 1/(1 + j\omega RC)$, 90° detrás de la corriente, es decir **atrasada** $90^\circ - \theta = \tan^{-1}(\omega RC)$; su módulo es $\operatorname{sen}\theta$.

En los dos casos el desfase depende de $R$, $C$ **y la frecuencia**, y cuanto más se acerca a 90°, menor es la salida: el desfasador es también un divisor de tensión.
Por eso una sola etapa sirve para desfases moderados, y para más de unos 60° se conectan etapas en cascada.
Los desfases de las etapas se suman sólo aproximadamente, porque cada etapa carga a la anterior; con un amplificador operacional de separador entre etapas la suma es exacta.

Los módulos y los ángulos de las dos salidas se deducen del factor del divisor.
Para la salida sobre el resistor, numerador y denominador se pasan a polar:

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{j\omega RC}{1 + j\omega RC} = \frac{\omega RC}{\sqrt{1 + (\omega RC)^2}}\,\angle\bigl(90^\circ - \tan^{-1}\omega RC\bigr)
$$

Como $\tan\theta = 1/(\omega RC)$, el ángulo $\tan^{-1}\omega RC$ es el complemento de $\theta$, y el ángulo de la salida es $\theta$.
En el triángulo rectángulo de catetos $\omega RC$ y 1, el cateto adyacente a $\theta$ es $\omega RC$ y la hipotenusa $\sqrt{1 + (\omega RC)^2}$: el módulo es $\cos\theta$.
La salida sobre el capacitor se obtiene igual, con módulo $1/\sqrt{1 + (\omega RC)^2} = \operatorname{sen}\theta$ y ángulo $-\tan^{-1}\omega RC = -(90^\circ - \theta)$.

| Adelanto $\theta$ de la salida sobre $R$ | $\omega RC$ | $\lvert\mathbf{V}_o/\mathbf{V}_i\rvert = \cos\theta$ |
|:--|:--|:--|
| 45° | 1 | 0.707 |
| 60° | 0.577 | 0.500 |
| 80° | 0.176 | 0.174 |

Con 60° de adelanto queda la mitad de la amplitud, y con 80°, menos de la quinta parte: de ahí el límite práctico de unos 60° por etapa.

### Ejemplo 9.13 del libro: un adelanto de 90° con dos etapas *RC*

Se pide diseñar un circuito *RC* cuya salida adelante 90° a la entrada (p. 397).

![Figura 9.33: entre los terminales de entrada, con V_i y el + arriba, un capacitor de −j20 Ω en serie hasta el nodo V_1, un resistor de 20 Ω de V_1 a la línea inferior, otro capacitor de −j20 Ω en serie y un resistor de 20 Ω en derivación, sobre el que se toma la salida V_o, con el + arriba; una flecha marca la impedancia Z vista desde V_1 hacia la derecha.](img/cap09/fig-9-33.png)

*Planteo.*
Una sola etapa no alcanza: con $\theta = 90^\circ$ su salida sería nula.
El libro reparte el desfase en dos etapas de 45°, del tipo de la figura 9.31a (salida sobre el resistor).
Una etapa adelanta 45° cuando $\omega RC = 1$, es decir, cuando $R = |X_C|$; se elige $R = |X_C| = 20\,\Omega$ a la frecuencia de trabajo, y queda el circuito de la figura 9.33.
La segunda etapa carga a la primera, de modo que la suma de 45° más 45° no está garantizada: hay que calcularla.

*Ecuaciones.*
Desde el nodo $\mathbf{V}_1$ hacia la derecha se ve el resistor de 20 Ω en paralelo con toda la segunda etapa, $20 - j20\,\Omega$; esa impedancia $\mathbf{Z}$ forma el primer divisor con el capacitor de entrada, y el segundo divisor es la segunda etapa:

$$
\mathbf{Z} = 20 \parallel (20 - j20),
\qquad
\mathbf{V}_1 = \frac{\mathbf{Z}}{\mathbf{Z} - j20}\,\mathbf{V}_i,
\qquad
\mathbf{V}_o = \frac{20}{20 - j20}\,\mathbf{V}_1
$$

*Solución.*

$$
\mathbf{Z} = \frac{20(20 - j20)}{40 - j20} = \frac{20(20 - j20)(40 + j20)}{40^2 + 20^2} = \frac{24\,000 - j8000}{2000} = 12 - j4\,\Omega
$$

$$
\frac{\mathbf{V}_1}{\mathbf{V}_i} = \frac{12 - j4}{12 - j24} = \frac{12.649\angle{-18.43^\circ}}{26.833\angle{-63.43^\circ}} = 0.4714\angle 45^\circ = \frac{\sqrt{2}}{3}\angle 45^\circ
$$

$$
\frac{\mathbf{V}_o}{\mathbf{V}_1} = \frac{20}{20 - j20} = \frac{1}{1 - j} = \frac{\sqrt{2}}{2}\angle 45^\circ
$$

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \Bigl(\frac{\sqrt{2}}{2}\angle 45^\circ\Bigr)\Bigl(\frac{\sqrt{2}}{3}\angle 45^\circ\Bigr) = \frac{1}{3}\angle 90^\circ
$$

La salida adelanta exactamente 90° a la entrada, con un tercio de su amplitud.

*Verificación.*
Por análisis nodal, sin calcular $\mathbf{Z}$, con $\mathbf{V}_i = 1\angle 0^\circ$ V.
La admitancia de cada capacitor es $1/(-j20) = j0.05\,\text{S}$ y la de cada resistor, 0.05 S.
La LCK en el nodo de salida, $j0.05(\mathbf{V}_o - \mathbf{V}_1) + 0.05\,\mathbf{V}_o = 0$, da $\mathbf{V}_1 = (1 - j)\,\mathbf{V}_o$.
La LCK en el nodo $\mathbf{V}_1$ es

$$
j0.05(\mathbf{V}_1 - 1) + 0.05\,\mathbf{V}_1 + j0.05(\mathbf{V}_1 - \mathbf{V}_o) = 0
\quad\Rightarrow\quad
(0.05 + j0.1)\,\mathbf{V}_1 - j0.05\,\mathbf{V}_o = j0.05
$$

Al sustituir $\mathbf{V}_1$, el coeficiente de $\mathbf{V}_o$ es $(0.05 + j0.1)(1 - j) - j0.05 = 0.15$, real, y

$$
\mathbf{V}_o = \frac{j0.05}{0.15} = \frac{j}{3}\,\text{V},
\qquad
\mathbf{V}_1 = (1 - j)\frac{j}{3} = \frac{1 + j}{3} = 0.4714\angle 45^\circ\,\text{V}
$$

los mismos dos fasores.

*Interpretación.*
Aislada, cada etapa daría $(\sqrt{2}/2)\angle 45^\circ$, y dos etapas con un separador entre ellas, $0.5\angle 90^\circ$.
Cargada por la segunda, la primera conserva sus 45° pero su módulo baja de 0.707 a 0.471, y la salida es un tercio de la entrada en lugar de la mitad.
Que los 45° se conserven es una propiedad de estos valores, no una regla: el ejemplo 9.14 muestra dos etapas cuyos desfases cargados no son los de las etapas aisladas.
El diseño vale para una sola frecuencia.
Si la frecuencia baja a la mitad, $|X_C|$ sube a 40 Ω y la salida es $0.149\angle 116.57^\circ$ de la entrada; si sube al doble, $|X_C| = 10\,\Omega$ y la salida es $0.596\angle 63.43^\circ$.
El libro deja el diseño en ohms; para una frecuencia de trabajo de 1 kHz (dato supuesto), $|X_C| = 20\,\Omega$ corresponde a $C = 1/(2\pi \cdot 1000 \cdot 20) = 7.96\,\mu\text{F}$.

??? example "Código del ejemplo 9.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/ejemplo_9_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_9_13.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_13.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_13.m"
        ```

#### Problema de práctica 9.13: un atraso de 90° con dos etapas *RC*

Se pide un circuito *RC* cuya salida atrase 90° respecto de la entrada, y la tensión de salida cuando se aplican 10 V eficaces (p. 397).
Respuesta del libro: el diseño de la figura 9.34 como representativo, y 3.33 V eficaces.

![Figura 9.34: entre los terminales de entrada, con V_i y el + arriba, un resistor de 10 Ω en serie hasta un nodo intermedio, un capacitor de −j10 Ω de ese nodo a la línea inferior, otro resistor de 10 Ω en serie y un capacitor de −j10 Ω en derivación, sobre el que se toma la salida V_o, con el + arriba.](img/cap09/fig-9-34.png)

*Planteo.*
Es el ejemplo 9.13 con las etapas de la figura 9.31b, salida sobre el capacitor: cada etapa aislada atrasa $\tan^{-1}(\omega RC)$, 45° cuando $R = |X_C|$.
El libro elige $R = |X_C| = 10\,\Omega$ a la frecuencia de trabajo y dos etapas en cascada; como la segunda carga a la primera, la suma de los dos atrasos se calcula.
Se llama $\mathbf{V}_1$ al nodo intermedio.

*Ecuaciones.*
Desde $\mathbf{V}_1$ hacia la derecha se ve el capacitor de $-j10\,\Omega$ en paralelo con la segunda etapa, $10 - j10\,\Omega$:

$$
\mathbf{Z} = (-j10) \parallel (10 - j10),
\qquad
\frac{\mathbf{V}_1}{\mathbf{V}_i} = \frac{\mathbf{Z}}{10 + \mathbf{Z}},
\qquad
\frac{\mathbf{V}_o}{\mathbf{V}_1} = \frac{-j10}{10 - j10}
$$

*Solución.*

$$
\mathbf{Z} = \frac{-j10\,(10 - j10)}{10 - j20} = \frac{(-100 - j100)(10 + j20)}{500} = 2 - j6\,\Omega
$$

$$
\frac{\mathbf{V}_1}{\mathbf{V}_i} = \frac{2 - j6}{12 - j6} = \frac{6.325\angle{-71.57^\circ}}{13.416\angle{-26.57^\circ}} = 0.4714\angle{-45^\circ},
\qquad
\frac{\mathbf{V}_o}{\mathbf{V}_1} = \frac{10\angle{-90^\circ}}{14.142\angle{-45^\circ}} = 0.7071\angle{-45^\circ}
$$

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = 0.4714 \cdot 0.7071\,\angle(-45^\circ - 45^\circ) = \frac{1}{3}\angle{-90^\circ}
$$

La salida atrasa exactamente 90°, con un tercio de la amplitud: con 10 V eficaces en la entrada, la salida es de $10/3 = 3.33$ V eficaces.

*Verificación.*
Por análisis nodal con $\mathbf{V}_i = 1$ V: la LCK en la salida, $(\mathbf{V}_o - \mathbf{V}_1)/10 + j0.1\,\mathbf{V}_o = 0$, da $\mathbf{V}_1 = (1 + j)\,\mathbf{V}_o$; la del nodo intermedio, $(\mathbf{V}_1 - 1)/10 + j0.1\,\mathbf{V}_1 + (\mathbf{V}_1 - \mathbf{V}_o)/10 = 0$, queda $(0.2 + j0.1)\,\mathbf{V}_1 - 0.1\,\mathbf{V}_o = 0.1$.
Al sustituir, $\bigl[(1 + j)(0.2 + j0.1) - 0.1\bigr]\mathbf{V}_o = j0.3\,\mathbf{V}_o = 0.1$, y $\mathbf{V}_o = -j/3$, el mismo resultado.
El análisis `.ac` de la caja de código, con $\omega = 1\,\text{rad/s}$ ($-j10\,\Omega \to 0.1$ F) y 10 V en la entrada, da $\mathbf{V}_o = -j3.3333$ V.
Como en el ejemplo 9.13, el diseño vale para una sola frecuencia: la que hace $1/(\omega C) = 10\,\Omega$.

??? example "Código del problema de práctica 9.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_9_13.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_13.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_13.m"
        ```

### Ejemplo 9.14 del libro: un desfasador *RL* de dos etapas

El circuito del ejemplo 9.14 del libro (p. 398), el de la figura 9.35a), tiene dos etapas *RL* en cascada: 150 Ω en serie y 10 mH en derivación, luego 100 Ω en serie y 5 mH en derivación, con la salida sobre el último inductor; se pide el desfase a 2 kHz.

![Figura 9.35: a) entrada a la izquierda, resistor de 150 Ω en serie, inductor de 10 mH a tierra, resistor de 100 Ω en serie e inductor de 5 mH a tierra, sobre el que se toma la salida; b) el mismo circuito en el dominio fasorial, con j125.7 Ω y j62.83 Ω en lugar de los inductores, el nodo intermedio V1, la entrada Vi, la salida Vo, y una flecha que indica la impedancia Z vista desde el nodo V1 hacia la derecha.](img/cap09/fig-9-35.png)

*Planteo.*
A 2 kHz, $\omega = 4000\pi$ rad/s, y las reactancias son $X_1 = 4000\pi \cdot 0.01 = 40\pi = 125.7\,\Omega$ y $X_2 = 20\pi = 62.83\,\Omega$ (figura 9.35b).
Cada etapa es un divisor con un resistor en serie y un inductor en derivación; aislada, daría $j\omega L/(R + j\omega L)$, con un adelanto de $90^\circ - \tan^{-1}(\omega L/R)$, y las dos juntas pueden superar los 90°.

*Ecuaciones.*
La segunda etapa carga a la primera, de modo que el primer divisor se plantea con la impedancia $\mathbf{Z}$ que se ve desde el nodo $\mathbf{V}_1$ hacia la derecha, y el segundo, con la segunda etapa sola:

$$
\mathbf{Z} = j125.7 \parallel (100 + j62.83),
\qquad
\frac{\mathbf{V}_1}{\mathbf{V}_i} = \frac{\mathbf{Z}}{\mathbf{Z} + 150},
\qquad
\frac{\mathbf{V}_o}{\mathbf{V}_1} = \frac{j62.83}{100 + j62.83}
$$

*Solución.*
Desde el nodo $\mathbf{V}_1$ hacia la derecha se ven $j125.7\,\Omega$ en paralelo con la segunda etapa completa:

$$
\mathbf{Z} = \frac{j125.7\,(100 + j62.83)}{100 + j188.5} = 34.68 + j60.29\,\Omega = 69.55\angle 60.09^\circ\,\Omega
$$

Dos divisores de tensión en cadena:

$$
\frac{\mathbf{V}_1}{\mathbf{V}_i} = \frac{\mathbf{Z}}{\mathbf{Z} + 150} = \frac{69.55\angle 60.09^\circ}{184.68 + j60.29} = 0.3580\angle 42.01^\circ
$$

$$
\frac{\mathbf{V}_o}{\mathbf{V}_1} = \frac{j62.83}{100 + j62.83} = 0.5320\angle 57.86^\circ
$$

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = 0.3580 \cdot 0.5320\,\angle(42.01^\circ + 57.86^\circ) = 0.1905\angle 99.87^\circ
$$

La salida adelanta aproximadamente 100° a la entrada, con un 19 % de su amplitud.

*Verificación.*
Resolviendo las dos ecuaciones de nodo ($\mathbf{V}_1$ y $\mathbf{V}_o$, con $\mathbf{V}_i = 1$) se obtienen los mismos dos fasores, y un análisis `.ac` en ngspice a 2 kHz con los valores originales (150 Ω, 10 mH, 100 Ω, 5 mH) da $\mathbf{V}_o = -0.0326 + j0.1877$ V, es decir $0.1905\angle 99.87^\circ$ V.

*Interpretación.*
El mismo circuito da 122.5° a 1 kHz (con sólo el 8 % de la amplitud) y 78.5° a 4 kHz (con el 38 %): un desfasador pasivo está diseñado para una frecuencia.
Si además se conecta una carga de 100 Ω en la salida, el desfase a 2 kHz cae a 75.9° y la amplitud al 15 %; el libro advierte que una carga altera el resultado, y este número muestra cuánto.

??? example "Código del ejemplo 9.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/ejemplo_9_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_9_14.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_14.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_14.m"
        ```

#### Problema de práctica 9.14: un desfasador *RL* con salida atrasada

En el circuito *RL* de la figura 9.36 se aplica 1 V; se piden la magnitud de la salida y el desfase a 5 kHz, y si es de adelanto o de atraso (p. 398).
Respuesta del libro: 0.172, 120.4°, de atraso.

![Figura 9.36: entre los terminales de entrada, con V_i y el + arriba, un inductor de 1 mH en serie hasta un nodo intermedio, un resistor de 10 Ω de ese nodo a la línea inferior, otro inductor de 2 mH en serie y un resistor de 50 Ω en derivación, sobre el que se toma la salida V_o, con el + arriba.](img/cap09/fig-9-36.png)

*Planteo.*
Las etapas son las del ejemplo 9.14 con el resistor y el inductor intercambiados: el inductor en serie y el resistor en derivación, con la salida sobre el resistor.
Cada etapa aislada atrasa la salida, de modo que el conjunto es de atraso.
Se llama $\mathbf{V}_1$ al nodo intermedio y se toma $\mathbf{V}_i = 1\angle 0^\circ$ V.

*Ecuaciones.*
A 5 kHz, $\omega = 2\pi \cdot 5000 = 31\,416\,\text{rad/s}$, y los inductores valen $j31.416\,\Omega$ y $j62.832\,\Omega$.
Desde $\mathbf{V}_1$ hacia la derecha se ve el resistor de 10 Ω en paralelo con la segunda etapa:

$$
\mathbf{Z} = 10 \parallel (50 + j62.832),
\qquad
\frac{\mathbf{V}_1}{\mathbf{V}_i} = \frac{\mathbf{Z}}{j31.416 + \mathbf{Z}},
\qquad
\frac{\mathbf{V}_o}{\mathbf{V}_1} = \frac{50}{50 + j62.832}
$$

*Solución.*

$$
\mathbf{Z} = \frac{10\,(50 + j62.832)}{60 + j62.832} = 9.2051 + j0.8324\,\Omega = 9.2426\angle 5.167^\circ\,\Omega
$$

$$
\frac{\mathbf{V}_1}{\mathbf{V}_i} = \frac{9.2426\angle 5.167^\circ}{9.2051 + j32.248} = \frac{9.2426\angle 5.167^\circ}{33.536\angle 74.069^\circ} = 0.2756\angle{-68.902^\circ}
$$

$$
\frac{\mathbf{V}_o}{\mathbf{V}_1} = \frac{50}{80.299\angle 51.488^\circ} = 0.6227\angle{-51.488^\circ}
$$

$$
\mathbf{V}_o = 0.2756 \cdot 0.6227\,\angle(-68.902^\circ - 51.488^\circ) = 0.1716\angle{-120.39^\circ}\,\text{V}
$$

La salida tiene 0.172 V de amplitud y **atrasa 120.4°** a la entrada.

*Verificación.*
Las dos ecuaciones de nodo, $(\mathbf{V}_1 - 1)/j31.416 + \mathbf{V}_1/10 + (\mathbf{V}_1 - \mathbf{V}_o)/j62.832 = 0$ y $(\mathbf{V}_o - \mathbf{V}_1)/j62.832 + \mathbf{V}_o/50 = 0$, resueltas juntas, dan $\mathbf{V}_1 = 0.0992 - j0.2571$ V y $\mathbf{V}_o = -0.0868 - j0.1480$ V, los mismos fasores.
El análisis `.ac` a 5 kHz de la caja de código da $\mathbf{V}_o = -0.08681 - j0.14803$ V y un atraso de 120.39°.

??? example "Código del problema de práctica 9.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_14.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_9_14.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_14.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_14.m"
        ```

### Ejemplo propio 9.7: el transformador desfasador como rotación de fasores

Datos supuestos: las longitudes de las líneas, el consumo de B y el límite de 550 A se eligieron para el ejemplo, y el desfasador se idealiza (sin reactancia propia).
En una red de transmisión el desfasador no es un circuito *RC*: es un **transformador desfasador** (en inglés, *phase-shifting transformer*), que inserta en serie con una línea una tensión tal que la tensión de salida es la de entrada girada un ángulo $\alpha$ ajustable, sin cambiar su módulo.
Idealizado, es la multiplicación por $e^{j\alpha}$: $\mathbf{V}_{\text{sal}} = \mathbf{V}_{\text{ent}}\,e^{j\alpha}$.

La barra A ($\mathbf{V}_A = 107.78\angle 0^\circ$ kV, fuente ideal) alimenta la barra B por dos líneas en paralelo con el conductor del ejemplo propio 9.3: la línea 1, de 80 km, con $\mathbf{Z}_1 = 9.6 + j32\,\Omega$, y la línea 2, de 120 km, con $\mathbf{Z}_2 = 14.4 + j48\,\Omega$.
En B se consume una corriente de $\mathbf{I}_L = 1000\angle{-10^\circ}$ A (de pico).
El límite térmico de la línea 1 es de 550 A de pico.
Al comienzo de la línea 2 hay un transformador desfasador ideal.

- a) Calcular el reparto de corriente entre las líneas y la tensión de B sin desfase ($\alpha = 0$).
- b) Obtener las corrientes de las líneas en función de $\alpha$.
- c) Calcular las corrientes y la tensión de B con $\alpha = 4^\circ$ y decir si la línea 1 queda dentro de su límite.
- d) Determinar con qué ángulo las dos líneas llevan corrientes de igual módulo.

![Esquema del ejemplo propio 9.7: la fuente V_A = 107.78∠0° kV, con el + arriba, entre tierra y el nodo A. De A a B van dos líneas en paralelo: la línea 1, de 80 km y límite de 550 A, un resistor de 9.6 Ω en serie con un inductor de j32 Ω, recorrida por I_1 de A hacia B; y la línea 2, de 120 km, que empieza en el desfasador ideal, dibujado como una fuente controlada (rombo) de (e^{jα} − 1) V_A con el + del lado de la línea, y sigue con un resistor de 14.4 Ω en serie con un inductor de j48 Ω, recorrida por I_2 de A hacia B. En B, una fuente de corriente I_L = 1000∠−10° A saca el consumo hacia tierra.](img/cap09/esquema-desfasador.png)

El esquema dibuja el desfasador ideal como lo que hace en el circuito: una fuente de tensión en serie, controlada por $\mathbf{V}_A$, que suma $(e^{j\alpha} - 1)\,\mathbf{V}_A$ a la tensión de A, de modo que la línea 2 comienza en $\mathbf{V}_A e^{j\alpha}$.

*Planteo.*
Sin desfase, las dos líneas están en paralelo entre A y B y se reparten el consumo con el divisor de corriente.
Con desfase, la línea 2 parte de otra tensión, y las corrientes se obtienen de la LCK en B y de la igualdad de la tensión de B calculada por cada camino.

*a) Sin desfase.*
Las dos líneas están en paralelo entre A y B, y el divisor de corriente (9.66) da

$$
\mathbf{I}_1 = \frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}\,\mathbf{I}_L = 0.6\,\mathbf{I}_L = 600\angle{-10^\circ}\,\text{A},
\qquad
\mathbf{I}_2 = 0.4\,\mathbf{I}_L = 400\angle{-10^\circ}\,\text{A}
$$

El factor es real porque las dos líneas tienen el mismo ángulo de impedancia ($\mathbf{Z}_2 = 1.5\,\mathbf{Z}_1$).
La línea más corta recibe el 60 % y está sobrecargada: 600 A frente a 550 A.
La tensión de B es $\mathbf{V}_B = \mathbf{V}_A - \mathbf{Z}_1\mathbf{I}_1 = 100.38\angle{-10.28^\circ}$ kV.

*b) Con desfase.*
La línea 2 comienza ahora en $\mathbf{V}_A e^{j\alpha}$.
Las dos líneas terminan en la misma barra, y la LCK en B exige que sus corrientes sumen $\mathbf{I}_L$:

$$
\mathbf{V}_A - \mathbf{Z}_1\mathbf{I}_1 = \mathbf{V}_A e^{j\alpha} - \mathbf{Z}_2\mathbf{I}_2,
\qquad
\mathbf{I}_1 + \mathbf{I}_2 = \mathbf{I}_L
$$

Despejando,

$$
\mathbf{I}_1 = \frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}\,\mathbf{I}_L - \mathbf{I}_{\text{circ}},
\qquad
\mathbf{I}_2 = \frac{\mathbf{Z}_1}{\mathbf{Z}_1 + \mathbf{Z}_2}\,\mathbf{I}_L + \mathbf{I}_{\text{circ}},
\qquad
\mathbf{I}_{\text{circ}} = \frac{\mathbf{V}_A\,(e^{j\alpha} - 1)}{\mathbf{Z}_1 + \mathbf{Z}_2}
$$

Es una superposición: al reparto natural del divisor se suma una **corriente de circulación**, impulsada por la tensión $\mathbf{V}_A(e^{j\alpha} - 1)$ que el desfasador inserta en el lazo formado por las dos líneas, que sale por la línea 2 y vuelve por la línea 1.
Para ángulos pequeños, $|e^{j\alpha} - 1| = 2\operatorname{sen}(\alpha/2) \approx \alpha$ (en radianes), y esa tensión está casi a 90° de $\mathbf{V}_A$: el desfasador inserta una tensión en cuadratura.

*c) Con $\alpha = 4^\circ$.*
$|\mathbf{V}_A(e^{j4^\circ} - 1)| = 107.78 \cdot 2\operatorname{sen}2^\circ = 7.523\,\text{kV}$ con ángulo $90^\circ + 2^\circ = 92^\circ$, y $\mathbf{Z}_1 + \mathbf{Z}_2 = 24 + j80 = 83.52\angle 73.30^\circ\,\Omega$:

$$
\mathbf{I}_{\text{circ}} = \frac{7523\angle 92^\circ}{83.52\angle 73.30^\circ} = 90.07\angle 18.70^\circ\,\text{A}
$$

$$
\mathbf{I}_1 = 600\angle{-10^\circ} - 90.07\angle 18.70^\circ = 522.8\angle{-14.75^\circ}\,\text{A},
\qquad
\mathbf{I}_2 = 400\angle{-10^\circ} + 90.07\angle 18.70^\circ = 481.0\angle{-4.84^\circ}\,\text{A}
$$

La línea 1 baja a 522.8 A y queda dentro del límite; la línea 2 sube a 481.0 A.
La barra B queda en $\mathbf{V}_B = \mathbf{V}_A - \mathbf{Z}_1\mathbf{I}_1 = 99.79\angle{-8.59^\circ}$ kV.
Los módulos suman 1003.7 A, algo más que los 1000 A del consumo, porque las dos corrientes ya no están en fase: la corriente de circulación aumenta levemente las pérdidas totales.
Con $\alpha = 2^\circ$ la línea 1 lleva 560.5 A (todavía sobrecargada), y con $\alpha = -2^\circ$, 640.9 A: el signo del ángulo determina hacia qué línea se desvía la corriente.
El ángulo mínimo que deja la línea 1 en su límite se obtiene de $|\mathbf{I}_1(\alpha)| = 550\,\text{A}$, resuelta por bisección en Python: $\alpha = 2.55^\circ$.

*d) Reparto igual.*
Resolviendo $|\mathbf{I}_1(\alpha)| = |\mathbf{I}_2(\alpha)|$ de la misma manera, $\alpha = 5.09^\circ$, con 503.1 A en cada línea.

![Gráfica propia: corriente de pico de cada línea en función de α entre −4° y 10°. La de la línea 1 baja de 600 A en α = 0 a 522.8 A en α = 4°, y cruza el límite de 550 A, marcado con una recta a trazos, en α = 2.55°; la de la línea 2 sube de 400 A a 481.0 A; las dos se cruzan en α = 5.09°, con 503.1 A.](img/cap09/grafica-desfasador.png)

*Verificación.*
Como $\mathbf{V}_A$ es una fuente ideal, el desfasador ideal equivale a alimentar la línea 2 con otra fuente ideal de $107.78\angle\alpha$ kV.
Un análisis `.ac` a 50 Hz en ngspice (netlist de la caja de código) con las dos fuentes, las dos líneas como resistor en serie con inductor y una fuente de corriente de $1000\angle{-10^\circ}$ A en B da, con $\alpha = 4^\circ$, $\mathbf{I}_1 = 505.57 - j133.07$ A, $\mathbf{I}_2 = 479.24 - j40.58$ A y $\mathbf{V}_B = 98.666 - j14.901$ kV, los valores de c) en forma rectangular; con $\alpha = 0$, 600 A y 400 A a $-10^\circ$.

*Interpretación.*
El desfasador de la red hace lo mismo que el circuito *RC* de esta sección (correr una fase) pero sin atenuar: su ganancia es $1\angle\alpha$.
En una red mallada, la corriente se reparte entre caminos paralelos según sus impedancias, sin intervención externa; el transformador desfasador es uno de los pocos medios para cambiar ese reparto sin cambiar la topología.
Abrir la línea 1, en cambio, enviaría los 1000 A por la línea 2: ése es el otro recurso, el que estudia la optimización de topología, y ambas se analizan con las mismas herramientas de este capítulo.
Un transformador desfasador real tiene además su propia reactancia de dispersión en serie, que habría que sumar a $\mathbf{Z}_2$.

??? example "Código del ejemplo propio 9.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/propio_9_7.cir"
        ```

    === "Python"

        ```python title="propio_9_7.py"
        --8<-- "src/course/apuntes/cap09/propio_9_7.py"
        ```

    === "Octave"

        ```matlab title="propio_9_7.m"
        --8<-- "src/course/apuntes/cap09/propio_9_7.m"
        ```

### 9.8.2 Puentes de ca

Un **puente de ca** mide una inductancia o una capacitancia desconocida comparándola con una conocida, con el mismo principio que el puente de Wheatstone de la sección 4.10, pero con una fuente y un detector de ca.

![Figura 9.37: fuente Vs a la izquierda; dos ramas en paralelo con ella, la izquierda formada por Z1 arriba y Z2 abajo, con tensión V1 sobre Z2, y la derecha por Z3 arriba y Zx abajo, con tensión V2 sobre Zx; un medidor de ca une los puntos medios de las dos ramas.](img/cap09/fig-9-37.png)

El puente está **equilibrado** cuando por el medidor no circula corriente, es decir cuando $\mathbf{V}_1 = \mathbf{V}_2$.
Con dos divisores de tensión,

$$
\mathbf{V}_1 = \frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}\,\mathbf{V}_s = \mathbf{V}_2 = \frac{\mathbf{Z}_x}{\mathbf{Z}_3 + \mathbf{Z}_x}\,\mathbf{V}_s
\tag{9.71}
$$

$$
\frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2} = \frac{\mathbf{Z}_x}{\mathbf{Z}_3 + \mathbf{Z}_x}
\quad\Rightarrow\quad
\mathbf{Z}_2\mathbf{Z}_3 = \mathbf{Z}_1\mathbf{Z}_x
\tag{9.72}
$$

$$
\mathbf{Z}_x = \frac{\mathbf{Z}_3}{\mathbf{Z}_1}\,\mathbf{Z}_2
\tag{9.73}
$$

El paso de (9.71) a (9.72) es un producto cruzado: $\mathbf{Z}_2(\mathbf{Z}_3 + \mathbf{Z}_x) = \mathbf{Z}_x(\mathbf{Z}_1 + \mathbf{Z}_2)$, y el término $\mathbf{Z}_2\mathbf{Z}_x$ se cancela en los dos miembros.
La fuente $\mathbf{V}_s$ también se cancela: el equilibrio no depende de su amplitud ni de su fase.
Es la condición del puente de resistencias con impedancias en lugar de resistencias, con una diferencia importante: (9.73) es una igualdad entre complejos, es decir, **dos** condiciones reales (partes real e imaginaria, o módulo y ángulo).
En general hacen falta dos ajustes para equilibrar un puente de ca, y el equilibrio puede depender de la frecuencia.

En los puentes de la figura 9.38 del libro, dos resistores $R_1$ y $R_2$ se ajustan hasta anular la lectura, y la incógnita se compara con un inductor patrón $L_s$ o un capacitor patrón $C_s$:

$$
L_x = \frac{R_2}{R_1}\,L_s
\tag{9.74}
$$

$$
C_x = \frac{R_1}{R_2}\,C_s
\tag{9.75}
$$

Las dos fórmulas resultan de (9.73) al identificar las ramas de la figura 9.38 con las de la figura 9.37: una rama tiene los dos resistores, $\mathbf{Z}_1 = R_1$ y $\mathbf{Z}_2 = R_2$, y la otra, el patrón ($\mathbf{Z}_3$) seguido de la incógnita ($\mathbf{Z}_x$).
En el puente de inductancias, $\mathbf{Z}_3 = j\omega L_s$ y $\mathbf{Z}_x = j\omega L_x$:

$$
j\omega L_x = \frac{j\omega L_s}{R_1}\,R_2
\quad\Rightarrow\quad
L_x = \frac{R_2}{R_1}\,L_s
$$

En el de capacitancias, $\mathbf{Z}_3 = 1/(j\omega C_s)$ y $\mathbf{Z}_x = 1/(j\omega C_x)$:

$$
\frac{1}{j\omega C_x} = \frac{R_2}{R_1}\cdot\frac{1}{j\omega C_s}
\quad\Rightarrow\quad
C_x = \frac{R_1}{R_2}\,C_s
$$

El cociente de resistores aparece invertido en el segundo caso porque la impedancia de un capacitor es inversamente proporcional a su capacitancia.
Por ejemplo, con $R_1 = 1\,\text{k}\Omega$ y $R_2 = 2.5\,\text{k}\Omega$ en el equilibrio (datos supuestos), un patrón de 10 mH indica $L_x = 25\,\text{mH}$, y uno de 100 nF, $C_x = 40\,\text{nF}$.
Como los dos elementos comparados son del mismo tipo, los factores $j\omega$ se cancelan y el equilibrio no depende de la frecuencia.
Los puentes reales tienen que equilibrar también la resistencia de la bobina o las pérdidas del capacitor; para eso se usan el puente de Maxwell (problema 9.84) y otros, y el de Wien (problema 9.85) aprovecha un equilibrio que depende de la frecuencia para medirla.

### Ejemplo 9.15 del libro: un puente equilibrado a 2 kHz

El puente de la figura 9.37 se equilibra a 2 kHz con $\mathbf{Z}_1 = 1\,\text{k}\Omega$, $\mathbf{Z}_2 = 4.2\,\text{k}\Omega$ y $\mathbf{Z}_3$ formada por 1.5 MΩ en paralelo con 12 pF; se piden los componentes de $\mathbf{Z}_x$ si se la construye a) en serie y b) en paralelo (pp. 400–401).

![Figura 9.37 con los datos del ejemplo 9.15: fuente Vs a 2 kHz; en la rama izquierda, Z1 = 1 kΩ arriba y Z2 = 4.2 kΩ abajo, con V1 sobre Z2; en la rama derecha, Z3 = 1.5 MΩ en paralelo con 12 pF arriba y la incógnita Zx abajo, con V2 sobre Zx; el medidor de ca une los dos puntos medios.](img/cap09/fig-9-37.png)

*Planteo.*
El equilibrio (9.73) da el valor complejo de $\mathbf{Z}_x$ a la frecuencia de la medición.
Como $\mathbf{Z}_1$ y $\mathbf{Z}_2$ son resistores, $\mathbf{Z}_x$ es $\mathbf{Z}_3$ multiplicada por el número real $4200/1000 = 4.2$: tiene el mismo ángulo que $\mathbf{Z}_3$ y es, como ella, capacitiva.
Un mismo número complejo se puede construir de dos maneras: un resistor y un capacitor en serie, que se leen de la impedancia, o en paralelo, que se leen de la admitancia.

*Ecuaciones.*
Para el paralelo de $R_3$ y $C_3$, con (9.65),

$$
\mathbf{Z}_3 = \frac{R_3\cdot\dfrac{1}{j\omega C_3}}{R_3 + \dfrac{1}{j\omega C_3}} = \frac{R_3}{1 + j\omega R_3 C_3},
\qquad
\mathbf{Z}_x = \frac{\mathbf{Z}_2}{\mathbf{Z}_1}\,\mathbf{Z}_3 = 4.2\,\mathbf{Z}_3
$$

En serie, $\mathbf{Z}_x = R_s + 1/(j\omega C_s) = R_s - j/(\omega C_s)$, de donde $R_s = \operatorname{Re}\mathbf{Z}_x$ y $C_s = -1/(\omega\operatorname{Im}\mathbf{Z}_x)$.
En paralelo, $\mathbf{Y}_x = 1/R_p + j\omega C_p$, y con (9.50), $R_p = |\mathbf{Z}_x|^2/\operatorname{Re}\mathbf{Z}_x$ y $C_p = -\operatorname{Im}\mathbf{Z}_x/(\omega|\mathbf{Z}_x|^2)$.

*Solución.*
A 2 kHz, $\omega = 2\pi \cdot 2000 = 12\,566\,\text{rad/s}$ y $\omega R_3 C_3 = 12\,566 \cdot 1.5 \times 10^6 \cdot 12 \times 10^{-12} = 0.2262$.
Con las impedancias en MΩ,

$$
\mathbf{Z}_3 = \frac{1.5}{1 + j0.2262} = \frac{1.5\,(1 - j0.2262)}{1 + 0.2262^2} = \frac{1.5 - j0.3393}{1.05116} = 1.427 - j0.3228\,\text{M}\Omega
$$

$$
\mathbf{Z}_x = 4.2\,(1.427 - j0.3228) = 5.993 - j1.356\,\text{M}\Omega
$$

a) Como serie, $R_s = 5.993\,\text{M}\Omega$ y

$$
C_s = \frac{1}{12\,566 \cdot 1.356 \times 10^6} = 58.69\,\text{pF}
$$

b) Como paralelo, con una cifra más en los datos intermedios, $\mathbf{Z}_x = 5.9934 - j1.3557\,\text{M}\Omega$ y $|\mathbf{Z}_x|^2 = 5.9934^2 + 1.3557^2 = 37.759\,\text{M}\Omega^2$:

$$
R_p = \frac{37.759}{5.9934} = 6.30\,\text{M}\Omega,
\qquad
C_p = \frac{1.3557 \times 10^6}{12\,566 \cdot 37.759 \times 10^{12}} = 2.857\,\text{pF}
$$

*Verificación.*
El paralelo se obtiene también sin cálculos: si $\mathbf{Z}_x = 4.2\,\mathbf{Z}_3$ y $\mathbf{Z}_3$ es un *RC* paralelo, $\mathbf{Z}_x$ es el *RC* paralelo de $4.2 \cdot 1.5 = 6.3\,\text{M}\Omega$ y $12/4.2 = 2.857\,\text{pF}$.
La razón es que la admitancia se divide por 4.2 término a término: $\mathbf{Y}_x = \mathbf{Y}_3/4.2 = 1/(4.2R_3) + j\omega(C_3/4.2)$.
En ngspice (netlist de la caja de código), con 10 V a 2 kHz (la amplitud que usa el listado de PSpice del libro) y el puente dispuesto como en la figura 9.37, los dos puntos medios quedan a $10 \cdot 4.2/5.2 = 8.0769$ V con ángulo nulo, tanto con la incógnita en serie como en paralelo: el puente está equilibrado.
El listado de PSpice del libro (p. 401) muestra en cambio 9.993 V con $-0.0086^\circ$ en los dos puntos.
No es una errata: el libro simuló otra disposición de las mismas cuatro impedancias, con $\mathbf{Z}_1$ sobre $\mathbf{Z}_3$ en una rama y $\mathbf{Z}_2$ sobre $\mathbf{Z}_x$ en la otra, que también queda equilibrada porque su condición es la misma, $\mathbf{Z}_2\mathbf{Z}_3 = \mathbf{Z}_1\mathbf{Z}_x$.
En ella, $10\,\mathbf{Z}_3/(\mathbf{Z}_1 + \mathbf{Z}_3) = 9.993\angle{-0.0086^\circ}$ V, y ngspice da los mismos números que el listado (9.9933 V y $-8.634 \times 10^{-3}$ grados).

*Interpretación.*
Las dos construcciones son equivalentes sólo a 2 kHz.
La forma en paralelo no depende de la frecuencia, porque es $\mathbf{Z}_3$ con otra escala; la forma en serie sí: a otra frecuencia harían falta otros $R_s$ y $C_s$ para equilibrar el puente.
La disposición que simuló el libro es también aquella a la que se refiere su comentario sobre el tamaño de las impedancias: las de arriba son de kΩ y las de abajo de MΩ, una diferencia demasiado grande para un puente real, cuyas impedancias deben ser del mismo orden.

??? example "Código del ejemplo 9.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/ejemplo_9_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_9_15.py"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_9_15.m"
        --8<-- "src/course/apuntes/cap09/ejemplo_9_15.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 9.15, p. 401, dice $C_x = -(-1.356)/\bigl(2\pi(2000)(5.917^2 + 1.356^2)\bigr) = 2.852\,\mu\text{F}$; debe decir $5.993^2$ en el denominador y $C_x = 2.857\,\text{pF}$ ($12\,\text{pF}/4.2$), porque la parte real de $\mathbf{Z}_x$ es 5.993 MΩ y, con las impedancias en MΩ, el cociente ($2.86 \times 10^{-6}$) lleva un factor $10^{-6}$ más; el valor impreso no resulta de ninguno de los dos números, porque con 5.917 el cociente da $2.93 \times 10^{-6}$, no 2.852.

#### Problema de práctica 9.15: un puente equilibrado a 6 MHz

El puente de la figura 9.37 se equilibra con $\mathbf{Z}_1$ = 4.8 kΩ, $\mathbf{Z}_2$ = 10 Ω en serie con 0.25 µH, $\mathbf{Z}_3$ = 12 kΩ y $f = 6\,\text{MHz}$; se piden los componentes en serie de $\mathbf{Z}_x$ (p. 402).
Respuesta del libro: un resistor de 25 Ω en serie con un inductor de 0.625 µH.

![Figura 9.37 con los datos del problema de práctica 9.15: fuente Vs a 6 MHz; en la rama izquierda, Z1 = 4.8 kΩ arriba y Z2 = 10 Ω en serie con 0.25 µH abajo, con V1 sobre Z2; en la rama derecha, Z3 = 12 kΩ arriba y la incógnita Zx abajo, con V2 sobre Zx; el medidor de ca une los dos puntos medios.](img/cap09/fig-9-37.png)

*Planteo.*
El equilibrio (9.73) da $\mathbf{Z}_x = (\mathbf{Z}_3/\mathbf{Z}_1)\,\mathbf{Z}_2$.
Como $\mathbf{Z}_1$ y $\mathbf{Z}_3$ son resistores, el factor $12/4.8 = 2.5$ es real, y $\mathbf{Z}_x$ tiene el mismo ángulo que $\mathbf{Z}_2$: es inductiva y se construye con un resistor y un inductor en serie.

*Ecuaciones.*

$$
\mathbf{Z}_2 = 10 + j\omega L_2,
\qquad
\mathbf{Z}_x = R_x + j\omega L_x = 2.5\,\mathbf{Z}_2
$$

*Solución.*
A 6 MHz, $\omega = 2\pi \cdot 6 \times 10^6 = 3.7699 \times 10^7\,\text{rad/s}$ y $\omega L_2 = 3.7699 \times 10^7 \cdot 0.25 \times 10^{-6} = 9.4248\,\Omega$, de modo que $\mathbf{Z}_2 = 10 + j9.4248\,\Omega$ y

$$
\mathbf{Z}_x = 2.5\,(10 + j9.4248) = 25 + j23.562\,\Omega
\quad\Rightarrow\quad
R_x = 25\,\Omega,
\qquad
L_x = \frac{23.562}{3.7699 \times 10^7} = 0.625\,\mu\text{H}
$$

*Verificación.*
Al igualar partes reales e imaginarias de $\mathbf{Z}_x = 2.5\,\mathbf{Z}_2$, $R_x = 2.5 \cdot 10\,\Omega$ y $\omega L_x = 2.5\,\omega L_2$: la frecuencia se cancela, $L_x = 2.5 \cdot 0.25 = 0.625\,\mu\text{H}$, y el puente queda equilibrado a cualquier frecuencia.
La netlist de la caja de código arma el puente a 6 MHz con 10 V en la fuente (dato supuesto, porque el equilibrio no depende de ella) y la incógnita de 25 Ω y 0.625 µH: los dos puntos medios quedan al mismo fasor, $\mathbf{V}_1 = \mathbf{V}_2 = 0.020828 + j0.019553$ V, y por el medidor no circula corriente.

??? example "Código del problema de práctica 9.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_15.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_9_15.py"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_9_15.m"
        --8<-- "src/course/apuntes/cap09/problema_de_practica_9_15.m"
        ```

*Libro: sección 9.8, ecuaciones (9.70)–(9.75), figuras 9.31–9.38, ejemplos 9.13–9.15, pp. 396–402.*

## 9.9 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Senoide | $v(t) = V_m\cos(\omega t + \phi)$, $\omega = 2\pi f = 2\pi/T$ | (9.2), (9.6) |
| Seno a coseno | $\operatorname{sen}x = \cos(x - 90^\circ)$, $-\cos x = \cos(x \pm 180^\circ)$ | (9.10) |
| Suma de seno y coseno | $A\cos\omega t + B\operatorname{sen}\omega t = \sqrt{A^2 + B^2}\cos(\omega t - \tan^{-1}B/A)$ | (9.11), (9.12) |
| Fasor | $v(t) = \operatorname{Re}(\mathbf{V}e^{j\omega t})$, $\mathbf{V} = V_m\angle\phi$ | (9.23)–(9.25) |
| Derivada e integral | $dv/dt \leftrightarrow j\omega\mathbf{V}$, $\int v\,dt \leftrightarrow \mathbf{V}/j\omega$ | (9.27), (9.28) |
| Elementos | $\mathbf{V} = R\mathbf{I}$, $\mathbf{V} = j\omega L\mathbf{I}$, $\mathbf{V} = \mathbf{I}/j\omega C$ | (9.31), (9.35), (9.37) |
| Impedancia | $\mathbf{Z} = \mathbf{V}/\mathbf{I} = R + jX$ | (9.40), (9.41) |
| Admitancia | $\mathbf{Y} = 1/\mathbf{Z} = G + jB$, $G = R/(R^2 + X^2)$, $B = -X/(R^2 + X^2)$ | (9.46)–(9.50) |
| Kirchhoff | $\sum\mathbf{V}_k = 0$, $\sum\mathbf{I}_k = 0$ | (9.55), (9.57) |
| Serie y paralelo | $\mathbf{Z}_{\text{eq}} = \sum\mathbf{Z}_k$, $\mathbf{Y}_{\text{eq}} = \sum\mathbf{Y}_k$ | (9.59), (9.64) |
| Divisores | $\mathbf{V}_1 = \mathbf{Z}_1\mathbf{V}/(\mathbf{Z}_1 + \mathbf{Z}_2)$, $\mathbf{I}_1 = \mathbf{Z}_2\mathbf{I}/(\mathbf{Z}_1 + \mathbf{Z}_2)$ | (9.61), (9.66) |
| Estrella-delta equilibrada | $\mathbf{Z}_\Delta = 3\mathbf{Z}_Y$ | (9.69) |
| Desfasador *RC* | $\theta = \tan^{-1}\bigl(1/(\omega RC)\bigr)$ | (9.70), corregida |
| Puente equilibrado | $\mathbf{Z}_x = \mathbf{Z}_3\mathbf{Z}_2/\mathbf{Z}_1$ | (9.73) |

| Elemento | $\mathbf{Z}$ | $\mathbf{Y}$ | $\mathbf{I}$ respecto de $\mathbf{V}$ | En cd | A frecuencia muy alta |
|:--|:--|:--|:--|:--|:--|
| $R$ | $R$ | $1/R$ | en fase | resistor | resistor |
| $L$ | $j\omega L$ | $-j/(\omega L)$ | atrasada 90° | cortocircuito | circuito abierto |
| $C$ | $-j/(\omega C)$ | $j\omega C$ | adelantada 90° | circuito abierto | cortocircuito |

Ideas que conviene retener:

- En estado estable senoidal todas las tensiones y corrientes son senoides de la frecuencia de la fuente; el fasor guarda lo único que las distingue, la amplitud y la fase.
- Para pasar al fasor, primero coseno con amplitud positiva; para volver, coseno con el módulo y el ángulo del fasor.
- Con fasores, derivar es multiplicar por $j\omega$ e integrar es dividir por $j\omega$; las ecuaciones diferenciales del circuito se vuelven algebraicas y su solución es directamente el régimen permanente.
- Las leyes de Kirchhoff y la de Ohm valen para fasores, y con ellas todas las técnicas de cd; lo que no vale es sumar módulos.
- La impedancia no es un fasor; su parte real es la resistencia y la imaginaria la reactancia, positiva en las cargas inductivas y negativa en las capacitivas, y la susceptancia tiene el signo contrario.
- En una red de potencia, la diferencia de ángulo entre barras es lo que impulsa la corriente de una línea; las líneas son impedancias serie casi reactivas, los bancos de capacitores y los reactores son admitancias en derivación, y el transformador desfasador es una rotación del fasor que redistribuye corrientes entre caminos paralelos.

## Para practicar

Problemas del libro (pp. 403–412), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 9.2 Senoides | [9.1](../respuestas/cap09-senoides-y-fasores.md#p9-1), [9.3](../respuestas/cap09-senoides-y-fasores.md#p9-3), [9.5](../respuestas/cap09-senoides-y-fasores.md#p9-5) | 9.1 a 9.6 |
| 9.3 Fasores | [9.8](../respuestas/cap09-senoides-y-fasores.md#p9-8), [9.11](../respuestas/cap09-senoides-y-fasores.md#p9-11), [9.16](../respuestas/cap09-senoides-y-fasores.md#p9-16), [9.19](../respuestas/cap09-senoides-y-fasores.md#p9-19), [9.24](../respuestas/cap09-senoides-y-fasores.md#p9-24) | 9.7 a 9.27 |
| 9.4 Relaciones fasoriales de elementos de circuitos | [9.28](../respuestas/cap09-senoides-y-fasores.md#p9-28), [9.30](../respuestas/cap09-senoides-y-fasores.md#p9-30), [9.33](../respuestas/cap09-senoides-y-fasores.md#p9-33) | 9.28 a 9.34 |
| 9.5 Impedancia y admitancia (incluye 9.6) | [9.35](../respuestas/cap09-senoides-y-fasores.md#p9-35), [9.37](../respuestas/cap09-senoides-y-fasores.md#p9-37), [9.40](../respuestas/cap09-senoides-y-fasores.md#p9-40), [9.45](../respuestas/cap09-senoides-y-fasores.md#p9-45) | 9.35 a 9.55 |
| 9.7 Combinaciones de impedancias | [9.56](../respuestas/cap09-senoides-y-fasores.md#p9-56), [9.58](../respuestas/cap09-senoides-y-fasores.md#p9-58), [9.61](../respuestas/cap09-senoides-y-fasores.md#p9-61), [9.62](../respuestas/cap09-senoides-y-fasores.md#p9-62) | 9.56 a 9.73 |
| 9.8 Aplicaciones | [9.74](../respuestas/cap09-senoides-y-fasores.md#p9-74), [9.79](../respuestas/cap09-senoides-y-fasores.md#p9-79), [9.81](../respuestas/cap09-senoides-y-fasores.md#p9-81), [9.84](../respuestas/cap09-senoides-y-fasores.md#p9-84) | 9.74 a 9.85 |
| Problemas de mayor extensión | [9.89](../respuestas/cap09-senoides-y-fasores.md#p9-89), [9.92](../respuestas/cap09-senoides-y-fasores.md#p9-92), [9.93](../respuestas/cap09-senoides-y-fasores.md#p9-93) | 9.86 a 9.93 |

El libro no tiene un grupo de problemas propio para la sección 9.6; las leyes de Kirchhoff con fasores se practican en los de las secciones 9.5 y 9.7.
El único problema marcado con asterisco es el 9.55: hallar una impedancia desconocida a partir de una tensión de salida dada.
El 9.33 (un *RL* serie del que se conocen sólo las lecturas de los voltímetros) ejercita la advertencia de la sección 9.6 sobre los módulos; el 9.61 parece pedir la transformación estrella-delta, pero al seguir los nodos de la figura 9.68 las cuatro impedancias quedan en paralelo entre el marco exterior y el centro: conviene identificar los nodos antes de transformar; el 9.93 (fuente, línea y carga con sus impedancias) y el 9.92 (impedancia característica y constante de propagación de una línea de transmisión, que requieren raíces cuadradas de complejos) son los más cercanos a los ejemplos originales de estos apuntes.
En la figura 9.67 (problema 9.60) la impedancia de la rama del capacitor está impresa como «ñj50 Ω»; se lee $-j50\,\Omega$.
El mismo defecto de impresión aparece en la figura 9.57 (problema 9.50): la «ñ» debajo de $v_x$ es el signo $-$ de su polaridad.
Las preguntas de repaso de la p. 403 sirven como autoevaluación rápida.
