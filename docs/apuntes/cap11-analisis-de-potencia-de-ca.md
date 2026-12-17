# Capítulo 11: Análisis de potencia de ca

Los capítulos 9 y 10 enseñaron a calcular tensiones y corrientes en estado estable senoidal; este capítulo estudia la energía que esas tensiones y corrientes transfieren.
El resultado no es un solo número: en ca la potencia instantánea oscila al doble de la frecuencia de la red, y de esa oscilación se extraen varias magnitudes distintas, cada una con su unidad y su uso.
La **potencia promedio** (W) es la que se convierte en calor, trabajo o luz; la **potencia reactiva** (VAR) mide la energía que va y viene entre la fuente y los elementos que almacenan energía; la **potencia aparente** (VA) es la que dimensiona los equipos; el **factor de potencia** indica qué fracción de la aparente es útil.
Las cuatro caben en un solo número complejo, la **potencia compleja** $\mathbf{S} = P + jQ$, que se obtiene directamente de los fasores.
El capítulo agrega el valor **eficaz** (rms), la condición de máxima transferencia de potencia en ca, la conservación de la potencia compleja, la corrección del factor de potencia y dos aplicaciones: la medición con el wattímetro y la facturación de la energía.

Para el estudio de las redes eléctricas de potencia, este capítulo aporta el vocabulario.
Un **flujo de potencia** (en inglés *power flow* o *load flow*) es el cálculo de las tensiones de barra que hacen que en cada barra se cumpla el balance de potencia compleja de la sección 11.7; los datos de una carga se dan en MW y Mvar, no en ohms; el límite térmico de una línea o de un transformador se da en MVA; las tarifas penalizan el bajo factor de potencia; y los bancos de capacitores que un problema de optimización conecta o desconecta se dimensionan en Mvar con la fórmula de la sección 11.8.
La expresión $P = V_1V_2\operatorname{sen}\delta/X$ de la potencia transportada por una línea, que el capítulo 9 adelantó, se demuestra aquí con la potencia compleja (sección 11.6).

!!! note "Convención de estos apuntes: valores de pico y valores eficaces"
    Hasta el capítulo 10 el módulo de un fasor fue la **amplitud** (valor de pico) de la senoide, y con esa convención las fórmulas de potencia llevan un factor $\tfrac{1}{2}$: $P = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i)$.
    En la sección 11.4 el libro introduce el **valor eficaz** (rms), $V_{\text{rms}} = V_m/\sqrt{2}$, y desde ahí escribe las potencias con fasores eficaces, sin el $\tfrac{1}{2}$.
    Las dos formas dan el mismo número:

    $$
    \mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^* = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*
    $$

    Estos apuntes siguen al libro: fasores de pico en las secciones 11.2 y 11.3, fasores eficaces desde la 11.4.
    Los ejemplos originales usan siempre valores eficaces, que son los de la práctica de las redes (una barra «de 132 kV» tiene 132 kV eficaces entre fases).
    Las redes trifásicas equilibradas de esos ejemplos se analizan con su **equivalente por fase** (una fase y el neutro, con la tensión de fase $V_{\text{línea}}/\sqrt{3}$); las potencias totales son tres veces las de una fase, como se justifica en el capítulo 12.

## Objetivos

Al terminar el capítulo se puede:

- obtener la potencia instantánea absorbida por un elemento de ca, separar su parte constante de su parte de frecuencia doble, y explicar por qué es negativa en algunos intervalos;
- calcular la potencia promedio a partir de las senoides o de los fasores, y reconocer que un resistor siempre absorbe y que un inductor o un capacitor no absorben nada en promedio;
- encontrar la impedancia de carga que extrae la máxima potencia promedio de un circuito de ca, con carga compleja o puramente resistiva;
- calcular el valor eficaz de una señal periódica cualquiera, incluida una corriente con armónicos, y usarlo para escribir las potencias sin el factor $\tfrac{1}{2}$;
- calcular la potencia aparente, el factor de potencia y su ángulo, y decir si el factor de potencia está adelantado o atrasado;
- calcular la potencia compleja de una carga con $\mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*$, $I_{\text{rms}}^2\mathbf{Z}$ o $V_{\text{rms}}^2/\mathbf{Z}^*$, y dibujar su triángulo de potencia;
- calcular el flujo de potencia activa y reactiva por una línea entre dos barras, sus pérdidas, y la aproximación $P \approx V_1V_2\operatorname{sen}\delta/X$;
- hacer el balance de potencia compleja de una red y usarlo como verificación;
- dimensionar un banco de capacitores para llevar una carga a un factor de potencia dado, y estimar su efecto sobre la corriente, las pérdidas y la caída de tensión de la línea;
- predecir la lectura de un wattímetro y calcular una factura con cargo por demanda y penalización por factor de potencia.

## 11.1 Introducción

Hasta aquí el análisis de ca se ocupó de tensiones y corrientes; en este capítulo el centro es la **potencia**, que es la magnitud de interés en un sistema que lleva energía de un lugar a otro.
Los equipos se especifican por la potencia que pueden manejar sin dañarse, y la red pública la entrega en ca de 50 Hz o 60 Hz porque la ca permite transmitir en alta tensión (capítulo 9).
El libro define primero la potencia instantánea y la promedio, construye a partir de ellas los demás conceptos y termina con la medición y el costo de la electricidad.

```mermaid
flowchart LR
    A["11.2 p(t) = v(t) i(t)<br/>P = ½ Vm Im cos(θv − θi)"] --> B["11.3 Máxima transferencia<br/>ZL = ZTh*"]
    A --> C["11.4 Valor eficaz<br/>Vrms = Vm/√2"]
    C --> D["11.5 Potencia aparente S = Vrms Irms<br/>fp = P/S"]
    D --> E["11.6 Potencia compleja<br/>S = Vrms Irms* = P + jQ"]
    E --> F["11.7 Conservación<br/>ΣS = 0"]
    E --> G["11.8 Corrección del fp<br/>QC = P(tan θ1 − tan θ2)"]
    F --> H["Flujo de potencia en una red"]
    G --> I["11.9 Medición y costo"]
```

*Libro: sección 11.1, p. 458.*

## 11.2 Potencia instantánea y promedio

### La potencia instantánea

Como en el capítulo 2, la potencia que absorbe un elemento en cada instante es el producto de su tensión por su corriente, con la convención pasiva de signos (la corriente entra por el terminal marcado $+$):

$$
p(t) = v(t)\,i(t)
\tag{11.1}
$$

Se mide en watts, y es la rapidez con que el elemento recibe energía en ese instante: si $p > 0$ la absorbe, si $p < 0$ la devuelve.

Sea una red pasiva lineal cualquiera alimentada por una fuente senoidal (figura 11.1 del libro), con tensión y corriente en sus terminales

$$
v(t) = V_m\cos(\omega t + \theta_v),
\qquad
i(t) = I_m\cos(\omega t + \theta_i)
\tag{11.2}
$$

donde $V_m$ e $I_m$ son las amplitudes y $\theta_v$, $\theta_i$ las fases.
El producto es

$$
p(t) = V_mI_m\cos(\omega t + \theta_v)\cos(\omega t + \theta_i)
\tag{11.3}
$$

y con la identidad del producto de cosenos,

$$
\cos A\cos B = \tfrac{1}{2}\bigl[\cos(A - B) + \cos(A + B)\bigr]
\tag{11.4}
$$

queda

$$
p(t) = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i) + \tfrac{1}{2}V_mI_m\cos(2\omega t + \theta_v + \theta_i)
\tag{11.5}
$$

La potencia instantánea tiene dos términos:

- uno **constante**, que sólo depende de la diferencia de fase entre tensión y corriente;
- uno **senoidal de frecuencia $2\omega$**, de amplitud $\tfrac{1}{2}V_mI_m$, que no depende de esa diferencia.

Por eso $p(t)$ se repite cada $T/2$, la mitad del período de la tensión: en una red de 50 Hz la potencia instantánea oscila a 100 Hz.
La oscilación tiene siempre la misma amplitud y está centrada en el término constante; si ese término es menor que $\tfrac{1}{2}V_mI_m$ (es decir, si $\theta_v \ne \theta_i$), hay intervalos de cada ciclo en que $p < 0$ y la red **devuelve** energía a la fuente.
Eso sólo puede ocurrir si la red tiene inductores o capacitores, que guardan energía durante una parte del ciclo y la entregan en la siguiente.

![Gráfica propia: potencia instantánea del ejemplo 11.1 del libro durante un período de la tensión (16.67 ms). Arriba, v(t) de 120 V de pico e i(t) de 10 A de pico, con la corriente atrasada 55°. Abajo, p(t) oscila al doble de frecuencia entre un máximo de 944.1 W y un mínimo de −255.9 W, alrededor de una recta a trazos en 344.1 W, la potencia promedio; las zonas con p negativa están sombreadas.](img/cap11/grafica-potencia-instantanea.png)

La gráfica, con los datos del ejemplo 11.1 del libro, muestra los dos términos: $p(t)$ oscila con amplitud $\tfrac{1}{2} \cdot 120 \cdot 10 = 600$ W alrededor de 344.1 W, y es negativa el 30.6 % del tiempo.

### La potencia promedio

La potencia instantánea cambia demasiado rápido para que sirva como dato; lo que interesa (y lo que miden los instrumentos) es su promedio.
El libro lo define así: «La potencia promedio, en watts, es el promedio de la potencia instantánea a lo largo de un periodo» (p. 459).

$$
P = \frac{1}{T}\int_0^T p(t)\,dt
\tag{11.6}
$$

Reemplazando (11.5), la integral se separa en dos (ecuación 11.7 del libro): el promedio del término constante es el mismo término, y el promedio de la senoide de frecuencia $2\omega$ sobre un período entero es cero.
Queda

$$
P = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i)
\tag{11.8}
$$

Da el mismo resultado promediar sobre $T$ o sobre $T/2$, el período propio de $p(t)$.
Como el coseno es par, sólo importa la **diferencia** de fases, en cualquier orden.
La potencia promedio también se llama **potencia real** o **activa**.

### La potencia promedio con fasores

Para calcular $p(t)$ hacen falta las senoides; para calcular $P$ bastan los fasores $\mathbf{V} = V_m\angle\theta_v$ e $\mathbf{I} = I_m\angle\theta_i$.
El producto de la tensión por el **conjugado** de la corriente resta los ángulos:

$$
\tfrac{1}{2}\mathbf{V}\mathbf{I}^* = \tfrac{1}{2}V_mI_m\angle(\theta_v - \theta_i) = \tfrac{1}{2}V_mI_m\bigl[\cos(\theta_v - \theta_i) + j\operatorname{sen}(\theta_v - \theta_i)\bigr]
\tag{11.9}
$$

y su parte real es (11.8):

$$
P = \tfrac{1}{2}\operatorname{Re}\bigl[\mathbf{V}\mathbf{I}^*\bigr] = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i)
\tag{11.10}
$$

La parte imaginaria de (11.9) será la potencia reactiva de la sección 11.6.
Hay que conjugar la corriente y no la tensión: con $\mathbf{V}^*\mathbf{I}$ la parte real es la misma, pero la imaginaria cambia de signo, y en la sección 11.6 ese signo importa.

### Dos casos extremos

- **Carga resistiva** ($\theta_v = \theta_i$): el coseno vale 1, y

  $$
  P = \tfrac{1}{2}I_m^2R = \tfrac{1}{2}V_mI_m = \tfrac{1}{2}|\mathbf{I}|^2R
  \tag{11.11}
  $$

  con $|\mathbf{I}|^2 = \mathbf{I}\mathbf{I}^*$.
  El término constante de (11.5) es igual a la amplitud de la oscilación, así que $p(t) \ge 0$ en todo instante: el resistor nunca devuelve energía.
- **Carga puramente reactiva** ($\theta_v - \theta_i = \pm 90^\circ$): el coseno se anula, y

  $$
  P = \tfrac{1}{2}V_mI_m\cos 90^\circ = 0
  \tag{11.12}
  $$

  La potencia instantánea es una senoide pura de frecuencia $2\omega$: el inductor o el capacitor toman energía durante medio ciclo de $p$ y la devuelven entera durante el otro.

En una impedancia general $\mathbf{Z} = R + jX$, sólo la parte resistiva absorbe potencia promedio, y $P = \tfrac{1}{2}|\mathbf{I}|^2R$ sigue valiendo con la $R$ de la impedancia (ejemplo 11.2 del libro).

!!! tip "La potencia trifásica es constante"
    En una sola fase, la potencia instantánea oscila a $2\omega$ y llega a ser negativa.
    En un sistema trifásico equilibrado, los términos de frecuencia doble de las tres fases están desfasados 120° entre sí y se cancelan: la potencia instantánea total es constante e igual a la promedio (capítulo 12).
    Por eso un generador trifásico entrega un par constante a su turbina, y un motor trifásico no vibra al doble de la frecuencia de la red como uno monofásico.

### Ejemplos del libro, resueltos en una línea

- Ejemplo 11.1 (p. 461): con $v = 120\cos(377t + 45^\circ)$ V e $i = 10\cos(377t - 10^\circ)$ A, (11.5) da $p(t) = 600\cos 55^\circ + 600\cos(754t + 35^\circ) = 344.1 + 600\cos(754t + 35^\circ)$ W, y $P = 344.1$ W es el término constante (es el caso de la gráfica anterior; el libro redondea $600\cos 55^\circ = 344.15$ a 344.2 W).

    ??? example "Código del ejemplo 11.1"

        === "Python"

            ```python title="ejemplo_11_1.py"
            --8<-- "docs/apuntes/src/cap11/ejemplo_11_1.py"
            ```

        === "Octave"

            ```matlab title="ejemplo_11_1.m"
            --8<-- "docs/apuntes/src/cap11/ejemplo_11_1.m"
            ```

