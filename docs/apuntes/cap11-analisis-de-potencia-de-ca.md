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

### Máximo, mínimo y signo de la potencia instantánea

Sea $\theta = \theta_v - \theta_i$ el desfase entre la tensión y la corriente.
El coseno del término oscilante de (11.5) va de $+1$ a $-1$, de modo que $p(t)$ oscila entre un máximo y un mínimo situados a la misma distancia del término constante:

$$
p_{\text{máx}} = \tfrac{1}{2}V_mI_m(\cos\theta + 1),
\qquad
p_{\text{mín}} = \tfrac{1}{2}V_mI_m(\cos\theta - 1)
$$

El mínimo es negativo siempre que $\theta \ne 0$.
La potencia es negativa mientras $\cos(2\omega t + \theta_v + \theta_i) < -\cos\theta$.
Sea $\alpha = 2\omega t + \theta_v + \theta_i$ el ángulo del término oscilante, que recorre 360° en cada período de $p(t)$.
Como $-\cos\theta = \cos(180^\circ - |\theta|)$, la condición se cumple para $\alpha$ entre $180^\circ - |\theta|$ y $180^\circ + |\theta|$, un arco de $2|\theta|$, y la fracción del tiempo con $p < 0$ es

$$
\frac{2|\theta|}{360^\circ} = \frac{|\theta|}{180^\circ}
$$

Con una carga resistiva ($\theta = 0$) la potencia nunca es negativa; con una puramente reactiva ($|\theta| = 90^\circ$) lo es la mitad del tiempo.
En el ejemplo 11.1, $\theta = 55^\circ$ y la fracción es $55/180 = 30.6\,\%$, la de la gráfica.
El libro no escribe esta fracción: resulta de (11.5), y una comprobación numérica (NumPy) la confirma para 0°, 30°, 55° y 90°.

### La potencia promedio

La potencia instantánea cambia demasiado rápido para que sirva como dato; lo que interesa (y lo que miden los instrumentos) es su promedio.
El libro lo define así: «La potencia promedio, en watts, es el promedio de la potencia instantánea a lo largo de un periodo» (p. 459).

$$
P = \frac{1}{T}\int_0^T p(t)\,dt
\tag{11.6}
$$

Al reemplazar (11.5) en (11.6), la integral se separa en dos, una por cada término:

$$
P = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i)\,\frac{1}{T}\int_0^T dt + \tfrac{1}{2}V_mI_m\,\frac{1}{T}\int_0^T \cos(2\omega t + \theta_v + \theta_i)\,dt
\tag{11.7}
$$

En la primera el integrando es constante y $\tfrac{1}{T}\int_0^T dt = 1$: el promedio de una constante es la misma constante.
La segunda se calcula con la primitiva del coseno y con $\omega T = 2\pi$; con $\phi = \theta_v + \theta_i$,

$$
\frac{1}{T}\int_0^T \cos(2\omega t + \phi)\,dt = \frac{\operatorname{sen}(2\omega T + \phi) - \operatorname{sen}\phi}{2\omega T} = \frac{\operatorname{sen}(4\pi + \phi) - \operatorname{sen}\phi}{4\pi} = 0
$$

En un período $T$ la senoide de frecuencia $2\omega$ completa dos ciclos, y en cada uno el área del semiciclo positivo cancela la del negativo.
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

Las dos afirmaciones se leen en (11.5).
En un resistor, con $\theta_v = \theta_i$,

$$
p(t) = \tfrac{1}{2}V_mI_m\bigl[1 + \cos(2\omega t + 2\theta_i)\bigr] \ge 0
$$

que se anula sólo en los instantes en que la corriente pasa por cero.
En un inductor, con $\theta_v = \theta_i + 90^\circ$ y $\cos(x + 90^\circ) = -\operatorname{sen}x$,

$$
p(t) = \tfrac{1}{2}V_mI_m\cos(2\omega t + 2\theta_i + 90^\circ) = -\tfrac{1}{2}V_mI_m\operatorname{sen}(2\omega t + 2\theta_i)
$$

La energía que el inductor recibe en cada semiciclo positivo de $p(t)$, que dura $T/4$, es el área de medio ciclo de esa senoide; como $\int_0^{\pi/(2\omega)}\operatorname{sen}2\omega t\,dt = 1/\omega$ y $V_m = \omega LI_m$,

$$
W = \tfrac{1}{2}V_mI_m \cdot \frac{1}{\omega} = \frac{V_mI_m}{2\omega} = \tfrac{1}{2}LI_m^2
$$

Es la energía $\tfrac{1}{2}Li^2$ de la sección 6.4 con la corriente en su valor de pico: el inductor la almacena mientras el módulo de la corriente crece de cero a $I_m$ y la devuelve entera mientras decrece.
Con un capacitor el resultado es el mismo con $\tfrac{1}{2}CV_m^2$.

En una impedancia general $\mathbf{Z} = R + jX$, sólo la parte resistiva absorbe potencia promedio, y $P = \tfrac{1}{2}|\mathbf{I}|^2R$ sigue valiendo con la $R$ de la impedancia (ejemplo 11.2 del libro).
Se obtiene de (11.10) con $\mathbf{V} = \mathbf{Z}\mathbf{I}$:

$$
P = \tfrac{1}{2}\operatorname{Re}\bigl[\mathbf{Z}\mathbf{I}\mathbf{I}^*\bigr] = \tfrac{1}{2}|\mathbf{I}|^2\operatorname{Re}(\mathbf{Z}) = \tfrac{1}{2}|\mathbf{I}|^2R
$$

porque $\mathbf{I}\mathbf{I}^* = |\mathbf{I}|^2$ es real.

!!! tip "La potencia trifásica es constante"
    En una sola fase, la potencia instantánea oscila a $2\omega$ y llega a ser negativa.
    En un sistema trifásico equilibrado, los términos de frecuencia doble de las tres fases están desfasados 120° entre sí y se cancelan: la potencia instantánea total es constante e igual a la promedio (capítulo 12).
    Por eso un generador trifásico entrega un par constante a su turbina, y un motor trifásico no vibra al doble de la frecuencia de la red como uno monofásico.

### Ejemplo 11.1 del libro: potencia instantánea y promedio de una red

Una red lineal pasiva tiene en sus terminales $v(t) = 120\cos(377t + 45^\circ)$ V e $i(t) = 10\cos(377t - 10^\circ)$ A; se piden la potencia instantánea y la promedio que absorbe (p. 461).

*Planteo.*
Los datos son las dos senoides, con la convención pasiva, de modo que $p(t) = v(t)\,i(t)$ es potencia absorbida.
Las amplitudes son $V_m = 120$ V e $I_m = 10$ A, las fases $\theta_v = 45^\circ$ y $\theta_i = -10^\circ$, y $\omega = 377$ rad/s (60 Hz).
El producto de los dos cosenos se convierte en una suma con la identidad (11.4), en la que intervienen la diferencia y la suma de los argumentos:

$$
A - B = (377t + 45^\circ) - (377t - 10^\circ) = 55^\circ,
\qquad
A + B = 754t + 35^\circ
$$

*Ecuaciones.*

$$
p(t) = 1200\cos(377t + 45^\circ)\cos(377t - 10^\circ) = 600\bigl[\cos 55^\circ + \cos(754t + 35^\circ)\bigr]
$$

Es (11.5) con $\tfrac{1}{2}V_mI_m = 600$ W, $\theta_v - \theta_i = 55^\circ$ y $\theta_v + \theta_i = 35^\circ$.

*Solución.*
Como $600\cos 55^\circ = 344.15$ W,

$$
p(t) = 344.1 + 600\cos(754t + 35^\circ)\ \text{W},
\qquad
P = \tfrac{1}{2}(120)(10)\cos 55^\circ \approx 344.1\ \text{W}
$$

(el libro redondea la última cifra y escribe 344.2 W).
La potencia promedio es el término constante de $p(t)$.
El otro término oscila a 754 rad/s (120 Hz) con una amplitud de 600 W, mayor que el promedio, de modo que $p(t)$ va de $344.1 + 600 = 944.1$ W a $344.1 - 600 = -255.9$ W.
Es el caso de la gráfica de la subsección «La potencia instantánea».

*Verificación.*
Con los fasores $\mathbf{V} = 120\angle 45^\circ$ V e $\mathbf{I} = 10\angle{-10^\circ}$ A, $\tfrac{1}{2}\mathbf{V}\mathbf{I}^* = 600\angle 55^\circ = 344.1 + j491.5$ VA, cuya parte real es $P$, por (11.10).
El promedio numérico de $v(t)\,i(t)$ sobre un período $T = 2\pi/377 = 16.67$ ms (regla del trapecio con dos millones de puntos, NumPy) da 344.146 W.
En $t = 0$, el producto de los datos, $120\cos 45^\circ \cdot 10\cos(-10^\circ) = 835.6$ W, coincide con $344.15 + 600\cos 35^\circ = 835.6$ W.
La fracción del período con $p < 0$ es $55/180 = 30.6\,\%$, la que muestra la gráfica.

??? example "Código del ejemplo 11.1"

    === "Python"

        ```python title="ejemplo_11_1.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_1.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_1.m"
        ```

#### Problema de práctica 11.1: potencia instantánea con una corriente dada en seno

La misma red lineal pasiva del ejemplo 11.1 tiene ahora $v(t) = 80\cos(10t + 20^\circ)$ V e $i(t) = 15\operatorname{sen}(10t + 60^\circ)$ A; se piden la potencia instantánea y la promedio que absorbe (p. 461).
Respuesta del libro: $p(t) = 385.7 + 600\cos(20t - 10^\circ)$ W y $P = 385.7$ W.

*Planteo.*
Las dos senoides deben estar en la misma función antes de aplicar (11.5).
Con $\operatorname{sen}x = \cos(x - 90^\circ)$, la corriente es $i(t) = 15\cos(10t - 30^\circ)$ A, de modo que $V_m = 80$ V, $\theta_v = 20^\circ$, $I_m = 15$ A, $\theta_i = -30^\circ$ y $\omega = 10$ rad/s.

*Ecuaciones.*

$$
p(t) = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i) + \tfrac{1}{2}V_mI_m\cos(2\omega t + \theta_v + \theta_i),
\qquad
P = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i)
$$

*Solución.*
Con $\tfrac{1}{2}V_mI_m = \tfrac{1}{2}(80)(15) = 600$ W, $\theta_v - \theta_i = 50^\circ$ y $\theta_v + \theta_i = -10^\circ$:

$$
p(t) = 600\cos 50^\circ + 600\cos(20t - 10^\circ) = 385.7 + 600\cos(20t - 10^\circ)\ \text{W},
\qquad
P = 385.7\,\text{W}
$$

La potencia oscila a 20 rad/s, el doble de la frecuencia de la fuente, entre $385.7 + 600 = 985.7$ W y $385.7 - 600 = -214.3$ W.

*Verificación.*
Con los fasores $\mathbf{V} = 80\angle 20^\circ$ V e $\mathbf{I} = 15\angle{-30^\circ}$ A, $\tfrac{1}{2}\mathbf{V}\mathbf{I}^* = 600\angle 50^\circ = 385.7 + j459.6$ VA, cuya parte real es $P$.
En $t = 0$ el producto de los datos, $80\cos 20^\circ \cdot 15\operatorname{sen}60^\circ = 976.6$ W, coincide con $385.7 + 600\cos(-10^\circ) = 976.6$ W.
Si la corriente se tomara como $15\cos(10t + 60^\circ)$, sin pasar el seno a coseno, el ángulo sería $-40^\circ$ y la potencia promedio 459.6 W: el error más frecuente en este tipo de datos.

??? example "Código del problema de práctica 11.1"

    === "Python"

        ```python title="problema_de_practica_11_1.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_1.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_1.m"
        ```

### Ejemplo 11.2 del libro: potencia promedio en una impedancia

Se aplica $\mathbf{V} = 120\angle 0^\circ$ V a la impedancia $\mathbf{Z} = 30 - j70\,\Omega$ y se pide la potencia promedio que absorbe (p. 461).

![Esquema propio del ejemplo 11.2, que el libro no dibuja: la fuente fasorial V = 120∠0° V, con el + arriba, alimenta la impedancia Z = 30 − j70 Ω, dibujada como un resistor de 30 Ω en la línea superior seguido de un capacitor de −j70 Ω que baja a la línea inferior; la corriente I sale por el + de la fuente.](img/cap11/esquema-ejemplo-11-2.png)

*Planteo.*
El fasor es de pico, como en toda la sección.
La impedancia equivale a un resistor de 30 Ω en serie con una reactancia capacitiva de 70 Ω, y sólo el resistor absorbe potencia promedio.
Hacen falta el módulo y la fase de la corriente, que se obtienen de la ley de Ohm fasorial; la potencia resulta de (11.10).

*Ecuaciones.*

$$
\mathbf{I} = \frac{\mathbf{V}}{\mathbf{Z}},
\qquad
P = \tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i)
$$

*Solución.*
En forma polar, $|\mathbf{Z}| = \sqrt{30^2 + 70^2} = 76.16\,\Omega$ y $\angle\mathbf{Z} = \tan^{-1}(-70/30) = -66.80^\circ$:

$$
\mathbf{I} = \frac{120\angle 0^\circ}{76.16\angle{-66.80^\circ}} = 1.5757\angle 66.80^\circ\,\text{A}
$$

La corriente adelanta 66.80° a la tensión, como corresponde a una impedancia capacitiva (el libro la escribe con cuatro cifras, 1.576 A).

$$
P = \tfrac{1}{2}(120)(1.5757)\cos(0^\circ - 66.80^\circ) = 37.24\,\text{W}
$$

*Verificación.*
Con la parte resistiva de la impedancia y $|\mathbf{I}|^2 = 120^2/(30^2 + 70^2) = 2.4828\,\text{A}^2$, $P = \tfrac{1}{2}|\mathbf{I}|^2R = \tfrac{1}{2}(2.4828)(30) = 37.24$ W.
En forma rectangular, $\mathbf{I} = 120(30 + j70)/5800 = 0.6207 + j1.4483$ A; como la tensión es real, $P = \tfrac{1}{2}(120)(0.6207) = 37.24$ W: sólo la componente de la corriente en fase con la tensión transporta potencia promedio.
La componente en cuadratura da la potencia reactiva de la sección 11.6, $-\tfrac{1}{2}(120)(1.4483) = -86.90$ VAR, negativa por ser la carga capacitiva.

