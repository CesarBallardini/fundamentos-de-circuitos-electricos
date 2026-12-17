# Capítulo 1: Conceptos básicos

Este capítulo establece el vocabulario de todo el libro.
Todavía no aparecen leyes que relacionen los elementos de un circuito entre sí: lo que se aprende son las magnitudes con las que se trabaja (carga, corriente, tensión, potencia y energía), cómo se mide cada una y, sobre todo, cómo se le asigna un signo.
También se presentan las fuentes ideales, independientes y controladas, que son los elementos activos con los que se modelan generadores, baterías y dispositivos electrónicos.

En una red eléctrica de potencia estas mismas ideas aparecen a otra escala.
Un generador es, en primera aproximación, una fuente de tensión; una carga es un elemento que absorbe potencia; y el estudio de flujo de potencia es un balance de potencias como el de la ecuación (1.8), escrito para cada barra de la red.
Por eso conviene dominar desde ahora la convención de signos: decidir si un elemento entrega o absorbe potencia es la pregunta que más se repite en todo el curso.

## Objetivos

Al terminar el capítulo se puede:

- escribir cualquier magnitud eléctrica en unidades del SI, con el prefijo adecuado;
- pasar de la carga a la corriente derivando, y de la corriente a la carga integrando;
- interpretar la polaridad de referencia de una tensión y el sentido de referencia de una corriente, incluidos los valores negativos;
- calcular la potencia instantánea y la energía de un elemento, y decidir con la convención pasiva si absorbe o entrega;
- verificar un resultado con el balance de potencia de todo el circuito;
- reconocer las fuentes independientes y los cuatro tipos de fuentes dependientes, y saber qué magnitud fija cada una;
- calcular consumos en kWh y el importe de una factura con tarifa por bloques.

## 1.1 Introducción

### Qué es un circuito

Un circuito eléctrico es un conjunto de elementos (baterías, lámparas, resistores, fuentes, conductores) unidos entre sí de manera que la energía pueda pasar de unos a otros.
El ejemplo mínimo es una linterna: una batería, una lámpara y dos conductores que cierran el camino (figura 1.1).

![Batería conectada por dos alambres a una lámpara; un rótulo «Corriente» con una flecha señala uno de los alambres.](img/cap01/fig-1-01.png)

En el otro extremo están circuitos como el receptor de radio de la figura 1.2 del libro, con decenas de componentes, que sin embargo se analizan con las mismas herramientas que el de la linterna.

### Qué significa analizar

El libro no se ocupa de diseñar aparatos sino de *analizar* circuitos: dado un circuito y sus excitaciones, encontrar las tensiones y corrientes de cada elemento.
Para eso hace falta primero un lenguaje común: las unidades (sección 1.2) y las magnitudes básicas (secciones 1.3 a 1.5).

!!! note "Por qué importa fuera de la electrónica"
    Un circuito es un modelo de cómo se transfiere energía entre partes de un sistema.
    Esa misma abstracción se usa para la red de transmisión: las líneas, los transformadores y las cargas se reemplazan por elementos de circuito, y la red entera se analiza con las técnicas de este libro.

*Libro: sección 1.1, figuras 1.1 y 1.2.*

## 1.2 Sistemas de unidades

### Las unidades básicas del SI

El libro presenta seis unidades básicas del Sistema Internacional (SI); todas las demás se obtienen combinándolas.
El SI tiene en realidad siete desde 1971: la que falta en la tabla es el mol (cantidad de sustancia), que en circuitos no se usa.

| Magnitud | Unidad | Símbolo |
|---|---|---|
| Longitud | metro | m |
| Masa | kilogramo | kg |
| Tiempo | segundo | s |
| Corriente eléctrica | ampere | A |
| Temperatura termodinámica | kelvin | K |
| Intensidad luminosa | candela | cd |

La corriente es la única magnitud eléctrica que figura entre las básicas.
Las demás unidades eléctricas del capítulo son derivadas:

| Magnitud | Unidad | Equivalencia |
|---|---|---|
| Carga | coulomb (C) | 1 C = 1 A·s |
| Energía | joule (J) | 1 J = 1 N·m |
| Tensión | volt (V) | 1 V = 1 J/C |
| Potencia | watt (W) | 1 W = 1 J/s = 1 V·A |

### Prefijos

Los prefijos multiplican la unidad por una potencia de 10 y evitan escribir muchos ceros.

| Prefijo | Símbolo | Factor | | Prefijo | Símbolo | Factor |
|---|---|---|---|---|---|---|
| exa | E | $10^{18}$ | | deci | d | $10^{-1}$ |
| peta | P | $10^{15}$ | | centi | c | $10^{-2}$ |
| tera | T | $10^{12}$ | | mili | m | $10^{-3}$ |
| giga | G | $10^{9}$ | | micro | μ | $10^{-6}$ |
| mega | M | $10^{6}$ | | nano | n | $10^{-9}$ |
| kilo | k | $10^{3}$ | | pico | p | $10^{-12}$ |
| hecto | h | $10^{2}$ | | femto | f | $10^{-15}$ |
| deca | da | $10^{1}$ | | atto | a | $10^{-18}$ |

Por ejemplo, $0.00047\,\text{A} = 470\,\mu\text{A}$, y una central de $1.2\times10^{9}\,\text{W}$ es una central de 1.2 GW.

!!! warning "Errores típicos"
    - Confundir m (mili, $10^{-3}$) con M (mega, $10^{6}$): entre 5 mW y 5 MW hay nueve órdenes de magnitud.
    - Escribir el prefijo k en mayúscula: el símbolo de kilo es k; K es el kelvin.
    - Mezclar prefijos dentro de un cálculo: conviene pasar todo a la unidad base, operar y sólo al final elegir el prefijo del resultado.

*Libro: sección 1.2, tablas 1.1 y 1.2.*

## 1.3 Carga y corriente

### Carga eléctrica

Todo fenómeno eléctrico, desde una descarga electrostática hasta la corriente de una línea, tiene su origen en la carga eléctrica, cuya unidad es el coulomb (C).
El electrón lleva una carga negativa y el protón una positiva de igual magnitud:

$$
e = -1.602\times10^{-19}\ \text{C}
$$

Tres hechos sobre la carga se usan con frecuencia:

1. **El coulomb es una unidad muy grande.** Hacen falta $1/(1.602\times10^{-19}) \approx 6.24\times10^{18}$ electrones para reunir 1 C; en un laboratorio las cargas típicas se miden en pC, nC o μC.
2. **La carga está cuantizada.** Toda carga que aparece en la naturaleza es un múltiplo entero de la carga del electrón.
3. **La carga se conserva.** Puede pasar de un cuerpo a otro, pero nunca aparece ni desaparece: el total de un sistema aislado no cambia.

