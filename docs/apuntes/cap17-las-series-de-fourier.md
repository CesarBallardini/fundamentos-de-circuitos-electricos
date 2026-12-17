# Capítulo 17: Las series de Fourier

Desde el capítulo 9 todas las fuentes de ca fueron senoidales, y el análisis fasorial resolvía el estado estable a una sola frecuencia.
Este capítulo extiende ese análisis a cualquier excitación **periódica**: una onda cuadrada, un diente de sierra, la corriente de un rectificador.
La herramienta es la **serie de Fourier**, que escribe una función periódica como una componente de cd más una suma de senoides cuyas frecuencias son múltiplos enteros de la fundamental.
Con la excitación descompuesta así, cada término se resuelve con fasores a su propia frecuencia y las respuestas se suman por superposición.
El libro presenta la **serie trigonométrica** y su forma de amplitud y fase, el uso de la **simetría** para ahorrar cálculos, la respuesta de un circuito a una excitación periódica, la **potencia promedio** y el **valor rms** de una señal con muchas armónicas, la **serie exponencial**, el análisis de Fourier con **PSpice** y dos aplicaciones: los analizadores de espectro y los filtros.

Para el curso de optimización de topología de redes, este capítulo es la teoría de las **armónicas**.
Un convertidor electrónico (un rectificador, un variador de velocidad, un inversor fotovoltaico) toma de la red una corriente periódica pero no senoidal; su serie de Fourier es su **espectro armónico**, y de ella se obtienen la **distorsión armónica total** (THD), el valor eficaz que calienta los conductores y el factor de potencia.
Un **flujo de potencia armónico** es la sección 17.4 aplicada a una red: un circuito fasorial por cada orden armónico, con la carga no lineal como fuente de corriente, y la potencia total como suma de las potencias de cada armónica (sección 17.5).
Los apuntes anteriores ya usaron estas ideas sin demostrarlas: el [capítulo 10](cap10-analisis-senoidal-en-estado-estable.md) resolvió la quinta armónica en la red de tres barras, el [capítulo 11](cap11-analisis-de-potencia-de-ca.md) calculó el valor eficaz y la THD de una corriente con armónicos, el [capítulo 12](cap12-circuitos-trifasicos.md) trató el neutro de un sistema de cuatro hilos y el [capítulo 14](cap14-respuestas-en-frecuencia.md) diseñó un filtro sintonizado de quinta armónica.
Aquí se muestra el origen de esas armónicas y la razón de sus órdenes.

!!! note "Convenciones de estos apuntes"
    El libro usa $n$ para el orden armónico y escribe las amplitudes como valores de pico ($A_n$, $V_n$, $I_n$), con la potencia $\tfrac12 V_nI_n\cos(\theta_n - \phi_n)$; así se mantiene en los ejemplos del libro.
    Los ejemplos originales de redes, como los del capítulo 11, dan las armónicas en **valores eficaces** (es como las informan los instrumentos y las normas), y entonces la potencia de cada armónica es $V_nI_n\cos(\cdot)$, sin el $\tfrac12$.
    En los ejemplos originales la red es de 50 Hz, así que la armónica de orden $n$ tiene $50n$ Hz; en una red de 60 Hz los órdenes son los mismos.
    Los fasores de las armónicas se escriben con el coseno como referencia, como en el capítulo 9.

## Objetivos

Al terminar el capítulo se puede:

- calcular los coeficientes $a_0$, $a_n$ y $b_n$ de la serie trigonométrica de una función periódica, y pasarlos a la forma de amplitud y fase;
- dibujar los espectros de amplitud y de fase, y explicar el fenómeno de Gibbs en una suma parcial;
- reconocer la simetría par, impar y de media onda, y anticipar qué coeficientes se anulan;
- obtener el estado estable de un circuito excitado por una fuente periódica, resolviendo un circuito fasorial por armónica y sumando las respuestas;
- calcular la potencia promedio como suma de las potencias de cada armónica, el valor rms con el teorema de Parseval, la THD y el factor de potencia de una corriente distorsionada;
- escribir la serie exponencial y relacionar $c_n$ con $a_n$, $b_n$ y $A_n$; calcular los $c_n$ con una FFT;
- obtener los coeficientes de Fourier con el análisis `.four` de ngspice (o el de PSpice), interpretar su salida en seno y ángulo y evitar sus errores numéricos;
- explicar qué armónicas produce un rectificador de seis pulsos, por qué las terceras armónicas se suman en el neutro y por qué la corriente de conexión de un transformador tiene segunda armónica.

## 17.1 Introducción

El método del capítulo se resume en un diagrama: la excitación periódica se descompone en senoides, cada senoide se resuelve con fasores y las respuestas se recomponen en el tiempo.

```mermaid
flowchart LR
    A["Excitación periódica<br/>f(t) = f(t + T)"] -->|"análisis de Fourier<br/>(17.2, 17.3, 17.6)"| B["cd + armónicas<br/>a₀, Aₙ∠φₙ"]
    B -->|"un circuito fasorial<br/>por armónica (17.4)"| C["Respuesta de cada<br/>armónica"]
    C -->|"superposición"| D["Respuesta en estado<br/>estable y(t)"]
    B -->|"Parseval (17.5)"| E["P, valor rms, THD"]
```

Hay que tener presente dos límites del método:

- Da sólo el **estado estable**: la serie representa una señal que existe desde siempre, y el transitorio de conexión no aparece (el ejemplo 17.13 del libro lo muestra).
- Necesita un circuito **lineal**: la superposición de las respuestas de cada armónica es la del capítulo 4. En una red, la carga no lineal no se analiza con la serie; se la reemplaza por las fuentes de corriente armónica que inyecta, y lo lineal es la red.

*Libro: sección 17.1, p. 756.*

## 17.2 Series trigonométricas de Fourier

### La serie y sus coeficientes

Una función es **periódica** de período $T$ si se repite cada $T$ segundos:

$$
f(t) = f(t + nT), \qquad n \text{ entero}
\tag{17.1}
$$

El teorema de Fourier dice que una función periódica de interés práctico, con frecuencia fundamental $\omega_0 = 2\pi/T$, se puede escribir como

$$
f(t) = \underbrace{a_0}_{\text{cd}} + \underbrace{\sum_{n=1}^{\infty} \left(a_n\cos n\omega_0t + b_n\,\text{sen}\,n\omega_0t\right)}_{\text{ca}}
\tag{17.3}
$$

la **serie trigonométrica de Fourier**.
Los términos de frecuencia $n\omega_0$ son la **armónica** $n$-ésima (impar o par según $n$); la de $n = 1$ es la **fundamental**.
Las constantes $a_0$, $a_n$ y $b_n$ son los **coeficientes de Fourier**, y calcularlos se llama **análisis de Fourier**.
El término $a_0$ es la componente de cd: como cada senoide promedia cero en un período, $a_0$ es el **valor promedio** de $f(t)$.

Para que la serie converja bastan las **condiciones de Dirichlet**: $f(t)$ tiene un solo valor en cada punto, un número finito de discontinuidades finitas y de máximos y mínimos en cada período, y $\int_{t_0}^{t_0+T}|f(t)|\,dt$ es finita.
Son condiciones suficientes, no necesarias, y las cumple cualquier tensión o corriente que se pueda medir.

### Cómo se aísla cada coeficiente

El fundamento son las integrales de la (17.4) del libro: en un período, el seno y el coseno de cualquier armónica promedian cero, y el producto de dos senoides de **distinto** orden también.
Sólo el cuadrado de una senoide tiene integral no nula: $\int_0^T \cos^2 n\omega_0t\,dt = \int_0^T \text{sen}^2\,n\omega_0t\,dt = T/2$.
Se dice que las funciones $\cos n\omega_0t$ y $\text{sen}\,n\omega_0t$ son **ortogonales** en un período.

Por eso, para obtener un coeficiente se multiplica (17.3) por la senoide que lo acompaña y se integra en un período: todos los demás términos se anulan.

$$
a_0 = \frac{1}{T}\int_0^T f(t)\,dt
\tag{17.6}
$$

$$
a_n = \frac{2}{T}\int_0^T f(t)\cos n\omega_0t\,dt
\tag{17.8}
$$

$$
b_n = \frac{2}{T}\int_0^T f(t)\,\text{sen}\,n\omega_0t\,dt
\tag{17.9}
$$

El intervalo de integración puede ser cualquier período, de $t_0$ a $t_0 + T$; muchas veces conviene el simétrico, de $-T/2$ a $T/2$.
El 2 de (17.8) y (17.9) compensa el $T/2$ de la integral del cuadrado; en (17.6) no hay cuadrado y el factor es $1/T$.

Es la misma idea que la de medir la potencia promedio en el capítulo 11: multiplicar dos señales y promediar «filtra» la componente común a las dos.
Un instrumento que mide armónicas hace exactamente esto, con muestras en lugar de integrales.

### Forma de amplitud y fase

Agrupando el seno y el coseno de cada armónica en un solo coseno se obtiene la **forma de amplitud y fase**:

$$
f(t) = a_0 + \sum_{n=1}^{\infty} A_n\cos(n\omega_0t + \phi_n)
\tag{17.10}
$$

con

$$
a_n = A_n\cos\phi_n,
\qquad
b_n = -A_n\,\text{sen}\,\phi_n,
\qquad
A_n = \sqrt{a_n^2 + b_n^2},
\qquad
\phi_n = -\tan^{-1}\frac{b_n}{a_n}
\tag{17.13}
$$

La forma más segura de no equivocar el cuadrante es la compleja:

$$
A_n\angle\phi_n = a_n - jb_n
\tag{17.14}
$$

es decir, el **fasor** de la armónica $n$ es $a_n - jb_n$, con el coseno como referencia, igual que en el capítulo 9.
El gráfico de $A_n$ en función de $n\omega_0$ es el **espectro de amplitud**, y el de $\phi_n$, el **espectro de fase**; los dos forman el **espectro de frecuencia**, llamado también espectro de líneas o de barras porque sólo existe en las frecuencias $n\omega_0$.

!!! tip "El cuadrante de la fase"
    $\tan^{-1}(b_n/a_n)$ no distingue $a_n - jb_n$ de $-a_n + jb_n$.
    Con $a_n < 0$ hay que sumar 180°, como en el ejemplo 17.2 del libro; con una calculadora o con Python, `numpy.angle(a - 1j*b)` (o `atan2(-b, a)`) da el ángulo en el cuadrante correcto.

### Integrales y valores que se usan siempre

El libro reúne en (17.15) las primitivas de $\cos at$, $\text{sen}\,at$, $t\cos at$ y $t\,\text{sen}\,at$, y en la tabla 17.1 los valores en múltiplos de $\pi$, que conviene tener a mano:

| Expresión | Valor |
|:--|:--|
| $\text{sen}\,n\pi$, $\text{sen}\,2n\pi$ | 0 |
| $\cos n\pi$, $e^{jn\pi}$ | $(-1)^n$ |
| $\cos 2n\pi$, $e^{j2n\pi}$ | 1 |
| $\cos(n\pi/2)$ | $(-1)^{n/2}$ si $n$ es par; 0 si es impar |
| $\text{sen}(n\pi/2)$ | $(-1)^{(n-1)/2}$ si $n$ es impar; 0 si es par |

### Ejemplo 17.1 del libro y el fenómeno de Gibbs

La onda cuadrada de la figura 17.1 vale 1 durante medio período y 0 durante el otro medio, con $T = 2$ s, así que $\omega_0 = \pi$ rad/s (pp. 760–762).

![Figura 17.1: onda cuadrada f(t) que vale 1 entre 0 y 1, 0 entre 1 y 2, y se repite con período 2; se muestran los pulsos entre −2 y 3 en el eje t.](img/cap17/fig-17-01.png)

El promedio es $a_0 = 1/2$.
Los cosenos dan $a_n = \tfrac{2}{2}\int_0^1\cos n\pi t\,dt = \text{sen}(n\pi)/(n\pi) = 0$, y los senos

$$
b_n = \int_0^1 \text{sen}\,n\pi t\,dt = \frac{1 - \cos n\pi}{n\pi} =
\begin{cases} 2/(n\pi), & n \text{ impar} \\ 0, & n \text{ par} \end{cases}
$$

de modo que

$$
f(t) = \frac12 + \frac{2}{\pi}\left(\text{sen}\,\pi t + \frac13\,\text{sen}\,3\pi t + \frac15\,\text{sen}\,5\pi t + \cdots\right)
$$

Los fasores son $A_n\angle\phi_n = 0 - j\,2/(n\pi) = \tfrac{2}{n\pi}\angle{-90^\circ}$: el espectro de amplitud decae como $1/n$ (0.637, 0.212, 0.127, 0.091…) y la fase vale $-90^\circ$ en todas las armónicas impares.
El cálculo numérico de (17.6)–(17.9) con `scipy.integrate.quad` reproduce estos valores con error menor que $10^{-6}$.

*Sumas parciales.*
En la práctica la serie se corta en algún orden $N$.
La gráfica muestra las sumas hasta $n = 1$, 5 y 11: cada término nuevo acerca la suma a la onda cuadrada, pero cerca de cada salto queda un sobrepaso.
Ése es el **fenómeno de Gibbs**: el primer pico después del salto (el **sobretiro**, como lo llama el libro; también sobrepaso) no baja de un 9 % **del salto** por más términos que se agreguen; sólo se angosta y se acerca a la discontinuidad.
Con $N = 11$ el pico vale 1.0907 en $t = 1/12$ s; con $N = 51$, 1.0896 en $t = 0.0192$ s; el límite es $\tfrac12 + \tfrac1\pi\,\text{Si}(\pi) = 1.0895$, un sobrepaso de 8.95 % (los picos se calcularon con la raíz exacta de la derivada de cada suma, por bisección).
En esta onda el salto vale lo mismo que el pico, 1; en una onda de $\pm A$ el salto es $2A$ y el sobrepaso, $0.179A$.

![Gráfica propia: onda cuadrada de 0 a 1 con período 2 s, a trazos, entre t = −0.5 y 2.5 s, con sus sumas parciales hasta las armónicas 1, 5 y 11. La suma hasta 1 es una senoide entre −0.14 y 1.14; las sumas hasta 5 y hasta 11 se acercan a la onda, pero oscilan cerca de cada salto. El primer pico de la suma hasta 11 está marcado: 1.0907 en t = 0.0833 s.](img/cap17/grafica-gibbs.png)

??? example "Código del ejemplo 17.1"

    === "Python"

        ```python title="ejemplo_17_1.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_1.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_1.m"
        ```

!!! warning "Errata del libro"
    P. 762, dice que el sobretiro aparece cerca de las discontinuidades «$(x = 0, 1, 2, \ldots)$»; debe decir $t = 0, 1, 2, \ldots$, porque la variable de la figura 17.3 es el tiempo y no hay ninguna $x$ en el ejemplo.

