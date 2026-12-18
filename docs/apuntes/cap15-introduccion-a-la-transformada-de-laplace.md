# Capítulo 15: Introducción a la transformada de Laplace

Los capítulos 7 y 8 resolvían cada circuito con interruptores escribiendo su ecuación diferencial, proponiendo una respuesta natural más una forzada y ajustando las constantes con las condiciones iniciales.
Los capítulos 9 a 11 evitaban la ecuación diferencial con los fasores, pero sólo para el régimen permanente senoidal: el transitorio quedaba excluido.
La **transformada de Laplace** reúne las ventajas de los dos métodos.
Convierte la ecuación diferencial (o integrodiferencial) en una ecuación algebraica en una variable compleja $s$, incorpora las condiciones iniciales en esa misma ecuación y da, después de una transformación inversa, la respuesta completa: natural y forzada a la vez, con cualquier forma de excitación.
Este capítulo es la parte matemática: la definición, las propiedades, la inversión por **fracciones parciales** y la **integral de convolución**; el capítulo 16 la aplica directamente a los circuitos.

Para el curso de optimización de topología de redes, ésta es la herramienta de los transitorios de maniobra.
Cada vez que el problema de optimización abre o cierra un interruptor, la red pasa por un transitorio antes de llegar al régimen que calcula el flujo de potencia: la componente de cd (también llamada corriente continua) de una corriente de cortocircuito, la corriente de conexión de un banco de capacitores, la tensión transitoria de restablecimiento que ve un interruptor al despejar una falla.
Los apuntes de los capítulos [7](cap07-circuitos-de-primer-orden.md) y [8](cap08-circuitos-de-segundo-orden.md) ya resolvieron esos tres casos en el dominio del tiempo, con datos supuestos de una barra de 13.2 kV, y además el filtro *LC* que alimenta un convertidor desde un bus de cd de 800 V.
Aquí se resuelven otra vez los cuatro en el dominio $s$, con los mismos datos, para comprobar que se obtienen los mismos valores y que el procedimiento es más corto cuando la fuente es senoidal o el circuito tiene más de un elemento almacenador.
Una idea es común a los cuatro ejemplos originales: **cada polo de la transformada es un término de la respuesta**; los polos sobre el eje $j\omega$ dan el régimen permanente de ca (lo que calculan los fasores), y los polos del semiplano izquierdo, el transitorio que se extingue.

!!! note "Convenciones de estos apuntes"
    Las funciones del tiempo son nulas para $t < 0$, como en el libro: $f(t)$ significa $f(t)\,u(t)$, y el factor $u(t)$ se escribe sólo cuando hace falta.
    Las tensiones senoidales de los ejemplos originales se escriben con su valor de pico $V_m$ (no eficaz), porque los transitorios se leen en valores instantáneos.
    Los ejemplos originales usan los datos supuestos de los capítulos 7 y 8: el del filtro, un bus de cd de 800 V; los otros tres, una barra de 13.2 kV, 50 Hz, con $V_m = \sqrt2 \cdot 13.2/\sqrt3 = 10.778\,\text{kV}$ de pico por fase.

## Objetivos

Al terminar el capítulo se puede:

- obtener transformadas directamente de la integral que las define, y explicar qué es la región de convergencia y por qué el límite inferior es $0^-$;
- usar las propiedades (linealidad, escalamiento, desplazamientos en el tiempo y en la frecuencia, derivación e integración, funciones periódicas) para obtener pares de transformadas sin integrar;
- calcular el valor inicial y el valor final de una función desde su transformada, y reconocer en qué casos el teorema del valor final da un resultado falso;
- invertir una función racional por fracciones parciales, con polos simples, repetidos o complejos, y comprobar los coeficientes con un segundo método;
- calcular una integral de convolución en el tiempo (gráficamente o con escalones) y con la transformada, y saber cuándo conviene cada camino;
- resolver ecuaciones diferenciales e integrodiferenciales lineales con condiciones iniciales;
- resolver en el dominio $s$ los transitorios de maniobra de una red: la componente de cd de un cortocircuito, la conexión de un banco de capacitores y la tensión transitoria de restablecimiento de un interruptor.

## 15.1 Introducción

La transformada de Laplace es una idea conocida con otro nombre.
Con los fasores, un circuito senoidal pasaba del dominio del tiempo a un dominio de frecuencia, se resolvía allí con álgebra compleja y la solución volvía al tiempo.
La transformada de Laplace hace lo mismo con un dominio más amplio: la variable $s$ es una frecuencia compleja que admite, además de oscilación, crecimiento o decaimiento exponencial.

El libro da tres razones para preferirla al análisis fasorial cuando hay un transitorio:

- vale para una variedad mucho mayor de excitaciones (escalones, impulsos, rampas, exponenciales, senoides que empiezan en un instante dado), no sólo para senoides de duración ilimitada;
- las condiciones iniciales entran en la ecuación transformada en forma automática, a través de la propiedad de derivación;
- la respuesta se obtiene completa en una sola operación: la parte natural y la forzada aparecen juntas, cada una asociada con sus polos.

```mermaid
flowchart LR
    A["Circuito en el tiempo<br/>ecuación integrodiferencial<br/>+ condiciones iniciales"] -->|"transformada<br/>(15.2, 15.3)"| B["Ecuación algebraica en s"]
    B -->|"álgebra"| C["X(s) = N(s)/D(s)"]
    C -->|"fracciones parciales<br/>(15.4)"| D["suma de términos<br/>de la tabla 15.2"]
    D -->|"transformada inversa"| E["x(t) completa:<br/>natural + forzada"]
    F["respuesta al impulso h(t)"] -->|"convolución (15.5)"| E
```

*Libro: sección 15.1, p. 676.*

## 15.2 Definición de la transformada de Laplace

### La integral

La transformada de Laplace multiplica $f(t)$ por una exponencial compleja y la integra en todo $t \ge 0$:

$$
\mathcal{L}[f(t)] = F(s) = \int_{0^-}^{\infty} f(t)\,e^{-st}\,dt
\tag{15.1}
$$

con la **frecuencia compleja**

$$
s = \sigma + j\omega
\tag{15.2}
$$

Como el exponente $st$ no tiene dimensiones, $s$ se mide en $\text{s}^{-1}$, igual que una frecuencia angular.
La integral es definida en $t$: el tiempo desaparece y el resultado depende sólo de $s$.
El libro la resume así:

> «La transformada de Laplace es una transformación integral de una función $f(t)$ del dominio temporal al dominio de la frecuencia complejo, lo que da por resultado $F(s)$.» (p. 677)

Tres detalles de la definición tienen consecuencias prácticas:

- **El límite inferior es $0^-$**, un instante inmediatamente anterior a $t = 0$.
  Así la integral incluye lo que ocurra exactamente en el origen: un impulso $\delta(t)$ o un salto de $f$.
  Para una función ordinaria, sin impulsos en el origen, da el mismo resultado $0^-$ que $0$.
  En los circuitos, $0^-$ es el instante anterior a la maniobra, el único en que las condiciones iniciales se conocen directamente (capítulo 8, sección 8.2).
- **Es unilateral:** sólo considera $t \ge 0$.
  El comportamiento anterior de la función queda resumido en las condiciones iniciales.
  Existe una versión **bilateral**, con la integral desde $-\infty$ (ecuación 15.3 del libro), que el libro no usa.
- **La correspondencia es uno a uno** para funciones nulas en $t < 0$: cada $f(t)$ tiene una sola $F(s)$ y viceversa, lo que se escribe $f(t) \Leftrightarrow F(s)$ (ecuación 15.6).
  Por eso se puede invertir con una tabla en lugar de integrar.

### Región de convergencia

La integral no converge para cualquier $s$.
Como $|e^{-j\omega t}| = 1$, la convergencia depende sólo de la parte real de $s$: se requiere que

$$
\int_{0^-}^{\infty} e^{-\sigma t}\,|f(t)|\,dt < \infty
\tag{15.4}
$$

para algún $\sigma$ real.
Si eso ocurre para $\sigma = \sigma_c$, ocurre para todo $\sigma > \sigma_c$: la **región de convergencia** es el semiplano a la derecha de una recta vertical (figura 15.1 del libro).
Una exponencial creciente $e^{3t}$ tiene transformada, con $\sigma_c = 3$; la función $e^{t^2}$ no tiene, porque crece más rápido que cualquier exponencial.
Todas las funciones de los circuitos tienen transformada, y el libro no vuelve a mencionar $\sigma_c$.

![Figura 15.1: plano complejo con el eje σ horizontal y el eje jω vertical; una recta vertical en σc limita a la derecha una región sombreada, la región de convergencia; una recta de trazos en σ1, dentro de esa región, es el camino de integración de la transformada inversa.](img/cap15/fig-15-01.png)

### La transformada inversa

La vuelta al tiempo tiene también una fórmula integral, sobre una recta vertical $\sigma_1 > \sigma_c$ dentro de la región de convergencia:

$$
\mathcal{L}^{-1}[F(s)] = f(t) = \frac{1}{2\pi j}\int_{\sigma_1 - j\infty}^{\sigma_1 + j\infty} F(s)\,e^{st}\,ds
\tag{15.5}
$$

Calcularla exige variable compleja (el teorema de los residuos), y el libro no la usa: invierte con fracciones parciales y una tabla.
Conviene saber que existe, por dos razones.
Explica el origen de los «residuos» de la sección 15.4: cada polo de $F(s)$ aporta a la integral un término $K e^{p t}$.
Además, es la base de los métodos numéricos de inversión, que evalúan $F(s)$ en puntos complejos y suman (en estos apuntes, el método de Talbot se usó para verificar los pares de la tabla 15.2).

### Ejemplo 15.1 del libro: tres pares desde la definición

Se pide (pp. 678–679) la transformada de las tres funciones más simples, aplicando la integral (15.1):

- a) el escalón unitario $u(t)$;
- b) la exponencial $e^{-at}u(t)$, con $a \ge 0$;
- c) el impulso unitario $\delta(t)$.

*Planteo.*
En los incisos a) y b) el integrando es una exponencial, cuya primitiva es otra exponencial; sólo hay que establecer para qué valores de $s$ esa primitiva se anula en el límite superior.
En c) no hay primitiva que calcular: el impulso es nulo fuera del origen, y la integral se resuelve con la propiedad de selección del capítulo 7, según la cual la integral de $f(t)\,\delta(t)$ sobre un intervalo que contiene el origen vale $f(0)$.

*Ecuaciones.*

$$
\text{a)}\ \int_{0^-}^{\infty} e^{-st}\,dt = \left[-\frac{1}{s}\,e^{-st}\right]_{0}^{\infty},
\qquad
\text{b)}\ \int_{0^-}^{\infty} e^{-at}\,e^{-st}\,dt = \left[-\frac{1}{s + a}\,e^{-(s + a)t}\right]_{0}^{\infty}
$$

$$
\text{c)}\ \int_{0^-}^{\infty} \delta(t)\,e^{-st}\,dt = \left.e^{-st}\right|_{t = 0}
$$

*Solución.*
En el límite superior, $|e^{-st}| = e^{-\sigma t}$ tiende a cero sólo si $\sigma > 0$; con esa condición, a) vale $0 - (-1/s) = 1/s$.
En b) el exponente es $-(s + a)t$, la condición pasa a ser $\sigma > -a$, y el resultado es $1/(s + a)$.
En c) el resultado es $e^{0} = 1$ para todo $s$.

$$
u(t) \Leftrightarrow \frac{1}{s},
\qquad
e^{-at}u(t) \Leftrightarrow \frac{1}{s + a},
\qquad
\delta(t) \Leftrightarrow 1
$$

El inciso c) es la razón por la que el límite inferior de (15.1) es $0^-$: con $0^+$ el impulso quedaría fuera del intervalo de integración y su transformada sería cero.
De las tres transformadas, la del impulso es la única sin polos.

*Verificación.*
Con $s = 3$ y $a = 2$, la integración numérica de (15.1) da 0.3333 para el escalón y 0.2000 para la exponencial, iguales a $1/3$ y $1/5$.
Para el impulso se usa un pulso de área 1 y ancho $\varepsilon$, cuya transformada es $(1 - e^{-s\varepsilon})/(s\varepsilon)$: con $s = 3$ vale 0.8639 para $\varepsilon = 0.1$, 0.9851 para $\varepsilon = 0.01$ y 0.9985 para $\varepsilon = 0.001$, y tiende a 1 a medida que el pulso se angosta.

??? example "Código del ejemplo 15.1"

    === "Python"

        ```python title="ejemplo_15_1.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_1.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_1.m"
        ```

### Ejemplo 15.2 del libro: el seno con la identidad de Euler

Se pide (p. 679) la transformada de $\text{sen}\,\omega t\,u(t)$.

*Planteo.*
Integrar directamente el producto de un seno por una exponencial exige dos integraciones por partes.
Se evita escribiendo el seno con exponenciales complejas (identidad de Euler, apéndice B del libro): cada una es el par del inciso b) del ejemplo 15.1 con un exponente imaginario, $a = -j\omega$ en la primera y $a = +j\omega$ en la segunda.
Como $|e^{\pm j\omega t}| = 1$, las dos integrales convergen para $\sigma > 0$.

*Ecuaciones.*

$$
\text{sen}\,\omega t = \frac{e^{j\omega t} - e^{-j\omega t}}{2j}
\quad\Longrightarrow\quad
F(s) = \frac{1}{2j}\left(\frac{1}{s - j\omega} - \frac{1}{s + j\omega}\right)
$$

*Solución.*
El denominador común es $(s - j\omega)(s + j\omega) = s^2 + \omega^2$, y el numerador, $(s + j\omega) - (s - j\omega) = 2j\omega$:

$$
\text{sen}\,\omega t\,u(t) \;\Leftrightarrow\; \frac{1}{2j}\cdot\frac{2j\omega}{s^2 + \omega^2} = \frac{\omega}{s^2 + \omega^2}
$$

Los polos están en $s = \pm j\omega$, sobre el eje imaginario: una oscilación que no crece ni se extingue.
Con la suma de las dos exponenciales dividida por 2, el numerador pasa a ser $2s$ y resulta el par del coseno, $s/(s^2 + \omega^2)$, que el libro deja como problema de práctica 15.2.

*Verificación.*
Con $\omega = 2\,\text{rad/s}$ y $s = 3$, la integración numérica de (15.1) da 0.1538 para el seno y 0.2308 para el coseno, iguales a $2/13$ y $3/13$.
Sin integrar, los teoremas de la sección 15.3 dan el comienzo de la función: $\lim_{s\to\infty} sF(s) = 0$, que es $\text{sen}\,0$, y $\lim_{s\to\infty} s^2F(s) = \omega$, que es la pendiente inicial $\omega\cos 0$.

??? example "Código del ejemplo 15.2"

    === "Python"

        ```python title="ejemplo_15_2.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_2.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_2.m"
        ```

### Los pares básicos y sus polos

Los problemas de práctica 15.1 y 15.2 agregan la rampa, $t\,u(t) \Leftrightarrow 1/s^2$, la exponencial creciente, $e^{at}u(t) \Leftrightarrow 1/(s - a)$, y el coseno, $\cos\omega t\,u(t) \Leftrightarrow s/(s^2 + \omega^2)$.

!!! tip "Dónde están los polos"
    Cada par básico tiene un **polo** (un valor de $s$ que anula el denominador) que indica cómo se comporta la función en el tiempo: el escalón tiene un polo en $s = 0$ (constante), la exponencial en $s = -a$ (decae si $a > 0$), el seno y el coseno en $s = \pm j\omega$ (oscilan sin atenuarse).
    Leer los polos antes de invertir es la manera más rápida de anticipar la forma de la respuesta, y es la base del teorema del valor final de la sección 15.3.

