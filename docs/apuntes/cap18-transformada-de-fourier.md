# Capítulo 18: Transformada de Fourier

La serie de Fourier del [capítulo 17](cap17-las-series-de-fourier.md) descompone una señal **periódica** en armónicas: un espectro de líneas, separadas por la frecuencia fundamental.
Este capítulo extiende la idea a señales que **no se repiten**: un pulso, una exponencial que se apaga, una corriente de falla que dura cinco ciclos.
El recurso es considerar la señal aislada como si fuera un período de una onda periódica cuyo período crece sin límite: las líneas se juntan hasta formar un espectro continuo, y la serie se convierte en una integral, la **transformada de Fourier**.
El libro la define, presenta sus propiedades, la usa para resolver circuitos, enuncia el **teorema de Parseval** (la energía de una señal calculada en el tiempo o en la frecuencia), la compara con la transformada de Laplace del [capítulo 15](cap15-introduccion-a-la-transformada-de-laplace.md) y termina con dos aplicaciones: la **modulación de amplitud** y el **muestreo**.

Para el curso de optimización de topología de redes, este capítulo conduce a la **medición digital**.
Los relés de protección, las unidades de medición fasorial (PMU) y los analizadores de calidad de energía no procesan tensiones y corrientes continuas en el tiempo: procesan muestras, y con ellas calculan fasores.
Tres preguntas de ese ámbito tienen respuesta aquí:

- qué componentes de una señal se confunden con la fundamental cuando se la muestrea (el **aliasing**, que el filtro antialiasing de la PMU del [capítulo 14](cap14-respuestas-en-frecuencia.md) debía evitar);
- cómo se reparte en frecuencia la energía de un transitorio, como la corriente de una falla con su componente de cd decreciente;
- por qué la transformada discreta de Fourier (DFT) de una ventana de un ciclo entrega un fasor, y por qué falla mientras dura esa componente de cd.

Los ejemplos originales retoman la falla de los capítulos [7](cap07-circuitos-de-primer-orden.md) y [15](cap15-introduccion-a-la-transformada-de-laplace.md) y la PMU del capítulo 14, con sus mismos datos supuestos.

!!! note "Convenciones de estos apuntes"
    Como el libro, se escribe $F(\omega)$ para la transformada; otros textos escriben $F(j\omega)$, que recuerda que es $F(s)$ evaluada en $s = j\omega$ (sección 18.6).
    $\omega$ está en rad/s y $f = \omega/2\pi$ en Hz; si $f(t)$ se mide en amperios, $F(\omega)$ se mide en A·s, es decir, amperios por hertz.
    Los ejemplos originales usan los datos supuestos de los capítulos 7 y 15: una barra de 13.2 kV, 50 Hz, con una corriente de cortocircuito trifásico de 10 kA eficaces y una constante de tiempo de la red $\tau = L/R = 45\,\text{ms}$ ($X/R = 14.14$, $R = 0.0538\,\Omega$, $L = 2.42\,\text{mH}$ por fase), y la PMU del capítulo 14, con 48 muestras por ciclo.
    Los fasores de los ejemplos de medición son eficaces, como el sincrofasor del [capítulo 9](cap09-senoides-y-fasores.md), con el coseno como referencia.

## Objetivos

Al terminar el capítulo se puede:

- explicar cómo la transformada de Fourier se obtiene de la serie exponencial cuando el período tiende a infinito, y qué significa un espectro continuo;
- calcular transformadas por la definición y, sobre todo, combinando una tabla corta de pares con las propiedades (linealidad, escalamiento, corrimientos, modulación, derivación, integración, dualidad, convolución);
- resolver un circuito con la transformada de Fourier, con impedancias en $j\omega$ y la función de transferencia $H(\omega)$, y reconocer que con una senoide el método se reduce al análisis fasorial;
- calcular la energía de una señal en el tiempo y en la frecuencia con el teorema de Parseval, y la fracción de esa energía que cae en una banda;
- decidir cuándo conviene la transformada de Fourier y cuándo la de Laplace;
- describir el espectro de una señal modulada en amplitud, y encontrar la frecuencia de muestreo mínima de una señal limitada en banda;
- predecir dónde aparece una armónica muestreada demasiado lento, y cuánto error introduce en el fasor de la fundamental;
- obtener un fasor con la DFT de un ciclo, entenderla como un filtro, y estimar el error que le produce la componente de cd de una corriente de falla.

## 18.1 Introducción

La transformada de Fourier está relacionada con otras dos herramientas, y conviene ubicarla entre ellas desde el principio.
Con la **serie de Fourier** comparte el objetivo: describir una señal por su contenido de frecuencias.
Con la **transformada de Laplace** comparte la forma: es una transformada integral, que lleva una función del tiempo a otra función de una variable de frecuencia.
Lo nuevo es la clase de señales: funciones no periódicas, definidas para todo el tiempo, incluidas las que existen antes de $t = 0$; en contrapartida, no admite condiciones iniciales, algo que la de Laplace sí hace.

El recorrido del capítulo:

```mermaid
flowchart LR
    A["Serie de Fourier<br/>(capítulo 17)"] -->|"T → ∞<br/>(18.2)"| B["F(ω) = ∫ f(t) e^(−jωt) dt"]
    B -->|"propiedades<br/>(18.3)"| C["tablas de pares"]
    B -->|"Z(ω), H(ω)<br/>(18.4)"| D["circuitos"]
    B -->|"Parseval<br/>(18.5)"| E["energía"]
    B -->|"s = jω<br/>(18.6)"| F["Laplace"]
    B -->|"(18.7)"| G["AM y muestreo"]
```

*Libro: sección 18.1, p. 810.*

## 18.2 Definición de la transformada de Fourier

### De la serie a la integral

Se parte de un pulso aislado $p(t)$ y se construye una señal periódica $f(t)$ que lo repite cada $T$ segundos.
La serie exponencial del capítulo 17 describe $f(t)$:

$$
f(t) = \sum_{n=-\infty}^{\infty} c_n\,e^{jn\omega_0t},
\qquad
c_n = \frac1T\int_{-T/2}^{T/2} f(t)\,e^{-jn\omega_0t}\,dt
\tag{18.1, 18.2}
$$

con $\omega_0 = 2\pi/T$ (18.3), que es también la separación entre dos líneas vecinas del espectro, $\Delta\omega = \omega_0$ (18.4).

Al alargar el período, los pulsos vecinos se alejan y, en el límite, sólo queda $p(t)$.
Mientras tanto ocurren dos cosas con el espectro, que la gráfica muestra para el tren de pulsos del capítulo 17 ($A = 10$, $\tau = 2$):

- las líneas se acercan, porque la separación $2\pi/T$ disminuye;
- cada $c_n$ disminuye en proporción a $1/T$, porque el pulso ocupa una fracción cada vez menor del período.

El producto $T c_n$, en cambio, no depende de $T$: es la integral del pulso aislado multiplicado por $e^{-j\omega t}$, evaluada en $\omega = n\omega_0$.
Esa función de la frecuencia continua es la envolvente de las líneas, y es la transformada de Fourier.

![Gráfica propia: los coeficientes del tren de pulsos de altura 10 y ancho 2 multiplicados por el período, T·cn, dibujados como líneas en ω = nω0, junto con la envolvente 20 senc(ω) a trazos. Arriba, con T = 10 s, las líneas están separadas 0.628 rad/s; abajo, con T = 40 s, están separadas 0.157 rad/s y son cuatro veces más; en los dos casos todas las líneas caen sobre la misma envolvente, que vale 20 en ω = 0 y se anula en ±π, ±2π y ±3π.](img/cap18/grafica-serie-a-transformada.png)

El paso al límite se hace en tres pasos.
Primero se reemplaza (18.2) en (18.1), con otro nombre, $\lambda$, para la variable de integración, que no debe confundirse con el instante $t$ en que se evalúa la serie.
Después se escribe el factor $1/T$ como $\Delta\omega/2\pi$, por (18.3) y (18.4):

$$
f(t) = \sum_{n=-\infty}^{\infty}\left[\frac1T\int_{-T/2}^{T/2} f(\lambda)\,e^{-jn\omega_0\lambda}\,d\lambda\right]e^{jn\omega_0t}
= \frac{1}{2\pi}\sum_{n=-\infty}^{\infty}\left[\int_{-T/2}^{T/2} f(\lambda)\,e^{-jn\omega_0\lambda}\,d\lambda\right]e^{jn\omega_0t}\,\Delta\omega
\tag{18.5}
$$

Escrita así, la suma tiene la forma de una suma de Riemann: el valor de una función en los puntos $n\omega_0$, separados $\Delta\omega$, multiplicado por esa separación.
Por último se hace $T \to \infty$: los límites $\pm T/2$ de la integral interior se van al infinito, la suma sobre $n$ se vuelve una integral, $\Delta\omega$ se vuelve $d\omega$ y la frecuencia discreta $n\omega_0$, la variable continua $\omega$ (18.6):

$$
f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\left[\int_{-\infty}^{\infty} f(\lambda)\,e^{-j\omega\lambda}\,d\lambda\right]e^{j\omega t}\,d\omega
\tag{18.7}
$$

El libro usa la misma letra $t$ para las dos variables; aquí la integral interior lleva $\lambda$ para que se vea que su resultado depende sólo de $\omega$.
Lo que queda entre corchetes es la **transformada de Fourier**,

$$
F(\omega) = \mathcal{F}[f(t)] = \int_{-\infty}^{\infty} f(t)\,e^{-j\omega t}\,dt
\tag{18.8}
$$

y lo que queda afuera es la **transformada inversa**,

$$
f(t) = \mathcal{F}^{-1}[F(\omega)] = \frac{1}{2\pi}\int_{-\infty}^{\infty} F(\omega)\,e^{j\omega t}\,d\omega
\tag{18.9}
$$

Las dos forman un par, $f(t) \Leftrightarrow F(\omega)$ (18.10).
La relación con la serie queda escrita así: si $F_p(\omega)$ es la transformada del pulso aislado, los coeficientes de su versión periódica son muestras de ella, $c_n = F_p(n\omega_0)/T$.

### Qué dice el espectro

$F(\omega)$ es compleja.
Su módulo $|F(\omega)|$ es el **espectro de amplitud** y su ángulo, el **espectro de fase**.
A diferencia de los $c_n$, que tienen las unidades de la señal, $F(\omega)$ es una **densidad**: no dice cuánta señal hay *en* una frecuencia, sino cuánta hay *por unidad* de frecuencia.
Una señal con espectro continuo no tiene ninguna senoide de amplitud finita; tiene un contenido repartido en una banda.

Si $f(t)$ es real, $F(-\omega) = F^*(\omega)$: el módulo es par y la fase es impar, como los $c_n$ de una señal real.
Por eso basta dibujar las frecuencias positivas.

### Cuándo existe

Una condición suficiente (no necesaria) es que la señal sea **absolutamente integrable**:

$$
\int_{-\infty}^{\infty} |f(t)|\,dt < \infty
\tag{18.11}
$$

La rampa $t\,u(t)$ no la cumple y no tiene transformada.
El escalón, la constante y la senoide tampoco la cumplen, pero tienen transformada si se admiten impulsos en la frecuencia: son las señales de potencia, de duración ilimitada.
Una señal de energía finita, como un transitorio que se apaga, siempre la tiene.

### Los pares básicos

Cinco pares bastan para empezar; cada uno se obtiene integrando directamente (18.8) o (18.9), y los tres ejemplos del libro que siguen los desarrollan.

| Señal | $f(t)$ | $F(\omega)$ | Ejemplo |
|:--|:--|:--|:--|
| Impulso | $\delta(t - t_0)$ | $e^{-j\omega t_0}$ | 18.1a |
| Exponencial compleja | $e^{j\omega_0t}$ | $2\pi\,\delta(\omega - \omega_0)$ | 18.1b |
| Coseno | $\cos\omega_0t$ | $\pi[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)]$ | 18.1c |
| Pulso rectangular de altura $A$ y ancho $\tau$ | $A\left[u(t + \tfrac{\tau}{2}) - u(t - \tfrac{\tau}{2})\right]$ | $A\tau\,\text{senc}\,\dfrac{\omega\tau}{2}$ | 18.2 |
| Exponencial de «encendido», $a > 0$ | $e^{-at}u(t)$ | $\dfrac{1}{a + j\omega}$ | 18.3 |

Los tres primeros no se obtienen con una primitiva sino con la propiedad de selección del impulso; los dos últimos son integrales ordinarias, porque las señales son absolutamente integrables.

El caso del coseno tiene una lectura directa en términos de fasores.
Una senoide eterna $x(t) = X_m\cos(\omega_1t + \theta)$, con fasor de pico $\mathbf{X} = X_m\angle\theta$, tiene la transformada

$$
X(\omega) = \pi\left[\mathbf{X}\,\delta(\omega - \omega_1) + \mathbf{X}^*\,\delta(\omega + \omega_1)\right]
$$

Se obtiene escribiendo $x(t) = \tfrac12\mathbf{X}\,e^{j\omega_1t} + \tfrac12\mathbf{X}^*e^{-j\omega_1t}$ y transformando cada exponencial con el par del ejemplo 18.1b.
Toda su «señal» está concentrada en dos impulsos en $\pm\omega_1$, y el **peso de cada impulso es el fasor** (y su conjugado).
El análisis fasorial de los capítulos 9 a 11 es la transformada de Fourier restringida a señales de este tipo.

Para comprobar los pares, se integró numéricamente (18.8) con `scipy.integrate.quad` en $\omega = 0.3$, 1, 2.7 y 6 rad/s: el pulso, la exponencial de encendido, la de apagado y los demás pares de la tabla 18.2 que tienen energía finita coinciden con las fórmulas a menos de $10^{-10}$.
La función signo, que no es absolutamente integrable, se comprobó como límite de $e^{-\epsilon|t|}\,\text{sgn}\,t$ con $\epsilon = 10^{-3}$, y difiere de $2/j\omega$ en menos de $10^{-4}$, lo que corresponde a ese $\epsilon$.

### Ejemplo 18.1 del libro: impulso, exponencial compleja y coseno

Se piden las transformadas del impulso corrido $\delta(t - t_0)$, de la exponencial compleja $e^{j\omega_0t}$ y de $\cos\omega_0t$ (pp. 813–814).

*Planteo.*
Las tres señales son idealizaciones: el impulso no es una función ordinaria, y la exponencial compleja y el coseno duran indefinidamente y no cumplen (18.11).
Ninguna se resuelve con una primitiva; la herramienta es la **propiedad de selección** del impulso, $\int_{-\infty}^{\infty}\delta(t - t_0)\,g(t)\,dt = g(t_0)$: la integral de un impulso por una función continua es el valor de esa función en el punto donde está el impulso.
En a) se la aplica en el tiempo, sobre la definición (18.8).
En b) se la aplica en la frecuencia, sobre la inversa (18.9), porque la integral directa de $e^{j\omega_0t}\,e^{-j\omega t}$ no converge en el sentido ordinario: se propone la transformada y se comprueba a qué señal corresponde.
El inciso c) se reduce a b) por linealidad.

*Ecuaciones.*

- a) Con $g(t) = e^{-j\omega t}$ en la propiedad de selección,

    $$
    \mathcal{F}[\delta(t - t_0)] = \int_{-\infty}^{\infty}\delta(t - t_0)\,e^{-j\omega t}\,dt = e^{-j\omega t_0},
    \qquad
    \mathcal{F}[\delta(t)] = 1
    $$

- b) Se propone un impulso en la frecuencia, $F(\omega) = \delta(\omega - \omega_0)$, y la inversa (18.9) da la señal que le corresponde:

    $$
    f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\delta(\omega - \omega_0)\,e^{j\omega t}\,d\omega = \frac{e^{j\omega_0t}}{2\pi}
    $$

    La señal obtenida es la buscada dividida por $2\pi$; al multiplicar por $2\pi$ los dos miembros del par, y después cambiar el signo de $\omega_0$ o anularla,

    $$
    \mathcal{F}[e^{j\omega_0t}] = 2\pi\,\delta(\omega - \omega_0),
    \qquad
    \mathcal{F}[e^{-j\omega_0t}] = 2\pi\,\delta(\omega + \omega_0),
    \qquad
    \mathcal{F}[1] = 2\pi\,\delta(\omega)
    $$

- c) Con la fórmula de Euler, $\cos\omega_0t = \tfrac12 e^{j\omega_0t} + \tfrac12 e^{-j\omega_0t}$, y la transformada de cada término es la mitad de las de b):

    $$
    \mathcal{F}[\cos\omega_0t] = \pi\,\delta(\omega - \omega_0) + \pi\,\delta(\omega + \omega_0)
    $$