??? example "Código del ejemplo 11.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/ejemplo_11_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_2.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_2.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_2.m"
        ```

#### Problema de práctica 11.2: potencia en una impedancia con la corriente dada

Por la impedancia $\mathbf{Z} = 20\angle{-22^\circ}\,\Omega$ circula la corriente $\mathbf{I} = 10\angle 30^\circ$ A; se pide la potencia promedio que recibe (p. 462).
Respuesta del libro: 927.2 W.

*Planteo.*
El fasor es de pico, como en toda la sección.
Conocida la corriente, la forma directa es la de (11.11): sólo la parte resistiva de la impedancia, $R = 20\cos(-22^\circ)$, absorbe potencia promedio.

*Ecuaciones.*

$$
R = |\mathbf{Z}|\cos\theta_Z,
\qquad
P = \tfrac{1}{2}|\mathbf{I}|^2R
$$

*Solución.*
$R = 20\cos 22^\circ = 18.544\,\Omega$ y

$$
P = \tfrac{1}{2}(10)^2(18.544) = 927.2\,\text{W}
$$

*Verificación.*
Por (11.8), con la tensión: $\mathbf{V} = \mathbf{Z}\mathbf{I} = 200\angle 8^\circ$ V, y $P = \tfrac{1}{2}(200)(10)\cos(8^\circ - 30^\circ) = 1000\cos 22^\circ = 927.2$ W.
La parte imaginaria, $\tfrac{1}{2}(100)(20\operatorname{sen}(-22^\circ)) = -374.6$ VAR, es negativa porque la impedancia es capacitiva; no interviene en la potencia promedio.

??? example "Código del problema de práctica 11.2"

    === "Python"

        ```python title="problema_de_practica_11_2.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_2.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_2.m"
        ```

### Ejemplo 11.3 del libro: fuente, resistor y capacitor en serie

En el circuito de la figura 11.3 se piden la potencia promedio que entrega la fuente y la que absorbe el resistor (p. 462).

![Figura 11.3: fuente de 5∠30° V a la izquierda, con el + arriba; la corriente I sale por la línea superior hacia la derecha, atraviesa un resistor de 4 Ω y baja por un capacitor de −j2 Ω hasta la línea inferior.](img/cap11/fig-11-03.png)

*Planteo.*
Es un solo lazo: la fuente de $5\angle 30^\circ$ V (pico), el resistor de 4 Ω y el capacitor de $-j2\,\Omega$ llevan la misma corriente $\mathbf{I}$, que sale por el terminal $+$ de la fuente.
Con esa referencia, $\tfrac{1}{2}V_mI_m\cos(\theta_v - \theta_i)$ aplicada a la fuente es potencia entregada, y aplicada al resistor, con su tensión $\mathbf{V}_R = 4\mathbf{I}$, potencia absorbida.

*Ecuaciones.*
La LTK en el lazo da

$$
5\angle 30^\circ = (4 - j2)\,\mathbf{I}
$$

*Solución.*
Como $4 - j2 = 4.472\angle{-26.57^\circ}\,\Omega$,

$$
\mathbf{I} = \frac{5\angle 30^\circ}{4.472\angle{-26.57^\circ}} = 1.118\angle 56.57^\circ\,\text{A}
$$

La fuente entrega

$$
P_{\text{fuente}} = \tfrac{1}{2}(5)(1.118)\cos(30^\circ - 56.57^\circ) = 2.5\,\text{W}
$$

En el resistor, $\mathbf{V}_R = 4\mathbf{I} = 4.472\angle 56.57^\circ$ V, en fase con la corriente:

$$
P_R = \tfrac{1}{2}(4.472)(1.118) = 2.5\,\text{W}
$$

El resistor absorbe toda la potencia promedio que entrega la fuente; el capacitor no absorbe potencia promedio.

*Verificación.*
Sin redondeos, $|\mathbf{I}|^2 = 5^2/(4^2 + 2^2) = 1.25\,\text{A}^2$ y $P_R = \tfrac{1}{2}(1.25)(4) = 2.5$ W.
En el capacitor, $\mathbf{V}_C = -j2\,\mathbf{I} = 2.236\angle{-33.43^\circ}$ V, atrasada 90° respecto de la corriente, y $P_C = \tfrac{1}{2}(2.236)(1.118)\cos(-90^\circ) = 0$.
La LTK se cumple: $\mathbf{V}_R + \mathbf{V}_C = (2.464 + j3.732) + (1.866 - j1.232) = 4.330 + j2.5 = 5\angle 30^\circ$ V.
Con la potencia compleja de la sección 11.6, la fuente entrega $\tfrac{1}{2}\mathbf{V}_s\mathbf{I}^* = 2.5 - j1.25$ VA, el resistor absorbe 2.5 W y el capacitor $-j1.25$ VAR: el balance cierra en las dos partes.

??? example "Código del ejemplo 11.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/ejemplo_11_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_3.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_3.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_3.m"
        ```

#### Problema de práctica 11.3: fuente, resistor e inductor en serie

En el circuito de la figura 11.4 se piden la potencia promedio que absorben el resistor y el inductor, y la que entrega la fuente (p. 462).
Respuesta del libro: 9.6 W, 0 W y 9.6 W.

![Figura 11.4: fuente de 8∠45° V a la izquierda, con el + arriba; en la línea superior, un resistor de 3 Ω lleva la corriente a la derecha, donde baja por un inductor de j1 Ω hasta la línea inferior.](img/cap11/fig-11-04.png)

*Planteo.*
Es un solo lazo: la fuente de $8\angle 45^\circ$ V (pico), el resistor de 3 Ω y el inductor de $j1\,\Omega$ llevan la misma corriente $\mathbf{I}$, que sale por el terminal $+$ de la fuente.
Con esa referencia, $\tfrac{1}{2}\operatorname{Re}(\mathbf{V}_s\mathbf{I}^*)$ es la potencia que entrega la fuente; el resistor absorbe $\tfrac{1}{2}|\mathbf{I}|^2R$ y el inductor, por (11.12), nada.

*Ecuaciones.*
La LTK en el lazo da

$$
8\angle 45^\circ = (3 + j1)\,\mathbf{I}
$$

*Solución.*
Como $3 + j1 = 3.1623\angle 18.43^\circ\,\Omega$,

$$
\mathbf{I} = \frac{8\angle 45^\circ}{3.1623\angle 18.43^\circ} = 2.5298\angle 26.57^\circ\,\text{A},
\qquad
|\mathbf{I}|^2 = \frac{64}{10} = 6.4\,\text{A}^2
$$

$$
P_R = \tfrac{1}{2}(6.4)(3) = 9.6\,\text{W},
\qquad
P_L = 0,
\qquad
P_{\text{fuente}} = \tfrac{1}{2}(8)(2.5298)\cos(45^\circ - 26.57^\circ) = 9.6\,\text{W}
$$

*Verificación.*
Con la potencia compleja de la sección 11.6, la fuente entrega $\tfrac{1}{2}\mathbf{V}_s\mathbf{I}^* = 9.6 + j3.2$ VA, que se reparten en 9.6 W del resistor y $\tfrac{1}{2}(6.4)(j1) = j3.2$ VAR del inductor: el balance cierra en las dos partes.
La tensión del resistor, $3\mathbf{I} = 6.788 + j3.394$ V, y la del inductor, $j\mathbf{I} = -1.131 + j2.263$ V, suman $5.657 + j5.657 = 8\angle 45^\circ$ V, la LTK.
Un análisis `.ac` en ngspice con $\omega = 1$ rad/s ($L = 1$ H) da $|\mathbf{I}| = 2.5298$ A, 9.6 W en el resistor y en la fuente, y una potencia del inductor del orden de $10^{-16}$ W.

??? example "Código del problema de práctica 11.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_3.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_11_3.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_3.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_3.m"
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
        --8<-- "src/course/apuntes/cap11/ejemplo_11_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_4.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_4.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_4.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 11.4, p. 464, dice que la tensión del inductor es $j10(\mathbf{I}_1 - \mathbf{I}_2) = 10.58\angle{-79.1^\circ} + 90^\circ$; debe decir $105.8\angle 10.9^\circ$ V, porque el módulo de la corriente, 10.58 A, se multiplica por los 10 Ω de la reactancia; la línea siguiente del libro ya usa 105.8 V, así que $P_3 = 0$ no cambia.

#### Problema de práctica 11.4: dos fuentes de tensión y la potencia de cada elemento

Se pide la potencia promedio que absorbe cada uno de los cinco elementos del circuito de la figura 11.6 (p. 464).
Respuesta del libro: fuente de 40 V, $-60$ W; fuente de $j20$ V, $-40$ W; resistor, 100 W; los demás, 0 W.

![Figura 11.6: fuente de 40∠0° V a la izquierda, con el + arriba; en la línea superior, un resistor de 8 Ω hasta un nodo del que baja un capacitor de −j2 Ω; desde ese nodo, un inductor de j4 Ω lleva a la fuente de 20∠90° V, a la derecha, con el + arriba.](img/cap11/fig-11-06.png)

*Planteo.*
Los fasores son de pico, como en el libro; la fuente de la derecha es $20\angle 90^\circ = j20$ V.
Sea $\mathbf{V}_a$ la tensión del nodo central (arriba del capacitor) respecto de la línea inferior: es la única incógnita.
Con la convención pasiva, cada elemento absorbe $\mathbf{S} = \tfrac{1}{2}\mathbf{V}\mathbf{I}^*$, con la corriente entrando por el terminal $+$ de su tensión; una fuente con $P < 0$ entrega potencia.

*Ecuaciones.*
La LCK en el nodo central es

$$
\frac{\mathbf{V}_a - 40}{8} + \frac{\mathbf{V}_a}{-j2} + \frac{\mathbf{V}_a - j20}{j4} = 0
$$

*Solución.*
Las admitancias suman $0.125 + j0.5 - j0.25 = 0.125 + j0.25$ S, y el segundo miembro es $40/8 + j20/(j4) = 10$ A:

$$
\mathbf{V}_a = \frac{10}{0.125 + j0.25} = 16 - j32 = 35.78\angle{-63.43^\circ}\,\text{V}
$$

Las corrientes son, la del resistor de izquierda a derecha (sale por el $+$ de la fuente de 40 V), la del inductor de izquierda a derecha (entra por el $+$ de la fuente de $j20$ V) y la del capacitor hacia abajo:

$$
\mathbf{I}_R = \frac{40 - \mathbf{V}_a}{8} = 3 + j4\,\text{A},
\qquad
\mathbf{I}_L = \frac{\mathbf{V}_a - j20}{j4} = -13 - j4\,\text{A},
\qquad
\mathbf{I}_C = \frac{\mathbf{V}_a}{-j2} = 16 + j8\,\text{A}
$$

| Elemento | Cálculo | $P$ (W) | $Q$ (VAR) |
|:--|:--|--:|--:|
| Fuente de 40 V | $-\tfrac{1}{2}(40)\,\mathbf{I}_R^*$ | −60 | 80 |
| Fuente de $j20$ V | $\tfrac{1}{2}(j20)\,\mathbf{I}_L^*$ | −40 | −130 |
| Resistor de 8 Ω | $\tfrac{1}{2}\lvert\mathbf{I}_R\rvert^2(8) = \tfrac{1}{2}(25)(8)$ | 100 | 0 |
| Inductor de $j4\,\Omega$ | $\tfrac{1}{2}\lvert\mathbf{I}_L\rvert^2(j4) = \tfrac{1}{2}(185)(j4)$ | 0 | 370 |
| Capacitor de $-j2\,\Omega$ | $\tfrac{1}{2}\lvert\mathbf{I}_C\rvert^2(-j2) = \tfrac{1}{2}(320)(-j2)$ | 0 | −320 |
| Suma | | 0 | 0 |

Las dos fuentes entregan potencia promedio, 60 W y 40 W, y el resistor la disipa toda; la columna $P$ es la respuesta del libro.

*Verificación.*
Las dos columnas suman cero: es la conservación de la potencia compleja de la sección 11.7, que el libro no calcula para este problema.
La LCK en el nodo central se cumple con las corrientes obtenidas: $\mathbf{I}_R = \mathbf{I}_L + \mathbf{I}_C$, $3 + j4 = (-13 - j4) + (16 + j8)$.
Un análisis `.ac` en ngspice con $\omega = 1$ rad/s ($C = 0.5$ F, $L = 4$ H) da $\mathbf{V}_a = 16 - j32$ V y las mismas potencias de las dos fuentes y del resistor.

??? example "Código del problema de práctica 11.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_4.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_11_4.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_4.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_4.m"
        ```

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

Se buscan los valores de $R_L$ y $X_L$ que hacen máxima (11.15); en el máximo se anulan las dos derivadas parciales.
Sea $D = (R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2$ el denominador, de modo que $P = \tfrac{1}{2}|\mathbf{V}_{\text{Th}}|^2R_L/D$.

Respecto de $X_L$ sólo varía el denominador, con $\partial D/\partial X_L = 2(X_{\text{Th}} + X_L)$:

$$
\frac{\partial P}{\partial X_L} = -\frac{|\mathbf{V}_{\text{Th}}|^2R_L(X_{\text{Th}} + X_L)}{\bigl[(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2\bigr]^2}
\tag{11.16a}
$$

que se anula con

$$
X_L = -X_{\text{Th}}
\tag{11.17}
$$

es decir, cuando la reactancia de la carga **cancela** la de la fuente y el circuito queda en resonancia.
El mismo resultado se lee en (11.15) sin derivar: $X_L$ aparece sólo en el término $(X_{\text{Th}} + X_L)^2$ del denominador, que no puede ser negativo, y $P$ es máxima cuando ese término vale cero.

Respecto de $R_L$ varían el numerador y el denominador; con la regla del cociente y $\partial D/\partial R_L = 2(R_{\text{Th}} + R_L)$,

$$
\frac{\partial P}{\partial R_L} = \frac{|\mathbf{V}_{\text{Th}}|^2\bigl[(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2 - 2R_L(R_{\text{Th}} + R_L)\bigr]}{2\bigl[(R_{\text{Th}} + R_L)^2 + (X_{\text{Th}} + X_L)^2\bigr]^2}
\tag{11.16b}
$$

La derivada se anula cuando el corchete del numerador vale cero.
Como $(R_{\text{Th}} + R_L)^2 - 2R_L(R_{\text{Th}} + R_L) = (R_{\text{Th}} + R_L)(R_{\text{Th}} - R_L) = R_{\text{Th}}^2 - R_L^2$, la condición es $R_L^2 = R_{\text{Th}}^2 + (X_{\text{Th}} + X_L)^2$:

$$
R_L = \sqrt{R_{\text{Th}}^2 + (X_{\text{Th}} + X_L)^2}
\tag{11.18}
$$

y, con (11.17), $R_L = R_{\text{Th}}$.
El punto es un máximo y no un mínimo: $P$ es positiva para toda $R_L > 0$ y tiende a cero tanto si $R_L \to 0$ (circula corriente, pero no hay resistencia de carga en la que se disipe) como si $R_L \to \infty$ (no circula corriente), de modo que el único punto estacionario intermedio es el de mayor potencia.
Las dos condiciones juntas son el **teorema de la máxima transferencia de potencia promedio**:

$$
\mathbf{Z}_L = R_{\text{Th}} - jX_{\text{Th}} = \mathbf{Z}_{\text{Th}}^*
\tag{11.19}
$$

La carga debe ser la conjugada de la impedancia de Thevenin; se dice entonces que está **adaptada** (el libro dice «equilibrada») a la fuente.
Al reemplazar $R_L = R_{\text{Th}}$ y $X_L = -X_{\text{Th}}$ en (11.15), el denominador se reduce a $(2R_{\text{Th}})^2$ y la potencia máxima es

$$
P_{\text{máx}} = \frac{|\mathbf{V}_{\text{Th}}|^2R_{\text{Th}}/2}{4R_{\text{Th}}^2} = \frac{|\mathbf{V}_{\text{Th}}|^2}{8R_{\text{Th}}}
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

Esa potencia resulta de (11.15) con $X_L = 0$ y $R_L = |\mathbf{Z}_{\text{Th}}|$.
El denominador es $R_{\text{Th}}^2 + 2R_{\text{Th}}R_L + R_L^2 + X_{\text{Th}}^2 = 2R_L^2 + 2R_{\text{Th}}R_L$, porque $R_{\text{Th}}^2 + X_{\text{Th}}^2 = R_L^2$, y

$$
P = \frac{|\mathbf{V}_{\text{Th}}|^2R_L/2}{2R_L(R_L + R_{\text{Th}})} = \frac{|\mathbf{V}_{\text{Th}}|^2}{4\bigl(|\mathbf{Z}_{\text{Th}}| + R_{\text{Th}}\bigr)}
$$

El libro no escribe esta expresión; se obtiene de (11.15) y (11.21).
Como $|\mathbf{Z}_{\text{Th}}| \ge R_{\text{Th}}$, el denominador es mayor o igual que $8R_{\text{Th}}$: esta potencia nunca supera la de (11.20), y las dos coinciden sólo si $X_{\text{Th}} = 0$.

!!! warning "Las redes de potencia no trabajan adaptadas"
    Con la carga adaptada, la carga recibe la misma potencia que se disipa en $R_{\text{Th}}$: el rendimiento es a lo sumo del 50 %, y en el circuito real puede ser menor (en el ejemplo siguiente, la fuente entrega 7.77 W para que la carga reciba 2.37 W).
    Eso es aceptable en comunicaciones, donde la señal es débil y lo que importa es aprovecharla (una antena, un amplificador, problemas 11.86 y 11.95), pero no en una red eléctrica, donde lo que importa es el rendimiento: allí la impedancia de la carga es decenas de veces mayor que la de la red que la alimenta, y las pérdidas son unos pocos por ciento.
    La idea sí reaparece en las redes como **límite**: la potencia que una línea puede transportar tiene un máximo (sección 11.6), y operar cerca de él es operar cerca de la pérdida de estabilidad.

### Ejemplo 11.5 del libro: la carga que extrae la máxima potencia

Se busca la impedancia de carga que toma la máxima potencia promedio del circuito de la figura 11.8, y esa potencia (p. 466).

![Figura 11.8: fuente de 10∠0° V a la izquierda; resistor serie de 4 Ω hacia un nodo del que baja una rama de 8 Ω en serie con −j6 Ω; desde ese nodo, un inductor de j5 Ω en serie lleva a la carga ZL, a la derecha.](img/cap11/fig-11-08.png)

*Equivalente de Thevenin.*
Con la fuente pasivada, desde la carga se ve $j5\,\Omega$ en serie con el paralelo de 4 Ω y $8 - j6\,\Omega$.
El paralelo se reduce multiplicando numerador y denominador por el conjugado del denominador, con $12^2 + 6^2 = 180$: $4(8 - j6)(12 + j6)/180 = (528 - j96)/180 = 2.933 - j0.533\,\Omega$.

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
        --8<-- "src/course/apuntes/cap11/ejemplo_11_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_5.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_5.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_5.m"
        ```