!!! note "Gibbs en las mediciones"
    Un instrumento que reconstruye una forma de onda con un número finito de armónicas (o un filtro que las corta) muestra este sobrepaso aunque la señal real no lo tenga.
    A la inversa, una corriente con saltos bruscos, como la de un rectificador, tiene armónicas de orden muy alto, y truncar su espectro en la armónica 25 o 50 subestima levemente su THD (el ejemplo del rectificador, en la sección 17.5, lo cuantifica).

### Ejemplos del libro, resueltos en una línea

- Problema de práctica 17.1: la onda cuadrada de $\pm1$ con $T = 2$ s es la del ejemplo 17.1 multiplicada por 2 y desplazada hacia abajo en 1: $f = 2f_{17.1} - 1 = \tfrac4\pi\sum_{n\ \text{impar}}\tfrac1n\,\text{sen}\,n\pi t$, sin cd.

**Ejemplo 17.2 del libro (p. 763).**
La rampa $f = t$ en $0 < t < 1$ y 0 en $1 < t < 2$ tiene $a_0 = 1/4$, $a_n = [(-1)^n - 1]/(n^2\pi^2)$ y $b_n = (-1)^{n+1}/(n\pi)$; para $n$ par el fasor es $j/(n\pi)$ (fase 90°), y para $n$ impar, $-2/(n^2\pi^2) - j/(n\pi)$, en el tercer cuadrante: $A_1 = 0.3773$, $\phi_1 = 180^\circ + \tan^{-1}(\pi/2) = 237.52^\circ$, $\phi_3 = 258.0^\circ$, $\phi_5 = 262.7^\circ$.

![Figura 17.7: rampa f(t) que sube de 0 a 1 entre t = 0 y t = 1, vale 0 entre 1 y 2 y se repite con período 2; se muestran los dientes que empiezan en −2, 0 y 2.](img/cap17/fig-17-07.png)

??? example "Código del ejemplo 17.2"

    === "Python"

        ```python title="ejemplo_17_2.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_2.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_2.m"
        ```

- Problema de práctica 17.2: el diente de sierra $f = t$ en $0 < t < 1$, con $T = 1$, tiene $a_0 = 1/2$, $a_n = 0$ y $b_n = -1/(n\pi)$: $f = \tfrac12 - \tfrac1\pi\sum \tfrac1n\,\text{sen}\,2\pi nt$.
  Es la onda de la figura 17.9, que vuelve en los ejemplos 17.11 y 17.14.

![Figura 17.9: diente de sierra f(t) que sube de 0 a 1 en cada intervalo de un segundo y cae a 0 en cada entero; se muestran los dientes entre t = −2 y t = 3.](img/cap17/fig-17-09.png)

!!! warning "Errata del libro"
    Figura 17.8b), p. 764, rotula 237.8° la fase de la fundamental; debe decir **237.5°**, porque $\phi_1 = 180^\circ + \tan^{-1}(\pi/2) = 180^\circ + 57.52^\circ$ según la (17.2.8) del propio ejemplo; las otras dos (258° y 262.7°) sí coinciden con esa fórmula.

*Libro: sección 17.2, ecuaciones (17.1)–(17.15), tabla 17.1, figuras 17.1–17.9, ejemplos 17.1 y 17.2, pp. 756–764.*

## 17.3 Consideraciones de simetría

Antes de integrar conviene examinar la forma de onda: ciertas simetrías anulan coeficientes enteros, y lo que queda se calcula integrando sólo medio período.
El libro estudia tres.

### Simetría par

Se llama **par** a la función que no cambia al reflejar el tiempo, es decir, cuyo gráfico es un espejo a uno y otro lado del eje vertical:

$$
f(-t) = f(t)
\tag{17.16}
$$

Ejemplos: $t^2$, $\cos t$, una onda cuadrada centrada en el origen.
Una función par sólo puede contener términos pares, es decir la cd y los cosenos, porque cada seno es impar.
En la integral de $-T/2$ a $T/2$, las dos mitades de una función par aportan lo mismo (17.17), y los coeficientes quedan

$$
a_0 = \frac{2}{T}\int_0^{T/2} f(t)\,dt,
\qquad
a_n = \frac{4}{T}\int_0^{T/2} f(t)\cos n\omega_0t\,dt,
\qquad
b_n = 0
\tag{17.18}
$$

La serie es una **serie de cosenos de Fourier**.
El libro lo demuestra con el cambio de variable $t = -x$ en la mitad negativa del intervalo (17.19)–(17.25): en $a_0$ y $a_n$ las dos mitades se suman, y en $b_n$ se cancelan porque $\text{sen}(-x) = -\text{sen}\,x$.

### Simetría impar

Se llama **impar** a la función que cambia de signo al reflejar el tiempo:

$$
f(-t) = -f(t)
\tag{17.26}
$$

Ejemplos: $t$, $t^3$, $\text{sen}\,t$.
Ahora las dos mitades de una integral simétrica se cancelan (17.27), salvo cuando el integrando es el producto de $f$ por otra función impar:

$$
a_0 = 0,
\qquad
a_n = 0,
\qquad
b_n = \frac{4}{T}\int_0^{T/2} f(t)\,\text{sen}\,n\omega_0t\,dt
\tag{17.28}
$$

Es una **serie de senos de Fourier**, sin cd.

!!! warning "Errata del libro"
    P. 767, dice que en la demostración de (17.28) la función es impar, «por lo que $f(t) = -f(t)$»; debe decir $f(-t) = -f(t)$, porque esa es la definición (17.26), y la igualdad impresa sólo la cumple la función nula.

### Partes par e impar

Cualquier función se puede descomponer en una parte par y una impar:

$$
f(t) = \underbrace{\tfrac12\left[f(t) + f(-t)\right]}_{f_e(t)} + \underbrace{\tfrac12\left[f(t) - f(-t)\right]}_{f_o(t)}
\tag{17.30}
$$

y la serie se reparte del mismo modo (17.31): la cd y los cosenos son la serie de $f_e$, y los senos, la de $f_o$.
Para reconocer la paridad de un producto o una suma sirven las reglas de los signos: par por par y impar por impar dan par; par por impar da impar; la suma de dos pares es par y la de dos impares es impar, pero la de una par y una impar no es ninguna de las dos.

!!! tip "La paridad depende del origen"
    Correr el origen de tiempo no cambia las amplitudes $A_n$, sólo las fases: si la señal se atrasa $t_d$, cada $\phi_n$ disminuye en $n\omega_0t_d$.
    Por eso conviene elegir el origen que da una simetría: la onda cuadrada del ejemplo 17.1, corrida un cuarto de período, se vuelve par y su serie, de cosenos.

### Simetría de media onda

Cuando cada semiciclo repite el anterior con el signo cambiado, se habla de **simetría de media onda**:

$$
f\!\left(t - \frac{T}{2}\right) = -f(t)
\tag{17.32}
$$

Las armónicas impares la cumplen (un desplazamiento de medio período invierte $\cos n\omega_0t$ si $n$ es impar) y las pares no, así que la serie sólo puede tener armónicas **impares** y no tiene cd:

$$
a_0 = 0,
\qquad
a_n, b_n = \begin{cases}
\dfrac{4}{T}\displaystyle\int_0^{T/2} f(t)\cos n\omega_0t\,dt,\ \ \dfrac{4}{T}\displaystyle\int_0^{T/2} f(t)\,\text{sen}\,n\omega_0t\,dt, & n \text{ impar} \\
0, & n \text{ par}
\end{cases}
\tag{17.33}
$$

La demostración (17.34)–(17.39) usa el cambio $x = t + T/2$ y la identidad $\cos n\omega_0(x - T/2) = (-1)^n\cos n\omega_0x$: el factor $1 - (-1)^n$ vale 2 para $n$ impar y 0 para $n$ par.

Esta simetría es la más importante en las redes de potencia.
Un equipo que trata igual los dos semiciclos de la tensión (un puente rectificador trifásico, un transformador en régimen, una lámpara de descarga) toma una corriente con simetría de media onda, y por eso las armónicas de una red en estado normal son casi todas **impares**.
La aparición de armónicas **pares** indica una asimetría: una componente de cd, un transformador que se está energizando (ejemplo de la sección 17.6), un rectificador de media onda o un convertidor con un disparo defectuoso.

### Resumen de las simetrías

La tabla 17.2 del libro lo resume así:

| Simetría | $a_0$ | $a_n$ | $b_n$ | Cálculo |
|:--|:--|:--|:--|:--|
| Par | en general $\ne 0$ | en general $\ne 0$ | 0 | $\tfrac4T\int_0^{T/2}$ (para $a_0$, $\tfrac2T$) |
| Impar | 0 | 0 | en general $\ne 0$ | $\tfrac4T\int_0^{T/2}$ |
| Media onda | 0 | 0 si $n$ es par | 0 si $n$ es par | $\tfrac4T\int_0^{T/2}$, $n$ impar |

Las simetrías se combinan.
Una función par **y** de media onda (o impar y de media onda) tiene simetría de **cuarto de onda**, y entonces basta integrar un cuarto de período: para la par, $a_n = \tfrac8T\int_0^{T/4}f(t)\cos n\omega_0t\,dt$ con $n$ impar.
El libro no la nombra, pero es la que se usa en el ejemplo del rectificador.

### Las series de las formas de onda más comunes

La tabla 17.3 del libro da las series de seis ondas de amplitud $A$ y período $T$; con $\omega_0 = 2\pi/T$:

| Onda | Serie |
|:--|:--|
| Cuadrada de $\pm A$, impar | $\dfrac{4A}{\pi}\displaystyle\sum_{n\ \text{impar}}\frac{1}{n}\,\text{sen}\,n\omega_0t$ |
| Pulsos de altura $A$ y ancho $\tau$, centrados en $t = 0$ | $\dfrac{A\tau}{T} + \dfrac{2A}{\pi}\displaystyle\sum_{n=1}^{\infty}\frac1n\,\text{sen}\frac{n\pi\tau}{T}\cos n\omega_0t$ |
| Diente de sierra de 0 a $A$ | $\dfrac{A}{2} - \dfrac{A}{\pi}\displaystyle\sum_{n=1}^{\infty}\frac{\text{sen}\,n\omega_0t}{n}$ |
| Triangular de 0 a $A$, nula en $t = 0$ | $\dfrac{A}{2} - \dfrac{4A}{\pi^2}\displaystyle\sum_{n\ \text{impar}}\frac{\cos n\omega_0t}{n^2}$ |
| Senoide rectificada de media onda | $\dfrac{A}{\pi} + \dfrac{A}{2}\,\text{sen}\,\omega_0t - \dfrac{2A}{\pi}\displaystyle\sum_{n=1}^{\infty}\frac{\cos 2n\omega_0t}{4n^2 - 1}$ |
| Senoide rectificada de onda completa ($T$ = período de la onda rectificada) | $\dfrac{2A}{\pi} - \dfrac{4A}{\pi}\displaystyle\sum_{n=1}^{\infty}\frac{\cos n\omega_0t}{4n^2 - 1}$ |

Cada fila se comprobó integrando numéricamente con `quad` ($A = 1$, $T = 1$).
La velocidad con que decaen los coeficientes dice cuán «suave» es la onda: con saltos (cuadrada, pulsos, diente de sierra) decaen como $1/n$; con quiebres pero sin saltos (triangular, rectificadas), como $1/n^2$.

!!! warning "Errata del libro"
    Tabla 17.3, p. 770, fila 2 (tren de pulsos rectangulares), dice que el coeficiente de la sumatoria es $2A/T$; debe decir $2A/\pi$, porque $a_n = (4/T)\int_0^{\tau/2} A\cos n\omega_0t\,dt = (2A/(n\pi))\,\text{sen}(n\pi\tau/T)$.

Con $A = 1$, $T = 1$ y $\tau = 0.3$, la integral numérica da $a_1 = 0.515$, lo mismo que $2A/\pi$, mientras que $2A/T$ daría 1.618; además, $A/T$ tiene unidades de amplitud por segundo, no de amplitud.

### Ejemplos del libro, resueltos en una línea

**Ejemplo 17.3 del libro (p. 771).**
La onda de la figura 17.13 ($T = 4$, vale 1 en $0 < t < 1$, 0 en $1 < t < 2$ y es impar) tiene sólo senos, $b_n = \tfrac{2}{n\pi}\left(1 - \cos\tfrac{n\pi}{2}\right)$: $b_1 = b_2 = 2/\pi$, $b_3 = 2/(3\pi)$, $b_4 = 0$; tiene armónicas pares porque no tiene simetría de media onda.

![Figura 17.13: onda f(t) de período 4 que vale 1 entre 0 y 1, −1 entre −1 y 0, y 0 en el resto del período; se muestran los pulsos entre t = −5 y t = 5.](img/cap17/fig-17-13.png)

??? example "Código del ejemplo 17.3"

    === "Python"

        ```python title="ejemplo_17_3.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_3.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_3.m"
        ```

- Problema de práctica 17.3: la cuadrada de la figura 17.14 es impar y de media onda, y vale $-1$ en el primer semiperíodo: $f = -\tfrac4\pi\sum_{n\ \text{impar}}\tfrac1n\,\text{sen}\,nt$.

**Ejemplo 17.4 del libro (p. 772).**
El coseno rectificado de media onda de la figura 17.15 ($T = 4$) es par: $a_0 = 1/\pi$, $a_1 = 1/2$ y, para $n$ par, $a_n = -2(-1)^{n/2}/[\pi(n^2 - 1)]$, es decir $a_2 = 2/(3\pi) = 0.2122$ y $a_4 = -0.0424$; las armónicas impares mayores que 1 se anulan.
Es la fila 5 de la tabla con el origen corrido un cuarto de período, y vuelve en el ejemplo de la corriente de conexión.

![Figura 17.15: coseno rectificado de media onda f(t) de período 4: un arco de coseno de altura 1 entre t = −1 y t = 1, centrado en 0, y 0 entre 1 y 3; se muestran los arcos centrados en −4, 0 y 4.](img/cap17/fig-17-15.png)

??? example "Código del ejemplo 17.4"

    === "Python"

        ```python title="ejemplo_17_4.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_4.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_4.m"
        ```

- Problema de práctica 17.4: la triangular de la figura 17.16 ($T = 2\pi$, de 0 a 1) es la fila 4 de la tabla: $\tfrac12 - \tfrac{4}{\pi^2}\sum_{n\ \text{impar}}\tfrac{\cos nt}{n^2}$.

**Ejemplo 17.5 del libro (p. 773).**
La triangular de la figura 17.17 ($T = 4$, $f = t$ en $-1 < t < 1$) es impar y de media onda: $b_n = \tfrac{8}{n^2\pi^2}(-1)^{(n-1)/2}$ para $n$ impar ($b_1 = 0.8106$, $b_3 = -0.0901$, $b_5 = 0.0324$).

![Figura 17.17: onda triangular f(t) de período 4 que vale t entre −1 y 1 y baja de 1 a −1 entre t = 1 y t = 3; picos de 1 en t = 1 y de −1 en t = −1 y t = 3.](img/cap17/fig-17-17.png)