*Solución.*
El impulso tiene un espectro de amplitud igual a 1 en todas las frecuencias: las contiene a todas con la misma densidad.
El corrimiento $t_0$ sólo aparece en la fase, $-\omega t_0$, que crece en proporción a la frecuencia; con $t_0 = 2$ s y $\omega = 3$ rad/s, por ejemplo, $e^{-j6} = 0.9602 + j0.2794$, de módulo 1.
La exponencial compleja es el caso opuesto: una sola línea, en $\omega_0$, y nada en $-\omega_0$, porque no es una señal real.
La constante es la exponencial de frecuencia nula, y su línea está en el origen.
El coseno, que es real, tiene dos líneas de peso $\pi$, simétricas, como muestra la figura 18.3.
El libro da una segunda forma de obtener b): de $\mathcal{F}[\delta(t)] = 1$ resulta $\int_{-\infty}^{\infty}e^{j\omega t}\,d\omega = 2\pi\,\delta(t)$, y al intercambiar los nombres de las variables, $\int_{-\infty}^{\infty}e^{j\omega t}\,dt = 2\pi\,\delta(\omega)$, que aplicada a $e^{j(\omega_0 - \omega)t}$ da $2\pi\,\delta(\omega_0 - \omega) = 2\pi\,\delta(\omega - \omega_0)$.

![Figura 18.3: a la izquierda, la señal f(t) = cos ω0t, que oscila entre 1 y −1 y vale 1 en t = 0; a la derecha, unida por una flecha doble, su transformada F(ω): dos impulsos de peso π en −ω0 y en ω0, y nada entre ellos.](img/cap18/fig-18-03.png)

*Verificación.*
Cada inciso se comprueba con una señal ordinaria que tiende a la idealizada.

- a) Un pulso angosto, de ancho 0.01 s y altura 100 (área 1), centrado en $t_0 = 2$ s, integrado con `quad` en $\omega = 3$ rad/s, da $0.96013 + j0.27941$; $e^{-j6}$ vale $0.96017 + j0.27942$, y la diferencia es el factor $\text{senc}(0.015) = 0.99996$ del ancho finito.
- b) La exponencial amortiguada $e^{j\omega_0t}\,e^{-\epsilon|t|}$ sí es absolutamente integrable, y su transformada es el pico $2\epsilon/[\epsilon^2 + (\omega - \omega_0)^2]$, de altura $2/\epsilon$ y ancho del orden de $\epsilon$.
  Con $\omega_0 = 3$ rad/s (dato supuesto de la comprobación), el área bajo el pico es 6.283185 con $\epsilon = 0.1$ (altura 20) y con $\epsilon = 0.01$ (altura 200): siempre $2\pi$.
  Al reducir $\epsilon$ el pico se estrecha y crece con el área fija, que es la definición de un impulso de peso $2\pi$.
- c) La inversa (18.9) aplicada a los dos impulsos devuelve la señal: $\tfrac{1}{2\pi}\left[\pi e^{j\omega_0t} + \pi e^{-j\omega_0t}\right] = \cos\omega_0t$.