- Ejemplo 11.2 (p. 461): $120\angle 0^\circ$ V sobre $30 - j70\,\Omega$ ($76.16\angle{-66.80^\circ}\,\Omega$) hace circular $1.576\angle 66.80^\circ$ A; $P = \tfrac{1}{2}(120)(1.576)\cos(-66.80^\circ) = 37.24$ W, que coincide con $\tfrac{1}{2}|\mathbf{I}|^2R = \tfrac{1}{2}(1.576)^2(30)$.

![Esquema propio del ejemplo 11.2, que el libro no dibuja: la fuente fasorial V = 120∠0° V, con el + arriba, alimenta la impedancia Z = 30 − j70 Ω, dibujada como un resistor de 30 Ω en la línea superior seguido de un capacitor de −j70 Ω que baja a la línea inferior; la corriente I sale por el + de la fuente.](img/cap11/esquema-ejemplo-11-2.png)

??? example "Código del ejemplo 11.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_2.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_2.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_2.m"
        ```

- Ejemplo 11.3 (p. 462): $5\angle 30^\circ$ V sobre $4\,\Omega$ en serie con $-j2\,\Omega$ dan $\mathbf{I} = 1.118\angle 56.57^\circ$ A; la fuente entrega $\tfrac{1}{2}(5)(1.118)\cos(-26.57^\circ) = 2.5$ W y el resistor absorbe $\tfrac{1}{2}(1.118)^2(4) = 2.5$ W: el capacitor no absorbe potencia promedio.

![Figura 11.3: fuente de 5∠30° V a la izquierda, con el + arriba; la corriente I sale por la línea superior hacia la derecha, atraviesa un resistor de 4 Ω y baja por un capacitor de −j2 Ω hasta la línea inferior.](img/cap11/fig-11-03.png)

??? example "Código del ejemplo 11.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_3.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_3.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_3.m"
        ```

### Ejemplo 11.4 del libro: la potencia de cada elemento

Se pide la potencia promedio de cada fuente y de cada elemento pasivo del circuito de la figura 11.5 (p. 463); el libro lo resuelve por lazos, y aquí se resuelve por nodos, con la potencia compleja de cada elemento como adelanto de la sección 11.7.

![Figura 11.5: a) fuente de corriente de 4∠0° A (elemento 1) hacia arriba a la izquierda; resistor de 20 Ω (elemento 2) arriba hacia el nodo central; inductor de j10 Ω (elemento 3) del nodo central a la línea inferior; capacitor de −j5 Ω (elemento 4) arriba hacia la derecha; fuente de tensión de 60∠30° V (elemento 5) a la derecha, con el + arriba. b) el mismo circuito con la tensión V1 sobre la fuente de corriente, V2 sobre el resistor y las corrientes de lazo I1 e I2, ambas en sentido horario.](img/cap11/fig-11-05.png)

*Planteo.*
Los fasores son de pico, como en el libro.
Sea $\mathbf{V}_a$ la tensión del nodo central (arriba del inductor) respecto de la línea inferior.
La fuente de corriente impone 4 A en su rama, que llegan al nodo a través del resistor; la LCK en ese nodo, con $\mathbf{V}_s = 60\angle 30^\circ = 51.96 + j30$ V, es

$$
4 = \frac{\mathbf{V}_a}{j10} + \frac{\mathbf{V}_a - \mathbf{V}_s}{-j5}
$$

*Tensiones y corrientes.*
Como $1/(j10) + 1/(-j5) = -j0.1 + j0.2 = j0.1$ S,

$$
\mathbf{V}_a = \frac{4 + j0.2\,\mathbf{V}_s}{j0.1} = \frac{-2 + j10.39}{j0.1} = 103.92 + j20 = 105.8\angle 10.89^\circ\,\text{V}
$$

La corriente del inductor (hacia abajo), la del capacitor (de izquierda a derecha, que entra a la fuente de tensión por su $+$) y la tensión de la fuente de corriente ($+$ arriba) son

$$
\mathbf{I}_L = \frac{\mathbf{V}_a}{j10} = 2 - j10.39 = 10.58\angle{-79.11^\circ}\,\text{A},
\qquad
\mathbf{I}_C = \frac{\mathbf{V}_a - \mathbf{V}_s}{-j5} = 2 + j10.39 = 10.58\angle 79.11^\circ\,\text{A}
$$

$$
\mathbf{V}_1 = 20 \cdot 4 + \mathbf{V}_a = 183.92 + j20 = 185.0\angle 6.21^\circ\,\text{V}
$$

$\mathbf{I}_C$ es la corriente de lazo $\mathbf{I}_2$ del libro, y $\mathbf{I}_L = \mathbf{I}_1 - \mathbf{I}_2$.

*Potencias.*
Con $\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^*$ y la convención pasiva en cada elemento (la fuente de corriente entrega su corriente por el terminal $+$, así que su potencia absorbida lleva un signo menos):

| Elemento | Cálculo | $P$ (W) | $Q$ (VAR) |
|:--|:--|--:|--:|
| 1, fuente de corriente | $-\tfrac{1}{2}\mathbf{V}_1 (4)$ | −367.8 | −40 |
| 2, resistor de 20 Ω | $\tfrac{1}{2}(4)^2(20)$ | 160.0 | 0 |
| 3, inductor de $j10\,\Omega$ | $\tfrac{1}{2}\lvert\mathbf{I}_L\rvert^2(j10)$ | 0 | 560 |
| 4, capacitor de $-j5\,\Omega$ | $\tfrac{1}{2}\lvert\mathbf{I}_C\rvert^2(-j5)$ | 0 | −280 |
| 5, fuente de tensión | $\tfrac{1}{2}\mathbf{V}_s\mathbf{I}_C^*$ | 207.8 | −240 |
| Suma | | 0 | 0 |

La columna $P$ es la respuesta del libro: la fuente de corriente entrega 367.8 W, que se reparten entre el resistor (160 W) y la fuente de tensión, que **absorbe** 207.8 W porque la corriente entra por su terminal positivo y forma con su tensión un ángulo de 49.1°, menor que 90°.
El inductor y el capacitor no absorben potencia promedio.
La columna $Q$, que el libro no calcula, también suma cero: es la conservación de la potencia reactiva de la sección 11.7.

*Verificación.*
Un análisis `.ac` en ngspice con $\omega = 1$ rad/s ($L = 10$ H, $C = 0.2$ F) da $\mathbf{V}_1 = 183.92 + j20$ V, $\mathbf{V}_a = 103.92 + j20$ V y una corriente de $2 + j10.39$ A entrando por el $+$ de la fuente de tensión, los mismos valores.

??? example "Código del ejemplo 11.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_4.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_4.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_4.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 11.4, p. 464, dice que la tensión del inductor es $j10(\mathbf{I}_1 - \mathbf{I}_2) = 10.58\angle{-79.1^\circ} + 90^\circ$; debe decir $105.8\angle 10.9^\circ$ V, porque el módulo de la corriente, 10.58 A, se multiplica por los 10 Ω de la reactancia; la línea siguiente del libro ya usa 105.8 V, así que $P_3 = 0$ no cambia.

*Libro: sección 11.2, ecuaciones (11.1)–(11.12), figuras 11.1–11.6, ejemplos 11.1–11.4, pp. 458–464.*

## 11.3 Máxima transferencia de potencia promedio

### El problema

En la sección 4.8 se vio que un circuito resistivo entrega la máxima potencia a una carga cuando la resistencia de carga es igual a la de Thevenin.
En ca la carga es una impedancia $\mathbf{Z}_L = R_L + jX_L$ y hay dos parámetros que ajustar.
El circuito que alimenta la carga se reemplaza por su equivalente de Thevenin (figura 11.7), con $\mathbf{Z}_{\text{Th}} = R_{\text{Th}} + jX_{\text{Th}}$ (ecuaciones 11.13).

![Figura 11.7: a) un bloque «Circuito lineal» con dos terminales a los que se conecta una impedancia de carga ZL; b) el equivalente de Thevenin: fuente VTh en serie con ZTh, que alimenta a ZL con una corriente I.](img/cap11/fig-11-07.png)

La corriente de carga y la potencia promedio que recibe (fasores de pico) son

$$
\mathbf{I} = \frac{\mathbf{V}_{\text{Th}}}{(R_{\text{Th}} + jX_{\text{Th}}) + (R_L + jX_L)}
\tag{11.14}
$$

$$
P = \tfrac{1}{2}|\mathbf{I}|^2R_L = \frac{|\mathbf{V}_{\text{Th}}|^2R_L/2}{(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2}
\tag{11.15}
$$

### La condición de máximo

Se anulan las dos derivadas parciales de (11.15) (ecuaciones 11.16 del libro).
La reactancia aparece sólo en el denominador, al cuadrado: $P$ es máxima cuando ese término se anula,

$$
X_L = -X_{\text{Th}}
\tag{11.17}
$$

es decir, cuando la reactancia de la carga **cancela** la de la fuente y el circuito queda en resonancia.
La derivada respecto de $R_L$ se anula con

$$
R_L = \sqrt{R_{\text{Th}}^2 + (X_{\text{Th}} + X_L)^2}
\tag{11.18}
$$

y, con (11.17), $R_L = R_{\text{Th}}$.
Las dos condiciones juntas son el **teorema de la máxima transferencia de potencia promedio**:

$$
\mathbf{Z}_L = R_{\text{Th}} - jX_{\text{Th}} = \mathbf{Z}_{\text{Th}}^*
\tag{11.19}
$$

La carga debe ser la conjugada de la impedancia de Thevenin; se dice entonces que está **adaptada** (el libro dice «equilibrada») a la fuente.
Reemplazando en (11.15), la potencia máxima es

$$
P_{\text{máx}} = \frac{|\mathbf{V}_{\text{Th}}|^2}{8R_{\text{Th}}}
\tag{11.20}
$$

con $\mathbf{V}_{\text{Th}}$ de pico; con el valor eficaz de la sección siguiente, $P_{\text{máx}} = V_{\text{Th,rms}}^2/(4R_{\text{Th}})$, la misma forma que en cd.

### Carga puramente resistiva

Si la carga no puede tener reactancia ($X_L = 0$), (11.18) da

$$
R_L = \sqrt{R_{\text{Th}}^2 + X_{\text{Th}}^2} = |\mathbf{Z}_{\text{Th}}|
\tag{11.21}
$$

La resistencia óptima es el **módulo** de la impedancia de Thevenin, no su parte real; la potencia que se obtiene es menor que (11.20), porque la reactancia de la fuente queda sin compensar.

!!! warning "Las redes de potencia no trabajan adaptadas"
    Con la carga adaptada, la carga recibe la misma potencia que se disipa en $R_{\text{Th}}$: el rendimiento es a lo sumo del 50 %, y en el circuito real puede ser menor (en el ejemplo siguiente, la fuente entrega 7.77 W para que la carga reciba 2.37 W).
    Eso es aceptable en comunicaciones, donde la señal es débil y lo que importa es aprovecharla (una antena, un amplificador, problemas 11.86 y 11.95), pero no en una red eléctrica, donde lo que importa es el rendimiento: allí la impedancia de la carga es decenas de veces mayor que la de la red que la alimenta, y las pérdidas son unos pocos por ciento.
    La idea sí reaparece en las redes como **límite**: la potencia que una línea puede transportar tiene un máximo (sección 11.6), y operar cerca de él es operar cerca de la pérdida de estabilidad.

### Ejemplo 11.5 del libro: la carga que extrae la máxima potencia

Se busca la impedancia de carga que toma la máxima potencia promedio del circuito de la figura 11.8, y esa potencia (p. 466).

![Figura 11.8: fuente de 10∠0° V a la izquierda; resistor serie de 4 Ω hacia un nodo del que baja una rama de 8 Ω en serie con −j6 Ω; desde ese nodo, un inductor de j5 Ω en serie lleva a la carga ZL, a la derecha.](img/cap11/fig-11-08.png)

*Equivalente de Thevenin.*
Con la fuente pasivada, desde la carga se ve $j5\,\Omega$ en serie con el paralelo de 4 Ω y $8 - j6\,\Omega$:

$$
\mathbf{Z}_{\text{Th}} = j5 + \frac{4(8 - j6)}{12 - j6} = j5 + (2.933 - j0.533) = 2.933 + j4.467\,\Omega
$$

Sin carga no circula corriente por el inductor, y la tensión de Thevenin es la de la rama de 8 Ω y $-j6\,\Omega$, por divisor de tensión:

$$
\mathbf{V}_{\text{Th}} = 10\,\frac{8 - j6}{12 - j6} = 7.333 - j1.333 = 7.454\angle{-10.30^\circ}\,\text{V}
$$

*Carga y potencia.*
Por (11.19) y (11.20),

$$
\mathbf{Z}_L = \mathbf{Z}_{\text{Th}}^* = 2.933 - j4.467\,\Omega,
\qquad
P_{\text{máx}} = \frac{7.454^2}{8 \cdot 2.933} = 2.368\,\text{W}
$$

La carga es capacitiva, para cancelar la reactancia inductiva de la fuente.

*Verificación.*
Maximizando numéricamente (11.15) sobre $R_L$ y $X_L$ (Nelder-Mead, SciPy) se llega a $R_L = 2.9333\,\Omega$, $X_L = -4.4667\,\Omega$ y $P = 2.3674$ W.
En ngspice, con $\omega = 1$ rad/s y la carga formada por 2.9333 Ω en serie con 0.22388 F, la tensión sobre el resistor de carga da $\tfrac{1}{2}|\mathbf{V}_R|^2/R_L = 2.3674$ W.

*Comparación.*
Si la carga sólo pudiera ser un resistor, la óptima sería $|\mathbf{Z}_{\text{Th}}| = 5.344\,\Omega$, que recibe 1.678 W (el 71 % del máximo); un resistor de 2.933 Ω, igual a $R_{\text{Th}}$ pero sin la reactancia que compensa, recibe todavía menos, 1.499 W.
La corriente de la fuente con la carga adaptada resulta $1.553\angle 0^\circ$ A: la fuente entrega $\tfrac{1}{2}(10)(1.553) = 7.77$ W, y sólo el 30.5 % llega a la carga.

??? example "Código del ejemplo 11.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_5.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_5.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_5.m"
        ```

### Ejemplos del libro, resueltos en una línea

- Ejemplo 11.6 (p. 467): carga sólo resistiva en el circuito de la figura 11.11; $\mathbf{Z}_{\text{Th}} = (40 - j30) \parallel j20 = 9.412 + j22.35\,\Omega$ y $\mathbf{V}_{\text{Th}} = 72.76\angle 134.0^\circ$ V; por (11.21), $R_L = |\mathbf{Z}_{\text{Th}}| = 24.25\,\Omega$, la corriente es $72.76\angle 134.0^\circ/(33.66 + j22.35) = 1.80\angle 100.4^\circ$ A y $P = \tfrac{1}{2}(1.80)^2(24.25) = 39.3$ W.

![Figura 11.11: fuente de 150∠30° V a la izquierda, con el + arriba; en la línea superior, un resistor de 40 Ω y un capacitor de −j30 Ω en serie llevan a un nodo del que bajan, en paralelo, un inductor de j20 Ω y la carga resistiva RL, a la derecha.](img/cap11/fig-11-11.png)

??? example "Código del ejemplo 11.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_6.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_6.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_6.m"
        ```

*Libro: sección 11.3, ecuaciones (11.13)–(11.21), figuras 11.7–11.12, ejemplos 11.5 y 11.6, pp. 464–467.*

## 11.4 Valor eficaz o rms

### La definición: misma potencia en un resistor

Se busca la corriente continua que calentaría un resistor igual que una corriente periódica dada.
Esa corriente es el **valor eficaz** de la periódica.
En el circuito de ca de la figura 11.13 del libro, el resistor absorbe en promedio

$$
P = \frac{1}{T}\int_0^T i^2R\,dt = \frac{R}{T}\int_0^T i^2\,dt
\tag{11.22}
$$

y en el de cd, con una corriente constante $I_{\text{ef}}$,

$$
P = I_{\text{ef}}^2R
\tag{11.23}
$$

Igualando,

$$
I_{\text{ef}} = \sqrt{\frac{1}{T}\int_0^T i^2\,dt}
\tag{11.24}
$$

y de la misma forma para la tensión,

$$
V_{\text{ef}} = \sqrt{\frac{1}{T}\int_0^T v^2\,dt}
\tag{11.25}
$$

La expresión se lee de afuera hacia adentro como «raíz de la media del cuadrado», en inglés *root mean square*: por eso se llama **valor rms** o **valor cuadrático medio**,

$$
I_{\text{ef}} = I_{\text{rms}},
\qquad
V_{\text{ef}} = V_{\text{rms}}
\tag{11.26}
$$

y, para cualquier señal periódica $x(t)$,

$$
X_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T x^2\,dt}
\tag{11.27}
$$