??? example "Código del ejemplo 17.5"

    === "Python"

        ```python title="ejemplo_17_5.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_5.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_5.m"
        ```

### Ejemplo: la corriente de línea de un rectificador de seis pulsos

Ejemplo original, con datos supuestos: un puente rectificador trifásico de diodos (seis pulsos) alimenta desde una red de 380 V, 50 Hz, una carga de cd con una inductancia tan grande que su corriente es constante, $I_d = 100$ A.
Se desprecia la inductancia de la red, de modo que la corriente pasa de un diodo al siguiente en forma instantánea.

![Esquema propio: las líneas a, b y c de la red de 380 V, 50 Hz llegan al punto medio de tres ramas verticales de dos diodos cada una; las líneas b y c saltan, sin conectarse, las ramas que cruzan. En cada rama el diodo superior tiene el cátodo hacia la barra positiva y el inferior el ánodo hacia la barra negativa. Entre las barras, la tensión Vd con el + arriba, y a la derecha la carga: una inductancia Ld en serie con un resistor rotulado carga. La corriente ia entra por la línea a y la corriente Id circula por la barra positiva hacia la carga; datos supuestos: Id = 100 A constante.](img/cap17/esquema-rectificador.png)

En cada instante conducen dos diodos: el del grupo superior conectado a la fase de tensión más alta y el del inferior conectado a la más baja.
Cada fase conduce $+I_d$ durante el tercio de período en que su tensión es la más alta, nada durante un sexto, $-I_d$ durante el tercio en que es la más baja, y otra vez nada durante un sexto.
Tomando el origen de tiempo en el centro del bloque positivo de la fase $a$, $i_a(t)$ vale $I_d$ para $|\omega_0t| < 60^\circ$, 0 para $60^\circ < |\omega_0t| < 120^\circ$ y $-I_d$ para $120^\circ < |\omega_0t| < 180^\circ$.

- a) Reconocer las simetrías y decir qué coeficientes se anulan.
- b) Calcular la serie de Fourier de $i_a(t)$.
- c) Explicar por qué faltan las armónicas múltiplos de 3 y dibujar el espectro.

*a) Simetrías.*
Con este origen la onda es **par** ($b_n = 0$) y tiene **simetría de media onda** ($a_0 = 0$ y $a_n = 0$ para $n$ par).
Las dos juntas dan simetría de cuarto de onda: basta integrar de 0 a $T/4$, donde $i_a = I_d$ hasta $\omega_0t = 60^\circ$ y 0 después.

*b) La serie.*
Para $n$ impar,

$$
a_n = \frac{8}{T}\int_0^{T/6} I_d\cos n\omega_0t\,dt = \frac{8I_d}{T}\,\frac{\text{sen}(n\pi/3)}{n\omega_0} = \frac{4I_d}{n\pi}\,\text{sen}\frac{n\pi}{3}
$$

$\text{sen}(n\pi/3)$ vale $+\sqrt3/2$ para $n = 1, 7, 13, \ldots$, $-\sqrt3/2$ para $n = 5, 11, 17, \ldots$ y 0 para $n = 3, 9, 15, \ldots$, así que

$$
i_a(t) = \frac{2\sqrt3}{\pi}I_d\left(\cos\omega_0t - \frac15\cos 5\omega_0t + \frac17\cos 7\omega_0t - \frac1{11}\cos 11\omega_0t + \frac1{13}\cos 13\omega_0t - \cdots\right)
$$

Las únicas armónicas son las de orden $n = 6k \pm 1$, y cada una vale exactamente $1/n$ de la fundamental.
Con $I_d = 100$ A, la fundamental tiene $\tfrac{2\sqrt3}{\pi}100 = 110.27$ A de pico, es decir $I_1 = \tfrac{\sqrt6}{\pi}I_d = 77.97$ A eficaces, y las armónicas valen:

| Orden $n$ | 1 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 25 |
|:--|:--|:--|:--|:--|:--|:--|:--|:--|:--|
| $I_n$ (A ef.) | 77.97 | 15.59 | 11.14 | 7.09 | 6.00 | 4.59 | 4.10 | 3.39 | 3.12 |
| $I_n/I_1$ (%) | 100 | 20.0 | 14.3 | 9.1 | 7.7 | 5.9 | 5.3 | 4.3 | 4.0 |

*c) Por qué no hay armónicas triples.*
La forma cerrada lo dice: $\text{sen}(n\pi/3) = 0$ para $n$ múltiplo de 3.
La razón física es la siguiente: el puente no tiene conexión al neutro, así que en todo instante $i_a + i_b + i_c = 0$.
Como se verá en la sección 17.4, las armónicas de orden múltiplo de 3 de las tres fases están en fase entre sí y no pueden sumar cero; por lo tanto no pueden existir en un equipo de tres hilos con las tres fases iguales.
Las pares faltan por la simetría de media onda.

![Gráfica propia, en dos paneles. A la izquierda, un período de la corriente de línea del rectificador entre −10 y 10 ms: la onda ideal a trazos vale 100 A entre −3.33 y 3.33 ms, 0 en los dos sextos siguientes y −100 A en los extremos; la suma de la serie hasta la armónica 13 la sigue con ondulaciones y un sobrepaso de 108.12 A en 2.667 ms, marcado. A la derecha, el espectro I_n/I_1 en porcentaje hasta el orden 25: barras en 1 (100 %), 5 (20.0 %), 7 (14.3 %), 11, 13, 17, 19, 23 y 25, decrecientes como 1/n; el título indica THD = 31.08 % con todas las armónicas.](img/cap17/grafica-rectificador.png)

*Verificación.*
La integración numérica de (17.8) sobre la onda ideal, con `quad`, da los mismos coeficientes que la forma cerrada hasta la armónica 49, y coeficientes nulos (menores que $10^{-12}$ A) en los órdenes pares y triples.
El pico de la suma parcial hasta 13, 108.12 A en $t = \pm 2.667$ ms, es el Gibbs de la sección anterior en los saltos de $\pm 3.33$ ms.

*Interpretación.*
Estos números son los que un estudio de armónicas usa como inyección de un convertidor: una fuente de corriente de $I_1/n$ para cada $n = 6k \pm 1$.
En la red de tres barras del capítulo 10, la quinta armónica de 25 A de pico que se supuso en la barra 2 correspondería a un rectificador de esta clase con $I_1 = 25 \cdot 5/\sqrt2 = 88.4$ A eficaces.
Si dos puentes iguales se alimentan desde dos secundarios desfasados 30° (uno en estrella y otro en delta), las armónicas 5, 7, 17, 19… de uno llegan al primario con el signo opuesto a las del otro y se cancelan: queda un **rectificador de doce pulsos**, con armónicas $12k \pm 1$; la suma numérica de las dos corrientes referidas al primario da una THD de 15.2 % en lugar de 31.1 %.

*Libro: sección 17.3, ecuaciones (17.16)–(17.39), tablas 17.2 y 17.3, figuras 17.10–17.17, ejemplos 17.3–17.5, pp. 764–774.*

## 17.4 Aplicaciones en circuitos

### Un circuito fasorial por armónica

Una fuente de tensión periódica, escrita en forma de amplitud y fase,

$$
v(t) = V_0 + \sum_{n=1}^{\infty} V_n\cos(n\omega_0t + \theta_n)
\tag{17.40}
$$

equivale a una pila de fuentes en serie: una de cd, de valor $V_0$, y una senoidal por cada armónica, cada una con su amplitud y su frecuencia (figura 17.18).
Una fuente de corriente periódica equivale, del mismo modo, a fuentes de corriente en paralelo.

![Figura 17.18: a) una fuente de tensión periódica v(t) alimenta una red lineal, con la corriente i(t). b) La misma fuente reemplazada por fuentes en serie: V0, V1 cos(ω0t + θ1), V2 cos(2ω0t + θ2), y así hasta Vn cos(nω0t + θn), conectadas a la misma red lineal.](img/cap17/fig-17-18.png)

Como la red es lineal, la superposición del capítulo 4 permite resolver cada fuente por separado.
El procedimiento tiene cuatro pasos:

1. escribir la excitación como serie de Fourier;
2. pasar el circuito al dominio de la frecuencia, con las impedancias evaluadas en cada $n\omega_0$;
3. resolver la componente de cd (inductores en cortocircuito, capacitores abiertos, o lo que es lo mismo, $\omega = 0$) y cada armónica con fasores, con $\mathbf{Z}(n\omega_0)$ como impedancia de la red;
4. volver al tiempo y sumar:

$$
i(t) = I_0 + \sum_{n=1}^{\infty} |\mathbf{I}_n|\cos(n\omega_0t + \psi_n)
\tag{17.41}
$$

donde $\psi_n$ es el ángulo del fasor $\mathbf{I}_n = \mathbf{V}_n/\mathbf{Z}(n\omega_0)$.

!!! warning "Errata del libro"
    P. 774, dice que el procedimiento «suele implicar tres pasos»; debe decir **cuatro**, porque el recuadro que sigue enumera cuatro pasos (expresar la excitación como serie, transformar el circuito, resolver cada componente y sumar).

Dos precauciones:

- Los fasores de frecuencias distintas **no se suman**: cada uno es una senoide de otra frecuencia, y la suma se hace en el tiempo, como en (17.41). Sumar $\mathbf{I}_1 + \mathbf{I}_3$ como números complejos no tiene sentido.
- La impedancia cambia con la armónica: un inductor vale $jn\omega_0L$ y un capacitor $1/(jn\omega_0C)$. En una red de potencia esto es lo que hace que una armónica se amplifique o se atenúe, como mostraron los barridos de frecuencia de los capítulos [10](cap10-analisis-senoidal-en-estado-estable.md) y [14](cap14-respuestas-en-frecuencia.md).

### Ejemplo 17.6 del libro: la onda cuadrada en un circuito *RL*

La onda cuadrada del ejemplo 17.1 (de 0 a 1 V, $T = 2$ s) alimenta un resistor de 5 Ω en serie con un inductor de 2 H; la salida $v_o$ es la tensión del inductor.

![Figura 17.20: fuente vs(t) en serie con un resistor de 5 Ω y un inductor de 2 H; la salida vo(t) se toma sobre el inductor, positiva arriba.](img/cap17/fig-17-20.png)

*Planteo.*
El divisor de tensión da, para la armónica de frecuencia $\omega_n = n\pi$,

$$
\mathbf{V}_o = \frac{j\omega_nL}{R + j\omega_nL}\,\mathbf{V}_s = \frac{j2n\pi}{5 + j2n\pi}\,\mathbf{V}_s
$$

Es un pasaaltas con frecuencia de corte $\omega_c = R/L = 2.5$ rad/s, por debajo de la fundamental, $\omega_0 = \pi$ rad/s.

*Cd.*
Con $\omega = 0$ el inductor es un cortocircuito y $V_o = 0$: la cd de 0.5 V de la entrada no pasa.

*Armónicas.*
Con $\mathbf{V}_s = \tfrac{2}{n\pi}\angle{-90^\circ}$ para $n$ impar,

$$
\mathbf{V}_o = \frac{2n\pi\angle 90^\circ}{\sqrt{25 + 4n^2\pi^2}\,\angle\tan^{-1}(2n\pi/5)}\cdot\frac{2}{n\pi}\angle{-90^\circ} = \frac{4}{\sqrt{25 + 4n^2\pi^2}}\angle{-\tan^{-1}\frac{2n\pi}{5}}
$$

$$
v_o(t) = \sum_{n\ \text{impar}}\frac{4}{\sqrt{25 + 4n^2\pi^2}}\cos\left(n\pi t - \tan^{-1}\frac{2n\pi}{5}\right)
$$

$$
= 0.4981\cos(\pi t - 51.49^\circ) + 0.2051\cos(3\pi t - 75.14^\circ) + 0.1257\cos(5\pi t - 80.96^\circ) + 0.0904\cos(7\pi t - 83.51^\circ) + \cdots\ \text{V}
$$

El filtro deja la fundamental en el 78.2 % de su valor de entrada y la tercera en el 96.7 %: por eso los espectros de entrada y salida (figuras 17.4a y 17.21 del libro) se parecen tanto, salvo la cd, que desaparece.

*Verificación en el tiempo.*
La serie se puede verificar sin Fourier.
En estado estable, la tensión del inductor salta lo mismo que la fuente en cada flanco (la corriente del inductor no salta) y decae con $\tau = L/R = 0.4$ s entre flancos; la condición de periodicidad da un salto de $+A$ a $-A$ con $A = 1/(1 + e^{-2.5}) = 0.9241$ V, y $v_o = 0.9241\,e^{-2.5t}$ en $0 < t < 1$ s.
En $t = 0.5$ s esa expresión vale 0.26477 V, y la serie sumada con sus primeros 100 000 términos (hasta la armónica 199 999), también 0.26477 V.

*Verificación con ngspice.*
Con la fuente `pulse(0 1 0 1u 1u 1 2)`, un `.tran` de 40 s (20 períodos, cien constantes de tiempo) y `.four 0.5 v(2)`, ngspice da 0.49808, 0.20509, 0.12573 y 0.09035 V en las armónicas 1, 3, 5 y 7, y una cd de $-5 \times 10^{-7}$ V.
Las fases resultan referidas al seno (sección 17.7): 38.50°, 14.83°, 9.00° y 6.42°, que con el coseno como referencia son $-51.50^\circ$, $-75.17^\circ$, $-81.00^\circ$ y $-83.58^\circ$; frente a los valores exactos de la fórmula (38.512°, 14.856°, 9.043° y 6.486° en seno), el atraso crece de 0.009° en la fundamental a 0.063° en la séptima, es decir $180^\circ \cdot n/20\,000$, no cambia al reducir el paso de tiempo a 0.05 ms y se reduce a la mitad (0.0045° por orden) al duplicar `fourgridsize` a 40 000: es el atraso que introduce la grilla con que `.four` interpola la onda (sección 17.7).