??? example "Código del ejemplo 18.1"

    === "Python"

        ```python title="ejemplo_18_1.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_1.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_1.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 18.1, p. 814, escribe el integrando $e^{j(\omega_0 - \omega)}$ en la segunda forma de calcular $\mathcal{F}[e^{j\omega_0t}]$; debe decir $e^{j(\omega_0 - \omega)t}$, porque es el producto $e^{j\omega_0t}\,e^{-j\omega t}$ de la integral anterior, y sin la variable $t$ el integrando sería constante.

### Ejemplo 18.2 del libro: el pulso rectangular

Se pide la transformada de un pulso rectangular aislado de altura $A$ y ancho $\tau$, centrado en el origen (p. 815), y su espectro de amplitud con $A = 10$ y $\tau = 2$, los valores del tren de pulsos del capítulo 17.

![Figura 18.4: el pulso rectangular f(t), de altura A entre t = −τ/2 y t = τ/2 y nulo fuera de ese intervalo, centrado en el origen.](img/cap18/fig-18-04.png)

*Planteo.*
La señal vale $A$ entre $-\tau/2$ y $\tau/2$ y cero fuera de ese intervalo.
Es absolutamente integrable (su área es $A\tau$), así que la definición (18.8) se integra directamente, con límites finitos.
Como el pulso es real y par, se espera una transformada real y par.

*Ecuaciones.*
La primitiva de $e^{-j\omega t}$ es $-e^{-j\omega t}/j\omega$:

$$
F(\omega) = \int_{-\tau/2}^{\tau/2} A\,e^{-j\omega t}\,dt = -\frac{A}{j\omega}\left[e^{-j\omega\tau/2} - e^{j\omega\tau/2}\right] = \frac{2A}{\omega}\cdot\frac{e^{j\omega\tau/2} - e^{-j\omega\tau/2}}{2j}
$$

El último cociente es $\text{sen}(\omega\tau/2)$, por la fórmula de Euler.
Al multiplicar y dividir por $\tau/2$ aparece la función $\text{senc}\,x = \text{sen}\,x/x$, que vale 1 en $x = 0$:

$$
F(\omega) = A\tau\,\frac{\text{sen}(\omega\tau/2)}{\omega\tau/2} = A\tau\,\text{senc}\,\frac{\omega\tau}{2}
$$

*Solución.*
Con $A = 10$ y $\tau = 2$, $F(\omega) = 20\,\text{senc}\,\omega$.
En $\omega = 0$ vale 20, el área del pulso, como indica (18.35).
Se anula donde $\omega\tau/2 = n\pi$ con $n \neq 0$, es decir en $\omega = 2n\pi/\tau = \pm\pi, \pm2\pi, \ldots$ rad/s, o $f = n/\tau = 0.5, 1, 1.5, \ldots$ Hz.
Entre los ceros quedan lóbulos laterales de signo alternado: el primero tiene su extremo en $\omega = 4.493$ rad/s, donde $|F| = 4.345$, el 21.7 % del valor en el origen.
El espectro de amplitud es $\lvert 20\,\text{senc}\,\omega\rvert$ (figura 18.5), y es la envolvente de la gráfica de la sección «De la serie a la integral».
Cuanto más angosto el pulso, más lejos está el primer cero, $\omega = 2\pi/\tau$: una señal breve ocupa una banda ancha.

![Figura 18.5: el espectro de amplitud |F(ω)| del pulso de altura 10 y ancho 2: un lóbulo principal de altura 20 en ω = 0, ceros en ±π, ±2π y ±3π, y lóbulos laterales cada vez más bajos entre ellos.](img/cap18/fig-18-05.png)

*Verificación.*
La integral de la definición, calculada con `quad`, da 20.000 en $\omega = 0$, 16.829 en $\omega = 1$ rad/s ($20\,\text{sen}\,1$) y 12.732 en $\omega = \pi/2$ ($40/\pi$), y su primer cero está en $\pi$.
Una comprobación por otro camino es la energía (teorema de Parseval, sección 18.5).
En el tiempo, $\int f^2\,dt = A^2\tau = 200$; en la frecuencia, $\tfrac1\pi\int_0^\infty 400\,\text{senc}^2\omega\,d\omega = \tfrac{400}{\pi}\cdot\tfrac{\pi}{2} = 200$, porque $\int_0^\infty\text{senc}^2x\,dx = \pi/2$.
La integral numérica hasta 2000 rad/s da 199.97; el resto es la cola, que decae como $1/\omega^2$.
El lóbulo principal, $|\omega| < \pi$, lleva 180.56 de esos 200: el 90.3 % de la energía del pulso está por debajo de su primer cero.

??? example "Código del ejemplo 18.2"

    === "Python"

        ```python title="ejemplo_18_2.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_2.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_2.m"
        ```

### Ejemplo 18.3 del libro: la exponencial de encendido

Se pide la transformada de la exponencial de «encendido» $f(t) = e^{-at}u(t)$, con $a > 0$ (p. 815).

![Figura 18.7: la exponencial de encendido f(t) = e^(−at) u(t): nula para t < 0, salta a 1 en t = 0 y decae hacia cero.](img/cap18/fig-18-07.png)

*Planteo.*
La señal es nula para $t < 0$, así que la integral de (18.8) empieza en 0.
Con $a > 0$ es absolutamente integrable, con área $1/a$, y la integral converge.
No es par ni impar: la transformada tiene parte real e imaginaria.

*Ecuaciones.*
Las dos exponenciales se reúnen en una, de exponente complejo:

$$
F(\omega) = \int_0^{\infty} e^{-at}\,e^{-j\omega t}\,dt = \int_0^{\infty} e^{-(a + j\omega)t}\,dt = \left.\frac{-e^{-(a + j\omega)t}}{a + j\omega}\right|_0^{\infty}
$$

En el límite superior, $\lvert e^{-(a + j\omega)t}\rvert = e^{-at}$, porque $e^{-j\omega t}$ tiene módulo 1, y con $a > 0$ tiende a cero; en el inferior, la exponencial vale 1:

$$
F(\omega) = \frac{1}{a + j\omega}
$$

*Solución.*
En forma polar, $\lvert F\rvert = 1/\sqrt{a^2 + \omega^2}$ y la fase es $-\arctan(\omega/a)$:

| $\omega$ | $\lvert F\rvert$ | Fase |
|:--|:--|:--|
| 0 | $1/a$, el área de la señal | $0^\circ$ |
| $a$ | $1/(a\sqrt2)$ | $-45^\circ$ |
| $\gg a$ | $\approx 1/\omega$ | tiende a $-90^\circ$ |

Es la forma de un pasabajas de primer orden con corte en $\omega = a$: plano hasta el corte y decreciente como $1/\omega$ después.
Con $a = 2\,\text{s}^{-1}$ y $\omega = 1$ rad/s (datos supuestos de la comprobación), $F = 1/(2 + j) = 0.4 - j0.2 = 0.4472\angle{-26.57^\circ}$.
La condición $a > 0$ es necesaria: con $a = 0$ la señal es el escalón, cuya transformada incluye un impulso (18.36), y con $a < 0$ la señal crece y no tiene transformada.
Con $a = 1/\tau$, este par describe la componente de cd de una corriente de falla (ejemplo original de la sección 18.3).

*Verificación.*
La propiedad de derivación de la sección 18.3 da el mismo resultado sin integrar: la señal cumple $f' = -af + \delta(t)$, donde el impulso es el salto en $t = 0$ (18.32), y al transformar, $j\omega F = -aF + 1$ (18.33).
Con `quad`, parte real e imaginaria por separado, para $a = 2$ y $\omega = 1$ se obtienen el módulo 0.4472 y el ángulo $-26.57^\circ$.
La energía coincide en los dos dominios (sección 18.5): $\int_0^\infty e^{-2at}\,dt = 1/2a$ y $\tfrac1\pi\int_0^\infty d\omega/(a^2 + \omega^2) = 1/2a$, que con $a = 2$ son 0.25 J en 1 Ω, la señal del ejemplo 18.10.

??? example "Código del ejemplo 18.3"

    === "Python"

        ```python title="ejemplo_18_3.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_3.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_3.m"
        ```

### Problemas de práctica 18.1 a 18.3

Los tres problemas de práctica de la sección aplican los mismos recursos, y conviene resolverlos antes de seguir.

- Problema de práctica 18.1: la compuerta $u(t - 1) - u(t - 2)$ integra $e^{-j\omega t}$ entre 1 y 2 y da $(e^{-j\omega} - e^{-j2\omega})/j\omega$; el impulso $4\delta(t + 2)$ da $4e^{j2\omega}$; y $\text{sen}\,\omega_0t = (e^{j\omega_0t} - e^{-j\omega_0t})/2j$ da $j\pi[\delta(\omega + \omega_0) - \delta(\omega - \omega_0)]$.
- Problema de práctica 18.2: la señal vale 1 entre $-1$ y 0 y $-1$ entre 0 y 1, y la resta de las dos integrales da $2(\cos\omega - 1)/j\omega$, imaginaria pura porque la señal es impar.
- Problema de práctica 18.3: la exponencial de «apagado» $e^{at}u(-t)$ da $1/(a - j\omega)$, el conjugado del ejemplo 18.3, como corresponde a invertir el tiempo de una señal real.

*Libro: sección 18.2, ecuaciones (18.1)–(18.11), figuras 18.1–18.8, ejemplos 18.1–18.3, pp. 810–816.*

## 18.3 Propiedades de la transformada de Fourier

Integrar (18.8) cada vez es lento y propenso a errores.
En la práctica se usa una tabla corta de pares (la tabla 18.2 del libro) y un conjunto reducido de propiedades que generan transformadas nuevas a partir de las conocidas.
Casi todas tienen su equivalente en la tabla 15.1 de la transformada de Laplace; las diferencias están en los impulsos de la integración y en dos propiedades sin equivalente práctico en Laplace, la dualidad y la convolución en la frecuencia.

### Tabla de propiedades

| Propiedad | $f(t)$ | $F(\omega)$ | Libro |
|:--|:--|:--|:--|
| Linealidad | $a_1f_1(t) + a_2f_2(t)$ | $a_1F_1(\omega) + a_2F_2(\omega)$ | (18.12) |
| Escalamiento | $f(at)$ | $\dfrac{1}{\lvert a\rvert}F\!\left(\dfrac{\omega}{a}\right)$ | (18.15) |
| Corrimiento en el tiempo | $f(t - t_0)$ | $e^{-j\omega t_0}F(\omega)$ | (18.20) |
| Corrimiento en frecuencia | $e^{j\omega_0t}f(t)$ | $F(\omega - \omega_0)$ | (18.25) |
| Modulación | $f(t)\cos\omega_0t$ | $\tfrac12[F(\omega - \omega_0) + F(\omega + \omega_0)]$ | (18.27) |
| Derivación en el tiempo | $f^{(n)}(t)$ | $(j\omega)^nF(\omega)$ | (18.28), (18.31) |
| Integración en el tiempo | $\int_{-\infty}^t f(\lambda)\,d\lambda$ | $\dfrac{F(\omega)}{j\omega} + \pi F(0)\,\delta(\omega)$ | (18.34) |
| Derivación en la frecuencia | $t^nf(t)$ | $j^n\,\dfrac{d^nF}{d\omega^n}$ | tabla 18.1 |
| Inversión en el tiempo | $f(-t)$ | $F(-\omega)$, que es $F^*(\omega)$ si $f$ es real | (18.37) |
| Dualidad | $F(t)$ | $2\pi f(-\omega)$ | (18.38) |
| Convolución en el tiempo | $f_1(t) * f_2(t)$ | $F_1(\omega)F_2(\omega)$ | (18.44) |
| Convolución en la frecuencia | $f_1(t)f_2(t)$ | $\dfrac{1}{2\pi}F_1(\omega) * F_2(\omega)$ | (18.47) |

Cada propiedad se demuestra con un cambio de variable en (18.8) o derivando (18.9) bajo el signo integral; el libro hace cada demostración en (18.13)–(18.51).
A continuación se describe el significado de cada una y se indica cómo se obtiene.

La **linealidad** (18.12) es consecuencia directa de que la integral de una suma es la suma de las integrales y de que una constante se extrae de la integral (18.13).
Permite transformar término por término: con $\text{sen}\,\omega_0t = (e^{j\omega_0t} - e^{-j\omega_0t})/2j$ y el par del ejemplo 18.1b,

$$
\mathcal{F}[\text{sen}\,\omega_0t] = \frac{2\pi}{2j}\left[\delta(\omega - \omega_0) - \delta(\omega + \omega_0)\right] = j\pi\left[\delta(\omega + \omega_0) - \delta(\omega - \omega_0)\right]
\tag{18.14}
$$

donde el último paso usa $1/j = -j$.
Los pesos son imaginarios y de signo opuesto porque el seno es impar; los del coseno, que es par, son reales e iguales.

### Escalamiento: breve en el tiempo, ancho en la frecuencia

Con $|a| > 1$, $f(at)$ es la misma señal recorrida más rápido, **comprimida** en el tiempo; su transformada $F(\omega/a)/|a|$ es la original estirada en frecuencia y más baja.

La propiedad se obtiene con el cambio de variable $x = at$ en la definición, con $dt = dx/a$ (18.16), (18.17).
Para $a > 0$,

$$
\mathcal{F}[f(at)] = \int_{-\infty}^{\infty} f(at)\,e^{-j\omega t}\,dt = \frac1a\int_{-\infty}^{\infty} f(x)\,e^{-j(\omega/a)x}\,dx = \frac1a\,F\!\left(\frac{\omega}{a}\right)
$$

Para $a < 0$ el cambio de variable invierte además los límites de integración, lo que agrega un signo: el factor es $-1/a$, y los dos casos se reúnen en $1/|a|$.
El libro desarrolla sólo el caso $a > 0$ y por eso (18.17) termina en $1/a$.
El factor $1/|a|$ tiene una lectura directa en $\omega = 0$: el área de la señal comprimida es la original dividida por $|a|$.

Con el pulso del ejemplo 18.2, $p(2t)$ dura la mitad y su transformada es $(A\tau/2)\,\text{senc}(\omega\tau/4)$ (18.18b): el primer cero pasa de $f = 1/\tau$ a $f = 2/\tau$ (figura 18.9).
Es la misma idea del ancho de banda del capítulo 14 enunciada en sentido inverso: para que un instrumento siga un cambio rápido necesita una banda ancha.
Con $a = -1$ la propiedad da la inversión en el tiempo (18.37).

!!! warning "Errata del libro"
    Escalamiento temporal, pp. 816–817, llama «expansión temporal» al caso $|a| > 1$ y «compresión temporal» al caso $|a| < 1$; debe decir compresión temporal para $|a| > 1$ y expansión temporal para $|a| < 1$, porque con $a = 2$ el pulso $p(2t)$ dura $\tau/2$ en lugar de $\tau$, como el propio libro muestra en (18.19b) y en la figura 18.9, y su espectro se ensancha.

!!! warning "Errata del libro"
    Figura 18.9, p. 818, rotula «a)» los dos pares de gráficas; debe decir b) el de abajo, el del pulso $p(2t)$, porque el pie de la figura nombra un inciso a), la transformada del pulso, y un inciso b), la reducción de su duración.

### Corrimientos y modulación

Retrasar una señal no cambia su espectro de amplitud: sólo le suma la fase $-\omega t_0$, que crece en proporción a la frecuencia (18.20).
Se obtiene con el cambio de variable $x = t - t_0$, que deja $t = x + t_0$ en el exponente (18.21), (18.22):

$$
\mathcal{F}[f(t - t_0)] = \int_{-\infty}^{\infty} f(x)\,e^{-j\omega(x + t_0)}\,dx = e^{-j\omega t_0}\int_{-\infty}^{\infty} f(x)\,e^{-j\omega x}\,dx = e^{-j\omega t_0}\,F(\omega)
$$

La fase es proporcional a $\omega$ porque un mismo retardo $t_0$ es una fracción mayor del período cuanto más alta es la frecuencia.
Un adelanto, $f(t + t_0)$, da $e^{j\omega t_0}F(\omega)$.
Por ejemplo, $e^{-(t - 2)}u(t - 2)$ es la exponencial de encendido con $a = 1$ retrasada 2 s, y tiene la transformada $e^{-j2\omega}/(1 + j\omega)$ (18.24).

El corrimiento en frecuencia es el dual: multiplicar por $e^{j\omega_0t}$ traslada todo el espectro a $\omega_0$ (18.25).
Aquí no hace falta cambio de variable; basta reunir las dos exponenciales del integrando (18.26):

$$
\mathcal{F}\left[f(t)\,e^{j\omega_0t}\right] = \int_{-\infty}^{\infty} f(t)\,e^{-j(\omega - \omega_0)t}\,dt = F(\omega - \omega_0)
$$

que es la definición evaluada en $\omega - \omega_0$.
Como el coseno es la semisuma de dos exponenciales, multiplicar por $\cos\omega_0t$ produce dos copias del espectro, de la mitad de altura, centradas en $\pm\omega_0$ (18.27): es la **propiedad de modulación**, la base de la sección 18.7.1 (figura 18.10).
Las copias conservan la forma del espectro original sólo si no se superponen, es decir, si $\omega_0$ es mayor que la frecuencia más alta de $f(t)$.

### Derivación e integración

Derivar en el tiempo multiplica por $j\omega$ (18.28): realza las frecuencias altas, como lo hace un inductor con la tensión.
La propiedad se obtiene derivando respecto de $t$ la inversa (18.29), donde $t$ sólo aparece en la exponencial:

$$
f'(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\left[j\omega\,F(\omega)\right]e^{j\omega t}\,d\omega
$$

La expresión tiene la forma de (18.9) con $j\omega F(\omega)$ en el lugar de $F(\omega)$: la derivada es la inversa de $j\omega F$ (18.30).
Aplicada $n$ veces da $(j\omega)^nF(\omega)$ (18.31).
Es la misma regla que en el análisis fasorial, donde derivar una senoide multiplica su fasor por $j\omega$, aplicada a cada frecuencia del espectro.
Por ejemplo, $f(t) = e^{-at}u(t)$ tiene $f' = -af + \delta(t)$ (18.32); transformando, $j\omega F = -aF + 1$ y $F = 1/(a + j\omega)$ sin integrar (18.33).

Integrar divide por $j\omega$ y agrega un impulso en el origen proporcional al área de la señal, $F(0) = \int f\,dt$ (18.34), (18.35): si el área de $f$ no es nula, su integral termina en una constante, y una constante tiene un impulso en $\omega = 0$.
El límite superior de la integral es $t$ y no $\infty$: integrada sobre todo el eje, la señal daría un número, $F(0)$, y no una función del tiempo.
La demostración usa la convolución y está al final de esa subsección.
Por la misma razón, la derivación no es la operación inversa exacta de la integración: derivar elimina cualquier constante sumada a la señal, y al dividir $j\omega F$ por $j\omega$ el impulso de esa constante no se recupera.
Integrando el impulso se obtiene el escalón, cuya transformada es

$$
\mathcal{F}[u(t)] = \pi\,\delta(\omega) + \frac{1}{j\omega}
\tag{18.36}
$$

El impulso es la mitad del de una constante unitaria: el escalón vale, en promedio, 1/2.
Comparado con la transformada de Laplace, $1/s$, el término $\pi\delta(\omega)$ es nuevo, y aparece porque el polo de $1/s$ está sobre el eje $j\omega$ (sección 18.6).

!!! warning "Errata del libro"
    Demostración de la integración en el tiempo, p. 824, define el escalón como $u(t - \lambda) = 1$ si $t - \lambda > 0$ y $0$ si $t - \lambda > 0$; debe decir $0$ si $t - \lambda < 0$, porque la misma condición no puede dar los dos valores, y la línea siguiente del libro, con $\lambda > t$, es la versión correcta.

### Inversión y dualidad

Invertir el tiempo invierte la frecuencia, y para una señal real eso equivale a conjugar (18.37).
Es el escalamiento con $a = -1$.
Por ejemplo, una constante es la suma de un escalón y de su versión invertida, $1 = u(t) + u(-t)$; al sumar (18.36) con la misma expresión evaluada en $-\omega$, los términos $1/j\omega$ y $1/(-j\omega)$ se cancelan y los dos impulsos se suman, $\mathcal{F}[1] = 2\pi\,\delta(\omega)$, el resultado del ejemplo 18.1b.

La **dualidad** (18.38) dice que la definición y la inversa casi tienen la misma forma, así que cada par sirve dos veces: si $f(t) \Leftrightarrow F(\omega)$, entonces $F(t) \Leftrightarrow 2\pi f(-\omega)$.
Se obtiene de la inversa (18.9) multiplicada por $2\pi$, en dos pasos: se reemplaza $t$ por $-t$ y después se intercambian los nombres de las dos variables (18.39), (18.40):

$$
2\pi f(-t) = \int_{-\infty}^{\infty} F(\omega)\,e^{-j\omega t}\,d\omega
\quad\Rightarrow\quad
2\pi f(-\omega) = \int_{-\infty}^{\infty} F(t)\,e^{-j\omega t}\,dt = \mathcal{F}[F(t)]
$$

La última integral es la definición (18.8) aplicada a la función $F$ con el tiempo como variable.
Del par $e^{-|t|} \Leftrightarrow 2/(1 + \omega^2)$ se obtiene, sin integrar, $2/(1 + t^2) \Leftrightarrow 2\pi e^{-|\omega|}$ (18.41), (18.42); y del impulso, que tiene espectro plano, se deduce que una constante tiene un espectro concentrado en un impulso (figura 18.11).

### Convolución

La respuesta de un sistema lineal es la convolución de la entrada con la respuesta al impulso, $y = h * x$ (18.43), y su transformada es un producto (18.44):

$$
Y(\omega) = H(\omega)\,X(\omega)
$$

Es la razón principal para usar la transformada en circuitos: la convolución, que en el tiempo es una integral para cada instante, en la frecuencia es una multiplicación para cada $\omega$.

Para obtenerla se transforma la integral de convolución $y(t) = \int h(\lambda)\,x(t - \lambda)\,d\lambda$ y se cambia el orden de las dos integrales, de modo que $h(\lambda)$, que no depende de $t$, queda fuera de la interior (18.45):

$$
Y(\omega) = \int_{-\infty}^{\infty} h(\lambda)\left[\int_{-\infty}^{\infty} x(t - \lambda)\,e^{-j\omega t}\,dt\right]d\lambda
$$

El corchete es la transformada de $x$ retrasada $\lambda$, que por la propiedad de corrimiento vale $e^{-j\omega\lambda}X(\omega)$.
$X(\omega)$ no depende de $\lambda$ y se extrae de la integral exterior, y lo que queda es la definición de $H(\omega)$ (18.46):

$$
Y(\omega) = X(\omega)\int_{-\infty}^{\infty} h(\lambda)\,e^{-j\omega\lambda}\,d\lambda = H(\omega)\,X(\omega)
$$

La figura 18.12 lo ilustra con dos pulsos iguales: su convolución es un triángulo, y la transformada del triángulo es el producto de dos funciones senc.
Por ejemplo, dos pulsos unitarios de ancho 2 dan un triángulo de altura 2 y base 4, cuya transformada es $(2\,\text{sen}\,\omega/\omega)^2$.
La propiedad dual (18.47), (18.48) dice que **multiplicar** en el tiempo es convolucionar en la frecuencia: es lo que ocurre al observar una señal por una ventana finita, como hace un relé (sección 18.7).

La convolución da además la demostración pendiente de la propiedad de integración (18.49)–(18.51).
El escalón $u(t - \lambda)$ vale 1 para $\lambda < t$ y 0 para $\lambda > t$, así que multiplicar por él dentro de una integral sobre $\lambda$ equivale a cortar la integral en $t$:

$$
\int_{-\infty}^{t} f(\lambda)\,d\lambda = \int_{-\infty}^{\infty} f(\lambda)\,u(t - \lambda)\,d\lambda = f(t) * u(t)
$$

La integral de una señal es su convolución con el escalón, y su transformada es el producto de $F(\omega)$ por (18.36):

$$
\mathcal{F}\left[\int_{-\infty}^{t} f(\lambda)\,d\lambda\right] = F(\omega)\left[\frac{1}{j\omega} + \pi\,\delta(\omega)\right] = \frac{F(\omega)}{j\omega} + \pi F(0)\,\delta(\omega)
$$

En el último paso, $F(\omega)\,\delta(\omega) = F(0)\,\delta(\omega)$, porque el impulso sólo actúa en $\omega = 0$.

*Verificación.*
Todas las filas de la tabla se comprobaron con `quad` en las mismas cuatro frecuencias, con señales de prueba de energía finita: el pulso, $p(2t)$ y el pulso modulado; $e^{-(t - 2)}u(t - 2)$; $e^{-1.5t}u(t)$ multiplicada por $e^{j4t}$ y su versión invertida; $e^{-t^2}$, su derivada y $t\,e^{-t^2}$; el par dual $2/(1 + t^2)$; el triángulo como convolución de pulsos; y el producto $e^{-t^2}\cdot e^{-t^2}$ por convolución en la frecuencia. Los errores quedan por debajo de $10^{-10}$.

### Los pares de la tabla 18.2

La tabla 18.2 del libro reúne los pares de uso frecuente.
Además de los ya vistos están la exponencial de doble lado, $e^{-a|t|} \Leftrightarrow 2a/(a^2 + \omega^2)$; la potencia por una exponencial, $t^ne^{-at}u(t) \Leftrightarrow n!/(a + j\omega)^{n+1}$; la función signo, $\text{sgn}(t) \Leftrightarrow 2/j\omega$; $|t| \Leftrightarrow -2/\omega^2$; y las senoides amortiguadas,

$$
e^{-at}\,\text{sen}\,\omega_0t\;u(t) \Leftrightarrow \frac{\omega_0}{(a + j\omega)^2 + \omega_0^2},
\qquad
e^{-at}\cos\omega_0t\;u(t) \Leftrightarrow \frac{a + j\omega}{(a + j\omega)^2 + \omega_0^2}
$$

que son las de la tabla 15.2 de Laplace con $s$ reemplazada por $j\omega$, porque sus polos están a la izquierda del eje (sección 18.6).

### Ejemplo 18.4 del libro: función signo, exponencial de doble lado y senc

Se piden las transformadas de la función signo $\text{sgn}(t)$, de la exponencial de doble lado $e^{-a|t|}$ y de $\text{sen}\,t/t$ (pp. 826–827).

![Figura 18.13: la función signo sgn(t), que vale −1 para t < 0 y 1 para t > 0, con un salto de altura 2 en el origen.](img/cap18/fig-18-13.png)

*Planteo.*
Ninguna de las tres se integra con la definición; cada una se construye con pares ya conocidos y una propiedad.

- a) La función signo no es absolutamente integrable y la integral (18.8) no converge: se la escribe con escalones, cuya transformada es (18.36), o se la deriva.
- b) La exponencial de doble lado es la de encendido del ejemplo 18.3 más su imagen invertida en el tiempo: linealidad e inversión (18.37).
- c) $\text{sen}\,t/t$ tiene la forma de la transformada del pulso del ejemplo 18.2 con el tiempo en el lugar de la frecuencia: dualidad (18.38).

*Ecuaciones.*

- a) De tres maneras.
  Como diferencia de un escalón y su imagen, $\text{sgn}(t) = u(t) - u(-t)$, con $\delta(-\omega) = \delta(\omega)$ porque el impulso es par:

    $$
    \mathcal{F}[\text{sgn}(t)] = \left(\pi\,\delta(\omega) + \frac{1}{j\omega}\right) - \left(\pi\,\delta(-\omega) + \frac{1}{-j\omega}\right) = \frac{2}{j\omega}
    $$

    Como una constante más un escalón doble, $\text{sgn}(t) = -1 + 2u(t)$:

    $$
    \mathcal{F}[\text{sgn}(t)] = -2\pi\,\delta(\omega) + 2\left(\pi\,\delta(\omega) + \frac{1}{j\omega}\right) = \frac{2}{j\omega}
    $$

    Derivando: la función es constante salvo en el origen, donde salta de $-1$ a 1, así que $f'(t) = 2\,\delta(t)$, y por (18.28),

    $$
    j\omega\,F(\omega) = 2
    \quad\Rightarrow\quad
    F(\omega) = \frac{2}{j\omega}
    $$

- b) Con $y(t) = e^{-at}u(t)$, cuya transformada es $Y(\omega) = 1/(a + j\omega)$, la señal es $y(t) + y(-t)$:

    $$
    \mathcal{F}\left[e^{-a|t|}\right] = Y(\omega) + Y(-\omega) = \frac{1}{a + j\omega} + \frac{1}{a - j\omega} = \frac{(a - j\omega) + (a + j\omega)}{a^2 + \omega^2} = \frac{2a}{a^2 + \omega^2}
    $$

- c) El pulso de altura 1 y ancho $\tau = 2$ del ejemplo 18.2 da el par $u(t + 1) - u(t - 1) \Leftrightarrow 2\,\text{sen}\,\omega/\omega$.
  La dualidad lo convierte en otro: la función $2\,\text{sen}\,t/t$ tiene por transformada $2\pi$ veces el pulso evaluado en $-\omega$, que es el mismo pulso porque es par.
  Dividiendo por 2,

    $$
    \mathcal{F}\left[\frac{\text{sen}\,t}{t}\right] = \pi\left[u(\omega + 1) - u(\omega - 1)\right]
    $$

*Solución.*
La transformada de la función signo, $2/j\omega$, es imaginaria e impar, como corresponde a una señal real e impar; su módulo es $2/|\omega|$ y su fase, $-90^\circ$ para $\omega > 0$.
No tiene impulso en el origen porque el valor medio de $\text{sgn}(t)$ es nulo: en las dos primeras formas, los impulsos se cancelan.
La tercera forma, la más corta, tiene una condición de validez: la derivada no distingue $\text{sgn}(t)$ de $\text{sgn}(t) + c$, y dividir por $j\omega$ sólo devuelve la señal de valor medio nulo.
Aplicada al escalón daría $1/j\omega$, sin el impulso $\pi\,\delta(\omega)$ de su valor medio 1/2.
La transformada de la exponencial de doble lado, $2a/(a^2 + \omega^2)$, es real y par como la señal, y en $\omega = 0$ vale $2/a$, su área.
La de $\text{sen}\,t/t$ es un rectángulo de altura $\pi$ entre $-1$ y 1 rad/s: una señal sin ninguna componente por encima de 1 rad/s, el modelo de señal limitada en banda de la sección 18.7.2.

*Verificación.*

- a) La señal $e^{-\epsilon|t|}\,\text{sgn}(t)$ sí es integrable; su transformada es $1/(\epsilon + j\omega) - 1/(\epsilon - j\omega) = -2j\omega/(\epsilon^2 + \omega^2)$, que con $\epsilon = 10^{-3}$ y $\omega = 1$ rad/s vale $-j1.999998$, frente a $2/j = -j2$.
- b) Con $a = 1$ (dato supuesto de la comprobación), la definición integrada con `quad` en $\omega = 2$ rad/s da 0.4, igual a $2/(1 + 4)$; el valor en el origen, 2, es el área de la señal; y la inversa en $t = 0$, $\tfrac{1}{2\pi}\int 2\,d\omega/(1 + \omega^2) = 1$, es $f(0)$.
- c) La inversa (18.9) del rectángulo, calculada con `quad` en $t = 2$ s, da 0.4546, igual a $\text{sen}\,2/2$.
  La energía coincide en los dos dominios (sección 18.5): en la frecuencia, $\tfrac{1}{2\pi}\int_{-1}^{1}\pi^2\,d\omega = \pi$, que es el valor de $\int_{-\infty}^{\infty}(\text{sen}\,t/t)^2\,dt$.

??? example "Código del ejemplo 18.4"

    === "Python"

        ```python title="ejemplo_18_4.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_4.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_4.m"
        ```

### Ejemplo 18.5 del libro: el triángulo, derivando dos veces

Se pide la transformada del triángulo de altura 1 y base 2 de la figura 18.14, centrado en el origen (pp. 827–828).

![Figura 18.14: el triángulo f(t), que sube linealmente de 0 en t = −1 a 1 en t = 0 y baja a 0 en t = 1.](img/cap18/fig-18-14.png)

*Planteo.*
La definición (18.8) se podría integrar por partes en cada uno de los dos tramos.
Es más corto derivar la señal hasta que sólo queden impulsos, que se transforman con el par del ejemplo 18.1a, y volver con la propiedad de derivación (18.31) con $n = 2$.
El método es válido aquí porque el triángulo es nulo a los dos lados y no tiene ninguna constante que la derivada elimine.

*Ecuaciones.*
El triángulo es $f(t) = 1 + t$ entre $-1$ y 0 y $f(t) = 1 - t$ entre 0 y 1.
Su primera derivada es la pendiente de cada tramo: 1 entre $-1$ y 0 y $-1$ entre 0 y 1 (figura 18.15a).
La segunda derivada es nula salvo donde la primera salta, y en cada salto hay un impulso cuyo peso es la altura del salto: de 0 a 1 en $t = -1$, de 1 a $-1$ en $t = 0$ y de $-1$ a 0 en $t = 1$ (figura 18.15b):

$$
f''(t) = \delta(t + 1) - 2\,\delta(t) + \delta(t - 1)
$$

![Figura 18.15: a) la primera derivada f′(t), que vale 1 entre −1 y 0 y −1 entre 0 y 1; b) la segunda derivada f″(t), tres impulsos: de peso 1 en t = −1 y en t = 1, y de peso −2 en t = 0.](img/cap18/fig-18-15.png)

Al transformar los dos miembros, con $\mathcal{F}[\delta(t - t_0)] = e^{-j\omega t_0}$,

$$
(j\omega)^2F(\omega) = e^{j\omega} - 2 + e^{-j\omega} = 2\cos\omega - 2
$$

*Solución.*
Como $(j\omega)^2 = -\omega^2$,

$$
F(\omega) = \frac{2(1 - \cos\omega)}{\omega^2}
$$

Con la identidad $1 - \cos\omega = 2\,\text{sen}^2(\omega/2)$ la misma expresión es $\text{senc}^2(\omega/2)$: nunca es negativa, se anula en $\omega = \pm2\pi, \pm4\pi, \ldots$ y decae como $1/\omega^2$, más rápido que el espectro del pulso, porque el triángulo no tiene saltos.
En el origen vale 1 (el límite de la expresión), que es el área del triángulo; en $\omega = 1$ rad/s vale 0.9194 y en $\omega = \pi$, $4/\pi^2 = 0.4053$.

*Verificación.*
Por la definición, con `quad`: como el triángulo es par, $F(\omega) = 2\int_0^1(1 - t)\cos\omega t\,dt$, que da 1.000000 en $\omega = 0$, 0.919395 en $\omega = 1$ y 0.405285 en $\omega = \pi$, iguales a la fórmula.
Por la propiedad de convolución: el triángulo es la convolución de dos pulsos de altura 1 y ancho 1, cada uno con transformada $\text{senc}(\omega/2)$, y el producto de las dos es $\text{senc}^2(\omega/2)$; en $\omega = 1$, $\text{senc}(0.5) = 0.958851$ y su cuadrado es 0.919395.

??? example "Código del ejemplo 18.5"

    === "Python"

        ```python title="ejemplo_18_5.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_5.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_5.m"
        ```

### Ejemplo 18.6 del libro: dos inversas por fracciones parciales

Se piden las transformadas inversas de $F(\omega) = (10j\omega + 4)/[(j\omega)^2 + 6j\omega + 8]$ y de $G(\omega) = (\omega^2 + 21)/(\omega^2 + 9)$ (pp. 828–829).
El ejemplo no tiene figura.

*Planteo.*

- a) $F$ es un cociente de polinomios en $j\omega$.
  Para simplificar el álgebra se escribe $s$ en lugar de $j\omega$ mientras dura el álgebra, se descompone en fracciones simples y se vuelve a $j\omega$; cada fracción $1/(a + j\omega)$ con $a > 0$ es una exponencial de encendido (tabla 18.2).
- b) $G$ es real y par en $\omega$, así que $g(t)$ es real y par: una señal de doble lado.
  El numerador y el denominador tienen el mismo grado, de modo que $G$ no tiende a cero en las frecuencias altas: hay que separar primero una constante, que es la transformada de un impulso.

*Ecuaciones.*

- a) El denominador se factoriza como $s^2 + 6s + 8 = (s + 4)(s + 2)$, y cada residuo se obtiene suprimiendo su factor del denominador y evaluando el resto en el polo:

    $$
    F(s) = \frac{10s + 4}{(s + 4)(s + 2)} = \frac{A}{s + 4} + \frac{B}{s + 2},
    \qquad
    A = \left.\frac{10s + 4}{s + 2}\right|_{s = -4} = \frac{-36}{-2} = 18,
    \qquad
    B = \left.\frac{10s + 4}{s + 4}\right|_{s = -2} = \frac{-16}{2} = -8
    $$

- b) Sumando y restando 9 en el numerador, $\omega^2 + 21 = (\omega^2 + 9) + 12$:

    $$
    G(\omega) = 1 + \frac{12}{\omega^2 + 9} = 1 + 2\cdot\frac{2\cdot 3}{3^2 + \omega^2}
    $$

    La última fracción es el par del ejemplo 18.4b, $2a/(a^2 + \omega^2)$, con $a = 3$.

*Solución.*

$$
f(t) = \left(18e^{-4t} - 8e^{-2t}\right)u(t),
\qquad
g(t) = \delta(t) + 2e^{-3|t|}
$$

La primera señal es nula antes de $t = 0$; comienza en 10, cruza por cero en $t = \tfrac12\ln(18/8) = 0.4055$ s, tiene un mínimo de $-0.8889$ en $t = \tfrac12\ln 4.5 = 0.7520$ s y vuelve a cero.
La segunda existe también para $t < 0$, algo que la transformada de Laplace unilateral no representa.

*Verificación.*

- a) Al reunir las fracciones, $18(s + 2) - 8(s + 4) = 10s + 4$, el numerador original.
  El valor en $\omega = 0$, $F(0) = 4/8 = 0.5$, es el área de la señal, $18/4 - 8/2 = 0.5$.
  En las frecuencias altas, $F \approx 10/j\omega$, la transformada de un salto de altura 10: es el valor inicial, $f(0^+) = 18 - 8 = 10$.
- b) $G(0) = 21/9 = 2.3333$ es el área de $g$: 1 del impulso más $2 \cdot 2/3 = 1.3333$ de la exponencial.
  En las frecuencias altas $G$ tiende a 1, el peso del impulso.

??? example "Código del ejemplo 18.6"

    === "Python"

        ```python title="ejemplo_18_6.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_6.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_6.m"
        ```

### Problemas de práctica 18.4 a 18.6

- Problema de práctica 18.4: la compuerta $u(t) - u(t - 1)$ da $(1 - e^{-j\omega})/j\omega$ (el libro lo escribe multiplicado por $\pi\delta(\omega) + 1/j\omega$, y el término del impulso se anula porque $1 - e^{-j\omega}$ vale 0 en $\omega = 0$); $te^{-2t}u(t)$ da $1/(2 + j\omega)^2$; y el diente de sierra $10t[u(t) - u(t - 2)]$ da $10(e^{-j2\omega} - 1)/\omega^2 + (20j/\omega)\,e^{-j2\omega}$.
- Problema de práctica 18.5: dos triángulos de altura 2 y base 2 centrados en $\pm3$ son el triángulo del ejemplo 18.5 por 2, corrido a $\pm3$; la suma de los dos corrimientos aporta $2\cos3\omega$, y $8\cos3\omega\,(1 - \cos\omega)/\omega^2 = (8\cos3\omega - 4\cos4\omega - 4\cos2\omega)/\omega^2$.
- Problema de práctica 18.6: los residuos de $6(3 + 2s)/[(s + 1)(s + 2)(s + 4)]$ son 2, 3 y $-5$; y $\pi\delta(\omega) + 1/j\omega + 2(1 + j\omega)/[(1 + j\omega)^2 + 16]$ es un escalón más un coseno amortiguado, $y = (1 + 2e^{-t}\cos4t)\,u(t)$.

Las inversas se comprobaron integrando numéricamente (18.9) con `quad` y peso coseno y seno en $t = -1$, 0.4 y 1.3 s: coinciden con las fórmulas a menos de $10^{-10}$.

### Ejemplo: el espectro de la componente de cd de una corriente de falla

Ejemplo original, con los datos supuestos de los capítulos 7 y 15: barra de 13.2 kV, 50 Hz, cortocircuito trifásico de 10 kA eficaces simétricos y $\tau = L/R = 45\,\text{ms}$.
La falla ocurre en el ángulo de la tensión que maximiza la componente de cd ($\alpha = \theta - 90^\circ = -4.05^\circ$ en el capítulo 7), y entonces la corriente de la fase es

$$
i(t) = I_m\left(e^{-t/\tau} - \cos\omega_1t\right)u(t),
\qquad
I_m = \sqrt2 \cdot 10\,\text{kA} = 14.142\,\text{kA},
\qquad
\omega_1 = 2\pi \cdot 50\,\text{rad/s}
$$

Comienza en cero, como exige el inductor, y llega a un pico de 25.49 kA a los 9.82 ms, 1.802 veces la amplitud de la parte de ca.
El circuito por fase es el del ejemplo de la falla del capítulo 15, que este capítulo reutiliza también en los ejemplos de Parseval y de la DFT:

![Esquema propio del ejemplo, por fase: la red vista desde la barra, una fuente Vm sen(ωt + α) con el + arriba en serie con R = 0.05377 Ω y L = 2.4198 mH (13.2 kV, 50 Hz, τ = L/R = 45 ms), lleva la corriente i hacia la barra; de la barra a la línea inferior, un interruptor que cierra en t = 0 representa la falla franca; antes de la falla, i(0) = 0.](img/cap15/esquema-cortocircuito.png)

- a) Calcular la transformada de la componente de cd, $d(t) = I_m\,e^{-t/\tau}u(t)$, y sus espectros de amplitud y de fase; dar sus valores en 0 Hz, en la frecuencia de corte y en 50 Hz.
- b) Usar la propiedad de escalamiento para ver qué cambia si la constante de tiempo se duplica, como cerca de un generador.
- c) Comparar con el espectro de la componente de 50 Hz, y explicar por qué un relé que debe medir el fasor de la corriente necesita filtrar la cd.

*a) El espectro de la cd.*
Con el par del ejemplo 18.3 y $a = 1/\tau$,

$$
D(\omega) = \frac{I_m}{1/\tau + j\omega} = \frac{I_m\tau}{1 + j\omega\tau}
$$

Es un pasabajas de primer orden como los del capítulo 14, con frecuencia de corte $f_c = 1/(2\pi\tau) = 3.537\,\text{Hz}$.

| Frecuencia | $\lvert D\rvert$ | Fase | Respecto de 0 Hz |
|:--|:--|:--|:--|
| 0 Hz | 636.40 A·s | 0° | 1 |
| 3.537 Hz (corte) | 450.00 A·s | $-45^\circ$ | $1/\sqrt2$ ($-3.01$ dB) |
| 50 Hz | 44.90 A·s | $-85.95^\circ$ | 0.0706 ($-23.03$ dB) |

El valor en 0 Hz es el área bajo $d(t)$, $I_m\tau$, como dice (18.35).
En 50 Hz, $\omega_1\tau = X/R = 14.14$, y la fase de $D$ es $-\arctan(X/R) = -\theta$, menos el ángulo de la impedancia de la red vista desde la falla.
Por encima del corte, $|D| \approx I_m/\omega$: el espectro alto sólo depende del salto inicial $I_m$, no de $\tau$, como anticipa la propiedad de derivación ($j\omega D = I_m - D/\tau$).

*b) Una constante de tiempo doble.*
Con $\tau_2 = 2\tau = 90\,\text{ms}$, la componente de cd es $d(t/2)$, y el escalamiento con $a = 1/2$ da $D_2(\omega) = 2D(2\omega)$.
El valor en 0 Hz se duplica (1272.8 A·s) y el corte baja a la mitad (1.768 Hz), pero en 50 Hz $|D_2| = 2|D(2\pi \cdot 100)| = 44.99\,\text{A·s}$, sólo un 0.19 % más que con 45 ms.
Una cd más larga agrega contenido sólo en las frecuencias más bajas.

![Gráfica propia de la falla con componente de cd máxima. Arriba, durante 100 ms: la corriente total comienza en cero y llega a 25.49 kA a los 9.82 ms; la componente de cd, a trazos, comienza en 14.1 kA y decae con τ = 45 ms; la componente de ca, de puntos, oscila con 14.1 kA de amplitud. Abajo, en escalas logarítmicas de 0.1 Hz a 1 kHz, el espectro de amplitud de la cd para τ = 45 ms y τ = 90 ms: planos en 636 y 1273 A·s hasta sus cortes de 3.54 y 1.77 Hz, y después los dos sobre la recta Im/ω; en 50 Hz valen 44.9 y 45.0 A·s.](img/cap18/grafica-cd-decreciente.png)

*c) Por qué hay que filtrar la cd.*
La parte de 50 Hz, si durara indefinidamente, tendría todo su contenido en dos impulsos en $\pm50$ Hz (ejemplo 18.1); como empieza en $t = 0$, su transformada es la de $\cos\omega_1t\,u(t)$ (problema 18.17), un pico estrecho alrededor de 50 Hz.
La componente de cd, en cambio, tiene un espectro continuo con máximo en 0 Hz y una cola que decae como $1/f$ y pasa por 50 Hz sin anularse.
Con el teorema de Parseval de la sección 18.5 se calcula cuánta de su energía queda lejos del origen: la fracción por debajo de una frecuencia $f_b$ es $(2/\pi)\arctan(2\pi f_b\tau)$, es decir el 60.8 % por debajo de 5 Hz y el 91.1 % por debajo de 25 Hz; el 9 % restante queda por encima de 25 Hz, dentro de la banda que deja pasar un filtro centrado en 50 Hz.
Un filtro que sólo bloquea la cd pura, con un cero en 0 Hz, no basta: la cd que decae no es una línea en 0 Hz sino una banda.
El ejemplo de la DFT de un ciclo, en la sección 18.7.2, mide el error que eso produce en el fasor.

*Verificación.*
La integral (18.8) de $d(t)$, calculada con `quad` entre 0 y 2 s, da 636.396 A·s en 0 Hz, $367.51\angle{-54.73^\circ}$ A·s en 5 Hz y $44.904\angle{-85.954^\circ}$ A·s en 50 Hz, iguales a la fórmula; la energía de $d(t)$ en 1 Ω, $I_m^2\tau/2 = 4.5 \times 10^6\,\text{A}^2\text{s}$, resulta igual en el tiempo y en la frecuencia.

*Libro: sección 18.3, ecuaciones (18.12)–(18.51), figuras 18.9–18.16, tablas 18.1 y 18.2, ejemplos 18.4–18.6, pp. 816–829.*

## 18.4 Aplicaciones en circuitos

### Fasores generalizados

La transformada de Fourier hace con una excitación cualquiera lo que el fasor hacía con una senoide.
Las ecuaciones de los elementos se transforman igual que en el capítulo 9, con impedancias que dependen de $\omega$:

$$
V(\omega) = Z(\omega)\,I(\omega),
\qquad
R \to R,
\qquad
L \to j\omega L,
\qquad
C \to \frac{1}{j\omega C}
\tag{18.52, 18.53}
$$

y todas las técnicas de los capítulos 2 a 4 (divisores, nodos, lazos, transformación de fuentes, Thevenin) valen sin cambios.
La **función de transferencia** es el cociente entre la transformada de la salida y la de la entrada, y la salida es su producto:

$$
H(\omega) = \frac{Y(\omega)}{X(\omega)},
\qquad
Y(\omega) = H(\omega)\,X(\omega)
\tag{18.54, 18.55}
$$

$H(\omega)$ es la $H(s)$ del capítulo 16 con $s = j\omega$, y es la transformada de la respuesta al impulso: con $x = \delta(t)$, $X = 1$ e $Y = H$ (18.56).
El procedimiento tiene cuatro pasos: transformar la excitación, pasar el circuito a $j\omega$, resolver $Y(\omega)$ con álgebra compleja y antitransformar, por lo general por fracciones parciales con $s$ en lugar de $j\omega$, como en el ejemplo 18.6.

El método tiene una limitación que conviene tener presente: la respuesta que entrega vale para todo $t$, desde $-\infty$, y supone que el circuito estaba en reposo antes de que llegara la excitación.
El método no admite condiciones iniciales.
Para una maniobra sobre un circuito con energía almacenada, se usa la transformada de Laplace (capítulo 16).

### Ejemplo 18.7 del libro: un *RC* con entrada exponencial

Un resistor de 2 Ω y un capacitor de 1 F (p. 830), en serie con una fuente $v_i(t) = 2e^{-3t}u(t)$ V; se pide la tensión del capacitor.

![Figura 18.18: una fuente de tensión vi(t) alimenta, a través de un resistor de 2 Ω, un capacitor de 1 F; la tensión de salida vo(t) se toma sobre el capacitor, con el + arriba.](img/cap18/fig-18-18.png)

*Planteo.*
La incógnita es la tensión del capacitor.
La entrada es nula hasta $t = 0$, así que el circuito está en reposo antes de ese instante: no hay condiciones iniciales, y la transformada de Fourier es suficiente.
Se siguen los cuatro pasos de la sección: transformar la entrada, llevar el circuito a $j\omega$, resolver $V_o(\omega)$ y antitransformar.

*Ecuaciones.*
La entrada se transforma con el par de la exponencial de encendido, con $a = 3$ y amplitud 2.
En el dominio de la frecuencia, el resistor y el capacitor, de impedancia $1/(j\omega \cdot 1)$, forman un divisor de tensión; al multiplicar numerador y denominador por $j\omega$,

$$
V_i(\omega) = \frac{2}{3 + j\omega},
\qquad
H(\omega) = \frac{1/j\omega}{2 + 1/j\omega} = \frac{1}{1 + j2\omega}
$$

La salida es el producto (18.55).
Al extraer el factor 2 de $1 + j2\omega = 2(0.5 + j\omega)$ quedan dos polos simples:

$$
V_o(\omega) = \frac{2}{(3 + j\omega)(1 + j2\omega)} = \frac{1}{(3 + j\omega)(0.5 + j\omega)} = \frac{A}{0.5 + j\omega} + \frac{B}{3 + j\omega}
$$

Con $s$ en lugar de $j\omega$, cada residuo se calcula como en el ejemplo 18.6:

$$
A = \left.\frac{1}{3 + s}\right|_{s = -0.5} = \frac{1}{2.5} = 0.4,
\qquad
B = \left.\frac{1}{0.5 + s}\right|_{s = -3} = \frac{1}{-2.5} = -0.4
$$

*Solución.*
Con la tabla 18.2, cada fracción es una exponencial de encendido:

$$
v_o(t) = 0.4\left(e^{-0.5t} - e^{-3t}\right)u(t)\ \text{V}
$$

La tensión parte de cero, como corresponde a un capacitor que estaba descargado, y vuelve a cero, porque la entrada se extingue.
Tiene un máximo donde $0.5e^{-0.5t} = 3e^{-3t}$, en $t = \ln 6/2.5 = 0.7167\,\text{s}$, con 0.2329 V.
La función de transferencia es un pasabajas con corte en 0.5 rad/s y la entrada tiene su propio corte en 3 rad/s: por eso, pasado el primer segundo, domina el término lento, el del circuito.
Por Parseval (sección 18.5), la energía de la entrada en 1 Ω es $\int_0^\infty 4e^{-6t}\,dt = 0.6667\,\text{J}$, y la de la salida, $2/21 = 0.0952\,\text{J}$, calculada igual en el tiempo y en la frecuencia: el filtro rechaza casi todo lo que la entrada tenía por encima de su corte.

*Verificación.*
En el tiempo, el circuito cumple la ecuación diferencial $RC\,v_o' + v_o = v_i$, que aquí es $2v_o' + v_o = 2e^{-3t}$ para $t > 0$.
Con la solución, $2v_o' = 0.4\left(-e^{-0.5t} + 6e^{-3t}\right)$; al sumarle $v_o$, los términos en $e^{-0.5t}$ se cancelan y queda $0.4 \cdot 5\,e^{-3t} = 2e^{-3t}$, la entrada.
La pendiente inicial, $v_o'(0^+) = 0.4(-0.5 + 3) = 1$ V/s, es la corriente inicial del resistor, $v_i(0^+)/R = 1$ A, dividida por $C = 1$ F.
Un análisis `.tran` en ngspice del mismo circuito, con la entrada como fuente comportamental `B1 1 0 V = 2*exp(-3*time)` y paso de 0.1 ms, da 0.22227 V a los 0.5 s, 0.22270 V a 1 s, 0.14616 V a 2 s, 0.054132 V a 4 s y el máximo, 0.23294 V, a los 0.7167 s, iguales a la fórmula en las cinco cifras.

??? example "Código del ejemplo 18.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap18/ejemplo_18_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_18_7.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_7.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_7.m"
        ```