#### Problema de práctica 11.5: la carga adaptada en un circuito con una fuente de corriente

En el circuito de la figura 11.10 se piden la impedancia de carga $\mathbf{Z}_L$ que absorbe la máxima potencia promedio y esa potencia (p. 466).
Respuesta del libro: $\mathbf{Z}_L = 3.415 - j0.7317\,\Omega$ y 1.429 W.

![Figura 11.10: a la izquierda, un resistor de 8 Ω vertical; de su extremo superior, un capacitor de −j4 Ω en la línea superior lleva a un nodo al que entra desde abajo una fuente de corriente de 2 A, con la flecha hacia arriba; de ese nodo, un inductor de j10 Ω lleva a otro del que bajan un resistor de 5 Ω y, a la derecha, la carga ZL.](img/cap11/fig-11-10.png)

*Planteo.*
La fuente de 2 A es de pico.
Se llaman b al nodo de la fuente de corriente y c al de la carga, y la línea inferior es la referencia.
Todo lo que no es la carga se reemplaza por su equivalente de Thevenin en c; la carga óptima es la conjugada de $\mathbf{Z}_{\text{Th}}$, por (11.19), y la potencia máxima la da (11.20).

*Ecuaciones.*
Con la fuente de corriente abierta, desde c se ven en paralelo el resistor de 5 Ω y la rama serie $j10 - j4 + 8\,\Omega$.
Sin carga, la fuente ve en b las dos ramas en paralelo, $8 - j4\,\Omega$ y $j10 + 5\,\Omega$, y la tensión de Thevenin es la del resistor de 5 Ω, por divisor de tensión:

$$
\mathbf{Z}_{\text{Th}} = 5 \parallel (8 + j6),
\qquad
\mathbf{V}_{\text{Th}} = 2\,\bigl[(8 - j4) \parallel (5 + j10)\bigr]\,\frac{5}{5 + j10}
$$

$$
\mathbf{Z}_L = \mathbf{Z}_{\text{Th}}^*,
\qquad
P_{\text{máx}} = \frac{|\mathbf{V}_{\text{Th}}|^2}{8R_{\text{Th}}}
$$

*Solución.*

$$
\mathbf{Z}_{\text{Th}} = \frac{5(8 + j6)}{13 + j6} = \frac{700 + j150}{205} = 3.4146 + j0.7317\,\Omega
$$

En b, $(8 - j4) \parallel (5 + j10) = 6.8293 + j1.4634\,\Omega$, de modo que $\mathbf{V}_b = 13.659 + j2.927$ V y

$$
\mathbf{V}_{\text{Th}} = (13.659 + j2.927)\,\frac{5}{5 + j10} = 3.9024 - j4.8780 = 6.2470\angle{-51.34^\circ}\,\text{V}
$$

$$
\mathbf{Z}_L = 3.415 - j0.7317\,\Omega,
\qquad
P_{\text{máx}} = \frac{39.024}{8 \cdot 3.4146} = 1.4286\,\text{W}
$$

La carga es capacitiva, para cancelar la reactancia inductiva que se ve desde c.

*Verificación.*
Las ecuaciones nodales del circuito completo, con la carga conectada en c (nodos a, b y c), dan una tensión en c tal que $\tfrac{1}{2}|\mathbf{V}_c/\mathbf{Z}_L|^2R_L = 1.4286$ W, la misma potencia.
En ngspice, con $\omega = 1$ rad/s y la carga formada por $140/41 = 3.4146\,\Omega$ en serie con un capacitor de $41/30$ F ($-j0.7317\,\Omega$), la potencia del resistor de carga es 1.4286 W.

??? example "Código del problema de práctica 11.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_5.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_11_5.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_5.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_5.m"
        ```

### Ejemplo 11.6 del libro: la carga resistiva que recibe la máxima potencia

En el circuito de la figura 11.11 la carga sólo puede ser un resistor $R_L$; se piden el valor que absorbe la máxima potencia promedio y esa potencia (p. 467).

![Figura 11.11: fuente de 150∠30° V a la izquierda, con el + arriba; en la línea superior, un resistor de 40 Ω y un capacitor de −j30 Ω en serie llevan a un nodo del que bajan, en paralelo, un inductor de j20 Ω y la carga resistiva RL, a la derecha.](img/cap11/fig-11-11.png)

*Planteo.*
Los fasores son de pico.
La carga está en paralelo con el inductor de $j20\,\Omega$, y la fuente de $150\angle 30^\circ$ V llega a ese nodo por la rama serie de 40 Ω y $-j30\,\Omega$.
Todo lo que no es la carga se reemplaza por su equivalente de Thevenin en los terminales de $R_L$.
Como la carga no tiene reactancia con la que cancelar $X_{\text{Th}}$, no se aplica (11.19) sino (11.21): $R_L = |\mathbf{Z}_{\text{Th}}|$.

*Ecuaciones.*
Con la fuente pasivada (en cortocircuito), desde los terminales de la carga se ven en paralelo la rama serie y el inductor; sin carga, la tensión de esos terminales es la del inductor, por divisor de tensión:

$$
\mathbf{Z}_{\text{Th}} = \frac{j20(40 - j30)}{j20 + 40 - j30},
\qquad
\mathbf{V}_{\text{Th}} = \frac{j20}{j20 + 40 - j30}\,(150\angle 30^\circ)
$$

$$
R_L = |\mathbf{Z}_{\text{Th}}|,
\qquad
\mathbf{I} = \frac{\mathbf{V}_{\text{Th}}}{\mathbf{Z}_{\text{Th}} + R_L},
\qquad
P = \tfrac{1}{2}|\mathbf{I}|^2R_L
$$

*Solución.*
El denominador común es $40 - j10\,\Omega$, con $40^2 + 10^2 = 1700$, y $j20(40 - j30) = 600 + j800$:

$$
\mathbf{Z}_{\text{Th}} = \frac{(600 + j800)(40 + j10)}{1700} = \frac{16\,000 + j38\,000}{1700} = 9.412 + j22.35\,\Omega
$$

$$
\mathbf{V}_{\text{Th}} = \frac{j20(40 + j10)}{1700}\,(150\angle 30^\circ) = (0.4851\angle 104.036^\circ)(150\angle 30^\circ) = 72.76\angle 134.036^\circ\,\text{V}
$$

$$
R_L = \sqrt{9.412^2 + 22.35^2} = 24.25\,\Omega
$$

$$
\mathbf{I} = \frac{72.76\angle 134.036^\circ}{33.66 + j22.35} = \frac{72.76\angle 134.036^\circ}{40.41\angle 33.583^\circ} = 1.8005\angle 100.45^\circ\,\text{A}
$$

$$
P = \tfrac{1}{2}(1.8005)^2(24.25) = 39.31\,\text{W}
$$

El libro redondea el ángulo de $\mathbf{V}_{\text{Th}}$ a 134° y la corriente a 1.8 A, y escribe $1.8\angle 100.42^\circ$ A y 39.29 W.

*Verificación.*
La expresión cerrada de la subsección «Carga puramente resistiva» da $P = |\mathbf{V}_{\text{Th}}|^2/[4(|\mathbf{Z}_{\text{Th}}| + R_{\text{Th}})] = 5294.1/[4(24.254 + 9.412)] = 39.31$ W.
Al evaluar (11.15) con otros resistores se obtienen 38.79 W con 20 Ω y 38.68 W con 30 Ω, menos que con 24.25 Ω a ambos lados; una maximización numérica (SciPy) da $R_L = 24.254\,\Omega$ y 39.314 W.
En el circuito original, sin el equivalente de Thevenin, la LCK en el nodo de la carga da $\mathbf{V}_L = 43.669\angle 100.45^\circ$ V, igual a $R_L\mathbf{I}$, y $\tfrac{1}{2}|\mathbf{V}_L|^2/R_L = \tfrac{1}{2}(43.669)^2/24.254 = 39.31$ W.
La fuente entrega 199.50 W, de los que 160.19 W se disipan en el resistor de 40 Ω: a la carga llega el 19.7 %.
Una carga conjugada, $9.412 - j22.35\,\Omega$, recibiría $|\mathbf{V}_{\text{Th}}|^2/(8R_{\text{Th}}) = 70.31$ W: la restricción de carga resistiva reduce un 44 % la potencia disponible.

??? example "Código del ejemplo 11.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/ejemplo_11_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_6.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_6.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_6.m"
        ```

#### Problema de práctica 11.6: la carga resistiva en paralelo con un resistor y un capacitor

En el circuito de la figura 11.12 la resistencia $R_L$ se ajusta hasta que absorbe la máxima potencia promedio; se piden $R_L$ y esa potencia (p. 467).
Respuesta del libro: $R_L = 30\,\Omega$ y 6.863 W.

![Figura 11.12: fuente de 120∠60° V a la izquierda, con el + arriba; en la línea superior, un resistor de 80 Ω y un inductor de j60 Ω en serie llevan a un nodo del que bajan, en paralelo, un resistor de 90 Ω, un capacitor de −j30 Ω y la carga resistiva RL, a la derecha.](img/cap11/fig-11-12.png)

*Planteo.*
Los fasores son de pico.
La carga sólo puede ser un resistor, de modo que se aplica (11.21), $R_L = |\mathbf{Z}_{\text{Th}}|$, con el equivalente de Thevenin en los terminales de $R_L$.
Con la fuente en corto, desde la carga se ven en paralelo la rama serie de $80 + j60\,\Omega$, el resistor de 90 Ω y el capacitor; sin carga, la tensión de Thevenin es la del paralelo de 90 Ω y $-j30\,\Omega$, por divisor de tensión.

*Ecuaciones.*

$$
\mathbf{Z}_p = 90 \parallel (-j30),
\qquad
\mathbf{Z}_{\text{Th}} = (80 + j60) \parallel \mathbf{Z}_p,
\qquad
\mathbf{V}_{\text{Th}} = \frac{\mathbf{Z}_p}{80 + j60 + \mathbf{Z}_p}\,(120\angle 60^\circ)
$$

$$
R_L = |\mathbf{Z}_{\text{Th}}|,
\qquad
P = \tfrac{1}{2}\left|\frac{\mathbf{V}_{\text{Th}}}{\mathbf{Z}_{\text{Th}} + R_L}\right|^2R_L
$$

*Solución.*
$\mathbf{Z}_p = -j2700/(90 - j30) = 9 - j27\,\Omega$, y con $80 + j60 + \mathbf{Z}_p = 89 + j33\,\Omega$:

$$
\mathbf{Z}_{\text{Th}} = \frac{(80 + j60)(9 - j27)}{89 + j33} = \frac{2340 - j1620}{89 + j33} = 17.181 - j24.573\,\Omega
$$

$$
\mathbf{V}_{\text{Th}} = \frac{9 - j27}{89 + j33}\,(120\angle 60^\circ) = (0.29983\angle{-91.91^\circ})(120\angle 60^\circ) = 35.980\angle{-31.91^\circ}\,\text{V}
$$

$$
R_L = \sqrt{17.181^2 + 24.573^2} = 29.983\,\Omega
$$

$$
\mathbf{I} = \frac{35.980\angle{-31.91^\circ}}{47.164 - j24.573} = \frac{35.980\angle{-31.91^\circ}}{53.182\angle{-27.52^\circ}} = 0.67655\angle{-4.39^\circ}\,\text{A},
\qquad
P = \tfrac{1}{2}(0.67655)^2(29.983) = 6.862\,\text{W}
$$

El libro redondea $R_L$ a 30 Ω y escribe 6.863 W; la diferencia está en la última cifra (con 30 Ω la potencia también es 6.862 W, porque el máximo es plano).

*Verificación.*
La expresión cerrada de la subsección «Carga puramente resistiva» da $|\mathbf{V}_{\text{Th}}|^2/[4(|\mathbf{Z}_{\text{Th}}| + R_{\text{Th}})] = 1294.56/[4(29.983 + 17.181)] = 6.862$ W.
Con un resistor un 10 % menor o mayor que el óptimo la potencia baja a 6.838 W y 6.842 W.
En ngspice ($\omega = 1$ rad/s, $L = 60$ H, $C = 1/30$ F, $R_L = 29.983\,\Omega$), $\tfrac{1}{2}|\mathbf{V}_L|^2/R_L = 6.862$ W.

??? example "Código del problema de práctica 11.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_11_6.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_6.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_6.m"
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

Para $i(t) = I_m\cos\omega t$ se aplica (11.27) en sus tres pasos.
El cuadrado es $i^2 = I_m^2\cos^2\omega t = \tfrac{1}{2}I_m^2(1 + \cos 2\omega t)$.
Su promedio sobre un período es

$$
\frac{1}{T}\int_0^T \tfrac{1}{2}I_m^2(1 + \cos 2\omega t)\,dt = \tfrac{1}{2}I_m^2 + \tfrac{1}{2}I_m^2\,\frac{1}{T}\int_0^T \cos 2\omega t\,dt = \tfrac{1}{2}I_m^2
$$

porque el coseno de frecuencia $2\omega$ completa dos ciclos en $T$ y promedia cero, como en (11.7).
La raíz de ese promedio es el valor eficaz:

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

La misma definición, aplicada a otras formas de onda de valor máximo $X_m$, da factores distintos:

| Forma de onda | Valor eficaz | Origen |
|:--|:--|:--|
| Constante $X_m$ | $X_m$ | el promedio del cuadrado es $X_m^2$ |
| Senoide | $X_m/\sqrt{2} = 0.707X_m$ | (11.28) |
| Senoide rectificada en onda completa | $X_m/\sqrt{2}$ | su cuadrado es el de la senoide |
| Senoide rectificada en media onda | $X_m/2$ | ejemplo 11.8 |
| Rampa de 0 a $X_m$ (diente de sierra) | $X_m/\sqrt{3} = 0.577X_m$ | $\tfrac{1}{T}\int_0^T (X_mt/T)^2\,dt = X_m^2/3$; primer tramo del ejemplo 11.7 |

El valor eficaz es menor o igual que el máximo, y tanto menor cuanto más tiempo pasa la señal lejos de su máximo.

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
Ésta es la herramienta del problema 11.37 y de las corrientes con armónicos del ejemplo propio 11.3.