??? example "Código del ejemplo 17.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_17_6.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_6.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_6.m"
        ```

*Libro: ejemplo 17.6, figuras 17.20 y 17.21, pp. 775–776.*

### Ejemplos del libro, resueltos en una línea

- Problema de práctica 17.6: el diente de sierra del problema 17.2 en un *RC* pasabajas (2 Ω en serie y 1 F a la salida) se multiplica, armónica por armónica, por $1/(1 + j4n\pi)$: $v_o = \tfrac12 - \tfrac1\pi\sum \dfrac{\text{sen}(2\pi nt - \tan^{-1}4n\pi)}{n\sqrt{1 + 16n^2\pi^2}}$ V; la cd pasa sin atenuación y la fundamental queda en el 7.9 %.

**Ejemplo 17.7 del libro (p. 776).**
La fuente $v = 1 + \sum \tfrac{2(-1)^n}{1 + n^2}(\cos nt - n\,\text{sen}\,nt)$ alimenta 4 Ω en serie con el paralelo de 2 H y 4 Ω (los dos resistores de 2 Ω en serie), y la corriente del inductor es $\mathbf{I}_o = \mathbf{V}/(4 + j4n)$.
Con (17.14), cada armónica de la fuente es $\tfrac{2(-1)^n}{\sqrt{1 + n^2}}\angle\tan^{-1}n$, y su ángulo se cancela con el de $4 + j4n$: $i_o = \tfrac14 + \sum \tfrac{(-1)^n}{2(1 + n^2)}\cos nt$ A, es decir $0.25 - 0.25\cos t + 0.1\cos 2t - 0.05\cos 3t + 0.0294\cos 4t - \cdots$ A.

![Figura 17.23: fuente v(t) con el + arriba; arriba, un resistor de 4 Ω con la corriente i(t) hacia la derecha hasta un nodo del que baja un inductor de 2 H con la corriente io(t) hacia abajo; a la derecha del nodo, dos resistores de 2 Ω en serie, uno arriba y otro bajando, cierran el circuito con la línea inferior.](img/cap17/fig-17-23.png)

??? example "Código del ejemplo 17.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_17_7.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_7.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_7.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 17.7, p. 777, el desarrollo de $v(t)$ dice $+0.8944\cos(2t + 63.45^\circ) - 0.6345\cos(3t + 71.56^\circ) - 0.4851\cos(4t + 78.7^\circ)$; debe decir $+0.8944\cos(2t + 63.43^\circ) - 0.6325\cos(3t + 71.57^\circ) + 0.4851\cos(4t + 75.96^\circ)$, porque la fórmula del mismo ejemplo, $2(-1)^n/\sqrt{1 + n^2}$ con ángulo $\tan^{-1}n$, da 63.43° para $n = 2$, $-0.6325$ y 71.57° para $n = 3$, y $+0.4851$ y 75.96° para $n = 4$; los 78.7° son $\tan^{-1}5$.

El ejemplo 17.9 (p. 781) copia los mismos valores; su resultado no cambia a la precisión impresa (1.6488 V con los valores del libro y 1.6485 V con los corregidos, los dos 1.649 V; ver la sección 17.5).

### Ejemplo: las terceras armónicas en el neutro

Ejemplo original, con los datos supuestos del ejemplo de la corriente con armónicos del [capítulo 11](cap11-analisis-de-potencia-de-ca.md): cada fase de una alimentación trifásica de cuatro hilos, 230/400 V, 50 Hz, lleva una carga electrónica igual, cuya corriente de fase $a$ tiene, en valores eficaces, $\mathbf{I}_1 = 100\angle{-20^\circ}$, $\mathbf{I}_3 = 30\angle 40^\circ$, $\mathbf{I}_5 = 20\angle{-70^\circ}$ e $\mathbf{I}_7 = 10\angle 15^\circ$ A.
Las fases $b$ y $c$ toman la misma corriente atrasada y adelantada un tercio de período.

![Esquema propio: a la izquierda, la red de 230/400 V, 50 Hz como tres fuentes va, vb y vc con el − en el neutro n y el + hacia las líneas a, b y c. Por cada línea circula hacia la derecha su corriente ia, ib o ic hasta una carga electrónica, dibujada como una fuente de corriente, que la devuelve al neutro N de las cargas. El neutro vuelve de N a n por debajo y lleva, hacia la izquierda, la corriente in = ia + ib + ic. Cargas iguales, datos supuestos.](img/cap17/esquema-neutro.png)

- a) Calcular el desfase de cada armónica entre las fases y clasificarlas por secuencia.
- b) Calcular la corriente del neutro.
- c) Determinar qué contenido de tercera armónica haría que el neutro lleve más corriente que cada fase.
- d) Determinar qué llega al lado de alta de un transformador triángulo-estrella que alimenta estas cargas.

*a) El desfase de cada armónica.*
Atrasar una señal $T/3$ atrasa su fundamental 120°, pero atrasa la armónica $n$ en $n \cdot 120^\circ$, porque en ese tiempo la armónica recorre $n$ tercios de su propio ciclo:

| Orden $n$ | Atraso de la fase $b$ | Equivale a | Secuencia |
|:--|:--|:--|:--|
| 1, 7, 13, … ($6k + 1$) | $120^\circ$, $840^\circ$, $1560^\circ$ | $120^\circ$ | positiva ($abc$) |
| 5, 11, 17, … ($6k - 1$) | $600^\circ$, $1320^\circ$, … | $240^\circ = -120^\circ$ | negativa ($acb$) |
| 3, 9, 15, … ($3k$) | $360^\circ$, $1080^\circ$, … | $0^\circ$ | cero: las tres en fase |

Es la clasificación de las componentes simétricas del [capítulo 12](cap12-circuitos-trifasicos.md), que aquí se obtiene de la serie de Fourier sin ningún desbalance: en una carga equilibrada, cada armónica es un sistema trifásico balanceado de una secuencia fija.
La quinta, de secuencia negativa, produce en un motor un campo que gira en sentido contrario y frena; las triples, de secuencia cero, no producen campo giratorio pero sí calientan.

*b) El neutro.*
En el neutro, $i_n = i_a + i_b + i_c$.
Las fundamentales y las armónicas 5 y 7 forman sistemas balanceados y suman cero; las terceras están en fase y se suman:

$$
\mathbf{I}_{n} = 3\,\mathbf{I}_3 = 90\angle 40^\circ\ \text{A a 150 Hz},
\qquad
I_{\text{fase}} = \sqrt{100^2 + 30^2 + 20^2 + 10^2} = 106.77\ \text{A}
$$

El neutro lleva 90 A eficaces, el 84 % de la corriente de cada fase, aunque la carga esté perfectamente equilibrada y el capítulo 12 diga que en ese caso el neutro no lleva corriente.
Lo que dice el capítulo 12 vale para la fundamental (y para cualquier armónica de secuencia positiva o negativa), no para las de secuencia cero.

![Gráfica propia: un período de 20 ms de las corrientes de las tres fases, deformadas por las armónicas, con picos de 190.7 A, y la corriente del neutro, su suma, en trazo grueso: una senoide de 150 Hz, tres ciclos por período, con picos de 127.28 A; el primero marcado en t = 5.93 ms.](img/cap17/grafica-neutro.png)

*c) El umbral.*
Con la fundamental y las armónicas 5 y 7 dadas, el neutro supera a la fase cuando $9I_3^2 > 100^2 + I_3^2 + 20^2 + 10^2$, es decir $I_3 > \sqrt{10\,500/8} = 36.2$ A, un 36 % de la fundamental.
Con $I_3 = 60$ A, por ejemplo, cada fase lleva 118.74 A y el neutro, 180 A.
Las cargas monofásicas con rectificador y capacitor (fuentes de computadoras, iluminación electrónica) pueden superar ese porcentaje, y por eso en instalaciones con muchas de ellas el neutro no se dimensiona con menor sección que las fases (a veces, con mayor).

*d) Del otro lado del transformador.*
La diferencia de dos corrientes de fase, $i_a - i_b$, no tiene tercera armónica, porque las dos terceras son iguales: la suma numérica da 173.21 A de fundamental ($\sqrt3 \cdot 100$), 0 de tercera, 34.64 A de quinta y 17.32 A de séptima.
En un transformador triángulo-estrella, las corrientes de secuencia cero del lado en estrella se reflejan en el triángulo como una corriente que circula dentro de él, y las corrientes de línea del lado de alta, que son diferencias de corrientes de los devanados, no las contienen: la tercera armónica queda atrapada en el triángulo, donde calienta el devanado, y no llega a la red de alta tensión.

*Verificación.*
Con 65 536 muestras por período (NumPy), la corriente de cada fase tiene 106.771 A eficaces y la del neutro 90.000 A, con un pico de 127.279 A; su FFT sólo tiene la componente de 150 Hz.

*Interpretación.*
Por esto los estudios de armónicas no se hacen sólo con la red de secuencia positiva: las armónicas triples ven la red de secuencia cero (el neutro, las conexiones a tierra de los transformadores), que es otra red, con otras impedancias y otras resonancias.
Por esto también un rectificador trifásico sin neutro, como el de la sección 17.3, no puede inyectar terceras armónicas.

*Libro: sección 17.4, ecuaciones (17.40) y (17.41), figuras 17.18–17.24, ejemplos 17.6 y 17.7, pp. 774–778.*

## 17.5 Potencia promedio y valores rms

### La potencia promedio es la suma de las potencias de cada armónica

El libro escribe la tensión y la corriente de un circuito lineal (convención pasiva, figura 17.25) con los ángulos restados:

$$
v(t) = V_{dc} + \sum_{n=1}^{\infty} V_n\cos(n\omega_0t - \theta_n),
\qquad
i(t) = I_{dc} + \sum_{m=1}^{\infty} I_m\cos(m\omega_0t - \phi_m)
\tag{17.42, 17.43}
$$

Al promediar el producto $vi$ en un período (17.44) aparecen cuatro clases de términos (17.45): la cd por la cd, la cd por una armónica, que promedia cero, y el producto de dos armónicas, que promedia cero si son de distinto orden (la ortogonalidad de la sección 17.2) y $\tfrac12V_nI_n\cos(\theta_n - \phi_n)$ si son del mismo.
Queda

$$
P = V_{dc}I_{dc} + \frac12\sum_{n=1}^{\infty} V_nI_n\cos(\theta_n - \phi_n)
\tag{17.46}
$$

La potencia promedio total es la suma de la potencia de cd y las potencias de cada armónica, cada una calculada como en el capítulo 11.
Una tensión de una frecuencia y una corriente de otra **no entregan potencia promedio**: si la tensión de la red es senoidal pura, la corriente armónica de una carga no transporta energía; sólo ocupa capacidad del conductor y produce pérdidas.

!!! tip "Con valores eficaces"
    Con amplitudes eficaces ($V_n = V_{n,\text{pico}}/\sqrt2$) el $\tfrac12$ desaparece: $P = V_{dc}I_{dc} + \sum V_nI_n\cos(\theta_n - \phi_n)$.
    Es la forma que se usa en los ejemplos originales y en el capítulo 11.

### El valor rms y el teorema de Parseval

El valor eficaz se define como en el capítulo 11, $F_\text{rms} = \sqrt{\tfrac1T\int_0^T f^2\,dt}$ (17.47).
Al elevar la serie al cuadrado y promediar (17.48), los productos cruzados se anulan por el mismo motivo y quedan sólo los cuadrados:

$$
F_\text{rms} = \sqrt{a_0^2 + \frac12\sum_{n=1}^{\infty} A_n^2} = \sqrt{a_0^2 + \frac12\sum_{n=1}^{\infty}\left(a_n^2 + b_n^2\right)}
\tag{17.49, 17.50}
$$

En valores eficaces, $F_\text{rms}^2 = F_0^2 + F_1^2 + F_2^2 + \cdots$: **los cuadrados de los valores eficaces se suman**, los valores eficaces no.
Sobre un resistor, $P = RF_\text{rms}^2$ si $f$ es la corriente y $P = F_\text{rms}^2/R$ si es la tensión (17.51, 17.52); con $R = 1$ Ω, la (17.49) es el **teorema de Parseval** (17.53): lo que disipa la señal completa es lo que disiparían su cd y cada una de sus armónicas por separado, sumado.

El teorema de Parseval se aplica en los dos sentidos.
Si se conoce la forma de onda, el valor rms se calcula integrando en el tiempo, sin la serie; si se conocen las armónicas (un analizador de redes las da), se calcula sumando sus cuadrados.
La comparación de los dos cálculos indica cuánto se pierde al truncar el espectro, como se ve en el ejemplo del rectificador.

### THD, valor eficaz y factor de potencia

En redes la cantidad que más se usa es la **distorsión armónica total**, el valor eficaz de las armónicas relativo al de la fundamental:

$$
\text{THD}_I = \frac{\sqrt{I_2^2 + I_3^2 + \cdots}}{I_1} = \frac{\sqrt{I_\text{rms}^2 - I_1^2}}{I_1}
\qquad\Longrightarrow\qquad
I_\text{rms} = I_1\sqrt{1 + \text{THD}_I^2}
$$

(se supone que no hay cd; con valores de pico la definición es la misma).
La THD de tensión se define igual.
Las pérdidas $RI_\text{rms}^2$ crecen en el factor $1 + \text{THD}^2$ respecto de las de la fundamental sola (sin contar el efecto pelicular, que las aumenta todavía más en las armónicas altas).

Si la tensión es senoidal, sólo la fundamental de la corriente entrega potencia, y el factor de potencia **verdadero** se separa en dos:

$$
\text{fp} = \frac{P}{V_\text{rms}I_\text{rms}} = \underbrace{\cos(\theta_1 - \phi_1)}_{\text{de desplazamiento}}\cdot\underbrace{\frac{I_1}{I_\text{rms}}}_{\text{de distorsión}} = \frac{\cos(\theta_1 - \phi_1)}{\sqrt{1 + \text{THD}_I^2}}
$$

El factor de desplazamiento es el del capítulo 11 y se corrige con capacitores; el de distorsión no, porque un capacitor no cancela una corriente armónica (al contrario, como muestra el ejemplo de la carga con capacitor).
En el ejemplo del capítulo 11, $0.940 \cdot 100/106.77 = 0.880$.
Las normas de calidad de potencia (como referencia, la IEEE 519 y la serie IEC 61000) limitan la THD de tensión de la red y las corrientes armónicas que puede inyectar un usuario o un equipo; los límites dependen del nivel de tensión y de la potencia de cortocircuito, y hay que tomarlos de la edición vigente de cada norma.

### Ejemplo 17.8 del libro: potencia promedio con tres componentes

Una fuente de corriente $i(t) = 2 + 10\cos(t + 10^\circ) + 6\cos(3t + 35^\circ)$ A alimenta un resistor de 10 Ω en paralelo con un capacitor de 2 F.
Se pide la potencia promedio que recibe el circuito.

![Figura 17.26: fuente de corriente i(t) con la flecha hacia arriba, en paralelo con un resistor de 10 Ω, con la tensión v(t) positiva arriba, y con un capacitor de 2 F.](img/cap17/fig-17-26.png)

*Planteo.*
La impedancia del paralelo es

$$
\mathbf{Z}(\omega) = 10\,\|\,\frac{1}{j2\omega} = \frac{10}{1 + j20\omega}
$$

y la tensión de cada componente es $\mathbf{V} = \mathbf{Z}\mathbf{I}$, evaluada en su frecuencia.

*Cd* ($\omega = 0$): el capacitor está abierto y $V_{dc} = 10 \cdot 2 = 20$ V.

*Fundamental* ($\omega = 1$ rad/s): $\mathbf{V}_1 = \dfrac{10 \cdot 10\angle 10^\circ}{\sqrt{401}\,\angle 87.14^\circ} = 4.994\angle{-77.14^\circ}$ V.

*Tercera* ($\omega = 3$ rad/s): $\mathbf{V}_3 = \dfrac{10 \cdot 6\angle 35^\circ}{\sqrt{3601}\,\angle 89.05^\circ} = 0.9999\angle{-54.05^\circ}$ V.

$$
v(t) = 20 + 4.994\cos(t - 77.14^\circ) + 0.9999\cos(3t - 54.05^\circ)\ \text{V}
$$

*Potencia.*
Con (17.46), con atención a los signos de los ángulos al comparar con (17.42) y (17.43) ($\theta_1 = 77.14^\circ$, $\phi_1 = -10^\circ$, $\theta_3 = 54.05^\circ$, $\phi_3 = -35^\circ$):

$$
P = 20 \cdot 2 + \tfrac12(4.994)(10)\cos 87.14^\circ + \tfrac12(0.9999)(6)\cos 89.05^\circ = 40 + 1.247 + 0.050 = 41.30\ \text{W}
$$

El mismo valor se obtiene de la potencia del resistor, el único elemento que disipa: $\tfrac{20^2}{10} + \tfrac12\tfrac{4.994^2}{10} + \tfrac12\tfrac{0.9999^2}{10} = 40 + 1.247 + 0.050 = 41.30$ W.
Casi toda la potencia es de cd: el capacitor de 2 F deja pasar casi toda la corriente alterna y la tensión de ca sobre el resistor es pequeña.

??? example "Código del ejemplo 17.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_17_8.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_8.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_8.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 17.8, p. 780, dice dos veces «$= 41.5$ W» como resultado de $40 + 1.247 + 0.05$ y de $40 + 1.25 + 0.05$; debe decir **41.30 W**, porque esas sumas dan 41.297 W y 41.30 W; 41.5 W exigiría que las dos armónicas aportaran 1.5 W, y los propios términos del ejemplo suman 1.297 W.

*Verificación con ngspice.*
Tres fuentes de corriente en paralelo (cd de 2 A y dos `sin` con fase de 100° y 125°, que equivalen a los cosenos con 10° y 35°), un `.tran` de 400 s con paso de 5 ms para que se extinga el transitorio ($\tau = RC = 20$ s), y dos `.meas avg` en los últimos diez períodos de la fundamental: $v^2/R$ promedia 41.298 W y $v\,i$, 41.296 W.

*Libro: ejemplo 17.8, figura 17.26, p. 780.*

### Ejemplos del libro, resueltos en una línea

- Problema de práctica 17.8: la cd de 80 V no tiene corriente que la acompañe y no aporta; $P = \tfrac12(120)(5)\cos 10^\circ + \tfrac12(60)(2)\cos 30^\circ = 295.44 + 51.96 = 347.40$ W.

**Ejemplo 17.9 del libro (p. 781).**
El valor rms de la tensión del ejemplo 17.7, con las cuatro primeras armónicas, es $\sqrt{1 + \tfrac12(2 + 0.8 + 0.4 + 0.2353)} = \sqrt{2.7176} = 1.649$ V.
La función es $v = \pi e^t/\text{senh}\,\pi$ en $-\pi < t < \pi$, cuyo valor exacto, integrando en el tiempo, es $\sqrt{\pi\coth\pi} = 1.776$ V.
La suma converge lentamente porque la función salta en $t = \pm\pi$ y sus coeficientes decaen como $1/n$: con 10 armónicas da 1.722 V y con 100, 1.770 V.
El ejemplo no tiene figura: la tensión es la de la fuente de la figura 17.23.

??? example "Código del ejemplo 17.9"

    === "Python"

        ```python title="ejemplo_17_9.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_9.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_9.m"
        ```

- Problema de práctica 17.9: $A_2 = \sqrt{30^2 + 20^2} = 36.06$ A y $A_4 = \sqrt{15^2 + 10^2} = 18.03$ A, así que $I_\text{rms} = \sqrt{8^2 + \tfrac12(1300 + 325)} = \sqrt{876.5} = 29.61$ A.

### Ejemplo: el flujo de potencia armónico en una carga con capacitor

Ejemplo original, con datos supuestos: una carga de 10 Ω en serie con 20 mH, con un capacitor de 150 µF en paralelo para compensar su factor de potencia, está conectada a una barra cuya tensión tiene, en valores eficaces y referidas al coseno, $\mathbf{V}_1 = 230\angle 0^\circ$ V a 50 Hz, $\mathbf{V}_5 = 11.5\angle 0^\circ$ V (5 %) y $\mathbf{V}_7 = 8.05\angle 0^\circ$ V (3.5 %).
La tensión la impone la red; las otras cargas de la barra son las que la distorsionan.

![Esquema propio: la barra, a la izquierda, como tres fuentes en serie con el + arriba: v1 de 230 V a 50 Hz abajo, v5 de 11.5 V a 250 Hz y v7 de 8.05 V a 350 Hz arriba; la suma es la tensión v de la barra, positiva arriba. La corriente i sale por arriba hacia la derecha y se divide: iC baja por el capacitor de 150 µF e iRL sigue hasta la carga RL, un resistor de 10 Ω en serie con un inductor de 20 mH. Datos supuestos.](img/cap17/esquema-capacitor.png)

- a) Calcular, armónica por armónica, la corriente de la rama *RL*, la del capacitor y la potencia de cada armónica.
- b) Calcular la potencia total y comprobarla con las pérdidas del resistor.
- c) Calcular el valor eficaz y la THD de las dos corrientes y explicar la diferencia.

*a) Un circuito por armónica.*
Las reactancias valen $X_L = h\,\omega_0L = 6.2832h$ Ω y $X_C = 1/(h\,\omega_0C) = 21.2207/h$ Ω:

| $h$ | $\mathbf{Z}_{RL}$ (Ω) | $\mathbf{I}_{RL}$ (A) | $P_h$ (W) | $X_C$ (Ω) | $I_C$ (A) |
|:--|:--|:--|:--|:--|:--|
| 1 | $11.810\angle 32.14^\circ$ | $19.475\angle{-32.14^\circ}$ | 3792.70 | 21.221 | 10.838 |
| 5 | $32.969\angle 72.34^\circ$ | $0.3488\angle{-72.34^\circ}$ | 1.217 | 4.244 | 2.710 |
| 7 | $45.105\angle 77.19^\circ$ | $0.1785\angle{-77.19^\circ}$ | 0.319 | 3.032 | 2.655 |

con $P_h = V_hI_{RL,h}\cos\angle\mathbf{Z}_{RL}$ (valores eficaces); el capacitor no consume potencia en ninguna armónica.

*b) Potencia total.*
$P = 3792.70 + 1.22 + 0.32 = 3794.24$ W.
Con Parseval, $I_{RL} = \sqrt{19.475^2 + 0.3488^2 + 0.1785^2} = 19.4788$ A y $RI_{RL}^2 = 10 \cdot 19.4788^2 = 3794.24$ W: es el mismo cálculo.
Las armónicas aportan 1.5 W de casi 3.8 kW.

*c) Las corrientes.*
En la rama *RL* la inductancia hace crecer la impedancia con $h$: $\text{THD}_{I_{RL}} = 2.01\,\%$, menos que el $\text{THD}_V = \sqrt{5^2 + 3.5^2} = 6.10\,\%$ de la tensión.
En el capacitor ocurre lo contrario: su reactancia cae como $1/h$, así que $I_{C,h}/I_{C,1} = h\,V_h/V_1$, es decir $5 \cdot 5\,\% = 25\,\%$ en la quinta y $7 \cdot 3.5\,\% = 24.5\,\%$ en la séptima, y $\text{THD}_{I_C} = 35.0\,\%$.
El capacitor lleva $I_C = 10.838\sqrt{1 + 0.35^2} = 11.483$ A en lugar de 10.838 A ($230\,\omega_0C = 10.8385$ A), un 5.9 % más de corriente sin entregar más potencia reactiva útil a 50 Hz.

*Verificación.*
Con NumPy (400 000 muestras por período) el promedio de $v\,i_{RL}$ da 3794.24 W, el de $v\,i_C$ da $2 \times 10^{-13}$ W y el de $v_1i_5$ (la fundamental de la tensión por la quinta de la corriente), $10^{-15}$ W, es decir cero.
Con ngspice (tres fuentes `sin` en serie, `.tran` de 0.2 s con paso de 5 µs, `.four 50` y `.meas` en el último período): $P_{RL} = 3793.9$ W, $P_C = 3 \times 10^{-4}$ W, $I_{RL} = 19.4788$ A, $I_C = 11.4833$ A, $V = 230.428$ V, THD de 6.10 %, 2.01 % y 35.00 %.
Los 0.33 W que separan $P_{RL}$ de 3794.24 W son del paso: con 1 µs, ngspice da 3794.17 W.

*Interpretación.*
Esto es un flujo de potencia armónico a escala reducida: un circuito fasorial por armónica, potencias que se suman y corrientes que se suman en cuadratura.
El capacitor es el elemento más afectado por las armónicas de tensión, y por eso las normas de capacitores de potencia admiten una sobrecorriente respecto de la nominal.
Aquí la red es ideal y su tensión no cambia; en una red real, con la inductancia de cortocircuito en serie, el capacitor y la red forman el circuito resonante paralelo del [capítulo 14](cap14-respuestas-en-frecuencia.md), y si su frecuencia de resonancia cae cerca de una armónica inyectada, la tensión armónica de la barra crece mucho (el ejemplo de la red de tres barras del capítulo 10).

### Ejemplo: THD, pérdidas y factor de potencia del rectificador

Ejemplo original, continuación del rectificador de seis pulsos de la sección 17.3 (datos supuestos: 380 V, 50 Hz, $I_d = 100$ A, tensión de red senoidal).
El circuito es el del esquema del puente de la sección 17.3, que se repite aquí.

![Esquema propio, el mismo de la sección 17.3: las líneas a, b y c de la red de 380 V, 50 Hz llegan al punto medio de tres ramas de dos diodos cada una, entre la barra positiva y la negativa; entre las barras, la tensión Vd, y a la derecha la carga, una inductancia Ld en serie con un resistor; la corriente ia entra por la línea a e Id = 100 A circula por la barra positiva (datos supuestos).](img/cap17/esquema-rectificador.png)

- a) Calcular el valor eficaz de la corriente de línea y su THD exacta.
- b) Comparar con la THD que da un instrumento que mide hasta la armónica 25 o hasta la 49.
- c) Calcular la potencia, la potencia aparente, el factor de potencia y el aumento de pérdidas en los cables respecto de una corriente senoidal con la misma potencia.

*a) Por Parseval, sin sumar la serie.*
La corriente vale $\pm I_d$ durante dos tercios del período y cero el resto, así que $I_\text{rms} = I_d\sqrt{2/3} = 81.65$ A.
Con $I_1 = \tfrac{\sqrt6}{\pi}I_d = 77.97$ A,

$$
\text{THD} = \sqrt{\frac{I_\text{rms}^2}{I_1^2} - 1} = \sqrt{\frac{\pi^2}{9} - 1} = 31.08\,\%
$$

*b) Truncada.*
Sumando los cuadrados de las armónicas de la tabla de la sección 17.3, la THD vale 29.04 % hasta la 25 y 30.02 % hasta la 49.
Las armónicas que faltan son pequeñas, pero son muchas: decaen sólo como $1/n$, y la cola entre la 51 y el infinito aporta lo que separa 30.02 % de 31.08 %.

*c) Potencias.*
La fundamental de $i_a$ está centrada en el pico de $v_a$, así que el factor de desplazamiento es 1 y

$$
P = \sqrt3\,V_LI_1 = \sqrt3 \cdot 380 \cdot 77.97 = 51.32\ \text{kW},
\qquad
S = \sqrt3\,V_LI_\text{rms} = 53.74\ \text{kVA},
\qquad
\text{fp} = \frac{I_1}{I_\text{rms}} = \frac{3}{\pi} = 0.955
$$

Del lado de cd, la tensión media del puente es $V_d = \tfrac{3\sqrt2}{\pi}V_L = 513.18$ V y $V_dI_d = 51.32$ kW: el puente ideal no tiene pérdidas, y las dos potencias coinciden.
Una carga senoidal con la misma potencia y factor de potencia 1 tomaría 77.97 A; con la corriente del rectificador, las pérdidas en los cables son $(81.65/77.97)^2 = 1 + \text{THD}^2 = 1.0966$ veces mayores, un 9.7 % más.

*Verificación.*
`quad` sobre la onda ideal da $I_\text{rms} = 81.6497$ A y $I_1 = 77.9697$ A, iguales a las formas cerradas; las THD truncadas se obtienen al sumar los coeficientes calculados con `quad`.

*Interpretación.*
Un fp de 0.955 sin ninguna potencia reactiva a 50 Hz no se corrige con capacitores; se corrige reduciendo las armónicas: con un rectificador de doce pulsos (THD 15.2 %, sección 17.3), con filtros sintonizados como el del [capítulo 14](cap14-respuestas-en-frecuencia.md) o con un rectificador activo.
En un modelo de red, este equipo se representa con una carga de 51.3 kW y fp 1 en el flujo de potencia fundamental, y con fuentes de corriente de 15.59, 11.14, 7.09… A en las armónicas 5, 7, 11… en el flujo armónico.

*Libro: sección 17.5, ecuaciones (17.42)–(17.53), figura 17.25, ejemplos 17.8 y 17.9, pp. 778–781.*

## 17.6 Serie exponencial de Fourier

### De senos y cosenos a exponenciales

Con la identidad de Euler, $\cos n\omega_0t = \tfrac12(e^{jn\omega_0t} + e^{-jn\omega_0t})$ y $\text{sen}\,n\omega_0t = \tfrac1{2j}(e^{jn\omega_0t} - e^{-jn\omega_0t})$ (17.54).
Reemplazando en (17.3) y agrupando los términos de cada exponencial (17.55)–(17.57), la serie queda

$$
f(t) = \sum_{n=-\infty}^{\infty} c_n\,e^{jn\omega_0t}
\tag{17.58}
$$

la **serie exponencial de Fourier**, con coeficientes complejos

$$
c_n = \frac1T\int_0^T f(t)\,e^{-jn\omega_0t}\,dt
\tag{17.59}
$$

Cada armónica aparece dos veces, en $+n\omega_0$ y en $-n\omega_0$, y la mitad de su amplitud va a cada una.
Las tres formas se relacionan así:

$$
A_n\angle\phi_n = a_n - jb_n = 2c_n,
\qquad
c_0 = a_0,
\qquad
c_{-n} = c_n^*
\tag{17.60}
$$

La última igualdad vale para toda $f$ real: $|c_n|$ es par en $n$ y la fase $\theta_n$ de $c_n$, impar, de modo que la información de las frecuencias negativas repite la de las positivas.
El fasor de la armónica $n$ (sección 17.2) es $2c_n$.
Las gráficas de $|c_n|$ y de $\theta_n$ en función de $n\omega_0$, para $n$ positivo y negativo, son el **espectro complejo de amplitud** y el **espectro complejo de fase**.

!!! tip "Por qué conviene la forma exponencial"
    La integral (17.59) es una sola, en lugar de las dos de (17.8) y (17.9), y la integración con exponenciales requiere menos pasos que con senos y cosenos.
    Además, es la forma que calculan los programas: la transformada discreta de Fourier de la sección 17.7 da directamente los $c_n$.

### Parseval con los coeficientes complejos

Como $c_nc_n^* = |c_n|^2$, el valor rms queda (17.62)–(17.64)

$$
F_\text{rms}^2 = \sum_{n=-\infty}^{\infty}|c_n|^2 = |c_0|^2 + 2\sum_{n=1}^{\infty}|c_n|^2
\tag{17.63, 17.64}
$$

que es la (17.49) con $|c_n| = A_n/2$.
La potencia en 1 Ω es la misma suma (17.65), y la gráfica de $|c_n|^2$ en función de $n\omega_0$ es el **espectro de potencia**.

### El tren de pulsos y la función senc

Un tren de pulsos de altura $A$ y ancho $\tau$, centrados en $t = 0$ y con período $T$, tiene

$$
c_n = \frac1T\int_{-\tau/2}^{\tau/2} A\,e^{-jn\omega_0t}\,dt = \frac{A\tau}{T}\,\frac{\text{sen}(n\omega_0\tau/2)}{n\omega_0\tau/2} = \frac{A\tau}{T}\,\text{senc}\!\left(\frac{n\pi\tau}{T}\right)
$$

donde la **función senc** es

$$
\text{senc}(x) = \frac{\text{sen}\,x}{x},
\qquad
\text{senc}(0) = 1,
\qquad
\text{senc}(k\pi) = 0\ (k = \pm1, \pm2, \ldots)
\tag{17.68–17.70}
$$

El libro toma $A = 10$, $\tau = 2$ y $T = 10$ (figura 17.27): $c_n = 2\,\text{senc}(n\pi/5)$ (17.66).
La magnitud es $2|\text{senc}(n\pi/5)|$ y la fase, 0° o 180° según el signo del seno (17.71, 17.72); en la tabla, redondeadas a tres decimales:

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|:--|:--|:--|:--|:--|:--|:--|:--|:--|:--|:--|
| $\lvert c_n\rvert$ | 2 | 1.871 | 1.514 | 1.009 | 0.468 | 0 | 0.312 | 0.432 | 0.378 | 0.208 | 0 |
| $\theta_n$ | 0° | 0° | 0° | 0° | 0° | — | 180° | 180° | 180° | 180° | — |

La senc es la **envolvente** del espectro de amplitud (figura 17.28).

![Gráfica propia: espectro complejo de amplitud del tren de pulsos con A = 10, τ = 2 y T = 10, para n de −15 a 15. Líneas verticales de altura |cn| bajo la envolvente a trazos 2|senc(nπ/5)|: 2.00 en n = 0, 1.87, 1.51, 1.01 y 0.47 en n = 1 a 4, cero en n = 5, 0.31, 0.43, 0.38 y 0.21 en n = 6 a 9, cero en n = 10 y en 15; simétrico en n negativos.](img/cap17/grafica-senc.png)

Sus ceros caen en los $n$ múltiplos de $T/\tau = 5$; cuanto más angosto el pulso, más lejos está el primer cero y más ancho es el espectro.
La separación entre líneas es $\omega_0 = 2\pi/T$: con $\tau$ fijo, alargar el período acerca las líneas, sin cambiar la envolvente (sólo su altura, $A\tau/T$).
En el límite $T \to \infty$ queda un pulso único y un espectro continuo, que es la transformada de Fourier del capítulo 18.

!!! warning "Errata del libro"
    Figura 17.28, p. 784, rotula **0.27** la línea de $n = 9$; debe decir **0.21**, porque $|c_9| = 2\,|\text{sen}(9\pi/5)|/(9\pi/5) = 2 \cdot 0.5878/5.655 = 0.208$; las otras etiquetas (1.0, 0.47, 0.31, 0.43, 0.38) sí coinciden con (17.71).

### Ejemplos del libro, resueltos en una línea

**Ejemplo 17.10 del libro (p. 784).**
$f = e^t$ en $0 < t < 2\pi$, con $T = 2\pi$ y $\omega_0 = 1$, da $c_n = \dfrac{e^{2\pi} - 1}{2\pi(1 - jn)} = \dfrac{85.07}{1 - jn}$, es decir $|c_n| = 85.07/\sqrt{1 + n^2}$ (85.07, 60.15, 38.04, 26.90, 20.63… para $n = 0$ a 4) y $\theta_n = \tan^{-1}n$.
La integración numérica de $c_2$ con `quad` da $17.013 + j34.027$, lo mismo que $85.07/(1 - j2)$.

![Figura 17.30a: espectro de amplitud |cn| del ejemplo 17.10 para n de −5 a 5: líneas verticales bajo una envolvente a trazos, de 85 en n = 0, 60.1 en n = ±1, 38 en ±2, 26.9 en ±3, 20.6 en ±4 y 16.7 en ±5.](img/cap17/fig-17-30a.png)

??? example "Código del ejemplo 17.10"

    === "Python"

        ```python title="ejemplo_17_10.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_10.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_10.m"
        ```

- Problema de práctica 17.10: la onda cuadrada de la figura 17.1 tiene $c_0 = 1/2$ y, con (17.60), $c_n = (a_n - jb_n)/2 = -j/(n\pi)$ para $n$ impar: $f = \tfrac12 - \sum_{n\ \text{impar}}\tfrac{j}{n\pi}e^{jn\pi t}$.

**Ejemplo 17.11 del libro (p. 785).**
El diente de sierra de la figura 17.9 ($f = t$ en $0 < t < 1$, $T = 1$) tiene $c_0 = 1/2$ y $c_n = j/(2n\pi)$ ($= -jb_n/2$ con $b_n = -1/(n\pi)$): magnitud $1/(2|n|\pi)$ y fase $+90^\circ$ para $n > 0$, $-90^\circ$ para $n < 0$.

![Figura 17.9: diente de sierra f(t) que sube de 0 a 1 en cada intervalo de un segundo y cae a 0 en cada entero; se muestran los dientes entre t = −2 y t = 3.](img/cap17/fig-17-09.png)

??? example "Código del ejemplo 17.11"

    === "Python"

        ```python title="ejemplo_17_11.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_11.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_11.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 17.11, p. 786, la (17.11.6) dice $\theta_n = 90^\circ$ para todo $n \neq 0$, y la figura 17.31b) dibuja $+90^\circ$ también en las frecuencias negativas; debe decir $\theta_n = 90^\circ$ para $n > 0$ y $\theta_n = -90^\circ$ para $n < 0$, porque $c_n = j/(2n\pi)$ cambia de signo con $n$ (en una señal real, $c_{-n}$ es el conjugado de $c_n$).