*Libro: sección 15.2, ecuaciones (15.1)–(15.6), figuras 15.1 y 15.2, ejemplos 15.1 y 15.2, pp. 677–679.*

## 15.3 Propiedades de la transformada de Laplace

Las propiedades permiten formar pares nuevos a partir de los conocidos, sin volver a la integral (15.1).
Todas se demuestran con la definición, casi siempre con un cambio de variable o una integración por partes; aquí se dan con la idea de la demostración y el uso típico en circuitos.

### Linealidad

$$
\mathcal{L}[a_1f_1(t) + a_2f_2(t)] = a_1F_1(s) + a_2F_2(s)
\tag{15.7}
$$

Es inmediata porque la integral es lineal.
Con ella, el coseno se obtiene de las dos exponenciales complejas: $\cos\omega t = \tfrac12(e^{j\omega t} + e^{-j\omega t}) \Leftrightarrow s/(s^2 + \omega^2)$, ecuación (15.9).
En circuitos, la linealidad es la superposición: la transformada de una suma de fuentes es la suma de las transformadas.

### Escalamiento

$$
\mathcal{L}[f(at)] = \frac{1}{a}\,F\!\left(\frac{s}{a}\right),
\qquad a > 0
\tag{15.12}
$$

Se obtiene con el cambio de variable $x = at$, $dt = dx/a$, en la definición:

$$
\mathcal{L}[f(at)] = \int_{0^-}^{\infty} f(at)\,e^{-st}\,dt = \frac{1}{a}\int_{0^-}^{\infty} f(x)\,e^{-(s/a)x}\,dx
\tag{15.11}
$$

La última integral es la definición (15.1) con $s/a$ en el lugar de $s$, es decir $F(s/a)$.
La condición $a > 0$ conserva los límites de integración; con $a < 0$ la función quedaría invertida en el tiempo y dejaría de ser nula para $t < 0$.
Comprimir el tiempo (un $a > 1$) estira la escala de $s$: una señal más rápida tiene sus polos más lejos del origen.
Por ejemplo, de $\text{sen}\,\omega t \Leftrightarrow \omega/(s^2 + \omega^2)$ se obtiene $\text{sen}\,2\omega t \Leftrightarrow 2\omega/(s^2 + 4\omega^2)$, que es lo mismo que reemplazar $\omega$ por $2\omega$ (ecuación 15.14).

### Desplazamiento en el tiempo

$$
\mathcal{L}[f(t - a)\,u(t - a)] = e^{-as}\,F(s),
\qquad a \ge 0
\tag{15.17}
$$

Retrasar una función $a$ segundos multiplica su transformada por $e^{-as}$.
La demostración tiene dos pasos: el escalón anula el integrando antes de $t = a$, y el cambio de variable $x = t - a$ lleva el límite inferior otra vez al origen.

$$
\begin{aligned}
\int_{0^-}^{\infty} f(t - a)\,u(t - a)\,e^{-st}\,dt &= \int_{a}^{\infty} f(t - a)\,e^{-st}\,dt \\
&= \int_{0}^{\infty} f(x)\,e^{-s(x + a)}\,dx = e^{-as}F(s)
\end{aligned}
$$

Por ejemplo, del par del coseno resulta $\cos\omega(t - a)\,u(t - a) \Leftrightarrow e^{-as}\,s/(s^2 + \omega^2)$ (ecuación 15.18).
El escalón $u(t - a)$ es imprescindible: la función retrasada tiene que valer cero antes de $t = a$.
Un error típico es aplicar (15.17) a $f(t)\,u(t - a)$, que **no** es una función retrasada: hay que reescribirla primero como $f\big((t - a) + a\big)\,u(t - a)$ y desarrollar.
Es la propiedad de los pulsos, las compuertas y las maniobras que ocurren en un instante distinto de cero.

### Desplazamiento en frecuencia

$$
\mathcal{L}[e^{-at}f(t)] = F(s + a)
\tag{15.19}
$$

Multiplicar por una exponencial en el tiempo desplaza la transformada en $s$: cada $s$ se reemplaza por $s + a$, y los polos se mueven $a$ hacia la izquierda.
Se demuestra en un paso: dentro de la integral (15.1) el factor $e^{-at}$ se une al núcleo, $e^{-at}e^{-st} = e^{-(s + a)t}$, y lo que queda es la definición evaluada en $s + a$.
Aplicada al seno y al coseno da las senoides amortiguadas, que son las respuestas de los circuitos subamortiguados del capítulo 8:

$$
e^{-at}\cos\omega t \;\Leftrightarrow\; \frac{s + a}{(s + a)^2 + \omega^2},
\qquad
e^{-at}\,\text{sen}\,\omega t \;\Leftrightarrow\; \frac{\omega}{(s + a)^2 + \omega^2}
\tag{15.21}
$$

Los polos están en $s = -a \pm j\omega$: la parte real da el amortiguamiento y la imaginaria, la frecuencia de oscilación.

### Derivación en el tiempo

Se integra por partes la definición aplicada a $df/dt$, con $e^{-st}$ como el factor que se deriva y $df$ como el que se integra:

$$
\int_{0^-}^{\infty} \frac{df}{dt}\,e^{-st}\,dt = \Big[f(t)\,e^{-st}\Big]_{0^-}^{\infty} + s\int_{0^-}^{\infty} f(t)\,e^{-st}\,dt
$$

El término integrado se anula en el límite superior (dentro de la región de convergencia) y vale $-f(0^-)$ en el inferior; la integral que queda es $F(s)$.
Resulta

$$
\mathcal{L}\!\left[\frac{df}{dt}\right] = sF(s) - f(0^-)
\tag{15.23}
$$

Aplicada otra vez, ahora a $f'$ en lugar de $f$, da $\mathcal{L}[f''] = s\,\mathcal{L}[f'] - f'(0^-) = s\,[sF(s) - f(0^-)] - f'(0^-)$, es decir

$$
\mathcal{L}\!\left[\frac{d^2f}{dt^2}\right] = s^2F(s) - sf(0^-) - f'(0^-)
\tag{15.24}
$$

y, en general, la derivada $n$-ésima se transforma en $s^nF(s)$ menos un término por cada condición inicial (ecuación 15.25).
Ésta es la propiedad que hace útil la transformada: **derivar es multiplicar por $s$**, y las condiciones iniciales aparecen automáticamente, evaluadas en $0^-$.
En un inductor, $v = L\,di/dt$ se transforma en $V(s) = sLI(s) - Li(0^-)$: una impedancia $sL$ en serie con una fuente que representa la corriente inicial.
Es la base de los circuitos equivalentes en $s$ del capítulo 16.

Con ella el libro deduce el par del seno desde el del coseno: con $f = \cos\omega t$, entonces $f' = -\omega\,\text{sen}\,\omega t$, y $\mathcal{L}[\text{sen}\,\omega t] = -\tfrac{1}{\omega}\left[s \cdot \tfrac{s}{s^2 + \omega^2} - 1\right] = \tfrac{\omega}{s^2 + \omega^2}$.

!!! warning "Errata del libro"
    Sección 15.3, p. 680, dice «Utilizando la propiedad de escalamiento en la ecuación (15.2)»; debe decir ecuación **(15.12)**, porque (15.2) es la definición $s = \sigma + j\omega$ y la propiedad de escalamiento es (15.12).

!!! warning "Errata del libro"
    Sección 15.3, p. 682, dice que para pasar del coseno al seno se usa «la propiedad de escalamiento»; debe decir **linealidad**, porque, además de (15.23), lo único que se usa es sacar la constante $-1/\omega$ fuera de la transformada, sin ningún cambio de escala en el tiempo.

### Integración en el tiempo

$$
\mathcal{L}\!\left[\int_0^t f(x)\,dx\right] = \frac{F(s)}{s}
\tag{15.28}
$$

Integrar es dividir por $s$, el reverso de la derivación.
También resulta de una integración por partes, ahora con $\int_0^t f(x)\,dx$ como el factor que se deriva y $e^{-st}\,dt$ como el que se integra:

$$
\int_{0^-}^{\infty}\left[\int_0^t f(x)\,dx\right]e^{-st}\,dt = \left[-\frac{e^{-st}}{s}\int_0^t f(x)\,dx\right]_{0^-}^{\infty} + \frac{1}{s}\int_{0^-}^{\infty} f(t)\,e^{-st}\,dt
$$

El término integrado es nulo en los dos límites: en el superior por la exponencial, y en el inferior porque la integral de 0 a 0 no acumula área.
Aplicada al escalón da la rampa, $t \Leftrightarrow 1/s^2$ (15.29); aplicada otra vez, $t^2 \Leftrightarrow 2/s^3$, y en general

$$
t^n \;\Leftrightarrow\; \frac{n!}{s^{n+1}}
\tag{15.31}
$$

Si la integral empieza en $-\infty$ (la tensión de un capacitor que ya tenía carga, por ejemplo), aparece el valor acumulado hasta $0^-$:

$$
\mathcal{L}\!\left[\int_{-\infty}^t f(x)\,dx\right] = \frac{F(s)}{s} + \frac{f^{-1}(0^-)}{s},
\qquad
f^{-1}(0^-) = \int_{-\infty}^{0^-} f(x)\,dx
\tag{15.32}
$$

En un capacitor, $v = v(0^-) + \tfrac1C\int_0^t i\,dx$ se transforma en $V(s) = I(s)/(sC) + v(0^-)/s$.

### Derivación en frecuencia

$$
\mathcal{L}[t\,f(t)] = -\frac{dF(s)}{ds},
\qquad
\mathcal{L}[t^nf(t)] = (-1)^n\,\frac{d^nF(s)}{ds^n}
\tag{15.33, 15.34}
$$

Multiplicar por $t$ en el tiempo es derivar en $s$ (con signo menos).
Se obtiene al derivar la definición respecto de $s$ dentro de la integral, donde sólo el núcleo depende de $s$ y $\partial e^{-st}/\partial s = -t\,e^{-st}$:

$$
\frac{dF(s)}{ds} = \int_{0^-}^{\infty} f(t)\left(-t\,e^{-st}\right)dt = \mathcal{L}[-t\,f(t)]
$$

De la exponencial se obtiene $t\,e^{-at} \Leftrightarrow 1/(s + a)^2$ (15.35): un **polo doble** produce un factor $t$, como en el amortiguamiento crítico del capítulo 8.
La tabla 15.1 del libro agrega la propiedad simétrica, la integración en frecuencia: $f(t)/t \Leftrightarrow \int_s^\infty F(u)\,du$.

### Funciones periódicas

Una función periódica de período $T$ es la suma de su primer período $f_1(t)$ repetido con retardos $T, 2T, 3T, \dots$:

$$
f(t) = f_1(t) + f_1(t - T)\,u(t - T) + f_1(t - 2T)\,u(t - 2T) + \cdots
\tag{15.36}
$$

Con el desplazamiento en el tiempo, cada copia aporta $F_1(s)\,e^{-nTs}$:

$$
F(s) = F_1(s)\left[1 + e^{-Ts} + e^{-2Ts} + e^{-3Ts} + \cdots\right]
\tag{15.38}
$$

El corchete es una serie geométrica de razón $x = e^{-Ts}$, que suma $1/(1 - x)$ si $|x| < 1$; aquí $|x| = e^{-\sigma T}$, menor que 1 para $\sigma > 0$.
Queda

$$
F(s) = \frac{F_1(s)}{1 - e^{-Ts}}
\tag{15.40}
$$

con $F_1(s)$ calculada sobre un solo período (la función que vale $f$ entre 0 y $T$ y cero fuera).
Basta transformar un período.

!!! warning "Errata del libro"
    Pie de la figura 15.4, p. 684, dice «Descomposición de la función periódica de la figura 15.2»; debe decir de la **figura 15.3**, porque la figura 15.2 muestra el escalón, la exponencial y el impulso del ejemplo 15.1, y la función periódica que se descompone es la de la figura 15.3.

### Valores inicial y final

Dos propiedades dan el comienzo y el final de $f(t)$ sin invertir.
Ambas se deducen de (15.23), escrita como $sF(s) - f(0^-) = \int_{0^-}^\infty f'(t)\,e^{-st}\,dt$.

Cuando $s \to \infty$, el factor $e^{-st}$ anula la integral (salvo un impulso en el origen), y queda el **teorema del valor inicial**:

$$
f(0^+) = \lim_{s \to \infty} sF(s)
\tag{15.42}
$$

Cuando $s \to 0$, el factor $e^{-st}$ vale 1 y la integral de $f'$ es $f(\infty) - f(0^-)$, de donde resulta el **teorema del valor final**:

$$
f(\infty) = \lim_{s \to 0} sF(s)
\tag{15.44}
$$

(El libro escribe «teorema con valor inicial»; es el mismo teorema.)

Los dos tienen condiciones de validez, y el segundo es el que se aplica mal con más frecuencia:

- El valor final existe sólo si $f(t)$ se asienta.
  Eso exige que **todos los polos de $sF(s)$ estén en el semiplano izquierdo**: dicho con los polos de $F(s)$, todos con parte real negativa, salvo a lo sumo un polo simple en $s = 0$, que el factor $s$ cancela.
  Un par de polos sobre el eje $j\omega$ (una senoide que no se extingue) o un polo en el semiplano derecho (una exponencial que crece) invalidan el teorema, aunque el límite dé un número finito.
- El valor inicial pide que $F(s)$ sea estrictamente propia (grado del numerador menor que el del denominador); si no lo es, $f$ tiene un impulso en el origen y $sF(s)$ no tiene límite.

El libro lo muestra con tres funciones: $e^{-2t}\cos 10t$ da $f(0) = 1$ con (15.42); $e^{-2t}\,\text{sen}\,5t$ da $f(\infty) = 0$ con (15.44), que es correcto; y $\text{sen}\,t$, con polos en $\pm j$, da también $\lim sF(s) = 0$, que es **falso**: el seno oscila entre $-1$ y $1$ indefinidamente.

!!! warning "Errata del libro"
    (15.46), p. 686, dice $f(s) = 1/(s^2 + 1)$; debe decir $F(s) = 1/(s^2 + 1)$, porque la transformada se escribe con mayúscula en todo el capítulo y la línea siguiente toma el límite de $sF(s)$.

!!! tip "Los dos teoremas como control"
    Después de invertir una transformada, conviene comparar $f(0^+)$ y $f(\infty)$ de la expresión obtenida con los límites de $sF(s)$.
    Detecta de inmediato un signo cambiado en un coeficiente de fracciones parciales: así se encuentran las erratas de los ejemplos 15.9 y 15.10 del libro (sección 15.4).

!!! warning "Errata del libro"
    Sección 15.3, p. 686, dice «La tabla 5.1 proporciona una lista de propiedades»; debe decir **tabla 15.1**, porque la tabla de propiedades de la transformada de Laplace es la de la p. 687, numerada 15.1.

### Las dos tablas

La tabla 15.1 del libro reúne las propiedades y la tabla 15.2, los pares.
Los pares que más se usan en circuitos:

| $f(t)$, $t \ge 0$ | $F(s)$ | Polos |
|:--|:--|:--|
| $\delta(t)$ | $1$ | ninguno |
| $u(t)$ | $1/s$ | $0$ |
| $e^{-at}$ | $1/(s + a)$ | $-a$ |
| $t^n$ | $n!/s^{n+1}$ | $0$, de orden $n + 1$ |
| $t^ne^{-at}$ | $n!/(s + a)^{n+1}$ | $-a$, de orden $n + 1$ |
| $\text{sen}\,\omega t$ | $\omega/(s^2 + \omega^2)$ | $\pm j\omega$ |
| $\cos\omega t$ | $s/(s^2 + \omega^2)$ | $\pm j\omega$ |
| $\text{sen}(\omega t + \theta)$ | $(s\,\text{sen}\,\theta + \omega\cos\theta)/(s^2 + \omega^2)$ | $\pm j\omega$ |
| $\cos(\omega t + \theta)$ | $(s\cos\theta - \omega\,\text{sen}\,\theta)/(s^2 + \omega^2)$ | $\pm j\omega$ |
| $e^{-at}\,\text{sen}\,\omega t$ | $\omega/((s + a)^2 + \omega^2)$ | $-a \pm j\omega$ |
| $e^{-at}\cos\omega t$ | $(s + a)/((s + a)^2 + \omega^2)$ | $-a \pm j\omega$ |