### Ejemplo 18.8 del libro: una senoide, con la transformada

Una fuente de corriente $i_s = 10\,\text{sen}\,2t$ A (p. 831) alimenta un resistor de 2 Ω en paralelo con una rama de 4 Ω y 0.5 F; se pide la corriente $i_o$ de esa rama.

![Figura 18.20: una fuente de corriente is(t), con la flecha hacia arriba, alimenta en paralelo un resistor de 2 Ω y una rama formada por un resistor de 4 Ω en serie con un capacitor de 0.5 F; la corriente io(t) baja por esa rama.](img/cap18/fig-18-20.png)

*Planteo.*
La fuente es una senoide que existe desde $t = -\infty$, así que la respuesta es el régimen permanente senoidal, sin transitorio.
La incógnita $i_o$ es la corriente de la rama en serie de 4 Ω y 0.5 F, que está en paralelo con el resistor de 2 Ω: un divisor de corriente.

*Ecuaciones.*
La impedancia del capacitor es $1/(j\omega \cdot 0.5) = 2/j\omega$.
En el divisor, la corriente de una rama es la de la fuente por la impedancia de la otra rama, dividida por la suma de las dos; al multiplicar numerador y denominador por $j\omega/2$,

$$
H(\omega) = \frac{I_o}{I_s} = \frac{2}{2 + 4 + 2/j\omega} = \frac{j\omega}{1 + j3\omega}
$$