!!! warning "Errata del libro"
    Problema de práctica 17.11, p. 787, pide la serie de la triangular de la figura 17.17 y da como respuesta $c_n = -j(-1)^n/(n\pi)$ para todo $n \neq 0$, con $e^{jn\pi t}$; debe decir $c_n = -j \cdot 4(-1)^{(n-1)/2}/(n^2\pi^2)$ para $n$ impar (y 0 para $n$ par) con $e^{jn\pi t/2}$, porque esa onda tiene $T = 4$, simetría de media onda y los $b_n$ del ejemplo 17.5, así que $|c_1| = 4/\pi^2 = 0.405$ y $c_2 = 0$, mientras que la respuesta impresa da $|c_1| = 0.318$ y $|c_2| = 0.159$.

La respuesta impresa es la de otra onda: el diente de sierra $f = -t$ en $-1 < t < 1$, con $T = 2$ (la integración numérica de ese diente de sierra da $c_1 = j0.3183$ y $c_4 = -j0.0796$, los valores impresos).
La figura 17.32 dibuja los espectros de esa respuesta impresa, y tiene además dos erratas propias:

!!! warning "Errata del libro"
    Figura 17.32, p. 787, las líneas de $n = \pm4$ dicen 0.8; debe decir 0.08, porque $1/(4\pi) = 0.0796$.