### Ejemplo 11.7 del libro: valor eficaz de una rampa y un escalón

Se piden el valor eficaz de la corriente de la figura 11.14 y la potencia promedio que disipa en un resistor de 2 Ω (p. 469).

![Figura 11.14: la corriente i(t) en función de t, de período 4 s: sube en línea recta de 0 a 10 A entre t = 0 y t = 2 s, salta a −10 A y se queda ahí hasta t = 4 s, y se repite (rampas de 4 a 6 y de 8 a 10 s).](img/cap11/fig-11-14.png)

*Planteo.*
La onda no es senoidal, de modo que no se aplica el factor $1/\sqrt{2}$ sino la definición (11.24).
El período es $T = 4$ s y la onda tiene una expresión distinta en cada mitad, por lo que la integral del cuadrado se parte en dos tramos:

$$
i(t) =
\begin{cases}
5t\ \text{A}, & 0 < t < 2\ \text{s} \\
-10\ \text{A}, & 2 < t < 4\ \text{s}
\end{cases}
$$

La pendiente de la rampa es $10\,\text{A}/2\,\text{s} = 5$ A/s.

*Ecuaciones.*

$$
I_{\text{rms}}^2 = \frac{1}{4}\left[\int_0^2 (5t)^2\,dt + \int_2^4 (-10)^2\,dt\right],
\qquad
P = I_{\text{rms}}^2R
$$

*Solución.*

$$
\int_0^2 25t^2\,dt = 25\,\frac{t^3}{3}\bigg|_0^2 = \frac{200}{3} = 66.67\,\text{A}^2\,\text{s},
\qquad
\int_2^4 100\,dt = 200\,\text{A}^2\,\text{s}
$$

$$
I_{\text{rms}}^2 = \frac{66.67 + 200}{4} = 66.67\,\text{A}^2,
\qquad
I_{\text{rms}} = \sqrt{66.67} = 8.165\,\text{A}
$$

$$
P = 66.67 \cdot 2 = 133.3\,\text{W}
$$

El signo del segundo tramo no interviene, porque la corriente se eleva al cuadrado.
El tramo constante dura lo mismo que la rampa y aporta tres veces más que ella al promedio del cuadrado.

*Verificación.*
Cada tramo ocupa la mitad del período, de modo que $I_{\text{rms}}^2$ es el promedio de los valores cuadráticos medios de los dos tramos.
El de una rampa de 0 a 10 A es $10^2/3 = 33.33\,\text{A}^2$ y el de la constante, $10^2 = 100\,\text{A}^2$: $\tfrac{1}{2}(33.33) + \tfrac{1}{2}(100) = 66.67\,\text{A}^2$.
Una integración numérica (regla del trapecio, NumPy) da 8.16497 A.
El valor medio de la onda es $(10 - 20)/4 = -2.5$ A, distinto del eficaz: una corriente continua de 2.5 A disiparía en el resistor $2.5^2 \cdot 2 = 12.5$ W y no 133.3 W.

??? example "Código del ejemplo 11.7"

    === "Python"

        ```python title="ejemplo_11_7.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_7.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_7.m"
        ```

#### Problema de práctica 11.7: valor eficaz de una onda triangular

Se piden el valor eficaz de la corriente de la figura 11.15 y la potencia promedio que disipa en un resistor de 9 Ω (p. 469).
Respuesta del libro: 2.309 A y 48 W.

![Figura 11.15: la corriente i(t) en función de t, una onda triangular de 4 A de pico: sube en línea recta de 0 a 4 A entre t = 0 y t = 1 s, baja a 0 en t = 2 s y se repite (picos en t = 1, 3 y 5 s).](img/cap11/fig-11-15.png)

*Planteo.*
La onda no es senoidal: se aplica la definición (11.24).
El período es $T = 2$ s; en el primer segundo $i = 4t$ A y en el segundo $i = 4(2 - t)$ A.
Los dos tramos son simétricos y aportan lo mismo a la integral del cuadrado.

*Ecuaciones.*

$$
I_{\text{rms}}^2 = \frac{1}{2}\left[\int_0^1 (4t)^2\,dt + \int_1^2 16(2 - t)^2\,dt\right],
\qquad
P = I_{\text{rms}}^2R
$$

*Solución.*

$$
\int_0^1 16t^2\,dt = \frac{16}{3}\,\text{A}^2\,\text{s},
\qquad
I_{\text{rms}}^2 = \frac{1}{2}\left(\frac{16}{3} + \frac{16}{3}\right) = \frac{16}{3} = 5.333\,\text{A}^2,
\qquad
I_{\text{rms}} = \frac{4}{\sqrt{3}} = 2.309\,\text{A}
$$

$$
P = \frac{16}{3} \cdot 9 = 48\,\text{W}
$$

*Verificación.*
Una onda triangular es una sucesión de rampas de 0 al pico y del pico a 0, y cada una tiene el valor eficaz de la tabla de la subsección «El rms de una senoide», $X_m/\sqrt{3} = 4/\sqrt{3}$: el valor eficaz no depende de que la rampa suba o baje.
Una senoide de 4 A de pico tendría 2.828 A eficaces, más que la triangular, porque pasa más tiempo cerca de su máximo.

??? example "Código del problema de práctica 11.7"

    === "Python"

        ```python title="problema_de_practica_11_7.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_7.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_7.m"
        ```

### Ejemplo 11.8 del libro: valor eficaz de una senoide rectificada en media onda

La tensión de la figura 11.16 es una senoide de 10 V de pico rectificada en media onda; se piden su valor eficaz y la potencia promedio que disipa en un resistor de 10 Ω (p. 470).

![Figura 11.16: la tensión v(t) rectificada en media onda: arcos de senoide de 10 V de pico entre 0 y π y entre 2π y 3π, y cero en los semiperíodos intermedios.](img/cap11/fig-11-16.png)

*Planteo.*
El período es $T = 2\pi$ (el eje de la figura está en radianes): durante la primera mitad la tensión sigue a $10\operatorname{sen}t$ y durante la segunda vale cero.

$$
v(t) =
\begin{cases}
10\operatorname{sen}t\ \text{V}, & 0 < t < \pi \\
0, & \pi < t < 2\pi
\end{cases}
$$

La onda proviene de una senoide, pero ya no lo es, y corresponde aplicar la definición (11.25).

*Ecuaciones.*

$$
V_{\text{rms}}^2 = \frac{1}{2\pi}\left[\int_0^{\pi} (10\operatorname{sen}t)^2\,dt + \int_{\pi}^{2\pi} 0^2\,dt\right],
\qquad
P = \frac{V_{\text{rms}}^2}{R}
$$

*Solución.*
Con $\operatorname{sen}^2t = \tfrac{1}{2}(1 - \cos 2t)$,

$$
\int_0^{\pi} 100\operatorname{sen}^2t\,dt = 50\left(t - \frac{\operatorname{sen}2t}{2}\right)\bigg|_0^{\pi} = 50\pi
$$

$$
V_{\text{rms}}^2 = \frac{50\pi}{2\pi} = 25\,\text{V}^2,
\qquad
V_{\text{rms}} = 5\,\text{V},
\qquad
P = \frac{25}{10} = 2.5\,\text{W}
$$

El valor eficaz es la mitad del pico, y no $10/\sqrt{2} = 7.07$ V.

*Verificación.*
La senoide completa de 10 V de pico tiene $V_{\text{rms}}^2 = 10^2/2 = 50\,\text{V}^2$.
La rectificación en media onda anula uno de cada dos semiciclos, que aportan lo mismo al promedio del cuadrado, y deja la mitad: $25\,\text{V}^2$.
La potencia también baja a la mitad: la senoide completa disiparía $50/10 = 5$ W en el mismo resistor.
Una integración numérica (SciPy) da $\int_0^{\pi}100\operatorname{sen}^2t\,dt = 157.08 = 50\pi$.
El valor medio de la onda es $10/\pi = 3.183$ V, que tampoco coincide con el eficaz.

??? example "Código del ejemplo 11.8"

    === "Python"

        ```python title="ejemplo_11_8.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_8.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_8.m"
        ```

#### Problema de práctica 11.8: valor eficaz de una senoide rectificada en onda completa

La tensión de la figura 11.17 es una senoide de 8 V de pico rectificada en onda completa; se piden su valor eficaz y la potencia promedio que disipa en un resistor de 6 Ω (p. 470).
Respuesta del libro: 5.657 V y 5.334 W.

![Figura 11.17: la tensión v(t) rectificada en onda completa: arcos de senoide de 8 V de pico entre 0 y π, entre π y 2π y entre 2π y 3π, todos positivos.](img/cap11/fig-11-17.png)

*Planteo.*
El período de la onda rectificada es $T = \pi$ (el eje está en radianes), y en él $v(t) = 8\operatorname{sen}t$ V.
Se aplica la definición (11.25) a un período.

*Ecuaciones.*

$$
V_{\text{rms}}^2 = \frac{1}{\pi}\int_0^{\pi} (8\operatorname{sen}t)^2\,dt,
\qquad
P = \frac{V_{\text{rms}}^2}{R}
$$

*Solución.*
Con $\operatorname{sen}^2t = \tfrac{1}{2}(1 - \cos 2t)$, $\int_0^{\pi} 64\operatorname{sen}^2t\,dt = 32\pi$:

$$
V_{\text{rms}}^2 = \frac{32\pi}{\pi} = 32\,\text{V}^2,
\qquad
V_{\text{rms}} = \sqrt{32} = 5.657\,\text{V},
\qquad
P = \frac{32}{6} = 5.333\,\text{W}
$$

El libro escribe 5.334 W, que resulta de elevar al cuadrado el valor redondeado 5.657 V; la diferencia está en la última cifra.

*Verificación.*
La rectificación cambia el signo de los semiciclos negativos, pero el cuadrado no distingue el signo: el valor eficaz es el de la senoide sin rectificar, $8/\sqrt{2} = 5.657$ V, como indica la tabla de la subsección «El rms de una senoide».
Respecto de la media onda del ejemplo 11.8, la onda completa duplica el promedio del cuadrado, y la potencia también.
Una integración numérica por la regla del trapecio (doscientos mil intervalos, NumPy) da 5.65685 V.

??? example "Código del problema de práctica 11.8"

    === "Python"

        ```python title="problema_de_practica_11_8.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_8.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_8.m"
        ```

### Ejemplo propio 11.3: el valor eficaz de una corriente con armónicos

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

*Planteo.*
La tensión sólo tiene fundamental, y la corriente, componentes de cuatro frecuencias distintas, dadas por sus valores eficaces.
El valor eficaz de la corriente es la suma en cuadratura de la subsección anterior; la potencia promedio sólo recibe aportes de los productos de componentes de la misma frecuencia, y la potencia aparente y el factor de potencia se calculan con las definiciones de la sección 11.5.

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

??? example "Código del ejemplo propio 11.3"

    === "Python"

        ```python title="propio_11_3.py"
        --8<-- "src/course/apuntes/cap11/propio_11_3.py"
        ```

    === "Octave"

        ```matlab title="propio_11_3.m"
        --8<-- "src/course/apuntes/cap11/propio_11_3.m"
        ```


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

### El factor de potencia y la corriente

De (11.34), la corriente eficaz que necesita una carga para absorber una potencia $P$ a la tensión $V_{\text{rms}}$ es

$$
I_{\text{rms}} = \frac{P}{V_{\text{rms}}\,\text{fp}}
$$

inversamente proporcional al factor de potencia.
Las pérdidas en los conductores que la alimentan, $I_{\text{rms}}^2R$, crecen como $1/\text{fp}^2$.
Como ilustración, para una carga de 10 kW a 230 V eficaces (valores elegidos para la tabla):

| fp | $I_{\text{rms}}$ (A) | $S$ (kVA) | Pérdidas respecto de fp 1 |
|:--|--:|--:|--:|
| 1 | 43.48 | 10.00 | 1.00 |
| 0.9 | 48.31 | 11.11 | 1.23 |
| 0.8 | 54.35 | 12.50 | 1.56 |
| 0.7 | 62.11 | 14.29 | 2.04 |
| 0.5 | 86.96 | 20.00 | 4.00 |

Con fp 0.5 la misma potencia útil requiere el doble de corriente y cuadruplica las pérdidas de la línea.
Es el motivo de la corrección del factor de potencia de la sección 11.8 y de los recargos de las tarifas de la sección 11.9.2.

### Ejemplo 11.9 del libro: potencia aparente, factor de potencia y elementos de una carga

Una carga en serie toma $i(t) = 4\cos(100\pi t + 10^\circ)$ A con la tensión $v(t) = 120\cos(100\pi t - 20^\circ)$ V; se piden la potencia aparente, el factor de potencia y los elementos que forman la carga (p. 472).

![Esquema propio del ejemplo 11.9, que el libro no dibuja: la fuente v = 120 cos(100πt − 20°) V, con el + arriba, alimenta la carga en serie que resulta del ejemplo, un resistor R = 25.98 Ω y un capacitor C = 212.2 µF que bajan por la derecha; la corriente i = 4 cos(100πt + 10°) A sale por el + de la fuente.](img/cap11/esquema-ejemplo-11-9.png)

*Planteo.*
Los datos son amplitudes: $V_m = 120$ V e $I_m = 4$ A, con $\theta_v = -20^\circ$, $\theta_i = 10^\circ$ y $\omega = 100\pi$ rad/s (50 Hz).
La potencia aparente usa los valores eficaces, $V_m/\sqrt{2}$ e $I_m/\sqrt{2}$.
La corriente adelanta a la tensión ($\theta_i > \theta_v$), lo que anticipa una carga capacitiva: los elementos en serie son un resistor y un capacitor, y sus valores resultan de las partes real e imaginaria de $\mathbf{Z} = \mathbf{V}/\mathbf{I}$.

*Ecuaciones.*

$$
S = V_{\text{rms}}I_{\text{rms}},
\qquad
\text{fp} = \cos(\theta_v - \theta_i),
\qquad
\mathbf{Z} = \frac{\mathbf{V}}{\mathbf{I}} = R - j\,\frac{1}{\omega C}
$$

*Solución.*

$$
S = \frac{120}{\sqrt{2}} \cdot \frac{4}{\sqrt{2}} = \frac{480}{2} = 240\,\text{VA}
$$

$$
\text{fp} = \cos(-20^\circ - 10^\circ) = \cos(-30^\circ) = 0.866\ \text{adelantado}
$$

$$
\mathbf{Z} = \frac{120\angle{-20^\circ}}{4\angle 10^\circ} = 30\angle{-30^\circ} = 25.98 - j15\,\Omega
$$

La parte real es el resistor, $R = 25.98\,\Omega$; la parte imaginaria, negativa, es la reactancia de un capacitor, $1/(\omega C) = 15\,\Omega$:

$$
C = \frac{1}{15\omega} = \frac{1}{15 \cdot 100\pi} = 212.2\,\mu\text{F}
$$

El ángulo de la impedancia, $-30^\circ$, es el del factor de potencia, como indica (11.37).

*Verificación.*
La potencia promedio es $P = S\,\text{fp} = 240 \cdot 0.866 = 207.8$ W, y coincide con la del resistor: $I_{\text{rms}}^2R = (4/\sqrt{2})^2(25.98) = 8 \cdot 25.98 = 207.8$ W.
En el dominio del tiempo, las amplitudes de las tensiones del resistor y del capacitor son $25.98 \cdot 4 = 103.9$ V y $15 \cdot 4 = 60$ V; como están en cuadratura, su suma tiene amplitud $\sqrt{103.9^2 + 60^2} = 120$ V, la de la tensión aplicada.

??? example "Código del ejemplo 11.9"

    === "Python"

        ```python title="ejemplo_11_9.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_9.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_9.m"
        ```

#### Problema de práctica 11.9: factor de potencia y potencia aparente de una impedancia