La fuente se transforma con el par del seno (18.14), y la salida es el producto de las dos, donde $j \cdot j = -1$ invierte el orden de los impulsos:

$$
I_s(\omega) = j10\pi\left[\delta(\omega + 2) - \delta(\omega - 2)\right],
\qquad
I_o(\omega) = \frac{10\pi\omega\left[\delta(\omega - 2) - \delta(\omega + 2)\right]}{1 + j3\omega}
$$

*Solución.*
El producto no figura en la tabla 18.2, así que se aplica la inversa (18.9) directamente.
Los impulsos seleccionan el valor del resto del integrando, $10\pi\omega\,e^{j\omega t}/(1 + j3\omega)$, en $\omega = 2$ y en $\omega = -2$; el segundo término lleva dos signos menos, el de su impulso y el de $\omega = -2$, que se compensan:

$$
i_o(t) = \frac{10\pi}{2\pi}\left[\frac{2}{1 + j6}\,e^{j2t} + \frac{2}{1 - j6}\,e^{-j2t}\right] = \frac{20}{6.083}\cos(2t - 80.54^\circ) = 3.288\cos(2t - 80.54^\circ)\ \text{A}
$$

porque $1 + j6 = 6.083\angle 80.54^\circ$ (el libro redondea la última cifra y escribe 6.082) y los dos términos son conjugados, de modo que su suma es el doble de la parte real del primero.

*Lectura fasorial.*
El mismo resultado se obtiene en dos líneas con fasores: $\mathbf{I}_s = 10\angle{-90^\circ}$ A (seno como coseno atrasado 90°), $H(j2) = j2/(1 + j6) = 0.3288\angle 9.46^\circ$ e $\mathbf{I}_o = 3.288\angle{-80.54^\circ}$ A.
Con una senoide, la transformada de Fourier *es* el análisis fasorial: los dos impulsos seleccionan $H$ en $\pm\omega_0$ y la inversa reconstruye la senoide.
Lo que la transformada agrega es que el mismo procedimiento sirve cuando la entrada no es una senoide.

*Verificación.*
Un análisis `.ac` en ngspice a $f = 1/\pi = 0.31831\,\text{Hz}$, con la fuente `AC 10 -90`, da 3.28798 A y $-80.538^\circ$ en la rama de 4 Ω.
El balance de potencia cierra: la fuente entrega 67.57 W, de los que 45.95 W van al resistor de 2 Ω y 21.62 W ($\tfrac12 \cdot 3.288^2 \cdot 4$) al de 4 Ω.
La potencia reactiva de la fuente, $-5.41$ var, es la del capacitor, cuya reactancia a 2 rad/s es $1/(2 \cdot 0.5) = 1\,\Omega$: $-\tfrac12 \cdot 3.288^2 \cdot 1$ var.

??? example "Código del ejemplo 18.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap18/ejemplo_18_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_18_8.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_8.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_8.m"
        ```

### Problemas de práctica 18.7 y 18.8

- Problema de práctica 18.7: el *RL* de 1 H y 4 Ω tiene $H = 4/(4 + j\omega)$, y la entrada $2\,\text{sgn}(t) = -2 + 4u(t)$ existe desde $t = -\infty$: la salida está en $-2$ V antes de 0 (la constante pasa entera, $H(0) = 1$) y sube con $\tau = 0.25$ s hacia $+2$ V, $v_o = -2 + 4(1 - e^{-4t})u(t)$ V; una condición «inicial» de $-2$ V que la transformada de Fourier obtiene sin que se la especifique, porque la entrada existe en todo instante anterior.
- Problema de práctica 18.8: $i_o$ es la corriente del resistor de 10 Ω, en paralelo con la rama de 2 H y 6 Ω, que a 4 rad/s vale $6 + j8 = 10\angle 53.13^\circ\,\Omega$; el divisor de corriente da $\mathbf{I}_o = 20 \cdot 10\angle 53.13^\circ/(16 + j8) = 11.18\angle 26.57^\circ$ A (un `.ac` en ngspice da 11.1803 A y $26.565^\circ$).

!!! warning "Errata del libro"
    Problema de práctica 18.8, p. 831, da como respuesta $11.8\cos(4t + 26.57^\circ)$ A; debe decir $11.18\cos(4t + 26.57^\circ)$ A, porque $|\mathbf{I}_o| = 20 \cdot |6 + j8|/|16 + j8| = 200/17.889 = 11.18$ A; el ángulo impreso es el correcto.

*Libro: sección 18.4, ecuaciones (18.52)–(18.56), figuras 18.17–18.21, ejemplos 18.7 y 18.8, pp. 829–831.*

## 18.5 Teorema de Parseval

### Energía en el tiempo y en la frecuencia

La energía que una señal entrega a una carga es la integral de la potencia, $W = \int p\,dt$ (18.57).
Para comparar señales de tensión y de corriente con una misma referencia, el libro usa una resistencia de 1 Ω, donde $p = f^2$ (18.58).
El **teorema de Parseval** dice que esa energía se puede calcular igual en el dominio de la frecuencia:

$$
W_{1\Omega} = \int_{-\infty}^{\infty} f^2(t)\,dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} |F(\omega)|^2\,d\omega
\tag{18.59}
$$

La demostración tiene tres pasos (18.60)–(18.63).
Primero se escribe $f^2 = f \cdot f$ y se reemplaza uno de los dos factores por la inversa (18.9):

$$
W_{1\Omega} = \int_{-\infty}^{\infty} f(t)\left[\frac{1}{2\pi}\int_{-\infty}^{\infty} F(\omega)\,e^{j\omega t}\,d\omega\right]dt
$$

Después se cambia el orden de integración, de modo que la integral sobre $t$ quede en el interior:

$$
W_{1\Omega} = \frac{1}{2\pi}\int_{-\infty}^{\infty} F(\omega)\left[\int_{-\infty}^{\infty} f(t)\,e^{j\omega t}\,dt\right]d\omega
$$

El corchete es la definición (18.8) con $-\omega$ en lugar de $\omega$, es decir $F(-\omega)$, que para una señal real es $F^*(\omega)$.
Por último, el producto de un número complejo por su conjugado es el cuadrado de su módulo, $F(\omega)F^*(\omega) = |F(\omega)|^2$, y resulta (18.59).
El teorema, en esta forma, vale para señales reales de energía finita; una senoide eterna o un escalón, de energía infinita, quedan fuera.
Como $|F|^2$ es par para una señal real, bastan las frecuencias positivas, y la energía en una banda $\omega_1 < \omega < \omega_2$ (más su imagen negativa) es

$$
W_{1\Omega} = \frac{1}{\pi}\int_0^{\infty} |F(\omega)|^2\,d\omega,
\qquad
W_{\omega_1,\omega_2} = \frac{1}{\pi}\int_{\omega_1}^{\omega_2} |F(\omega)|^2\,d\omega
\tag{18.64, 18.65}
$$

El libro lo dice con una nota al margen: «De hecho, $|F(\omega)|^2$ es a veces conocida como la densidad espectral de energía de la señal $f(t)$» (p. 832).
Con la frecuencia en hertz, $d\omega = 2\pi\,df$ y $W = \int_{-\infty}^{\infty}|F|^2\,df$: en 1 Ω, $|F|^2$ son joules por hertz, y la densidad en las frecuencias positivas es $2|F|^2$.

La diferencia con el teorema de Parseval del capítulo 17 es conceptual.
Allí la señal era periódica, tenía energía infinita y lo que se repartía en las armónicas era la **potencia**, concentrada en líneas.
Aquí la señal tiene energía finita, y esa **energía** se reparte en una banda continua; ninguna frecuencia aislada lleva energía.

### Ejemplo 18.9 del libro: la energía disipada en un resistor de 10 Ω

La tensión de un resistor de 10 Ω es $v(t) = 5e^{-3t}u(t)$ V; se pide la energía total que disipa, calculada en el tiempo y en la frecuencia (pp. 833–834).
El ejemplo no tiene figura.

*Planteo.*
El teorema de Parseval está escrito para 1 Ω.
Con otra resistencia hay que volver a la potencia: una tensión $v$ sobre un resistor $R$ disipa $p = v^2/R$, de modo que la energía es la de 1 Ω dividida por $R$,

$$
W = \frac{1}{R}\int_{-\infty}^{\infty} v^2(t)\,dt = \frac{W_{1\Omega}}{R}
$$

Para una corriente sería $p = i^2R$ y la energía de 1 Ω se multiplicaría por $R$.
La tensión es nula antes de $t = 0$, así que la integral en el tiempo empieza en 0.

*Ecuaciones.*
En el tiempo, $v^2 = 25e^{-6t}$.
En la frecuencia, por el par del ejemplo 18.3 con $a = 3$ y amplitud 5,

$$
V(\omega) = \frac{5}{3 + j\omega},
\qquad
\lvert V(\omega)\rvert^2 = \frac{25}{9 + \omega^2}
$$

y con (18.64), cuya primitiva es un arco tangente, $\int d\omega/(9 + \omega^2) = \tfrac13\arctan(\omega/3)$.

*Solución.*

$$
W = \frac{1}{10}\int_0^{\infty} 25e^{-6t}\,dt = \frac{25}{10}\cdot\frac16 = 0.4167\ \text{J}
$$

$$
W = \frac{1}{10\pi}\int_0^{\infty}\frac{25\,d\omega}{9 + \omega^2} = \frac{25}{10\pi}\cdot\frac13\cdot\frac{\pi}{2} = \frac{25}{60} = 0.4167\ \text{J}
$$

Los dos dominios dan el mismo valor, $25/60$ J.

*Verificación.*
Por la corriente: $i = v/R = 0.5e^{-3t}$ A, y $W = R\int i^2\,dt = 10 \cdot 0.25/6 = 0.4167$ J.
Otra lectura: la potencia inicial es $5^2/10 = 2.5$ W y decae con una constante de tiempo de $1/6$ s, la mitad de la de la tensión; el área bajo esa exponencial es $2.5/6 = 0.4167$ J.
Las dos integrales, calculadas con `quad`, coinciden en todas las cifras impresas.

??? example "Código del ejemplo 18.9"

    === "Python"

        ```python title="ejemplo_18_9.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_9.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_9.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 18.9, pp. 833–834, calcula $W_{10\Omega} = 10\int f^2(t)\,dt = 41.67$ J para la tensión $v(t) = 5e^{-3t}u(t)$ V del resistor de 10 Ω; debe decir $W = \tfrac{1}{10}\int v^2(t)\,dt = 0.4167$ J, porque una tensión $v$ sobre un resistor $R$ disipa la potencia $v^2/R$, y el factor $R$ corresponde a una corriente: 41.67 J es la energía de una corriente de $5e^{-3t}u(t)$ A en 10 Ω.

### Ejemplo 18.10 del libro: la energía en una banda

La tensión $v(t) = e^{-2t}u(t)$ está aplicada a 1 Ω (pp. 834–835); se pide qué fracción de la energía está en $-10 < \omega < 10$ rad/s.
El ejemplo no tiene figura.

*Planteo.*
La energía total se puede calcular en cualquiera de los dos dominios, pero la de una banda sólo en la frecuencia, con (18.65).
La banda $-10 < \omega < 10$ es simétrica: como $|F|^2$ es par, basta integrar de 0 a 10 con el factor $1/\pi$ de (18.64), que ya cuenta la mitad negativa.

*Ecuaciones.*
Por el par del ejemplo 18.3 con $a = 2$,

$$
F(\omega) = \frac{1}{2 + j\omega},
\qquad
\lvert F(\omega)\rvert^2 = \frac{1}{4 + \omega^2},
\qquad
\int\frac{d\omega}{4 + \omega^2} = \frac12\arctan\frac{\omega}{2}
$$

*Solución.*
Las integrales de (18.64) y (18.65), con el arco tangente en radianes ($\arctan 5 = 78.69^\circ = 1.3734$ rad):