!!! warning "Errata del libro"
    Figura 17.32b), p. 787, dibuja la misma fase en $n$ y en $-n$ (−90° en ±1 y ±3, +90° en ±2 y ±4); debe decir fases opuestas en $n$ y en $-n$, porque el espectro de fase de toda señal real es impar, ya que $c_{-n} = c_n^*$.

### Ejemplo: la segunda armónica de la corriente de conexión de un transformador

Ejemplo original, con datos supuestos y un modelo simplificado.
Al energizar un transformador en vacío, el flujo del núcleo comienza con una componente de cd que depende del instante de conexión, y el núcleo se satura sólo en los semiciclos de un signo.
La corriente de conexión (*inrush*) es entonces un pulso por ciclo, siempre del mismo signo: casi nula mientras el núcleo no está saturado y grande mientras lo está.
Como la inductancia saturada es casi constante y el flujo es senoidal más una cd, cada pulso tiene forma de casquete de coseno:

$$
i(\theta) = I_p\,\frac{\cos\theta - \cos\alpha}{1 - \cos\alpha}\quad \text{para } |\theta| < \alpha,
\qquad
i(\theta) = 0\ \text{en el resto del período},
\qquad
\theta = \omega_0t
$$

con $2\alpha$ el ángulo de saturación en cada ciclo.
En régimen, en cambio, la corriente de magnetización se satura igual en los dos semiciclos: un casquete positivo y uno negativo por ciclo.

- a) Calcular los coeficientes $c_n$ con una FFT y obtener el contenido de cd, segunda y tercera armónica respecto de la fundamental para varios $\alpha$.
- b) Comparar con la corriente de magnetización simétrica de igual $\alpha$ y explicar la diferencia con la simetría.
- c) Explicar cómo un relé diferencial usa este resultado.

*a) Los coeficientes con una FFT.*
Con $N$ muestras de un período, $\theta_k = 2\pi k/N$, la integral (17.59) se aproxima por la suma $c_n \approx \tfrac1N\sum_k i(\theta_k)\,e^{-j2\pi kn/N}$, que es exactamente lo que calcula `numpy.fft.fft` dividido por $N$.
Con $N = 65\,536$ y $A_n = 2|c_n|$:

| $\alpha$ (saturación $2\alpha$) | cd / $A_1$ | $A_2/A_1$ | $A_3/A_1$ |
|:--|:--|:--|:--|
| 120° (240°) | 75.7 % | 17.13 % | 8.57 % |
| 90° (180°) | 63.7 % | 42.44 % | 0 |
| 60° (120°) | 55.75 % | 70.50 % | 35.25 % |
| 45° (90°) | 53.2 % | 82.59 % | 58.40 % |
| 30° (60°) | 51.4 % | 91.99 % | 79.67 % |

El caso $\alpha = 90^\circ$ es el coseno rectificado de media onda del ejemplo 17.4: $a_0 = 1/\pi$, $a_1 = 1/2$, $a_2 = 0.2122$, y $0.2122/0.5 = 42.44\,\%$.
Cuanto más angosto es el pulso (más corto el tiempo de saturación), más se parece a un impulso y más uniforme es su espectro: la segunda armónica se acerca a la fundamental.

*b) Con simetría de media onda.*
La corriente simétrica es el pulso menos el mismo pulso corrido medio período, así que sus coeficientes son $c_n\left(1 - e^{-jn\pi}\right) = c_n\left[1 - (-1)^n\right]$: las armónicas impares se duplican y las pares (y la cd) se anulan.
Es la simetría de media onda de la sección 17.3.
Para $\alpha = 60^\circ$, la corriente de magnetización tiene $A_3/A_1 = 35.25\,\%$ y $A_5/A_1 = 7.05\,\%$, igual que la de conexión en las impares, pero cero segunda armónica.

![Gráfica propia, en dos paneles. A la izquierda, dos períodos de 20 ms de la corriente normalizada al pico, con α = 60°: la de conexión, en trazo lleno, es un casquete positivo de 6.67 ms de ancho centrado en 0 y en 20 ms, y cero el resto del tiempo; la de magnetización, a trazos, agrega casquetes negativos iguales centrados en 10 y 30 ms. A la derecha, barras de la cd y de las armónicas 1 a 7 en porcentaje de la fundamental: la conexión tiene cd 55.8 %, segunda 70.5 %, tercera 35.3 % y armónicas 4 a 7 menores que 10 %; la magnetización sólo tiene armónicas impares, con la tercera también en 35.3 %.](img/cap17/grafica-conexion.png)

*c) La restricción por segunda armónica.*
Un relé diferencial de transformador compara la corriente que entra con la que sale; al energizar, toda la corriente de conexión entra y no sale, y el relé la vería como una falla interna.
Una corriente de falla, en cambio, es esencialmente senoidal (con una cd que decae) y tiene poca segunda armónica.
Por eso el relé calcula $A_2/A_1$ de la corriente diferencial con una FFT como la de este ejemplo y bloquea el disparo si supera un umbral ajustable; con un umbral supuesto de 15 %, los cinco casos de la tabla quedan bloqueados.
El modelo es simple (los núcleos modernos se saturan menos y la cd de la conexión decae en algunos ciclos), pero muestra el principio: la segunda armónica es el indicio de una corriente sin simetría de media onda.

*Verificación.*
Las amplitudes de la FFT coinciden en cuatro decimales con las integrales (17.8) calculadas con `quad` (por ejemplo, para $\alpha = 60^\circ$, $A_1 = 0.3910\,I_p$ y $A_2 = 0.2757\,I_p$ por los dos caminos), y la de la corriente simétrica tiene cd y armónicas pares menores que $10^{-18}$.

*Libro: sección 17.6, ecuaciones (17.54)–(17.72), figuras 17.27–17.32, ejemplos 17.10 y 17.11, pp. 781–787.*

## 17.7 Análisis de Fourier con PSpice

### Fourier a partir de un análisis transitorio

Los simuladores no calculan las integrales (17.6)–(17.9) sobre una fórmula: simulan el circuito en el tiempo y después descomponen la forma de onda que obtuvieron.
Para analizar una señal sola basta una fuente cargada con un resistor de 1 Ω (figura 17.33); para analizar la respuesta de un circuito se pide el análisis sobre la tensión o la corriente que interese.
PSpice informa la cd y las armónicas (nueve por omisión) en forma de **seno y ángulo**:

$$
v_o(t) = a_0 + \sum_{n=1}^{9} A_n\,\text{sen}(n\omega_0t + \psi_n),
\qquad
A_n = \sqrt{a_n^2 + b_n^2}
\tag{17.73, 17.74}
$$

junto con las componentes normalizadas, $A_n/A_1$, y las fases normalizadas, $\psi_n - \psi_1$.
Como $\text{sen}(x + 90^\circ) = \cos x$, el ángulo de seno es el de coseno más 90°: $\psi_n = \phi_n + 90^\circ$, con $\phi_n$ el de (17.13).
Un coseno puro resulta con $\psi = +90^\circ$ y un seno puro con $0^\circ$; con ngspice, una fuente $\cos 2\pi t$ da, efectivamente, 90°.