Los dos pares con fase se obtienen al desarrollar $\text{sen}(\omega t + \theta) = \text{sen}\,\omega t\cos\theta + \cos\omega t\,\text{sen}\,\theta$ y aplicar linealidad.
Son los que se necesitan para una fuente senoidal que se conecta en un ángulo cualquiera, como la falla del ejemplo de la sección 15.6.

!!! warning "Errata del libro"
    Tabla 15.2, p. 687, fila de $\text{sen}(\omega t + \theta)$, dice $F(s) = (s\,\text{sen}\,\theta + \cos\theta)/(s^2 + \omega^2)$; debe decir $(s\,\text{sen}\,\theta + \omega\cos\theta)/(s^2 + \omega^2)$, porque con $\theta = 0$ tiene que reducirse a $\omega/(s^2 + \omega^2)$, el par del seno, y la fórmula impresa da $1/(s^2 + \omega^2)$, que es la transformada de $\text{sen}(\omega t)/\omega$.

Sólo coinciden si $\omega = 1$; la fila del coseno, inmediatamente debajo, sí lleva su $\omega$.

### Ejemplo 15.3 del libro: linealidad

Se pide (p. 687) la transformada de $f(t) = \delta(t) + 2u(t) - 3e^{-2t}$, $t \ge 0$.

*Planteo.*
La función es una suma de tres términos, y cada uno es un par del ejemplo 15.1 (la exponencial, con $a = 2$).
Por linealidad (15.7) se transforma término a término, con los coeficientes fuera de cada transformada.

*Ecuaciones.*

$$
F(s) = \mathcal{L}[\delta(t)] + 2\,\mathcal{L}[u(t)] - 3\,\mathcal{L}[e^{-2t}] = 1 + \frac{2}{s} - \frac{3}{s + 2}
$$

*Solución.*
Sobre el denominador común $s(s + 2)$, el numerador es $s(s + 2) + 2(s + 2) - 3s = s^2 + s + 4$:

$$
F(s) = \frac{s^2 + s + 4}{s(s + 2)}
$$

El numerador y el denominador tienen el mismo grado: $F(s)$ no es estrictamente propia, y eso indica que $f(t)$ contiene un impulso en el origen.
Por la misma razón el teorema del valor inicial no se aplica a esta función: $sF(s)$ no tiene límite cuando $s \to \infty$.

*Verificación.*
Se recorre el camino inverso, el de la sección 15.4.
La división da $s^2 + s + 4 = 1\cdot(s^2 + 2s) + (4 - s)$, es decir $F(s) = 1 + (4 - s)/[s(s + 2)]$; los residuos del resto son $4/2 = 2$ en $s = 0$ y $(4 + 2)/(-2) = -3$ en $s = -2$, y se recuperan los tres términos de partida.
El valor final también coincide: los polos de $sF(s)$ se reducen a $s = -2$, y $\lim_{s\to0} sF(s) = 4/2 = 2$, el escalón que queda cuando la exponencial se extingue.
En $s = 3$, la fórmula y la suma de los tres términos dan 1.0667.

??? example "Código del ejemplo 15.3"

    === "Python"

        ```python title="ejemplo_15_3.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_3.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_3.m"
        ```

### Ejemplo 15.4 del libro: derivación en frecuencia

Se pide (p. 688) la transformada de $f(t) = t^2\,\text{sen}\,2t\,u(t)$.

*Planteo.*
El factor $t^2$ indica la propiedad (15.34) con $n = 2$: la transformada es la derivada segunda, respecto de $s$, del par del seno con $\omega = 2$.
El signo es $(-1)^2 = +1$.

*Ecuaciones.*

$$
G(s) = \mathcal{L}[\text{sen}\,2t] = \frac{2}{s^2 + 4},
\qquad
F(s) = \frac{d^2G(s)}{ds^2}
$$

*Solución.*
La primera derivada es

$$
\frac{dG}{ds} = \frac{-4s}{(s^2 + 4)^2}
$$

Para la segunda, con la regla del cociente y simplificando un factor $s^2 + 4$:

$$
F(s) = \frac{-4\,(s^2 + 4)^2 + 4s\cdot 2\,(s^2 + 4)\cdot 2s}{(s^2 + 4)^4}
= \frac{-4\,(s^2 + 4) + 16s^2}{(s^2 + 4)^3}
= \frac{12s^2 - 16}{(s^2 + 4)^3}
$$

Los polos $\pm j2$ del seno pasan a ser triples: cada factor $t$ sube en uno el orden del polo.

*Verificación.*
En $s = 3$ la fórmula vale $92/2197 = 0.04188$, y la integración numérica de (15.1) con $t^2\,\text{sen}\,2t$ da el mismo valor.
El comienzo de la función también coincide: para $s$ grande, $F(s) \approx 12/s^4$, que por (15.31) es la transformada de $12\,t^3/3! = 2t^3$, y para $t$ pequeño $t^2\,\text{sen}\,2t \approx 2t^3$.

??? example "Código del ejemplo 15.4"

    === "Python"

        ```python title="ejemplo_15_4.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_4.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_4.m"
        ```

### Ejemplo 15.5 del libro: la función compuerta

Se pide (p. 688) la transformada de la compuerta de la figura 15.5, que vale 10 entre $t = 2$ y $t = 3$ y cero fuera de ese intervalo.

![Figura 15.5: la función compuerta g(t), que vale 10 entre t = 2 y t = 3 y cero fuera de ese intervalo.](img/cap15/fig-15-05.png)

*Planteo.*
Una compuerta es la diferencia de dos escalones de la misma altura: uno la inicia en $t = 2$ y el otro, restado, la anula en $t = 3$.
Cada escalón retrasado se transforma con el desplazamiento en el tiempo (15.17), aplicado a $u(t) \Leftrightarrow 1/s$.

*Ecuaciones.*

$$
g(t) = 10\,[u(t - 2) - u(t - 3)],
\qquad
u(t - a) \Leftrightarrow \frac{e^{-as}}{s}
$$

*Solución.*

$$
G(s) = 10\left(\frac{e^{-2s}}{s} - \frac{e^{-3s}}{s}\right) = \frac{10\,(e^{-2s} - e^{-3s})}{s}
$$

La transformada no es racional: cada exponencial en $s$ es un retardo en el tiempo.
El punto $s = 0$ no es un polo, porque el numerador también se anula allí.

*Verificación.*
La definición da el mismo resultado sin usar ninguna propiedad, porque la función sólo es distinta de cero entre 2 y 3: $\int_2^3 10\,e^{-st}\,dt = 10\,(e^{-2s} - e^{-3s})/s$.
Con $s = 1$, $G = 10\,(0.13534 - 0.04979) = 0.8555$.
Cuando $s \to 0$, $e^{-2s} - e^{-3s} \approx s$ y $G \to 10$: es el área de la compuerta, $10 \times 1$, como corresponde a $G(0) = \int_0^\infty g(t)\,dt$.

??? example "Código del ejemplo 15.5"

    === "Python"

        ```python title="ejemplo_15_5.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_5.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_5.m"
        ```

### Ejemplo 15.6 del libro: una función periódica

Se pide (p. 689) la transformada del diente de sierra de la figura 15.7, de período 2.

![Figura 15.7: la función periódica f(t), un diente de sierra de período 2 que sube con pendiente 2 desde 0 hasta 2 entre t = 0 y t = 1, cae a cero y queda en cero hasta t = 2; se repite entre 2 y 3 y entre 4 y 5.](img/cap15/fig-15-07.png)

*Planteo.*
Por (15.40) basta transformar el primer período, $f_1(t)$, y dividir por $1 - e^{-Ts}$, con $T = 2$.
El primer período vale $2t$ entre 0 y 1 y cero después.
Para aplicar el desplazamiento en el tiempo, cada término que comienza en $t = 1$ tiene que quedar escrito como una función de $t - 1$ multiplicada por $u(t - 1)$.

*Ecuaciones.*
Con $2t = 2(t - 1) + 2$ en el término que se resta:

$$
f_1(t) = 2t\,[u(t) - u(t - 1)] = 2t\,u(t) - 2(t - 1)\,u(t - 1) - 2\,u(t - 1)
$$

Son una rampa de pendiente 2, otra rampa igual que comienza en $t = 1$ y deja la función constante en 2, y un escalón de altura 2 que la lleva a cero.

*Solución.*
Con $t \Leftrightarrow 1/s^2$, $u(t) \Leftrightarrow 1/s$ y el factor $e^{-s}$ del retardo de 1 s:

$$
F_1(s) = \frac{2}{s^2} - \frac{2e^{-s}}{s^2} - \frac{2e^{-s}}{s} = \frac{2\,(1 - e^{-s} - se^{-s})}{s^2}
$$

$$
F(s) = \frac{F_1(s)}{1 - e^{-2s}} = \frac{2\,(1 - e^{-s} - se^{-s})}{s^2\,(1 - e^{-2s})}
$$

*Verificación.*
$F_1$ se obtiene también de la definición, sin escalones, integrando por partes entre 0 y 1: $\int_0^1 2t\,e^{-st}\,dt = 2\,[1 - (1 + s)\,e^{-s}]/s^2$, la misma expresión.
Con $s = 1$, $F_1 = 2\,(1 - 2 \times 0.36788) = 0.52848$ y $F = 0.52848/0.86466 = 0.6112$; la integral (15.1) calculada numéricamente sobre los primeros 40 períodos da 0.6112.

??? example "Código del ejemplo 15.6"

    === "Python"

        ```python title="ejemplo_15_6.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_6.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_6.m"
        ```

### Ejemplo 15.7 del libro: valores inicial y final

Se piden (pp. 689–690) los valores inicial y final de la función cuya transformada es

$$
H(s) = \frac{20}{(s + 3)(s^2 + 8s + 25)}
$$

*Planteo.*
El valor inicial se obtiene con (15.42), que requiere una función estrictamente propia: aquí el grado es 0 sobre 3.
El valor final se obtiene con (15.44), pero sólo si todos los polos de $sH(s)$ están en el semiplano izquierdo: primero se calculan los polos.

*Ecuaciones.*
El factor lineal da $s = -3$, y el cuadrático, $s = -4 \pm \sqrt{16 - 25} = -4 \pm j3$.
Los tres polos tienen parte real negativa, de modo que los dos teoremas valen, con

$$
sH(s) = \frac{20s}{(s + 3)(s^2 + 8s + 25)}
$$

*Solución.*
Para $s \to \infty$ se divide numerador y denominador por $s^3$:

$$
h(0) = \lim_{s\to\infty} \frac{20/s^2}{(1 + 3/s)(1 + 8/s + 25/s^2)} = \frac{0}{1 \cdot 1} = 0
$$

Para $s \to 0$ el factor $s$ anula el numerador y el denominador vale $3 \times 25$:

$$
h(\infty) = \lim_{s\to0} sH(s) = \frac{0}{75} = 0
$$

La función comienza en cero, sin salto, y vuelve a cero, porque sus tres términos se extinguen.

*Verificación.*
Numéricamente, $sH(s)$ vale $2.0 \times 10^{-5}$ en $s = 10^3$ y $2.7 \times 10^{-4}$ en $s = 10^{-3}$: tiende a cero en los dos extremos.
La inversión del ejemplo 15.11 lo confirma con la función en el tiempo: $h(0) = 2 - 2 = 0$ y los tres términos decaen.
El teorema del valor inicial aplicado a la derivada da además $h'(0^+) = \lim_{s\to\infty} s^2H(s) = 0$, igual a la pendiente inicial $-6 + 8 - 2 = 0$ de esa inversa.

??? example "Código del ejemplo 15.7"

    === "Python"

        ```python title="ejemplo_15_7.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_7.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_7.m"
        ```

Todos los pares de la tabla y los resultados de estos ejemplos se verificaron con una inversión numérica (Talbot) o, en los que tienen retardos, calculando numéricamente la integral (15.1) en varios valores reales de $s$.

### Ejemplo: valores inicial y final en el filtro de un alimentador de cd

Ejemplo original.
Se retoma el filtro *LC* del [capítulo 8](cap08-circuitos-de-segundo-orden.md) (ejemplo de la sección 8.6), con sus datos supuestos: un convertidor toma energía de un bus de 800 V a través de un inductor $L = 1\,\text{mH}$, con un resistor de amortiguamiento $R_d = 0.5\,\Omega$ en paralelo, y un capacitor $C = 2\,\text{mF}$ a tierra del lado del convertidor.
En $t = 0$ la carga pasa de 0 a 100 A.

- a) Escribir en $s$ la corriente del inductor y la caída de tensión de la carga.
- b) Calcular, sin invertir, los valores inicial y final y la pendiente inicial de la tensión.
- c) Invertir la corriente y compararla con la del capítulo 8.
- d) Repetir b) sin el resistor $R_d$, y analizar qué indica el teorema del valor final de la corriente de cortocircuito de 50 Hz de la sección 15.6.

![Esquema propio del ejemplo: a la izquierda, el bus de 800 V, una fuente de tensión con el + arriba, llega al nodo s; entre s y el nodo o hay dos ramas en paralelo, arriba el inductor L = 1 mH, recorrido por la corriente iL de s hacia o, y abajo el resistor Rd = 0.5 Ω, sobre el que se marca la caída v con el + del lado de s. Del nodo o bajan a tierra el capacitor C = 2 mF, con la tensión vo y el + arriba, y la carga del convertidor, una fuente de corriente de 100 u(t) A con la flecha hacia abajo.](img/cap15/esquema-filtro-lc.png)

*a) En $s$.*
Antes del escalón no circula corriente y el capacitor está a 800 V; interesan los apartamientos respecto de ese estado.
Sea $v = 800 - v_o$ la caída sobre el paralelo de $L$ y $R_d$.
Con la fuente de 800 V reemplazada por un cortocircuito (sólo interesan las variaciones), el escalón de carga $100/s$ ve en paralelo $R_d$, $sL$ y $1/(sC)$:

$$
V(s) = \frac{I_o}{s}\cdot\frac{1}{\dfrac{1}{R_d} + \dfrac{1}{sL} + sC}
= \frac{I_o/C}{s^2 + 2\alpha s + \omega_0^2},
\qquad
I_L(s) = \frac{V(s)}{sL} = \frac{I_o\,\omega_0^2}{s\left(s^2 + 2\alpha s + \omega_0^2\right)}
$$

con $I_o = 100\,\text{A}$, $I_o/C = 5 \times 10^4\,\text{V/s}$, $2\alpha = 1/(R_dC) = 1000\,\text{s}^{-1}$ y $\omega_0^2 = 1/(LC) = 5 \times 10^5\,\text{s}^{-2}$.

*b) Sin invertir.*
Los polos de $sI_L(s)$ y de $sV(s)$ son las raíces de $s^2 + 1000s + 5 \times 10^5$, $s = -500 \pm j500$: los dos en el semiplano izquierdo, así que el teorema del valor final vale.

| Magnitud | Teorema | Resultado |
|:--|:--|:--|
| $i_L(0^+)$ | $\lim_{s\to\infty} sI_L(s)$ | 0 A (la corriente del inductor no salta) |
| $v(0^+)$ | $\lim_{s\to\infty} sV(s)$ | 0 V (la tensión del capacitor no salta) |
| $dv/dt\,(0^+)$ | $\lim_{s\to\infty} s\,[sV(s) - v(0^+)]$ | $I_o/C = 50\,\text{V/ms}$ |
| $i_L(\infty)$ | $\lim_{s\to 0} sI_L(s)$ | $I_o\,\omega_0^2/\omega_0^2 = 100\,\text{A}$ |
| $v(\infty)$ | $\lim_{s\to 0} sV(s)$ | 0 V: $v_o$ vuelve a 800 V |