$$
W_{1\Omega} = \frac1\pi\int_0^\infty\frac{d\omega}{4 + \omega^2} = \frac{1}{2\pi}\cdot\frac\pi2 = 0.25\,\text{J},
\qquad
W_{\lvert\omega\rvert < 10} = \frac{1}{2\pi}\arctan 5 = \frac{1.3734}{2\pi} = 0.2186\,\text{J}
$$

La fracción es $0.2186/0.25 = 87.4\,\%$; el 12.6 % restante está por encima de 10 rad/s.

*Otra forma de verlo.*
Para cualquier $e^{-at}u(t)$ la fracción de la energía por debajo de $\omega_b$ es $(2/\pi)\arctan(\omega_b/a)$: depende sólo del cociente entre la banda y la frecuencia de corte de la señal.
Aquí $\omega_b/a = 5$; la misma fórmula, con $\omega_b\tau$ en lugar de $\omega_b/a$, es la que se usó para la componente de cd de la falla en la sección 18.3.
Con $\omega_b = a$ la fracción es $(2/\pi)(\pi/4) = 1/2$: la mitad de la energía de una exponencial de encendido está por debajo de su frecuencia de corte, aquí 2 rad/s.

*Verificación.*
En el tiempo, la energía total es $\int_0^\infty e^{-4t}\,dt = 0.25$ J, igual que en la frecuencia.
La integral de la banda, calculada con `quad` entre 0 y 10 rad/s, da 0.21858 J, y $(2/\pi)\arctan 5 = 0.8743$.

??? example "Código del ejemplo 18.10"

    === "Python"

        ```python title="ejemplo_18_10.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_10.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_10.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 18.10, p. 834, escribe $\tfrac12\tan^{1}\tfrac{\omega}{2}$ como primitiva en la integral de la banda de 0 a 10 rad/s; debe decir $\tfrac12\tan^{-1}\tfrac{\omega}{2}$, porque la primitiva de $1/(4 + \omega^2)$ es el arco tangente, como en la integral de la energía total del mismo ejemplo y en la línea siguiente, que evalúa $\tan^{-1}5$.

### Problemas de práctica 18.9 y 18.10

- Problema de práctica 18.9: $i = 10e^{-2|t|}$ en 1 Ω da $100 \cdot 2/4 = 50$ J en el tiempo, y con $|F|^2 = 1600/(4 + \omega^2)^2$, también 50 J en la frecuencia.
- Problema de práctica 18.10: para $i = e^{-t}u(t)$ la fracción en $|\omega| < 4$ es $(2/\pi)\arctan 4 = 84.4\,\%$; el resistor de 2 Ω cambia la energía (1 J en lugar de 0.5 J) pero no la fracción.

Las integrales de los dos dominios se comprobaron con `quad`: coinciden en todas las cifras impresas.

### Ejemplo: la energía de una corriente de falla, en el tiempo y en la frecuencia

Ejemplo original, con los datos supuestos de la sección 18.3: la corriente de falla con componente de cd máxima, $i(t) = I_m(e^{-t/\tau} - \cos\omega_1t)$, con $I_m = 14.142$ kA y $\tau = 45$ ms, en el circuito por fase del esquema de la sección 18.3.
El interruptor la corta en el primer cero de corriente después de cinco ciclos, en $t_c = 104.689$ ms (se obtiene resolviendo $e^{-t/\tau} = \cos\omega_1t$ cerca de 105 ms), y desde ahí la corriente es nula.
La **integral de Joule** $\int i^2\,dt$, la energía por ohm de resistencia, es la magnitud que calienta los conductores durante la falla.

- a) Calcular $\int_0^{t_c} i^2\,dt$ en el tiempo y compararla con la de una corriente simétrica de 10 kA eficaces durante el mismo tiempo.
- b) Escribir la transformada de la corriente y repetir el cálculo con el teorema de Parseval.
- c) Repartir la energía en bandas de frecuencia y relacionar el reparto con las dos componentes de la corriente.

*a) En el tiempo.*
El cuadrado tiene tres términos, y los tres se integran en forma cerrada entre 0 y $t_c$:

| Término | Expresión | Valor |
|:--|:--|:--|
| cd | $I_m^2\,\dfrac{\tau}{2}\left(1 - e^{-2t_c/\tau}\right)$ | $4.457 \times 10^6\,\text{A}^2\text{s}$ |
| ca | $I_m^2\left(\dfrac{t_c}{2} + \dfrac{\text{sen}\,2\omega_1t_c}{4\omega_1}\right)$ | $10.500 \times 10^6\,\text{A}^2\text{s}$ |
| cruzado | $-2I_m^2\displaystyle\int_0^{t_c}e^{-t/\tau}\cos\omega_1t\,dt$ | $-0.212 \times 10^6\,\text{A}^2\text{s}$ |
| total | | $14.745 \times 10^6\,\text{A}^2\text{s}$ |

Una corriente simétrica de 10 kA eficaces durante el mismo $t_c$ daría $10^8 \cdot 0.104689 = 10.469 \times 10^6\,\text{A}^2\text{s}$: la asimetría agrega un 41 % a la energía que calienta los conductores, casi todo por el término de cd.

*b) En la frecuencia.*
En el intervalo $0 \le t \le t_c$ la corriente es una suma de tres exponenciales, $I_m[e^{p_0t} - \tfrac12e^{p_1t} - \tfrac12e^{p_2t}]$, con $p_0 = -1/\tau$ y $p_{1,2} = \pm j\omega_1$.
Cada una, cortada en $t_c$, tiene una transformada de la misma forma:

$$
\int_0^{t_c} e^{pt}\,e^{-j\omega t}\,dt = \frac{1 - e^{(p - j\omega)t_c}}{j\omega - p}
$$

así que $I(\omega)$ es la suma de tres términos como ése, con pesos $I_m$, $-I_m/2$ y $-I_m/2$.
Integrando numéricamente $(1/\pi)\int_0^\infty|I(\omega)|^2\,d\omega$ se obtiene $14.745 \times 10^6\,\text{A}^2\text{s}$, el mismo valor que en el tiempo: con `quad`, en tramos cortados en 25, 50, 75 y 1000 Hz, la diferencia relativa con la forma cerrada es de $9 \times 10^{-14}$.

*c) Dónde está la energía.*
La densidad espectral en las frecuencias positivas, $2|I(f)|^2$, tiene dos zonas bien separadas:

| Banda | Energía | Fracción |
|:--|:--|:--|
| 0 a 25 Hz | $4.280 \times 10^6\,\text{A}^2\text{s}$ | 29.0 % |
| 25 a 75 Hz | $10.416 \times 10^6\,\text{A}^2\text{s}$ | 70.6 % |
| 75 a 1000 Hz | $0.049 \times 10^6\,\text{A}^2\text{s}$ | 0.33 % |
| más de 1 kHz | 8 A²s | $6 \times 10^{-7}$ |

La banda baja es, casi entera, la componente de cd (su energía sola es el 30 % del total); la banda de 50 Hz, la componente de ca.
Esa banda no es un impulso, porque la corriente dura sólo $t_c$: la ventana de 105 ms convoluciona el impulso de 50 Hz con una senc de ancho $2/t_c \approx 19$ Hz entre ceros (propiedad (18.47)), y el pico de la densidad, $1.094 \times 10^6\,\text{A}^2\text{s/Hz}$, queda en 49.43 Hz.
Cuanto más rápido despeja el interruptor, más ancho es ese lóbulo y más se mezcla con la cd.

![Gráfica propia de la densidad espectral de energía de la corriente de falla despejada a los 104.7 ms, entre 0 y 150 Hz. Una zona sombreada de 0 a 25 Hz, que parte de unos 560 mil A²s/Hz en 0 Hz y decae con pequeñas ondulaciones, lleva el 29.0 % de la energía; otra de 25 a 75 Hz, con un lóbulo principal entre unos 40 y 60 Hz y su máximo de 1094 mil A²s/Hz en 49.43 Hz, lleva el 70.6 %; por encima de 75 Hz la densidad es casi nula.](img/cap18/grafica-energia-falla.png)

*Verificación.*
Las tres partes de la integral en el tiempo, sumadas, coinciden con `quad` sobre $i^2$; la transformada en forma cerrada coincide con la integral numérica de (18.8) en 0.7, 100 y 317 rad/s.
Un análisis `.tran` en ngspice del circuito *RL* de la falla (fuente `SIN(0 10777.755 50 0 0 -4.0461)`, 0.053773 Ω y 2.419801 mH, paso de 0.5 µs), con `meas integ` del cuadrado de la corriente hasta $t_c$, da $1.47450 \times 10^7\,\text{A}^2\text{s}$ y el pico de 25.489 kA a los 9.819 ms.

*Interpretación.*
En una red de potencia la energía de una falla interesa por sus efectos térmicos: la capacidad de corta duración de un cable o de un equipo se da como una corriente admisible durante un tiempo, que es una forma de fijar una integral de Joule.
El reparto en frecuencia muestra además qué parte de esa energía recibe cada instrumento: el filtro de 50 Hz de un relé o de una PMU deja pasar la banda de 50 Hz, pero la cola de la cd se extiende hasta esa banda, y el ejemplo de la DFT de un ciclo, en la sección 18.7.2, mide cuánto error produce.

*Libro: sección 18.5, ecuaciones (18.57)–(18.65), ejemplos 18.9 y 18.10, pp. 832–835.*

## 18.6 Comparación de las transformadas de Fourier y de Laplace

Las dos transformadas son tan similares que conviene precisar en qué se diferencian:

| | Laplace (capítulo 15) | Fourier |
|:--|:--|:--|
| Intervalo de integración | de $0^-$ a $\infty$: unilateral | de $-\infty$ a $\infty$ |
| Variable | $s = \sigma + j\omega$, en una región del plano | sólo el eje $j\omega$ |
| Condiciones iniciales | entran en la transformada de la derivada | no se pueden incluir |
| Señales que crecen ($t\,u(t)$, $e^{at}u(t)$) | tienen transformada | no la tienen |
| Señales de doble lado ($e^{-a\lvert t\rvert}$, $\text{sgn}\,t$) | no las representa | sí |
| Uso típico | transitorios, maniobras, estabilidad | espectros, energía, filtros, medición |

La relación entre las dos es una sustitución.
Si $f(t) = 0$ para $t < 0$ y $f$ es absolutamente integrable,

$$
F(\omega) = F(s)\big|_{s = j\omega}
\tag{18.66}
$$

La condición equivale a que todos los polos de $F(s)$ estén en el semiplano izquierdo: entonces el eje $j\omega$ está dentro de la región de convergencia y la transformada de Fourier es la de Laplace leída sobre ese eje.
Cuando hay polos **sobre** el eje, la sustitución falla, y lo que falta es un impulso:

- el escalón tiene $1/s$ en Laplace, pero $\pi\delta(\omega) + 1/j\omega$ en Fourier;
- el coseno que empieza en $t = 0$ tiene $s/(s^2 + a^2)$ en Laplace, y en Fourier, por la propiedad de modulación aplicada a $u(t)$, $\tfrac{\pi}{2}[\delta(\omega - a) + \delta(\omega + a)] + j\omega/(a^2 - \omega^2)$.

El segundo caso se obtiene de (18.27) con $f(t) = u(t)$ y (18.36):

$$
\mathcal{F}[\cos at\;u(t)] = \tfrac12\left[U(\omega - a) + U(\omega + a)\right] = \frac{\pi}{2}\left[\delta(\omega - a) + \delta(\omega + a)\right] + \frac{1}{2j}\left[\frac{1}{\omega - a} + \frac{1}{\omega + a}\right]
$$

y el último corchete, reducido a común denominador, es $2\omega/(\omega^2 - a^2)$, lo que da $j\omega/(a^2 - \omega^2)$: la sustitución $s = j\omega$ en $s/(s^2 + a^2)$ da ese mismo término, pero omite los dos impulsos.

Con polos a la derecha, como en $e^{at}u(t)$, la transformada de Fourier no existe.
Cuando la condición se cumple, en cambio, la sustitución es directa: la exponencial de encendido tiene $1/(s + a)$ en Laplace y $1/(a + j\omega)$ en Fourier (ejemplo 18.3), y por eso en los ejemplos 18.6 y 18.7 se pudo escribir $s$ en lugar de $j\omega$ durante las fracciones parciales.

En los estudios de una red se usan las dos.
La transformada de Laplace es la herramienta de las maniobras (capítulos 15 y 16): la corriente previa a una falla o la carga atrapada en un banco son condiciones iniciales.
La de Fourier es la herramienta de la medición y del contenido espectral: lo que un relé o un analizador hacen con esas mismas corrientes una vez muestreadas.

*Libro: sección 18.6, ecuación (18.66), p. 835.*

## 18.7 Aplicaciones

El libro elige dos aplicaciones de comunicaciones: la modulación de amplitud y el muestreo.
Las dos tienen su versión en las redes de potencia: la primera describe una tensión cuya amplitud oscila; la segunda es el principio de todo instrumento digital.

### 18.7.1 Modulación de amplitud

Transmitir por radio una señal de audio, de 50 Hz a 20 kHz, exigiría antenas de gran tamaño; se la transmite montada sobre una **portadora** de alta frecuencia.
La definición del libro es directa: «La modulación de amplitud (AM) es un proceso mediante el cual la amplitud de la portadora se controla por la señal modulante» (p. 836).
Con la portadora $c(t) = V_c\cos\omega_ct$ y la señal modulante $m(t)$, con $\omega_c \gg$ las frecuencias de $m$, la señal de AM es

$$
f(t) = V_c\,[1 + m(t)]\cos\omega_ct
\tag{18.67}
$$

La propiedad de modulación (18.27) da su espectro sin cálculo:

$$
F(\omega) = \pi V_c\left[\delta(\omega - \omega_c) + \delta(\omega + \omega_c)\right] + \frac{V_c}{2}\left[M(\omega - \omega_c) + M(\omega + \omega_c)\right]
\tag{18.68}
$$

La portadora queda como dos impulsos, y el espectro de $m(t)$ aparece copiado a cada lado de ella.
Con una modulante senoidal, $m = V_m\cos\omega_mt$, son tres líneas: la portadora en $\omega_c$, la **banda lateral inferior** en $\omega_c - \omega_m$ y la **banda lateral superior** en $\omega_c + \omega_m$ (figuras 18.22 y 18.23).
Con una modulante real, limitada a una frecuencia máxima $f_u$, cada banda lateral ocupa $f_u$ hertz y la señal entera ocupa $2f_u$ (figura 18.24): dos emisoras con portadoras más cercanas que $2f_u$ se superponen.
El receptor recupera $m(t)$ por **demodulación**.

!!! warning "Errata del libro"
    Sección 18.7.1, p. 836, dice que la senoide de frecuencia $\omega_c - \omega_m$ «se conoce como banda lateral»; debe decir banda lateral inferior, porque la de $\omega_c + \omega_m$ es la superior y la figura 18.23 rotula «Banda lateral inferior» la línea de $\omega_c - \omega_m$.

!!! warning "Errata del libro"
    Sección 18.7.1, p. 836, remite a «el ejemplo 18.1 o la tabla 18.1» para la transformada de la función coseno; debe decir tabla 18.2, porque la tabla 18.1 reúne las propiedades y el par de $\cos\omega_0t$ está en la tabla 18.2, la de los pares de transformadas.

### Ejemplo 18.11 del libro: las bandas laterales de una música

Una señal de música con componentes de 15 Hz a 30 kHz modula en amplitud una portadora de 1.2 MHz; se pide el intervalo de frecuencias de cada banda lateral (p. 838).
El ejemplo no tiene figura; la 18.24 de la sección dibuja el mismo caso, con la diferencia de que allí el espectro de la modulante empieza en 0.

![Figura 18.24: a) el espectro de amplitud |M(ω)| de una modulante limitada en banda, un arco que va de 0 a su frecuencia máxima, rotulada ωm; b) el espectro |F(ω)| de la señal de AM: la portadora, una línea en ωc, con una copia del arco a cada lado, de ωc − ωm a ωc y de ωc a ωc + ωm.](img/cap18/fig-18-24.png)

*Planteo.*
Por (18.68), el espectro de la modulante aparece copiado a cada lado de la portadora.
Para una componente de frecuencia $f_m$ es la identidad del producto de cosenos:

$$
\cos\omega_mt\,\cos\omega_ct = \tfrac12\cos(\omega_c - \omega_m)t + \tfrac12\cos(\omega_c + \omega_m)t
$$

Cada componente de la música, de frecuencia $f_m$, produce una línea en $f_c - f_m$ y otra en $f_c + f_m$.
Los bordes de cada banda corresponden, entonces, a las componentes extremas de la música, 15 Hz y 30 kHz.

*Ecuaciones.*
La banda lateral inferior va de $f_c - f_{\max}$ a $f_c - f_{\min}$, y la superior, de $f_c + f_{\min}$ a $f_c + f_{\max}$, con $f_c = 1\,200\,000$ Hz, $f_{\min} = 15$ Hz y $f_{\max} = 30\,000$ Hz.
En la banda inferior el orden se invierte: la componente más aguda de la música queda en la frecuencia más baja.

*Solución.*

| Banda lateral | Desde | Hasta |
|:--|:--|:--|
| Inferior | $1\,200\,000 - 30\,000 = 1\,170\,000$ Hz | $1\,200\,000 - 15 = 1\,199\,985$ Hz |
| Superior | $1\,200\,000 + 15 = 1\,200\,015$ Hz | $1\,200\,000 + 30\,000 = 1\,230\,000$ Hz |

Entre 1 199 985 y 1 200 015 Hz sólo está la portadora, porque la música no tiene componentes por debajo de 15 Hz.

*Verificación.*
Cada banda tiene el ancho de la música, $30\,000 - 15 = 29\,985$ Hz.
Las dos bandas y el intervalo de 30 Hz que rodea a la portadora suman $2 \cdot 29\,985 + 30 = 60\,000$ Hz, que es $2f_{\max}$: el ancho total de una señal de AM es el doble de la frecuencia más alta de la modulante, como en la figura 18.24.

??? example "Código del ejemplo 18.11"

    === "Python"

        ```python title="ejemplo_18_11.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_11.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_11.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 18.11, p. 838, escribe «1 200 000 − 30 000 Hz − 1 170 000 Hz» y, del mismo modo, las dos líneas siguientes; debe decir «= 1 170 000 Hz», «= 1 199 985 Hz» y «= 1 200 015 Hz», porque el segundo signo es el resultado de la operación, como en la cuarta línea, que sí dice «= 1 230 000 Hz»; leído como resta, cada línea daría 0 Hz.