!!! warning "Errata del libro"
    Ecuación (17.74), p. 787, dice $\psi_n = \phi_n - \pi/2$ con $\phi_n = \tan^{-1}(b_n/a_n)$; debe decir $\psi_n = \pi/2 - \tan^{-1}(b_n/a_n)$, es decir $\psi_n = \phi_n + 90^\circ$ con el $\phi_n$ de (17.13), porque $a_n\cos x + b_n\,\text{sen}\,x = A_n\,\text{sen}(x + \psi_n)$ exige $\text{sen}\,\psi_n = a_n/A_n$ y $\cos\psi_n = b_n/A_n$.

Con $f = \cos\omega_0t$ ($a_1 = 1$, $b_1 = 0$) la fórmula impresa da $\psi_1 = -90^\circ$, y $\text{sen}(\omega_0t - 90^\circ) = -\cos\omega_0t$, el signo opuesto; la corregida da $+90^\circ$, lo mismo que ngspice.

El libro describe dos herramientas:

- la **DFT** (transformada discreta de Fourier), que se habilita en el análisis transitorio y deja una tabla en el archivo de salida (sección 17.7.1);
- la **FFT** (transformada rápida de Fourier), un algoritmo eficiente para calcular la misma DFT, que en PSpice A/D muestra el espectro como gráfica (sección 17.7.2); se ve todo el espectro en una sola gráfica, pero las armónicas pequeñas no se distinguen.

Las dos aproximan la serie exponencial: con $N$ muestras por período, $c_n \approx \tfrac1N\sum_k f(t_k)\,e^{-j2\pi kn/N}$, como en el ejemplo de la corriente de conexión.

### Con ngspice

En estos apuntes las simulaciones se hacen con ngspice, cuyo equivalente es la orden `.four`:

```spice
* onda cuadrada del ejemplo 17.1 sobre 1 ohm
V1 1 0 pulse(0 1 0 1u 1u 1 2)
R1 1 0 1
.tran 0.1m 12 0 0.1m
.options nfreqs=9 fourgridsize=20000
.four 0.5 v(1)
.end
```

- `.four f0 v(1)` da la cd y `nfreqs` armónicas (nueve por omisión) de `v(1)`, con la misma forma de seno y ángulo de PSpice.
- Analiza **el último período** de la simulación, y las fases se miden desde el comienzo de ese período: conviene que el tiempo final sea un número entero de períodos, así el origen coincide con el de la fuente.
- Interpola la solución en una grilla de `fourgridsize` puntos por período (200 por omisión) y calcula la DFT sobre ella. En una onda con saltos esto agrega un **atraso de fase** de medio intervalo de grilla, unos $180^\circ\,n/N_g$: con la grilla por omisión, $0.9^\circ$ por orden armónico; con 20 000 puntos, $0.009^\circ$.
- El tiempo final tiene que alcanzar el estado estable (varias constantes de tiempo, no sólo varios períodos), y el paso tiene que ser pequeño frente al período; si no, los resultados cambian mucho, como muestra el ejemplo 17.13.

### Ejemplo 17.12 del libro: los coeficientes de la onda cuadrada

La onda cuadrada de la figura 17.1 (0 a 1 V, $T = 2$ s, $f_0 = 0.5$ Hz) se analiza con PSpice para obtener sus coeficientes.

![Figura 17.36: esquema de PSpice: fuente de pulsos V3 con el + arriba, con los atributos V1=0, V2=1, TD=0, TF=1u, TR=1u, PW=1 y PER=2, entre la tierra 0 y el nodo 1; un resistor R1 de 1 Ω del nodo 1 a tierra y un marcador de tensión V en el nodo 1.](img/cap17/fig-17-36.png)

*Planteo.*
Una fuente `pulse` de 0 a 1 V, con flancos de 1 µs, ancho de 1 s y período de 2 s, sobre 1 Ω.
El libro simula 12 s (seis períodos) con un paso de 10 ms; no hay transitorio que esperar, porque el circuito es un resistor.

*Resultados.*
La serie del ejemplo 17.1 en forma de seno y ángulo es $\tfrac12 + \sum_{n\ \text{impar}}\tfrac{2}{n\pi}\,\text{sen}(n\pi t + 0^\circ)$:

| | cd | $A_1$ | $A_3$ | $A_5$ | $A_7$ | $A_2$, $A_4$… | $\psi_n$ |
|:--|:--|:--|:--|:--|:--|:--|:--|
| Exacto, $2/(n\pi)$ | 0.5 | 0.63662 | 0.21221 | 0.12732 | 0.09095 | 0 | 0° |
| ngspice, paso 10 ms, grilla 200 | 0.5 | 0.63665 | 0.21229 | 0.12746 | 0.09113 | $< 10^{-15}$ | $-0.9n^\circ$ |
| ngspice, paso 0.1 ms, grilla 20 000 | 0.5 | 0.63662 | 0.21221 | 0.12732 | 0.09095 | $< 10^{-16}$ | $-0.009n^\circ$ |
| PSpice, según el libro | 0.4990 | 0.6366 | 0.2122 | 0.1273 | 0.09088 | $2.0 \times 10^{-3}$ | $\approx -0.18n^\circ$ |

ngspice reproduce los coeficientes exactos y no encuentra armónicas pares.
Las que muestra la tabla del libro, de $2.0 \times 10^{-3}$, junto con la cd de 0.4990, son las de un pulso unos 2 ms más corto que el real (con ancho $\tau$, $A_2 = \tfrac1\pi|\text{sen}(2\pi\tau/T)|$, y 2 ms de diferencia dan 0.0020): un error numérico de la simulación, no una propiedad de la onda.
Esa es la conclusión del ejemplo: antes de aceptar una armónica pequeña en un resultado de simulación, hay que verificar si se mantiene con un paso y una grilla más finos.

??? example "Código del ejemplo 17.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_17_12.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_12.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_12.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 17.12, p. 790, dice que la onda cuadrada tiene armónicas impares «con fase $\psi_n = -90^\circ$»; debe decir $\psi_n = 0^\circ$, porque la serie es de senos puros y la tabla de PSpice que el libro acaba de mostrar da fases de $-0.18^\circ$ a $-1.6^\circ$, no de $-90^\circ$.

Los $-90^\circ$ son el ángulo $\phi_n$ de la forma de coseno, (17.13), no el $\psi_n$ de la forma de seno: hasta la (17.74) impresa da $0^\circ$ para un seno puro.

*Libro: ejemplo 17.12, figuras 17.36 y 17.37, pp. 789–790.*

!!! warning "Errata del libro"
    Problema de práctica 17.12, pp. 790–791, pide los coeficientes de la función de la figura 17.7, pero la respuesta (cd 0.495, $f_0 = 1$ Hz, $A_1 = 0.3184$, $A_2 = 0.1593$, es decir $1/(n\pi)$) es la del diente de sierra de la figura 17.9; debe decir figura 17.9, porque la de la figura 17.7 tiene $f_0 = 0.5$ Hz, cd 0.25 y $A_1 = 0.377$ (ejemplo 17.2).

En la misma tabla hay tres valores con la potencia de diez cambiada:

!!! warning "Errata del libro"
    Problema de práctica 17.12, p. 791, en la tabla, la componente normalizada de la armónica 4 dice 2.506E−03; debe decir 2.506E−01, porque 0.07979/0.3184 = 0.2506.

!!! warning "Errata del libro"
    Problema de práctica 17.12, p. 791, en la tabla, la componente de la armónica 5 dice 6.392E−01; debe decir 6.392E−02, porque 0.2008 · 0.3184 = 0.0639.

!!! warning "Errata del libro"
    Problema de práctica 17.12, p. 791, en la tabla, la componente normalizada de la armónica 6 dice 1.676E−03; debe decir 1.676E−01, porque 0.05337/0.3184 = 0.1676.

### Ejemplo 17.13 del libro, en pocas líneas: Fourier de una respuesta transitoria

Una fuente $v_s = 12\,\text{sen}(200\pi t)\,u(t)$ V alimenta 1 Ω en serie con el paralelo de 1 Ω y 1 H, y se pide la corriente $i(t)$ del inductor.

![Figura 17.38: fuente vs en serie con un resistor de 1 Ω; a continuación, en paralelo, un resistor de 1 Ω y un inductor de 1 H; i(t) es la corriente del inductor.](img/cap17/fig-17-38.png)

Visto desde el inductor, el resto del circuito es un equivalente de Thevenin de $6\,\text{sen}(200\pi t)$ V y 0.5 Ω, así que $\tau = L/R = 2$ s, doscientas veces el período de 10 ms.
La solución completa es

$$
i(t) = 9.549\left[e^{-0.5t} - \cos(200\pi t + 0.046^\circ)\right]\ \text{mA},
\qquad t > 0
$$

donde 9.549 mA $= 6/|0.5 + j200\pi|$.
El estado estable es sólo la senoide; la exponencial es el transitorio de conexión, que en los 100 ms simulados apenas decae (vale 9.106 mA en promedio durante el último período).
El análisis de Fourier de ese último período la interpreta como una «componente de cd», porque no distingue un transitorio lento de una cd: es la advertencia de la sección 17.1, el método de Fourier vale para señales periódicas en estado estable.

Los valores de la tabla del libro (cd 8.583 mA, fundamental 8.730 mA) dependen del paso de la simulación.
Con ngspice y la grilla por omisión de `.four` (200 puntos), la cd y la fundamental del último período valen 9.106 y 9.549 mA con un paso de 1 µs (lo mismo que la solución exacta), 9.103 y 9.542 mA con 0.1 ms, 8.869 y 8.941 mA con 1 ms, y 13.84 y 7.92 mA con 2 ms; con `fourgridsize=20000` cambia sólo la última cifra de algunos (9.543 mA con 0.1 ms; 8.868 y 8.943 mA con 1 ms).

??? example "Código del ejemplo 17.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_17_13.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_13.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_13.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 17.13, p. 792, dice que la respuesta es $i(t) = (9.549e^{-0.5t} - 9.549)\cos(200\pi t)\,u(t)$ mA; debe decir $i(t) = (9.549e^{-0.5t} - 9.549\cos 200\pi t)\,u(t)$ mA, porque el coseno multiplica sólo al término de régimen: con el paréntesis impreso, la corriente en $t = 5$ ms valdría 0.024 mA en lugar de 19.07 mA.

Con el paréntesis impreso tampoco habría la cd de unos 9 mA que muestra la propia tabla de PSpice.

*Libro: ejemplo 17.13, figuras 17.38–17.40, pp. 791–792.*

### Ejemplos del libro, resueltos en una línea

- Problema de práctica 17.13: una fuente de corriente $4\,\text{sen}(4000\pi t)$ A (2 kHz) sobre 10 Ω en paralelo con 2 F ve prácticamente sólo el capacitor ($1/(\omega C) = 39.8$ µΩ, frente a 10 Ω), y la tensión de régimen es $4/(\omega C) = 159.2$ µV de pico.
  La fuente de la figura 17.41 inyecta la corriente en el nodo superior, el borne + de $v$, y el capacitor comienza descargado: $v \approx (4/\omega C)(1 - \cos\omega t)$, siempre positiva.
  ngspice (paso 1 µs, 5 ms simulados) da $v = 159.1 - 159.2\cos(4000\pi t)$ µV, es decir $159.1 + 159.2\,\text{sen}(4000\pi t - 90^\circ)$ µV, donde la cd es el resto de la conexión y decae con $\tau = RC = 20$ s; con 0.1 µs y con grillas de 200 a 100 000 puntos no cambia ninguna cifra.

!!! warning "Errata del libro"
    P. 792, el epígrafe de la figura 17.41 dice «Para el problema de práctica 17.14»; debe decir 17.13, porque el enunciado del problema de práctica 17.13 aplica su fuente «al circuito de la figura 17.41».

!!! warning "Errata del libro"
    Problema de práctica 17.13, p. 792, dice $v(t) = -150.72 + 145.5\,\text{sen}(4\pi \cdot 10^3t + 90^\circ) + \cdots$ µV; debe decir $v(t) = 159.1 + 159.2\,\text{sen}(4\pi \cdot 10^3t - 90^\circ) + \cdots$ µV, porque la fuente de la figura 17.41 inyecta la corriente por el borne + de $v$ y carga el capacitor desde cero, así que el valor medio de $v$ es positivo.

Los dos signos del libro cambian juntos, como si la fuente se hubiera simulado invertida (o $v$ se hubiera medido con la polaridad opuesta); no es otro circuito, porque los módulos corresponden a los mismos 10 Ω y 2 F.
Es un descuido probable: en SPICE, una fuente `I n+ n-` hace circular su corriente por dentro de ella de `n+` a `n-`, así que la entrega al nodo `n-`.
Que además los módulos sean entre 5 y 9 % menores (150.72 y 145.5 contra 159.1 y 159.2 µV) es un efecto del paso, no de la grilla.
El libro no informa el paso, y ngspice, que controla el paso de otra manera, no reproduce sus números exactos; pero con 62.5 µs (ocho puntos por período) da una fundamental de 145.1 µV y una segunda armónica espuria del 1.0 %, parecidas al 145.5 µV y al 1.27 % del libro, y con 1 µs las dos diferencias desaparecen.

!!! warning "Errata del libro"
    Problema de práctica 17.13, p. 792, en la tabla, la componente normalizada de la armónica 4 dice 6.946E−02; debe decir 6.946E−03, porque 1.010E−06/1.455E−04 = 6.94E−03.

*Libro: sección 17.7, ecuaciones (17.73) y (17.74), figuras 17.33–17.41, ejemplos 17.12 y 17.13, pp. 787–792.*

## 17.8 Aplicaciones

El libro elige dos aplicaciones de la serie de Fourier: los analizadores de espectro y los filtros.
En redes de potencia corresponden a los **analizadores de calidad de energía**, que miden armónicas, y a los **filtros de armónicas**.

### Analizadores de espectro y el teorema del muestreo

La tabla 17.4 del libro da los intervalos de frecuencia de señales comunes: el audio, la radio de AM y FM, la televisión, la telefonía celular, las microondas, la luz.
Cuando el espectro termina en una armónica $N$, la señal está **limitada en ancho de banda**:

$$
f(t) = \sum_{n=-N}^{N} c_n\,e^{jn\omega_0t} = a_0 + \sum_{n=1}^{N} A_n\cos(n\omega_0t + \phi_n)
\tag{17.75}
$$

Con $\omega_0$ conocida, esa señal queda determinada por $2N + 1$ números: $a_0$, $A_1 \ldots A_N$ y $\phi_1 \ldots \phi_N$.
De ahí se deduce el **teorema del muestreo**: basta conocer $2N + 1$ valores de la señal en un período, porque son $2N + 1$ ecuaciones para esas $2N + 1$ incógnitas.