La pendiente inicial indica que en el primer instante el capacitor entrega solo los 100 A, y su tensión baja a razón de 50 V por milisegundo; el teorema del valor inicial aplicado a la derivada lo da sin cálculo adicional.

*c) La inversa.*
Con el cuadrado completo, $s^2 + 1000s + 5 \times 10^5 = (s + 500)^2 + 500^2$.
El coeficiente del polo en el origen es $sI_L(s)|_{s=0} = 100$, y el resto se obtiene igualando numeradores: $5 \times 10^7 = 100\,(s^2 + 1000s + 5 \times 10^5) + (Bs + C')\,s$ exige $B = -100$ y $C' = -10^5$.

$$
I_L(s) = \frac{100}{s} - \frac{100\,(s + 500)}{(s + 500)^2 + 500^2} - \frac{100 \cdot 500}{(s + 500)^2 + 500^2}
$$

$$
i_L(t) = 100 - 100\,e^{-500t}\left(\cos 500t + \text{sen}\,500t\right)\,\text{A}
$$

Es la misma corriente del capítulo 8, obtenida allí con la forma general de la respuesta subamortiguada y dos condiciones iniciales; aquí las condiciones se incorporaron automáticamente, porque las variables de estado partían de cero.
El máximo es 104.32 A a los 6.28 ms, y la tensión de la carga baja hasta 767.76 V a los 1.57 ms.

*d) Cuando el teorema no se aplica.*
Sin $R_d$, $\alpha = 0$ y

$$
I_L(s) = \frac{I_o\,\omega_0^2}{s\left(s^2 + \omega_0^2\right)} = \frac{100}{s} - \frac{100\,s}{s^2 + \omega_0^2},
\qquad
i_L(t) = 100\,(1 - \cos\omega_0 t)\,\text{A},
\qquad
\omega_0 = 707.1\,\text{rad/s}
$$

El límite $\lim_{s \to 0} sI_L(s)$ sigue dando 100 A, pero $sI_L(s)$ tiene polos en $\pm j\omega_0$ y la corriente no se asienta nunca: oscila entre 0 y 200 A a 112.5 Hz.
Los 100 A son el **valor medio** de la oscilación, no un valor final.
Lo mismo con la tensión: $V(s) = (I_o/C)/(s^2 + \omega_0^2)$ da $\lim sV = 0$, pero $v(t) = 70.71\,\text{sen}\,\omega_0 t$ V oscila sin atenuarse.

![Gráfica de la corriente del inductor durante 20 ms. Con Rd = 0.5 Ω sube desde cero, pasa apenas los 100 A y se asienta en 100 A; sin Rd oscila entre 0 y 200 A sin apagarse. Una línea de trazos marca los 100 A que da el límite de sI_L(s) cuando s tiende a cero en los dos casos.](img/cap15/grafica-valor-final.png)

La corriente de cortocircuito de la sección 15.6 es el caso extremo: su transformada tiene polos en $\pm j\omega$ (la fuente de 50 Hz) y en $-1/\tau$; $\lim_{s \to 0} sI(s) = 0$, pero la corriente queda oscilando con 14.1 kA de amplitud.
Lo único que el teorema calcula correctamente ahí es el valor final de la componente de cd (cero), aplicado sólo al término $k/(s + 1/\tau)$.

*Verificación.*
La inversión numérica (Talbot) de $I_L(s)$ y la integración directa del circuito coinciden con la fórmula de c) en todos los instantes probados; un análisis `.tran` en ngspice da 767.76 V a los 1.570 ms y 104.32 A a los 6.28 ms con $R_d$, y sin $R_d$ una corriente entre 0 y 200 A y una tensión mínima de 729.29 V.

*Interpretación.*
En un estudio de red, el teorema del valor final da, sin invertir, el estado final después de una maniobra, y coincide con un cálculo de régimen (aquí, el de cd con el inductor en cortocircuito).
Sin embargo, sólo es válido si la red alcanza un estado final.
Con una fuente de ca o con un modo sin amortiguar, el régimen no es un número sino una oscilación, y lo que corresponde es leer los polos: los que están sobre el eje $j\omega$ indican qué oscila indefinidamente y con qué frecuencia.

*Libro: sección 15.3, ecuaciones (15.7)–(15.46), tablas 15.1 y 15.2, figuras 15.3–15.9, ejemplos 15.3–15.7, pp. 679–690.*

## 15.4 Transformada inversa de Laplace

### Funciones racionales, polos y ceros

En los circuitos con elementos concentrados, todas las transformadas son cocientes de polinomios en $s$ con coeficientes reales:

$$
F(s) = \frac{N(s)}{D(s)}
\tag{15.47}
$$

Las raíces de $N(s)$ son los **ceros** de $F$; las de $D(s)$, sus **polos**.
Para invertir no se usa la integral (15.5) sino un procedimiento de dos pasos:

1. descomponer $F(s)$ en una suma de fracciones simples (**expansión en fracciones parciales**);
2. reconocer cada fracción en la tabla 15.2.

La expansión supone que $F$ es **propia**: grado de $N$ menor que grado de $D$.
Si no lo es, primero se divide, $F = Q(s) + R(s)/D(s)$; el cociente $Q(s)$ se invierte en impulsos y sus derivadas ($1 \Leftrightarrow \delta(t)$), como en el problema de práctica 15.8.
Cómo se calculan los coeficientes depende de cómo son los polos: simples, repetidos o complejos.

### 15.4.1 Polos simples

Si los $n$ polos son reales y distintos, $D(s) = (s + p_1)(s + p_2)\cdots(s + p_n)$ y

$$
F(s) = \frac{k_1}{s + p_1} + \frac{k_2}{s + p_2} + \cdots + \frac{k_n}{s + p_n}
\tag{15.49}
$$

Los coeficientes $k_i$ se llaman **residuos**.
Para aislar uno, por ejemplo $k_1$, se multiplica toda la expansión por su factor:

$$
(s + p_1)\,F(s) = k_1 + \frac{(s + p_1)\,k_2}{s + p_2} + \cdots + \frac{(s + p_1)\,k_n}{s + p_n}
\tag{15.50}
$$

y se evalúa en $s = -p_1$: como los polos son distintos, ningún denominador se anula y todos los términos menos el primero quedan multiplicados por cero.
En general,

$$
k_i = \left.(s + p_i)\,F(s)\right|_{s = -p_i}
\tag{15.52}
$$

Es el **método del residuo**, que el libro llama también teorema de Heaviside.
En la práctica se «tapa» el factor del polo en el denominador y se evalúa lo que queda.
Cada término da una exponencial:

$$
f(t) = \left(k_1e^{-p_1t} + k_2e^{-p_2t} + \cdots + k_ne^{-p_nt}\right)u(t)
\tag{15.53}
$$

### 15.4.2 Polos repetidos

Un polo de orden $n$ en $s = -p$ exige $n$ términos, uno por cada potencia:

$$
F(s) = \frac{k_n}{(s + p)^n} + \frac{k_{n-1}}{(s + p)^{n-1}} + \cdots + \frac{k_1}{s + p} + F_1(s)
\tag{15.54}
$$

donde $F_1$ reúne los demás polos.
Al multiplicar (15.54) por $(s + p)^n$ queda un polinomio en $(s + p)$, más un resto que se anula en el polo junto con sus primeras $n - 1$ derivadas:

$$
(s + p)^nF(s) = k_n + k_{n-1}(s + p) + \cdots + k_1(s + p)^{n-1} + (s + p)^nF_1(s)
$$

Evaluado en $s = -p$ sólo queda $k_n$ (15.55).
Derivando una vez desaparece $k_n$, y al evaluar queda $k_{n-1}$ (15.56); derivando $m$ veces, el término de $k_{n-m}$ queda multiplicado por $m!$, y de ahí resulta el factorial de la fórmula general:

$$
k_{n-m} = \frac{1}{m!}\,\frac{d^m}{ds^m}\left[(s + p)^nF(s)\right]_{s = -p},
\qquad m = 1, 2, \dots, n - 1
\tag{15.58}
$$

Cada potencia se invierte con

$$
\frac{1}{(s + a)^n} \;\Leftrightarrow\; \frac{t^{n-1}}{(n - 1)!}\,e^{-at}
\tag{15.59}
$$

de modo que un polo doble da un término $t\,e^{-pt}$ y uno triple, $t^2e^{-pt}/2$ (ecuación 15.60).
Las derivadas requieren cada vez más operaciones; en la práctica suele convenir obtener los coeficientes de menor orden con alguno de los métodos generales de más abajo.

### 15.4.3 Polos complejos

Los polos complejos de un polinomio real vienen siempre en pares conjugados.
Se pueden tratar como polos simples, con residuos complejos, o evitar la aritmética compleja con el método que el libro llama del **cuadrado total**: se deja el factor cuadrático entero,

$$
F(s) = \frac{A_1s + A_2}{s^2 + as + b} + F_1(s)
\tag{15.61}
$$

se completa el cuadrado, $s^2 + as + b = (s + \alpha)^2 + \beta^2$ (15.62), y se reescribe el numerador como $A_1(s + \alpha) + B_1\beta$ (15.63).
Quedan los dos pares de las senoides amortiguadas:

$$
f(t) = \left(A_1e^{-\alpha t}\cos\beta t + B_1e^{-\alpha t}\,\text{sen}\,\beta t\right)u(t) + f_1(t)
\tag{15.65}
$$

Los dos términos se pueden combinar en un solo coseno con fase, como en el capítulo 9: $A\cos\beta t + B\,\text{sen}\,\beta t = R\cos(\beta t - \theta)$, con $R = \sqrt{A^2 + B^2}$ y $\theta = \arctan(B/A)$ para $A > 0$.
Con los dos coeficientes negativos se saca primero el signo como factor común, como en el ejemplo 15.11.

!!! tip "El residuo complejo: un solo cálculo por par de polos"
    Si $s = -\alpha + j\beta$ es un polo simple con residuo $K = (s + \alpha - j\beta)F(s)|_{s=-\alpha+j\beta}$, el residuo del polo conjugado es $K^*$, y entre los dos dan

    $$
    Ke^{(-\alpha + j\beta)t} + K^*e^{(-\alpha - j\beta)t} = 2|K|\,e^{-\alpha t}\cos(\beta t + \angle K)
    $$

    Los dos términos son conjugados entre sí, y la suma de un número complejo y su conjugado es el doble de su parte real, $2\,\text{Re}\big[|K|\,e^{j\angle K}e^{(-\alpha + j\beta)t}\big]$.
    Una sola evaluación compleja da la amplitud y la fase del término.
    Cuando el par está sobre el eje $j\omega$ ($\alpha = 0$, $\beta = \omega$ de la fuente), ese término es el régimen permanente senoidal, y $2|K|\angle K$ es exactamente el fasor (de pico) que darían los métodos de los capítulos 9 y 10.

### Métodos generales y controles

Dos métodos sirven siempre, cualquiera sea el tipo de polo:

- **método algebraico:** se iguala $F(s)$ a la expansión con coeficientes desconocidos, se multiplica por el denominador común y se igualan los coeficientes de cada potencia de $s$; queda un sistema lineal;
- **valores particulares de $s$:** se evalúan los dos lados en tantos valores convenientes de $s$ como incógnitas haya (que no sean polos), y se resuelve el sistema.

Lo más eficiente suele ser combinarlos: residuos para los polos simples, y uno de estos dos métodos (o los teoremas del valor inicial y final) para los que faltan.
Cuando todos los coeficientes ya están, conviene un **control independiente**: evaluar los dos lados en un valor de $s$ que no se haya usado, o comparar $f(0^+)$ con $\lim_{s\to\infty}sF(s)$.

!!! note "Con software"
    El libro menciona MATLAB, Mathcad y Maple.
    En Python, `scipy.signal.residue(num, den)` devuelve residuos y polos (complejos incluidos) a partir de los coeficientes de los polinomios, y `scipy.signal.impulse` calcula la inversa numérica de una $F(s)$ racional; con ellos se verificaron todos los coeficientes de esta sección.

### Ejemplo 15.8 del libro: las fracciones ya dadas

Se pide (p. 693) la transformada inversa de

$$
F(s) = \frac{3}{s} - \frac{5}{s + 1} + \frac{6}{s^2 + 4}
$$

*Planteo.*
La función ya está descompuesta: por linealidad se invierte término a término con la tabla 15.2.
Los polos anticipan la forma del resultado: $s = 0$ da una constante, $s = -1$ una exponencial con constante de tiempo de 1 s, y $s = \pm j2$ una senoide de 2 rad/s que no se extingue.

*Ecuaciones.*
El tercer término se lleva a la forma del par del seno, que tiene $\omega$ en el numerador:

$$
\frac{3}{s} \Leftrightarrow 3\,u(t),
\qquad
\frac{5}{s + 1} \Leftrightarrow 5e^{-t},
\qquad
\frac{6}{s^2 + 4} = 3\cdot\frac{2}{s^2 + 2^2} \Leftrightarrow 3\,\text{sen}\,2t
$$

*Solución.*

$$
f(t) = \left(3 - 5e^{-t} + 3\,\text{sen}\,2t\right)u(t)
$$

*Verificación.*
El valor inicial coincide: $sF(s) = 3 - 5s/(s + 1) + 6s/(s^2 + 4)$ tiende a $3 - 5 + 0 = -2$ cuando $s \to \infty$, y $f(0^+) = 3 - 5 = -2$.
El teorema del valor final no se aplica, porque hay polos en $\pm j2$: la función queda oscilando entre 0 y 6 alrededor de 3.
En sentido directo, la integral (15.1) de $f(t)$ calculada numéricamente en $s = 1$ da 1.7000, igual a $3 - 5/2 + 6/5$.

??? example "Código del ejemplo 15.8"

    === "Python"

        ```python title="ejemplo_15_8.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_8.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_8.m"
        ```

### Ejemplo 15.9 del libro: tres polos simples

Se pide (pp. 693–694) $f(t)$, dada

$$
F(s) = \frac{s^2 + 12}{s(s + 2)(s + 3)}
$$

*Planteo.*
El grado del numerador (2) es menor que el del denominador (3): la función es propia y no hace falta dividir.
Los tres polos, $0$, $-2$ y $-3$, son reales y distintos, de modo que la expansión es la (15.49), con un residuo por polo, y cada residuo se calcula con (15.52).

*Ecuaciones.*

$$
\frac{s^2 + 12}{s(s + 2)(s + 3)} = \frac{A}{s} + \frac{B}{s + 2} + \frac{C}{s + 3}
$$

$$
A = \left.\frac{s^2 + 12}{(s + 2)(s + 3)}\right|_{s=0},
\qquad
B = \left.\frac{s^2 + 12}{s(s + 3)}\right|_{s=-2},
\qquad
C = \left.\frac{s^2 + 12}{s(s + 2)}\right|_{s=-3}
$$

*Solución.*

$$
A = \frac{12}{2 \cdot 3} = 2,
\qquad
B = \frac{4 + 12}{(-2)(1)} = -8,
\qquad
C = \frac{9 + 12}{(-3)(-1)} = 7
$$

$$
f(t) = \left(2 - 8e^{-2t} + 7e^{-3t}\right)u(t)
$$