Se aplica $v(t) = 150\cos(377t + 10^\circ)$ V a una carga de impedancia $\mathbf{Z} = 60 + j40\,\Omega$; se piden su factor de potencia y su potencia aparente (p. 472).
Respuesta del libro: 0.832 atrasado y 156 VA.

*Planteo.*
El factor de potencia es el coseno del ángulo de la impedancia, por (11.37), y es atrasado porque la reactancia es positiva (inductiva).
La amplitud de la tensión es 150 V; la potencia aparente usa los valores eficaces, con $I_{\text{rms}} = V_{\text{rms}}/|\mathbf{Z}|$.

*Ecuaciones.*

$$
\text{fp} = \cos\theta_Z = \frac{R}{|\mathbf{Z}|},
\qquad
S = V_{\text{rms}}I_{\text{rms}} = \frac{V_{\text{rms}}^2}{|\mathbf{Z}|}
$$

*Solución.*
$|\mathbf{Z}| = \sqrt{60^2 + 40^2} = 72.111\,\Omega$ y $\theta_Z = \tan^{-1}(40/60) = 33.69^\circ$:

$$
\text{fp} = \frac{60}{72.111} = 0.8321\ \text{atrasado}
$$

$$
V_{\text{rms}} = \frac{150}{\sqrt{2}} = 106.07\,\text{V},
\qquad
I_{\text{rms}} = \frac{106.07}{72.111} = 1.4709\,\text{A},
\qquad
S = 106.07 \cdot 1.4709 = 156.0\,\text{VA}
$$

*Verificación.*
Con los fasores de pico, $\mathbf{I} = 150\angle 10^\circ/(72.111\angle 33.69^\circ) = 2.0801\angle{-23.69^\circ}$ A y $\tfrac{1}{2}\mathbf{V}\mathbf{I}^* = 156.0\angle 33.69^\circ = 129.8 + j86.54$ VA: el módulo es la potencia aparente y el ángulo, el de la impedancia.
La parte real coincide con $\tfrac{1}{2}|\mathbf{I}|^2R = \tfrac{1}{2}(2.0801)^2(60) = 129.8$ W, y $129.8/156.0 = 0.832$ es el factor de potencia.
La fase de la tensión no interviene en ninguno de los dos resultados.

??? example "Código del problema de práctica 11.9"

    === "Python"

        ```python title="problema_de_practica_11_9.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_9.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_9.m"
        ```

### Ejemplo 11.10 del libro: factor de potencia visto desde la fuente

Se piden el factor de potencia del circuito de la figura 11.18, visto desde la fuente de 30 V eficaces, y la potencia promedio que la fuente entrega (p. 472).

![Figura 11.18: fuente de 30∠0° V rms a la izquierda, con el + arriba; un resistor de 6 Ω en la línea superior lleva a un nodo del que bajan, en paralelo, un capacitor de −j2 Ω y un resistor de 4 Ω.](img/cap11/fig-11-18.png)

*Planteo.*
El factor de potencia que ve la fuente es el coseno del ángulo de la impedancia total conectada a sus terminales.
Esa impedancia es el resistor de 6 Ω en serie con el paralelo del resistor de 4 Ω y el capacitor de $-j2\,\Omega$.
La fuente está dada en valor eficaz, de modo que la potencia se calcula sin el factor $\tfrac{1}{2}$.

*Ecuaciones.*

$$
\mathbf{Z} = 6 + \frac{4(-j2)}{4 - j2},
\qquad
\text{fp} = \cos(\angle\mathbf{Z})
$$

$$
I_{\text{rms}} = \frac{V_{\text{rms}}}{|\mathbf{Z}|},
\qquad
P = V_{\text{rms}}I_{\text{rms}}\,\text{fp}
$$

*Solución.*
El paralelo se reduce multiplicando por el conjugado del denominador, con $4^2 + 2^2 = 20$:

$$
\frac{-j8}{4 - j2} = \frac{-j8(4 + j2)}{20} = \frac{16 - j32}{20} = 0.8 - j1.6\,\Omega
$$

$$
\mathbf{Z} = 6.8 - j1.6 = 6.986\angle{-13.24^\circ}\,\Omega
$$

$$
\text{fp} = \cos(-13.24^\circ) = 0.9734\ \text{adelantado}
$$

porque la impedancia es capacitiva.

$$
I_{\text{rms}} = \frac{30}{6.986} = 4.294\,\text{A},
\qquad
P = (30)(4.294)(0.9734) = 125.4\,\text{W}
$$

(el libro redondea $|\mathbf{Z}|$ a 7 Ω y obtiene 4.286 A y 125 W).

*Verificación.*
La potencia promedio sólo se disipa en los dos resistores.
En el de 6 Ω, que lleva toda la corriente, $4.2945^2 \cdot 6 = 110.66$ W.
La corriente del resistor de 4 Ω resulta del divisor de corriente, $|\mathbf{I}_4| = 4.2945 \cdot 2/|4 - j2| = 4.2945 \cdot 0.4472 = 1.9206$ A, y disipa $1.9206^2 \cdot 4 = 14.75$ W.
La suma, $110.66 + 14.75 = 125.41$ W, coincide con $I_{\text{rms}}^2\operatorname{Re}(\mathbf{Z}) = 4.2945^2 \cdot 6.8 = 125.41$ W.

??? example "Código del ejemplo 11.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/ejemplo_11_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_10.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_10.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_10.m"
        ```

#### Problema de práctica 11.10: factor de potencia de un circuito inductivo

Se piden el factor de potencia del circuito de la figura 11.19, visto desde la fuente de 40 V eficaces, y la potencia promedio que entrega la fuente (p. 473).
Respuesta del libro: 0.936 atrasado y 118 W.

![Figura 11.19: fuente de 40∠0° V rms a la izquierda, con el + arriba; un resistor de 10 Ω en la línea superior lleva a un nodo del que baja un inductor de j4 Ω; desde ese nodo, un resistor de 8 Ω sigue hacia la derecha y baja por un capacitor de −j6 Ω hasta la línea inferior.](img/cap11/fig-11-19.png)

*Planteo.*
El factor de potencia que ve la fuente es el coseno del ángulo de la impedancia total: el resistor de 10 Ω en serie con el paralelo del inductor de $j4\,\Omega$ y la rama de $8 - j6\,\Omega$.
La fuente está dada en valor eficaz, de modo que la potencia se calcula sin el factor $\tfrac{1}{2}$.

*Ecuaciones.*

$$
\mathbf{Z} = 10 + \frac{j4(8 - j6)}{j4 + 8 - j6},
\qquad
\text{fp} = \cos(\angle\mathbf{Z}),
\qquad
P = V_{\text{rms}}I_{\text{rms}}\,\text{fp}
$$

*Solución.*
El paralelo es $(24 + j32)/(8 - j2)$; multiplicando por el conjugado, con $8^2 + 2^2 = 68$, resulta $(128 + j304)/68 = 1.882 + j4.471\,\Omega$:

$$
\mathbf{Z} = 11.882 + j4.471 = 12.696\angle 20.62^\circ\,\Omega,
\qquad
\text{fp} = \cos 20.62^\circ = 0.9359\ \text{atrasado}
$$

porque la impedancia es inductiva.

$$
I_{\text{rms}} = \frac{40}{12.696} = 3.1507\,\text{A},
\qquad
P = (40)(3.1507)(0.9359) = 117.96\,\text{W}
$$

*Verificación.*
La potencia promedio sólo se disipa en los dos resistores.
El de 10 Ω lleva toda la corriente: $3.1507^2 \cdot 10 = 99.27$ W.
Por el divisor de corriente, la rama de $8 - j6\,\Omega$ lleva $|\mathbf{I}_{86}| = 3.1507 \cdot 4/|8 - j2| = 3.1507 \cdot 0.48507 = 1.5283$ A, y su resistor disipa $1.5283^2 \cdot 8 = 18.69$ W.
La suma, $99.27 + 18.69 = 117.96$ W, es la potencia de la fuente; un análisis `.ac` en ngspice con $\omega = 1$ rad/s ($L = 4$ H, $C = 1/6$ F) da los mismos 117.956 W y fp 0.93595.

??? example "Código del problema de práctica 11.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_11_10.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_10.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_10.m"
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

La impedancia de la carga es el cociente de sus fasores de tensión y corriente, de pico o eficaces:

$$
\mathbf{Z} = \frac{\mathbf{V}}{\mathbf{I}} = \frac{\mathbf{V}_{\text{rms}}}{\mathbf{I}_{\text{rms}}} = \frac{V_{\text{rms}}}{I_{\text{rms}}}\angle(\theta_v - \theta_i)
\tag{11.45}
$$

Al reemplazar $\mathbf{V}_{\text{rms}} = \mathbf{Z}\mathbf{I}_{\text{rms}}$ en (11.41) aparece el producto de la corriente por su conjugado, que es el cuadrado de su módulo:

$$
\mathbf{S} = \mathbf{Z}\mathbf{I}_{\text{rms}}\mathbf{I}_{\text{rms}}^* = I_{\text{rms}}^2\mathbf{Z}
$$

Si se reemplaza en cambio la corriente, $\mathbf{I}_{\text{rms}}^* = (\mathbf{V}_{\text{rms}}/\mathbf{Z})^* = \mathbf{V}_{\text{rms}}^*/\mathbf{Z}^*$, queda el cuadrado del módulo de la tensión sobre la impedancia **conjugada**:

$$
\mathbf{S} = \frac{\mathbf{V}_{\text{rms}}\mathbf{V}_{\text{rms}}^*}{\mathbf{Z}^*} = \frac{V_{\text{rms}}^2}{\mathbf{Z}^*}
$$

Omitir el conjugado de $\mathbf{Z}$ en esta forma cambia el signo de $Q$ y convierte una carga inductiva en capacitiva.
Las tres formas juntas:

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

### La potencia reactiva en la potencia instantánea

La potencia instantánea (11.5) se puede reescribir con $P$ y $Q$.
Sea $\theta = \theta_v - \theta_i$; entonces $\theta_v + \theta_i = 2\theta_v - \theta$.
Con valores eficaces ($\tfrac{1}{2}V_mI_m = V_{\text{rms}}I_{\text{rms}}$) y el coseno de una diferencia, $\cos(x - \theta) = \cos x\cos\theta + \operatorname{sen}x\operatorname{sen}\theta$,

$$
\begin{aligned}
p(t) &= V_{\text{rms}}I_{\text{rms}}\cos\theta + V_{\text{rms}}I_{\text{rms}}\cos(2\omega t + 2\theta_v - \theta) \\
&= P\bigl[1 + \cos(2\omega t + 2\theta_v)\bigr] + Q\operatorname{sen}(2\omega t + 2\theta_v)
\end{aligned}
$$

El primer término nunca es negativo y promedia $P$: es la energía que va de la fuente a la carga y no regresa.
El segundo promedia cero y tiene amplitud $|Q|$: es la energía que va y vuelve entre la fuente y la parte reactiva de la carga, y $Q$ es el valor máximo de esa potencia oscilante.
El libro no escribe esta descomposición; con los datos del ejemplo 11.1 ($P = 344.1$ W, $Q = 600\operatorname{sen}55^\circ = 491.5$ VAR) reproduce $v(t)\,i(t)$ en todo el período, con una diferencia numérica del orden de $10^{-13}$ W.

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
Las gráficas del ejemplo propio 11.6 dibujan dos triángulos de potencia.

### Ejemplo 11.11 del libro: potencia compleja a partir de las senoides

Una carga tiene $v(t) = 60\cos(\omega t - 10^\circ)$ V e $i(t) = 1.5\cos(\omega t + 50^\circ)$ A, con la corriente en el sentido de la caída de tensión; se piden las potencias compleja, aparente, real y reactiva, el factor de potencia y la impedancia (p. 475).

*Planteo.*
La corriente entra por el terminal positivo de la tensión (convención pasiva), de modo que $\mathbf{S} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*$ es potencia absorbida.
Los fasores eficaces se obtienen dividiendo las amplitudes por $\sqrt{2}$ y conservando las fases; al conjugar la corriente, su fase pasa de $+50^\circ$ a $-50^\circ$.
Todo lo pedido se lee en $\mathbf{S}$: su módulo, sus partes real e imaginaria y su ángulo.

*Ecuaciones.*

$$
\mathbf{V}_{\text{rms}} = \frac{60}{\sqrt{2}}\angle{-10^\circ}\,\text{V},
\qquad
\mathbf{I}_{\text{rms}} = \frac{1.5}{\sqrt{2}}\angle 50^\circ\,\text{A}
$$

$$
\mathbf{S} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*,
\qquad
\mathbf{Z} = \frac{\mathbf{V}}{\mathbf{I}}
$$

*Solución.*

$$
\mathbf{S} = \left(\frac{60}{\sqrt{2}}\angle{-10^\circ}\right)\left(\frac{1.5}{\sqrt{2}}\angle{-50^\circ}\right) = \frac{90}{2}\angle{-60^\circ} = 45\angle{-60^\circ}\,\text{VA}
$$

$$
\mathbf{S} = 45\cos(-60^\circ) + j45\operatorname{sen}(-60^\circ) = 22.5 - j38.97\,\text{VA}
$$

- a) Potencia compleja $45\angle{-60^\circ}$ VA; potencia aparente $S = 45$ VA.
- b) Potencia real $P = 22.5$ W; potencia reactiva $Q = -38.97$ VAR.
- c) Factor de potencia $\cos(-60^\circ) = 0.5$ adelantado, porque $Q < 0$; impedancia $\mathbf{Z} = 60\angle{-10^\circ}/1.5\angle 50^\circ = 40\angle{-60^\circ} = 20 - j34.64\,\Omega$, capacitiva, con el mismo ángulo que $\mathbf{S}$.

*Verificación.*
Con las otras dos formas de (11.46): $I_{\text{rms}}^2\mathbf{Z} = (1.5^2/2)(20 - j34.64) = 1.125(20 - j34.64) = 22.5 - j38.97$ VA, y $V_{\text{rms}}^2/\mathbf{Z}^* = (60^2/2)/(40\angle 60^\circ) = (1800/40)\angle{-60^\circ} = 45\angle{-60^\circ}$ VA.
El triángulo de potencia cierra: $\sqrt{22.5^2 + 38.97^2} = 45$ VA.

??? example "Código del ejemplo 11.11"

    === "Python"

        ```python title="ejemplo_11_11.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_11.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_11.m"
        ```

#### Problema de práctica 11.11: potencia compleja a partir de los fasores eficaces

Una carga tiene $\mathbf{V}_{\text{rms}} = 110\angle 85^\circ$ V e $\mathbf{I}_{\text{rms}} = 0.4\angle 15^\circ$ A; se piden las potencias compleja, aparente, real y reactiva, el factor de potencia y la impedancia (p. 476).
Respuesta del libro: $44\angle 70^\circ$ VA, 44 VA; 15.05 W, 41.35 VAR; 0.342 atrasado, $94.06 + j258.4\,\Omega$.

*Planteo.*
Los fasores ya son eficaces, de modo que $\mathbf{S} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*$ sin el factor $\tfrac{1}{2}$; con la convención pasiva es potencia absorbida.
Todo lo pedido se lee en $\mathbf{S}$, salvo la impedancia, que es el cociente de los fasores.

*Ecuaciones.*

$$
\mathbf{S} = \mathbf{V}_{\text{rms}}\mathbf{I}_{\text{rms}}^*,
\qquad
\mathbf{Z} = \frac{\mathbf{V}_{\text{rms}}}{\mathbf{I}_{\text{rms}}}
$$

*Solución.*

$$
\mathbf{S} = (110\angle 85^\circ)(0.4\angle{-15^\circ}) = 44\angle 70^\circ = 15.05 + j41.35\,\text{VA}
$$

- a) Potencia compleja $44\angle 70^\circ$ VA; potencia aparente 44 VA.
- b) Potencia real 15.05 W; potencia reactiva 41.35 VAR.
- c) Factor de potencia $\cos 70^\circ = 0.342$ atrasado, porque $Q > 0$; impedancia $\mathbf{Z} = 110\angle 85^\circ/0.4\angle 15^\circ = 275\angle 70^\circ = 94.06 + j258.4\,\Omega$, inductiva.

*Verificación.*
Con la forma $I_{\text{rms}}^2\mathbf{Z}$ de (11.46): $0.16\,(94.06 + j258.4) = 15.05 + j41.35$ VA.
Con $V_{\text{rms}}^2/\mathbf{Z}^*$: $12\,100/(275\angle{-70^\circ}) = 44\angle 70^\circ$ VA.
El ángulo de $\mathbf{S}$ y el de $\mathbf{Z}$ son el mismo, 70°, la diferencia entre las fases de la tensión y de la corriente.

??? example "Código del problema de práctica 11.11"

    === "Python"

        ```python title="problema_de_practica_11_11.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_11.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_11.m"
        ```

### Ejemplo 11.12 del libro: una carga dada por su potencia aparente y su factor de potencia

Una carga toma 12 kVA con factor de potencia 0.856 atrasado de una fuente senoidal de 120 V eficaces; se piden las potencias promedio y reactiva, la corriente de pico y la impedancia de la carga (p. 476).

*Planteo.*
Se conocen dos elementos del triángulo de potencia, la hipotenusa $S$ y el coseno del ángulo; los catetos son $P = S\cos\theta$ y $Q = S\operatorname{sen}\theta$.
El factor de potencia es atrasado: la carga es inductiva, $\theta > 0$ y $Q > 0$.
Con la tensión como referencia de fase, $\mathbf{V}_{\text{rms}} = 120\angle 0^\circ$ V, la corriente se despeja de (11.41) y la impedancia es el cociente de los fasores.

*Ecuaciones.*

$$
\theta = \cos^{-1}(\text{fp}),
\qquad
\mathbf{S} = S\angle\theta = P + jQ
$$

$$
\mathbf{I}_{\text{rms}} = \left(\frac{\mathbf{S}}{\mathbf{V}_{\text{rms}}}\right)^*,
\qquad
\mathbf{Z} = \frac{\mathbf{V}_{\text{rms}}}{\mathbf{I}_{\text{rms}}}
$$

*Solución.*
$\theta = \cos^{-1}0.856 = 31.13^\circ$ y $\operatorname{sen}31.13^\circ = 0.5170$:

$$
P = 12 \cdot 0.856 = 10.27\,\text{kW},
\qquad
Q = 12 \cdot 0.5170 = 6.204\,\text{kVAR}
$$

$$
\mathbf{I}_{\text{rms}}^* = \frac{10\,272 + j6204}{120\angle 0^\circ} = 85.6 + j51.7 = 100\angle 31.13^\circ\,\text{A}
\quad\Rightarrow\quad
\mathbf{I}_{\text{rms}} = 100\angle{-31.13^\circ}\,\text{A}
$$

La corriente atrasa 31.13° a la tensión, y su valor de pico es $I_m = \sqrt{2}\,(100) = 141.4$ A.

$$
\mathbf{Z} = \frac{120\angle 0^\circ}{100\angle{-31.13^\circ}} = 1.2\angle 31.13^\circ = 1.027 + j0.620\,\Omega
$$

La impedancia es inductiva, con el ángulo del factor de potencia.

*Verificación.*
El módulo de la corriente también resulta de $S = V_{\text{rms}}I_{\text{rms}}$: $12\,000/120 = 100$ A.
Con la corriente y la impedancia, $I_{\text{rms}}^2\mathbf{Z} = 100^2(1.0272 + j0.6204) = 10\,272 + j6204$ VA, la potencia compleja de partida, y $\sqrt{10.272^2 + 6.204^2} = 12.00$ kVA.

??? example "Código del ejemplo 11.12"

    === "Python"

        ```python title="ejemplo_11_12.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_12.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_12.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 11.12, p. 477, dice «$O = S\operatorname{sen}\theta = 12\,000 \times 0.517 = 6.204$ kVA»; debe decir $Q = S\operatorname{sen}\theta = 6.204$ kVAR, porque es la potencia reactiva, que se mide en VAR; la línea siguiente del libro ya escribe $\mathbf{S} = 10.272 + j6.204$ kVA, con la letra correcta.