### Corriente: carga en movimiento

Una batería conectada a los extremos de un conductor pone en movimiento sus cargas libres, y ese flujo ordenado es la corriente eléctrica.
La corriente es la rapidez con que la carga atraviesa una sección del conductor:

$$
i \triangleq \frac{dq}{dt} \tag{1.1}
$$

y su unidad es el ampere: $1\,\text{A} = 1\,\text{C/s}$.

El camino inverso se recorre integrando: la carga que pasa entre $t_0$ y $t$ es el área bajo la curva de la corriente,

$$
Q \triangleq \int_{t_0}^{t} i\,dt \tag{1.2}
$$

!!! tip "Derivar o integrar"
    Si el dato es $q(t)$ y se pide la corriente, se deriva.
    Si el dato es $i(t)$ y se pide la carga, se integra, y hace falta conocer la carga en algún instante (o el intervalo) para fijar la constante.
    Si $i(t)$ es una gráfica a tramos, la integral es la suma de áreas de rectángulos y triángulos, con su signo.

### Sentido de la corriente

En un metal los portadores que se mueven son electrones, pero por convención el sentido de la corriente es el que tendrían cargas *positivas*, es decir, el opuesto al del movimiento de los electrones (figura 1.3).
El libro lo resume así: «Por convención se considera al flujo de corriente como el movimiento de cargas positivas» (p. 6).

![Conductor conectado a una batería: dentro del conductor los electrones avanzan hacia la izquierda, mientras que la corriente I se indica hacia la derecha en el cable superior.](img/cap01/fig-1-03.png)

La flecha que se dibuja junto a un elemento es un **sentido de referencia**, no una afirmación sobre hacia dónde circula la carga.
Si el cálculo da una corriente negativa, la carga positiva circula en sentido contrario a la flecha.
Por eso una corriente de $-5\,\text{A}$ con la flecha en un sentido describe exactamente lo mismo que $+5\,\text{A}$ con la flecha invertida (figura 1.5).

![Dos tramos de conductor: a) flecha hacia arriba rotulada 5 A; b) flecha hacia abajo rotulada −5 A.](img/cap01/fig-1-05.png)

### Corriente continua y corriente alterna

- **Corriente directa o continua (cd):** su valor no cambia con el tiempo. Se escribe con mayúscula, $I$.
- **Corriente alterna (ca):** varía en forma senoidal con el tiempo. Se escribe con minúscula, $i$ o $i(t)$.

La minúscula se usa, en general, para cualquier magnitud que dependa del tiempo; la mayúscula queda reservada para valores constantes.
La red eléctrica domiciliaria es de ca (50 Hz en la Argentina, 60 Hz en otros países); las baterías entregan cd.

![Dos gráficas de corriente en función del tiempo: a) una recta horizontal de valor constante I; b) una senoide i que oscila alrededor de cero.](img/cap01/fig-1-04.png)

### Ejemplo: de la carga a la corriente y de vuelta

**Enunciado.**
La carga que entra por un terminal de un elemento es $q(t) = 4\left(1 - e^{-5t}\right)\ \text{mC}$ para $t \ge 0$.
Hallar la corriente $i(t)$ y sus valores en $t = 0$ y en $t = 0.2\ \text{s}$; calcular la carga que entra entre $t = 0$ y $t = 0.2\ \text{s}$, y a cuántas cargas elementales equivale.

**Planteo.**
La carga crece desde cero y se acerca a 4 mC, como la de un capacitor que se carga.
Su pendiente es grande al principio y casi nula después, así que la corriente debería comenzar en un máximo y decaer.

**Solución.**
Derivando con la ecuación (1.1), y recordando que mC/s es mA:

$$
i(t) = \frac{dq}{dt} = 4\cdot 5\,e^{-5t} = 20\,e^{-5t}\ \text{mA}
$$

En los instantes pedidos, $i(0) = 20\ \text{mA}$ e $i(0.2) = 20\,e^{-1} \approx 7.36\ \text{mA}$.

La carga transferida se obtiene de la ecuación (1.2):

$$
Q = \int_{0}^{0.2} 20\,e^{-5t}\,dt = \left[-4\,e^{-5t}\right]_{0}^{0.2} = 4\left(1 - e^{-1}\right) \approx 2.53\ \text{mC}
$$

En número de cargas elementales:

$$
n = \frac{2.53\times10^{-3}\ \text{C}}{1.602\times10^{-19}\ \text{C}} \approx 1.58\times10^{16}
$$

**Verificación.**
El resultado coincide con $q(0.2) - q(0) = 4(1 - e^{-1})$ mC, como debe ser: integrar la derivada devuelve la diferencia de la función original.
Integrando hasta $t \to \infty$ se obtiene 4 mC, el valor final de $q(t)$.

### Ejemplos 1.1 a 1.3 del libro

Los tres primeros ejemplos del libro aplican las definiciones de esta sección con otros números; ninguno tiene figura.

- **Ejemplo 1.1 (p. 8): la carga de 4600 electrones.** Cada electrón aporta $-1.602\times10^{-19}$ C, así que entre todos suman $4600 \times (-1.602\times10^{-19}) = -7.369\times10^{-16}\ \text{C}$, menos de un femtocoulomb.

    ??? example "Código del ejemplo 1.1"

        === "Python"

            ```python title="ejemplo_1_1.py"
            --8<-- "docs/apuntes/src/cap01/ejemplo_1_1.py"
            ```

        === "Octave"

            ```matlab title="ejemplo_1_1.m"
            --8<-- "docs/apuntes/src/cap01/ejemplo_1_1.m"
            ```

- **Ejemplo 1.2 (p. 8): de la carga a la corriente.** Con $q = 5t\operatorname{sen}(4\pi t)$ mC, la regla del producto da $i = 5\operatorname{sen}(4\pi t) + 20\pi t\cos(4\pi t)$ mA. En $t = 0.5$ s el seno vale 0 y el coseno 1, de modo que $i = 10\pi \approx 31.42\ \text{mA}$.

    ??? example "Código del ejemplo 1.2"

        === "Python"

            ```python title="ejemplo_1_2.py"
            --8<-- "docs/apuntes/src/cap01/ejemplo_1_2.py"
            ```

        === "Octave"

            ```matlab title="ejemplo_1_2.m"
            --8<-- "docs/apuntes/src/cap01/ejemplo_1_2.m"
            ```

- **Ejemplo 1.3 (p. 9): de la corriente a la carga.** Con $i = 3t^2 - t$ A, la carga que entra entre 1 s y 2 s es $\left[t^3 - t^2/2\right]_1^2 = 6 - 0.5 = 5.5\ \text{C}$.