El orden de las operaciones importa: primero el cuadrado, después el promedio y al final la raíz.
El rms de una constante es la constante; el de una senoide no es su promedio, que es cero.

### El rms de una senoide

Para $i(t) = I_m\cos\omega t$, como $\cos^2\omega t = \tfrac{1}{2}(1 + \cos 2\omega t)$ y el coseno promedia cero,

$$
I_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T I_m^2\cos^2\omega t\,dt} = \frac{I_m}{\sqrt{2}}
\tag{11.28}
$$

$$
V_{\text{rms}} = \frac{V_m}{\sqrt{2}}
\tag{11.29}
$$

El factor $1/\sqrt{2} = 0.7071$ vale **sólo para senoides**; una onda cuadrada, una triangular o una corriente con armónicos tienen otra relación entre su pico y su rms, que hay que calcular con (11.27).
La fase tampoco importa: cualquier senoide de amplitud $I_m$ tiene rms $I_m/\sqrt{2}$.

### Las potencias con valores eficaces

Reemplazando $V_m = \sqrt{2}V_{\text{rms}}$ e $I_m = \sqrt{2}I_{\text{rms}}$ en (11.8) y (11.11), el $\tfrac{1}{2}$ desaparece:

$$
P = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i) = V_{\text{rms}}I_{\text{rms}}\cos(\theta_v - \theta_i)
\tag{11.30}
$$

$$
P = I_{\text{rms}}^2R = \frac{V_{\text{rms}}^2}{R}
\tag{11.31}
$$

Por eso la industria eléctrica da tensiones y corrientes en valores eficaces: los «220 V» o «230 V» de un tomacorriente doméstico (los «110 V» o «120 V» del libro, en las redes de 60 Hz de América) son valores eficaces, y la tensión llega a picos de $\sqrt{2}$ veces ese valor, 311 V o 325 V (170 V en una red de 120 V, pregunta de repaso 11.3).
Los voltímetros y amperímetros de ca indican valores eficaces, y la potencia se obtiene de (11.30) sin el factor $\tfrac{1}{2}$.

!!! note "Desde aquí, fasores eficaces"
    El libro define el **fasor eficaz** dividiendo el de pico por $\sqrt{2}$: $\mathbf{V}_{\text{rms}} = \mathbf{V}/\sqrt{2} = V_{\text{rms}}\angle\theta_v$ (ecuación 11.38).
    Las impedancias no cambian, porque $\mathbf{V}_{\text{rms}}/\mathbf{I}_{\text{rms}} = \mathbf{V}/\mathbf{I}$; las leyes de Kirchhoff tampoco, porque son lineales.
    Sólo cambian las potencias, que pierden el $\tfrac{1}{2}$: $P = \operatorname{Re}\bigl[\mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*\bigr]$.
    En lo que sigue, un fasor rotulado «rms» o «eficaz» (como la fuente de «30∠0° V rms» de la figura 11.18) es eficaz, y uno sin rótulo en una fórmula de potencia con $\tfrac{1}{2}$ es de pico.
    El error frecuente es mezclar las dos convenciones: usar el fasor eficaz con la fórmula de $\tfrac{1}{2}$ da la mitad de la potencia, y el de pico con la fórmula sin $\tfrac{1}{2}$, el doble.

### El rms de una suma de senoides de distinta frecuencia

Si $i(t) = I_0 + \sum_k \sqrt{2}I_k\cos(k\omega t + \phi_k)$, con $I_k$ eficaces, al elevar al cuadrado aparecen los cuadrados de cada término y los productos cruzados.
Cada producto cruzado es, por (11.4), una suma de senoides de frecuencias $(k \pm n)\omega$, que promedian cero en un período; sólo quedan los cuadrados:

$$
I_{\text{rms}} = \sqrt{I_0^2 + I_1^2 + I_2^2 + \cdots}
$$

Los valores eficaces de componentes de **distinta** frecuencia se suman como los catetos de un triángulo rectángulo, sin importar las fases.
Con componentes de la **misma** frecuencia no: primero se suman los fasores y después se toma el módulo.
Ésta es la herramienta del problema 11.37 y de las corrientes con armónicos del ejemplo siguiente.

### Ejemplos del libro, resueltos en una línea

- Ejemplo 11.7 (p. 469): la onda de la figura 11.14 sube como $5t$ de 0 a 10 A en $0 < t < 2$ s y vale $-10$ A en $2 < t < 4$ s; $I_{\text{rms}}^2 = \tfrac{1}{4}\bigl[\int_0^2 25t^2\,dt + \int_2^4 100\,dt\bigr] = \tfrac{1}{4}(66.67 + 200) = 66.67\,\text{A}^2$, $I_{\text{rms}} = 8.165$ A, y en 2 Ω disipa $66.67 \cdot 2 = 133.3$ W.

![Figura 11.14: la corriente i(t) en función de t, de período 4 s: sube en línea recta de 0 a 10 A entre t = 0 y t = 2 s, salta a −10 A y se queda ahí hasta t = 4 s, y se repite (rampas de 4 a 6 y de 8 a 10 s).](img/cap11/fig-11-14.png)

??? example "Código del ejemplo 11.7"

    === "Python"

        ```python title="ejemplo_11_7.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_7.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_7.m"
        ```

- Ejemplo 11.8 (p. 470): una senoide de 10 V de pico rectificada en media onda tiene la mitad de la energía de la senoide completa en cada período, así que $V_{\text{rms}}^2 = \tfrac{1}{2}(10^2/2) = 25\,\text{V}^2$, $V_{\text{rms}} = 5$ V (no $10/\sqrt{2}$), y en 10 Ω disipa 2.5 W.

![Figura 11.16: la tensión v(t) rectificada en media onda: arcos de senoide de 10 V de pico entre 0 y π y entre 2π y 3π, y cero en los semiperíodos intermedios.](img/cap11/fig-11-16.png)

??? example "Código del ejemplo 11.8"

    === "Python"

        ```python title="ejemplo_11_8.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_8.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_8.m"
        ```

### Ejemplo: el valor eficaz de una corriente con armónicos

Ejemplo original, con datos supuestos: la tensión y el contenido armónico de la corriente se eligieron para el ejemplo, del orden de los de un edificio comercial con muchas cargas electrónicas.
Una fase de la alimentación de un edificio tiene una tensión de fase senoidal de 230 V eficaces, 50 Hz, que se toma como referencia.
Las fuentes electrónicas (computadoras, iluminación LED, variadores de velocidad) toman una corriente no senoidal; su análisis de Fourier (capítulo 17) da una fundamental de 100 A eficaces atrasada 20° y armónicas de orden 3, 5 y 7:

$$
i(t) = \sqrt{2}\,\bigl[100\cos(\omega t - 20^\circ) + 30\cos(3\omega t + 40^\circ) + 20\cos(5\omega t - 70^\circ) + 10\cos(7\omega t + 15^\circ)\bigr]\ \text{A}
$$

- a) Calcular la corriente eficaz y la distorsión armónica total (THD), el cociente entre el rms de las armónicas y el de la fundamental.
- b) Calcular la potencia promedio, la aparente y el factor de potencia, y compararlo con el coseno del ángulo de la fundamental.
- c) Calcular en qué proporción aumentan las pérdidas en los conductores respecto de una corriente senoidal con la misma fundamental.
- d) Calcular el pico de la corriente y su factor de cresta (pico sobre rms).

*a) Corriente eficaz.*
Las componentes son de frecuencias distintas, y sus valores eficaces se suman en cuadratura:

$$
I_{\text{rms}} = \sqrt{100^2 + 30^2 + 20^2 + 10^2} = \sqrt{11\,400} = 106.77\,\text{A}
$$

$$
\text{THD} = \frac{\sqrt{30^2 + 20^2 + 10^2}}{100} = \frac{37.42}{100} = 37.4\,\%
$$

Aunque las armónicas suman 60 A si se suman sus módulos, sólo agregan 6.8 A al valor eficaz.

*b) Potencias.*
La potencia promedio es el promedio de $v(t)\,i(t)$.
Como la tensión sólo tiene fundamental, los productos de la tensión por las armónicas de corriente promedian cero (son productos de senoides de distinta frecuencia), y sólo la fundamental aporta, con (11.30):

$$
P = 230 \cdot 100\cos 20^\circ = 21.61\,\text{kW}
$$

La potencia aparente usa la corriente eficaz completa (sección 11.5):

$$
S = V_{\text{rms}}I_{\text{rms}} = 230 \cdot 106.77 = 24.56\,\text{kVA},
\qquad
\text{fp} = \frac{P}{S} = \frac{21.61}{24.56} = 0.880
$$

El coseno del ángulo de la fundamental es $\cos 20^\circ = 0.940$ (se lo suele llamar **factor de potencia de desplazamiento**); el factor de potencia verdadero es menor, porque las armónicas aumentan la corriente sin aportar potencia.
Un banco de capacitores puede corregir el desplazamiento, pero no la distorsión: para eso hacen falta filtros.

*c) Pérdidas.*
Las pérdidas en un conductor de resistencia $R$ son $I_{\text{rms}}^2R$ por (11.31); respecto de la fundamental sola, la proporción es $11\,400/10\,000 = 1.14$: **14 % más** pérdidas para la misma potencia útil.

*d) Pico.*

![Gráfica propia: un período (20 ms) de la corriente del ejemplo. La forma de onda, deformada por las armónicas, tiene un pico de 190.74 A en t = 0.174 ms y otro negativo del mismo valor medio período después; se superponen la fundamental sola (141.4 A de pico, a trazos) y dos rectas horizontales en ±106.77 A, el valor eficaz.](img/cap11/grafica-armonicos.png)

El máximo de $|i(t)|$, refinado a partir del máximo de la grilla con la raíz de la derivada (por bisección), es 190.74 A, en $t = 0.174$ ms; el factor de cresta es $190.74/106.77 = 1.79$, contra $\sqrt{2} = 1.41$ de una senoide.
Un instrumento que midiera el pico y lo dividiera por $\sqrt{2}$ indicaría 134.9 A, un 26 % en exceso: con ondas no senoidales hace falta un instrumento de **verdadero valor eficaz** (*true rms*), que aplique (11.27).

*Verificación.*
Muestreando $i(t)$ y $v(t) = 230\sqrt{2}\cos\omega t$ con dos millones de puntos en un período (NumPy), $\sqrt{\overline{i^2}} = 106.771$ A y $\overline{v\,i} = 21\,612.9$ W, los mismos valores de las fórmulas.

*Interpretación.*
En un sistema trifásico de cuatro hilos con cargas iguales, las fundamentales de las tres fases se cancelan en el neutro, pero las terceras armónicas están en fase entre sí y se suman: aquí el neutro llevaría $3 \cdot 30 = 90$ A aunque la carga esté equilibrada (capítulo 12).
Para la red, una carga con armónicos ocupa capacidad de transporte (24.56 kVA) por encima de lo que consume (21.61 kW) igual que una carga inductiva, y las normas de calidad de energía limitan la THD que un usuario puede inyectar (como referencia, la IEEE 519 y la serie IEC 61000 son las más citadas).

*Libro: sección 11.4, ecuaciones (11.22)–(11.31), figuras 11.13–11.17, ejemplos 11.7 y 11.8, pp. 467–470.*

## 11.5 Potencia aparente y factor de potencia