#### Problema de práctica 11.12: una carga capacitiva dada por su potencia reactiva

Una fuente senoidal entrega 10 kVAR a la carga $\mathbf{Z} = 250\angle{-75^\circ}\,\Omega$; se piden el factor de potencia, la potencia aparente y la tensión de pico (p. 477).
Respuesta del libro: 0.2588 adelantado, 10.35 kVA (el libro escribe «+10.35 kVA») y 2.275 kV.

*Planteo.*
El ángulo de la potencia compleja es el de la impedancia, $-75^\circ$: la carga es capacitiva y la potencia reactiva que absorbe es negativa, $Q = -10$ kVAR; los 10 kVAR del enunciado son el módulo.
Conocidos $Q$ y el ángulo, el triángulo de potencia da $S = |Q|/|\operatorname{sen}\theta|$, y de $S = V_{\text{rms}}^2/|\mathbf{Z}|$ sale la tensión.

*Ecuaciones.*

$$
\text{fp} = \cos\theta,
\qquad
S = \frac{|Q|}{|\operatorname{sen}\theta|},
\qquad
V_{\text{rms}} = \sqrt{S\,|\mathbf{Z}|},
\qquad
V_m = \sqrt{2}\,V_{\text{rms}}
$$

*Solución.*

$$
\text{fp} = \cos(-75^\circ) = 0.2588\ \text{adelantado},
\qquad
S = \frac{10}{0.96593} = 10.353\,\text{kVA}
$$

$$
V_{\text{rms}} = \sqrt{10\,353 \cdot 250} = 1608.8\,\text{V},
\qquad
V_m = \sqrt{2}\,(1608.8) = 2275\,\text{V} = 2.275\,\text{kV}
$$

La potencia real es $S\,\text{fp} = 2.679$ kW: una carga con fp tan bajo toma casi cuatro veces más potencia aparente que la real.

*Verificación.*
Con la tensión obtenida, $V_{\text{rms}}^2/\mathbf{Z}^* = 1608.8^2/(250\angle 75^\circ) = 10.353\angle{-75^\circ} = 2.679 - j10.000$ kVA: la potencia reactiva de partida, con su signo.
La corriente eficaz es $1608.8/250 = 6.435$ A, y $I_{\text{rms}}^2|X| = 6.435^2 \cdot 250\operatorname{sen}75^\circ = 10.00$ kVAR.

??? example "Código del problema de práctica 11.12"

    === "Python"

        ```python title="problema_de_practica_11_12.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_12.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_12.m"
        ```

### Ejemplo propio 11.4: el flujo de potencia por una línea entre dos barras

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

![Esquema del ejemplo propio 11.4, por fase y en valores eficaces: a la izquierda la fuente VA = 76.210∠0° kV de la barra A y a la derecha la fuente VB = 74.388∠−12° kV de la barra B, las dos con el + arriba y unidas abajo por el neutro; entre las barras, la línea de 132 kV y 80 km, un resistor R = 9.6 Ω en serie con un inductor jX = j32 Ω, recorrida por la corriente I de A hacia B; SA sale de A y SB llega a B (datos supuestos).](img/cap11/esquema-dos-barras.png)

- a) Calcular la corriente eficaz de la línea.
- b) Calcular la potencia compleja trifásica que sale de A hacia la línea, la que llega a B y las pérdidas de la línea.
- c) Deducir la fórmula de la potencia transportada por una línea sin resistencia y compararla con el resultado exacto.

*Planteo.*
Cada barra se representa por una fuente de tensión de fase, en valores eficaces, y la línea por su impedancia serie: la LTK da la corriente.
Con ella, (11.41) da la potencia compleja de cada extremo por fase, que multiplicada por tres es la trifásica, y (11.46) aplicada a la línea da sus pérdidas, que deben ser la diferencia entre lo que sale de A y lo que llega a B.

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

??? example "Código del ejemplo propio 11.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/propio_11_4.cir"
        ```

    === "Python"

        ```python title="propio_11_4.py"
        --8<-- "src/course/apuntes/cap11/propio_11_4.py"
        ```

    === "Octave"

        ```matlab title="propio_11_4.m"
        --8<-- "src/course/apuntes/cap11/propio_11_4.m"
        ```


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

### Ejemplo 11.13 del libro: fuente, línea y carga

Una fuente de 220 V eficaces alimenta una carga de $15 - j10\,\Omega$ por una línea de $4 + j2\,\Omega$ (figura 11.24); se piden la potencia real y la reactiva de la fuente, de la línea y de la carga (p. 478).

![Figura 11.24: fuente de 220∠0° V rms a la izquierda, con el + arriba (la fuente); la corriente I recorre la línea, un resistor de 4 Ω y un inductor de j2 Ω en la ida, y llega a la carga, un resistor de 15 Ω en serie con un capacitor de −j10 Ω, a la derecha; flechas al pie marcan los tramos fuente, línea y carga.](img/cap11/fig-11-24.png)

*Planteo.*
Es un circuito serie: la misma corriente $\mathbf{I}$ recorre la línea y la carga, y la impedancia de $4 + j2\,\Omega$ representa el conductor de ida y el de retorno juntos.
Los valores son eficaces, de modo que $\mathbf{S} = \mathbf{V}\mathbf{I}^*$ sin el factor $\tfrac{1}{2}$.
Conocida la corriente, la potencia compleja de cada impedancia es $|\mathbf{I}|^2\mathbf{Z}$, por (11.46); la de la fuente, $\mathbf{V}_s\mathbf{I}^*$, es potencia entregada, porque la corriente sale por su terminal $+$.

*Ecuaciones.*

$$
\mathbf{I} = \frac{\mathbf{V}_s}{\mathbf{Z}_{\text{línea}} + \mathbf{Z}_L},
\qquad
\mathbf{S}_s = \mathbf{V}_s\mathbf{I}^*
$$

$$
\mathbf{S}_{\text{línea}} = |\mathbf{I}|^2\mathbf{Z}_{\text{línea}},
\qquad
\mathbf{S}_L = |\mathbf{I}|^2\mathbf{Z}_L
$$

*Solución.*
La impedancia total es $(4 + j2) + (15 - j10) = 19 - j8 = 20.62\angle{-22.83^\circ}\,\Omega$:

$$
\mathbf{I} = \frac{220\angle 0^\circ}{20.62\angle{-22.83^\circ}} = 10.67\angle 22.83^\circ\,\text{A},
\qquad
|\mathbf{I}|^2 = \frac{220^2}{19^2 + 8^2} = 113.88\,\text{A}^2
$$

| Elemento | Cálculo | $P$ (W) | $Q$ (VAR) |
|:--|:--|--:|--:|
| Fuente (entrega) | $220\,\mathbf{I}^* = 2348\angle{-22.83^\circ}$ VA | 2164 | −911 |
| Línea (absorbe) | $113.88\,(4 + j2)$ | 455.5 | 227.8 |
| Carga (absorbe) | $113.88\,(15 - j10)$ | 1708 | −1139 |

El libro calcula con la corriente redondeada a 10.67 A y escribe $455.4 + j227.7$ VA para la línea y $2163.5 - j910.8$ VA para la fuente.
La línea absorbe potencia reactiva (es inductiva) y la carga la entrega (es capacitiva): la fuente ve la diferencia, $-911$ VAR, y trabaja con factor de potencia adelantado.

*Verificación.*
Las tensiones de la línea y de la carga son $\mathbf{V}_{\text{línea}} = (4 + j2)\mathbf{I} = 47.72\angle 49.40^\circ$ V y $\mathbf{V}_L = (15 - j10)\mathbf{I} = 192.38\angle{-10.86^\circ}$ V; en forma rectangular, $(31.06 + j36.24) + (188.94 - j36.24) = 220$ V, la LTK.
Con ellas, $\mathbf{V}_L\mathbf{I}^* = (192.38)(10.672)\angle(-10.86^\circ - 22.83^\circ) = 2053\angle{-33.69^\circ} = 1708 - j1139$ VA, el mismo valor que con $|\mathbf{I}|^2\mathbf{Z}_L$.
El balance (11.56) se cumple: la línea y la carga absorben $(455.53 + j227.76) + (1708.24 - j1138.82) = 2163.77 - j911.06$ VA, y la fuente entrega $2163.76 - j911.06$ VA; la diferencia está en el redondeo de la última cifra.
Las potencias aparentes no se suman: $509.3 + 2053.0 = 2562.3$ VA contra los 2347.7 VA de la fuente.
De cada 100 W que entrega la fuente, 78.9 llegan a la carga, y la tensión de la carga es un 12.6 % menor que la de la fuente.

??? example "Código del ejemplo 11.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/ejemplo_11_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_13.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_13.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_13.m"
        ```

#### Problema de práctica 11.13: la tensión de la fuente a partir de la potencia de un resistor

En el circuito de la figura 11.25 el resistor de 60 Ω absorbe 240 W y su corriente tiene fase cero; se piden la tensión $\mathbf{V}$ de la fuente, la potencia compleja de cada rama y la total (p. 479).
Respuesta del libro: $\mathbf{V} = 240.67\angle 21.45^\circ$ V rms; resistor de 20 Ω, 656 VA; rama de $30 - j10\,\Omega$, $480 - j160$ VA; rama de $60 + j20\,\Omega$, $240 + j80$ VA; total, $1376 - j80$ VA.

![Figura 11.25: fuente V a la izquierda, con el + arriba; un resistor de 20 Ω en la línea superior lleva a un nodo del que bajan dos ramas: un resistor de 30 Ω en serie con un capacitor de −j10 Ω, y a la derecha un inductor de j20 Ω en serie con un resistor de 60 Ω.](img/cap11/fig-11-25.png)

*Planteo.*
Los valores son eficaces.
Se llama b al nodo del que bajan las dos ramas; $\mathbf{I}_2$ es la corriente de la rama de $60 + j20\,\Omega$ e $\mathbf{I}_1$ la de la rama de $30 - j10\,\Omega$.
La potencia del resistor de 60 Ω fija el módulo de $\mathbf{I}_2$, y el enunciado fija su fase en cero; desde ahí el circuito se recorre hacia la fuente con la ley de Ohm, la LCK y la LTK.

*Ecuaciones.*

$$
|\mathbf{I}_2|^2(60) = 240,
\qquad
\mathbf{V}_b = (60 + j20)\,\mathbf{I}_2,
\qquad
\mathbf{I}_1 = \frac{\mathbf{V}_b}{30 - j10},
\qquad
\mathbf{V} = 20(\mathbf{I}_1 + \mathbf{I}_2) + \mathbf{V}_b
$$

*Solución.*
$\mathbf{I}_2 = \sqrt{240/60} = 2\angle 0^\circ$ A, y

$$
\mathbf{V}_b = 120 + j40\,\text{V},
\qquad
\mathbf{I}_1 = \frac{(120 + j40)(30 + j10)}{1000} = 3.2 + j2.4\,\text{A},
\qquad
\mathbf{I} = \mathbf{I}_1 + \mathbf{I}_2 = 5.2 + j2.4\,\text{A}
$$

$$
\mathbf{V} = 20(5.2 + j2.4) + 120 + j40 = 224 + j88 = 240.67\angle 21.45^\circ\,\text{V}
$$

| Rama | Cálculo | $\mathbf{S}$ (VA) |
|:--|:--|--:|
| Resistor de 20 Ω | $\lvert\mathbf{I}\rvert^2(20) = 32.8 \cdot 20$ | 656 |
| $30 - j10\,\Omega$ | $\lvert\mathbf{I}_1\rvert^2(30 - j10) = 16(30 - j10)$ | $480 - j160$ |
| $60 + j20\,\Omega$ | $\lvert\mathbf{I}_2\rvert^2(60 + j20) = 4(60 + j20)$ | $240 + j80$ |
| Total | | $1376 - j80$ |