??? example "Código del ejemplo 1.3"

    === "Python"

        ```python title="ejemplo_1_3.py"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_3.m"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_3.m"
        ```

*Libro: sección 1.3, ecuaciones (1.1) y (1.2), figuras 1.3–1.5, ejemplos 1.1–1.3.*

## 1.4 Tensión

### Definición

Llevar cargas de un punto a otro requiere energía, y en la figura 1.3 la aporta la batería.
La tensión (o diferencia de potencial) entre dos puntos $a$ y $b$ mide ese trabajo por unidad de carga:

$$
v_{ab} \triangleq \frac{dw}{dq} \tag{1.3}
$$

con $w$ en joules y $q$ en coulombs, de modo que $1\,\text{V} = 1\,\text{J/C}$.
Una tensión de 12 V significa que cada coulomb que pasa de un punto al otro intercambia 12 J de energía.

### Polaridad de referencia

Los signos $+$ y $-$ que se dibujan en los extremos de un elemento definen la referencia: $v_{ab}$ es el potencial del punto $a$ medido respecto del punto $b$.
Invertir el orden de los subíndices cambia el signo:

$$
v_{ab} = -v_{ba} \tag{1.4}
$$

![Dos elementos entre los puntos a y b: a) tensión de 9 V con el + en a; b) tensión de −9 V con el + en b.](img/cap01/fig-1-07.png)

En la figura 1.7 los dos dibujos describen la misma tensión: $a$ está 9 V por encima de $b$.
Recorriendo de $a$ hacia $b$ hay una **caída** de 9 V; recorriendo de $b$ hacia $a$, una **subida** de 9 V.

!!! warning "Corriente *por*, tensión *entre*"
    La corriente circula *por* un elemento (entra por un terminal y sale por el otro).
    La tensión existe *entre* dos puntos, por ejemplo entre los dos terminales de un elemento.
    Hablar de «la tensión que pasa por un resistor» es un error de concepto que más adelante lleva a errores de cálculo.

### Señales

Cuando una tensión o una corriente se usa para llevar información (audio, datos, una medición) se la llama señal.
Se mantiene la misma convención de notación que para la corriente: $V$ para una tensión constante (la de una batería) y $v$ para una que varía con el tiempo (la de un generador de ca).

### Ejemplo 1.4 del libro: la tensión de una lámpara

Una fuente hace circular 2 A constantes durante 10 s por una lámpara, que convierte 2.3 kJ en luz y calor; se pide la tensión de la lámpara (p. 12).
El libro lo ubica en la sección 1.5, pero lo que aplica es la definición (1.3).
Por la lámpara pasan $\Delta q = 2 \times 10 = 20\ \text{C}$, y cada coulomb entrega $\Delta w / \Delta q = 2300 / 20 = 115\ \text{J}$: la tensión es de 115 V.

??? example "Código del ejemplo 1.4"

    === "Python"

        ```python title="ejemplo_1_4.py"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_4.m"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_4.m"
        ```

*Libro: sección 1.4, ecuaciones (1.3) y (1.4), figuras 1.6 y 1.7; ejemplo 1.4 (sección 1.5).*

## 1.5 Potencia y energía

### Potencia instantánea

Las lámparas, los motores y las estufas se venden por su potencia, y la distribuidora cobra por energía; hacen falta, entonces, dos magnitudes más, que se derivan de las anteriores.
La potencia es la rapidez con que se entrega o se absorbe energía:

$$
p \triangleq \frac{dw}{dt} \tag{1.5}
$$

Aplicando la regla de la cadena con las definiciones (1.1) y (1.3):

$$
p = \frac{dw}{dt} = \frac{dw}{dq}\cdot\frac{dq}{dt} = v\,i \tag{1.6}
$$

$$
p = v\,i \tag{1.7}
$$

Basta multiplicar dos lecturas, la de un voltímetro conectado entre los terminales y la de un amperímetro intercalado en el camino de la corriente, para conocer la potencia del elemento.
Como $v$ e $i$ pueden variar con el tiempo, $p$ es la **potencia instantánea**.

### Convención pasiva de signos

El producto $vi$ sólo tiene sentido si se fija cómo están orientadas las referencias de $v$ y de $i$.
La **convención pasiva** elige la corriente de modo que entre al elemento por el terminal marcado $+$; con esa elección, $p = vi$ es la potencia que el elemento **absorbe**.

![Elemento con tensión v, + arriba: a) la corriente i entra por el terminal +, y p = +vi; b) la corriente i sale por el terminal +, y p = −vi.](img/cap01/fig-1-08.png)

- Si la corriente de referencia entra por el $+$ (figura 1.8a): $p = +vi$.
- Si la corriente de referencia entra por el $-$, o sale por el $+$ (figura 1.8b): $p = -vi$.
- Si el resultado es positivo, el elemento absorbe potencia; si es negativo, la entrega al resto del circuito.

Los cuatro casos de las figuras 1.9 y 1.10, con un elemento de 4 V y una corriente de 3 A, se resumen así:

| La corriente de 3 A… | Cálculo | Resultado |
|---|---|---|
| entra por el $+$ (fig. 1.9a y b) | $p = +4\cdot 3$ | absorbe 12 W |
| entra por el $-$ (fig. 1.10a y b) | $p = -4\cdot 3$ | absorbe $-12$ W, es decir, entrega 12 W |

![Figura 1.9: dos elementos de 4 V; en a) la corriente de 3 A entra por el terminal + de arriba; en b) el + está abajo y la corriente sale por el − de arriba, de modo que también entra por el +.](img/cap01/fig-1-09.png)

![Figura 1.10: dos elementos de 4 V; en a) la corriente de 3 A sale por el terminal + de arriba; en b) entra por el − de arriba. En los dos casos entra por el −.](img/cap01/fig-1-10.png)

En la figura 1.9b la flecha está junto al terminal $-$ pero apunta hacia afuera del elemento: la corriente sale por el $-$, es decir, entra por el $+$.

En general, absorber una potencia negativa es lo mismo que entregar la potencia positiva correspondiente.

!!! tip "Procedimiento para aplicar la convención pasiva"
    1. Observar por qué terminal entra la flecha de la corriente.
    2. Si entra por el $+$, escribir $p = vi$; si entra por el $-$, escribir $p = -vi$.
    3. Reemplazar los valores **con su signo** y leer el signo del resultado.

!!! note "Convención de generador"
    En sistemas de potencia es habitual usar la convención contraria (llamada a veces convención activa o de generador): la corriente se toma saliendo por el $+$, y entonces $p = vi$ es la potencia **entregada**.
    Por eso en un flujo de potencia la generación de una barra se cuenta como inyección positiva.
    Ninguna de las dos convenciones es más correcta; lo importante es declarar cuál se usa y no mezclarlas.