*Verificación.*
Con un valor de $s$ que no se usó: en $s = 1$ el lado izquierdo vale $13/12 = 1.0833$, y el derecho, $2 - 8/3 + 7/4 = 1.0833$.
El valor inicial: $f(0^+) = 2 - 8 + 7 = 1$, igual a $\lim_{s\to\infty} sF(s) = 1$ (grado 3 sobre grado 3, con coeficientes principales iguales).
El valor final: los polos de $sF(s)$ son $-2$ y $-3$, el teorema vale, y $\lim_{s\to0} sF(s) = 12/6 = 2$, la constante de $f(t)$.
El método algebraico del libro lleva al sistema $12 = 6A$, $0 = 5A + 3B + 2C$, $1 = A + B + C$, con la misma solución.

??? example "Código del ejemplo 15.9"

    === "Python"

        ```python title="ejemplo_15_9.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_9.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_9.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 15.9, p. 694, dice $f(t) = (2 - 8e^{-2t} - 7e^{-3t})\,u(t)$; debe decir $+7e^{-3t}$, porque el residuo del polo en $-3$ es $C = +7$, como calcula el propio libro por los dos métodos, y con el signo impreso la función empezaría en $f(0^+) = -13$ en lugar de $\lim_{s\to\infty}sF(s) = 1$.

### Ejemplo 15.10 del libro: un polo doble

Se pide (pp. 694–695) la inversa de

$$
V(s) = \frac{10s^2 + 4}{s(s + 1)(s + 2)^2} = \frac{A}{s} + \frac{B}{s + 1} + \frac{C}{(s + 2)^2} + \frac{D}{s + 2}
$$

*Los tres coeficientes directos.*
Los polos simples y la potencia más alta del polo doble se obtienen tapando su factor:

$$
A = \left.\frac{10s^2 + 4}{(s + 1)(s + 2)^2}\right|_{s=0} = \frac{4}{4} = 1,
\qquad
B = \left.\frac{10s^2 + 4}{s(s + 2)^2}\right|_{s=-1} = \frac{14}{-1} = -14,
\qquad
C = \left.\frac{10s^2 + 4}{s(s + 1)}\right|_{s=-2} = \frac{44}{2} = 22
$$

*El cuarto, sin derivar.*
El libro obtiene $D$ con la derivada (15.56).
Más corto es usar el valor inicial: $V(s)$ tiene grado 2 sobre grado 4, así que $v(0^+) = \lim_{s\to\infty}sV(s) = 0$.
En la expansión, $v(0^+)$ es la suma de los coeficientes de los términos que no llevan $t$: $A + B + D = 0$, de donde $D = 14 - 1 = 13$.

*Inversa.*

$$
v(t) = \left(1 - 14e^{-t} + 13e^{-2t} + 22t\,e^{-2t}\right)u(t)
$$

*Controles.*
En $s = 1$, el lado izquierdo vale $14/(1 \cdot 2 \cdot 9) = 0.7778$ y el derecho $1 - 7 + 22/9 + 13/3 = 0.7778$.
La derivada inicial también coincide: $\lim_{s\to\infty}s^2V(s) = 10$, y de la fórmula, $v'(0^+) = 14 - 26 + 22 = 10$.
La inversión numérica de $V(s)$ reproduce $v(t)$ con un error del orden de $10^{-12}$.

??? example "Código del ejemplo 15.10"

    === "Python"

        ```python title="ejemplo_15_10.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_10.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_10.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 15.10, p. 695, dice $v(t) = (1 + 14e^{-t} + 13e^{-2t} + 22te^{-2t})\,u(t)$; debe decir $-14e^{-t}$, porque el residuo del polo en $-1$ es $B = -14$, como figura en la expansión de la línea anterior, y con el signo impreso $v(0^+)$ valdría $1 + 14 + 13 = 28$ en lugar de $\lim_{s\to\infty}sV(s) = 0$.

Los problemas de práctica 15.9 y 15.10 tienen las respuestas correctas, $e^{-t} + 3e^{-3t} - 4e^{-4t}$ y $2 - 3.25e^{-t} - 1.5te^{-t} + 2.25e^{-3t}$; la segunda es la inversa de la $G(s)$ del problema de práctica 15.7, y confirma sus valores inicial y final, 1 y 2.

### Ejemplo 15.11 del libro: un polo real y un par complejo

Se pide (pp. 695–697) la transformada inversa de la función del ejemplo 15.7:

$$
H(s) = \frac{20}{(s + 3)(s^2 + 8s + 25)}
$$

*Planteo.*
Los polos son $s = -3$ y el par $s = -4 \pm j3$ (ejemplo 15.7).
Para no operar con números complejos se deja el factor cuadrático entero, como en (15.61), con un numerador de primer grado $Bs + C$.
El coeficiente $A$ del polo real se calcula por residuo; $B$ y $C$, evaluando la igualdad en dos valores de $s$ que no sean polos, $s = 0$ y $s = 1$.
Después se completa el cuadrado y se invierte con los pares (15.21).

*Ecuaciones.*

$$
\frac{20}{(s + 3)(s^2 + 8s + 25)} = \frac{A}{s + 3} + \frac{Bs + C}{s^2 + 8s + 25},
\qquad
A = \left.\frac{20}{s^2 + 8s + 25}\right|_{s=-3} = \frac{20}{9 - 24 + 25} = 2
$$

$$
s = 0:\ \frac{20}{75} = \frac{A}{3} + \frac{C}{25}
\;\Longrightarrow\; 20 = 25A + 3C
$$

$$
s = 1:\ \frac{20}{4 \cdot 34} = \frac{A}{4} + \frac{B + C}{34}
\;\Longrightarrow\; 20 = 34A + 4B + 4C
$$

*Solución.*
Con $A = 2$, la primera ecuación da $C = (20 - 50)/3 = -10$, y la segunda, $B = (20 - 68 + 40)/4 = -2$.
El cuadrado completo es $s^2 + 8s + 25 = (s + 4)^2 + 3^2$, con $\alpha = 4$ y $\beta = 3$, y el numerador $2s + 10$ se reescribe como $2(s + 4) + 2 = 2(s + 4) + \tfrac23 \cdot 3$:

$$
H(s) = \frac{2}{s + 3} - \frac{2\,(s + 4)}{(s + 4)^2 + 3^2} - \frac23\cdot\frac{3}{(s + 4)^2 + 3^2}
$$

$$
h(t) = \left(2e^{-3t} - 2e^{-4t}\cos 3t - \tfrac23\,e^{-4t}\,\text{sen}\,3t\right)u(t)
$$

Los dos términos oscilantes se combinan en un solo coseno, con $R = \sqrt{2^2 + (2/3)^2} = 2.108$ y $\theta = \arctan\dfrac{2/3}{2} = 18.43^\circ$:

$$
h(t) = \left(2e^{-3t} - 2.108\,e^{-4t}\cos(3t - 18.43^\circ)\right)u(t)
$$

*Verificación.*
Con el residuo complejo de la sección 15.4.3, sin pasar por $B$ ni $C$: en el polo $s = -4 + j3$, tapando su factor,

$$
K = \left.\frac{20}{(s + 3)(s + 4 + j3)}\right|_{s=-4+j3} = \frac{20}{(-1 + j3)(j6)} = \frac{20}{-18 - j6} = -1 + j0.3333 = 1.0541\angle 161.57^\circ
$$

El término del par es $2|K|\,e^{-4t}\cos(3t + \angle K) = 2.108\,e^{-4t}\cos(3t + 161.57^\circ)$, que es $-2.108\,e^{-4t}\cos(3t - 18.43^\circ)$ porque $161.57^\circ = 180^\circ - 18.43^\circ$.
El comienzo coincide con el ejemplo 15.7: $h(0) = 2 - 2 = 0$ y $h'(0^+) = -6 + 8 - 2 = 0$.
En $t = 1\,\text{s}$ las dos formas de $h(t)$ dan 0.1341, y la inversión numérica de $H(s)$, el mismo valor.