El problema de práctica 18.11 es el caso de un solo tono: una portadora de 2 MHz modulada por un tono de 4 kHz tiene tres líneas, en 1 996 000, 2 000 000 y 2 004 000 Hz.

### La modulación de amplitud en la red

La misma propiedad describe una tensión o una corriente de 50 Hz cuya amplitud oscila, por ejemplo durante una oscilación electromecánica entre generadores.
Con los datos supuestos $v(t) = V_m[1 + 0.1\cos(2\pi \cdot 1\,t)]\cos\omega_1t$ (una oscilación del 10 % a 1 Hz), el espectro tiene la línea de 50 Hz y dos laterales de amplitud $0.05\,V_m$ en 49 y 51 Hz.
Un instrumento que deba seguir la oscilación tiene que dejar pasar esas laterales: una ventana de un ciclo (sección 18.7.2) tiene en $50 \pm 1$ Hz una ganancia de $\text{senc}(\pi \cdot 1 \cdot 0.02) = 0.99934$ y la sigue casi sin error; una de diez ciclos, de 200 ms, tiene 0.93549 y atenúa la oscilación un 6.5 %.
Es el compromiso habitual entre rechazar las componentes no deseadas y seguir los cambios rápidos, visto desde el espectro.
La FFT de un segundo de la señal da las tres líneas exactas (1, 0.05 y 0.05 relativas).

### 18.7.2 Muestreo

Un sistema digital no procesa la señal entera sino sus valores en instantes separados por el **intervalo de muestreo** $T_s$; la **frecuencia de muestreo** es $f_s = 1/T_s$.
El libro modela el muestreo como el producto de la señal por un tren de impulsos (figura 18.25):

$$
g_s(t) = g(t)\sum_{n=-\infty}^{\infty}\delta(t - nT_s) = \sum_{n=-\infty}^{\infty} g(nT_s)\,\delta(t - nT_s)
\tag{18.69}
$$

![Figura 18.25: a) una señal continua g(t) que oscila suavemente; b) un tren de impulsos unitarios δ(t − nTs) en −Ts, 0, Ts, 2Ts, 3Ts y siguientes; c) la señal muestreada, una serie de impulsos cuyas alturas son los valores de g en esos instantes. El eje vertical de c) está rotulado g(t) en el libro; es la señal muestreada gs(t).](img/cap18/fig-18-25.png)

!!! warning "Errata del libro"
    Figura 18.25, p. 838, rotula $g(t)$ el eje vertical de la parte c); debe decir $g_s(t)$, porque esa parte es la señal muestreada, que el texto y (18.69) llaman $g_s(t)$, mientras que $g(t)$ es la señal continua de la parte a).

Su transformada es una suma de exponenciales, una por muestra (18.70), y una identidad que el libro no demuestra (18.71) la convierte en una suma de copias del espectro original:

$$
G_s(\omega) = \sum_{n=-\infty}^{\infty} g(nT_s)\,e^{-jn\omega T_s} = \frac{1}{T_s}\sum_{n=-\infty}^{\infty} G(\omega + n\omega_s),
\qquad
\omega_s = \frac{2\pi}{T_s}
\tag{18.70–18.72}
$$

La identidad se puede justificar con las propiedades de la sección 18.3: el tren de impulsos es periódico, su serie de Fourier tiene todos los coeficientes iguales a $1/T_s$, y cada término $e^{jn\omega_st}/T_s$, al multiplicar a $g(t)$, corre su espectro a $n\omega_s$.
Con una gaussiana $g = e^{-t^2}$ y $T_s = 0.7$ s, las dos sumas de (18.71) coinciden en las doce cifras en $\omega = 0$, 1.3 y 4 rad/s.

La lectura de (18.72) contiene el teorema del muestreo.
Muestrear **repite** el espectro cada $f_s$ hertz.
Si la señal no tiene componentes por encima de $W$ hertz y $f_s - W > W$, las copias no se superponen, y un filtro pasabajas recupera la original.
Si se superponen, una componente de frecuencia $f$ cae, en la copia corrida, en $|f - kf_s|$, y se vuelve indistinguible de una componente real de esa frecuencia: es el **aliasing** (en español, solapamiento).
El libro lo enuncia en un recuadro, que con la corrección de la errata de abajo dice: una señal limitada en banda, sin componentes por encima de $W$ hertz, se recupera por completo de muestras tomadas a $2W$ muestras por segundo o más:

$$
f_s = \frac{1}{T_s} \ge 2W
\tag{18.73}
$$

La frecuencia mínima, $f_s = 2W$, es la **frecuencia** o **razón de Nyquist**, y $1/f_s$ es el **intervalo de Nyquist**.
El capítulo 17 llegó al mismo teorema contando incógnitas: una señal periódica con $N$ armónicas queda determinada por $2N + 1$ valores en un período.

!!! warning "Errata del libro"
    Recuadro del teorema del muestreo, p. 839, dice que la señal se recupera con muestras tomadas «con una frecuencia al menos dos veces superior que 2 W muestras por segundo»; debe decir al menos 2W muestras por segundo, porque el propio libro escribe a continuación $f_s \ge 2W$ (18.73) y el ejemplo 18.12 usa $2W = 10$ kHz como mínimo; la frase impresa exigiría $4W$.

### Ejemplo 18.12 del libro: muestrear una señal telefónica

Una señal telefónica con frecuencia de corte de 5 kHz se muestrea un 60 % por encima de la frecuencia mínima admisible; se pide la frecuencia de muestreo (p. 839).
El ejemplo no tiene figura.

*Planteo.*
La frecuencia de corte es la frecuencia más alta de la señal, $W = 5$ kHz.
La mínima frecuencia de muestreo es la razón de Nyquist, $2W$, por (18.73), y «un 60 % por encima» significa multiplicarla por 1.6.

*Ecuaciones.*

$$
f_{s,\min} = 2W,
\qquad
f_s = 1.60 \cdot 2W,
\qquad
T_s = \frac{1}{f_s}
$$

*Solución.*
La razón de Nyquist es $2 \cdot 5 = 10$ kHz y la frecuencia de muestreo, $1.6 \cdot 10 = 16$ kHz.
El intervalo de muestreo es $T_s = 1/16\,000 = 62.5\,\mu$s, frente a los $100\,\mu$s del intervalo de Nyquist: 3.2 muestras por período de la componente más alta, en lugar de 2.

*Verificación.*
Con (18.72), el espectro de la señal muestreada tiene una copia del original alrededor de cada múltiplo de $f_s$.
La original ocupa de 0 a 5 kHz y la primera copia, centrada en 16 kHz, de $16 - 5 = 11$ a 21 kHz: no se superponen, y entre ellas queda una banda libre de $f_s - 2W = 6$ kHz.
A la razón de Nyquist exacta esa banda sería nula y la recuperación exigiría un filtro ideal, con un corte abrupto en 5 kHz; el margen es lo que permite usar un filtro real, cuya transición de la banda de paso a la de rechazo ocupa un intervalo de frecuencias.

??? example "Código del ejemplo 18.12"

    === "Python"

        ```python title="ejemplo_18_12.py"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_18_12.m"
        --8<-- "src/course/apuntes/cap18/ejemplo_18_12.m"
        ```

El problema de práctica 18.12 aplica la misma desigualdad: un audio limitado a 12.5 kHz necesita $f_s \ge 25$ kHz, es decir $T_s \le 40\,\mu$s; los 8 bits por muestra no intervienen, porque fijan la resolución de cada valor, no cada cuánto se toma.

### El muestreo en la medición de la red

Los relés digitales, las PMU y los analizadores de calidad de energía muestrean tensiones y corrientes, típicamente con un número entero $N$ de muestras por ciclo de la fundamental, y de esas muestras calculan fasores, armónicas y potencias.
Las cifras concretas dependen del equipo y de su norma; la PMU supuesta del capítulo 14 usa $N = 48$, $f_s = 2400$ Hz.
El teorema de Nyquist dice qué no puede hacer el muestreo; los dos ejemplos que siguen muestran qué ocurre cuando no se lo respeta y cómo, aun respetándolo, una ventana corta deja pasar la componente de cd.

### Ejemplo: muestreo de una tensión con armónicas

Ejemplo original, con datos supuestos.
La tensión de fase de la barra de 13.2 kV tiene una fundamental de 7621 V eficaces a $30^\circ$ y tres armónicas, dadas como fracción de la fundamental: la 5.ª, de 4 % a $-60^\circ$; la 7.ª, de 3 % a $110^\circ$; y la 25.ª, de 2 % a $75^\circ$ (1250 Hz, como la que puede producir un convertidor).
El fasor de la fundamental se calcula con la DFT de un ciclo, que se explica en detalle más abajo.

- a) Con $N = 48$ muestras por ciclo ($f_s = 2400$ Hz, la PMU del capítulo 14), decir dónde aparece cada armónica en las muestras y qué componentes caerían sobre 50 Hz.
- b) Con $N = 24$ ($f_s = 1200$ Hz), decir dónde aparece la 25.ª y calcular el error que produce en el fasor de la fundamental.
- c) Repetir b) con el filtro Butterworth de 400 Hz del capítulo 14 delante del muestreo, compensando su ganancia en 50 Hz.

*a) Con 48 muestras por ciclo.*
La frecuencia de Nyquist es 1200 Hz.
La 5.ª (250 Hz) y la 7.ª (350 Hz) están por debajo y aparecen donde están.
La 25.ª (1250 Hz) está 50 Hz por encima: la copia corrida en $-f_s$ la pone en $|1250 - 2400| = 1150$ Hz, y aparece como una **falsa 23.ª armónica**, con la fase cambiada de signo porque viene de la frecuencia negativa.
Sobre 50 Hz caen las componentes en $kf_s \pm 50$ Hz: 2350 Hz (la 47.ª) y 2450 Hz (la 49.ª).
Los 2350 Hz son la frecuencia para la que el capítulo 14 calculó la atenuación del filtro, 30.76 dB.
La regla general: con $N$ muestras por ciclo, las armónicas de orden $kN \pm 1$ se confunden con la fundamental.

*b) Con 24 muestras por ciclo.*
Ahora la Nyquist es 600 Hz, y $1250 = 1200 + 50$: la 25.ª cae exactamente sobre 50 Hz, con su misma fase.
Sus muestras son idénticas a las de una senoide de 50 Hz de la misma amplitud y fase, y ningún cálculo posterior las puede separar.
La DFT de un ciclo entrega la suma de los dos fasores:

$$
\hat{\mathbf{V}}_1 = 7621\angle 30^\circ + 152.4\angle 75^\circ = 7729.5\angle 30.80^\circ\ \text{V}
$$

El **error vectorial total** (TVE, el módulo de la diferencia relativo al fasor verdadero) es $|\mathbf{V}_{25}|/|\mathbf{V}_1| = 2.00\,\%$: un 1.42 % de error de módulo y $0.80^\circ$ de ángulo.
Supera el 1 % que el capítulo 14 tomó como referencia de la norma de sincrofasores IEC/IEEE 60255-118-1.
La 5.ª y la 7.ª, en cambio, no producen ningún error: están por debajo de la Nyquist y la DFT las rechaza exactamente, como se verá.

![Gráfica propia. Arriba, durante un ciclo de 20 ms: la armónica 25, de 1250 Hz, como una oscilación rápida, y sus muestras tomadas a 1200 Hz, que caen exactamente sobre una senoide de 50 Hz con la misma fase. Abajo, la frecuencia aparente en función de la real, entre 0 y 2500 Hz, para 24 y 48 muestras por ciclo: dos líneas en zigzag que suben hasta la frecuencia de Nyquist (600 o 1200 Hz) y bajan hasta cero en la de muestreo; la armónica 25 aparece en 50 Hz con 24 muestras y en 1150 Hz con 48.](img/cap18/grafica-aliasing.png)

*c) Con el filtro antialiasing.*
El filtro es el del capítulo 14, un *RLC* en serie con la salida sobre el capacitor, entre la tensión y el conversor que toma las muestras:

![Esquema propio: el filtro antialiasing realizado como RLC en serie. Una fuente vi, con el + arriba, alimenta en serie una resistencia R = 562.70 Ω y una bobina L = 158.31 mH; un capacitor C = 1 µF va de ahí a la línea inferior, y la salida vo, + arriba, se toma sobre el capacitor. Al pie: Butterworth de segundo orden, fc = 400 Hz, datos supuestos.](img/cap14/esquema-antialiasing.png)

El Butterworth de segundo orden con corte en 400 Hz atenúa la 25.ª a $|H(1250)| = 0.1019$ ($-19.84$ dB), y en 50 Hz tiene $0.99988\angle{-10.18^\circ}$, que el cálculo divide.
El fasor estimado queda en $7618.8\angle 29.88^\circ$ V, con un TVE de $0.02 \cdot 0.1019/0.99988 = 0.204\,\%$.
El filtro no elimina el solapamiento; lo reduce en la proporción de su atenuación.
Por eso el diseño del capítulo 14 combinó un filtro de segundo orden con un muestreo de 48 por ciclo: la primera componente que cae sobre 50 Hz está en 2350 Hz, donde el filtro ya atenúa 30.8 dB.

*Verificación.*
Las muestras se generaron con la suma de las cuatro senoides y la DFT de un ciclo se calculó directamente: con $N = 48$ el fasor resulta $7621.000\angle 30.0000^\circ$ V, exacto a $10^{-12}$; con $N = 24$, $7729.529\angle 30.7989^\circ$ V, igual a la suma de fasores; con el filtro aplicado a cada componente, $7618.837\angle 29.8844^\circ$ V.

### La DFT de un ciclo: la integral de Fourier, muestreada

*En tiempo continuo.*
Para obtener el fasor eficaz de la fundamental a partir de un ciclo de señal, que empieza en $t_0$, se usa

$$
\mathbf{X} = \frac{\sqrt2}{T}\int_{t_0}^{t_0 + T} x(t)\,e^{-j\omega_1(t - t_0)}\,dt,
\qquad
T = \frac{2\pi}{\omega_1} = 20\,\text{ms}
$$

Con $x = \sqrt2\,|\mathbf{X}|\cos(\omega_1t + \theta)$ da exactamente $|\mathbf{X}|\angle(\theta + \omega_1t_0)$, el fasor referido al comienzo de la ventana; multiplicarlo por $e^{-j\omega_1t_0}$ lo refiere a $t = 0$.
Cualquier armónica entera da cero, porque $\cos n\omega_1t$ es ortogonal a $e^{-j\omega_1t}$ en un período (capítulo 17).
La fórmula es $\sqrt2\,c_1$, el coeficiente de la serie exponencial de la señal si se la repitiera cada ciclo; y también es, por la definición (18.8), la **transformada de Fourier de la señal recortada por la ventana, evaluada en 50 Hz**, por $\sqrt2/T$.

*Con muestras.*
Con $N$ muestras por ciclo, $x[n] = x(t_0 + nT_s)$ y $T_s = T/N$, la integral se aproxima por la regla de los rectángulos:

$$
\hat{\mathbf{X}} = \frac{\sqrt2}{N}\sum_{n=0}^{N-1} x[n]\,e^{-j2\pi n/N}
$$

que es el término $k = 1$ de la DFT de las $N$ muestras.
Para una armónica de orden $h$, la suma contiene $\sum_n e^{j2\pi(h \mp 1)n/N}$, que vale $N$ si $h \mp 1$ es múltiplo de $N$ y cero en otro caso.
La aproximación es, entonces, **exacta** para la fundamental y rechaza exactamente toda armónica salvo las de orden $kN \pm 1$: las mismas que el ejemplo anterior encontró solapadas sobre 50 Hz.

*Como filtro.*
Si la entrada es una exponencial $e^{j2\pi ft}$, la integral de la versión continua da, relativa a lo que da en 50 Hz, una ganancia de módulo

$$
\lvert H(f)\rvert = \left\lvert\text{senc}\left[\pi(f - 50)T\right]\right\rvert
$$