### Dos factores en la potencia promedio

Con la tensión y la corriente de (11.2), o sus fasores, la potencia promedio de las secciones anteriores se puede escribir de tres maneras:

$$
v(t) = V_m\cos(\omega t + \theta_v),
\qquad
i(t) = I_m\cos(\omega t + \theta_i)
\tag{11.32}
$$

$$
P = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i)
\tag{11.33}
$$

$$
P = V_{\text{rms}}I_{\text{rms}}\cos(\theta_v - \theta_i) = S\cos(\theta_v - \theta_i)
\tag{11.34}
$$

La última separa dos factores de naturaleza distinta.
El primero es la **potencia aparente**,

$$
S = V_{\text{rms}}I_{\text{rms}}
\tag{11.35}
$$

el producto de los valores eficaces, que sería la potencia si la carga fuera un resistor (de ahí el nombre: es lo que «aparenta» consumir una carga a la que se le miden la tensión y la corriente).
Para no confundirla con la promedio, se mide en **volt-amperes** (VA), no en watts.
El segundo es el **factor de potencia** (fp, en inglés *pf*), adimensional:

$$
\text{fp} = \frac{P}{S} = \cos(\theta_v - \theta_i)
\tag{11.36}
$$

Es la fracción de la potencia aparente que se convierte en potencia promedio; $\theta_v - \theta_i$ es el **ángulo del factor de potencia**.

### El ángulo del factor de potencia es el de la impedancia

Si $\mathbf{V}$ e $\mathbf{I}$ son la tensión y la corriente de una misma carga (con la convención pasiva), su cociente es la impedancia de la carga, con fasores de pico o eficaces:

$$
\mathbf{Z} = \frac{\mathbf{V}}{\mathbf{I}} = \frac{V_m}{I_m}\angle(\theta_v - \theta_i)
\tag{11.37}
$$

$$
\mathbf{V}_{\text{rms}} = \frac{\mathbf{V}}{\sqrt{2}} = V_{\text{rms}}\angle\theta_v,
\qquad
\mathbf{I}_{\text{rms}} = \frac{\mathbf{I}}{\sqrt{2}} = I_{\text{rms}}\angle\theta_i
\tag{11.38}
$$

$$
\mathbf{Z} = \frac{\mathbf{V}_{\text{rms}}}{\mathbf{I}_{\text{rms}}} = \frac{V_{\text{rms}}}{I_{\text{rms}}}\angle(\theta_v - \theta_i)
\tag{11.39}
$$

Así que el factor de potencia de una carga es el coseno del ángulo de su impedancia, y se puede calcular sin conocer la tensión ni la corriente.

### Adelantado y atrasado

El factor de potencia va de 0 a 1:

- con una carga resistiva, $\theta_v = \theta_i$, $\text{fp} = 1$ y $S = P$;
- con una carga puramente reactiva, $\theta_v - \theta_i = \pm 90^\circ$, $\text{fp} = 0$ y $P = 0$, aunque $S$ no sea cero;
- en los casos intermedios, como el coseno no distingue el signo del ángulo, se agrega una palabra: el fp es **atrasado** si la corriente se atrasa respecto de la tensión ($\theta_v - \theta_i > 0$, carga **inductiva**) y **adelantado** si la corriente se adelanta ($\theta_v - \theta_i < 0$, carga **capacitiva**).

!!! warning "Adelantado o atrasado: la corriente respecto de la tensión"
    La palabra describe siempre a la **corriente** respecto de la **tensión** de la misma carga.
    Un fp de 0.8 sin calificar está incompleto: 0.8 atrasado y 0.8 adelantado son cargas opuestas, y en la sección 11.8 requieren correcciones opuestas (un capacitor o un inductor).
    Una regla mnemotécnica: los motores, que son la mayor parte de la carga de una red, tienen fp atrasado («ELI»: en la L, la tensión E va antes que la corriente I); los capacitores, adelantado («ICE»: en la C, la corriente va antes).

!!! tip "Por qué los equipos se especifican en kVA"
    Un transformador, un generador o un cable se calientan por la corriente ($I_{\text{rms}}^2R$, sin importar su fase), y su aislación se dimensiona por la tensión.
    Lo que limitan entonces es el producto $V_{\text{rms}}I_{\text{rms}}$, la potencia aparente, y no la potencia promedio: un transformador de 1 MVA puede alimentar 1 MW con fp unitario, pero sólo 0.7 MW con fp 0.7 sin superar su corriente nominal (problema 11.94).
    Del mismo modo, los límites térmicos de las líneas en un problema de optimización de la red se escriben sobre $|\mathbf{S}|$ (o sobre $|\mathbf{I}|$), no sobre $P$.

### Ejemplos del libro, resueltos en una línea

- Ejemplo 11.9 (p. 472): con $v = 120\cos(100\pi t - 20^\circ)$ V e $i = 4\cos(100\pi t + 10^\circ)$ A, $S = (120/\sqrt{2})(4/\sqrt{2}) = 240$ VA y fp $= \cos(-30^\circ) = 0.866$ adelantado; la impedancia es $30\angle{-30^\circ} = 25.98 - j15\,\Omega$, que en serie es un resistor de 25.98 Ω y un capacitor de $1/(15 \cdot 100\pi) = 212.2\,\mu$F.

![Esquema propio del ejemplo 11.9, que el libro no dibuja: la fuente v = 120 cos(100πt − 20°) V, con el + arriba, alimenta la carga en serie que resulta del ejemplo, un resistor R = 25.98 Ω y un capacitor C = 212.2 µF que bajan por la derecha; la corriente i = 4 cos(100πt + 10°) A sale por el + de la fuente.](img/cap11/esquema-ejemplo-11-9.png)

??? example "Código del ejemplo 11.9"

    === "Python"

        ```python title="ejemplo_11_9.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_9.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_9.m"
        ```

- Ejemplo 11.10 (p. 472): la fuente de 30 V eficaces ve $\mathbf{Z} = 6 + 4 \parallel (-j2) = 6.8 - j1.6 = 6.986\angle{-13.24^\circ}\,\Omega$, fp $= 0.9734$ adelantado; $I_{\text{rms}} = 30/6.986 = 4.294$ A y $P = I_{\text{rms}}^2 \cdot 6.8 = 125.4$ W (el libro redondea $|\mathbf{Z}|$ a 7 Ω y obtiene 4.286 A y 125 W).

![Figura 11.18: fuente de 30∠0° V rms a la izquierda, con el + arriba; un resistor de 6 Ω en la línea superior lleva a un nodo del que bajan, en paralelo, un capacitor de −j2 Ω y un resistor de 4 Ω.](img/cap11/fig-11-18.png)

??? example "Código del ejemplo 11.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_10.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_10.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_10.m"
        ```

*Libro: sección 11.5, ecuaciones (11.32)–(11.39), figuras 11.18 y 11.19, ejemplos 11.9 y 11.10, pp. 470–473.*

## 11.6 Potencia compleja

### Definición

La potencia aparente y el factor de potencia describen una carga, pero no indican si es inductiva o capacitiva sin la palabra adicional.
La **potencia compleja** reúne todo en un número: se multiplica el fasor de tensión por el conjugado del de corriente.
Con fasores de pico, y la convención pasiva (figura 11.20 del libro),

$$
\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^*
\tag{11.40}
$$

y con fasores eficaces,

$$
\mathbf{S} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*
\tag{11.41}
$$

donde

$$
\mathbf{V}_{\text{rms}} = \frac{\mathbf{V}}{\sqrt{2}} = V_{\text{rms}}\angle\theta_v
\tag{11.42}
$$

$$
\mathbf{I}_{\text{rms}} = \frac{\mathbf{I}}{\sqrt{2}} = I_{\text{rms}}\angle\theta_i
\tag{11.43}
$$

En forma polar y rectangular,

$$
\mathbf{S} = V_{\text{rms}}I_{\text{rms}}\angle(\theta_v - \theta_i) = V_{\text{rms}}I_{\text{rms}}\cos(\theta_v - \theta_i) + jV_{\text{rms}}I_{\text{rms}}\operatorname{sen}(\theta_v - \theta_i)
\tag{11.44}
$$

El módulo de $\mathbf{S}$ es la potencia aparente, y su ángulo, el del factor de potencia.
Cuando no hay confusión posible, el subíndice «rms» se omite; en estos apuntes se lo conserva en las fórmulas generales.

### Con la impedancia

Si la carga es una impedancia,

$$
\mathbf{Z} = \frac{\mathbf{V}}{\mathbf{I}} = \frac{\mathbf{V}_{\text{rms}}}{\mathbf{I}_{\text{rms}}} = \frac{V_{\text{rms}}}{I_{\text{rms}}}\angle(\theta_v - \theta_i)
\tag{11.45}
$$

y reemplazando $\mathbf{V}_{\text{rms}} = \mathbf{Z}\mathbf{I}_{\text{rms}}$ (o $\mathbf{I}_{\text{rms}} = \mathbf{V}_{\text{rms}}/\mathbf{Z}$) en (11.41),

$$
\mathbf{S} = I_{\text{rms}}^2\mathbf{Z} = \frac{V_{\text{rms}}^2}{\mathbf{Z}^*} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*
\tag{11.46}
$$

Con $\mathbf{Z} = R + jX$,

$$
\mathbf{S} = I_{\text{rms}}^2(R + jX) = P + jQ
\tag{11.47}
$$

$$
P = \operatorname{Re}(\mathbf{S}) = I_{\text{rms}}^2R
\tag{11.48}
$$

$$
Q = \operatorname{Im}(\mathbf{S}) = I_{\text{rms}}^2X
\tag{11.49}
$$

$$
P = V_{\text{rms}}I_{\text{rms}}\cos(\theta_v - \theta_i),
\qquad
Q = V_{\text{rms}}I_{\text{rms}}\operatorname{sen}(\theta_v - \theta_i)
\tag{11.50}
$$

La parte real se asocia a la resistencia de la carga y la imaginaria a su reactancia.
La forma $V_{\text{rms}}^2/\mathbf{Z}^*$ conviene cuando se conoce la tensión (cargas en paralelo, un banco de capacitores en una barra); la forma $I_{\text{rms}}^2\mathbf{Z}$, cuando se conoce la corriente (elementos en serie, una línea).

### Potencia real y potencia reactiva

$P$ es la **potencia real** (promedio, activa), en watts: la que se transforma en calor, luz o trabajo mecánico.
$Q$ es la **potencia reactiva** (o en cuadratura), en **volt-amperes reactivos** (VAR, que la norma internacional escribe var): cuantifica la energía que la fuente y los inductores y capacitores de la carga intercambian, almacenada y devuelta dos veces por ciclo sin consumirse.
El libro lo resume así: la potencia reactiva «Representa un intercambio sin pérdidas entre la carga y la fuente» (p. 474).
Sin pérdidas en la carga reactiva misma, conviene aclarar: la corriente que ese intercambio requiere sí produce pérdidas en los conductores que la llevan, y de ahí el interés de la sección 11.8.

El signo de $Q$ clasifica la carga:

- $Q = 0$: carga resistiva, fp unitario;
- $Q > 0$: carga inductiva, fp atrasado;
- $Q < 0$: carga capacitiva, fp adelantado.

En el lenguaje de los sistemas de potencia se dice que un inductor (un motor, un reactor) **consume** o **absorbe** potencia reactiva, y que un capacitor la **genera** o la **entrega**: un capacitor absorbe $Q < 0$, lo que equivale a entregar $|Q|$.
La convención de signo depende de que la corriente se conjugue en (11.41); con $\mathbf{V}^*\mathbf{I}$ los inductores tendrían $Q < 0$, y hay textos que usan esa otra convención.

### El triángulo de potencia

Todas las magnitudes juntas:

$$
\begin{aligned}
\text{Potencia compleja} &= \mathbf{S} = P + jQ = \tfrac{1}{2}\mathbf{V}\mathbf{I}^* = V_{\text{rms}}I_{\text{rms}}\angle(\theta_v - \theta_i) \\
\text{Potencia aparente} &= S = |\mathbf{S}| = V_{\text{rms}}I_{\text{rms}} = \sqrt{P^2 + Q^2} \\
\text{Potencia real} &= P = \operatorname{Re}(\mathbf{S}) = S\cos(\theta_v - \theta_i) \\
\text{Potencia reactiva} &= Q = \operatorname{Im}(\mathbf{S}) = S\operatorname{sen}(\theta_v - \theta_i) \\
\text{Factor de potencia} &= \frac{P}{S} = \cos(\theta_v - \theta_i)
\end{aligned}
\tag{11.51}
$$

Dibujado en el plano complejo, $\mathbf{S}$ es la hipotenusa de un triángulo rectángulo de catetos $P$ (horizontal) y $Q$ (vertical), con el ángulo del factor de potencia entre $P$ y $\mathbf{S}$: es el **triángulo de potencia** (figura 11.21a del libro).
Por eso bastan dos datos de una carga (por ejemplo, $P$ y el fp) para completar los demás.
Es el triángulo de impedancia ($R$, $X$, $|\mathbf{Z}|$, figura 11.21b) multiplicado por $I_{\text{rms}}^2$, por eso los ángulos coinciden.
Con $Q > 0$ el triángulo queda en el primer cuadrante (fp atrasado) y con $Q < 0$, en el cuarto (fp adelantado), como en la figura 11.22; en el segundo y tercer cuadrante ($P < 0$) sólo puede estar un elemento que entrega potencia promedio, como una fuente o un circuito activo.
Las gráficas del ejemplo de la sección 11.8 dibujan dos triángulos de potencia.

### Ejemplos del libro, resueltos en una línea

- Ejemplo 11.11 (p. 475): con $v = 60\cos(\omega t - 10^\circ)$ V e $i = 1.5\cos(\omega t + 50^\circ)$ A, $\mathbf{S} = (60/\sqrt{2})\angle{-10^\circ} \cdot (1.5/\sqrt{2})\angle{-50^\circ} = 45\angle{-60^\circ} = 22.5 - j38.97$ VA: $S = 45$ VA, $P = 22.5$ W, $Q = -38.97$ VAR, fp $= 0.5$ adelantado (porque $Q < 0$) y $\mathbf{Z} = 60\angle{-10^\circ}/1.5\angle 50^\circ = 40\angle{-60^\circ}\,\Omega$, capacitiva.

    ??? example "Código del ejemplo 11.11"

        === "Python"

            ```python title="ejemplo_11_11.py"
            --8<-- "docs/apuntes/src/cap11/ejemplo_11_11.py"
            ```

        === "Octave"

            ```matlab title="ejemplo_11_11.m"
            --8<-- "docs/apuntes/src/cap11/ejemplo_11_11.m"
            ```

- Ejemplo 11.12 (p. 476): una carga de 12 kVA con fp 0.856 atrasado a 120 V eficaces tiene $\theta = \cos^{-1}0.856 = 31.13^\circ$, $P = 12 \cdot 0.856 = 10.27$ kW, $Q = 12\operatorname{sen}31.13^\circ = 6.204$ kVAR; de (11.41), $\mathbf{I}_{\text{rms}} = (\mathbf{S}/\mathbf{V}_{\text{rms}})^* = 100\angle{-31.13^\circ}$ A, cuyo pico es $100\sqrt{2} = 141.4$ A, y $\mathbf{Z} = 120/100\angle{-31.13^\circ} = 1.2\angle 31.13^\circ\,\Omega$, inductiva.

??? example "Código del ejemplo 11.12"

    === "Python"

        ```python title="ejemplo_11_12.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_12.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_12.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 11.12, p. 477, dice «$O = S\operatorname{sen}\theta = 12\,000 \times 0.517 = 6.204$ kVA»; debe decir $Q = S\operatorname{sen}\theta = 6.204$ kVAR, porque es la potencia reactiva, que se mide en VAR; la línea siguiente del libro ya escribe $\mathbf{S} = 10.272 + j6.204$ kVA, con la letra correcta.