*Verificación.*
La fuente entrega $\mathbf{V}\mathbf{I}^* = (224 + j88)(5.2 - j2.4) = 1376 - j80$ VA, la suma de las tres ramas: la conservación de la potencia compleja (11.56).
La parte real de la rama de $60 + j20\,\Omega$ es 240 W, el dato de partida.
Un análisis `.ac` en ngspice con la tensión obtenida ($240.666\angle 21.448^\circ$ V, $\omega = 1$ rad/s, $C = 0.1$ F, $L = 20$ H) da las mismas potencias de rama.

??? example "Código del problema de práctica 11.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_11_13.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_13.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_13.m"
        ```

### Ejemplo 11.14 del libro: dos cargas en paralelo

En el circuito de la figura 11.26, una fuente de $120\angle 10^\circ$ V eficaces alimenta en paralelo $\mathbf{Z}_1 = 60\angle{-30^\circ}\,\Omega$ y $\mathbf{Z}_2 = 40\angle 45^\circ\,\Omega$; se piden la potencia aparente, la real y la reactiva totales y el factor de potencia que ve la fuente (p. 480).

![Figura 11.26: fuente de 120∠10° V rms a la izquierda, con el + arriba; la corriente It sale por la línea superior y se reparte en I1, que baja por la impedancia Z1, e I2, que baja por Z2, conectadas en paralelo.](img/cap11/fig-11-26.png)

*Planteo.*
Las dos cargas tienen la misma tensión, la de la fuente, de modo que la forma de (11.46) que conviene es $V_{\text{rms}}^2/\mathbf{Z}^*$: no hace falta calcular las corrientes ni interviene la fase de la tensión.
La potencia compleja total es la suma de las dos, por (11.56), y de ella se obtienen las cuatro magnitudes pedidas.
$\mathbf{Z}_1$ es capacitiva (ángulo negativo) y $\mathbf{Z}_2$ inductiva: sus potencias reactivas tienen signos opuestos y se compensan en parte.

*Ecuaciones.*

$$
\mathbf{S}_1 = \frac{V_{\text{rms}}^2}{\mathbf{Z}_1^*},
\qquad
\mathbf{S}_2 = \frac{V_{\text{rms}}^2}{\mathbf{Z}_2^*}
$$

$$
\mathbf{S}_t = \mathbf{S}_1 + \mathbf{S}_2,
\qquad
\text{fp} = \frac{P_t}{|\mathbf{S}_t|}
$$

*Solución.*

$$
\mathbf{S}_1 = \frac{120^2}{60\angle 30^\circ} = 240\angle{-30^\circ} = 207.8 - j120\,\text{VA}
$$

$$
\mathbf{S}_2 = \frac{120^2}{40\angle{-45^\circ}} = 360\angle 45^\circ = 254.6 + j254.6\,\text{VA}
$$

$$
\mathbf{S}_t = 462.4 + j134.6 = 481.6\angle 16.22^\circ\,\text{VA}
$$

- a) Potencia aparente total: $|\mathbf{S}_t| = \sqrt{462.4^2 + 134.6^2} = 481.6$ VA, y no $240 + 360 = 600$ VA.
- b) Potencia real total: $P_t = 462.4$ W.
- c) Potencia reactiva total: $Q_t = 134.6$ VAR.
- d) Factor de potencia: $462.4/481.6 = 0.960$ atrasado, porque $Q_t > 0$.

*Verificación.*
Por el otro camino, con las corrientes: $\mathbf{I}_1 = 120\angle 10^\circ/60\angle{-30^\circ} = 2\angle 40^\circ = 1.532 + j1.286$ A e $\mathbf{I}_2 = 120\angle 10^\circ/40\angle 45^\circ = 3\angle{-35^\circ} = 2.457 - j1.721$ A.
La LCK da $\mathbf{I}_t = 3.989 - j0.435 = 4.013\angle{-6.22^\circ}$ A, y la fuente entrega $\mathbf{V}\mathbf{I}_t^* = (120\angle 10^\circ)(4.013\angle 6.22^\circ) = 481.6\angle 16.22^\circ$ VA, el total anterior.
La impedancia equivalente del paralelo, $\mathbf{Z}_1\mathbf{Z}_2/(\mathbf{Z}_1 + \mathbf{Z}_2) = 29.90\angle 16.22^\circ\,\Omega$, tiene el mismo ángulo que $\mathbf{S}_t$.

??? example "Código del ejemplo 11.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/ejemplo_11_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_14.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_14.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_14.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 11.14, p. 480, dice $\mathbf{I}_t = (1.532 + j1.286) + (2.457 - j1.721) = 4 - j0.435 = 4.024\angle{-6.21^\circ}$ A y $\mathbf{S}_s = 482.88\angle 16.21^\circ = 463 + j135$ VA; debe decir $3.989 - j0.435 = 4.013\angle{-6.22^\circ}$ A y $\mathbf{S}_s = 481.6\angle 16.22^\circ = 462.4 + j134.6$ VA, porque $1.532 + 2.457 = 3.989$; con la suma correcta, la comprobación coincide con el total calculado antes.

#### Problema de práctica 11.14: dos cargas dadas por su potencia y su factor de potencia

Dos cargas en paralelo toman 2 kW con fp 0.75 adelantado y 4 kW con fp 0.95 atrasado; se piden el factor de potencia del conjunto y la potencia compleja que entrega la fuente (p. 480).
Respuesta del libro: 0.9972 adelantado y $6 - j0.4495$ kVA.

*Planteo.*
De cada carga se conocen $P$ y el fp: el triángulo de potencia da $|Q| = P\tan(\cos^{-1}\text{fp})$, negativa para la carga adelantada (capacitiva) y positiva para la atrasada (inductiva).
Por la conservación (11.56), la fuente entrega la suma de las dos potencias complejas, y el fp del conjunto es $P/S$ de esa suma.

*Ecuaciones.*

$$
\mathbf{S}_k = P_k \pm jP_k\tan(\cos^{-1}\text{fp}_k),
\qquad
\mathbf{S} = \mathbf{S}_1 + \mathbf{S}_2,
\qquad
\text{fp} = \frac{P}{|\mathbf{S}|}
$$

*Solución.*
$\tan(\cos^{-1}0.75) = 0.88192$ y $\tan(\cos^{-1}0.95) = 0.32868$:

$$
\mathbf{S}_1 = 2 - j1.7638\,\text{kVA},
\qquad
\mathbf{S}_2 = 4 + j1.3147\,\text{kVA},
\qquad
\mathbf{S} = 6 - j0.4491\,\text{kVA}
$$

$$
|\mathbf{S}| = 6.0168\,\text{kVA},
\qquad
\text{fp} = \frac{6}{6.0168} = 0.9972\ \text{adelantado}
$$

porque la potencia reactiva total es negativa.
El libro escribe $-j0.4495$ kVA; la diferencia está en la cuarta cifra.

*Verificación.*
Las potencias aparentes no se suman: $2/0.75 + 4/0.95 = 2.667 + 4.211 = 6.877$ kVA, contra los 6.017 kVA del conjunto.
Como caso límite, si la carga capacitiva fuera resistiva (fp 1), el conjunto tendría $\mathbf{S} = 6 + j1.3147$ kVA y fp 0.977 atrasado: la carga adelantada compensa casi toda la potencia reactiva de la atrasada.

??? example "Código del problema de práctica 11.14"

    === "Python"

        ```python title="problema_de_practica_11_14.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_14.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_14.m"
        ```

### Ejemplo propio 11.5: el balance de potencia de un alimentador con varias cargas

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

![Esquema del ejemplo propio 11.5, el alimentador, por fase: la fuente VS = 7.621∠0° kV de la barra S, con el + arriba, entrega I1 al tramo 1 (1.2 Ω y j2.4 Ω en serie) hasta la barra B, de la que baja la carga B (60 Ω y j30 Ω en serie); el tramo 2 (0.9 Ω y j1.8 Ω) sigue hasta la barra C, de la que bajan la carga C (80 Ω y j40 Ω) y el banco de −j250 Ω; todas las ramas cierran por el neutro, abajo.](img/cap11/esquema-alimentador.png)

- a) Calcular las tensiones de las barras B y C.
- b) Calcular la potencia compleja trifásica de cada elemento y comprobar el balance.
- c) Comparar la suma de las potencias aparentes con la potencia aparente de la fuente.

*Planteo.*
La tensión de la barra S es conocida; las incógnitas son las tensiones de las barras B y C, que resultan del análisis nodal por fase.
Con ellas, cada elemento recibe la forma de (11.46) que corresponde a lo que se conoce de él (su corriente o su tensión), y la conservación (11.56) se comprueba sumando la tabla.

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

??? example "Código del ejemplo propio 11.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/propio_11_5.cir"
        ```

    === "Python"

        ```python title="propio_11_5.py"
        --8<-- "src/course/apuntes/cap11/propio_11_5.py"
        ```

    === "Octave"

        ```matlab title="propio_11_5.m"
        --8<-- "src/course/apuntes/cap11/propio_11_5.m"
        ```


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

### La misma fórmula con las corrientes

El diagrama fasorial de la figura 11.28 lleva al mismo resultado sin el triángulo de potencia.
Con $\mathbf{V}$ como referencia, cada corriente se descompone en una componente en fase con la tensión (activa) y otra en cuadratura (reactiva).
El capacitor sólo aporta corriente en cuadratura, de modo que la componente activa no cambia:

$$
I\cos\theta_2 = I_L\cos\theta_1 = \frac{P}{V_{\text{rms}}}
$$

La componente en cuadratura se reduce en la corriente del capacitor:

$$
I_C = I_L\operatorname{sen}\theta_1 - I\operatorname{sen}\theta_2 = \frac{P}{V_{\text{rms}}}(\tan\theta_1 - \tan\theta_2)
$$

Como $I_C = \omega CV_{\text{rms}}$, se despeja $C = P(\tan\theta_1 - \tan\theta_2)/(\omega V_{\text{rms}}^2)$, que es (11.60).
De la primera igualdad resulta además la reducción de la corriente de línea:

$$
\frac{I}{I_L} = \frac{\cos\theta_1}{\cos\theta_2}
$$

el cociente entre el factor de potencia original y el corregido; las pérdidas de la línea se reducen con el cuadrado de ese cociente.
El libro presenta el diagrama sin estas tres relaciones, que se leen en él.

### Carga capacitiva y tensión del capacitor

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

### Ejemplo 11.15 del libro: el capacitor que corrige el factor de potencia

Una carga conectada a una línea de 120 V eficaces y 60 Hz absorbe 4 kW con factor de potencia 0.8 atrasado; se pide la capacitancia en paralelo que lo lleva a 0.95 (p. 482).

![Esquema propio del ejemplo 11.15, que el libro no dibuja: la fuente de 120 V rms y 60 Hz, con el + arriba, entrega la corriente I; de la línea superior bajan, en paralelo, el capacitor C = 310.4 µF, con la corriente IC, y la carga de 4 kW con fp 0.8 atrasado, dibujada como un resistor R en serie con un inductor jXL, con la corriente IL.](img/cap11/esquema-ejemplo-11-15.png)

*Planteo.*
El capacitor se conecta en paralelo con la carga, que conserva su tensión y su potencia promedio de 4 kW.
Cambia la potencia reactiva que entrega la fuente: debe bajar del valor $Q_1$ que corresponde a fp 0.8 al valor $Q_2$ que corresponde a fp 0.95, los dos atrasados.
La diferencia la aporta el capacitor, y su capacitancia resulta de (11.60) con $\omega = 2\pi \cdot 60 = 377$ rad/s.

*Ecuaciones.*

$$
Q_1 = P\tan\theta_1,
\qquad
Q_2 = P\tan\theta_2
$$

$$
Q_C = Q_1 - Q_2,
\qquad
C = \frac{Q_C}{\omega V_{\text{rms}}^2}
$$

*Solución.*
Antes de la corrección, $\theta_1 = \cos^{-1}0.8 = 36.87^\circ$:

$$
S_1 = \frac{4000}{0.8} = 5000\,\text{VA},
\qquad
Q_1 = 4\tan 36.87^\circ = 3\,\text{kVAR}
$$

Después, $\theta_2 = \cos^{-1}0.95 = 18.195^\circ$:

$$
S_2 = \frac{4000}{0.95} = 4210.5\,\text{VA},
\qquad
Q_2 = 4\tan 18.195^\circ = 1.315\,\text{kVAR}
$$

$$
Q_C = 3 - 1.315 = 1.685\,\text{kVAR},
\qquad
C = \frac{1685}{2\pi \cdot 60 \cdot 120^2} = 310.4\,\mu\text{F}
$$

El libro redondea $\theta_2$ a 18.19° y obtiene $Q_2 = 1314.4$ VAR, $Q_C = 1685.6$ VAR y 310.5 µF.
La potencia aparente que entrega la fuente baja de 5000 VA a 4210.5 VA con la misma potencia útil.

*Verificación.*
Con las corrientes: la de línea baja de $5000/120 = 41.667$ A a $4210.5/120 = 35.088$ A, en la proporción $0.8/0.95$.
Su componente en cuadratura pasa de $41.667\operatorname{sen}36.87^\circ = 25.000$ A a $35.088\operatorname{sen}18.195^\circ = 10.956$ A, y la diferencia, 14.044 A, es la corriente del capacitor, $\omega CV_{\text{rms}} = 2\pi \cdot 60 \cdot 310.44 \times 10^{-6} \cdot 120 = 14.044$ A.
Con las admitancias: la de la carga es $P/V^2 - jQ_1/V^2 = 0.2778 - j0.2083$ S y la final debe ser $0.2778 - j0.0913$ S; la diferencia de susceptancias, 0.1170 S, es $\omega C$ y da la misma capacitancia.
Con las impedancias: la carga equivale a $V^2/\mathbf{S}_1^* = 2.304 + j1.728\,\Omega$, y su paralelo con el capacitor ($X_C = 8.545\,\Omega$) es $3.42\angle 18.19^\circ\,\Omega$, cuyo coseno es 0.95.
El capacitor soporta el pico de la tensión, $120\sqrt{2} = 169.7$ V, y por eso el libro sugiere una tensión nominal de 200 V o más.

??? example "Código del ejemplo 11.15"

    === "Python"

        ```python title="ejemplo_11_15.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_15.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_15.m"
        ```

#### Problema de práctica 11.15: la capacitancia que lleva el factor de potencia a 1

Una carga de 140 kVAR con fp 0.85 atrasado está alimentada por una línea de 110 V eficaces y 60 Hz; se pide la capacitancia en paralelo que lleva el fp a 1 (p. 483).
Respuesta del libro: 30.69 mF.

*Planteo.*
Con fp unitario la potencia reactiva total debe ser cero ($\theta_2 = 0$ en (11.58)): el capacitor aporta toda la potencia reactiva de la carga, $Q_C = Q_1 = 140$ kVAR.
La capacitancia resulta de (11.60) con $\omega = 2\pi \cdot 60 = 377$ rad/s.

*Ecuaciones.*

$$
Q_C = Q_1 - P\tan\theta_2 = Q_1,
\qquad
C = \frac{Q_C}{\omega V_{\text{rms}}^2}
$$

*Solución.*

$$
C = \frac{140\,000}{2\pi \cdot 60 \cdot 110^2} = \frac{140\,000}{4\,561\,593} = 30.69\,\text{mF}
$$

La potencia real de la carga es $P = Q_1/\tan(\cos^{-1}0.85) = 140/0.61974 = 225.9$ kW.