Un **analizador de espectro** muestra las amplitudes de las componentes en función de la frecuencia: es la vista en el dominio de la frecuencia de lo que un osciloscopio muestra en el dominio del tiempo.
Un analizador de calidad de energía hace lo mismo con las tensiones y las corrientes de la red: muestrea una ventana de un número entero de ciclos de la fundamental, calcula la DFT y entrega la amplitud y la fase de cada armónica, la THD y las potencias.
Las normas de medición fijan la ventana, la sincronización y el agrupamiento de las componentes (como referencia, la serie IEC 61000).

El teorema tiene una condición que se debe verificar: la señal tiene que estar **limitada** a $N$ armónicas.
Si no lo está, las armónicas de orden mayor se pliegan sobre las de orden menor (**aliasing**) y las falsean.
La corriente ideal del rectificador de la sección 17.3, muestreada con 27 puntos por período (el mínimo para 13 armónicas) y con la primera muestra medio intervalo después del centro del bloque positivo, da en la DFT $A_5 = 17.7$ A en lugar de 22.1 A y $A_{13} = 10.5$ A en lugar de 8.5 A, y además una cd y armónicas pares y triples que la onda no tiene; con 4096 puntos y la misma fase el error de $A_5$ baja a 0.15 %.
El resultado depende de dónde cae la primera muestra: con ella en el centro del bloque, la DFT da $A_5 = 22.37$ A y $A_{13} = 9.35$ A, sin cd, y con 4096 puntos el error de $A_5$ es 0.07 %.
Con aliasing, la armónica medida cambia con la fase del muestreo, lo que no ocurre con una señal limitada en banda.

![Gráfica propia: barras de la cd y de las armónicas 2 a 13 de la corriente ideal del rectificador, en A de pico, exactas en gris y calculadas con una DFT de 27 muestras por período en naranja, con la primera muestra medio intervalo después del centro del bloque positivo. Las exactas sólo existen en 5 (22.1), 7 (15.8), 11 (10.0) y 13 (8.5). La DFT da 17.7 en la quinta, 18.6 en la séptima, 4.9 en la undécima y 10.5 en la decimotercera, y además una cd y armónicas 2, 3, 4, 6, 8, 9, 10 y 12 de entre 0.5 y 7.4 A que la onda no tiene. El título indica la fundamental: 110.3 A exacta, 113.8 A con 27 muestras.](img/cap17/grafica-aliasing.png)

Por eso un instrumento filtra la señal con un pasabajas antes de muestrearla (el filtro antialiasing del capítulo 14) y muestrea mucho más rápido que el mínimo.

### Filtros

Conocer el espectro de la entrada permite elegir un filtro que deje pasar las componentes que interesan y rechace las demás:

- Un **pasabajas** con frecuencia de corte $\omega_c \ll \omega_0$ deja pasar sólo la cd: es el filtro de salida de una fuente de alimentación, que de una tensión rectificada conserva el valor promedio (figura 17.43).
- Un **pasabanda** con frecuencia central $\omega_0$ y ancho de banda $B \ll \omega_0$ deja pasar sólo la fundamental: de una onda cuadrada extrae una senoide de la misma frecuencia (figura 17.44).
- Un pasaaltas ya apareció en el ejemplo 17.6: rechaza la cd y deja pasar casi intactas las armónicas altas.

El libro usa $\omega_c$ para la frecuencia central del pasabanda, en lugar del $\omega_0$ del capítulo 14, para no confundirla con la fundamental de la señal.

En una red, el filtro de armónicas se usa de modo inverso: no está en serie con la señal, sino en **derivación**, y lo que se busca es que la armónica **no** llegue a la red.
El filtro sintonizado del [capítulo 14](cap14-respuestas-en-frecuencia.md) es un *RLC* en serie de impedancia mínima cerca de la quinta armónica, conectado en la barra donde se inyecta: ofrece a la corriente de quinta armónica un camino de baja impedancia que la desvía de la red.
En la red de tres barras, con los mismos 25 A de pico de quinta armónica, la impedancia de la barra a 250 Hz pasó de 121.23 Ω (con el banco de capacitores) a 20.55 Ω (con el filtro), y la tensión armónica, de 2.85 % a 0.48 %.
Es la misma idea del pasabanda, vista desde la carga: la corriente de cada armónica se reparte entre la red y el filtro según sus impedancias a esa frecuencia, y el diseño consiste en que el filtro tenga la menor impedancia en las armónicas que inyecta la carga ($6k \pm 1$ para un rectificador de seis pulsos) sin crear una resonancia paralela en otra.

### Ejemplos del libro, resueltos en una línea

**Ejemplo 17.14 del libro (p. 795).**
El diente de sierra de la figura 17.45a), el mismo de la figura 17.9 ($\omega_0 = 2\pi$ rad/s), pasa por el pasabajas ideal de la figura 17.45b) con corte en 10 rad/s; sólo quedan la cd y la fundamental ($4\pi = 12.57 > 10$), así que $y(t) = \tfrac12 - \tfrac1\pi\,\text{sen}\,2\pi t$.

![Figura 17.45: a) diente de sierra x(t) que sube de 0 a 1 en cada segundo, entre t = −1 y t = 3; b) módulo |H| del pasabajas ideal, 1 entre ω = 0 y ω = 10 rad/s y 0 después.](img/cap17/fig-17-45.png)

??? example "Código del ejemplo 17.14"

    === "Python"

        ```python title="ejemplo_17_14.py"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_17_14.m"
        --8<-- "docs/apuntes/src/cap17/ejemplo_17_14.m"
        ```

- Problema de práctica 17.14: con un pasabanda ideal entre 15 y 35 rad/s pasan $n = 3$ (18.85 rad/s), 4 (25.13) y 5 (31.42), y $y(t) = -\tfrac{1}{3\pi}\,\text{sen}\,3\omega_0t - \tfrac{1}{4\pi}\,\text{sen}\,4\omega_0t - \tfrac{1}{5\pi}\,\text{sen}\,5\omega_0t$.

*Libro: sección 17.8, ecuación (17.75), tabla 17.4, figuras 17.42–17.46, ejemplo 17.14, pp. 793–796.*

## 17.9 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Serie trigonométrica | $f = a_0 + \sum(a_n\cos n\omega_0t + b_n\,\text{sen}\,n\omega_0t)$, $\omega_0 = 2\pi/T$ | (17.3) |
| Coeficientes | $a_0 = \tfrac1T\int_0^Tf$; $a_n, b_n = \tfrac2T\int_0^Tf\cos$, $\tfrac2T\int_0^Tf\,\text{sen}$ | (17.6), (17.8), (17.9) |
| Amplitud y fase | $A_n\angle\phi_n = a_n - jb_n$, con el coseno como referencia | (17.10)–(17.14) |
| Simetrías | par: $b_n = 0$; impar: $a_0 = a_n = 0$; media onda: sólo armónicas impares | (17.18), (17.28), (17.33) |
| Circuitos | un circuito fasorial por armónica, con $\mathbf{Z}(n\omega_0)$; las respuestas se suman en el tiempo | (17.40), (17.41) |
| Potencia promedio | $P = V_{dc}I_{dc} + \tfrac12\sum V_nI_n\cos(\theta_n - \phi_n)$ (sin el $\tfrac12$ en valores eficaces) | (17.46) |
| Valor rms (Parseval) | $F_\text{rms}^2 = a_0^2 + \tfrac12\sum A_n^2 = \sum\lvert c_n\rvert^2$ | (17.49), (17.63) |
| THD y factor de potencia | $\text{THD} = \sqrt{I_\text{rms}^2 - I_1^2}/I_1$; $\text{fp} = \cos(\theta_1 - \phi_1)/\sqrt{1 + \text{THD}^2}$ con tensión senoidal | |
| Serie exponencial | $c_n = \tfrac1T\int_0^Tf\,e^{-jn\omega_0t}\,dt$; $2c_n = a_n - jb_n$; $c_{-n} = c_n^*$ | (17.58)–(17.60) |
| Tren de pulsos | $c_n = \tfrac{A\tau}{T}\,\text{senc}(n\pi\tau/T)$ | (17.66) |
| PSpice y ngspice | $A_n\,\text{sen}(n\omega_0t + \psi_n)$, $\psi_n = \phi_n + 90^\circ$; se analiza el último período | (17.73), (17.74) corregida |
| Muestreo | $N$ armónicas quedan determinadas por $2N + 1$ muestras por período, si no hay armónicas mayores | (17.75) |
| Rectificador de seis pulsos | armónicas $6k \pm 1$, $I_n = I_1/n$, THD 31.08 %, fp $= 3/\pi$ | |
| Secuencias armónicas | $3k$: cero (se suman en el neutro); $6k + 1$: positiva; $6k - 1$: negativa | |

Ideas que conviene retener:

- Una forma de onda periódica es una suma de una cd y senoides de frecuencias $n\omega_0$; el fasor de cada una es $a_n - jb_n = 2c_n$, y se calcula multiplicando por la senoide correspondiente y promediando.
- Examinar la simetría antes de integrar reduce el trabajo a la mitad y anticipa qué armónicas hay: una forma de onda con simetría de media onda sólo tiene armónicas impares, y por eso en una red en condiciones normales casi no hay pares.
- Un circuito lineal con excitación periódica se resuelve con un circuito fasorial por armónica; los fasores de distintas frecuencias no se suman entre sí, las senoides sí.
- La potencia se suma armónica por armónica, y los valores eficaces se suman en cuadratura; una corriente armónica con tensión senoidal no transporta energía, pero calienta y baja el factor de potencia.
- Los inductores atenúan las armónicas de corriente y los capacitores las amplifican, en proporción al orden armónico.
- El orden de una armónica decide su secuencia: las triples se suman en el neutro y quedan atrapadas en un triángulo; un rectificador de seis pulsos sólo inyecta $6k \pm 1$, y uno de doce, $12k \pm 1$.
- Un simulador o un instrumento calculan la serie con una DFT sobre muestras: la exactitud de la armónica que muestran depende del paso, la grilla y el filtro antialiasing que usaron; una armónica pequeña inesperada hay que confirmarla con una simulación más fina.

## Para practicar

Problemas del libro (pp. 798–807), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 17.2 Series trigonométricas de Fourier | [17.1](../respuestas/cap17-las-series-de-fourier.md#p17-1), [17.3](../respuestas/cap17-las-series-de-fourier.md#p17-3), [17.6](../respuestas/cap17-las-series-de-fourier.md#p17-6), [17.9](../respuestas/cap17-las-series-de-fourier.md#p17-9) | 17.1 a 17.16 |
| 17.3 Consideraciones de simetría | [17.17](../respuestas/cap17-las-series-de-fourier.md#p17-17), [17.18](../respuestas/cap17-las-series-de-fourier.md#p17-18), [17.21](../respuestas/cap17-las-series-de-fourier.md#p17-21), [17.29](../respuestas/cap17-las-series-de-fourier.md#p17-29) | 17.17 a 17.31 |
| 17.4 Aplicaciones en circuitos | [17.32](../respuestas/cap17-las-series-de-fourier.md#p17-32), [17.33](../respuestas/cap17-las-series-de-fourier.md#p17-33), [17.38](../respuestas/cap17-las-series-de-fourier.md#p17-38), [17.41](../respuestas/cap17-las-series-de-fourier.md#p17-41) | 17.32 a 17.42 |
| 17.5 Potencia promedio y valores rms | [17.43](../respuestas/cap17-las-series-de-fourier.md#p17-43), [17.44](../respuestas/cap17-las-series-de-fourier.md#p17-44), [17.47](../respuestas/cap17-las-series-de-fourier.md#p17-47), [17.49](../respuestas/cap17-las-series-de-fourier.md#p17-49) | 17.43 a 17.49 |
| 17.6 Serie exponencial de Fourier | [17.50](../respuestas/cap17-las-series-de-fourier.md#p17-50), [17.54](../respuestas/cap17-las-series-de-fourier.md#p17-54), [17.55](../respuestas/cap17-las-series-de-fourier.md#p17-55), [17.61](../respuestas/cap17-las-series-de-fourier.md#p17-61) | 17.50 a 17.65 |
| 17.7 Análisis de Fourier con PSpice | [17.66](../respuestas/cap17-las-series-de-fourier.md#p17-66), [17.69](../respuestas/cap17-las-series-de-fourier.md#p17-69), [17.71](../respuestas/cap17-las-series-de-fourier.md#p17-71) | 17.66 a 17.71 |
| 17.8 Aplicaciones | [17.73](../respuestas/cap17-las-series-de-fourier.md#p17-73), [17.74](../respuestas/cap17-las-series-de-fourier.md#p17-74), [17.75](../respuestas/cap17-las-series-de-fourier.md#p17-75) | 17.72 a 17.76 |
| Problemas de mayor extensión | [17.78](../respuestas/cap17-las-series-de-fourier.md#p17-78), [17.81](../respuestas/cap17-las-series-de-fourier.md#p17-81), [17.82](../respuestas/cap17-las-series-de-fourier.md#p17-82) | 17.77 a 17.82 |

Los problemas marcados con asterisco son el 17.7, el 17.12, el 17.36 y el 17.40; el 17.70 repite el 17.40 con PSpice, y conviene resolver los dos y comparar.
Llevan el ícono de MATLAB el 17.2, el 17.7, el 17.20, el 17.28 y el 17.46, y el de problema de diseño, el 17.75; todos se resuelven igual con NumPy y `scipy.integrate.quad`, como los ejemplos de estos apuntes.
Los problemas de la sección 17.7 piden PSpice; con ngspice se usa `.four`, con un tiempo final que sea un número entero de períodos y una `fourgridsize` grande si la onda tiene saltos.
El 17.50 es la serie exponencial del diente de sierra $f = t$ en $-1 < t < 1$, la que en realidad responde el problema de práctica 17.11.

Los más cercanos a los ejemplos originales de estos apuntes: el 17.13 (dos semiondas de distinta altura, sin simetría de media onda, que tienen cd y armónicas pares como la corriente de conexión); el 17.55 y el 17.80 (la corriente rectificada de media onda, el caso $\alpha = 90^\circ$ de ese ejemplo); el 17.41 (una tensión rectificada de onda completa en un pasabajas, el lado de cd de un rectificador); el 17.74 (una corriente con cd, 50 Hz y 100 Hz); el 17.44 (la potencia de un elemento con tensión y corriente distorsionadas, como la carga con capacitor); el 17.78 (potencia a partir de armónicas dadas en valores rms, como en los ejemplos originales); y el 17.81 (potencia, coeficientes $c_n$ y reparto de la potencia entre la cd y las armónicas de la corriente rectificada de onda completa, como el balance de Parseval del rectificador).

Las preguntas de repaso de la p. 798 sirven como autoevaluación rápida.

!!! warning "Errata del libro"
    Respuestas de las preguntas de repaso, p. 798, dice «17.10c»; debe decir 17.10b, porque la opción c) es «espectrógramo» y el instrumento que muestra el espectro de una señal es el analizador de espectro, la opción b).