### Ejemplo: el flujo de potencia por una línea entre dos barras

Ejemplo original, con datos supuestos: es la línea de 132 kV y 80 km de los ejemplos del capítulo 9, con sus mismos datos supuestos.
Las barras A y B de una red trifásica de 50 Hz están unidas por una línea de impedancia serie $\mathbf{Z} = 9.6 + j32\,\Omega$ por fase (modelo de línea corta).
La barra A está a 132 kV entre fases y se toma como referencia de ángulos; la B está a 128.84 kV entre fases, atrasada 12°.
En valores eficaces por fase,

$$
\mathbf{V}_A = \frac{132}{\sqrt{3}}\angle 0^\circ = 76.210\angle 0^\circ\,\text{kV},
\qquad
\mathbf{V}_B = \frac{105.2}{\sqrt{2}}\angle{-12^\circ} = 74.388\angle{-12^\circ}\,\text{kV}
$$

(en el capítulo 9 eran $107.78\angle 0^\circ$ y $105.2\angle{-12^\circ}$ kV de pico; $74.388\sqrt{3} = 128.84$ kV).
Conviene usar $V_B$ con cuatro o cinco cifras: la potencia reactiva de este ejemplo es la diferencia de dos números grandes, y redondear la tensión de B a 128.8 kV cambia $Q_A$ de $-7.81$ a $-7.64$ Mvar.

![Esquema propio del ejemplo, por fase y en valores eficaces: a la izquierda la fuente VA = 76.210∠0° kV de la barra A y a la derecha la fuente VB = 74.388∠−12° kV de la barra B, las dos con el + arriba y unidas abajo por el neutro; entre las barras, la línea de 132 kV y 80 km, un resistor R = 9.6 Ω en serie con un inductor jX = j32 Ω, recorrida por la corriente I de A hacia B; SA sale de A y SB llega a B (datos supuestos).](img/cap11/esquema-dos-barras.png)

- a) Calcular la corriente eficaz de la línea.
- b) Calcular la potencia compleja trifásica que sale de A hacia la línea, la que llega a B y las pérdidas de la línea.
- c) Deducir la fórmula de la potencia transportada por una línea sin resistencia y compararla con el resultado exacto.

*a) Corriente.*

$$
\mathbf{I} = \frac{\mathbf{V}_A - \mathbf{V}_B}{\mathbf{Z}} = \frac{15.85\angle 77.43^\circ\,\text{kV}}{33.41\angle 73.30^\circ\,\Omega} = 474.3\angle 4.13^\circ\,\text{A}
$$

Es la corriente de 670.8 A de pico del capítulo 9, dividida por $\sqrt{2}$.

*b) Potencias.*
Con (11.41) en cada extremo, por fase, y multiplicando por tres:

$$
\mathbf{S}_A = 3\,\mathbf{V}_A\mathbf{I}^* = 3\,(76.210\angle 0^\circ)(474.3\angle{-4.13^\circ}) = 108.16 - j7.81\,\text{MVA}
$$

$$
\mathbf{S}_B = 3\,\mathbf{V}_B\mathbf{I}^* = 3\,(74.388\angle{-12^\circ})(474.3\angle{-4.13^\circ}) = 101.68 - j29.41\,\text{MVA}
$$

$\mathbf{S}_A$ es lo que A inyecta en la línea; $\mathbf{S}_B$, lo que la línea entrega a B.
Las pérdidas, con (11.46) aplicada a la impedancia serie:

$$
\mathbf{S}_{\text{pérd}} = 3\,I_{\text{rms}}^2\mathbf{Z} = 3\,(474.3)^2(9.6 + j32) = 6.48 + j21.60\,\text{MVA}
$$

y, en efecto, $\mathbf{S}_A - \mathbf{S}_B = 6.48 + j21.60$ MVA.
La línea pierde 6.48 MW (el 6.0 % de lo que A le inyecta) y «consume» 21.60 Mvar en su reactancia serie.
Los signos de $Q$ indican el origen de esos Mvar.
$Q_B = -29.41$ Mvar es lo que la línea entrega a B, así que en realidad es B la que **entrega** 29.41 Mvar a la línea; $Q_A = -7.81$ Mvar indica que A, en vez de enviar potencia reactiva, recibe 7.81 Mvar.
La potencia activa va de A a B, y la reactiva, de B hacia A: entran 29.41 Mvar por B, la reactancia absorbe 21.60 y salen 7.81 por A.

*Verificación.*
Un análisis `.ac` a 50 Hz en ngspice, con dos fuentes de tensión eficaz (76 210.2 V a 0° y 74 387.6 V a −12°), un resistor de 9.6 Ω y un inductor de 101.859 mH, da por fase $\mathbf{V}_A\mathbf{I}^* = 36.052 - j2.604$ MVA y $\mathbf{V}_B\mathbf{I}^* = 33.893 - j9.802$ MVA, un tercio de los valores anteriores.
Con fasores de pico, $\tfrac{1}{2}(107.78\angle 0^\circ)(670.8\angle{-4.13^\circ})$ da el mismo 36.05 MW por fase: la fórmula (11.40) y la (11.41) no difieren.

*c) La línea sin resistencia.*
Con $R = 0$, $\mathbf{Z} = jX$, y tensiones entre fases $\mathbf{V}_A = V_A\angle\delta$ y $\mathbf{V}_B = V_B\angle 0^\circ$ (con tensiones entre fases, $3(V/\sqrt{3})^2 = V^2$ y no hace falta el factor 3):

$$
\mathbf{S}_A = \mathbf{V}_A\,\frac{\mathbf{V}_A^* - \mathbf{V}_B^*}{-jX} = \frac{V_AV_B\operatorname{sen}\delta}{X} + j\,\frac{V_A^2 - V_AV_B\cos\delta}{X}
$$

La parte real es la fórmula anunciada en el capítulo 9: la potencia activa transportada depende del **seno de la diferencia de ángulos** y va de la barra adelantada a la atrasada.
Para esta línea, $132 \cdot 128.84 \cdot \operatorname{sen}12^\circ/32 = 110.5$ MW, a un 2 % de los 108.16 MW exactos; con ángulos pequeños, $\operatorname{sen}\delta \approx \delta$ y $P \approx V_AV_B\delta/X$, que es la base del «flujo de potencia de cd» de las formulaciones de optimización de topología.
El máximo, con $\delta = 90^\circ$, es $V_AV_B/X = 531.5$ MW: es el límite de transferencia de la línea, la versión de red de la sección 11.3, y la operación normal se mantiene lejos de él.

La parte imaginaria indica que, sin resistencia y con $\delta$ pequeño, la potencia reactiva va de la barra de **mayor tensión** a la de menor: con los datos del ejemplo, A enviaría 24.6 Mvar.
El cálculo exacto da otro resultado ($-7.81$ Mvar), porque con $X/R = 3.3$ la resistencia gira el ángulo de la corriente lo suficiente para cambiar el reparto de los Mvar, aunque modifique $P$ sólo un 2 %.

![Gráfica propia en dos paneles. A la izquierda, la potencia activa que sale de A en función del ángulo delta entre 0 y 90 grados: la curva sin resistencia, V_A V_B sen delta sobre X, llega a 531.5 MW en 90 grados, y la exacta con R, a trazos, casi coincide hasta unos 30 grados y después queda por encima, porque incluye las pérdidas; en delta = 12 grados la exacta vale 108.16 MW. A la derecha, con delta = 12 grados y X = 32 Ω, P_A y Q_A en función de la resistencia de la línea entre 0 y 9.6 Ω: P_A pasa de 110.5 a 108.16 MW casi sin cambiar, y Q_A baja casi en línea recta de 24.6 a menos 7.81 Mvar, cruzando cero en X/R = 4.49.](img/cap11/grafica-flujo-dos-barras.png)

La gráfica muestra los dos efectos: a la izquierda, que la fórmula sin resistencia sigue a la exacta en el rango de ángulos pequeños de la operación normal; a la derecha, que al agregar resistencia con $\delta$ fijo la potencia activa casi no cambia, mientras que $Q_A$ cae, se anula con $X/R = 4.49$ y termina en $-7.81$ Mvar.
Las reglas «$P$ sigue a los ángulos, $Q$ sigue a los módulos» son tanto más exactas cuanto mayor es $X/R$, como en las líneas de 220 kV o más; en las de distribución hay que hacer el cálculo completo.

*Libro: sección 11.6, ecuaciones (11.40)–(11.51), figuras 11.20–11.22, ejemplos 11.11 y 11.12, pp. 473–477.*

## 11.7 Conservación de la potencia de ca

### Cargas en paralelo y en serie

En cd (sección 1.5) la potencia entregada por las fuentes es igual a la absorbida por el resto del circuito; en ca ocurre lo mismo, y no sólo con la potencia promedio (ya se vio en los ejemplos 11.3 y 11.4).
Con dos cargas en paralelo alimentadas por una fuente $\mathbf{V}$ (figura 11.23a del libro), la LCK da

$$
\mathbf{I} = \mathbf{I}_1 + \mathbf{I}_2
\tag{11.52}
$$

y como el conjugado de una suma es la suma de los conjugados,

$$
\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^* = \tfrac{1}{2}\mathbf{V}(\mathbf{I}_1^* + \mathbf{I}_2^*) = \tfrac{1}{2}\mathbf{V}\mathbf{I}_1^* + \tfrac{1}{2}\mathbf{V}\mathbf{I}_2^* = \mathbf{S}_1 + \mathbf{S}_2
\tag{11.53}
$$

Con las dos cargas en serie (figura 11.23b) se aplica la LTK:

$$
\mathbf{V} = \mathbf{V}_1 + \mathbf{V}_2
\tag{11.54}
$$

$$
\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^* = \tfrac{1}{2}(\mathbf{V}_1 + \mathbf{V}_2)\mathbf{I}^* = \tfrac{1}{2}\mathbf{V}_1\mathbf{I}^* + \tfrac{1}{2}\mathbf{V}_2\mathbf{I}^* = \mathbf{S}_1 + \mathbf{S}_2
\tag{11.55}
$$

Repitiendo el argumento, una fuente que alimenta $N$ cargas, conectadas de cualquier manera, entrega

$$
\mathbf{S} = \mathbf{S}_1 + \mathbf{S}_2 + \cdots + \mathbf{S}_N
\tag{11.56}
$$

### El principio

La potencia compleja que entregan las fuentes es la suma de las potencias complejas que absorben los demás elementos; separando partes real e imaginaria, lo mismo vale para la potencia **real** y para la **reactiva**.
Dicho de otro modo, con la convención pasiva en todos los elementos, la suma de las potencias complejas de **todos** los elementos de una red, fuentes incluidas, es cero.
La demostración general (el teorema de Tellegen, que el libro no trata) usa sólo las leyes de Kirchhoff, por lo que vale para cualquier red, lineal o no; la instantánea también se conserva, por la misma razón.

La que **no** se conserva es la potencia aparente: $|\mathbf{S}_1 + \mathbf{S}_2| \le |\mathbf{S}_1| + |\mathbf{S}_2|$, con igualdad sólo si las dos cargas tienen el mismo factor de potencia.
Una carga inductiva y una capacitiva en paralelo pueden tener potencias aparentes grandes y un total pequeño; es la base de la corrección del factor de potencia de la sección siguiente.

!!! tip "El balance de potencia como verificación"
    Después de resolver un circuito, calcular la $\mathbf{S}$ de cada elemento y comprobar que suman cero es la verificación más completa: un error de signo en una corriente o un fasor mal conjugado casi nunca pasa esa prueba.
    En una red de potencia es más que una verificación: el **flujo de potencia** consiste en encontrar las tensiones de barra para las que, en cada barra, la potencia compleja inyectada por generadores y cargas es igual a la que sale por las líneas.

### Ejemplos del libro, resueltos en una línea