*Verificación.*
Con las corrientes de la subsección «La misma fórmula con las corrientes»: la carga toma $S_1/V = (225.9/0.85)/0.110 = 2416.0$ A, con una componente en cuadratura $2416.0\operatorname{sen}31.79^\circ = 1272.7$ A; el capacitor lleva $\omega CV = 377 \cdot 0.03069 \cdot 110 = 1272.7$ A, la misma, y la corriente de línea queda en la componente activa, $P/V = 2053.6$ A.
La reactancia del capacitor es $1/(\omega C) = 0.0864\,\Omega$: con una tensión de 110 V, 140 kVAR exigen una capacitancia de decenas de milifarads.

??? example "Código del problema de práctica 11.15"

    === "Python"

        ```python title="problema_de_practica_11_15.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_15.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_15.m"
        ```

### Ejemplo propio 11.6: un banco de capacitores para una planta industrial

Ejemplo original, con datos supuestos: la potencia de la planta, su factor de potencia y la impedancia del alimentador se eligieron para el ejemplo.
Una planta industrial consume 3 MW con fp 0.78 atrasado; está conectada a una barra de 13.2 kV, 50 Hz, por un alimentador de $1.5 + j3.0\,\Omega$ por fase.
Se instalará en la barra de la planta un banco trifásico de capacitores en estrella para llevar el fp a 0.95; se supone que la tensión en la planta se mantiene en 13.2 kV en los dos casos (el regulador de la subestación ajusta la tensión de envío).

![Esquema del ejemplo propio 11.6, por fase: la fuente VS de la subestación, con el + arriba, entrega la corriente I al alimentador (1.5 Ω y j3.0 Ω en serie), que llega a la barra P de la planta, a 7.621∠0° kV de fase (13.2 kV entre fases); de la barra bajan el banco, un capacitor de 25.96 µF con su interruptor, y la planta de 3 MW con fp 0.78 atrasado, dibujada como un resistor R en serie con un inductor jX.](img/cap11/esquema-banco-planta.png)

- a) Calcular la potencia reactiva del banco y la capacitancia por fase.
- b) Calcular la corriente del alimentador y sus pérdidas, antes y después.
- c) Calcular la tensión que debe tener la subestación en cada caso.
- d) Evaluar si conviene llevar el fp hasta 1.

*Planteo.*
El banco no cambia la potencia activa de la planta, sólo la reactiva que llega por el alimentador: (11.57)–(11.60) dan su potencia y su capacitancia por fase.
Con la tensión de la planta fija, la corriente del alimentador resulta de la potencia compleja de la planta y su banco, y con ella se calculan las pérdidas y, por la LTK, la tensión de envío, antes y después.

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

??? example "Código del ejemplo propio 11.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/propio_11_6.cir"
        ```

    === "Python"

        ```python title="propio_11_6.py"
        --8<-- "src/course/apuntes/cap11/propio_11_6.py"
        ```

    === "Octave"

        ```matlab title="propio_11_6.m"
        --8<-- "src/course/apuntes/cap11/propio_11_6.m"
        ```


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

La bobina de corriente lleva $i(t)$ y la de tensión, una corriente proporcional a $v(t)$, de modo que el par instantáneo es proporcional a $p(t) = v(t)\,i(t)$.
El sistema móvil tiene tanta inercia que no sigue las oscilaciones de $v(t)\,i(t)$ al doble de la frecuencia: se desvía según su **promedio**.
De los dos términos de (11.5), el instrumento responde sólo al constante.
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
        --8<-- "src/course/apuntes/cap11/ejemplo_11_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_11_16.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_16.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_16.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 11.16, p. 485, dice $\mathbf{S} = 150^2(8 - j6)/(20^2 + 4^2) = 423.7 - j324.6$ VA; debe decir $432.7 - j324.5$ VA, porque $22\,500 \times 8/416 = 432.7$ y $22\,500 \times 6/416 = 324.5$; los dígitos de la parte real están cambiados de lugar, y la línea siguiente del libro ya da la lectura correcta, 432.7 W.

#### Problema de práctica 11.16: un wattímetro a la salida de la fuente

Se pide la indicación del wattímetro del circuito de la figura 11.33 (p. 486).
Respuesta del libro: 1437 W.

![Figura 11.33: fuente de 120∠30° V rms a la izquierda, con el + arriba; la línea superior pasa por la bobina de corriente del wattímetro, con su terminal ± hacia la fuente, y sigue por un resistor de 4 Ω y un capacitor de −j2 Ω hasta un nodo del que bajan, en paralelo, un inductor de j9 Ω y un resistor de 12 Ω; la bobina de tensión tiene su terminal ± unido a la salida de la bobina de corriente y el otro, a la línea inferior.](img/cap11/fig-11-33.png)

*Planteo.*
La bobina de corriente lleva la corriente que sale de la fuente, y la bobina de tensión está conectada entre la salida de la bobina de corriente y la línea inferior, es decir, sobre la fuente.
Por (11.63), el wattímetro indica $\operatorname{Re}(\mathbf{V}_s\mathbf{I}^*)$: la potencia promedio que entrega la fuente al resto del circuito.
Los valores son eficaces.

*Ecuaciones.*

$$
\mathbf{Z} = 4 - j2 + (j9 \parallel 12),
\qquad
\mathbf{I} = \frac{\mathbf{V}_s}{\mathbf{Z}},
\qquad
P = \operatorname{Re}(\mathbf{V}_s\mathbf{I}^*) = \frac{V_s^2\,R_{\mathbf{Z}}}{|\mathbf{Z}|^2}
$$

*Solución.*
El paralelo es $j108/(12 + j9) = j108(12 - j9)/225 = 4.32 + j5.76\,\Omega$, y

$$
\mathbf{Z} = 8.32 + j3.76 = 9.130\angle 24.32^\circ\,\Omega,
\qquad
\mathbf{I} = \frac{120\angle 30^\circ}{9.130\angle 24.32^\circ} = 13.143\angle 5.68^\circ\,\text{A}
$$

$$
P = (120)(13.143)\cos(30^\circ - 5.68^\circ) = \frac{120^2 \cdot 8.32}{83.36} = 1437.2\,\text{W}
$$

*Verificación.*
La potencia promedio se disipa sólo en los dos resistores.
El de 4 Ω lleva toda la corriente, $13.143^2 \cdot 4 = 690.98$ W; la tensión del paralelo es $|\mathbf{I}|\,|4.32 + j5.76| = 13.143 \cdot 7.2 = 94.63$ V, y el de 12 Ω disipa $94.63^2/12 = 746.26$ W.
La suma, 1437.24 W, es la indicación; un análisis `.ac` en ngspice con la bobina de corriente representada por una fuente de 0 V ($\omega = 1$ rad/s, $C = 0.5$ F, $L = 9$ H) da 1437.236 W.

??? example "Código del problema de práctica 11.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_16.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_11_16.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_16.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_16.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_16.m"
        ```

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

### Ejemplo 11.17 del libro: una tarifa en dos partes

Una industria consume 200 MWh en el mes con una demanda máxima de 1600 kW; se pide su factura con un cargo de demanda de USD 5.00 por kW y un cargo de energía de 8 centavos por kWh para los primeros 50 000 kWh y de 5 centavos por kWh para el resto (p. 487).

*Planteo.*
Es (11.64) con la parte fija igual al cargo de demanda.
El cargo de demanda depende sólo de la mayor potencia del mes, y el de energía, del total de kWh, que se reparte entre los dos escalones de precio: $200\ \text{MWh} = 200\,000$ kWh, de los que 50 000 kWh corresponden al primer escalón y $200\,000 - 50\,000 = 150\,000$ kWh al segundo.

*Ecuaciones.*

$$
\text{Costo} = c_d\,D_{\text{máx}} + c_1W_1 + c_2(W - W_1)
$$

donde $D_{\text{máx}}$ es la demanda máxima, $W$ la energía del mes, $W_1$ el tope del primer escalón, $c_d$ el precio del kW de demanda y $c_1$, $c_2$ los precios del kWh en cada escalón.

*Solución.*

| Cargo | Cálculo | Importe |
|:--|:--|--:|
| Demanda | $5.00 \times 1600$ | USD 8000 |
| Energía, primeros 50 000 kWh | $0.08 \times 50\,000$ | USD 4000 |
| Energía, 150 000 kWh restantes | $0.05 \times 150\,000$ | USD 7500 |
| Total del mes | | USD 19 500 |

*Verificación.*
Con otro orden de cálculo: toda la energía al precio del segundo escalón más el sobreprecio de los primeros 50 000 kWh, $0.05 \times 200\,000 + (0.08 - 0.05) \times 50\,000 = 10\,000 + 1500 = 11\,500$ USD de energía, que con los 8000 USD de demanda dan los mismos 19 500 USD.
El cargo de demanda es el 41 % de la factura, y el precio medio resulta de $19\,500/200\,000 = 9.75$ centavos por kWh, contra 5.75 centavos si sólo se pagara la energía.

??? example "Código del ejemplo 11.17"

    === "Python"

        ```python title="ejemplo_11_17.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_17.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_17.m"
        ```

#### Problema de práctica 11.17: la factura de una fábrica de papel

Una fábrica de papel tuvo en el mes una demanda máxima de 32 000 kW y consumió 500 MWh; se pide su factura con la tarifa en dos partes del ejemplo 11.17 (p. 487).
Respuesta del libro: USD 186 500.

*Planteo.*
Es (11.64) con la tarifa del ejemplo 11.17: USD 5.00 por kW de demanda máxima, 8 centavos por kWh para los primeros 50 000 kWh y 5 centavos por kWh para el resto.
La energía, $500\ \text{MWh} = 500\,000$ kWh, se reparte en 50 000 kWh del primer escalón y 450 000 kWh del segundo.

*Ecuaciones.*

$$
\text{Costo} = c_d\,D_{\text{máx}} + c_1W_1 + c_2(W - W_1)
$$

*Solución.*

| Cargo | Cálculo | Importe |
|:--|:--|--:|
| Demanda | $5.00 \times 32\,000$ | USD 160 000 |
| Energía, primeros 50 000 kWh | $0.08 \times 50\,000$ | USD 4000 |
| Energía, 450 000 kWh restantes | $0.05 \times 450\,000$ | USD 22 500 |
| Total del mes | | USD 186 500 |

*Verificación.*
Con toda la energía al precio del segundo escalón más el sobreprecio de los primeros 50 000 kWh: $0.05 \times 500\,000 + 0.03 \times 50\,000 = 26\,500$ USD de energía, que con los 160 000 USD de demanda dan los mismos 186 500 USD.
Aquí el cargo de demanda es el 86 % de la factura: la demanda máxima, 32 MW, es grande en relación con la energía del mes (sostenida, daría 500 MWh en menos de 16 horas), y la tarifa cobra la capacidad reservada.

??? example "Código del problema de práctica 11.17"

    === "Python"

        ```python title="problema_de_practica_11_17.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_17.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_17.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_17.m"
        ```

### Ejemplo 11.18 del libro: multa por factor de potencia

Una carga de 300 kW, alimentada a 13 kV eficaces, trabaja 520 h al mes con factor de potencia 0.8; se pide el costo mensual con una tarifa de 6 centavos por kWh, una multa del 0.1 % del cargo de energía por cada 0.01 de fp por debajo de 0.85 y un crédito igual por cada 0.01 por encima (p. 488).

*Planteo.*
La energía del mes es el producto de la potencia por las horas de uso; la tensión de alimentación no interviene en el costo.
El factor de potencia, 0.80, queda por debajo de la referencia de 0.85, de modo que corresponde multa y no crédito.
El libro expresa la multa como una energía adicional $\Delta W$ que se factura al mismo precio.

*Ecuaciones.*

$$
W = P\,t,
\qquad
\Delta W = W\,\frac{n \cdot 0.1}{100},
\qquad
\text{Costo} = c\,(W + \Delta W)
$$

donde $n$ es el número de centésimas de fp por debajo de la referencia y $c$ el precio del kWh.

*Solución.*

$$
W = 300\,\text{kW} \cdot 520\,\text{h} = 156\,000\,\text{kWh},
\qquad
n = \frac{0.85 - 0.80}{0.01} = 5
$$

$$
\Delta W = 156\,000 \cdot \frac{5 \cdot 0.1}{100} = 780\,\text{kWh},
\qquad
\text{Costo} = 0.06 \cdot 156\,780 = 9406.80\ \text{USD}
$$

*Verificación.*
Con los dos conceptos por separado: el cargo de energía es $0.06 \cdot 156\,000 = 9360$ USD y la multa, el 0.5 % de ese cargo, 46.80 USD; la suma es 9406.80 USD.
La carga toma $300/0.8 = 375$ kVA y $300\tan(\cos^{-1}0.8) = 225$ kVAR; para llegar a fp 0.85 la potencia reactiva debe bajar a $300\tan(\cos^{-1}0.85) = 185.9$ kVAR, lo que requiere un banco de 39.1 kVAR, por (11.59).
Con esta tarifa la multa es el 0.5 % de la factura; un cargo de demanda en kVA tiene más peso, como muestra la interpretación del ejemplo siguiente.

??? example "Código del ejemplo 11.18"

    === "Python"

        ```python title="ejemplo_11_18.py"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_18.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_11_18.m"
        --8<-- "src/course/apuntes/cap11/ejemplo_11_18.m"
        ```

#### Problema de práctica 11.18: un horno de inducción con crédito por factor de potencia

Un horno de inducción de 800 kW con fp 0.88 trabaja 20 h por día durante 26 días al mes; se pide la factura con la tarifa del ejemplo 11.18 (p. 488).
Respuesta del libro: USD 24 885.12.

*Planteo.*
La tarifa del ejemplo 11.18 cobra 6 centavos por kWh y, como el fp supera 0.85, corresponde un crédito del 0.1 % del cargo de energía por cada 0.01 de exceso.
El exceso es $0.88 - 0.85 = 0.03$, tres centésimas: un crédito del 0.3 %, que se expresa, como en el ejemplo, como una energía $\Delta W$ que se descuenta.

*Ecuaciones.*

$$
W = P\,t,
\qquad
\Delta W = W\,\frac{n \cdot 0.1}{100},
\qquad
\text{Costo} = c\,(W - \Delta W)
$$

*Solución.*

$$
W = 800\,\text{kW} \cdot 20\,\text{h} \cdot 26 = 416\,000\,\text{kWh},
\qquad
\Delta W = 416\,000 \cdot \frac{3 \cdot 0.1}{100} = 1248\,\text{kWh}
$$

$$
\text{Costo} = 0.06 \cdot (416\,000 - 1248) = 0.06 \cdot 414\,752 = 24\,885.12\ \text{USD}
$$

*Verificación.*
Con los dos conceptos por separado: el cargo de energía es $0.06 \cdot 416\,000 = 24\,960$ USD y el crédito, el 0.3 % de ese cargo, 74.88 USD; la diferencia es 24 885.12 USD.
Si el fp fuera exactamente 0.85 no habría crédito y la factura sería de 24 960 USD.

??? example "Código del problema de práctica 11.18"

    === "Python"

        ```python title="problema_de_practica_11_18.py"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_18.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_11_18.m"
        --8<-- "src/course/apuntes/cap11/problema_de_practica_11_18.m"
        ```

### Ejemplo propio 11.8: una factura con cargo por demanda y recargo por factor de potencia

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

*Planteo.*
La factura es (11.64) con un cargo fijo, un cargo por demanda, la energía en dos escalones y un recargo que depende del fp medio del mes.
El fp medio resulta de las energías activa y reactiva registradas; el banco se dimensiona con (11.59), con la potencia reactiva media de las horas de trabajo.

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

??? example "Código del ejemplo propio 11.8"

    === "Python"

        ```python title="propio_11_8.py"
        --8<-- "src/course/apuntes/cap11/propio_11_8.py"
        ```

    === "Octave"

        ```matlab title="propio_11_8.m"
        --8<-- "src/course/apuntes/cap11/propio_11_8.m"
        ```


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