### Conservación de la energía

Como la energía se conserva, en cada instante la suma algebraica de las potencias de todos los elementos de un circuito vale cero:

$$
\sum p = 0 \tag{1.8}
$$

Dicho de otro modo, la potencia que entregan unos elementos es exactamente la que absorben los demás.
Esta ecuación es la verificación más útil del curso: si al final de un ejercicio las potencias no suman cero, hay un error.

### Energía

La energía que absorbe un elemento entre $t_0$ y $t$ es la integral de su potencia:

$$
w = \int_{t_0}^{t} p\,dt = \int_{t_0}^{t} v\,i\,dt \tag{1.9}
$$

Se mide en joules, pero las distribuidoras usan el watt-hora y el kilowatt-hora:

$$
1\ \text{Wh} = 3600\ \text{J}, \qquad 1\ \text{kWh} = 3.6\ \text{MJ}
$$

Si la potencia es constante, la integral se reduce a $w = p\,\Delta t$: una estufa de 2 kW encendida 3 h consume 6 kWh.

Las unidades se combinan de manera directa.
Una batería de teléfono de 3.85 V y 4000 mAh guarda $4\ \text{A} \times 3600\ \text{s} = 14\,400\ \text{C}$, y multiplicando por la tensión, unos $55.4\ \text{kJ} = 15.4\ \text{Wh}$.
Con un consumo medio de 1.1 W duraría unas 14 h.

!!! warning "Potencia no es energía"
    El kW mide la rapidez con que se usa la energía; el kWh mide la energía usada.
    «Consumí 300 kW este mes» mezcla las dos ideas: lo que se consume en un mes son kWh.

### Ejemplo: una potencia que cambia de signo

**Enunciado.**
Por un elemento circula $i = 2\,\operatorname{sen}(\pi t)\ \text{A}$, que entra por su terminal $+$, y la tensión entre sus terminales es $v = 5\cos(\pi t)\ \text{V}$.
Escribir $p(t)$, evaluarla en $t = 0.125\ \text{s}$ y en $t = 0.75\ \text{s}$, y calcular la energía absorbida entre 0 y 0.5 s y entre 0 y 1 s.

**Planteo.**
La corriente entra por el $+$, así que se aplica la convención pasiva sin cambios: $p = vi$ es la potencia absorbida.
La tensión y la corriente están desfasadas un cuarto de período (cuando una es máxima la otra vale cero), y eso hará que el producto cambie de signo.

**Solución.**
Con la identidad $\operatorname{sen}x\cos x = \tfrac12\operatorname{sen}2x$:

$$
p(t) = v\,i = 10\,\operatorname{sen}(\pi t)\cos(\pi t) = 5\,\operatorname{sen}(2\pi t)\ \text{W}
$$

- $p(0.125) = 5\,\operatorname{sen}(\pi/4) \approx 3.54\ \text{W}$: el elemento absorbe.
- $p(0.75) = 5\,\operatorname{sen}(1.5\pi) = -5\ \text{W}$: el elemento entrega 5 W.

Con la ecuación (1.9):

$$
w_{0\to0.5} = \int_{0}^{0.5} 5\,\operatorname{sen}(2\pi t)\,dt = \frac{5}{2\pi}\left[-\cos(2\pi t)\right]_{0}^{0.5} = \frac{5}{\pi} \approx 1.59\ \text{J}
$$

$$
w_{0\to1} = \int_{0}^{1} 5\,\operatorname{sen}(2\pi t)\,dt = 0
$$

**Interpretación.**
Durante medio segundo el elemento acumula 1.59 J y durante el medio segundo siguiente los devuelve: en un período completo no consume nada.
Así se comportan los inductores y los capacitores (capítulo 6); un resistor, en cambio, nunca tiene potencia negativa, como muestra el ejemplo siguiente.
El ejemplo 1.5 del libro, más abajo, compara un elemento con $v$ proporcional a $i$ y otro con $v$ proporcional a $di/dt$.

### Ejemplo: un resistor en la red de 50 Hz

**Enunciado.**
Un calefactor se conecta a la red; su tensión es $v = 300\cos(100\pi t)\ \text{V}$ y la corriente que entra por su terminal $+$ es $i = 4\cos(100\pi t)\ \text{A}$.
Hallar $p(t)$, la energía que absorbe en un período, su potencia media y la energía que consume en 3 h de uso.

![Lazo con dos elementos. A la izquierda, la red de 50 Hz como fuente senoidal de tensión v = 300 cos(100πt) V, con el + arriba; a la derecha, el calefactor como un resistor con su tensión v, el + arriba y el − abajo. La corriente i = 4 cos(100πt) A circula por el conductor superior desde la fuente hacia el calefactor y entra por su terminal +.](img/cap01/esquema-calefactor-red.png)

**Planteo.**
Tensión y corriente están en fase (suben y bajan juntas), de modo que su producto nunca es negativo.
El período de una señal de 50 Hz es $T = 1/50 = 20\ \text{ms}$.

**Solución.**
Con la identidad $\cos^2 x = \tfrac12(1 + \cos 2x)$:

$$
p(t) = v\,i = 1200\cos^2(100\pi t) = 600 + 600\cos(200\pi t)\ \text{W}
$$

La potencia oscila entre 0 W y 1200 W, al doble de la frecuencia de la red.
En un período, el término coseno integra cero y queda sólo el término constante:

$$
w_T = \int_{0}^{0.02} p\,dt = 600 \times 0.02 = 12\ \text{J}
$$

La potencia media es $w_T / T = 12 / 0.02 = 600\ \text{W}$, y en 3 h el calefactor consume

$$
w = 600\ \text{W} \times 3\ \text{h} = 1800\ \text{Wh} = 1.8\ \text{kWh} = 6.48\ \text{MJ}
$$

**Verificación.**
$p(t) \ge 0$ en todo instante: el elemento siempre absorbe, como corresponde a un resistor.
El valor medio, 600 W, es la mitad del pico de 1200 W; esta relación entre valor medio y valor máximo se formaliza en el capítulo 11 con los valores eficaces.

### Ejemplo 1.5 del libro: la misma corriente con dos leyes

Por un elemento entra $i = 5\cos(60\pi t)$ A por el terminal $+$, y se pide la potencia en $t = 3$ ms para dos leyes distintas del elemento (pp. 12–13).
En ese instante el ángulo vale $60\pi \times 0.003 = 0.18\pi$, es decir, 32.4°.