- Ejemplo 11.13 (p. 478): una fuente de 220 V eficaces alimenta, por una línea de $4 + j2\,\Omega$, una carga de $15 - j10\,\Omega$; la impedancia total es $19 - j8 = 20.62\angle{-22.83^\circ}\,\Omega$ y $\mathbf{I} = 10.67\angle 22.83^\circ$ A; con (11.46), la línea absorbe $|\mathbf{I}|^2(4 + j2) = 455.5 + j227.8$ VA, la carga $|\mathbf{I}|^2(15 - j10) = 1708 - j1139$ VA, y la suma es lo que entrega la fuente, $220\,\mathbf{I}^* = 2164 - j911$ VA.

![Figura 11.24: fuente de 220∠0° V rms a la izquierda, con el + arriba (la fuente); la corriente I recorre la línea, un resistor de 4 Ω y un inductor de j2 Ω en la ida, y llega a la carga, un resistor de 15 Ω en serie con un capacitor de −j10 Ω, a la derecha; flechas al pie marcan los tramos fuente, línea y carga.](img/cap11/fig-11-24.png)

??? example "Código del ejemplo 11.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_13.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_13.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_13.m"
        ```

- Ejemplo 11.14 (p. 480): con $120\angle 10^\circ$ V eficaces sobre $\mathbf{Z}_1 = 60\angle{-30^\circ}\,\Omega$ y $\mathbf{Z}_2 = 40\angle 45^\circ\,\Omega$ en paralelo, (11.46) da $\mathbf{S}_1 = 120^2/\mathbf{Z}_1^* = 207.8 - j120$ VA y $\mathbf{S}_2 = 254.6 + j254.6$ VA; el total es $462.4 + j134.6$ VA: $|\mathbf{S}| = 481.6$ VA (no $240 + 360 = 600$), $P = 462.4$ W, $Q = 134.6$ VAR y fp $= 0.960$ atrasado.

![Figura 11.26: fuente de 120∠10° V rms a la izquierda, con el + arriba; la corriente It sale por la línea superior y se reparte en I1, que baja por la impedancia Z1, e I2, que baja por Z2, conectadas en paralelo.](img/cap11/fig-11-26.png)

??? example "Código del ejemplo 11.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_14.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_14.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_14.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 11.14, p. 480, dice $\mathbf{I}_t = (1.532 + j1.286) + (2.457 - j1.721) = 4 - j0.435 = 4.024\angle{-6.21^\circ}$ A y $\mathbf{S}_s = 482.88\angle 16.21^\circ = 463 + j135$ VA; debe decir $3.989 - j0.435 = 4.013\angle{-6.22^\circ}$ A y $\mathbf{S}_s = 481.6\angle 16.22^\circ = 462.4 + j134.6$ VA, porque $1.532 + 2.457 = 3.989$; con la suma correcta, la comprobación coincide con el total calculado antes.

### Ejemplo: el balance de potencia de un alimentador con varias cargas

Ejemplo original, con datos supuestos: las impedancias de los tramos, de las cargas y del banco se eligieron para el ejemplo, del orden de las de un alimentador rural de media tensión.
Un alimentador radial de 13.2 kV y 50 Hz sale de la barra S de una subestación, cuya tensión se mantiene en $13.2/\sqrt{3} = 7.621$ kV eficaces de fase, y recorre dos tramos.
En el equivalente por fase:

| Elemento | Entre | Impedancia por fase |
|:--|:--|:--|
| Tramo 1 | S y B | $1.2 + j2.4\,\Omega$ |
| Tramo 2 | B y C | $0.9 + j1.8\,\Omega$ |
| Carga B | B y neutro | $60 + j30\,\Omega$ |
| Carga C | C y neutro | $80 + j40\,\Omega$ |
| Banco de capacitores | C y neutro | $-j250\,\Omega$ (12.73 µF) |

![Esquema propio del alimentador, por fase: la fuente VS = 7.621∠0° kV de la barra S, con el + arriba, entrega I1 al tramo 1 (1.2 Ω y j2.4 Ω en serie) hasta la barra B, de la que baja la carga B (60 Ω y j30 Ω en serie); el tramo 2 (0.9 Ω y j1.8 Ω) sigue hasta la barra C, de la que bajan la carga C (80 Ω y j40 Ω) y el banco de −j250 Ω; todas las ramas cierran por el neutro, abajo.](img/cap11/esquema-alimentador.png)

- a) Calcular las tensiones de las barras B y C.
- b) Calcular la potencia compleja trifásica de cada elemento y comprobar el balance.
- c) Comparar la suma de las potencias aparentes con la potencia aparente de la fuente.

*a) Tensiones.*
Con $\mathbf{Y} = 1/\mathbf{Z}$ para cada elemento, la LCK en B y en C (análisis nodal, capítulo 10) da

$$
\begin{bmatrix}
\mathbf{Y}_1 + \mathbf{Y}_2 + \mathbf{Y}_B & -\mathbf{Y}_2 \\
-\mathbf{Y}_2 & \mathbf{Y}_2 + \mathbf{Y}_C + \mathbf{Y}_K
\end{bmatrix}
\begin{bmatrix}
\mathbf{V}_B \\
\mathbf{V}_C
\end{bmatrix}
=
\begin{bmatrix}
\mathbf{Y}_1\mathbf{V}_S \\
0
\end{bmatrix}
$$

La matriz es la $\mathbf{Y}_{\text{bus}}$ de las barras B y C (la barra S, de tensión conocida, pasa al segundo miembro).
Resolviendo (NumPy),

$$
\mathbf{V}_B = 7274\angle{-2.53^\circ}\,\text{V},
\qquad
\mathbf{V}_C = 7196\angle{-3.50^\circ}\,\text{V}
$$

el 95.5 % y el 94.4 % de la tensión de la subestación.
Las corrientes de los tramos son $\mathbf{I}_1 = (\mathbf{V}_S - \mathbf{V}_B)/\mathbf{Z}_1 = 178.2\angle{-21.16^\circ}$ A y $\mathbf{I}_2 = (\mathbf{V}_B - \mathbf{V}_C)/\mathbf{Z}_2 = 72.32\angle{-9.21^\circ}$ A.

*b) Potencias.*
Para los tramos, que llevan una corriente conocida, $3I^2\mathbf{Z}$; para las cargas y el banco, conectados a una tensión conocida, $3V^2/\mathbf{Z}^*$; para la fuente, $3\,\mathbf{V}_S\mathbf{I}_1^*$, que es lo que **entrega**:

| Elemento | $P$ (kW) | $Q$ (kvar) | $\lvert\mathbf{S}\rvert$ (kVA) |
|:--|--:|--:|--:|
| Fuente (entrega) | 3798.4 | 1470.4 | 4073.1 |
| Tramo 1 | 114.3 | 228.5 | 255.5 |
| Carga B | 2116.7 | 1058.3 | 2366.5 |
| Tramo 2 | 14.1 | 28.2 | 31.6 |
| Carga C | 1553.3 | 776.7 | 1736.7 |
| Banco en C | 0 | −621.3 | 621.3 |
| Suma de lo absorbido | 3798.4 | 1470.4 | 5011.6 |

Las columnas $P$ y $Q$ cierran: lo que entrega la fuente es exactamente lo que absorben los cinco elementos, con el banco aportando $Q$ negativo (entrega 621.3 kvar).
Las pérdidas del alimentador son $114.3 + 14.1 = 128.4$ kW, el 3.4 % de lo entregado, y la fuente trabaja con fp $= 3798.4/4073.1 = 0.933$ atrasado.

*c) Potencias aparentes.*
La suma de las $|\mathbf{S}|$ de los elementos es 5011.6 kVA, un 23 % más que los 4073.1 kVA de la fuente: las potencias aparentes no se suman, porque el banco (que tiene 621.3 kVA propios) **reduce** la potencia aparente total en lugar de aumentarla.

![Gráfica propia en el plano P–Q, en kW y kvar: las potencias complejas de los elementos puestas una a continuación de otra. Carga B, 2366.5 kVA, y carga C, 1736.7 kVA, en la misma dirección; los dos tramos juntos, 287.1 kVA, con más pendiente; el banco, 621.3 kVA, vertical hacia abajo; la cadena termina en la punta de la flecha de la fuente, de 4073.1 kVA. Un rótulo compara la suma de los módulos, 5011.6 kVA, con el módulo de la fuente, 4073.1 kVA.](img/cap11/grafica-balance-alimentador.png)

La gráfica suma las potencias complejas como se suman los fasores: la cadena de flechas termina exactamente en la punta de la potencia de la fuente, que es la conservación, pero la suma de sus largos es mayor que el largo de la flecha de la fuente, porque el banco apunta hacia abajo.

*Verificación.*
Un análisis `.ac` a 50 Hz en ngspice (fuente de 7621.02 V, inductancias de 7.639 mH, 5.730 mH, 95.49 mH y 127.32 mH, capacitor de 12.732 µF) da $\mathbf{V}_B = 7267.3 - j321.5$ V, $\mathbf{V}_C = 7182.2 - j439.6$ V y una potencia de fuente por fase de $1266.1 + j490.1$ kVA, un tercio de la tabla.

*Interpretación.*
Un programa de flujo de potencia hace el cálculo inverso: en la red real no se conocen las impedancias de las cargas sino sus potencias ($P$ y $Q$ de cada barra), y se buscan las tensiones de barra que cierran el balance de cada fila de la tabla.
Como la potencia de una carga depende del cuadrado de la tensión, el problema deja de ser lineal y se resuelve por iteraciones (Newton-Raphson, en el curso), pero la ecuación que se itera es (11.56) aplicada a cada barra.

*Libro: sección 11.7, ecuaciones (11.52)–(11.56), figuras 11.23–11.26, ejemplos 11.13 y 11.14, pp. 477–480.*

## 11.8 Corrección del factor de potencia

### El problema

Casi todo lo que se conecta a la red tiene comportamiento inductivo (motores de inducción, compresores de heladeras y acondicionadores, balastos), con un factor de potencia atrasado que a veces es bajo.
Lo que la carga necesita no se puede cambiar, pero sí de dónde lo obtiene: el libro llama **corrección del factor de potencia** al «proceso de incrementar el factor de potencia sin alterar la tensión o corriente de la carga original» (p. 481).
La forma usual es conectar un capacitor **en paralelo** con la carga (figura 11.27): la carga sigue recibiendo la misma tensión y tomando la misma corriente y la misma potencia, y el capacitor le provee en el lugar la potencia reactiva que antes llegaba por la línea.

![Figura 11.27: a) una carga inductiva, dibujada como un resistor en serie con un inductor dentro de un recuadro a trazos, conectada a la tensión V y recorrida por la corriente IL; b) la misma carga con un capacitor C en paralelo; la corriente de entrada I se reparte en IL, por la carga, e IC, por el capacitor.](img/cap11/fig-11-27.png)

En el diagrama fasorial (figura 11.28 del libro), $\mathbf{I}_L$ está atrasada un ángulo $\theta_1$ respecto de $\mathbf{V}$; el capacitor suma $\mathbf{I}_C$, adelantada 90°, y la corriente total $\mathbf{I} = \mathbf{I}_L + \mathbf{I}_C$ queda atrasada un ángulo menor, $\theta_2$, y es **menor** que $\mathbf{I}_L$.
Como las pérdidas de los conductores crecen con el cuadrado de la corriente ($I^2R$), un fp cercano a 1 beneficia a la compañía y al usuario.

### El cálculo

En el triángulo de potencia de la carga (figura 11.29 del libro), con potencia aparente $S_1$ y fp $\cos\theta_1$,

$$
P = S_1\cos\theta_1,
\qquad
Q_1 = S_1\operatorname{sen}\theta_1 = P\tan\theta_1
\tag{11.57}
$$

Para llevar el fp a $\cos\theta_2$ sin cambiar $P$ (el capacitor no absorbe potencia promedio), la potencia reactiva total debe bajar a

$$
Q_2 = P\tan\theta_2
\tag{11.58}
$$

y la diferencia la aporta el capacitor:

$$
Q_C = Q_1 - Q_2 = P(\tan\theta_1 - \tan\theta_2)
\tag{11.59}
$$

Por (11.46), un capacitor sometido a la tensión eficaz $V_{\text{rms}}$ tiene $|Q_C| = V_{\text{rms}}^2/X_C = \omega CV_{\text{rms}}^2$, y la capacitancia necesaria es

$$
C = \frac{Q_C}{\omega V_{\text{rms}}^2} = \frac{P(\tan\theta_1 - \tan\theta_2)}{\omega V_{\text{rms}}^2}
\tag{11.60}
$$

Si la carga fuera capacitiva (fp adelantado), la corrección se haría con un inductor en paralelo, que absorbe

$$
Q_L = \frac{V_{\text{rms}}^2}{X_L} = \frac{V_{\text{rms}}^2}{\omega L}
\quad\Rightarrow\quad
L = \frac{V_{\text{rms}}^2}{\omega Q_L}
\tag{11.61}
$$

con $Q_L = Q_1 - Q_2$, la diferencia entre la potencia reactiva antigua y la nueva (negativa la primera, en este caso).
En las redes de transmisión ocurre: una línea larga con poca carga se comporta como un capacitor, y se compensa con **reactores** en derivación.

!!! warning "La tensión de (11.60) es la del capacitor"
    En una instalación trifásica, $Q_C$ total se reparte en tres capacitores.
    Conectados en estrella, cada uno ve la tensión de fase y aporta $Q_C/3$; conectados en delta, ven la tensión entre fases, tres veces mayor al cuadrado, y cada uno necesita un tercio de la capacitancia.
    Además, el capacitor debe tener una tensión nominal mayor que el **pico** de la tensión que soporta, no que su valor eficaz (el libro sugiere 200 V para la red de 120 V del ejemplo 11.15, cuyo pico es 170 V).

### Ejemplos del libro, resueltos en una línea

- Ejemplo 11.15 (p. 482): una carga de 4 kW con fp 0.8 atrasado a 120 V eficaces y 60 Hz tiene $Q_1 = 4\tan 36.87^\circ = 3$ kVAR; para fp 0.95, $Q_2 = 4\tan 18.19^\circ = 1.315$ kVAR, $Q_C = 1.685$ kVAR y $C = 1685/(2\pi \cdot 60 \cdot 120^2) = 310.4\,\mu$F (el libro da 310.5 µF).

![Esquema propio del ejemplo 11.15, que el libro no dibuja: la fuente de 120 V rms y 60 Hz, con el + arriba, entrega la corriente I; de la línea superior bajan, en paralelo, el capacitor C = 310.4 µF, con la corriente IC, y la carga de 4 kW con fp 0.8 atrasado, dibujada como un resistor R en serie con un inductor jXL, con la corriente IL.](img/cap11/esquema-ejemplo-11-15.png)
  Otra forma de verlo: la admitancia de la carga es $P/V^2 - jQ_1/V^2 = 0.2778 - j0.2083$ S y la final debe ser $0.2778 - j0.0913$ S; la diferencia de susceptancias, $0.1170$ S, es $\omega C$ y da la misma capacitancia.
  La corriente de línea baja de 41.7 A a 35.1 A.

??? example "Código del ejemplo 11.15"

    === "Python"

        ```python title="ejemplo_11_15.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_15.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_15.m"
        ```

### Ejemplo: un banco de capacitores para una planta industrial

Ejemplo original, con datos supuestos: la potencia de la planta, su factor de potencia y la impedancia del alimentador se eligieron para el ejemplo.
Una planta industrial consume 3 MW con fp 0.78 atrasado; está conectada a una barra de 13.2 kV, 50 Hz, por un alimentador de $1.5 + j3.0\,\Omega$ por fase.
Se instalará en la barra de la planta un banco trifásico de capacitores en estrella para llevar el fp a 0.95; se supone que la tensión en la planta se mantiene en 13.2 kV en los dos casos (el regulador de la subestación ajusta la tensión de envío).

![Esquema propio del ejemplo, por fase: la fuente VS de la subestación, con el + arriba, entrega la corriente I al alimentador (1.5 Ω y j3.0 Ω en serie), que llega a la barra P de la planta, a 7.621∠0° kV de fase (13.2 kV entre fases); de la barra bajan el banco, un capacitor de 25.96 µF con su interruptor, y la planta de 3 MW con fp 0.78 atrasado, dibujada como un resistor R en serie con un inductor jX.](img/cap11/esquema-banco-planta.png)

- a) Calcular la potencia reactiva del banco y la capacitancia por fase.
- b) Calcular la corriente del alimentador y sus pérdidas, antes y después.
- c) Calcular la tensión que debe tener la subestación en cada caso.
- d) Evaluar si conviene llevar el fp hasta 1.

*a) El banco.*
$\theta_1 = \cos^{-1}0.78 = 38.74^\circ$ y $\theta_2 = \cos^{-1}0.95 = 18.19^\circ$; con (11.57)–(11.59),

$$
Q_1 = 3\tan 38.74^\circ = 2.407\,\text{Mvar},
\qquad
Q_2 = 3\tan 18.19^\circ = 0.986\,\text{Mvar},
\qquad
Q_C = 1.421\,\text{Mvar}
$$

Cada uno de los tres capacitores aporta $Q_C/3 = 473.6$ kvar con la tensión de fase, 7.621 kV; con (11.60),

$$
C = \frac{473.6 \times 10^3}{100\pi \cdot (7621)^2} = 25.96\,\mu\text{F}
$$

($X_C = 122.6\,\Omega$, con 62.1 A eficaces por capacitor).
La potencia aparente de la planta baja de $3/0.78 = 3.846$ MVA a $3/0.95 = 3.158$ MVA.

*b) Corriente y pérdidas.*
Con la tensión de fase como referencia, $\mathbf{I} = (\mathbf{S}/3\mathbf{V}_{\text{fase}})^*$:

| | Antes (fp 0.78) | Después (fp 0.95) |
|:--|:--|:--|
| Corriente del alimentador | $168.2\angle{-38.74^\circ}$ A | $138.1\angle{-18.19^\circ}$ A |
| Pérdidas, $3I^2R$ | 127.3 kW | 85.8 kW |
| Reactiva en el alimentador, $3I^2X$ | 254.7 kvar | 171.7 kvar |

La corriente baja un 17.9 % (en la proporción $0.78/0.95$) y las pérdidas, un 32.6 % (en la proporción $(0.78/0.95)^2 = 0.674$).

*c) Tensión de envío.*
Por la LTK en el alimentador, $\mathbf{V}_S = \mathbf{V}_{\text{fase}} + \mathbf{Z}\mathbf{I}$:

$$
\text{antes: } \mathbf{V}_S = 8137\angle 1.66^\circ\,\text{V} \;(14.09\text{ kV entre fases}),
\qquad
\text{después: } \mathbf{V}_S = 7954\angle 2.37^\circ\,\text{V} \;(13.78\text{ kV})
$$

La caída de tensión del alimentador baja del 6.8 % al 4.4 %.
La mejora de tensión es tan importante como la de pérdidas: buena parte de la caída la produce la corriente reactiva en la reactancia del alimentador, y el banco la elimina.

![Gráfica propia en dos paneles. A la izquierda, los triángulos de potencia de la planta: P = 3 MW sobre el eje horizontal; antes, Q1 = 2.407 Mvar y S1 = 3.846 MVA a 38.74°; después, Q2 = 0.986 Mvar y S2 = 3.158 MVA a 18.19°; una flecha vertical hacia abajo marca QC = 1.421 Mvar. A la derecha, en función del fp final entre 0.78 y 1, la potencia del banco necesaria (crece de 0 a 2.407 Mvar, cada vez más rápido) y las pérdidas del alimentador (bajan de 127.3 kW a 77.5 kW, cada vez más despacio), con el punto de fp 0.95 marcado: 1.421 Mvar y 85.8 kW.](img/cap11/grafica-correccion-fp.png)

*d) Corrección hasta fp 1.*
Para fp 1 el banco tendría que aportar toda la $Q_1$, 2.407 Mvar, y las pérdidas bajarían a 77.5 kW (corriente de 131.2 A).
Pasar de 0.95 a 1 requiere 0.986 Mvar más de capacitores, un 69 % más de banco, para ahorrar 8.4 kW, contra los 41.5 kW que ahorra el primer tramo: la gráfica muestra que los rendimientos decrecen, porque $\tan\theta$ cae cada vez más rápido cerca de $\theta = 0$.
Además, con la carga reducida (de noche, por ejemplo) un banco fijo grande deja a la planta con fp adelantado y puede elevar la tensión; por eso los bancos grandes se dividen en escalones que se conectan según la carga, y las tarifas suelen bonificar un fp de 0.9 a 0.95 y no exigir 1.

*Verificación.*
En ngspice, a 50 Hz, con la planta representada por la impedancia que consume 1 MW y 802.3 kvar por fase a 7621 V ($35.34\,\Omega$ en serie con 90.24 mH), el alimentador y una fuente de la tensión de envío calculada, la tensión en la planta resulta $7621.02\angle 0^\circ$ V en los dos casos, y la corriente de la fuente, $131.22 - j105.27$ A antes ($168.2\angle{-38.74^\circ}$ A) y $131.22 - j43.13$ A después ($138.1\angle{-18.19^\circ}$ A), con el capacitor de 25.956 µF.
Con 4000 horas anuales equivalentes a plena carga (dato supuesto), los 41.5 kW de pérdidas evitados son unos 166 MWh por año.

*Libro: sección 11.8, ecuaciones (11.57)–(11.61), figuras 11.27–11.29, ejemplo 11.15, pp. 481–483.*

## 11.9 Aplicaciones

El libro cierra con dos aplicaciones de los conceptos del capítulo: la medición de la potencia y la facturación de la electricidad.

### 11.9.1 Medición de la potencia

La potencia promedio se mide con el **wattímetro**.
El del libro es de tipo electromagnético (figura 11.30 del libro), que también se llama electrodinámico: dos bobinas cuyos campos producen un par proporcional al producto de sus corrientes.

- La **bobina de corriente**, de impedancia muy baja (idealmente nula), va **en serie** con la carga y lleva su corriente.
- La **bobina de tensión**, de impedancia muy alta (idealmente infinita, con un resistor en serie), va **en paralelo** con la carga y lleva una corriente proporcional a su tensión.

En el caso ideal, la bobina de corriente no agrega caída de tensión y la de tensión no toma corriente, así que conectar el instrumento no cambia lo que se quiere medir.

![Figura 11.31: la corriente i llega por la izquierda, atraviesa la bobina de corriente, marcada con ± en su terminal de entrada, y sigue hacia la carga ZL, a la derecha, cuya tensión v tiene el + arriba; la bobina de tensión, con su terminal ± unido a la salida de la bobina de corriente, se conecta entre esa línea y el conductor inferior.](img/cap11/fig-11-31.png)

El sistema móvil tiene tanta inercia que no sigue las oscilaciones de $v(t)\,i(t)$ al doble de la frecuencia: se desvía según su **promedio**.
Si la tensión y la corriente de la carga tienen los fasores eficaces

$$
\mathbf{V}_{\text{rms}} = \frac{V_m}{\sqrt{2}}\angle\theta_v,
\qquad
\mathbf{I}_{\text{rms}} = \frac{I_m}{\sqrt{2}}\angle\theta_i
\tag{11.62}
$$

el wattímetro indica

$$
P = |\mathbf{V}_{\text{rms}}||\mathbf{I}_{\text{rms}}|\cos(\theta_v - \theta_i) = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i)
\tag{11.63}
$$

Cada bobina tiene un terminal marcado $\pm$.
La convención para leer valores positivos: la corriente entra por el $\pm$ de la bobina de corriente (ese terminal mira hacia la fuente), y el $\pm$ de la bobina de tensión va al conductor por el que pasa la bobina de corriente.
Invertir las dos bobinas no cambia la indicación; invertir una sola cambia el signo del producto, y la aguja tiende a desviarse por debajo de cero.
Para $Q$ existe el **varímetro** («varmetro» en el libro), conectado como el wattímetro, y para la energía, el **medidor de energía** o watthorímetro, que integra la potencia en el tiempo.

!!! note "El wattímetro mide $\operatorname{Re}(\mathbf{V}\mathbf{I}^*)$ con la tensión y la corriente de sus bobinas"
    El instrumento no identifica la carga: multiplica la corriente de su bobina de corriente por la tensión de su bobina de tensión y promedia.
    Si las bobinas se conectan a una corriente y una tensión que no pertenecen al mismo elemento, la lectura sigue siendo $\operatorname{Re}(\mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*)$ con esos dos fasores, aunque no sea la potencia de ningún elemento.
    En el capítulo 12 esa propiedad se aprovecha: con dos wattímetros que miden corrientes de línea y tensiones entre líneas se obtiene la potencia trifásica total.

### Ejemplo 11.16 del libro: la lectura de un wattímetro

Se pide la indicación del wattímetro del circuito de la figura 11.32 (p. 484).

![Figura 11.32: fuente de 150∠0° V rms; en serie, un resistor de 12 Ω y un inductor de j10 Ω llevan la corriente a la bobina de corriente de un wattímetro; detrás está la carga, un resistor de 8 Ω en serie con un capacitor de −j6 Ω, hasta la línea inferior; la bobina de tensión del wattímetro se conecta entre la línea superior, a la salida de la bobina de corriente, y la línea inferior.](img/cap11/fig-11-32.png)

*Planteo.*
La bobina de corriente lleva la corriente de la carga $8 - j6\,\Omega$ y la bobina de tensión está sobre ella: el wattímetro indica la potencia promedio de esa impedancia, y no la de la fuente.

*Solución.*
Por divisor de tensión, con fasores eficaces,

$$
\mathbf{V}_L = 150\,\frac{8 - j6}{(12 + j10) + (8 - j6)} = 150\,\frac{8 - j6}{20 + j4} = 49.04 - j54.81 = 73.54\angle{-48.18^\circ}\,\text{V}
$$

y por (11.46),

$$
\mathbf{S}_L = \frac{V_L^2}{\mathbf{Z}_L^*} = \frac{73.54^2}{8 + j6} = 540.9\angle{-36.87^\circ} = 432.7 - j324.5\,\text{VA}
$$

El wattímetro indica $P = 432.7$ W.

*Verificación.*
La corriente es $150/(20 + j4) = 7.354\angle{-11.31^\circ}$ A; la fuente entrega $150\,\mathbf{I}^* = 1081.7 + j216.3$ VA, que se reparten en $|\mathbf{I}|^2(12 + j10) = 649.0 + j540.9$ VA en la impedancia serie y $432.7 - j324.5$ VA en la carga.
En ngspice ($\omega = 1$ rad/s, $L = 10$ H, $C = 1/6$ F) la tensión de la carga es $49.04 - j54.81$ V y $\operatorname{Re}(\mathbf{V}_L\mathbf{I}^*) = 432.69$ W.

??? example "Código del ejemplo 11.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_16.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_16.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_16.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 11.16, p. 485, dice $\mathbf{S} = 150^2(8 - j6)/(20^2 + 4^2) = 423.7 - j324.6$ VA; debe decir $432.7 - j324.5$ VA, porque $22\,500 \times 8/416 = 432.7$ y $22\,500 \times 6/416 = 324.5$; los dígitos de la parte real están cambiados de lugar, y la línea siguiente del libro ya da la lectura correcta, 432.7 W.

### 11.9.2 Costo del consumo de electricidad

El modelo de facturación de la sección 1.7 cobraba sólo la energía; aquí se agrega el factor de potencia.
Una carga con fp bajo necesita más corriente para la misma potencia, y esa corriente ocupa capacidad de generadores, transformadores y líneas y produce pérdidas en ellos (sección 11.8), aunque el medidor de energía no la registre.
Las tarifas se diferencian según el tipo de usuario (residencial, comercial, industrial) o su tamaño, y las de los usuarios grandes agregan cargos que dependen de la demanda y del factor de potencia.

La tarifa típica tiene dos partes:

$$
\text{Costo total} = \text{costo fijo} + \text{costo de energía}
\tag{11.64}
$$

- La parte **fija** cubre la capacidad que hay que tener instalada para atender al cliente: se cobra por kW (o por kVA, para que influya el fp) de **demanda máxima** en el período, con independencia de cuántas horas se use.
- La parte de **energía** se cobra por kWh, a menudo en escalones de precio decreciente (los primeros kWh más caros que los siguientes).
- Puede haber además una **penalización** por factor de potencia, un porcentaje de lo facturado por cada centésima en que el fp quede por debajo de un valor de referencia (0.85 o 0.9, por ejemplo), o un crédito si lo supera.

La demanda máxima no es un pico instantáneo: los medidores la registran como la mayor potencia promedio sobre una ventana de integración (15 minutos es un valor de referencia frecuente), de modo que un arranque de motor de pocos segundos no la fija.

### Ejemplos del libro, resueltos en una línea

- Ejemplo 11.17 (p. 487): una fábrica con 200 MWh mensuales y 1600 kW de demanda máxima, con USD 5.00 por kW de demanda y energía a 8 centavos/kWh los primeros 50 000 kWh y 5 centavos el resto, paga $5 \cdot 1600 + 0.08 \cdot 50\,000 + 0.05 \cdot 150\,000 = 8000 + 4000 + 7500 = 19\,500$ dólares.

    ??? example "Código del ejemplo 11.17"

        === "Python"

            ```python title="ejemplo_11_17.py"
            --8<-- "docs/apuntes/src/cap11/ejemplo_11_17.py"
            ```

        === "Octave"

            ```matlab title="ejemplo_11_17.m"
            --8<-- "docs/apuntes/src/cap11/ejemplo_11_17.m"
            ```

- Ejemplo 11.18 (p. 488): una carga de 300 kW que funciona 520 h al mes consume 156 000 kWh; con fp 0.8, cinco centésimas por debajo de 0.85, la multa de 0.1 % por centésima es un 0.5 % del cargo de energía, equivalente a 780 kWh, y a 6 centavos/kWh la factura es $0.06 \cdot 156\,780 = 9406.80$ dólares.

??? example "Código del ejemplo 11.18"

    === "Python"

        ```python title="ejemplo_11_18.py"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_18.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_18.m"
        --8<-- "docs/apuntes/src/cap11/ejemplo_11_18.m"
        ```

### Ejemplo: una factura con cargo por demanda y recargo por factor de potencia

Ejemplo original, con datos supuestos: la tarifa, los consumos y los costos del banco se eligieron para el ejemplo y no corresponden a ninguna compañía ni a ningún cuadro tarifario real.
Una planta tuvo en el mes una demanda máxima de 1200 kW, consumió 420 MWh de energía activa y su medidor registró 380 Mvarh de energía reactiva.
Su tarifa es:

| Concepto | Precio |
|:--|:--|
| Cargo fijo | USD 250 por mes |
| Cargo por demanda | USD 9.00 por kW de demanda máxima |
| Energía, primeros 100 000 kWh | USD 0.075 por kWh |
| Energía, resto | USD 0.062 por kWh |
| Recargo por fp | 1 % de los cargos por demanda y energía por cada centésima completa en que el fp medio del mes quede por debajo de 0.90 |

El fp medio del mes se calcula con las energías, $\text{fp} = W_P/\sqrt{W_P^2 + W_Q^2}$, que es el coseno del ángulo de un «triángulo de energía» con catetos en kWh y kvarh.

- a) Calcular la factura.
- b) Calcular la potencia de banco de capacitores que llevaría el fp medio a 0.96, si la planta trabaja 600 h al mes, y en cuánto tiempo se pagaría a USD 25 por kvar instalado.

*a) Factura.*
El fp medio es

$$
\text{fp} = \frac{420}{\sqrt{420^2 + 380^2}} = \frac{420}{566.4} = 0.742
$$

que queda $0.90 - 0.742 = 0.158$ por debajo de la referencia: 15 centésimas completas, un recargo del 15 %.

| Concepto | Cálculo | Importe |
|:--|:--|--:|
| Cargo fijo | | USD 250.00 |
| Demanda | $9.00 \times 1200$ | USD 10 800.00 |
| Energía, primer escalón | $0.075 \times 100\,000$ | USD 7500.00 |
| Energía, resto | $0.062 \times 320\,000$ | USD 19 840.00 |
| Recargo por fp | $0.15 \times (10\,800 + 27\,340)$ | USD 5721.00 |
| Total | | USD 44 111.00 |

El recargo es el 13 % de la factura.

*b) El banco.*
Para fp medio 0.96 con la misma energía activa, la reactiva del mes debe bajar a $W_Q = 420\tan(\cos^{-1}0.96) = 420 \cdot 0.2917 = 122.5$ Mvarh, es decir, $380 - 122.5 = 257.5$ Mvarh menos.
Repartidos en 600 h de trabajo, son $257.5/600 = 0.429$ Mvar, el $Q_C$ de (11.59) con la potencia media; se elegiría un banco de 450 kvar, en escalones.
Cuesta $25 \times 450 = 11\,250$ USD y elimina el recargo de USD 5721 por mes: se paga en unos dos meses.

*Verificación.*
Con un script de Python que aplica la tarifa línea por línea (redondeando hacia abajo las centésimas), la factura es de USD 44 111.00 antes y USD 38 390.00 después; la diferencia es el recargo.

*Interpretación.*
Si la tarifa cobrara la demanda en kVA en lugar de kW, el fp bajo influiría también en ese cargo: con fp 0.742 en la hora de máxima demanda, los 1200 kW serían 1618 kVA, y con 0.96, 1250 kVA (suponiendo que el fp en esa hora es el medio del mes).
Para la red, la señal económica es la misma que la de la sección 11.8: la potencia reactiva conviene producirla cerca de donde se consume, y las tarifas trasladan al usuario el costo de no hacerlo.

*Libro: sección 11.9, ecuaciones (11.62)–(11.64), figuras 11.30–11.33, ejemplos 11.16–11.18, pp. 483–488.*

## 11.10 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Potencia instantánea | $p = vi = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i) + \tfrac{1}{2}V_mI_m\cos(2\omega t + \theta_v + \theta_i)$ | (11.1), (11.5) |
| Potencia promedio | $P = \tfrac{1}{T}\int_0^T p\,dt = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i) = \tfrac{1}{2}\operatorname{Re}(\mathbf{V}\mathbf{I}^*)$ | (11.6), (11.8), (11.10) |
| Resistor, elemento reactivo | $P = \tfrac{1}{2}I_m^2R = I_{\text{rms}}^2R$; $P = 0$ | (11.11), (11.12) |
| Máxima transferencia | $\mathbf{Z}_L = \mathbf{Z}_{\text{Th}}^*$, $P_{\text{máx}} = \lvert\mathbf{V}_{\text{Th}}\rvert^2/(8R_{\text{Th}})$ (pico) | (11.19), (11.20) |
| Carga sólo resistiva | $R_L = \lvert\mathbf{Z}_{\text{Th}}\rvert$ | (11.21) |
| Valor eficaz | $X_{\text{rms}} = \sqrt{\tfrac{1}{T}\int_0^T x^2\,dt}$; senoide: $X_m/\sqrt{2}$ | (11.27)–(11.29) |
| Suma de frecuencias distintas | $I_{\text{rms}} = \sqrt{I_0^2 + I_1^2 + I_2^2 + \cdots}$ | |
| Potencia aparente | $S = V_{\text{rms}}I_{\text{rms}} = \sqrt{P^2 + Q^2}$ (VA) | (11.35), (11.51) |
| Factor de potencia | $\text{fp} = P/S = \cos(\theta_v - \theta_i)$, ángulo de $\mathbf{Z}$ | (11.36) |
| Potencia compleja | $\mathbf{S} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^* = \tfrac{1}{2}\mathbf{V}\mathbf{I}^* = I_{\text{rms}}^2\mathbf{Z} = V_{\text{rms}}^2/\mathbf{Z}^* = P + jQ$ | (11.40)–(11.47) |
| Potencia reactiva | $Q = V_{\text{rms}}I_{\text{rms}}\operatorname{sen}(\theta_v - \theta_i) = I_{\text{rms}}^2X$ (VAR) | (11.49), (11.50) |
| Línea sin resistencia | $P = V_AV_B\operatorname{sen}\delta/X$, $Q_A = (V_A^2 - V_AV_B\cos\delta)/X$ | |
| Conservación | $\mathbf{S} = \mathbf{S}_1 + \cdots + \mathbf{S}_N$ (también $P$ y $Q$; no $S$) | (11.56) |
| Corrección del fp | $Q_C = P(\tan\theta_1 - \tan\theta_2)$, $C = Q_C/(\omega V_{\text{rms}}^2)$ | (11.59), (11.60) |
| Wattímetro | $P = \lvert\mathbf{V}_{\text{rms}}\rvert\lvert\mathbf{I}_{\text{rms}}\rvert\cos(\theta_v - \theta_i)$ | (11.63) |
| Tarifa | costo total = costo fijo (demanda) + costo de energía | (11.64) |

| Carga | $\theta_v - \theta_i$ | $Q$ | fp |
|:--|:--|:--|:--|
| Resistiva | 0 | 0 | 1 |
| Inductiva | entre 0° y 90° | positiva (absorbe) | atrasado |
| Capacitiva | entre −90° y 0° | negativa (entrega) | adelantado |
| Puramente reactiva | ±90° | $\pm S$ | 0 |

Ideas que conviene retener:

- La potencia instantánea oscila al doble de la frecuencia alrededor de la promedio; los instrumentos, los medidores y las facturas sólo registran el promedio.
- Con fasores de pico, las fórmulas de potencia llevan $\tfrac{1}{2}$; con fasores eficaces, no; el resultado es el mismo si no se mezclan.
- El valor eficaz es el equivalente térmico en cd; el factor $1/\sqrt{2}$ vale sólo para senoides, y los valores eficaces de componentes de distinta frecuencia se suman en cuadratura.
- De $\mathbf{S} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*$ se leen las cuatro magnitudes: $P = \operatorname{Re}\mathbf{S}$, $Q = \operatorname{Im}\mathbf{S}$, $S = |\mathbf{S}|$ y $\text{fp} = \cos(\angle\mathbf{S})$.
- Las potencias compleja, real y reactiva se conservan; la aparente no. El balance de potencia es la verificación más completa de un circuito resuelto, y es la ecuación que resuelve un flujo de potencia.
- La corrección del factor de potencia no cambia lo que consume la carga, sino lo que transporta la red: menos corriente, menos pérdidas y menos caída de tensión, con rendimientos decrecientes cerca de fp 1.
- En una línea con $X \gg R$, la potencia activa sigue a la diferencia de ángulos ($V_AV_B\operatorname{sen}\delta/X$) y la reactiva a la diferencia de módulos de tensión.

## Para practicar

Problemas del libro (pp. 490–501), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 11.2 Potencia instantánea y promedio | [11.1](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-1), [11.3](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-3), [11.4](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-4), [11.8](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-8) | 11.1 a 11.11 |
| 11.3 Máxima transferencia de potencia promedio | [11.12](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-12), [11.13](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-13), [11.17](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-17), [11.21](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-21) | 11.12 a 11.21 |
| 11.4 Valor eficaz o rms | [11.22](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-22), [11.25](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-25), [11.36](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-36), [11.37](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-37) | 11.22 a 11.37 |
| 11.5 Potencia aparente y factor de potencia | [11.38](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-38), [11.40](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-40), [11.41](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-41) | 11.38 a 11.41 |
| 11.6 Potencia compleja | [11.42](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-42), [11.45](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-45), [11.47](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-47), [11.53](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-53) | 11.42 a 11.53 |
| 11.7 Conservación de la potencia de ca | [11.54](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-54), [11.55](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-55), [11.57](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-57), [11.60](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-60) | 11.54 a 11.68 |
| 11.8 Corrección del factor de potencia | [11.70](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-70), [11.71](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-71), [11.72](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-72), [11.74](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-74) | 11.69 a 11.75 |
| 11.9 Aplicaciones | [11.76](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-76), [11.80](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-80), [11.82](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-82), [11.84](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-84) | 11.76 a 11.85 |
| Problemas de mayor extensión | [11.90](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-90), [11.92](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-92), [11.93](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-93), [11.94](../respuestas/cap11-analisis-de-potencia-de-ca.md#p11-94) | 11.86 a 11.97 |

El único problema marcado con asterisco es el 11.90: cuánta potencia reactiva de capacitores necesita un turbogenerador de 2000 kW con fp 0.85 para tomar una carga adicional de 300 kW con fp 0.8 sin sobrecargarse.
Es, a escala reducida, un problema de capacidad en kVA como los de las secciones 11.5 y 11.8.
En las pp. 500–501 llevan el ícono de problema de diseño los problemas 11.84, 11.86, 11.89, 11.90, 11.91, 11.94, 11.95 y 11.96.

Los más cercanos a los ejemplos originales de estos apuntes: el 11.36, el 11.37 y el 11.45 (valor eficaz de sumas de componentes de distinta frecuencia, incluida una constante); el 11.53 y el 11.71 (balance de varias cargas dadas por sus potencias); el 11.73 (cargas resistiva, capacitiva e inductiva en una misma alimentación) y el 11.92 (planta con motor, iluminación y capacitores, y la corriente del alimentador); el 11.94 (capacitores para liberar capacidad de una subestación de 1 MVA, con costos); el 11.97 (fuente, conductores de ida y vuelta y carga, como el ejemplo 11.13) y el 11.84 (tarifa con cargo por demanda en kVA).
Los problemas 11.39 y 11.40, aunque están en la sección 11.5, son de corrección del factor de potencia.

Las preguntas de repaso de la p. 490 sirven como autoevaluación rápida.

!!! warning "Errata del libro"
    Preguntas de repaso, p. 490, las respuestas dicen «11.5e»; debe decir «11.5d», porque la magnitud que contiene toda la información de potencia de una carga es la potencia compleja (opción d), como dice el libro en la sección 11.6, y no la potencia promedio (opción e).