??? example "Código del ejemplo 15.11"

    === "Python"

        ```python title="ejemplo_15_11.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_11.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_11.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 15.11, p. 696, ecuación (15.11.4), primera línea, dice $20 = A(s^3 + 8s + 25) + (Bs + C)(s + 3)$; debe decir $A(s^2 + 8s + 25)$, porque al multiplicar $A/(s + 3)$ por $(s + 3)(s^2 + 8s + 25)$ queda el factor cuadrático, y con $s^3$ el lado derecho tendría grado 3 y no se podría igualar a la constante 20; la segunda línea de la ecuación ya lo escribe correctamente.

!!! warning "Errata del libro"
    Ejemplo 15.11, p. 696, dice «que no son los polos de $F(s)$»; debe decir de $H(s)$, porque la función del ejemplo es $H(s)$ y en él no se define ninguna $F(s)$.

### Ejemplo: la conexión de un banco de capacitores, con polos complejos

Ejemplo original.
Se retoma la conexión del banco de 6 Mvar del [capítulo 8](cap08-circuitos-de-segundo-orden.md) (ejemplo de la sección 8.5), con sus datos supuestos: barra de 13.2 kV, 50 Hz, potencia de cortocircuito de 250 MVA con $X/R = 10$, de donde por fase $L_s = 2.2185\,\text{mH}$, $R_s = 0.0697\,\Omega$ y $C = 109.61\,\mu\text{F}$.
El banco está descargado y el interruptor cierra cuando la tensión de fase pasa por su pico $V_m = 10.778\,\text{kV}$.

- a) Con el modelo del capítulo 8 (la fuente reemplazada por un escalón de valor $V_m$), obtener $i(t)$ y la tensión del banco $v_C(t)$ por fracciones parciales.
- b) Con la fuente real $V_m\cos\omega t$, obtener $i(t)$ en forma cerrada, y separar el régimen de 50 Hz del transitorio.
- c) Comparar los picos de los dos modelos y explicar la diferencia.

![Esquema propio del ejemplo, por fase: la fuente vs de la red, con el + arriba, entrega la corriente i a través de Rs = 0.0697 Ω, Ls = 2.2185 mH y un interruptor que cierra en t = 0, hasta el banco, un capacitor C = 109.61 µF a tierra con la tensión vC y el + arriba, descargado, vC(0) = 0. Al pie, los dos modelos de la fuente: a) vs = Vm, un escalón; b) vs = Vm cos ωt.](img/cap15/esquema-conexion-banco.png)

*a) Un par de polos complejos.*
Con el banco y la inductancia descargados, el circuito serie da

$$
I(s) = \frac{V_m/s}{R_s + sL_s + \dfrac{1}{sC}} = \frac{V_m/L_s}{s^2 + 2\alpha s + \omega_0^2} = \frac{V_m/L_s}{(s + \alpha)^2 + \omega_d^2}
$$

con $\alpha = R_s/(2L_s) = 15.71\,\text{s}^{-1}$, $\omega_0 = 1/\sqrt{L_sC} = 2027.9\,\text{rad/s}$ (322.7 Hz) y $\omega_d = \sqrt{\omega_0^2 - \alpha^2} = 2027.8\,\text{rad/s}$.
Ya está en la forma del seno amortiguado:

$$
i(t) = \frac{V_m}{\omega_dL_s}\,e^{-\alpha t}\,\text{sen}\,\omega_dt = 2395.7\,e^{-15.71t}\,\text{sen}\,2027.8t\ \text{A}
$$

La tensión del banco es $V_C(s) = I(s)/(sC)$, que suma un polo en el origen:

$$
V_C(s) = \frac{V_m\,\omega_0^2}{s\left[(s + \alpha)^2 + \omega_d^2\right]}
= \frac{V_m}{s} - \frac{V_m\,(s + 2\alpha)}{(s + \alpha)^2 + \omega_d^2}
$$

El residuo en el origen, $V_m$, es el valor final; el numerador del término cuadrático se obtiene al igualar coeficientes ($s^2$: $0 = V_m + A_1$; $s$: $0 = 2\alpha V_m + A_2$).
Escribiendo $s + 2\alpha = (s + \alpha) + (\alpha/\omega_d)\,\omega_d$:

$$
v_C(t) = V_m\left[1 - e^{-\alpha t}\left(\cos\omega_dt + \frac{\alpha}{\omega_d}\,\text{sen}\,\omega_dt\right)\right]
$$

El pico de la corriente es 2367 A a los 0.771 ms, y el de la tensión, $1.976\,V_m = 21.30\,\text{kV}$ en $t = \pi/\omega_d = 1.549\,\text{ms}$: los valores del capítulo 8.

*b) Con la fuente senoidal: dos pares de polos.*
En el capítulo 8 este caso se resolvió sólo con una simulación.
En $s$ no requiere más trabajo que el anterior: la fuente $V_m\cos\omega t$ se transforma en $V_m s/(s^2 + \omega^2)$, y

$$
I(s) = \frac{V_m\,s}{s^2 + \omega^2}\cdot\frac{sC}{L_sCs^2 + R_sCs + 1}
= \frac{(V_m/L_s)\,s^2}{\left(s^2 + \omega^2\right)\left[(s + \alpha)^2 + \omega_d^2\right]}
$$

Hay dos pares de polos complejos: $\pm j\omega = \pm j314.16$, aportados por la fuente, y $-\alpha \pm j\omega_d = -15.71 \pm j2027.8$, aportados por el circuito.
Con el residuo complejo de la sección 15.4.3, una evaluación por par:

| Par de polos | Residuo $K$ (polo de arriba) | Término $2\lvert K\rvert e^{-\alpha t}\cos(\beta t + \angle K)$ |
|:--|:--|:--|
| $\pm j314.16$ | $190.13\angle 89.86^\circ$ A | $380.26\cos(\omega t + 89.86^\circ)$ A |
| $-15.71 \pm j2027.8$ | $1227.32\angle{-90.02^\circ}$ A | $2454.64\,e^{-15.71t}\cos(2027.8t - 90.02^\circ)$ A |

El primer término es el régimen permanente: 380.26 A de pico, adelantados casi 90° respecto de la tensión, como corresponde a un capacitor.
Coincide con el fasor $V_m/[R_s + j(\omega L_s - 1/(\omega C))] = 380.26\angle 89.86^\circ$ A de los capítulos 9 y 10: el residuo en $j\omega$ **es** el análisis fasorial.
El segundo es el transitorio de 323 Hz, que se extingue con la constante de tiempo $1/\alpha = 64\,\text{ms}$.
En $t = 0$ los dos cosenos valen casi cero y se cancelan exactamente, como debe ser para una corriente de inductor que parte de cero.

![Gráfica de la corriente de conexión con la fuente senoidal durante 10 ms. Arriba, la corriente total comienza en cero y llega a 2.34 kA a los 0.76 ms, oscilando a 323 Hz. Abajo, sus dos términos: la oscilación de 323 Hz, de unos 2.45 kA de amplitud, que decae lentamente, y la corriente de régimen de 50 Hz, de 0.38 kA de pico.](img/cap15/grafica-banco-dos-pares.png)

El primer pico de la corriente total es 2335 A a los 0.759 ms, y la tensión máxima del banco, obtenida igual con $V_C = I/(sC)$, es $1.909\,V_m = 20.58\,\text{kV}$ a los 1.514 ms: los valores de la simulación del capítulo 8.

*c) Por qué difieren los dos modelos.*
La amplitud del transitorio con la fuente real (2454.6 A) es mayor que la del modelo de cd (2395.7 A) en el factor

$$
\frac{1}{1 - \omega^2/\omega_0^2} = \frac{1}{1 - Q/S_{cc}} = \frac{1}{1 - 6/250} = 1.0246
$$

que aparece al evaluar el residuo en $-\alpha + j\omega_d$: respecto del modelo de cd, la transformada de la fuente está multiplicada por $s^2/(s^2 + \omega^2)$, y en ese polo ese factor vale $\omega_d^2/(\omega_d^2 - \omega^2) \approx 1.0246$.
Es la misma elevación de tensión que produce un banco en su barra, citada en el capítulo 8; $\omega^2/\omega_0^2 = (\omega L_s)(\omega C) = Q/S_{cc}$.
Aun así, el pico total es menor que en el modelo de cd, porque el término de 50 Hz, que parte de cero y va hacia valores negativos, le resta 89 A a los 0.76 ms, y porque en 1.5 ms la tensión de la fuente ya bajó al 89 % de su pico.

*Verificación.*
Los residuos se calcularon con `scipy.signal.residue` y la suma de los cuatro términos coincide con la integración directa de la ecuación del circuito (diferencia menor que $10^{-9}$ A en los primeros 10 ms); la inversión numérica de $I(s)$ y $V_C(s)$ del modelo de cd coincide con las fórmulas de a).
Un análisis `.tran` en ngspice da 2366.8 A y 21.296 kV con la fuente de cd, y 2335.4 A y 20.579 kV con la fuente coseno, en los mismos instantes.

*Interpretación.*
El dominio $s$ separa lo que en el tiempo aparece mezclado: cada par de polos es un fenómeno físico, con su frecuencia y su amortiguamiento.
Los polos de la fuente dan lo que calcularía un flujo de potencia o un análisis fasorial; los del circuito, el transitorio de la maniobra, cuya frecuencia $f_0 = f\sqrt{S_{cc}/Q}$ depende de la potencia de cortocircuito de la barra, es decir, de la topología de la red en el instante de la maniobra.

*Libro: sección 15.4, ecuaciones (15.47)–(15.65), ejemplos 15.8–15.11, pp. 690–697.*

## 15.5 Integral de convolución

### Respuesta al impulso y convolución

Un circuito lineal e invariante en el tiempo queda caracterizado por completo por su **respuesta al impulso** $h(t)$: la salida cuando la entrada es $\delta(t)$ y el circuito parte del reposo.
Cualquier entrada $x(t)$ se puede considerar como una sucesión de impulsos de área $x(\lambda)\,d\lambda$ aplicados en cada instante $\lambda$; cada uno produce una copia de $h$ retrasada y escalada, y la salida es la suma de todas:

$$
y(t) = \int_{-\infty}^{\infty} x(\lambda)\,h(t - \lambda)\,d\lambda = x(t) * h(t)
\tag{15.66, 15.67}
$$

Es la **integral de convolución** (el libro la llama también integral de superposición, por esa interpretación).
El orden es indiferente, $x * h = h * x$ (15.68): con el cambio de variable $\mu = t - \lambda$, la integral de $x(\lambda)\,h(t - \lambda)$ se convierte en la de $h(\mu)\,x(t - \mu)$ sobre el mismo intervalo.
Por eso se puede voltear y desplazar cualquiera de las dos funciones.

Con las dos hipótesis habituales en circuitos, los límites se acortan:

- si la entrada empieza en $t = 0$ ($x = 0$ para $t < 0$), el límite inferior pasa a ser 0;
- si el sistema es **causal** (no responde antes de ser excitado: $h(t) = 0$ para $t < 0$), el factor $h(t - \lambda)$ se anula para $\lambda > t$, y el límite superior pasa a ser $t$.

$$
y(t) = \int_0^t x(\lambda)\,h(t - \lambda)\,d\lambda
\tag{15.70}
$$

!!! warning "Errata del libro"
    Sección 15.5, p. 698, define la respuesta al impulso causal «es decir, $h(t) = 0$ para $t > 0$»; debe decir **para $t < 0$**, porque un sistema causal no puede responder antes del impulso, y es $h(t - \lambda) = 0$ para $t - \lambda < 0$ lo que el mismo párrafo usa a continuación; con $h = 0$ para $t > 0$ la respuesta al impulso sería nula después del impulso.

Algunas propiedades que el libro lista y que ahorran cálculos: la convolución es conmutativa, distributiva respecto de la suma y asociativa; convolucionar con $\delta(t)$ deja la función igual, con $\delta(t - t_0)$ la retrasa $t_0$, y con $u(t)$ la integra desde $-\infty$ hasta $t$.

### El teorema de convolución

La razón por la que la convolución está en este capítulo:

$$
\mathcal{L}[f_1(t) * f_2(t)] = F_1(s)\,F_2(s)
\tag{15.72}
$$

**Convolucionar en el tiempo es multiplicar en $s$.**
La demostración tiene tres pasos.
Se escribe $F_1(s)$ con la variable de integración $\lambda$ y se introduce $F_2(s)$ en la integral:

$$
F_1(s)\,F_2(s) = \int_{0^-}^{\infty} f_1(\lambda)\left[F_2(s)\,e^{-s\lambda}\right]d\lambda
\tag{15.74}
$$

Por el desplazamiento en el tiempo, el corchete es la transformada de $f_2$ retrasada $\lambda$, es decir $\int_{0^-}^{\infty} f_2(t - \lambda)\,u(t - \lambda)\,e^{-st}\,dt$.
Se reemplaza y se cambia el orden de integración; el escalón retrasado, nulo para $\lambda > t$, recorta la integral interior a $0 \le \lambda \le t$:

$$
F_1(s)\,F_2(s) = \int_{0^-}^{\infty}\left[\int_{0}^{t} f_1(\lambda)\,f_2(t - \lambda)\,d\lambda\right]e^{-st}\,dt
\tag{15.77}
$$

El corchete es la convolución (15.71), y la integral exterior, su transformada.
Con $Y(s) = H(s)X(s)$, la respuesta al impulso es la inversa de la función de transferencia $H(s)$, y la salida para cualquier entrada se obtiene multiplicando transformadas.

!!! warning "Errata del libro"
    Ecuaciones (15.75) a (15.77), p. 699, dicen $\int_{0^-}^\infty f_2(t - \lambda)u(t - \lambda)\,e^{-s\lambda}\,dt$ (y lo mismo dentro de las integrales dobles de (15.76) y (15.77)); debe decir $e^{-st}\,dt$, porque la integral es la transformada (15.1) en la variable $t$, y con $e^{-s\lambda}$, constante respecto de $t$, no sería una transformada de Laplace y el resultado (15.78) no se seguiría.

El ejemplo del libro: con $x(t) = 4e^{-t}$ y $h(t) = 5e^{-2t}$, el producto $20/[(s + 1)(s + 2)]$ tiene residuos $20$ y $-20$, y $h * x = 20(e^{-t} - e^{-2t})$ (ecuación 15.79).
En el tiempo, la misma operación es $\int_0^t 4e^{-\lambda}\,5e^{-2(t - \lambda)}\,d\lambda = 20e^{-2t}\int_0^t e^{\lambda}\,d\lambda = 20e^{-2t}(e^{t} - 1)$, el mismo resultado.

La convolución en el tiempo conserva su utilidad en dos situaciones.
Son los casos en que el producto de transformadas es laborioso de invertir, o en que una de las funciones es un registro medido (una corriente de falla grabada por un registrador, por ejemplo) y no tiene transformada explícita: la convolución numérica de un registro con la respuesta al impulso de la red da la respuesta, sin ajustar ninguna fórmula.

### El procedimiento gráfico

Para calcular (15.70) a mano, el libro propone cuatro pasos:

1. **voltear:** reflejar $h(\lambda)$ respecto del eje vertical, $h(-\lambda)$;
2. **desplazar:** trasladarla $t$ hacia la derecha, $h(t - \lambda)$;
3. **multiplicar:** formar el producto $x(\lambda)\,h(t - \lambda)$;
4. **integrar:** el área de ese producto es $y(t)$ para ese $t$.

El nombre viene del primer paso:

> «El término convolución significa “voltear”.» (p. 697)

Se repite para cada intervalo de $t$ en que cambia la forma de la superposición, y los resultados de intervalos vecinos tienen que empalmar sin saltos (si las dos funciones no tienen impulsos, la convolución es continua): es el control natural del método.
Conviene voltear la función más simple; en el ejemplo 15.13 del libro, voltear el escalón en lugar de la rampa ahorra cálculos.

### Ejemplo 15.12 del libro: dos pulsos

Se pide (pp. 700–701) la convolución $y(t) = x_1(t) * x_2(t)$ de los dos pulsos de la figura 15.10: $x_1$ vale 2 entre $t = 0$ y $t = 1$, y $x_2$ vale 1 entre $t = 1$ y $t = 3$.

![Figura 15.10: las dos señales del ejemplo 15.12; x1(t) vale 2 entre t = 0 y t = 1, y x2(t) vale 1 entre t = 1 y t = 3; las dos son nulas fuera de esos intervalos.](img/cap15/fig-15-10.png)

*Planteo.*
Se voltea y desplaza $x_1$, el pulso más corto.
Como $x_1(t - \lambda) = 2$ cuando $0 < t - \lambda < 1$, es decir para $t - 1 < \lambda < t$, el pulso volteado es una ventana de altura 2 y ancho 1 cuyo borde derecho está en $\lambda = t$.
El otro pulso, $x_2(\lambda) = 1$, ocupa $1 < \lambda < 3$.
El producto vale $2 \times 1$ donde los dos se superponen y cero fuera: $y(t)$ es 2 por la longitud de la intersección de los intervalos $(t - 1,\ t)$ y $(1,\ 3)$.
Hay cinco casos, según la posición de la ventana.

*Ecuaciones.*

- Para $t < 1$ la ventana no llega al pulso: no hay superposición.
- Para $1 < t < 2$ la ventana entra: se superponen entre 1 y $t$, y $y = \int_1^t 2\,d\lambda$.
- Para $2 < t < 3$ la ventana está entera dentro del pulso: $y = \int_{t-1}^{t} 2\,d\lambda$.
- Para $3 < t < 4$ la ventana deja el pulso: se superponen entre $t - 1$ y 3, y $y = \int_{t-1}^{3} 2\,d\lambda$.
- Para $t > 4$ la ventana ya pasó: no hay superposición.

*Solución.*

$$
y(t) = \begin{cases}
0, & t \le 1 \\
2\,(t - 1), & 1 \le t \le 2 \\
2, & 2 \le t \le 3 \\
2\,(4 - t), & 3 \le t \le 4 \\
0, & t \ge 4
\end{cases}
$$

Es un trapecio.
Los tramos empalman sin saltos (0 en $t = 1$, 2 en $t = 2$ y en $t = 3$, 0 en $t = 4$), como debe ocurrir cuando ninguna de las dos funciones tiene impulsos.
El resultado es distinto de cero entre la suma de los comienzos, $0 + 1$, y la suma de los finales, $1 + 3$.

*Verificación.*
En $s$, sin gráficos, con la compuerta del ejemplo 15.5: $X_1(s) = 2\,(1 - e^{-s})/s$ y $X_2(s) = (e^{-s} - e^{-3s})/s$, de modo que

$$
Y(s) = X_1(s)\,X_2(s) = \frac{2\,(e^{-s} - e^{-2s} - e^{-3s} + e^{-4s})}{s^2}
$$

Cada término es una rampa retrasada: $y(t) = 2\,[(t - 1)u(t - 1) - (t - 2)u(t - 2) - (t - 3)u(t - 3) + (t - 4)u(t - 4)]$, con pendientes $2$, $0$, $-2$ y $0$ a partir de $t = 1$, 2, 3 y 4: el mismo trapecio.
En $t = 1.5$, 2.5 y 3.5 s vale 1, 2 y 1, igual que la convolución calculada numéricamente.
El área del trapecio, 4, es el producto de las áreas de los pulsos, $2 \times 2$, como exige $Y(0) = X_1(0)\,X_2(0)$.

??? example "Código del ejemplo 15.12"

    === "Python"

        ```python title="ejemplo_15_12.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_12.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_12.m"
        ```

### Ejemplo 15.13 del libro: convolución con un escalón

Se pide (pp. 702–703) la convolución $y(t) = g(t) * u(t)$, con $g(t) = t$ entre 0 y 1 y cero fuera (figura 15.16).

![Figura 15.16: arriba, g(t), una rampa que sube de 0 a 1 entre t = 0 y t = 1 y cae a cero; abajo, el escalón unitario u(t).](img/cap15/fig-15-16.png)

*Planteo.*
Conviene voltear el escalón, la función más simple.
Volteado y desplazado, $u(t - \lambda)$ vale 1 para $\lambda < t$ y cero después: multiplicar por él es recortar $g(\lambda)$ en $\lambda = t$.
Entonces $y(t)$ es el área de $g$ entre 0 y $t$, y hay dos casos: $t$ dentro de la rampa o más allá de su final.

*Ecuaciones.*

$$
0 \le t \le 1:\ y(t) = \int_0^t \lambda\,d\lambda,
\qquad
t \ge 1:\ y(t) = \int_0^1 \lambda\,d\lambda
$$

*Solución.*

$$
y(t) = \begin{cases}
t^2/2, & 0 \le t \le 1 \\
1/2, & t \ge 1
\end{cases}
$$

Después de $t = 1$ el área ya no crece y queda en $1/2$, el área total del triángulo.
Con el otro orden (voltear $g$) se llega a lo mismo con más trabajo, porque $g(t - \lambda) = t - \lambda$ para $t - 1 < \lambda < t$ y tanto el integrando como los límites dependen de $t$: $\int_0^t (t - \lambda)\,d\lambda = t^2/2$ y $\int_{t-1}^{t} (t - \lambda)\,d\lambda = 1/2$.

*Verificación.*
En $s$, convolucionar con $u(t)$ es dividir por $s$.
Como en el ejemplo 15.6, $g(t) = t\,u(t) - (t - 1)\,u(t - 1) - u(t - 1)$, y

$$
Y(s) = \frac{G(s)}{s} = \frac{1}{s^3} - \frac{e^{-s}}{s^3} - \frac{e^{-s}}{s^2}
\quad\Longrightarrow\quad
y(t) = \frac{t^2}{2} - \left[\frac{(t - 1)^2}{2} + (t - 1)\right]u(t - 1)
$$

Para $t > 1$ el corchete vale $(t - 1)(t + 1)/2 = (t^2 - 1)/2$, y queda $y = 1/2$.
En $t = 0.5$, 1 y 2 s la integral numérica de $g$ da 0.125, 0.5 y 0.5.

??? example "Código del ejemplo 15.13"

    === "Python"

        ```python title="ejemplo_15_13.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_13.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_13.m"
        ```

Dos problemas de práctica de la sección sirven de control.
En el 15.13 la respuesta es $3(1 - e^{-t})$ entre 0 y 1 y $3(e - 1)e^{-t}$ después.
En el 15.14, con $H(s) = 2/(s + 2)$ y $V_s = 10/(s + 1)$, resulta $v_o = 20(e^{-t} - e^{-2t})$ V, el mismo par de (15.79).

!!! warning "Errata del libro"
    Problema de práctica 15.13, p. 703, dice «Dadas $g(t)$ y $f(t)$ en la figura 15.34»; debe decir **figura 15.20**, porque la figura 15.34 es la del problema 15.22 y la del problema de práctica, en la misma página, está numerada 15.20.

!!! warning "Errata del libro"
    Problema de práctica 15.14, p. 705, dice «la señal que se muestra en la figura 15.15b)»; debe decir **figura 15.25b)**, porque la figura 15.15 es el resultado del problema de práctica 15.12 y no tiene inciso b), y la excitación $10e^{-t}$ está dibujada en la figura 15.25b).

### Ejemplo 15.14 del libro: un pulso en un circuito *RL*

Una fuente de corriente entrega un pulso de 1 A que dura 2 s a un resistor de 1 Ω en paralelo con un inductor de 1 H; se pide la corriente $i_o$ del inductor (pp. 703–705).

![Figura 15.21: a) una fuente de corriente is(t), con la flecha hacia arriba, en paralelo con un resistor de 1 Ω y un inductor de 1 H; la corriente io baja por el inductor. b) La excitación is(t): un pulso de 1 A entre t = 0 y t = 2 s.](img/cap15/fig-15-21.png)

*Respuesta al impulso.*
El divisor de corriente en $s$ da $H(s) = I_o/I_s = R/(R + sL) = 1/(s + 1)$, de modo que $h(t) = e^{-t}u(t)$: la constante de tiempo es $L/R = 1\,\text{s}$.

*Primero en $s$.*
El pulso es $u(t) - u(t - 2)$, con transformada $(1 - e^{-2s})/s$.
Entonces

$$
I_o(s) = \frac{1 - e^{-2s}}{s(s + 1)} = \left(1 - e^{-2s}\right)\left(\frac{1}{s} - \frac{1}{s + 1}\right)
$$

y, por desplazamiento en el tiempo,

$$
i_o(t) = \left(1 - e^{-t}\right)u(t) - \left(1 - e^{-(t-2)}\right)u(t - 2)
$$

Para $t > 2$ los dos términos se combinan: $e^{-(t-2)} - e^{-t} = (e^2 - 1)\,e^{-t}$.

*Después por convolución.*
Volteando el pulso (que es la función más simple) y desplazándolo $t$, la ventana de ancho 2 recorre $h(\lambda) = e^{-\lambda}$:

- para $0 < t < 2$ la ventana cubre de 0 a $t$, e $i_o = \int_0^t e^{-\lambda}\,d\lambda = 1 - e^{-t}$;
- para $t > 2$ cubre de $t - 2$ a $t$, e $i_o = \int_{t-2}^{t} e^{-\lambda}\,d\lambda = (e^2 - 1)\,e^{-t}$.

Los dos caminos coinciden, y empalman en $t = 2$ con $i_o = 1 - e^{-2} = 0.8647\,\text{A}$.
Es la carga y descarga de un inductor del capítulo 7: sube hacia 1 A con $\tau = 1\,\text{s}$ mientras dura el pulso, y cuando el pulso termina la corriente se descarga por el resistor (0.318 A en $t = 3$ s).
La convolución numérica del pulso con $e^{-t}$ y la integración de $L\,di_o/dt = R(i_s - i_o)$ reproducen los mismos valores.

??? example "Código del ejemplo 15.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap15/ejemplo_15_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_15_14.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_14.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_14.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 15.14, p. 705, ecuación (15.14.6), segunda línea, dice $(1 - e^{-t})[u(t - 2) - u(t)] - (1 - e^2e^{-t})\,u(t - 2)$; debe decir $(1 - e^{-t})\,u(t) - (1 - e^2e^{-t})\,u(t - 2)$, porque el primer término, (15.14.4), vale desde $t = 0$ para todo $t$, y con el corchete impreso daría $-(1 - e^{-t})$ entre 0 y 2 (una corriente negativa) y $e^2e^{-t} - 1$ después, en lugar del resultado de la tercera línea.

!!! warning "Errata del libro"
    Ecuación (15.14.8), p. 705, termina con «$t \ge 0$»; debe decir $t \ge 2$, porque esa integral se planteó para el intervalo en que la ventana va de $t - 2$ a $t$, como repite (15.14.9).

### Ejemplo: la tensión transitoria de restablecimiento como convolución con una rampa

Ejemplo original.
Se retoma la tensión transitoria de restablecimiento (TTR) del [capítulo 8](cap08-circuitos-de-segundo-orden.md) (ejemplo de la sección 8.7), con sus datos supuestos: el interruptor de un alimentador de la barra de 13.2 kV ($L_s = 2.2185\,\text{mH}$ por fase) despeja una falla franca en sus bornes; del lado de la barra hay 20 nF a tierra y una resistencia de amortiguamiento de 1000 Ω.
Allí se planteó el circuito con la fuente reemplazada por una de cd.
Aquí se llega al mismo resultado por otro camino, que es el que se usa para redes complejas: la TTR se obtiene **convolucionando** la corriente que el interruptor deja de conducir con la respuesta al impulso de la barra.

- a) Justificar por superposición que la TTR es la respuesta de la red pasiva a una corriente inyectada en los bornes del interruptor.
- b) Calcular la respuesta al impulso $z(t)$ de la impedancia vista desde los bornes.
- c) Aproximar la corriente interrumpida por una rampa y calcular la TTR como convolución, en el tiempo y en $s$.

![Esquema propio del ejemplo, la red real por fase: la fuente Vm cos ωt, con el + arriba, alimenta la barra a través de Ls = 2.2185 mH; de la barra bajan a tierra el capacitor C = 20 nF y el resistor R = 1000 Ω; a la derecha, el interruptor que abre en t = 0 lleva la corriente de falla if hacia la falla franca en sus bornes, y entre sus contactos se marca la TTR v, con el + del lado de la barra.](img/cap15/esquema-ttr-red.png)

*a) Superposición.*
Después del corte, el estado de la red es la suma de dos estados.
El primero es el de antes del corte prolongado en el tiempo, como si el interruptor siguiera conduciendo la corriente de falla $i_f(t)$: en él la tensión entre los contactos es cero, porque la falla está en los bornes.
El segundo es la red con la fuente apagada (la fuente de tensión en cortocircuito) a la que se le inyecta, en los bornes, una corriente $-i_f(t)$ que anula la del primer estado: la suma de los dos da corriente nula por el interruptor abierto, como debe ser.
Por eso la tensión entre los contactos, la TTR, es la respuesta del segundo estado: $v(t) = z(t) * i_{\text{iny}}(t)$, con $z(t)$ la respuesta al impulso de la impedancia vista desde los bornes.
Este razonamiento, llamado a veces método de inyección de corriente, no figura en el libro; es la superposición del capítulo 4, con el interruptor reemplazado por una fuente de corriente que lleva la corriente que corresponde a cada estado.

![Esquema propio del segundo estado: con la fuente apagada, Ls = 2.2185 mH queda de la barra a tierra, en paralelo con C = 20 nF y R = 1000 Ω; en los bornes, una fuente de corriente iiny con la flecha hacia arriba inyecta la rampa S t, y la tensión v que produce, con el + arriba, es la TTR. Z(s) es la impedancia de ese paralelo vista desde los bornes.](img/cap15/esquema-ttr-inyeccion.png)

*b) La respuesta al impulso de la barra.*
Con la fuente apagada, desde los bornes se ven $L_s$, $C$ y $R$ en paralelo:

$$
Z(s) = \frac{1}{\dfrac{1}{sL_s} + sC + \dfrac{1}{R}} = \frac{s/C}{s^2 + 2\alpha s + \omega_0^2},
\qquad
\alpha = \frac{1}{2RC} = 25\,000\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{L_sC}} = 150\,126\,\text{rad/s}
$$

Escribiendo el numerador como $(s + \alpha) - \alpha$ y usando las senoides amortiguadas (15.21), con $\omega_d = 148\,030\,\text{rad/s}$:

$$
z(t) = \frac{1}{C}\,e^{-\alpha t}\left(\cos\omega_dt - \frac{\alpha}{\omega_d}\,\text{sen}\,\omega_dt\right)
$$

En $t = 0^+$ vale $1/C = 50\,\Omega/\mu\text{s}$: un impulso de corriente carga instantáneamente el capacitor, que después se descarga oscilando a través de $L_s$ y $R$.

*c) La corriente interrumpida es una rampa.*
La corriente de falla, limitada por $L_s$, tiene un pico $I_p = V_m/(\omega L_s) = 15\,464\,\text{A}$, y el interruptor la corta en un cero.
Cerca de ese cero, $I_p\,\text{sen}\,\omega t \approx I_p\,\omega\,t$: una rampa de pendiente

$$
S = \omega I_p = \frac{V_m}{L_s} = 4.858\,\text{A}/\mu\text{s}
$$

En los 21 µs que tarda la TTR en llegar a su pico, $\omega t = 0.0067\,\text{rad}$, y el seno y la rampa difieren en menos de una parte en $10^5$.
La TTR es entonces

$$
v(t) = \int_0^t z(\lambda)\,S\,(t - \lambda)\,d\lambda
$$

y la figura muestra los cuatro pasos para el instante del pico: $z(\lambda)$, la rampa volteada y desplazada, $S(t - \lambda)$, y su producto, cuya área neta es la TTR en ese instante.
La parte negativa del producto, después de 9.5 µs (donde $z$ cambia de signo, $\tan\omega_dt = \omega_d/\alpha$), es la que limita el pico.

![Gráfica en dos paneles. A la izquierda, para t = 21.2 µs, la respuesta al impulso z(λ) en ohm por microsegundo, que comienza en 50 y oscila amortiguada hacia valores negativos; la rampa volteada S(t − λ), que baja de 103 A a cero; y su producto sombreado, positivo hasta los 9.5 µs y negativo después. A la derecha, la tensión v(t) que resulta de la convolución durante 100 µs: comienza en cero con pendiente nula, llega a 17.12 kV a los 21.2 µs y oscila amortiguada alrededor de Vm = 10.78 kV.](img/cap15/grafica-ttr-convolucion.png)

En $s$ el cálculo es una multiplicación: la rampa es $S/s^2$, y como $S/C = V_m/(L_sC) = V_m\,\omega_0^2$,

$$
V(s) = Z(s)\,\frac{S}{s^2} = \frac{V_m\,\omega_0^2}{s\left(s^2 + 2\alpha s + \omega_0^2\right)}
$$

Es la misma forma que $V_C(s)$ en la conexión del banco (sección 15.4), y se invierte igual:

$$
v(t) = V_m\left[1 - e^{-\alpha t}\left(\cos\omega_dt + \frac{\alpha}{\omega_d}\,\text{sen}\,\omega_dt\right)\right]
$$

El pico está en $t = \pi/\omega_d = 21.22\,\mu\text{s}$ y vale $1.588\,V_m = 17.12\,\text{kV}$, con una velocidad media de crecimiento de 0.81 kV/µs: el resultado del capítulo 8.

*Verificación.*
La convolución numérica de $z(t)$ con la rampa, con un paso de 1 ns y la regla del rectángulo, da 17.121 kV a los 21.22 µs, 0.015 % por encima del valor exacto por el error de discretización; con el seno completo en lugar de la rampa, el resultado cambia en menos de 1 V.
La inversión numérica de $Z(s)$ coincide con $z(t)$.
En ngspice, una fuente de corriente en rampa de 4.858 A/µs inyectada en el paralelo de $L_s$, $C$ y $R$ da un pico de 17.118 kV a los 21.22 µs, y el circuito con la fuente real $V_m\cos\omega t$ detrás de $L_s$, el del capítulo 8, da 17.118 kV en el mismo instante.

*Interpretación.*
El capítulo 8 obtuvo la TTR reemplazando la fuente por una de cd; aquí se obtuvo sin considerar la fuente, sólo con la impedancia de la barra y la pendiente de la corriente cortada.
Ese segundo método se extiende a redes grandes: la impedancia vista desde los bornes de un interruptor depende de qué líneas, cables y transformadores están conectados a la barra, es decir, de la topología, y cada cambio de topología cambia $z(t)$ y con ella la TTR que el interruptor debe soportar.
El comienzo parabólico de la TTR, $v \approx St^2/(2C)$ en los primeros microsegundos, muestra además que la capacidad junto al interruptor es la que fija la pendiente inicial.

*Libro: sección 15.5, ecuaciones (15.66)–(15.79), figuras 15.10–15.25, ejemplos 15.12–15.14, pp. 697–705.*

## 15.6 Aplicación de las ecuaciones integrodiferenciales

### El método

El libro marca esta sección como opcional, pero es la que integra todo lo anterior.
Una ecuación integrodiferencial lineal con coeficientes constantes se resuelve en cuatro pasos:

1. transformar cada término, con (15.23)–(15.25) para las derivadas y (15.28) para las integrales; las condiciones iniciales entran en este paso;
2. despejar la incógnita: queda un cociente de polinomios;
3. expandir en fracciones parciales;
4. invertir con la tabla.

Frente al método de los capítulos 7 y 8 (respuesta natural más forzada, y dos constantes ajustadas con las condiciones iniciales), la diferencia es de orden: aquí las condiciones iniciales se usan al principio, y no es necesario proponer la forma de la respuesta forzada.
Con una fuente senoidal eso reduce el trabajo, como muestra el ejemplo del cortocircuito.

### Ejemplo 15.15 del libro: una ecuación de segundo orden

Resolver $v'' + 6v' + 8v = 2u(t)$ con $v(0) = 1$ y $v'(0) = -2$ (pp. 706–707).

*Transformada.*
Con (15.24) y (15.23),

$$
\left[s^2V - s\,v(0) - v'(0)\right] + 6\left[sV - v(0)\right] + 8V = \frac{2}{s}
$$

Las condiciones iniciales aportan $s\,v(0) + v'(0) + 6v(0) = s + 4$, y queda

$$
(s^2 + 6s + 8)\,V(s) = s + 4 + \frac{2}{s}
\quad\Longrightarrow\quad
V(s) = \frac{s^2 + 4s + 2}{s(s + 2)(s + 4)}
$$

*Fracciones parciales.*
Tres polos simples, tres residuos:

$$
\left.\frac{s^2 + 4s + 2}{(s + 2)(s + 4)}\right|_{s=0} = \frac{2}{8},
\qquad
\left.\frac{s^2 + 4s + 2}{s(s + 4)}\right|_{s=-2} = \frac{-2}{-4},
\qquad
\left.\frac{s^2 + 4s + 2}{s(s + 2)}\right|_{s=-4} = \frac{2}{8}
$$

$$
v(t) = \left(\frac14 + \frac12\,e^{-2t} + \frac14\,e^{-4t}\right)u(t)
$$

*Tres controles independientes.*
Las condiciones iniciales: $v(0) = \tfrac14 + \tfrac12 + \tfrac14 = 1$ y $v'(0) = -1 - 1 = -2$.
El valor final: con los polos de $sV(s)$ en $-2$ y $-4$, el teorema vale y da $\lim_{s\to0}sV(s) = 2/8 = 1/4$, que es también el régimen de cd de la ecuación ($8v = 2$).
La integración numérica de la ecuación coincide con la fórmula a $10^{-12}$.
Los exponentes $-2$ y $-4$ son las raíces de $s^2 + 6s + 8$, la ecuación característica del capítulo 8: el denominador de la transformada siempre contiene los polos naturales del circuito, más los de la excitación.

??? example "Código del ejemplo 15.15"

    === "Python"

        ```python title="ejemplo_15_15.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_15.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_15.m"
        ```

### Ejemplo 15.16 del libro: una ecuación integrodiferencial

Se pide (p. 707) la función $y(t)$ que cumple

$$
\frac{dy}{dt} + 5y(t) + 6\int_0^t y(\tau)\,d\tau = u(t),
\qquad y(0) = 2
$$

*Planteo.*
La incógnita aparece derivada, sin derivar e integrada.
La derivada se transforma con (15.23), que incorpora la condición inicial; la integral desde 0, con (15.28); el escalón es $1/s$.
Queda una ecuación algebraica en $Y(s)$.
Tiene la forma de la ecuación de una malla *RLC* serie, $L\,di/dt + Ri + (1/C)\int i\,dt = v$: la derivada corresponde al inductor, la integral al capacitor.

*Ecuaciones.*

$$
\left[sY(s) - 2\right] + 5Y(s) + \frac{6}{s}\,Y(s) = \frac{1}{s}
$$

Multiplicando por $s$ y pasando la condición inicial al lado derecho:

$$
(s^2 + 5s + 6)\,Y(s) = 2s + 1
$$

*Solución.*
El denominador se factoriza en $(s + 2)(s + 3)$, dos polos simples:

$$
Y(s) = \frac{2s + 1}{(s + 2)(s + 3)} = \frac{A}{s + 2} + \frac{B}{s + 3},
\qquad
A = \left.\frac{2s + 1}{s + 3}\right|_{s=-2} = \frac{-3}{1} = -3,
\qquad
B = \left.\frac{2s + 1}{s + 2}\right|_{s=-3} = \frac{-5}{-1} = 5
$$

$$
y(t) = \left(-3e^{-2t} + 5e^{-3t}\right)u(t)
$$

El polo en el origen que aporta el escalón se canceló al multiplicar por $s$: la respuesta no tiene término constante, y $\lim_{s\to0} sY(s) = 0$.
En la malla *RLC*, es el capacitor el que impide una corriente permanente con una fuente de cd.

*Verificación.*
Se sustituye el resultado en la ecuación original, término por término:

| Término | Constante | Coeficiente de $e^{-2t}$ | Coeficiente de $e^{-3t}$ |
|:--|:--|:--|:--|
| $dy/dt$ | 0 | $6$ | $-15$ |
| $5y$ | 0 | $-15$ | $25$ |
| $6\int_0^t y\,d\tau$ | $-9 + 10 = 1$ | $9$ | $-10$ |
| Suma | 1 | 0 | 0 |

La suma es 1 para todo $t > 0$, el escalón del lado derecho.
La condición inicial se cumple, $y(0) = -3 + 5 = 2$, y la pendiente inicial $y'(0^+) = 6 - 15 = -9$ es la que da la ecuación en $t = 0^+$, $1 - 5 \times 2 - 0$.
La integración numérica de la ecuación da $y(1) = -0.1571$, igual que la fórmula.

??? example "Código del ejemplo 15.16"

    === "Python"

        ```python title="ejemplo_15_16.py"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_15_16.m"
        --8<-- "src/course/apuntes/cap15/ejemplo_15_16.m"
        ```

Dos problemas de práctica de la sección sirven de control.
En el 15.15, con $v(0) = v'(0) = 1$ y excitación $e^{-t}$, $V(s) = (s^2 + 6s + 6)/[(s + 1)(s + 2)^2]$, que da $e^{-t} + 2te^{-2t}$ (el residuo simple del polo doble resulta nulo).
En el 15.16, $Y(s) = 2s/[(s + 1)(s + 2)(s + 3)]$ y $y = -e^{-t} + 4e^{-2t} - 3e^{-3t}$, que empieza en cero como pide $y(0) = 0$.

### Ejemplo: la componente de cd de una corriente de cortocircuito, en $s$

Ejemplo original.
Se retoma el cortocircuito del [capítulo 7](cap07-circuitos-de-primer-orden.md) (ejemplo de la sección 7.9), con sus datos supuestos: barra de 13.2 kV, 50 Hz, corriente de cortocircuito trifásico de 10 kA eficaces y constante de tiempo de la red $\tau = L/R = 45\,\text{ms}$.
Por fase, $V_m = 10.778\,\text{kV}$, $|Z| = 0.7621\,\Omega$, $R = 0.05377\,\Omega$, $X = \omega L = 0.7602\,\Omega$ y $L = 2.4198\,\text{mH}$.
La falla ocurre en el instante en que la tensión de la fase vale $V_m\,\text{sen}\,\alpha$; antes, la corriente de carga es despreciable frente a la de falla.

- a) Resolver $L\,di/dt + Ri = V_m\,\text{sen}(\omega t + \alpha)$, con $i(0) = 0$, por fracciones parciales, para un ángulo $\alpha$ cualquiera.
- b) Dar los números para $\alpha = 0$ y compararlos con los del capítulo 7.
- c) Explicar con los polos por qué el ángulo de cierre determina la componente de cd.

![Esquema propio del ejemplo, por fase: la red vista desde la barra, una fuente Vm sen(ωt + α) con el + arriba en serie con R = 0.05377 Ω y L = 2.4198 mH (13.2 kV, 50 Hz, τ = L/R = 45 ms), lleva la corriente i hacia la barra; de la barra a la línea inferior, un interruptor que cierra en t = 0 representa la falla franca; antes de la falla, i(0) = 0.](img/cap15/esquema-cortocircuito.png)

*a) Transformada y fracciones parciales.*
Con la tabla 15.2 (con la $\omega$ que le falta en la fila del seno con fase),

$$
V(s) = V_m\,\frac{s\,\text{sen}\,\alpha + \omega\cos\alpha}{s^2 + \omega^2},
\qquad
(sL + R)\,I(s) - L\,i(0^-) = V(s)
\quad\Longrightarrow\quad
I(s) = \frac{V(s)}{L\,(s + a)},
\qquad a = \frac{R}{L} = \frac{1}{\tau}
$$

$I(s)$ tiene tres polos: $-a$, del circuito, y $\pm j\omega$, de la fuente.

$$
I(s) = \frac{k}{s + a} + \frac{K}{s - j\omega} + \frac{K^*}{s + j\omega}
$$

El residuo del polo del circuito es la transformada de la fuente evaluada en ese polo:

$$
k = \left.(s + a)\,I(s)\right|_{s=-a} = \frac{V(-a)}{L} = \frac{V_m\,(\omega L\cos\alpha - R\,\text{sen}\,\alpha)}{R^2 + \omega^2L^2} = I_m\,\text{sen}(\theta - \alpha)
$$

con $I_m = V_m/\sqrt{R^2 + \omega^2L^2}$ y $\theta = \arctan(\omega L/R)$; el último paso usa $\omega L = |Z|\,\text{sen}\,\theta$ y $R = |Z|\cos\theta$.
El residuo del polo $j\omega$ se obtiene con la misma brevedad, porque $(s\,\text{sen}\,\alpha + \omega\cos\alpha)/(2j\omega)$ evaluado en $s = j\omega$ es $e^{j\alpha}/(2j)$:

$$
K = \frac{V_m\,e^{j\alpha}}{2j\,(R + j\omega L)} = \frac{I_m}{2}\,e^{\,j(\alpha - \theta - 90^\circ)}
$$

que, con la regla del residuo complejo de la sección 15.4, da $2|K|\cos(\omega t + \angle K) = I_m\,\text{sen}(\omega t + \alpha - \theta)$.
Sumando:

$$
i(t) = I_m\left[\text{sen}(\omega t + \alpha - \theta) + \text{sen}(\theta - \alpha)\,e^{-t/\tau}\right]
$$

la fórmula del capítulo 7, que allí necesitó proponer una forzada senoidal (tomada del capítulo 9) y ajustar la constante de la natural con $i(0) = 0$.
Aquí no se propuso nada: la forzada resultó del par de polos de la fuente, y su fase, del residuo, que es el fasor $\mathbf{V}/\mathbf{Z}$ dividido por $2j$.

*b) Números para $\alpha = 0$.*

| Magnitud | Valor |
|:--|:--|
| $a = 1/\tau$ | 22.22 $\text{s}^{-1}$ |
| $I_m$, $\theta$ | 14.142 kA, 85.954° |
| $k = I_m\,\text{sen}\,\theta$ (cd inicial) | 14.107 kA |
| $K$ (polo $+j\omega$) | $-7053.4 - j498.9 = 7071.1\angle{-175.95^\circ}$ A |
| Pico de $i(t)$ | 25.52 kA a los 9.59 ms ($\kappa = 1.804$) |
| $i$ a los 50 ms (cd: 4.64 kA) | 18.75 kA |
| $i$ a los 60 ms y a los 100 ms | $-10.39$ kA y $-12.58$ kA |

Por el método algebraico (cuadrado total) se llega a lo mismo: el par $\pm j\omega$ da $(As + B)/(s^2 + \omega^2)$ con $A = -k = -14.107\,\text{kA}$ y $B/\omega = I_m\cos\theta = 997.9\,\text{A}$, es decir $-14.107\cos\omega t + 0.998\,\text{sen}\,\omega t$ kA $= I_m\,\text{sen}(\omega t - \theta)$.

*c) El ángulo de cierre y los polos.*
La componente de cd es el término del polo del circuito, y su amplitud $k = V(-a)/L$ depende de la fuente sólo a través de $V(-a)$:

| Ángulo de la falla $\alpha$ | $k = I_m\,\text{sen}(\theta - \alpha)$ |
|:--|:--|
| $0^\circ$ (cruce por cero de la tensión) | 14.107 kA |
| $30^\circ$ | 11.718 kA |
| $\theta = 85.95^\circ$ | 0: la corriente comienza en régimen |
| $\theta - 90^\circ = -4.05^\circ$ | 14.142 kA, el máximo posible, $I_m$ |

![Gráfica de la corriente de cortocircuito durante 100 ms para dos ángulos de falla. Con α = 0 la corriente comienza en cero, llega a 25.52 kA a los 9.59 ms y se vuelve simétrica a medida que la componente de cd, dibujada a trazos desde 14.1 kA, decae con τ = 45 ms. Con α = θ la corriente es simétrica desde el primer instante, con 14.1 kA de amplitud.](img/cap15/grafica-cortocircuito-angulo.png)

Si la transformada de la fuente tiene un **cero** en el polo del circuito ($V(-a) = 0$), el transitorio desaparece.
Es la idea de las maniobras sincronizadas: un interruptor que controla el instante de cierre puede evitar la componente de cd de una conexión, o la corriente de conexión de un banco (cerrando con tensión nula entre contactos, como se comentó en el capítulo 8).

*El teorema del valor final, otra vez.*
$\lim_{s\to0}sI(s) = 0$, pero la corriente no tiende a cero: $I(s)$ tiene polos en $\pm j\omega$.
Aplicado sólo al término $k/(s + a)$, el teorema indica, correctamente, que la componente de cd se extingue.

*Verificación.*
Los residuos de `scipy.signal.residue` coinciden con $k$ y $K$; la inversa numérica (`scipy.signal.impulse`) y la integración directa de la ecuación reproducen $i(t)$ con errores menores que $10^{-6}$ A en 120 ms, para todos los ángulos de la tabla.
Un análisis `.tran` en ngspice del circuito *RL* con la fuente senoidal da el pico de 25.52 kA a los 9.59 ms y 18.75 kA, $-10.39$ kA y $-12.58$ kA a los 50, 60 y 100 ms.

*Interpretación.*
En un estudio de cortocircuito, la parte de ca es la que calcula el análisis fasorial de la red (los polos $\pm j\omega$), y la componente de cd es el residuo del polo $-R/L$ de la red vista desde la falla.
En una red con varias ramas, cada constante de tiempo es un polo, y la componente de cd es una suma de exponenciales; las normas de cálculo de cortocircuito (la IEC 60909, por ejemplo, citada aquí sólo como referencia) la reemplazan por una sola $X/R$ equivalente, que es una forma de conservar sólo el polo dominante.

*Libro: sección 15.6, ejemplos 15.15 y 15.16, pp. 705–707.*

## 15.7 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Definición | $F(s) = \int_{0^-}^\infty f(t)e^{-st}\,dt$, $s = \sigma + j\omega$ | (15.1), (15.2) |
| Linealidad | $a_1f_1 + a_2f_2 \Leftrightarrow a_1F_1 + a_2F_2$ | (15.7) |
| Escalamiento | $f(at) \Leftrightarrow F(s/a)/a$ | (15.12) |
| Desplazamiento en el tiempo | $f(t - a)u(t - a) \Leftrightarrow e^{-as}F(s)$ | (15.17) |
| Desplazamiento en frecuencia | $e^{-at}f(t) \Leftrightarrow F(s + a)$ | (15.19) |
| Derivación | $f' \Leftrightarrow sF - f(0^-)$; $f'' \Leftrightarrow s^2F - sf(0^-) - f'(0^-)$ | (15.23), (15.24) |
| Integración | $\int_0^t f \Leftrightarrow F/s$ | (15.28) |
| Derivación en frecuencia | $tf(t) \Leftrightarrow -dF/ds$ | (15.33) |
| Función periódica | $F(s) = F_1(s)/(1 - e^{-Ts})$ | (15.40) |
| Valor inicial | $f(0^+) = \lim_{s\to\infty}sF(s)$ | (15.42) |
| Valor final | $f(\infty) = \lim_{s\to0}sF(s)$, sólo con los polos de $sF$ a la izquierda | (15.44) |
| Polos simples | $k_i = (s + p_i)F(s)\rvert_{s=-p_i}$ | (15.52) |
| Polo de orden $n$ | $k_{n-m} = \frac{1}{m!}\frac{d^m}{ds^m}[(s + p)^nF]_{s=-p}$; $1/(s + a)^n \Leftrightarrow t^{n-1}e^{-at}/(n - 1)!$ | (15.58), (15.59) |
| Par complejo | $Ke^{pt} + K^*e^{p^*t} = 2\lvert K\rvert e^{-\alpha t}\cos(\beta t + \angle K)$ | (15.65) |
| Convolución | $y = \int_0^t x(\lambda)h(t - \lambda)\,d\lambda$; $f_1 * f_2 \Leftrightarrow F_1F_2$ | (15.70), (15.72) |

Ideas que conviene retener:

- Derivar es multiplicar por $s$ e integrar es dividir por $s$, con las condiciones iniciales en $0^-$; por eso una ecuación integrodiferencial se vuelve algebraica.
- Cada polo de la transformada es un término de la respuesta: polos reales, exponenciales; repetidos, exponenciales multiplicadas por potencias de $t$; complejos, senoides amortiguadas; sobre el eje $j\omega$, senoides permanentes.
- Los polos de la excitación dan la respuesta forzada, y los del circuito, la natural; el residuo en $j\omega$ es el fasor de los capítulos 9 y 10.
- El residuo del polo del circuito es la transformada de la fuente evaluada en ese polo: si se anula, no hay transitorio (maniobras sincronizadas).
- El teorema del valor final sólo vale si $f$ se asienta; con polos en el eje $j\omega$ da el valor medio de una oscilación, y con polos a la derecha, un valor sin significado.
- Después de invertir, los teoremas de los valores inicial y final son el control más rápido de los coeficientes.
- La convolución con la respuesta al impulso da la salida para cualquier entrada, incluso un registro medido; en $s$ es un producto.
- Los transitorios de maniobra de los capítulos 7 y 8 (cortocircuito, conexión de un banco, TTR) se obtienen en $s$ con los mismos valores, y con fuente senoidal sin esfuerzo adicional.

## Para practicar

Problemas del libro (pp. 709–714), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 15.2 y 15.3 Definición y propiedades | [15.2](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-2), [15.7](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-7), [15.10](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-10), [15.19](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-19), [15.25](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-25), [15.26](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-26) | 15.1 a 15.26 |
| 15.4 Transformada inversa | [15.27](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-27), [15.28](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-28), [15.30](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-30), [15.33](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-33), [15.40](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-40) | 15.27 a 15.40 |
| 15.5 Integral de convolución | [15.42](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-42), [15.45](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-45), [15.46](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-46), [15.47](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-47) | 15.41 a 15.49 |
| 15.6 Ecuaciones integrodiferenciales | [15.50](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-50), [15.51](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-51), [15.54](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-54), [15.58](../respuestas/cap15-introduccion-a-la-transformada-de-laplace.md#p15-58) | 15.50 a 15.60 |

Los problemas marcados con asterisco, como de mayor complejidad, son el 15.39, el 15.41, el 15.49 y el 15.53.
El capítulo no tiene problemas de mayor extensión.

Los más cercanos a los temas de estos apuntes: el 15.2 (las transformadas de $\cos(\omega t + \theta)$ y $\text{sen}(\omega t + \theta)$, donde se puede comprobar la fila corregida de la tabla 15.2); el 15.24 a 15.26 (valores inicial y final; en los dos incisos del 15.26 hay polos en el semiplano derecho, un par complejo en $0.16 \pm j1.17$ en el a y uno real en $s = 2$ en el b, que invalidan el teorema del valor final); el 15.40 (un par complejo con el resultado escrito como coseno con fase, como el residuo complejo de la sección 15.4); el 15.47 (respuesta al impulso y respuesta al escalón de una función de transferencia); y el 15.50 (una ecuación de segundo orden con excitación senoidal, que deja un régimen permanente y un transitorio, como el ejemplo del cortocircuito).

Las preguntas de repaso de las pp. 708–709 sirven como autoevaluación rápida.