- **a) $v = 3i$**, un resistor de 3 Ω: $p = 3i^2 = 75\cos^2(60\pi t)$ W, que en $t = 3$ ms vale $75\cos^2(0.18\pi) \approx 53.47\ \text{W}$ (el libro redondea la última cifra y escribe 53.48 W), positiva como en todo resistor.
- **b) $v = 3\,di/dt$**, un inductor de 3 H (capítulo 6): $v = -900\pi\operatorname{sen}(60\pi t)$ V y $p = -4500\pi\operatorname{sen}(60\pi t)\cos(60\pi t) = -2250\pi\operatorname{sen}(120\pi t)$ W, que en $t = 3$ ms vale $-2250\pi\operatorname{sen}(0.36\pi) \approx -6.396\ \text{kW}$: en ese instante el elemento devuelve energía, como el del ejemplo «una potencia que cambia de signo».

??? example "Código del ejemplo 1.5"

    === "Python"

        ```python title="ejemplo_1_5.py"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_5.m"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_5.m"
        ```

!!! warning "Errata del libro"
    El ejemplo 1.5, p. 13, dice $p = v_i$ en el caso a), con $i$ como subíndice; debe decir $p = vi$, porque es el producto de la tensión por la corriente.

### Ejemplo 1.6 del libro: la energía de una lámpara

Una lámpara de 100 W encendida 2 h consume $w = p\,\Delta t = 100 \times 7200 = 720\,000\ \text{J} = 720\ \text{kJ}$; sin pasar a segundos, $100\ \text{W} \times 2\ \text{h} = 200\ \text{Wh} = 0.2\ \text{kWh}$ (p. 13).
Las dos cifras son la misma energía, porque 1 Wh son 3600 J.

??? example "Código del ejemplo 1.6"

    === "Python"

        ```python title="ejemplo_1_6.py"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_6.m"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_6.m"
        ```

*Libro: sección 1.5, ecuaciones (1.5)–(1.9), figuras 1.8–1.10, ejemplos 1.5 y 1.6.*

## 1.6 Elementos de circuito

### Elementos pasivos y activos

- Un elemento **pasivo** no puede entregar, en total, más energía de la que recibió: resistores, capacitores e inductores.
- Un elemento **activo** puede aportar energía neta al circuito: generadores, baterías, amplificadores operacionales.

De los elementos activos, los que más se usan en los modelos son las fuentes, que pueden ser independientes o dependientes.

### Fuentes independientes ideales

Una fuente independiente ideal impone el valor de una tensión o de una corriente, sin importar lo que se le conecte.

- La **fuente de tensión ideal** mantiene la tensión fijada entre sus terminales; la corriente que circula por ella la decide el resto del circuito.
- La **fuente de corriente ideal** mantiene la corriente fijada; la tensión entre sus terminales la decide el resto del circuito.

![Símbolos de fuente de tensión independiente: a) círculo con + y −, para tensión constante o variable; b) símbolo de batería con V, sólo para tensión constante.](img/cap01/fig-1-11.png)

![Símbolo de fuente de corriente independiente: círculo con una flecha que indica el sentido de la corriente i.](img/cap01/fig-1-12.png)

El círculo con $+$ y $-$ (figura 1.11a) sirve para cualquier tensión, constante o variable; el símbolo de batería (figura 1.11b) se reserva para tensiones constantes.
La fuente de corriente se dibuja con una flecha que marca el sentido de referencia (figura 1.12).

Baterías y generadores reales se aproximan bien con fuentes de tensión ideales mientras la corriente que entregan no sea demasiado grande.
Como una fuente ideal sostiene su valor frente a cualquier carga, en el modelo puede entregar una potencia ilimitada; el libro lo señala: «Así, en teoría una fuente ideal podría suministrar un monto infinito de energía» (p. 16).

!!! warning "Las fuentes también absorben"
    Una fuente no siempre entrega potencia.
    Una batería que se está cargando es una fuente de tensión por la que la corriente entra por el $+$: absorbe potencia.
    El signo se decide con la convención pasiva, igual que para cualquier otro elemento.

### Fuentes dependientes (controladas)

En una fuente dependiente el valor que impone es proporcional a una tensión o a una corriente de *otra* parte del circuito.
Se dibujan con un rombo: con $+$ y $-$ si son de tensión, con una flecha si son de corriente (figura 1.13).

![Símbolos en forma de rombo: a) fuente de tensión dependiente, con + y −; b) fuente de corriente dependiente, con una flecha.](img/cap01/fig-1-13.png)

Combinando lo que se controla (tensión o corriente) con lo que se impone (tensión o corriente) resultan cuatro tipos:

| Sigla | Nombre | Impone | Variable de control | Ganancia y unidad |
|---|---|---|---|---|
| FTCT | fuente de tensión controlada por tensión | $v = \mu\,v_x$ | tensión $v_x$ | $\mu$, adimensional |
| FTCC | fuente de tensión controlada por corriente | $v = r\,i_x$ | corriente $i_x$ | $r$, en Ω |
| FCCT | fuente de corriente controlada por tensión | $i = g\,v_x$ | tensión $v_x$ | $g$, en S |
| FCCC | fuente de corriente controlada por corriente | $i = \beta\,i_x$ | corriente $i_x$ | $\beta$, adimensional |

Con ellas se forman los modelos lineales de transistores y amplificadores operacionales (capítulo 5).

![Circuito con una batería de 5 V, elementos A, B y C, y a la derecha una fuente de tensión en rombo de valor 10i, donde i es la corriente que baja por C.](img/cap01/fig-1-14.png)

En la figura 1.14 la fuente de la derecha impone una tensión de $10i$ volts, donde $i$ es la corriente por el elemento $C$: es una FTCC con $r = 10\ \Omega$.
Que el control sea una corriente no convierte a la fuente en una fuente de corriente; lo que indica el tipo de fuente es el símbolo: polaridad $+/-$ indica tensión, flecha indica corriente.

### Ejemplo 1.7 del libro: balance de potencia con una fuente controlada

**Enunciado (resumido).**
En el circuito de la figura 1.15 se conocen todas las tensiones y corrientes; hay que hallar la potencia de cada uno de sus cuatro elementos y decir cuáles entregan (pp. 16–17).

![Circuito con una fuente de tensión de 20 V (p1), un elemento superior con 12 V (+ a la izquierda) recorrido por I = 5 A hacia la derecha (p2), un elemento vertical con 8 V (+ arriba) por el que bajan 6 A (p3) y una fuente de corriente dependiente de valor 0.2I con flecha hacia arriba (p4).](img/cap01/fig-1-15.png)

El PDF del libro muestra dos rótulos incompletos, «2» en lugar de $p_2$ y «0.2» en lugar de $0.2I$; en la figura se restituyeron a partir del texto del ejemplo.
$I = 5\ \text{A}$ es la corriente del elemento 2, la misma que recorre la fuente de 20 V, que está en serie con él.