que es la transformada del pulso del ejemplo 18.2, de ancho $T$, corrida a 50 Hz por la propiedad (18.25).
Vale 1 en 50 Hz y tiene ceros en $50 + k/T$ Hz para $k \neq 0$: en 0, 100, 150 Hz… y también en $-50$ Hz, la mitad negativa de la propia fundamental.
Entre los ceros, en cambio, deja pasar: 0.637 en 25 y en 75 Hz.
Un cero en 0 Hz rechaza una cd constante; una cd que **decae** tiene, como se vio en la sección 18.3, un espectro que ocupa toda la zona entre 0 y 50 Hz.

### Ejemplo: el fasor de una corriente de falla con la DFT de un ciclo

Ejemplo original.
El relé de la línea muestrea la corriente de falla de las secciones 18.3 y 18.5 (el circuito es el del esquema de la sección 18.3), $i = I_m(e^{-t/\tau} - \cos\omega_1t)$ con $I_m = 14.142$ kA y $\tau = 45$ ms, con 48 muestras por ciclo (dato supuesto, el de la PMU), y calcula el fasor con la DFT de un ciclo cada vez que llega una muestra.
El fasor de régimen es $10\angle 180^\circ$ kA, porque la parte de ca es $-I_m\cos\omega_1t$.

- a) Calcular el aporte de la componente de cd al fasor estimado con la ventana que empieza en $t_0$, y compararlo con la versión continua, escrita con la transformada de la cd.
- b) Calcular el fasor estimado en los primeros ciclos y cuánto tarda el error en bajar del 1 %.
- c) Explicar el resultado con el espectro, y qué hace un relé al respecto.

*a) El aporte de la cd.*
La parte de ca da exactamente $10\angle 180^\circ$ kA en cualquier ventana.
La de cd, con muestras $I_me^{-(t_0 + nT_s)/\tau}$, es una serie geométrica de razón $r\,e^{-j2\pi/N}$, con $r = e^{-T_s/\tau}$:

$$
\hat{\mathbf{I}}_{cd}(t_0) = \frac{\sqrt2\,I_m\,e^{-t_0/\tau}}{N}\cdot\frac{1 - r^N}{1 - r\,e^{-j2\pi/N}} = 1145.4\angle{-82.21^\circ}\,e^{-t_0/\tau}\ \text{A}
$$

La versión continua es $\sqrt2/T$ por la transformada de la cd recortada a un ciclo; como $e^{-j\omega_1T} = 1$, esa transformada es $(1 - e^{-T/\tau})\,D(\omega_1)$, con el $D(\omega_1) = 44.90\angle{-85.95^\circ}$ A·s del ejemplo de la sección 18.3:

$$
\mathbf{I}_{cd}(0) = \frac{\sqrt2}{0.02}\cdot 0.3588 \cdot 44.90\angle{-85.95^\circ} = 1139.3\angle{-85.95^\circ}\ \text{A}
$$

El error del fasor está fijado por el valor del espectro de la cd **en 50 Hz**.
La versión con muestras difiere en 0.5 % de módulo y $3.7^\circ$ de ángulo porque la regla de los rectángulos no es exacta para una exponencial, que no está limitada en banda.

*b) El fasor estimado.*
Sumando las dos partes, con las ventanas alineadas con los ciclos:

| Ventana | $\hat{\mathbf{I}}$ | Error de módulo | TVE |
|:--|:--|:--|:--|
| 0 a 20 ms | $9909.9\angle{-173.42^\circ}$ A | $-0.90\,\%$ | 11.45 % |
| 20 a 40 ms | $9927.2\angle{-175.80^\circ}$ A | $-0.73\,\%$ | 7.34 % |
| 40 a 60 ms | $9947.1\angle{-177.31^\circ}$ A | $-0.53\,\%$ | 4.71 % |
| 80 a 100 ms | $9975.6\angle{-178.90^\circ}$ A | $-0.24\,\%$ | 1.94 % |

El TVE es $11.454\,\%\cdot e^{-t_0/\tau}$, y baja del 1 % sólo para ventanas que empiezan después de $\tau\ln 11.454 = 109.7$ ms, es decir, que terminan a los 129.7 ms: más de seis ciclos después de la falla.
En estas ventanas el error es casi todo de ángulo, porque el aporte de la cd ($-82^\circ$) está casi en cuadratura con el fasor de régimen ($180^\circ$).
En las ventanas intermedias, en cambio, la fase relativa gira y el módulo oscila: el máximo, 11 016 A (10.2 % de más), corresponde a la ventana que termina a los 25.00 ms, y el mínimo, 9187 A (8.1 % de menos), a la que termina a los 35.42 ms; el error de módulo supera el 1 % por última vez en la ventana que termina a los 126.25 ms.
Aquí, como en la tabla, una ventana que empieza en $t_0$ termina en $t_0 + T$, un intervalo de muestreo después de su última muestra.

![Gráfica propia del error del fasor de la corriente de falla calculado con la DFT de un ciclo y 48 muestras, en escala logarítmica de 0.1 a 20 %, en función del instante en que termina la ventana, de 20 a 200 ms. El TVE es una recta descendente que parte de 11.45 % y cruza la línea del 1 % a los 129.7 ms; el valor absoluto del error de módulo oscila debajo de esa recta, con picos que la tocan cada 10 ms y ceros entre ellos.](img/cap18/grafica-tve-ventana.png)

![Gráfica propia. Arriba, entre −200 y 400 Hz, la respuesta en frecuencia de la DFT de un ciclo: un lóbulo principal centrado en 50 Hz con valor 1, ceros en todos los múltiplos de 50 Hz salvo el propio 50 (incluidos 0 y −50 Hz) y lóbulos laterales de 0.22 o menos; a trazos, el espectro de la cd normalizado, con un pico angosto en 0 Hz que vale 0.14 en 25 Hz. Abajo, el módulo estimado de la corriente con ventanas de un ciclo que terminan entre 20 y 200 ms: oscila alrededor de 10 kA con amplitud decreciente, con un máximo de 11.02 kA y un mínimo de 9.19 kA en las primeras ventanas, y se asienta hacia los 150 ms.](img/cap18/grafica-dft-ciclo.png)

*c) La explicación espectral, y qué hace un relé.*
La DFT de un ciclo tiene un cero en 0 Hz, pero su lóbulo principal ocupa de 0 a 100 Hz: en 25 Hz deja pasar el 64 %, donde el espectro de amplitud de la cd todavía vale el 14 % de su valor en el origen.
Ninguna ventana de un ciclo puede separar una exponencial lenta de la fundamental, porque sus espectros se superponen; sólo el tiempo, con la cd extinguiéndose, resuelve el problema.
Los relés lo tratan de dos maneras: aceptan el retardo, o anteponen un filtro diseñado para anular una exponencial con una constante de tiempo dada (el llamado filtro mímico es el ejemplo clásico), cuyo cero, en términos de la transformada de Laplace, está en $s = -1/\tau$ y no en $s = 0$.
Un elemento de sobrecorriente instantáneo ajustado ligeramente por encima de la corriente de una falla fuera de su zona puede detectar ese exceso transitorio del módulo y actuar donde no debería; un relé de distancia, que divide tensión por corriente, interpreta el error de ángulo como un error de impedancia.

*Verificación.*
La serie geométrica en forma cerrada coincide con la suma directa de las 48 muestras; la versión continua se comprobó integrando con `quad` la corriente entera en la primera ventana ($9984.5\angle{-173.46^\circ}$ A, que es $10\angle 180^\circ$ kA más $1139.3\angle{-85.95^\circ}$ A).
Los máximos y mínimos de la gráfica son los extremos exactos sobre todas las ventanas posibles, una por cada muestra nueva; los imprime el script de las gráficas, `src/coursetools/figures/cap18.py`.

*Libro: sección 18.7, ecuaciones (18.67)–(18.73), figuras 18.22–18.25, ejemplos 18.11 y 18.12, pp. 836–839.*

## 18.8 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Transformada y su inversa | $F(\omega) = \int_{-\infty}^{\infty}f\,e^{-j\omega t}\,dt$; $f(t) = \tfrac{1}{2\pi}\int_{-\infty}^{\infty}F\,e^{j\omega t}\,d\omega$ | (18.8), (18.9) |
| Relación con la serie | $c_n = F_p(n\omega_0)/T$, con $F_p$ la transformada de un período aislado | (18.1)–(18.7) |
| Existencia | basta $\int\lvert f\rvert\,dt < \infty$; señales de potencia, con impulsos | (18.11) |
| Pares básicos | $\delta \Leftrightarrow 1$; $1 \Leftrightarrow 2\pi\delta(\omega)$; $e^{-at}u(t) \Leftrightarrow 1/(a + j\omega)$; pulso $\Leftrightarrow A\tau\,\text{senc}(\omega\tau/2)$; $u(t) \Leftrightarrow \pi\delta(\omega) + 1/j\omega$ | tabla 18.2 |
| Propiedades | escalamiento $\tfrac{1}{\lvert a\rvert}F(\omega/a)$; retardo $e^{-j\omega t_0}F$; modulación $\tfrac12[F(\omega - \omega_0) + F(\omega + \omega_0)]$; derivada $j\omega F$; convolución $F_1F_2$ | tabla 18.1 |
| Circuitos | $Z_L = j\omega L$, $Z_C = 1/j\omega C$; $Y(\omega) = H(\omega)X(\omega)$, $H = \mathcal{F}[h(t)]$; sin condiciones iniciales | (18.52)–(18.56) |
| Parseval | $W_{1\Omega} = \int f^2\,dt = \tfrac1\pi\int_0^\infty\lvert F\rvert^2\,d\omega$; en una banda, la misma integral entre $\omega_1$ y $\omega_2$ | (18.59), (18.64), (18.65) |
| Fourier y Laplace | $F(\omega) = F(s)\rvert_{s = j\omega}$ si $f = 0$ para $t < 0$ y los polos están a la izquierda | (18.66) |
| AM | $V_c[1 + m(t)]\cos\omega_ct$: portadora y dos bandas laterales, ancho $2f_u$ | (18.67), (18.68) |
| Muestreo | $G_s = \tfrac{1}{T_s}\sum G(\omega + n\omega_s)$; sin solapamiento si $f_s \ge 2W$ | (18.72), (18.73) |
| Aliasing con $N$ muestras por ciclo | la armónica $h$ aparece en $\lvert h - kN\rvert$ veces 50 Hz; las de orden $kN \pm 1$ caen sobre la fundamental | |
| DFT de un ciclo | $\hat{\mathbf{X}} = \tfrac{\sqrt2}{N}\sum x[n]e^{-j2\pi n/N}$; como filtro, $\text{senc}[\pi(f - 50)T]$ con ceros en $50 + k/T$ Hz | |
| Cd decreciente | $I_m\tau/(1 + j\omega\tau)$; su valor en 50 Hz fija el error de la DFT de un ciclo, que decae como $e^{-t_0/\tau}$ | |

Ideas que conviene retener:

- La transformada de Fourier es el límite de la serie cuando el período crece sin límite: las líneas se juntan en un espectro continuo, que es una densidad (A·s, o A/Hz) y no una amplitud.
- Breve en el tiempo es ancho en la frecuencia: lo establecen la propiedad de escalamiento y el pulso; por eso un instrumento rápido necesita una banda ancha y una ventana corta mezcla frecuencias vecinas.
- Con una tabla corta de pares y las propiedades se obtienen casi todas las transformadas sin integrar; la inversa se hace, como en Laplace, por fracciones parciales.
- En un circuito, la transformada convierte la convolución en un producto, $Y = HX$; con una senoide eterna se reduce al análisis fasorial, porque el peso de los impulsos en $\pm\omega_0$ es el fasor.
- La transformada de Fourier no lleva condiciones iniciales: para una maniobra con energía almacenada se usa la de Laplace; las dos coinciden con $s = j\omega$ cuando los polos están en el semiplano izquierdo.
- Parseval permite repartir la energía de un transitorio por bandas: en una corriente de falla, la cd ocupa las frecuencias bajas con una cola $1/f$, y la ca, un lóbulo alrededor de 50 Hz tanto más ancho cuanto antes se despeja.
- Muestrear repite el espectro cada $f_s$; lo que está por encima de $f_s/2$ reaparece por debajo y no se puede separar después. Con $N$ muestras por ciclo, las armónicas $kN \pm 1$ se confunden con la fundamental, y sólo un filtro analógico previo las reduce.
- La DFT de un ciclo es la integral de Fourier de una ventana, evaluada en 50 Hz: rechaza exactamente las armónicas enteras, pero no una cd que decae, cuyo espectro ocupa la zona entre 0 y 50 Hz; el fasor de una corriente de falla tarda varias constantes de tiempo en asentarse.

!!! warning "Errata del libro"
    Resumen, punto 7, p. 840, dice que no se pierde información si la frecuencia de muestreo es «por lo menos el doble de la tasa de Nyquist»; debe decir por lo menos la tasa de Nyquist, porque la tasa de Nyquist ya es $2W$ (p. 839), y el doble exigiría $4W$, en contra de (18.73).

*Libro: sección 18.8, pp. 839–840.*

## Para practicar

No hay todavía una página de ejercicios resueltos de este capítulo.
Problemas del libro (pp. 841–847), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 18.2 y 18.3 Definición y propiedades | [18.10](../respuestas/cap18-transformada-de-fourier.md#p18-10), [18.17](../respuestas/cap18-transformada-de-fourier.md#p18-17), [18.25](../respuestas/cap18-transformada-de-fourier.md#p18-25), [18.30](../respuestas/cap18-transformada-de-fourier.md#p18-30) | 18.1 a 18.35 |
| 18.4 Aplicaciones en circuitos | [18.43](../respuestas/cap18-transformada-de-fourier.md#p18-43), [18.45](../respuestas/cap18-transformada-de-fourier.md#p18-45), [18.47](../respuestas/cap18-transformada-de-fourier.md#p18-47) | 18.36 a 18.51 |
| 18.5 Teorema de Parseval | [18.54](../respuestas/cap18-transformada-de-fourier.md#p18-54), [18.56](../respuestas/cap18-transformada-de-fourier.md#p18-56), [18.57](../respuestas/cap18-transformada-de-fourier.md#p18-57) | 18.52 a 18.57 |
| 18.7 Aplicaciones | [18.58](../respuestas/cap18-transformada-de-fourier.md#p18-58), [18.62](../respuestas/cap18-transformada-de-fourier.md#p18-62), [18.65](../respuestas/cap18-transformada-de-fourier.md#p18-65), [18.66](../respuestas/cap18-transformada-de-fourier.md#p18-66) | 18.58 a 18.67 |
| Problemas de mayor extensión | [18.68](../respuestas/cap18-transformada-de-fourier.md#p18-68), [18.69](../respuestas/cap18-transformada-de-fourier.md#p18-69) | 18.68 y 18.69 |

Los problemas marcados con asterisco son el 18.16, el 18.29, el 18.32, el 18.33 y el 18.67.
El libro rotula «Sección 18.6 Aplicaciones» el grupo 18.58 a 18.67, que corresponde a la sección 18.7.

Los más cercanos a los ejemplos originales de estos apuntes: el 18.17 (la transformada de $\cos 2t\,u(t)$ y de $\text{sen}\,10t\,u(t)$, una senoide que empieza en $t = 0$ como la parte de ca de la corriente de falla); el 18.56, el 18.57 y el 18.68 (la energía total y la fracción en una banda, como el reparto de la energía de la falla); el 18.60 (una corriente con cd y dos armónicas aplicada a un circuito, el vínculo con el capítulo 17); y el 18.65 y el 18.66 (frecuencias y períodos de Nyquist, la base del ejemplo del aliasing).

Las preguntas de repaso de las pp. 840–841 sirven como autoevaluación rápida.

!!! warning "Errata del libro"
    Problema 18.20a, p. 843, escribe la transformada de una señal periódica como $F(\omega) = \sum c_n\,\delta(\omega - n\omega_0)$; debe decir $2\pi\sum c_n\,\delta(\omega - n\omega_0)$, porque cada término $c_ne^{jn\omega_0t}$ se transforma en $2\pi c_n\,\delta(\omega - n\omega_0)$, del mismo modo que $\mathcal{F}[1] = 2\pi\delta(\omega)$ en el ejemplo 18.1.

!!! warning "Errata del libro"
    Problema 18.32b, p. 844, da $F_2(\omega) = 2e^{|\omega|}$; debe decir $2e^{-|\omega|}$, porque $2e^{|\omega|}$ crece sin límite y la integral inversa (18.9) diverge, mientras que $2e^{-|\omega|}$ tiene inversa, $(2/\pi)/(1 + t^2)$, por el par dual (18.42).

!!! warning "Errata del libro"
    Encabezado de los problemas, p. 846, dice «Sección 18.6 Aplicaciones»; debe decir sección 18.7, porque la 18.6 es la comparación de las transformadas de Fourier y de Laplace y las aplicaciones son la 18.7.

!!! warning "Errata del libro"
    Pie de la figura 18.54, p. 846, dice «Para el problema 18.9»; debe decir 18.59, porque es el problema 18.59 el que nombra el sistema lineal de la figura 18.54, y la figura del problema 18.9 es otra, la 18.34 de la p. 842.

!!! warning "Errata del libro"
    Figura 18.38, p. 844, rotula $t$ el eje horizontal de la gráfica de $F(\omega)$; debe decir $\omega$, porque la figura muestra la transformada que el problema 18.34 pide invertir, y la variable de $F$ es la frecuencia.