**Planteo.**
Para cada elemento se observa si la corriente entra por el $+$ o por el $-$.
La fuente controlada y el elemento 3 están conectados a los mismos dos nodos, así que comparten la tensión de 8 V con el $+$ arriba.

**Solución.**

| Elemento | Tensión | Corriente y terminal | Potencia absorbida | Estado |
|---|---|---|---|---|
| 1: fuente de 20 V | 20 V | 5 A, sale por el $+$ | $-20\cdot5 = -100$ W | entrega 100 W |
| 2: elemento serie | 12 V | 5 A, entra por el $+$ | $12\cdot5 = 60$ W | absorbe |
| 3: elemento vertical | 8 V | 6 A, entra por el $+$ | $8\cdot6 = 48$ W | absorbe |
| 4: fuente $0.2I$ | 8 V | $0.2\cdot5 = 1$ A, sale por el $+$ | $-8\cdot1 = -8$ W | entrega 8 W |

**Verificación.**

$$
p_1 + p_2 + p_3 + p_4 = -100 + 60 + 48 - 8 = 0
$$

Las dos fuentes entregan 108 W y los dos elementos pasivos absorben 108 W, como exige la ecuación (1.8).

??? example "Código del ejemplo 1.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_1_7.py"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_7.m"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_7.m"
        ```

### Ejemplo: una fuente que absorbe potencia

**Enunciado.**
Cuatro elementos están conectados entre los mismos dos nodos $a$ y $b$, de modo que todos tienen $v_{ab} = 10\ \text{V}$ (el $+$ en $a$):

| Elemento | Tipo | Corriente |
|---|---|---|
| 1 | fuente de corriente independiente | 6 A, sale del elemento por $a$ |
| 2 | resistor | $i_x = 4\ \text{A}$, entra al elemento por $a$ |
| 3 | FCCC de valor $0.5\,i_x$ | sale del elemento por $a$ |
| 4 | fuente de tensión independiente de 10 V, $+$ en $a$ | desconocida |

![Cuatro ramas verticales en paralelo entre el conductor superior, nodo a, y el inferior, nodo b. De izquierda a derecha: 1, fuente de corriente independiente de 6 A con la flecha hacia a; 2, resistor con la tensión v_ab, el + en a, y la corriente i_x = 4 A que baja desde a; 3, fuente de corriente controlada (rombo) de valor 0.5 i_x con la flecha hacia a; 4, fuente de tensión de 10 V con el + en a.](img/cap01/esquema-fuente-que-absorbe.png)

Hallar la potencia de cada elemento y la corriente de la fuente de tensión, y decir si esa fuente entrega o absorbe.

**Planteo.**
Todavía no se dispone de las leyes de Kirchhoff (capítulo 2), pero no hacen falta: con tres potencias conocidas, la cuarta se obtiene de la ecuación (1.8).
Como en toda fuente de tensión ideal, su corriente no es un dato sino una consecuencia del resto del circuito.

**Solución.**
Para cada elemento, «entra por $a$» equivale a «entra por el $+$».

- $p_1 = -10\cdot 6 = -60\ \text{W}$: la fuente de corriente entrega 60 W.
- $p_2 = 10\cdot 4 = 40\ \text{W}$: el resistor absorbe 40 W.
- La FCCC vale $0.5\cdot 4 = 2\ \text{A}$ y sale por el $+$: $p_3 = -10\cdot 2 = -20\ \text{W}$, entrega 20 W.

Del balance de potencia:

$$
p_4 = -(p_1 + p_2 + p_3) = -(-60 + 40 - 20) = 40\ \text{W}
$$

La potencia es positiva, así que la fuente de 10 V absorbe 40 W; su corriente es $40/10 = 4\ \text{A}$ y entra por su terminal $+$.

**Verificación.**
Adelantando la ley de corrientes de Kirchhoff: al nodo $a$ llegan $6 + 2 = 8\ \text{A}$ desde las dos fuentes de corriente, y salen $4 + 4 = 8\ \text{A}$ hacia el resistor y la fuente de tensión.
La fuente de tensión se comporta como una batería en carga: es un elemento activo que, en este circuito, recibe energía.

*Libro: sección 1.6, figuras 1.11–1.15, ejemplo 1.7 (p. 16).*

## 1.7 Aplicaciones

Esta sección es optativa en el libro; sirve para ver las definiciones aplicadas a dos situaciones concretas.

### Tubo de rayos catódicos

En el tubo de un televisor antiguo (figuras 1.17 y 1.18 del libro) un cañón emite un haz de electrones que una tensión elevada acelera hacia la pantalla, y dos pares de placas lo desvían para barrer la imagen.
El haz es una corriente aunque no circule por un cable: si llegan $n$ electrones por segundo, la corriente vale $|i| = n\,|e|$, con sentido opuesto al del movimiento de los electrones.
La potencia que la fuente de aceleración entrega al haz es el producto de esa corriente por la tensión de aceleración.

![Esquema simplificado de un tubo de rayos catódicos: la flecha q indica el avance de la carga del haz hacia la pantalla, la flecha i apunta en sentido contrario y una fuente Vo acelera el haz.](img/cap01/fig-1-18.png)

Por ejemplo, con $5\times10^{14}$ electrones por segundo y 20 kV de aceleración:

$$
|i| = 5\times10^{14} \times 1.602\times10^{-19} \approx 8.01\times10^{-5}\ \text{A} = 80.1\ \mu\text{A}, \qquad p = 20\,000 \times 8.01\times10^{-5} \approx 1.60\ \text{W}
$$

El ejemplo 1.8 del libro (p. 18) hace el cálculo inverso: parte de la potencia del haz y obtiene la tensión necesaria: con $10^{15}$ electrones por segundo, $|i| = 0.16\ \text{mA}$, y para 4 W hacen falta $V_o = 4/(1.6\times10^{-4}) = 25\ \text{kV}$.

??? example "Código del ejemplo 1.8"

    === "Python"

        ```python title="ejemplo_1_8.py"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_8.m"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_8.m"
        ```

!!! warning "Errata del libro"
    El ejemplo 1.8, p. 18, dice que el electrón fluye en dirección opuesta al flujo de electrones; debe decir que la corriente circula en sentido opuesto al movimiento de los electrones, porque eso indica el signo negativo de $i$ y eso muestra la figura 1.18.

### Factura de electricidad

La factura tiene dos partes: un cargo fijo, que se paga aunque el consumo sea nulo porque la conexión a la red tiene su propio costo, y un cargo por la **energía** medida en kWh (el libro deja de lado, por ahora, los cargos por demanda y por factor de potencia).
En la tabla 1.3 del libro, el calentador de agua es, con amplia diferencia, el mayor consumo mensual de un hogar típico.
En una tarifa **por bloques** el precio del kWh depende del tramo de consumo: el consumo se reparte entre los bloques en orden, y cada parte se paga a su precio.

### Ejemplo: tarifa por bloques

**Enunciado.**
Una tarifa residencial cobra un cargo fijo de USD 8.50, los primeros 150 kWh a USD 0.14, los 250 kWh siguientes a USD 0.11 y el resto a USD 0.08.
Calcular la factura de un mes con 520 kWh, el costo medio del kWh y el costo del kWh número 521.

**Planteo.**
Los primeros 150 kWh van al primer bloque, los 250 siguientes completan el segundo (hasta 400 kWh), y los $520 - 400 = 120$ kWh restantes van al tercero.

**Solución.**

| Concepto | kWh | Precio (USD/kWh) | Importe (USD) |
|---|---|---|---|
| Cargo fijo | — | — | 8.50 |
| Bloque 1 | 150 | 0.14 | 21.00 |
| Bloque 2 | 250 | 0.11 | 27.50 |
| Bloque 3 | 120 | 0.08 | 9.60 |
| **Total** | **520** | | **66.60** |

El costo medio es $66.60 / 520 \approx 0.128$ USD/kWh, mientras que un kWh adicional cuesta sólo USD 0.08 (el precio del último bloque).

**Verificación.**
Los kWh de los tres bloques suman $150 + 250 + 120 = 520$.

!!! warning "Error típico"
    Aplicar a todo el consumo el precio del bloque en el que cae el total: $520 \times 0.08 + 8.50 = 50.10$ USD, un resultado incorrecto.

!!! note "Costo medio y costo marginal"
    El costo medio reparte todo el importe entre todos los kWh; el costo marginal es lo que cuesta un kWh más.
    La distinción reaparece en la operación de sistemas de potencia, donde el despacho de generación y los precios de la energía se deciden con costos marginales.

### Ejemplo 1.9 del libro: una factura de 700 kWh

Una casa consume 700 kWh en un mes con un cargo fijo de USD 12.00, los primeros 100 kWh a 16 centavos, los 200 siguientes a 10 centavos y lo que pasa de 300 kWh a 6 centavos (p. 19).
Los bloques reciben 100, 200 y 400 kWh e importan $16 + 20 + 24 = 60$ USD; con el cargo fijo la factura es de USD 72.00, y el costo medio, $72/700 \approx 0.103$ USD/kWh, unos 10.3 centavos, mientras que un kWh más costaría 6 centavos.

??? example "Código del ejemplo 1.9"

    === "Python"

        ```python title="ejemplo_1_9.py"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_9.m"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_9.m"
        ```

!!! warning "Errata del libro"
    El ejemplo 1.9, p. 19, dice «0.16/kWh centavos de dólar» (y lo mismo con 0.10 y 0.06); debe decir 0.16 dólares, o 16 centavos, por kWh, porque con 16 centavos por kWh los primeros 100 kWh importan los 16 dólares que da el libro.

!!! warning "Errata del libro"
    El ejemplo 1.9, p. 19, dice que el costo promedio es de 10.2 centavos/kWh; debe decir 10.3 centavos/kWh, porque $72/700 = 0.1029$ dólares por kWh.

*Libro: sección 1.7, figuras 1.17 y 1.18, tabla 1.3, ejemplos 1.8 (p. 18) y 1.9 (p. 19).*

## 1.8 Solución de problemas

### Un método en seis pasos

El libro propone un procedimiento general, útil tanto en un examen como en un problema de ingeniería real:

1. **Definir el problema.** Entender qué se pide y detectar datos que faltan o son ambiguos; si hace falta, preguntar.
2. **Reunir lo que se sabe.** Dibujar el circuito, rotular cada tensión y cada corriente con su referencia, anotar los datos.
3. **Elegir el camino.** Enumerar los métodos posibles (y las herramientas, como un simulador) y elegir el que requiere menos trabajo y tiene menos riesgo de error.
4. **Resolver.** Plantear las ecuaciones en forma literal antes de reemplazar números, y documentar el procedimiento.
5. **Verificar.** Comprobar el resultado por otra vía: un balance de potencia, otra ley, un caso límite, las unidades.
6. **Decidir.** Si el resultado es satisfactorio, se presenta; si no, se vuelve al paso 3 con otro método.

```mermaid
flowchart TD
    A["1. Definir el problema"] --> B["2. Reunir lo que se sabe"]
    B --> C["3. Elegir un método"]
    C --> D["4. Resolver"]
    D --> E["5. Verificar"]
    E --> F{"6. ¿Es satisfactoria?"}
    F -- "sí" --> G["Presentar la solución"]
    F -- "no" --> C
```

!!! tip "La verificación de menor costo"
    En casi todos los problemas del libro, una vez conocidas las tensiones y corrientes, sumar las potencias de todos los elementos lleva un minuto y detecta la mayoría de los errores de signo.

### Ejemplo 1.10 del libro: el método aplicado

**Enunciado (resumido).**
Encontrar la corriente por el resistor de 8 Ω de un circuito con dos fuentes de tensión (5 V y 3 V) y resistores de 2 Ω, 8 Ω y 4 Ω (figuras 1.19 a 1.21).

**Paso 1.**
En el enunciado original no se indica la polaridad de la fuente de 3 V; el libro la fija con el $+$ abajo, y así se resuelve aquí.

**Paso 2.**
Se rotula el circuito: el nodo superior central tiene tensión $v_1$ respecto del nodo inferior (referencia), y desde ese nodo salen tres corrientes, $i_1$ hacia la izquierda, $i_2$ hacia abajo por el resistor de 8 Ω e $i_3$ hacia la derecha.

![Circuito con fuente de 5 V a la izquierda (+ arriba), resistor de 2 Ω, nodo central v1, resistor de 8 Ω hacia el nodo de referencia, resistor de 4 Ω y fuente de 3 V a la derecha con el + abajo; se indican las corrientes i1, i2, i3 que salen del nodo v1 y dos lazos.](img/cap01/fig-1-21.png)

**Paso 3.**
Hay una sola tensión desconocida, $v_1$, de modo que plantear una única ecuación en el nodo central es el camino más breve.
Este método (análisis nodal) y las leyes que usa (ley de Ohm, $i = v/R$, y ley de corrientes de Kirchhoff) se estudian en los capítulos 2 y 3; aquí se adelantan para ilustrar el procedimiento.

**Paso 4.**
Cada corriente que sale del nodo es la diferencia de tensión sobre su resistor dividida por la resistencia.
El extremo derecho del resistor de 4 Ω está en $-3\ \text{V}$, porque la fuente de 3 V tiene el $+$ en el nodo de referencia.
La suma de las tres corrientes que salen del nodo es cero:

$$
\frac{v_1 - 5}{2} + \frac{v_1}{8} + \frac{v_1 + 3}{4} = 0
$$

Multiplicando por 8: $4v_1 - 20 + v_1 + 2v_1 + 6 = 0$, es decir, $7v_1 = 14$ y $v_1 = 2\ \text{V}$.
Entonces:

$$
i_1 = \frac{2 - 5}{2} = -1.5\ \text{A}, \qquad i_2 = \frac{2}{8} = 0.25\ \text{A}, \qquad i_3 = \frac{2 + 3}{4} = 1.25\ \text{A}
$$

**Paso 5.**
Las tres corrientes suman $-1.5 + 0.25 + 1.25 = 0$, como se impuso.
El libro verifica además las tensiones de los dos lazos; aquí se verifica con un balance de potencia, con la convención pasiva:

| Elemento | Cálculo | Potencia absorbida |
|---|---|---|
| Fuente de 5 V | $i_1 = -1.5$ A entra por su $+$: $5\cdot(-1.5)$ | $-7.5$ W (entrega) |
| Resistor de 2 Ω | $2\cdot 1.5^2$ | 4.5 W |
| Resistor de 8 Ω | $8\cdot 0.25^2$ | 0.5 W |
| Resistor de 4 Ω | $4\cdot 1.25^2$ | 6.25 W |
| Fuente de 3 V | $i_3 = 1.25$ A entra por su $-$: $-3\cdot 1.25$ | $-3.75$ W (entrega) |

Las fuentes entregan $7.5 + 3.75 = 11.25\ \text{W}$ y los resistores absorben $4.5 + 0.5 + 6.25 = 11.25\ \text{W}$: el balance se cumple.

**Paso 6.**
Resultado: $i_{8\Omega} = i_2 = 0.25\ \text{A}$, en el sentido de la flecha dibujada, de arriba hacia abajo.
El signo negativo de $i_1$ indica que, por el resistor de 2 Ω, la corriente real va de la fuente de 5 V hacia el nodo central, en sentido contrario al de la flecha dibujada.

??? example "Código del ejemplo 1.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_1_10.py"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_10.m"
        --8<-- "docs/apuntes/src/cap01/ejemplo_1_10.m"
        ```

*Libro: sección 1.8, figuras 1.19–1.21, ejemplo 1.10 (pp. 21–22).*

## Resumen

| Magnitud | Definición | Unidad | Observaciones |
|---|---|---|---|
| Carga | $e = -1.602\times10^{-19}$ C por electrón | C | se conserva; 1 C ≈ $6.24\times10^{18}$ electrones |
| Corriente | $i = dq/dt$ (1.1); $Q = \int_{t_0}^{t} i\,dt$ (1.2) | A = C/s | sentido de referencia = el de cargas positivas |
| Tensión | $v_{ab} = dw/dq$ (1.3); $v_{ab} = -v_{ba}$ (1.4) | V = J/C | se mide entre dos puntos |
| Potencia | $p = dw/dt = vi$ (1.5)–(1.7) | W = J/s | positiva si se absorbe (convención pasiva) |
| Balance | $\sum p = 0$ (1.8) | W | entregada = absorbida |
| Energía | $w = \int_{t_0}^{t} p\,dt$ (1.9) | J; 1 kWh = 3.6 MJ | lo que se factura |

- Mayúsculas ($I$, $V$) para valores constantes; minúsculas ($i$, $v$, $p$) para valores que dependen del tiempo.
- Convención pasiva: si la corriente de referencia entra por el $+$, $p = vi$ es la potencia absorbida; si entra por el $-$, $p = -vi$.
- Una fuente de tensión ideal fija la tensión y no la corriente; una fuente de corriente ideal fija la corriente y no la tensión. Ambas pueden entregar o absorber potencia.
- Hay cuatro fuentes dependientes (FTCT, FTCC, FCCT, FCCC); el símbolo ($+/-$ o flecha) indica qué impone, no qué la controla.
- Para resolver problemas: definir, reunir datos, elegir método, resolver, verificar y decidir; el balance de potencia es la verificación más rápida.

## Para practicar

Problemas del libro recomendados (pp. 24–27):

| Sección | Problemas |
|---|---|
| 1.3 Carga y corriente | [1.1](../respuestas/cap01-conceptos-basicos.md#p1-1), [1.2](../respuestas/cap01-conceptos-basicos.md#p1-2), [1.3](../respuestas/cap01-conceptos-basicos.md#p1-3), [1.5](../respuestas/cap01-conceptos-basicos.md#p1-5), [1.6](../respuestas/cap01-conceptos-basicos.md#p1-6), [1.9](../respuestas/cap01-conceptos-basicos.md#p1-9) |
| 1.4 y 1.5 Tensión, potencia y energía | [1.10](../respuestas/cap01-conceptos-basicos.md#p1-10), [1.11](../respuestas/cap01-conceptos-basicos.md#p1-11), [1.12](../respuestas/cap01-conceptos-basicos.md#p1-12), [1.13](../respuestas/cap01-conceptos-basicos.md#p1-13), [1.14](../respuestas/cap01-conceptos-basicos.md#p1-14), [1.15](../respuestas/cap01-conceptos-basicos.md#p1-15), [1.16](../respuestas/cap01-conceptos-basicos.md#p1-16) |
| 1.6 Elementos de circuito | [1.17](../respuestas/cap01-conceptos-basicos.md#p1-17), [1.18](../respuestas/cap01-conceptos-basicos.md#p1-18), [1.19](../respuestas/cap01-conceptos-basicos.md#p1-19), [1.20](../respuestas/cap01-conceptos-basicos.md#p1-20) |
| 1.7 Aplicaciones | [1.21](../respuestas/cap01-conceptos-basicos.md#p1-21), [1.23](../respuestas/cap01-conceptos-basicos.md#p1-23), [1.26](../respuestas/cap01-conceptos-basicos.md#p1-26), [1.27](../respuestas/cap01-conceptos-basicos.md#p1-27), [1.30](../respuestas/cap01-conceptos-basicos.md#p1-30), [1.31](../respuestas/cap01-conceptos-basicos.md#p1-31) |
| Problemas de mayor extensión | [1.34](../respuestas/cap01-conceptos-basicos.md#p1-34), [1.35](../respuestas/cap01-conceptos-basicos.md#p1-35), [1.36](../respuestas/cap01-conceptos-basicos.md#p1-36), [1.38](../respuestas/cap01-conceptos-basicos.md#p1-38) |

Ejercicios resueltos del capítulo: [Sadiku, capítulo 1](../exercises/sadiku-cap01.md).
