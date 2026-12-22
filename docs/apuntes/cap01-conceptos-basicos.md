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

El análisis responde dos preguntas.
La primera es cómo responde el circuito a una entrada dada: la entrada (o excitación) es lo que imponen las fuentes, y la respuesta es cualquier tensión o corriente que resulta de ella.
La segunda es cómo interactúan los elementos: la tensión de uno condiciona la corriente de otro, porque están conectados.
El capítulo 1 se ocupa de cada elemento por separado, con sus magnitudes y sus signos; las leyes que describen la interconexión se presentan en el capítulo 2.

| Etapa | Qué se conoce | Qué se obtiene |
|---|---|---|
| Modelo | el aparato real | un esquema de elementos ideales conectados |
| Análisis | el esquema y sus fuentes | tensión, corriente y potencia de cada elemento |
| Verificación | todas las tensiones y corrientes | el balance de potencia, que debe cerrar |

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

### Origen de las unidades derivadas

Cada equivalencia de la tabla anterior se obtiene de la definición de la magnitud, leída con sus unidades.

- La corriente es carga por unidad de tiempo, ecuación (1.1): de A = C/s resulta C = A·s.
- La tensión es energía por unidad de carga, ecuación (1.3): V = J/C.
- La potencia es energía por unidad de tiempo, ecuación (1.5): W = J/s.
- El producto de las dos anteriores confirma la última columna: V·A = (J/C)·(C/s) = J/s = W.

La comprobación de unidades sirve como control de cualquier fórmula del capítulo: si los dos miembros no tienen la misma unidad, la fórmula está mal escrita.
Por ejemplo, la energía de la ecuación (1.9) es una potencia por un tiempo, W·s = J, y por eso el watt-hora de las facturas es también una unidad de energía.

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

Una misma cantidad admite varias escrituras, todas correctas.
El libro da el caso de una distancia (p. 5):

$$
600\,000\,000\ \text{mm} = 600\,000\ \text{m} = 600\ \text{km}
$$

La primera forma es la más difícil de leer y la última, la más breve: el prefijo se elige para que el número quede, en lo posible, entre 1 y 1000.

### Procedimiento para cambiar de prefijo

1. Escribir la cantidad en la unidad sin prefijo, reemplazando el prefijo por su potencia de 10: $600\ \text{km} = 600\times10^{3}\ \text{m}$.
2. Dividir por la potencia de 10 del prefijo de destino: $600\times10^{3}\ \text{m} / 10^{-3} = 600\times10^{6}\ \text{mm}$.
3. Comprobar el sentido del cambio: hacia una unidad más pequeña el número crece, y hacia una más grande disminuye.

En un producto o un cociente, los prefijos se operan como las potencias de 10 que representan.
En el ejemplo 1.8, una tensión de 25 kV por una corriente de 0.16 mA da $25\times10^{3} \times 0.16\times10^{-3} = 4\ \text{W}$: el kilo y el mili se cancelan.
Del mismo modo, mA por kΩ da volts, y V dividido por kΩ da mA.

En los prefijos de uso corriente en circuitos, los exponentes son múltiplos de 3 (de pico a giga); hecto, deca, deci y centi casi no se usan con unidades eléctricas.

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

Un átomo tiene tantos protones como electrones y por eso es neutro; un cuerpo queda cargado cuando gana o pierde electrones.
De ahí se obtiene la regla para contar: la carga de $n$ partículas iguales es $n$ veces la carga de una, con el signo de la partícula,

$$
q = n\,e \quad \text{(electrones)}, \qquad q = n\,|e| \quad \text{(protones)}
$$

y, a la inversa, una carga $q$ equivale a $n = |q|/|e|$ cargas elementales.
La conservación tiene una consecuencia que se usa desde el capítulo 2: como un punto de unión de conductores no puede acumular ni crear carga, toda la que llega a él por unos conductores se va por los otros (ley de corrientes de Kirchhoff).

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

### Origen de la ecuación (1.2)

La ecuación (1.2) es la (1.1) leída al revés.
En un intervalo $dt$ lo bastante corto para que la corriente no cambie de manera apreciable, la carga que pasa es $dq = i\,dt$.
Sumando esas porciones desde $t_0$ hasta $t$:

$$
\int_{q(t_0)}^{q(t)} dq = \int_{t_0}^{t} i\,dt
\quad\Longrightarrow\quad
q(t) - q(t_0) = \int_{t_0}^{t} i\,dt
$$

El miembro izquierdo es la carga **transferida** en el intervalo, que el libro llama $Q$.
De esta forma de escribirla se obtienen tres consecuencias:

- **La integral da una diferencia, no un total.** Para conocer la carga acumulada $q(t)$ hace falta además el valor inicial: $q(t) = q(t_0) + Q$.
- **Con corriente constante la integral es un producto.** Si $i = I$, entonces $Q = I\,(t - t_0) = I\,\Delta t$; una corriente de 2 A durante 10 s transfiere 20 C (es el primer paso del ejemplo 1.4).
- **El signo de $Q$ tiene significado.** Un resultado negativo indica que la carga positiva neta pasó en sentido contrario al de referencia; los tramos en los que $i < 0$ restan.

La ecuación (1.1) tampoco exige que la corriente sea constante: si $q(t)$ es una recta, la corriente es su pendiente, la misma en todo instante; si es una curva, la pendiente cambia y la corriente también.
Una carga que vale cero en un instante puede tener, en ese mismo instante, una corriente distinta de cero (ejemplo 1.2): lo que cuenta es la pendiente, no el valor.

### Sentido de la corriente

En un metal los portadores que se mueven son electrones, pero por convención el sentido de la corriente es el que tendrían cargas *positivas*, es decir, el opuesto al del movimiento de los electrones (figura 1.3).
El libro lo resume así: «Por convención se considera al flujo de corriente como el movimiento de cargas positivas» (p. 6).

![Conductor conectado a una batería: dentro del conductor los electrones avanzan hacia la izquierda, mientras que la corriente I se indica hacia la derecha en el cable superior.](img/cap01/fig-1-03.png)

La convención es anterior al descubrimiento del electrón (el libro la atribuye a Benjamin Franklin) y se mantiene porque para el análisis no importa qué portador se mueve.
Un electrón que cruza una sección hacia la izquierda produce el mismo cambio de carga a cada lado que una carga positiva igual que la cruza hacia la derecha: en los dos casos el lado derecho gana $+|e|$.
Lo que la corriente mide es esa transferencia neta.

La flecha que se dibuja junto a un elemento es un **sentido de referencia**, no una afirmación sobre hacia dónde circula la carga.
Si el cálculo da una corriente negativa, la carga positiva circula en sentido contrario a la flecha.
Por eso una corriente de $-5\,\text{A}$ con la flecha en un sentido describe exactamente lo mismo que $+5\,\text{A}$ con la flecha invertida (figura 1.5).

![Dos tramos de conductor: a) flecha hacia arriba rotulada 5 A; b) flecha hacia abajo rotulada −5 A.](img/cap01/fig-1-05.png)

### Corriente continua y corriente alterna

- **Corriente directa o continua (cd):** su valor no cambia con el tiempo. Se escribe con mayúscula, $I$.
- **Corriente alterna (ca):** varía en forma senoidal con el tiempo. Se escribe con minúscula, $i$ o $i(t)$.

La minúscula se usa, en general, para cualquier magnitud que dependa del tiempo; la mayúscula queda reservada para valores constantes.
La red eléctrica domiciliaria es de ca (50 Hz en la Argentina, 60 Hz en otros países); las baterías entregan cd.
El libro reserva el nombre de ca para la variación senoidal; una corriente puede variar también de otras maneras (una exponencial, un pulso, una rampa), y esas formas, que aparecen desde este capítulo en ejemplos y problemas, se escriben igualmente con minúscula.

![Dos gráficas de corriente en función del tiempo: a) una recta horizontal de valor constante I; b) una senoide i que oscila alrededor de cero.](img/cap01/fig-1-04.png)

### Ejemplo propio 1.1: de la carga a la corriente y de vuelta

La carga que entra por un terminal de un elemento es $q(t) = 4\left(1 - e^{-5t}\right)\ \text{mC}$ para $t \ge 0$.
Se piden la corriente $i(t)$ y sus valores en $t = 0$ y en $t = 0.2\ \text{s}$, la carga que entra entre $t = 0$ y $t = 0.2\ \text{s}$, y a cuántas cargas elementales equivale.

*Planteo.*
La carga crece desde cero y se acerca a 4 mC, como la de un capacitor que se carga.
Su pendiente es grande al principio y casi nula después, así que la corriente debería comenzar en un máximo y decaer.
Se recorren las dos ecuaciones de la sección: la (1.1) para pasar de la carga a la corriente, y la (1.2) para volver de la corriente a la carga.

*Ecuaciones.*

$$
i = \frac{dq}{dt}, \qquad Q = \int_{0}^{0.2} i\,dt, \qquad n = \frac{Q}{|e|}
$$

*Solución.*
Derivando, y recordando que mC/s es mA:

$$
i(t) = \frac{dq}{dt} = 4\cdot 5\,e^{-5t} = 20\,e^{-5t}\ \text{mA}
$$

En los instantes pedidos, $i(0) = 20\ \text{mA}$ e $i(0.2) = 20\,e^{-1} = 7.3576\ \text{mA}$.

La carga transferida es

$$
Q = \int_{0}^{0.2} 20\,e^{-5t}\,dt = \left[-4\,e^{-5t}\right]_{0}^{0.2} = 4\left(1 - e^{-1}\right) = 2.5285\ \text{mC}
$$

y en número de cargas elementales

$$
n = \frac{2.5285\times10^{-3}\ \text{C}}{1.602\times10^{-19}\ \text{C}} = 1.578\times10^{16}
$$

*Verificación.*
El resultado coincide con $q(0.2) - q(0) = 4(1 - e^{-1})$ mC, como debe ser: integrar la derivada devuelve la diferencia de la función original.
Integrando hasta $t \to \infty$ se obtiene 4 mC, el valor final de $q(t)$.

??? example "Código del ejemplo propio 1.1"

    === "Python"

        ```python title="propio_1_1.py"
        --8<-- "src/course/apuntes/cap01/propio_1_1.py"
        ```

    === "Octave"

        ```matlab title="propio_1_1.m"
        --8<-- "src/course/apuntes/cap01/propio_1_1.m"
        ```

### Ejemplo 1.1 del libro: la carga de 4600 electrones

Se pide la carga total de un grupo de 4600 electrones (p. 8).

*Planteo.*
La única incógnita es la carga $q$ del conjunto.
Todos los electrones llevan la misma carga, $e = -1.602\times10^{-19}$ C, de modo que se aplica la regla $q = n\,e$ con $n = 4600$.
El resultado debe ser negativo y, como el coulomb es una unidad grande, de un orden de magnitud pequeño.

*Ecuaciones.*

$$
q = n\,e
$$

*Solución.*

$$
q = 4600 \times \left(-1.602\times10^{-19}\ \text{C}\right) = -7369.2\times10^{-19}\ \text{C} = -7.369\times10^{-16}\ \text{C}
$$

Con prefijos, $q \approx -0.737\ \text{fC}$: menos de un femtocoulomb.

*Comprobación.*
El cálculo inverso recupera la cantidad de partículas: $|q|/|e| = 7.3692\times10^{-16} / 1.602\times10^{-19} = 4600$.
El orden de magnitud también es coherente: 1 C reúne unos $6.24\times10^{18}$ electrones, y 4600 son una fracción $4600 / 6.24\times10^{18} \approx 7.37\times10^{-16}$ de esa cantidad.

??? example "Código del ejemplo 1.1"

    === "Python"

        ```python title="ejemplo_1_1.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_1.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_1.m"
        ```

#### Problema de práctica 1.1: la carga de dos millones de protones

Se pide la carga que suman dos millones de protones (p. 8).
Respuesta del libro: $q = +3.204\times10^{-13}\ \text{C}$.

*Planteo.*
Es el ejemplo 1.1 con partículas de signo opuesto: cada protón lleva la carga elemental positiva, $+1.602\times10^{-19}$ C.
La carga del conjunto debe ser positiva y, como en el ejemplo, de un orden de magnitud pequeño.

*Ecuaciones.*

$$
q = n\,|e|, \qquad n = 2\times10^{6}
$$

*Solución.*

$$
q = 2\times10^{6} \times 1.602\times10^{-19}\ \text{C} = 3.204\times10^{-13}\ \text{C} = 0.3204\ \text{pC}
$$

*Comprobación.*
La proporción con el ejemplo 1.1 da el mismo resultado sin repetir el producto: la cantidad de partículas crece en un factor $2\times10^{6}/4600 = 434.78$, y $434.78 \times 7.369\times10^{-16} = 3.204\times10^{-13}$ C, con el signo cambiado porque las partículas son protones.

??? example "Código del problema de práctica 1.1"

    === "Python"

        ```python title="problema_de_practica_1_1.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_1.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_1.m"
        ```

### Ejemplo 1.2 del libro: de la carga a la corriente

La carga total que entró por un terminal es $q = 5t\operatorname{sen}(4\pi t)$ mC y se pide la corriente en $t = 0.5$ s (p. 8).

*Planteo.*
El dato es la carga y la incógnita es la corriente, así que se deriva con la ecuación (1.1).
La carga es el producto de dos funciones del tiempo, una rampa ($5t$) y una senoide ($\operatorname{sen}4\pi t$), y la derivada requiere la regla del producto.
Como $q$ está en mC y $t$ en s, la derivada resulta en mC/s, es decir, en mA.

*Ecuaciones.*
Con $u = 5t$ y $w = \operatorname{sen}(4\pi t)$, las derivadas son $u' = 5$ y $w' = 4\pi\cos(4\pi t)$, y la regla del producto $(uw)' = u'w + uw'$ da

$$
i = \frac{dq}{dt} = 5\operatorname{sen}(4\pi t) + 5t\cdot4\pi\cos(4\pi t) = 5\operatorname{sen}(4\pi t) + 20\pi t\cos(4\pi t)\ \text{mA}
$$

*Solución.*
En $t = 0.5$ s el argumento vale $4\pi \times 0.5 = 2\pi$, con $\operatorname{sen}2\pi = 0$ y $\cos 2\pi = 1$:

$$
i(0.5) = 5 \times 0 + 20\pi \times 0.5 \times 1 = 10\pi \approx 31.42\ \text{mA}
$$

En ese instante la carga acumulada es nula, $q(0.5) = 5 \times 0.5 \times \operatorname{sen}2\pi = 0$, y sin embargo la corriente no lo es: la carga cruza por cero con pendiente positiva.
La expresión de $i(t)$ sirve para cualquier otro instante; por ejemplo, $i(0.125) = 5\operatorname{sen}(\pi/2) + 2.5\pi\cos(\pi/2) = 5$ mA.

*Comprobación.*
La derivada se aproxima por un cociente incremental centrado, sin usar la fórmula obtenida.
Con un paso de 1 ms, $q(0.501) = 0.031478$ mC y $q(0.499) = -0.031352$ mC, de modo que

$$
i(0.5) \approx \frac{q(0.501) - q(0.499)}{0.002} = \frac{0.062830}{0.002} \approx 31.42\ \text{mA}
$$

que coincide con $10\pi$ en las cuatro cifras.

!!! warning "Error típico"
    Derivar sólo la rampa y dejar el seno, $i = 5\operatorname{sen}(4\pi t)$, da $i(0.5) = 0$: se pierde el término que en este instante aporta toda la corriente.

??? example "Código del ejemplo 1.2"

    === "Python"

        ```python title="ejemplo_1_2.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_2.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_2.m"
        ```

#### Problema de práctica 1.2: de una carga exponencial a la corriente

Se cambia la carga del ejemplo 1.2 por $q = 10 - 10e^{-2t}$ mC y se pide la corriente en $t = 0.5$ s (p. 8).
Respuesta del libro: $i = 7.36\ \text{mA}$.

*Planteo.*
Como en el ejemplo, el dato es la carga y la incógnita la corriente, que se obtiene derivando con la ecuación (1.1).
La carga parte de cero y crece hacia 10 mC con una pendiente que disminuye, de modo que la corriente es positiva y decreciente.

*Ecuaciones.*
La constante no aporta a la derivada, y la de la exponencial agrega el factor $-2$:

$$
i = \frac{dq}{dt} = -10 \times (-2)\,e^{-2t} = 20\,e^{-2t}\ \text{mA}
$$

*Solución.*

$$
i(0.5) = 20\,e^{-1} = 20 \times 0.367879 = 7.3576\ \text{mA} \approx 7.36\ \text{mA}
$$

*Comprobación.*
El cociente incremental centrado, con un paso de 1 ms, no usa la derivada obtenida: $q(0.501) = 6.3285558$ mC y $q(0.499) = 6.3138406$ mC, de modo que

$$
i(0.5) \approx \frac{6.3285558 - 6.3138406}{0.002} = 7.3576\ \text{mA}
$$

que coincide en las cinco cifras.

??? example "Código del problema de práctica 1.2"

    === "Python"

        ```python title="problema_de_practica_1_2.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_2.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_2.m"
        ```

### Ejemplo 1.3 del libro: de la corriente a la carga

Por un terminal circula $i = 3t^2 - t$ A y se pide la carga total que entra entre $t = 1$ s y $t = 2$ s (p. 9).

*Planteo.*
Es el camino inverso del ejemplo 1.2: el dato es la corriente y la incógnita, la carga transferida $Q$, que se obtiene con la ecuación (1.2).
El intervalo está dado, así que la integral es definida y no hace falta ninguna carga inicial.
La corriente es positiva en todo el intervalo ($i(1) = 2$ A, $i(2) = 10$ A), de modo que la carga debe resultar positiva y, para un intervalo de 1 s, estar entre 2 C y 10 C.

*Ecuaciones.*

$$
Q = \int_{1}^{2} \left(3t^2 - t\right) dt, \qquad \int \left(3t^2 - t\right) dt = t^3 - \frac{t^2}{2}
$$

*Solución.*
La primitiva vale $8 - 2 = 6$ C en $t = 2$ s y $1 - 0.5 = 0.5$ C en $t = 1$ s:

$$
Q = \left[t^3 - \frac{t^2}{2}\right]_{1}^{2} = 6 - 0.5 = 5.5\ \text{C}
$$

Por separado, el término $3t^2$ aporta $8 - 1 = 7$ C y el término $-t$ resta $(4 - 1)/2 = 1.5$ C.

*Comprobación.*
La regla de Simpson calcula el área con tres valores de la corriente y es exacta para un polinomio de segundo grado.
Con $i(1) = 2$ A, $i(1.5) = 5.25$ A e $i(2) = 10$ A, y un intervalo de 1 s:

$$
Q = \frac{1}{6}\left(2 + 4 \times 5.25 + 10\right) = \frac{33}{6} = 5.5\ \text{C}
$$

La corriente media del intervalo es $5.5\ \text{C} / 1\ \text{s} = 5.5$ A, entre los valores extremos de 2 A y 10 A, como se anticipó.

??? example "Código del ejemplo 1.3"

    === "Python"

        ```python title="ejemplo_1_3.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_3.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_3.m"
        ```

#### Problema de práctica 1.3: la carga de una corriente por tramos

Por un elemento circulan 2 A constantes entre 0 y 1 s y $2t^2$ A a partir de 1 s; se pide la carga que entra entre 0 y 2 s (p. 9).
Respuesta del libro: $Q = 6.667\ \text{C}$.

*Planteo.*
La incógnita es la carga transferida, que da la ecuación (1.2).
La corriente cambia de expresión en $t = 1$ s, así que la integral se parte en dos tramos y cada uno se integra con su propia expresión.
Las dos expresiones valen 2 A en $t = 1$ s: la corriente no tiene saltos.

*Ecuaciones.*

$$
Q = \int_{0}^{1} 2\,dt + \int_{1}^{2} 2t^2\,dt, \qquad \int 2t^2\,dt = \frac{2t^3}{3}
$$

*Solución.*
El primer tramo es un rectángulo de 2 A por 1 s, 2 C.
El segundo vale $\tfrac23\left(2^3 - 1^3\right) = \tfrac{14}{3} = 4.6667$ C.

$$
Q = 2 + 4.6667 = 6.6667\ \text{C} = \frac{20}{3}\ \text{C}
$$

*Comprobación.*
La regla de Simpson es exacta para un polinomio de segundo grado; en el segundo tramo, con $i(1) = 2$ A, $i(1.5) = 4.5$ A e $i(2) = 8$ A, da $\tfrac16(2 + 4 \times 4.5 + 8) = \tfrac{28}{6} = 4.6667$ C, el mismo valor.
La corriente media de los 2 s es $6.6667/2 = 3.33$ A, entre el mínimo de 2 A y el máximo de 8 A.

??? example "Código del problema de práctica 1.3"

    === "Python"

        ```python title="problema_de_practica_1_3.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_3.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_3.m"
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
Como el joule es un newton-metro, también $1\,\text{V} = 1\,\text{N·m/C}$: la tensión es un trabajo mecánico por unidad de carga.

El origen de esa energía es la fuerza electromotriz (fem) de la fuente, que el libro presenta como otro nombre de la tensión.
La batería realiza trabajo sobre las cargas, y las cargas lo entregan a los elementos por los que pasan.

### De la definición al cálculo

La ecuación (1.3) es una derivada, pero en la mayoría de los cálculos se usa en una de estas dos formas.

- **Tensión constante.** Si $v$ no cambia mientras pasa la carga, la energía es proporcional a la carga: $\Delta w = v\,\Delta q$, y a la inversa $v = \Delta w / \Delta q$. Con 12 V, una carga de 3 C intercambia $12 \times 3 = 36$ J.
- **Tensión variable.** Cada porción de carga $dq$ intercambia $dw = v\,dq$, y la energía total es la suma (la integral) de esas porciones; como $dq = i\,dt$, resulta $dw = v\,i\,dt$, que es el punto de partida de la sección 1.5.

El signo de la energía indica quién la recibe.
Si una carga positiva recorre un elemento desde el terminal de mayor potencial hacia el de menor, pierde energía, y esa energía la recibe el elemento.
Si lo recorre desde el de menor potencial hacia el de mayor, gana energía a expensas del elemento, que entonces se comporta como una fuente.
Con una carga negativa los dos resultados se invierten: por eso el problema de práctica 1.4 del libro, que mueve una carga positiva y una negativa con la misma energía, obtiene tensiones de signo opuesto.

### Polaridad de referencia

Los signos $+$ y $-$ que se dibujan en los extremos de un elemento definen la referencia: $v_{ab}$ es el potencial del punto $a$ medido respecto del punto $b$.
Invertir el orden de los subíndices cambia el signo:

$$
v_{ab} = -v_{ba} \tag{1.4}
$$

![Dos elementos entre los puntos a y b: a) tensión de 9 V con el + en a; b) tensión de −9 V con el + en b.](img/cap01/fig-1-07.png)

En la figura 1.7 los dos dibujos describen la misma tensión: $a$ está 9 V por encima de $b$.
Recorriendo de $a$ hacia $b$ hay una **caída** de 9 V; recorriendo de $b$ hacia $a$, una **subida** de 9 V.

La ecuación (1.4) se obtiene de las dos lecturas de $v_{ab}$ que da el libro: el potencial de $a$ supera al de $b$ en $v_{ab}$ volts, o bien el potencial de $a$ medido desde $b$ vale $v_{ab}$.
Si se mide en el otro orden, el potencial de $b$ visto desde $a$, la diferencia es la misma con el signo cambiado.
En la figura 1.7, $v_{ab} = 9$ V y $v_{ba} = -9$ V.

Para leer una tensión rotulada basta este procedimiento:

1. Ubicar el signo $+$ de la referencia: ése es el terminal desde el que se mide.
2. Leer el número con su signo.
3. Si el número es positivo, el terminal $+$ es el de mayor potencial; si es negativo, el de mayor potencial es el terminal $-$.

Igual que con la flecha de una corriente, la polaridad se elige al plantear el problema y no hace falta acertar cuál es el terminal de mayor potencial: el signo del resultado lo indica.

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

*Planteo.*
La incógnita es la tensión $v$ entre los terminales de la lámpara.
Los datos son una corriente, un tiempo y una energía; la definición (1.3) pide una energía y una carga, de modo que primero hace falta la carga que pasó por la lámpara.
La corriente es constante, así que la integral de (1.2) se reduce a un producto, y la tensión se supone constante durante los 10 s, con lo que la derivada de (1.3) se reduce a un cociente.

*Ecuaciones.*

$$
\Delta q = i\,\Delta t, \qquad v = \frac{\Delta w}{\Delta q}
$$

*Solución.*

$$
\Delta q = 2\ \text{A} \times 10\ \text{s} = 20\ \text{C}, \qquad v = \frac{2.3\times10^{3}\ \text{J}}{20\ \text{C}} = 115\ \text{V}
$$

Cada coulomb que atraviesa la lámpara le entrega 115 J.
La energía abandona el circuito como luz y calor, de modo que la lámpara la absorbe: el terminal por el que entra la corriente es el de mayor potencial, y la tensión es una caída en el sentido de la corriente.

*Comprobación.*
Por otro camino, con la potencia de la sección 1.5: la lámpara convierte 2300 J en 10 s, es decir, $p = 2300/10 = 230$ W, y de $p = vi$ se obtiene $v = 230/2 = 115$ V.
Los dos caminos coinciden porque son la misma operación en otro orden: $\Delta w/(i\,\Delta t)$ agrupado como $(\Delta w/\Delta t)/i$.

??? example "Código del ejemplo 1.4"

    === "Python"

        ```python title="ejemplo_1_4.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_4.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_4.m"
        ```

#### Problema de práctica 1.4: la tensión a partir de la energía

Llevar una carga $q$ del punto $a$ al punto $b$ requiere $-30$ J; se pide $v_{ab}$ para a) $q = 2$ C y b) $q = -6$ C (p. 12).
Respuesta del libro: a) $-15$ V, b) $5$ V.

*Planteo.*
La incógnita es la tensión $v_{ab}$, y los datos son la energía del traslado y la carga trasladada.
La energía es la misma en los dos casos y nada indica que la tensión cambie durante el traslado, así que la derivada de (1.3) se reduce a un cociente.
El signo negativo de la energía indica que el traslado, en lugar de pedir energía, la entrega.

*Ecuaciones.*

$$
v_{ab} = \frac{w}{q}, \qquad w = -30\ \text{J}
$$

*Solución.*

- a) $v_{ab} = -30/2 = -15\ \text{V}$.
- b) $v_{ab} = -30/(-6) = 5\ \text{V}$.

Con la misma energía, la tensión cambia de signo cuando cambia el signo de la carga, como se anticipó en «De la definición al cálculo».

*Comprobación.*
El producto $q\,v_{ab}$ tiene que devolver la energía dada, en joules porque $1\ \text{C} \times 1\ \text{V} = 1\ \text{J}$: en a) $2 \times (-15) = -30$ J y en b) $(-6) \times 5 = -30$ J.
Las magnitudes también guardan la proporción esperada: la carga de b) es tres veces mayor en valor absoluto, y su tensión, tres veces menor ($15/5 = 3$).

??? example "Código del problema de práctica 1.4"

    === "Python"

        ```python title="problema_de_practica_1_4.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_4.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_4.m"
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

Los pasos de (1.6) se justifican así:

1. $p = dw/dt$ es la definición (1.5): en un intervalo $dt$ el elemento intercambia la energía $dw$.
2. Esa energía la transporta la carga $dq$ que atraviesa el elemento en ese mismo intervalo, de modo que se puede multiplicar y dividir por $dq$ (regla de la cadena, con la energía como función de la carga y la carga como función del tiempo).
3. El primer factor, $dw/dq$, es la tensión entre los terminales del elemento, ecuación (1.3); el segundo, $dq/dt$, es la corriente que lo recorre, ecuación (1.1).

La fórmula vale para cualquier elemento de dos terminales y para cualquier forma de variación en el tiempo, con una condición: $v$ es la tensión entre los terminales **de ese elemento** e $i$ es la corriente que circula **por ese elemento**, las dos en el mismo instante.
Multiplicar la tensión de un elemento por la corriente de otro no da la potencia de ninguno de los dos.

### Convención pasiva de signos

El producto $vi$ sólo tiene sentido si se fija cómo están orientadas las referencias de $v$ y de $i$.
La **convención pasiva** elige la corriente de modo que entre al elemento por el terminal marcado $+$; con esa elección, $p = vi$ es la potencia que el elemento **absorbe**.

![Elemento con tensión v, + arriba: a) la corriente i entra por el terminal +, y p = +vi; b) la corriente i sale por el terminal +, y p = −vi.](img/cap01/fig-1-08.png)

- Si la corriente de referencia entra por el $+$ (figura 1.8a): $p = +vi$.
- Si la corriente de referencia entra por el $-$, o sale por el $+$ (figura 1.8b): $p = -vi$.
- Si el resultado es positivo, el elemento absorbe potencia; si es negativo, la entrega al resto del circuito.

### Por qué la corriente que entra por el + indica absorción

La regla se obtiene del significado de la tensión.
Con $v > 0$, el terminal $+$ está a mayor potencial que el terminal $-$.
Si $i > 0$ entra por el $+$, en un intervalo $dt$ una carga positiva $dq = i\,dt$ entra al elemento por el terminal de mayor potencial y otra igual lo abandona por el de menor.
Cada coulomb que hace ese recorrido pierde $v$ joules, ecuación (1.3), y la energía que pierde la carga, $dw = v\,dq = v\,i\,dt$, queda en el elemento: se disipa como calor, se almacena o se convierte en otra forma.
Dividiendo por $dt$, el elemento recibe $p = vi > 0$.

Si la corriente positiva entra por el $-$, la carga recorre el elemento del menor potencial al mayor y gana $v$ joules por coulomb; esa energía la aporta el elemento, que entrega $vi$ y, por lo tanto, absorbe $-vi$.

El mismo razonamiento cubre los valores negativos.
Si con las referencias de la figura 1.8a la tensión o la corriente resultan negativas (una de las dos), el producto $vi$ es negativo y el elemento entrega; si las dos son negativas, el terminal de mayor potencial es el $-$ y la carga positiva entra por él, de modo que el elemento absorbe y $vi$ es positivo.
La fórmula $p = vi$ con los valores y sus signos resuelve todos los casos sin analizarlos por separado.

| Signo de $v$ | Signo de $i$ (entra por el $+$) | $p = vi$ | El elemento |
|---|---|---|---|
| $+$ | $+$ | $+$ | absorbe |
| $+$ | $-$ | $-$ | entrega |
| $-$ | $+$ | $-$ | entrega |
| $-$ | $-$ | $+$ | absorbe |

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

Para usarla hay que respetar tres condiciones:

- **Todos los elementos.** La suma incluye las fuentes, independientes y dependientes, además de los elementos pasivos; si falta uno, la suma da su potencia con el signo cambiado, y así se calcula a veces una potencia desconocida (ejemplo propio 1.4, «una fuente que absorbe potencia», sección 1.6).
- **Una sola convención.** Todas las potencias se escriben como absorbidas, cada una con el signo que le da la convención pasiva; también puede escribirse como «suma de las entregadas = suma de las absorbidas», con todos los términos positivos.
- **El mismo instante.** La ecuación vale instante por instante, no sólo en promedio: en un circuito con señales variables, lo que un elemento entrega en $t$ lo absorben los demás en ese mismo $t$.

El balance detecta errores de signo y de aritmética, pero no todos los errores: un conjunto de tensiones y corrientes mal calculado puede cumplirlo si el error se compensa, y por eso en el capítulo 2 se agregan las comprobaciones con las leyes de Kirchhoff.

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

La ecuación (1.9) se obtiene de (1.5) del mismo modo que (1.2) de (1.1).
En un intervalo $dt$ el elemento absorbe $dw = p\,dt$; sumando desde $t_0$ hasta $t$ resulta la energía absorbida en el intervalo, y al reemplazar $p = vi$ queda la segunda forma.
Las mismas tres observaciones de la carga valen aquí:

- la integral da la energía intercambiada **en el intervalo**, no la energía almacenada en el elemento, para la que haría falta conocer su valor inicial;
- los tramos con $p < 0$ restan: una energía total nula en un intervalo no implica que la potencia haya sido nula (ejemplo propio 1.2, «una potencia que cambia de signo»);
- gráficamente, $w$ es el área bajo la curva de $p(t)$, con su signo.

Dividiendo la energía de un intervalo por su duración se obtiene la **potencia media** de ese intervalo, $P = w/\Delta t$, que es el valor constante que habría transferido la misma energía en el mismo tiempo.

Las equivalencias del watt-hora se obtienen de la definición: una potencia de 1 W sostenida durante 1 h, es decir, 3600 s, transfiere $1 \times 3600 = 3600$ J; con 1 kW, mil veces más, $3.6\times10^{6}$ J.
El kWh es, entonces, una unidad de energía aunque su nombre contenga una unidad de potencia; el cociente kW/h, que a veces se escribe por error, no mide energía.

Las unidades se combinan de manera directa.
Una batería de teléfono de 3.85 V y 4000 mAh guarda $4\ \text{A} \times 3600\ \text{s} = 14\,400\ \text{C}$, y multiplicando por la tensión, unos $55.4\ \text{kJ} = 15.4\ \text{Wh}$.
Con un consumo medio de 1.1 W duraría unas 14 h.

!!! warning "Potencia no es energía"
    El kW mide la rapidez con que se usa la energía; el kWh mide la energía usada.
    «Consumí 300 kW este mes» mezcla las dos ideas: lo que se consume en un mes son kWh.

### Ejemplo propio 1.2: una potencia que cambia de signo

Por un elemento circula $i = 2\,\operatorname{sen}(\pi t)\ \text{A}$, que entra por su terminal $+$, y la tensión entre sus terminales es $v = 5\cos(\pi t)\ \text{V}$.
Se piden $p(t)$, sus valores en $t = 0.125\ \text{s}$ y en $t = 0.75\ \text{s}$, y la energía absorbida entre 0 y 0.5 s y entre 0 y 1 s.

*Planteo.*
La corriente entra por el $+$, así que se aplica la convención pasiva sin cambios: $p = vi$ es la potencia absorbida.
La tensión y la corriente están desfasadas un cuarto de período (cuando una es máxima la otra vale cero), y eso hará que el producto cambie de signo.

*Ecuaciones.*
Con la identidad $\operatorname{sen}x\cos x = \tfrac12\operatorname{sen}2x$, y la energía de la ecuación (1.9):

$$
p(t) = v\,i = 10\,\operatorname{sen}(\pi t)\cos(\pi t) = 5\,\operatorname{sen}(2\pi t)\ \text{W}, \qquad w = \int_{0}^{t} p\,dt
$$

*Solución.*

- $p(0.125) = 5\,\operatorname{sen}(\pi/4) = 3.5355\ \text{W}$: el elemento absorbe.
- $p(0.75) = 5\,\operatorname{sen}(1.5\pi) = -5\ \text{W}$: el elemento entrega 5 W.

$$
w_{0\to0.5} = \int_{0}^{0.5} 5\,\operatorname{sen}(2\pi t)\,dt = \frac{5}{2\pi}\left[-\cos(2\pi t)\right]_{0}^{0.5} = \frac{5}{\pi} = 1.5915\ \text{J}
$$

$$
w_{0\to1} = \int_{0}^{1} 5\,\operatorname{sen}(2\pi t)\,dt = 0
$$

*Verificación.*
Las dos potencias se recalculan multiplicando los valores de $v$ e $i$ en cada instante, sin la identidad: en 0.125 s, $v = 5\cos(\pi/8) = 4.6194$ V, $i = 2\operatorname{sen}(\pi/8) = 0.76537$ A y $p = 3.5355$ W; en 0.75 s, $v = -3.5355$ V, $i = 1.41421$ A y $p = -5.0000$ W.
La energía del primer medio segundo es el área de un semiciclo de una senoide de 5 W de pico y 0.5 s de duración, cuyo valor medio es $2/\pi$ del pico: $\tfrac{2}{\pi} \times 5 \times 0.5 = 5/\pi$ J.
En el segundo medio segundo la potencia es la misma curva con el signo cambiado, y por eso la energía de 0 a 1 s es nula.

Durante medio segundo el elemento acumula 1.59 J y durante el medio segundo siguiente los devuelve: en un período completo no consume nada.
Así se comportan los inductores y los capacitores (capítulo 6); un resistor, en cambio, nunca tiene potencia negativa, como muestra el ejemplo siguiente.
El ejemplo 1.5 del libro, más abajo, compara un elemento con $v$ proporcional a $i$ y otro con $v$ proporcional a $di/dt$.

??? example "Código del ejemplo propio 1.2"

    === "Python"

        ```python title="propio_1_2.py"
        --8<-- "src/course/apuntes/cap01/propio_1_2.py"
        ```

    === "Octave"

        ```matlab title="propio_1_2.m"
        --8<-- "src/course/apuntes/cap01/propio_1_2.m"
        ```

### Ejemplo propio 1.3: un resistor en la red de 50 Hz

Un calefactor se conecta a la red; su tensión es $v = 300\cos(100\pi t)\ \text{V}$ y la corriente que entra por su terminal $+$ es $i = 4\cos(100\pi t)\ \text{A}$.
Se piden $p(t)$, la energía que absorbe en un período, su potencia media y la energía que consume en 3 h de uso.

![Lazo con dos elementos. A la izquierda, la red de 50 Hz como fuente senoidal de tensión v = 300 cos(100πt) V, con el + arriba; a la derecha, el calefactor como un resistor con su tensión v, el + arriba y el − abajo. La corriente i = 4 cos(100πt) A circula por el conductor superior desde la fuente hacia el calefactor y entra por su terminal +.](img/cap01/esquema-calefactor-red.png)

*Planteo.*
Tensión y corriente están en fase (suben y bajan juntas), de modo que su producto nunca es negativo.
El período de una señal de 50 Hz es $T = 1/50 = 20\ \text{ms}$.

*Ecuaciones.*
Con la identidad $\cos^2 x = \tfrac12(1 + \cos 2x)$:

$$
p(t) = v\,i = 1200\cos^2(100\pi t) = 600 + 600\cos(200\pi t)\ \text{W}, \qquad w_T = \int_{0}^{T} p\,dt, \qquad P = \frac{w_T}{T}
$$

*Solución.*
La potencia oscila entre 0 W y 1200 W, al doble de la frecuencia de la red.
En un período, el término coseno integra cero y queda sólo el término constante:

$$
w_T = \int_{0}^{0.02} p\,dt = 600 \times 0.02 = 12\ \text{J}
$$

La potencia media es $w_T / T = 12 / 0.02 = 600\ \text{W}$, y en 3 h el calefactor consume

$$
w = 600\ \text{W} \times 3\ \text{h} = 1800\ \text{Wh} = 1.8\ \text{kWh} = 6.48\ \text{MJ}
$$

*Verificación.*
$p(t) \ge 0$ en todo instante: el elemento siempre absorbe, como corresponde a un resistor.
La tensión y la corriente guardan en todo instante el cociente $300/4 = 75\ \Omega$; la simulación de la caja representa el calefactor con ese resistor, integra $p = v^2/75$ durante 20 ms y obtiene 12 J, una media de 600 W y un máximo de 1200 W.
El valor medio, 600 W, es la mitad del pico de 1200 W; esta relación entre valor medio y valor máximo se formaliza en el capítulo 11 con los valores eficaces.

??? example "Código del ejemplo propio 1.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap01/propio_1_3.cir"
        ```

    === "Python"

        ```python title="propio_1_3.py"
        --8<-- "src/course/apuntes/cap01/propio_1_3.py"
        ```

    === "Octave"

        ```matlab title="propio_1_3.m"
        --8<-- "src/course/apuntes/cap01/propio_1_3.m"
        ```

### Ejemplo 1.5 del libro: la misma corriente con dos leyes

Por un elemento entra $i = 5\cos(60\pi t)$ A por el terminal $+$, y se pide la potencia en $t = 3$ ms para dos leyes distintas del elemento (pp. 12–13).

*Planteo.*
La incógnita es la potencia instantánea en un instante dado.
La corriente entra por el terminal $+$, de modo que se cumple la convención pasiva y $p = vi$ es la potencia absorbida, sin cambio de signo.
En cada caso la tensión se obtiene primero de la corriente, con la ley indicada, y después se multiplica.
El argumento de las funciones trigonométricas está en radianes: en $t = 3$ ms vale $60\pi \times 0.003 = 0.18\pi$ rad, es decir, 32.4°.
En ese instante,

$$
\cos(0.18\pi) = 0.84433, \qquad \operatorname{sen}(0.18\pi) = 0.53583, \qquad i = 5 \times 0.84433 = 4.2216\ \text{A}
$$

*Ecuaciones.*

- a) Con $v = 3i$, la tensión es proporcional a la corriente, como en un resistor de 3 Ω:

$$
v = 15\cos(60\pi t)\ \text{V}, \qquad p = vi = 3i^2 = 75\cos^2(60\pi t)\ \text{W}
$$

- b) Con $v = 3\,di/dt$, la tensión es proporcional a la derivada de la corriente, como en un inductor de 3 H (capítulo 6). La derivada del coseno aporta el factor $60\pi$ y cambia el coseno por un seno con signo menos:

$$
\frac{di}{dt} = -300\pi\operatorname{sen}(60\pi t)\ \text{A/s}, \qquad v = -900\pi\operatorname{sen}(60\pi t)\ \text{V}
$$

$$
p = vi = -4500\pi\operatorname{sen}(60\pi t)\cos(60\pi t) = -2250\pi\operatorname{sen}(120\pi t)\ \text{W}
$$

El último paso usa la identidad $\operatorname{sen}x\cos x = \tfrac12\operatorname{sen}2x$.

*Solución.*

- a) $p = 75\cos^2(0.18\pi) = 75 \times 0.71289 \approx 53.47\ \text{W}$ (el libro redondea la última cifra y escribe 53.48 W), positiva como en todo resistor.
- b) Con $2250\pi = 7068.58$ y $\operatorname{sen}(0.36\pi) = 0.90483$, $p = -7068.58 \times 0.90483 \approx -6396\ \text{W} = -6.396\ \text{kW}$: en ese instante el elemento devuelve energía, como el del ejemplo propio 1.2.

*Comprobación.*
Se calculan la tensión y la corriente en el instante pedido y se multiplican los dos números, sin pasar por la expresión de $p(t)$.

- a) $v = 3 \times 4.2216 = 12.665$ V y $p = 12.665 \times 4.2216 \approx 53.47$ W.
- b) $v = -900\pi \times 0.53583 = -2827.43 \times 0.53583 = -1515.0$ V y $p = -1515.0 \times 4.2216 \approx -6396$ W.

Los signos también concuerdan con la física de cada elemento.
En a) la potencia es un cuadrado y no puede ser negativa: oscila entre 0 y 75 W, con una media de 37.5 W.
En b) la potencia es una senoide de media nula y amplitud $2250\pi \approx 7069$ W: en $t = 3$ ms la corriente es positiva y está disminuyendo, la tensión es negativa y el elemento entrega la energía que absorbió antes.

??? example "Código del ejemplo 1.5"

    === "Python"

        ```python title="ejemplo_1_5.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_5.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_5.m"
        ```

!!! warning "Errata del libro"
    El ejemplo 1.5, p. 13, dice $p = v_i$ en el caso a), con $i$ como subíndice; debe decir $p = vi$, porque es el producto de la tensión por la corriente.

#### Problema de práctica 1.5: otras dos leyes del elemento

Con la misma corriente del ejemplo 1.5, se pide la potencia en $t = 5$ ms para a) $v = 2i$ V y b) $v = 10 + 5\int_0^t i\,dt$ V (p. 13).
Respuesta del libro: a) 17.27 W, b) 29.7 W.

*Planteo.*
La corriente sigue entrando por el terminal $+$, de modo que $p = vi$ es la potencia absorbida.
En $t = 5$ ms el argumento vale $60\pi \times 0.005 = 0.3\pi$ rad, es decir, 54°, y

$$
\cos(0.3\pi) = 0.5877853, \qquad \operatorname{sen}(0.3\pi) = 0.8090170, \qquad i = 5 \times 0.5877853 = 2.938926\ \text{A}
$$

La ley b) suma una tensión constante de 10 V y un término proporcional a la carga que entró desde $t = 0$, como la de un capacitor cargado (capítulo 6).

*Ecuaciones.*

- a) $p = vi = 2i^2 = 50\cos^2(60\pi t)\ \text{W}$.
- b) La integral de la corriente es la carga que entró desde $t = 0$:

$$
\int_0^t 5\cos(60\pi x)\,dx = \frac{5}{60\pi}\operatorname{sen}(60\pi t) = 0.02652582\operatorname{sen}(60\pi t)\ \text{C}, \qquad p = \left[10 + 5 \times 0.02652582\operatorname{sen}(60\pi t)\right] i
$$

*Solución.*

- a) $p = 50 \times 0.5877853^2 = 50 \times 0.3454915 = 17.27\ \text{W}$.
- b) La integral vale $0.02652582 \times 0.8090170 = 0.02145984$ C, la tensión $v = 10 + 5 \times 0.02145984 = 10.10730$ V, y $p = 10.10730 \times 2.938926 = 29.70\ \text{W}$.

En b) casi toda la potencia proviene del término constante de 10 V, que aporta $10 \times 2.938926 = 29.39$ W; el término de la integral agrega 0.32 W.

*Comprobación.*
En a) se multiplican los dos números del instante, sin la expresión de $p(t)$: $v = 2 \times 2.938926 = 5.877853$ V y $p = 5.877853 \times 2.938926 = 17.27$ W.
En b) la integral se calcula sin la primitiva, con la regla de Simpson y los valores de la corriente en 0, 2.5 y 5 ms (5, 4.455033 y 2.938926 A):

$$
\int_0^{0.005} i\,dt \approx \frac{0.005}{6}\left(5 + 4 \times 4.455033 + 2.938926\right) = 0.02146588\ \text{C}
$$

que difiere de la primitiva en 0.03 % y lleva a $v = 10.10733$ V y $p = 29.70$ W, el mismo valor con cuatro cifras.

??? example "Código del problema de práctica 1.5"

    === "Python"

        ```python title="problema_de_practica_1_5.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_5.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_5.m"
        ```

### Ejemplo 1.6 del libro: la energía de una lámpara

Se pide la energía que consume una lámpara de 100 W encendida durante 2 h (p. 13).

*Planteo.*
La incógnita es la energía $w$ absorbida por la lámpara.
Los 100 W son su potencia nominal, que se toma constante mientras está encendida; con potencia constante, la integral de (1.9) se reduce a un producto.
La única decisión es la unidad del tiempo: en segundos el resultado queda en joules, y en horas, en watts-hora.

*Ecuaciones.*

$$
w = \int_{t_0}^{t} p\,dt = p\,\Delta t
$$

*Solución.*
Con el tiempo en segundos, $\Delta t = 2\ \text{h} \times 60\ \text{min/h} \times 60\ \text{s/min} = 7200\ \text{s}$:

$$
w = 100\ \text{W} \times 7200\ \text{s} = 720\,000\ \text{J} = 720\ \text{kJ}
$$

Con el tiempo en horas:

$$
w = 100\ \text{W} \times 2\ \text{h} = 200\ \text{Wh} = 0.2\ \text{kWh}
$$

*Comprobación.*
Las dos cifras son la misma energía: $200\ \text{Wh} \times 3600\ \text{J/Wh} = 720\,000\ \text{J}$, o bien $0.2\ \text{kWh} \times 3.6\ \text{MJ/kWh} = 0.72\ \text{MJ}$.
Como referencia de escala, la batería de teléfono de 15.4 Wh citada más arriba guarda menos del 8 % de esa energía.

??? example "Código del ejemplo 1.6"

    === "Python"

        ```python title="ejemplo_1_6.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_6.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_6.m"
        ```

#### Problema de práctica 1.6: el tiempo que tarda una estufa en consumir 30 kJ

Un elemento de estufa toma 15 A de una línea de 120 V; se pide el tiempo que tarda en consumir 30 kJ (p. 13).
Respuesta del libro: $t = 16.667\ \text{s}$.

*Planteo.*
Es el ejemplo 1.6 al revés: se conoce la energía y se busca el tiempo.
La potencia no es un dato, pero sale de $p = vi$ con la tensión de la línea y la corriente del elemento, ambas constantes.
Con potencia constante, la energía es el producto $w = p\,\Delta t$.

*Ecuaciones.*

$$
p = v\,i, \qquad \Delta t = \frac{w}{p}
$$

*Solución.*

$$
p = 120\ \text{V} \times 15\ \text{A} = 1800\ \text{W}, \qquad \Delta t = \frac{30\,000\ \text{J}}{1800\ \text{W}} = 16.667\ \text{s}
$$

*Comprobación.*
Por el camino de la carga, con la definición (1.3): en $50/3 = 16.667$ s pasan $q = 15 \times 50/3 = 250$ C, y cada coulomb entrega 120 J al recorrer el elemento, $120 \times 250 = 30\,000$ J.

??? example "Código del problema de práctica 1.6"

    === "Python"

        ```python title="problema_de_practica_1_6.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_6.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_6.m"
        ```

*Libro: sección 1.5, ecuaciones (1.5)–(1.9), figuras 1.8–1.10, ejemplos 1.5 y 1.6.*

## 1.6 Elementos de circuito

### Elementos pasivos y activos

- Un elemento **pasivo** no puede entregar, en total, más energía de la que recibió: resistores, capacitores e inductores.
- Un elemento **activo** puede aportar energía neta al circuito: generadores, baterías, amplificadores operacionales.

De los elementos activos, los que más se usan en los modelos son las fuentes, que pueden ser independientes o dependientes.

La clasificación se refiere a la energía neta, no a la potencia de un instante.
Un inductor o un capacitor pueden tener potencia negativa durante un intervalo (ejemplo 1.5, caso b), pero sólo devuelven energía que absorbieron antes: siguen siendo pasivos.
A la inversa, un elemento activo puede absorber potencia en un circuito dado, como la fuente del ejemplo propio 1.4: es activo por lo que puede hacer, no por lo que hace en cada caso.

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

El razonamiento es directo con $p = vi$.
En una fuente de tensión, $v$ está fijada y la corriente es la que pida el circuito conectado: si esa corriente crece sin límite, la potencia $vi$ también.
En una fuente de corriente ocurre lo mismo con los papeles cambiados: $i$ está fijada y la tensión es la que haga falta para sostenerla.
Ninguna fuente real se comporta así; el modelo ideal es válido mientras la corriente (o la tensión) que resulta del análisis esté dentro de lo que el aparato real puede dar sin que su valor nominal cambie de manera apreciable.

### Qué se conoce y qué no de cada fuente

| Fuente | Dato | Incógnita | Cómo se obtiene la incógnita |
|---|---|---|---|
| de tensión (independiente o dependiente) | la tensión entre sus terminales | la corriente que la recorre, en valor y en sentido | del resto del circuito |
| de corriente (independiente o dependiente) | la corriente que la recorre | la tensión entre sus terminales, en valor y en polaridad | del resto del circuito |

Tres consecuencias prácticas:

- La potencia de una fuente no puede calcularse mirando sólo la fuente: hace falta la magnitud que no fija, y esa magnitud depende de todo lo demás.
- Una fuente de corriente tiene tensión entre sus terminales aunque no esté rotulada. En el ejemplo 1.7 esa tensión se lee en el elemento conectado a los mismos dos puntos.
- El signo de la potencia de una fuente no está determinado de antemano: depende del sentido de la corriente (o de la polaridad de la tensión) que resulte.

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

La unidad de cada ganancia se obtiene de exigir que los dos miembros de la ley tengan la misma unidad.
En $v = \mu\,v_x$ hay volts a ambos lados, y $\mu$ no tiene unidad; lo mismo ocurre con $\beta$ en $i = \beta\,i_x$.
En $v = r\,i_x$ el miembro izquierdo está en volts y $i_x$ en amperes, así que $r$ está en V/A, que es el ohm (capítulo 2).
En $i = g\,v_x$, $g$ está en A/V, que es el siemens.

Una fuente dependiente se lee en tres pasos:

1. **Qué impone:** el símbolo. Un rombo con $+$ y $-$ fija una tensión; un rombo con flecha fija una corriente.
2. **Qué la controla:** la letra de su rótulo ($v_x$, $i$, $I$) y el lugar del circuito donde esa letra está definida, con su polaridad o su sentido.
3. **Cuánto vale:** la ganancia por el valor de la variable de control, con su signo. Si la variable de control resulta negativa, la fuente impone un valor negativo respecto de su propia referencia.

Mientras la variable de control no se conozca, el valor de la fuente tampoco: en los circuitos de los capítulos 2 y 3 la variable de control es una incógnita más, y su definición aporta la ecuación que falta.
Si la variable de control vale cero, la fuente impone cero; en eso se diferencia de una fuente independiente, cuyo valor no depende de nada de lo que ocurra en el circuito.

![Circuito con una batería de 5 V, elementos A, B y C, y a la derecha una fuente de tensión en rombo de valor 10i, donde i es la corriente que baja por C.](img/cap01/fig-1-14.png)

En la figura 1.14 la fuente de la derecha impone una tensión de $10i$ volts, donde $i$ es la corriente por el elemento $C$: es una FTCC con $r = 10\ \Omega$.
Que el control sea una corriente no convierte a la fuente en una fuente de corriente; lo que indica el tipo de fuente es el símbolo: polaridad $+/-$ indica tensión, flecha indica corriente.

### Ejemplo 1.7 del libro: balance de potencia con una fuente controlada

En el circuito de la figura 1.15 se conocen todas las tensiones y corrientes; se pide la potencia de cada uno de sus cuatro elementos y cuáles la entregan (pp. 16–17).

![Circuito con una fuente de tensión de 20 V (p1), un elemento superior con 12 V (+ a la izquierda) recorrido por I = 5 A hacia la derecha (p2), un elemento vertical con 8 V (+ arriba) por el que bajan 6 A (p3) y una fuente de corriente dependiente de valor 0.2I con flecha hacia arriba (p4).](img/cap01/fig-1-15.png)

El PDF del libro muestra dos rótulos incompletos, «2» en lugar de $p_2$ y «0.2» en lugar de $0.2I$; en la figura se restituyeron a partir del texto del ejemplo.
$I = 5\ \text{A}$ es la corriente del elemento 2, la misma que recorre la fuente de 20 V, que está en serie con él.

*Planteo.*
Las incógnitas son las cuatro potencias, $p_1$ a $p_4$, todas escritas como potencias absorbidas.
Para cada elemento hacen falta tres datos: su tensión con la polaridad, su corriente con el sentido, y el terminal por el que esa corriente entra.
Dos de esos datos no están rotulados en la figura y se deducen de las conexiones:

- la corriente de la fuente de 20 V es $I = 5$ A, porque la fuente y el elemento 2 están uno a continuación del otro, sin derivación entre ellos; sale de la fuente por su terminal $+$;
- la tensión de la fuente dependiente es de 8 V con el $+$ arriba, porque está conectada a los mismos dos puntos que el elemento 3.

La fuente dependiente es de corriente (rombo con flecha) y está controlada por una corriente: es una FCCC con ganancia 0.2, que impone $0.2I = 0.2 \times 5 = 1$ A hacia arriba.

*Ecuaciones.*
Con la convención pasiva, $p = +vi$ si la corriente entra por el $+$ y $p = -vi$ si entra por el $-$:

$$
p_1 = -20\,I, \qquad p_2 = 12\,I, \qquad p_3 = 8 \times 6, \qquad p_4 = -8\,(0.2\,I)
$$

*Solución.*

| Elemento | Tensión | Corriente y terminal | Potencia absorbida | Estado |
|---|---|---|---|---|
| 1: fuente de 20 V | 20 V | 5 A, sale por el $+$ | $-20\cdot5 = -100$ W | entrega 100 W |
| 2: elemento serie | 12 V | 5 A, entra por el $+$ | $12\cdot5 = 60$ W | absorbe |
| 3: elemento vertical | 8 V | 6 A, entra por el $+$ | $8\cdot6 = 48$ W | absorbe |
| 4: fuente $0.2I$ | 8 V | $0.2\cdot5 = 1$ A, sale por el $+$ | $-8\cdot1 = -8$ W | entrega 8 W |

*Comprobación.*
El balance de potencia, que es la comprobación del libro:

$$
p_1 + p_2 + p_3 + p_4 = -100 + 60 + 48 - 8 = 0
$$

Las dos fuentes entregan 108 W y los dos elementos pasivos absorben 108 W, como exige la ecuación (1.8).

Una segunda comprobación, independiente de las potencias, adelanta las leyes del capítulo 2 y controla los datos de la figura.
Al punto de unión superior derecho llegan los 5 A del elemento 2 y el ampere de la fuente dependiente, y de él parten los 6 A que bajan por el elemento 3: $5 + 1 = 6$.
Recorriendo el lazo de la izquierda, la subida de 20 V de la fuente es igual a la suma de las caídas en los elementos 2 y 3: $20 = 12 + 8$.
Los datos son, entonces, coherentes entre sí, y ésa es la razón de fondo por la que el balance de potencia cierra.

??? example "Código del ejemplo 1.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap01/ejemplo_1_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_1_7.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_7.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_7.m"
        ```

#### Problema de práctica 1.7: balance con una fuente de tensión controlada

Se pide la potencia que absorbe o entrega cada uno de los cuatro elementos del circuito de la figura 1.16 (p. 17).
Respuesta del libro: $p_1 = -40$ W, $p_2 = 16$ W, $p_3 = 9$ W, $p_4 = 15$ W.

![Circuito del problema de práctica 1.7: a la izquierda el elemento p1 con 5 V (+ arriba), del que sale una corriente de 8 A hacia la derecha por el conductor superior; en ese conductor, una fuente de 2 V (p2) con el + a la izquierda; en el centro, una fuente de tensión dependiente 0.6I (p3, rombo con el + arriba) por la que bajan 3 A; a la derecha, el elemento p4 con 3 V (+ arriba), al que llega I = 5 A por el conductor superior.](img/cap01/fig-1-16.png)

*Planteo.*
Las incógnitas son las cuatro potencias, escritas como potencias absorbidas.
Se llama $l$ al punto de unión superior izquierdo y $m$ al conductor superior a la derecha de la fuente de 2 V, que une la fuente dependiente con el elemento 4; el conductor inferior es la referencia.
La fuente dependiente tiene polaridad $+/-$: es una fuente de tensión, controlada por la corriente $I$ del elemento 4 (una FTCC), y vale $0.6I = 0.6 \times 5 = 3$ V, la misma tensión que el elemento 4, que está conectado a los mismos dos puntos.
Los 8 A que salen del elemento 1 recorren la fuente de 2 V, porque no hay derivación entre ellos, y entran por su terminal $+$.

*Ecuaciones.*
Con la convención pasiva, $p = +vi$ si la corriente entra por el $+$ y $p = -vi$ si sale por él:

$$
p_1 = -5 \times 8, \qquad p_2 = 2 \times 8, \qquad p_3 = (0.6\,I) \times 3, \qquad p_4 = 3 \times I
$$

*Solución.*

| Elemento | Tensión | Corriente y terminal | Potencia absorbida | Estado |
|---|---|---|---|---|
| 1 | 5 V | 8 A, sale por el $+$ | $-5\cdot8 = -40$ W | entrega 40 W |
| 2: fuente de 2 V | 2 V | 8 A, entra por el $+$ | $2\cdot8 = 16$ W | absorbe |
| 3: fuente $0.6I$ | 3 V | 3 A, entra por el $+$ | $3\cdot3 = 9$ W | absorbe |
| 4 | 3 V | 5 A, entra por el $+$ | $3\cdot5 = 15$ W | absorbe |

En este circuito sólo el elemento 1 entrega potencia: las dos fuentes, la independiente de 2 V y la dependiente, la absorben.

*Comprobación.*
El balance de potencia se cumple: $-40 + 16 + 9 + 15 = 0$.
Los datos de la figura son coherentes con las leyes del capítulo 2: al nodo $m$ llegan 8 A y salen $3 + 5 = 8$ A, y en el lazo de la izquierda la tensión de 5 V del elemento 1 es igual a la suma de las de la fuente de 2 V y de la fuente dependiente, $2 + 3 = 5$ V.
La simulación de la caja, con los elementos 1 y 4 representados por fuentes de corriente de 8 A y 5 A, da las mismas cuatro potencias.

??? example "Código del problema de práctica 1.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_7.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_1_7.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_7.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_7.m"
        ```

Los mismos cálculos, planteados como un sistema de análisis nodal modificado, están en la [página de ejercicios del capítulo](../exercises/sadiku-cap01.md).

### Ejemplo propio 1.4: una fuente que absorbe potencia

Cuatro elementos están conectados entre los mismos dos nodos $a$ y $b$, de modo que todos tienen $v_{ab} = 10\ \text{V}$ (el $+$ en $a$):

| Elemento | Tipo | Corriente |
|---|---|---|
| 1 | fuente de corriente independiente | 6 A, sale del elemento por $a$ |
| 2 | resistor | $i_x = 4\ \text{A}$, entra al elemento por $a$ |
| 3 | FCCC de valor $0.5\,i_x$ | sale del elemento por $a$ |
| 4 | fuente de tensión independiente de 10 V, $+$ en $a$ | desconocida |

![Cuatro ramas verticales en paralelo entre el conductor superior, nodo a, y el inferior, nodo b. De izquierda a derecha: 1, fuente de corriente independiente de 6 A con la flecha hacia a; 2, resistor con la tensión v_ab, el + en a, y la corriente i_x = 4 A que baja desde a; 3, fuente de corriente controlada (rombo) de valor 0.5 i_x con la flecha hacia a; 4, fuente de tensión de 10 V con el + en a.](img/cap01/esquema-fuente-que-absorbe.png)

Se piden la potencia de cada elemento y la corriente de la fuente de tensión, y si esa fuente entrega o absorbe.

*Planteo.*
Todavía no se dispone de las leyes de Kirchhoff (capítulo 2), pero no hacen falta: con tres potencias conocidas, la cuarta se obtiene de la ecuación (1.8).
Como en toda fuente de tensión ideal, su corriente no es un dato sino una consecuencia del resto del circuito.
Para cada elemento, «entra por $a$» equivale a «entra por el $+$».

*Ecuaciones.*
Con la convención pasiva y el balance de potencia:

$$
p_1 = -10 \times 6, \qquad p_2 = 10\,i_x, \qquad p_3 = -10 \times 0.5\,i_x, \qquad p_1 + p_2 + p_3 + p_4 = 0
$$

*Solución.*

- $p_1 = -10\cdot 6 = -60\ \text{W}$: la fuente de corriente entrega 60 W.
- $p_2 = 10\cdot 4 = 40\ \text{W}$: el resistor absorbe 40 W.
- La FCCC vale $0.5\cdot 4 = 2\ \text{A}$ y sale por el $+$: $p_3 = -10\cdot 2 = -20\ \text{W}$, entrega 20 W.

Del balance de potencia:

$$
p_4 = -(p_1 + p_2 + p_3) = -(-60 + 40 - 20) = 40\ \text{W}
$$

La potencia es positiva, así que la fuente de 10 V absorbe 40 W; su corriente es $40/10 = 4\ \text{A}$ y entra por su terminal $+$.

*Verificación.*
Adelantando la ley de corrientes de Kirchhoff: al nodo $a$ llegan $6 + 2 = 8\ \text{A}$ desde las dos fuentes de corriente, y salen $4 + 4 = 8\ \text{A}$ hacia el resistor y la fuente de tensión.
La simulación de la caja, con el resistor de $10/4 = 2.5\ \Omega$, obtiene la corriente de la fuente de 10 V sin usar el balance: 4 A, que entran por su terminal $+$.
La fuente de tensión se comporta como una batería en carga: es un elemento activo que, en este circuito, recibe energía.

??? example "Código del ejemplo propio 1.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap01/propio_1_4.cir"
        ```

    === "Python"

        ```python title="propio_1_4.py"
        --8<-- "src/course/apuntes/cap01/propio_1_4.py"
        ```

    === "Octave"

        ```matlab title="propio_1_4.m"
        --8<-- "src/course/apuntes/cap01/propio_1_4.m"
        ```

*Libro: sección 1.6, figuras 1.11–1.15, ejemplo 1.7 (p. 16).*

## 1.7 Aplicaciones

Esta sección es optativa en el libro; sirve para ver las definiciones aplicadas a dos situaciones concretas.

### Tubo de rayos catódicos

En el tubo de un televisor antiguo (figuras 1.17 y 1.18 del libro) un cañón emite un haz de electrones que una tensión elevada acelera hacia la pantalla, y dos pares de placas lo desvían para barrer la imagen.
El haz es una corriente aunque no circule por un cable: si llegan $n$ electrones por segundo, la corriente vale $|i| = n\,|e|$, con sentido opuesto al del movimiento de los electrones.
La potencia que la fuente de aceleración entrega al haz es el producto de esa corriente por la tensión de aceleración.

![Esquema simplificado de un tubo de rayos catódicos: la flecha q indica el avance de la carga del haz hacia la pantalla, la flecha i apunta en sentido contrario y una fuente Vo acelera el haz.](img/cap01/fig-1-18.png)

Las dos fórmulas se obtienen de las definiciones del capítulo.
Si por una sección del tubo pasaron $N(t)$ electrones hasta el instante $t$, la carga que la atravesó es $q = N\,e$, y como $e$ es constante,

$$
i = \frac{dq}{dt} = e\,\frac{dN}{dt}
$$

donde $dN/dt$ es el número de electrones por segundo (el libro llama $n$ a la cantidad de electrones y escribe $dn/dt$).
El signo de $e$ pasa a la corriente: una corriente negativa en el sentido en que avanza el haz equivale a una positiva en el sentido contrario, y así se dibuja la flecha $i$ de la figura 1.18.

Para la potencia, cada electrón que recorre la tensión de aceleración $V_o$ gana una energía $|e|\,V_o$, ecuación (1.3) con la carga de un electrón.
Con $dN/dt$ electrones por segundo, la energía que la fuente entrega al haz por unidad de tiempo es

$$
p = |e|\,V_o\,\frac{dN}{dt} = V_o\,|i|
$$

que es $p = vi$ aplicada al haz.
La fórmula deja de lado todo lo demás que consume el tubo (el filamento que calienta el cañón, las placas de deflexión): es la potencia del haz, no la del aparato.

Por ejemplo, con $5\times10^{14}$ electrones por segundo y 20 kV de aceleración:

$$
|i| = 5\times10^{14} \times 1.602\times10^{-19} \approx 8.01\times10^{-5}\ \text{A} = 80.1\ \mu\text{A}, \qquad p = 20\,000 \times 8.01\times10^{-5} \approx 1.60\ \text{W}
$$

### Ejemplo 1.8 del libro: la tensión que acelera el haz

El haz de un tubo de imagen lleva $10^{15}$ electrones por segundo y se pide la tensión $V_o$ necesaria para que su potencia sea de 4 W (p. 18).
Es el cálculo inverso del anterior: se parte de la potencia y se obtiene la tensión.

*Planteo.*
La incógnita es $V_o$, la tensión entre el cañón y la pantalla (figura 1.18).
Los datos son el flujo de electrones y la potencia del haz.
Primero se obtiene la corriente del haz a partir del flujo de electrones, y después la tensión a partir de $p = V_o\,|i|$.
El libro redondea la carga del electrón a $-1.6\times10^{-19}$ C, y aquí se usa el mismo valor para reproducir su resultado.

*Ecuaciones.*

$$
i = e\,\frac{dN}{dt}, \qquad V_o = \frac{p}{|i|}
$$

*Solución.*

$$
i = \left(-1.6\times10^{-19}\ \text{C}\right) \times 10^{15}\ \text{s}^{-1} = -1.6\times10^{-4}\ \text{A} = -0.16\ \text{mA}
$$

El signo negativo indica que la corriente tiene sentido opuesto al del avance del haz.
Para la potencia cuenta el valor absoluto:

$$
V_o = \frac{4\ \text{W}}{1.6\times10^{-4}\ \text{A}} = 25\,000\ \text{V} = 25\ \text{kV}
$$

*Comprobación.*
Por otro camino, con la energía de cada electrón: al recorrer 25 kV un electrón gana $1.6\times10^{-19} \times 25\,000 = 4\times10^{-15}$ J, y $10^{15}$ electrones por segundo transportan $4\times10^{-15} \times 10^{15} = 4$ J cada segundo, es decir, 4 W.
Con el valor más preciso de la carga, $1.602\times10^{-19}$ C, la corriente es de 0.1602 mA y la tensión, de 24.97 kV: el redondeo del libro cambia el resultado en poco más de una parte en mil.

??? example "Código del ejemplo 1.8"

    === "Python"

        ```python title="ejemplo_1_8.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_8.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_8.m"
        ```

!!! warning "Errata del libro"
    El ejemplo 1.8, p. 18, dice que el electrón fluye en dirección opuesta al flujo de electrones; debe decir que la corriente circula en sentido opuesto al movimiento de los electrones, porque eso indica el signo negativo de $i$ y eso muestra la figura 1.18.

#### Problema de práctica 1.8: la potencia del haz de un tubo de imagen

El haz de un tubo de imagen lleva $10^{13}$ electrones por segundo y lo acelera una diferencia de potencial de 30 kV; se pide la potencia del haz (p. 18).
Respuesta del libro: $p = 48\ \text{mW}$.

*Planteo.*
Es el camino directo de la sección «Tubo de rayos catódicos»: primero la corriente del haz a partir del flujo de electrones, después la potencia con la tensión de aceleración.
Como en el ejemplo 1.8, se usa la carga del electrón redondeada a $1.6\times10^{-19}$ C en valor absoluto, y para la potencia cuenta el valor absoluto de la corriente.

*Ecuaciones.*

$$
|i| = |e|\,\frac{dN}{dt}, \qquad p = V_o\,|i|
$$

*Solución.*

$$
|i| = 1.6\times10^{-19}\ \text{C} \times 10^{13}\ \text{s}^{-1} = 1.6\times10^{-6}\ \text{A} = 1.6\ \mu\text{A}, \qquad p = 30\,000\ \text{V} \times 1.6\times10^{-6}\ \text{A} = 0.048\ \text{W} = 48\ \text{mW}
$$

*Comprobación.*
Por la energía de cada electrón: al recorrer 30 kV gana $1.6\times10^{-19} \times 30\,000 = 4.8\times10^{-15}$ J, y $10^{13}$ electrones por segundo suman $4.8\times10^{-15} \times 10^{13} = 0.048$ J cada segundo, 48 mW.
Con la carga más precisa, $1.602\times10^{-19}$ C, resulta 48.06 mW.

??? example "Código del problema de práctica 1.8"

    === "Python"

        ```python title="problema_de_practica_1_8.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_8.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_8.m"
        ```

### Factura de electricidad

La factura tiene dos partes: un cargo fijo, que se paga aunque el consumo sea nulo porque la conexión a la red tiene su propio costo, y un cargo por la **energía** medida en kWh (el libro deja de lado, por ahora, los cargos por demanda y por factor de potencia).
En la tabla 1.3 del libro, el calentador de agua es, con amplia diferencia, el mayor consumo mensual de un hogar típico.
En una tarifa **por bloques** el precio del kWh depende del tramo de consumo: el consumo se reparte entre los bloques en orden, y cada parte se paga a su precio.

La tabla 1.3 da el consumo mensual medio de catorce aparatos en una familia de cinco personas.
Los mayores son el calentador de agua (500 kWh), la lavadora (120 kWh) y, con 100 kWh cada uno, el refrigerador, la iluminación y la estufa eléctrica; los menores, el tostador (4 kWh) y el reloj (2 kWh).
Sumados, los catorce dan 1111 kWh por mes, de los que el calentador es el 45 %.
Un consumo en kWh no dice cuánta potencia tiene el aparato: el refrigerador, de poca potencia pero conectado todo el día, consume lo mismo que la estufa, de mucha potencia y uso breve.
La energía es el producto de las dos cosas, $w = p\,\Delta t$.

Para calcular una factura por bloques:

1. Obtener la energía del período en kWh; si los datos son potencias y horas de uso, $w\,[\text{kWh}] = P\,[\text{kW}] \times t\,[\text{h}]$ para cada aparato, y se suman.
2. Repartir esa energía entre los bloques, en orden, llenando cada uno hasta su tope antes de pasar al siguiente.
3. Multiplicar la energía de cada bloque por su precio y sumar los importes.
4. Agregar el cargo fijo.

En la tarifa del libro el precio del kWh disminuye con el consumo; hay tarifas con el orden inverso, en las que los bloques altos cuestan más, y el procedimiento es el mismo.

### Ejemplo propio 1.5: tarifa por bloques

Una tarifa residencial cobra un cargo fijo de USD 8.50, los primeros 150 kWh a USD 0.14, los 250 kWh siguientes a USD 0.11 y el resto a USD 0.08.
Se piden la factura de un mes con 520 kWh, el costo medio del kWh y el costo del kWh número 521.

*Planteo.*
Los primeros 150 kWh van al primer bloque, los 250 siguientes completan el segundo (hasta 400 kWh), y los $520 - 400 = 120$ kWh restantes van al tercero.

*Ecuaciones.*

$$
\text{factura} = 8.50 + 0.14\,E_1 + 0.11\,E_2 + 0.08\,E_3, \qquad \text{costo medio} = \frac{\text{factura}}{E_1 + E_2 + E_3}
$$

*Solución.*

| Concepto | kWh | Precio (USD/kWh) | Importe (USD) |
|---|---|---|---|
| Cargo fijo | — | — | 8.50 |
| Bloque 1 | 150 | 0.14 | 21.00 |
| Bloque 2 | 250 | 0.11 | 27.50 |
| Bloque 3 | 120 | 0.08 | 9.60 |
| **Total** | **520** | | **66.60** |

El costo medio es $66.60 / 520 = 0.1281$ USD/kWh, mientras que un kWh adicional cuesta sólo USD 0.08 (el precio del último bloque).

*Verificación.*
Los kWh de los tres bloques suman $150 + 250 + 120 = 520$.
Por el camino que usa más abajo el ejemplo 1.9 del libro: los 520 kWh al precio del último bloque importan $520 \times 0.08 = 41.60$ USD; el recargo de los primeros 150 kWh es $150 \times 0.06 = 9.00$ USD y el de los 250 siguientes, $250 \times 0.03 = 7.50$ USD; con el cargo fijo, $41.60 + 9.00 + 7.50 + 8.50 = 66.60$ USD.

!!! warning "Error típico"
    Aplicar a todo el consumo el precio del bloque en el que cae el total: $520 \times 0.08 + 8.50 = 50.10$ USD, un resultado incorrecto.

!!! note "Costo medio y costo marginal"
    El costo medio reparte todo el importe entre todos los kWh; el costo marginal es lo que cuesta un kWh más.
    La distinción reaparece en la operación de sistemas de potencia, donde el despacho de generación y los precios de la energía se deciden con costos marginales.

??? example "Código del ejemplo propio 1.5"

    === "Python"

        ```python title="propio_1_5.py"
        --8<-- "src/course/apuntes/cap01/propio_1_5.py"
        ```

    === "Octave"

        ```matlab title="propio_1_5.m"
        --8<-- "src/course/apuntes/cap01/propio_1_5.m"
        ```

### Ejemplo 1.9 del libro: una factura de 700 kWh

Una casa consume 700 kWh en un mes con un cargo fijo de USD 12.00, los primeros 100 kWh a 16 centavos, los 200 siguientes a 10 centavos y lo que pasa de 300 kWh a 6 centavos; se pide el importe de la factura (p. 19).

*Planteo.*
Las incógnitas son el importe total y, como dato derivado, el costo medio del kWh.
El consumo se reparte entre los bloques en orden, hasta agotarlo: el primer bloque recibe sus 100 kWh, el segundo sus 200 kWh, y el tercero, que no tiene tope, el resto, $700 - 100 - 200 = 400$ kWh.
Cada parte se paga al precio de su bloque, y el cargo fijo se suma una sola vez.
Los precios se pasan a dólares (16 centavos son USD 0.16) para sumar todo en la misma unidad.

*Ecuaciones.*
Con $E_k$ la energía asignada al bloque $k$ y $c_k$ su precio:

$$
\text{factura} = \text{cargo fijo} + \sum_k c_k\,E_k, \qquad \text{costo medio} = \frac{\text{factura}}{\sum_k E_k}
$$

*Solución.*

| Concepto | kWh | Precio (USD/kWh) | Importe (USD) |
|---|---|---|---|
| Cargo fijo | — | — | 12.00 |
| Bloque 1 | 100 | 0.16 | 16.00 |
| Bloque 2 | 200 | 0.10 | 20.00 |
| Bloque 3 | 400 | 0.06 | 24.00 |
| **Total** | **700** | | **72.00** |

La energía importa $16 + 20 + 24 = 60$ USD y, con el cargo fijo, la factura es de USD 72.00.
El costo medio es $72/700 \approx 0.103$ USD/kWh, unos 10.3 centavos, mientras que un kWh más costaría 6 centavos.

*Comprobación.*
Por otro camino: se valúa todo el consumo al precio del último bloque y se agregan los recargos de los dos primeros.
Los 700 kWh a 6 centavos importan USD 42.00; los primeros 100 kWh pagan 10 centavos más cada uno, USD 10.00, y los 200 siguientes, 4 centavos más, USD 8.00.

$$
42 + 10 + 8 + 12 = 72\ \text{USD}
$$

La diferencia con el error típico de aplicar el último precio a todo el consumo ($700 \times 0.06 + 12 = 54$ USD) son esos USD 18.00 de recargo.
Los kWh de los tres bloques suman $100 + 200 + 400 = 700$.

El costo medio baja a medida que el consumo crece, por dos razones: el cargo fijo se reparte entre más kWh y los kWh adicionales son los de menor precio.
El problema de práctica 1.9, a continuación, lo muestra con la misma tarifa y un consumo menor.

??? example "Código del ejemplo 1.9"

    === "Python"

        ```python title="ejemplo_1_9.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_9.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_9.m"
        ```

!!! warning "Errata del libro"
    El ejemplo 1.9, p. 19, dice «0.16/kWh centavos de dólar» (y lo mismo con 0.10 y 0.06); debe decir 0.16 dólares, o 16 centavos, por kWh, porque con 16 centavos por kWh los primeros 100 kWh importan los 16 dólares que da el libro.

!!! warning "Errata del libro"
    El ejemplo 1.9, p. 19, dice que el costo promedio es de 10.2 centavos/kWh; debe decir 10.3 centavos/kWh, porque $72/700 = 0.1029$ dólares por kWh.

#### Problema de práctica 1.9: el costo medio de un mes de 400 kWh

Con la tarifa del ejemplo 1.9, se pide el costo medio del kWh en un mes en que la casa consume sólo 400 kWh (p. 19).
Respuesta del libro: 13.5 centavos/kWh.

*Planteo.*
Las incógnitas son la factura y el costo medio.
Los primeros dos bloques se llenan, con 100 kWh y 200 kWh, y el tercero recibe el resto, $400 - 300 = 100$ kWh.
El cargo fijo de USD 12.00 no cambia con el consumo.

*Ecuaciones.*

$$
\text{factura} = 12 + 0.16\,E_1 + 0.10\,E_2 + 0.06\,E_3, \qquad \text{costo medio} = \frac{\text{factura}}{E_1 + E_2 + E_3}
$$

*Solución.*

| Concepto | kWh | Precio (USD/kWh) | Importe (USD) |
|---|---|---|---|
| Cargo fijo | — | — | 12.00 |
| Bloque 1 | 100 | 0.16 | 16.00 |
| Bloque 2 | 200 | 0.10 | 20.00 |
| Bloque 3 | 100 | 0.06 | 6.00 |
| **Total** | **400** | | **54.00** |

El costo medio es $54/400 = 0.135$ USD/kWh, 13.5 centavos, contra 10.29 centavos con 700 kWh.

*Comprobación.*
Por el camino del ejemplo 1.9: los 400 kWh a 6 centavos importan USD 24.00, el recargo de los primeros 100 kWh es USD 10.00 y el de los 200 siguientes, USD 8.00; con el cargo fijo, $24 + 10 + 8 + 12 = 54$ USD.
La diferencia con el mes de 700 kWh son los 300 kWh del tercer bloque, $300 \times 0.06 = 18$ USD, y en efecto $72 - 54 = 18$.

??? example "Código del problema de práctica 1.9"

    === "Python"

        ```python title="problema_de_practica_1_9.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_9.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_9.m"
        ```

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

### Qué aporta cada paso

| Paso | Qué se hace | Qué evita |
|---|---|---|
| 1. Definir | se reescribe el enunciado con las dudas resueltas | resolver bien un problema distinto del pedido |
| 2. Reunir | esquema rotulado, datos, incógnita con nombre y referencia | signos ambiguos al escribir las ecuaciones |
| 3. Elegir | lista de métodos, con el número de incógnitas de cada uno | un sistema de ecuaciones más grande de lo necesario |
| 4. Resolver | ecuaciones con símbolos, después los números | arrastrar un error numérico sin poder ubicarlo |
| 5. Verificar | un segundo cálculo que no repite el primero | presentar un resultado con un error de signo |
| 6. Decidir | se presenta, o se vuelve al paso 3 | dar por bueno un resultado que no cierra |

El libro insiste en dos de ellos.
El primero es el que más tiempo ahorra, porque los demás se apoyan en él: un enunciado suele estar incompleto, y las preguntas que deja abiertas se contestan antes de calcular, consultando a quien lo planteó o, si no es posible, eligiendo un supuesto y dejándolo escrito.
El tercero pide registrar las alternativas descartadas, porque a ellas se vuelve si el método elegido no da resultado.

El paso 5 exige un camino distinto del usado para resolver: repetir las mismas cuentas repite los mismos errores.
En este capítulo los caminos disponibles son el balance de potencia, la comprobación de unidades y el cálculo en otro orden; a partir del capítulo 2 se agregan las leyes de Kirchhoff y, para circuitos más grandes, la simulación.
El lazo del diagrama no vuelve al paso 1 sino al 3, pero el libro advierte que presentar una solución lleva con frecuencia a precisar mejor el problema, y entonces el proceso recomienza desde la definición.

### Ejemplo 1.10 del libro: el método aplicado

Se pide la corriente por el resistor de 8 Ω de un circuito con dos fuentes de tensión (5 V y 3 V) y resistores de 2 Ω, 8 Ω y 4 Ω (figuras 1.19 a 1.21, pp. 21–22).
El ejemplo se desarrolla con los seis pasos del método: los pasos 1 a 3 son el planteo, el paso 4 reúne las ecuaciones y la solución, y el paso 5 es la comprobación.

**Paso 1.**
En el enunciado original no se indica la polaridad de la fuente de 3 V; el libro la fija con el $+$ abajo, y así se resuelve aquí.
Frente a un dato que falta hay tres salidas, en este orden de preferencia: consultar; resolver con las dos polaridades, si el tiempo alcanza; o suponer una y dejar constancia del supuesto.
El dato no es menor: al final del ejemplo se muestra que con la otra polaridad la corriente pedida casi se duplica.

**Paso 2.**
Se rotula el circuito: el nodo superior central tiene tensión $v_1$ respecto del nodo inferior (referencia), y desde ese nodo salen tres corrientes, $i_1$ hacia la izquierda, $i_2$ hacia abajo por el resistor de 8 Ω e $i_3$ hacia la derecha.
La incógnita pedida recibe un nombre, $i_{8\Omega}$, y un sentido de referencia, hacia abajo; con ese sentido, $i_{8\Omega} = i_2$.

![Circuito con fuente de 5 V a la izquierda (+ arriba), resistor de 2 Ω, nodo central v1, resistor de 8 Ω hacia el nodo de referencia, resistor de 4 Ω y fuente de 3 V a la derecha con el + abajo; se indican las corrientes i1, i2, i3 que salen del nodo v1 y dos lazos.](img/cap01/fig-1-21.png)

**Paso 3.**
El libro compara tres caminos, que se distinguen por el número de incógnitas:

| Método | Incógnitas | Ecuaciones simultáneas |
|---|---|---|
| Leyes de Kirchhoff y ley de Ohm, aplicadas directamente | las tres corrientes de rama | tres |
| Análisis de lazo (también llamado análisis de mallas) | las dos corrientes de lazo de la figura 1.21 | dos |
| Análisis nodal | la tensión $v_1$ | una |

Hay una sola tensión desconocida, $v_1$, de modo que plantear una única ecuación en el nodo central es el camino más breve.
Este método (análisis nodal) y las leyes que usa (ley de Ohm, $i = v/R$, y ley de corrientes de Kirchhoff) se estudian en los capítulos 2 y 3; aquí se adelantan para ilustrar el procedimiento.

**Paso 4.**
Cada corriente que sale del nodo es la diferencia de tensión sobre su resistor dividida por la resistencia.
La diferencia se toma en el sentido de la corriente: la tensión del extremo por el que la corriente entra al resistor, $v_1$ en los tres casos, menos la del otro extremo.
El extremo izquierdo del resistor de 2 Ω está en 5 V, la tensión de la fuente de la izquierda; el extremo inferior del de 8 Ω está en 0 V, la referencia.
El extremo derecho del resistor de 4 Ω está en $-3\ \text{V}$, porque la fuente de 3 V tiene el $+$ en el nodo de referencia.
La suma de las tres corrientes que salen del nodo es cero:

$$
\underbrace{\frac{v_1 - 5}{2}}_{i_1} + \underbrace{\frac{v_1 - 0}{8}}_{i_2} + \underbrace{\frac{v_1 - (-3)}{4}}_{i_3} = 0
\quad\Longrightarrow\quad
\frac{v_1 - 5}{2} + \frac{v_1}{8} + \frac{v_1 + 3}{4} = 0
$$

Multiplicando por 8: $4v_1 - 20 + v_1 + 2v_1 + 6 = 0$, es decir, $7v_1 = 14$ y $v_1 = 2\ \text{V}$.
Entonces:

$$
i_1 = \frac{2 - 5}{2} = -1.5\ \text{A}, \qquad i_2 = \frac{2}{8} = 0.25\ \text{A}, \qquad i_3 = \frac{2 + 3}{4} = 1.25\ \text{A}
$$

**Paso 5: verificación.**
Las tres corrientes suman $-1.5 + 0.25 + 1.25 = 0$, como se impuso.
El libro verifica además las tensiones de los dos lazos de la figura 1.21, recorridos en sentido horario y contando como positivas las caídas.
El resistor de 2 Ω tiene $3\ \text{V}$ con el $+$ a la izquierda, el de 8 Ω tiene $2\ \text{V}$ con el $+$ arriba y el de 4 Ω tiene $5\ \text{V}$ con el $+$ a la izquierda:

$$
\text{lazo 1:}\ -5 + 3 + 2 = 0, \qquad \text{lazo 2:}\ -2 + 5 - 3 = 0
$$

Aquí se agregan dos comprobaciones que el libro no hace.
La primera resuelve el circuito de nuevo con el segundo método de la tabla, el análisis de lazo, con una corriente $i_A$ en el lazo izquierdo y otra $i_B$ en el derecho, ambas en sentido horario:

$$
\begin{aligned}
-5 + 2\,i_A + 8\,(i_A - i_B) &= 0 \\
8\,(i_B - i_A) + 4\,i_B - 3 &= 0
\end{aligned}
\quad\Longrightarrow\quad
\begin{aligned}
10\,i_A - 8\,i_B &= 5 \\
-8\,i_A + 12\,i_B &= 3
\end{aligned}
$$

El determinante es $10 \times 12 - 8 \times 8 = 56$, y resultan $i_A = (5 \times 12 + 8 \times 3)/56 = 1.5\ \text{A}$ e $i_B = (10 \times 3 + 8 \times 5)/56 = 1.25\ \text{A}$.
Por el resistor de 8 Ω baja $i_A - i_B = 0.25\ \text{A}$, el mismo valor, y además $i_A = -i_1$ e $i_B = i_3$.

La segunda es un balance de potencia, con la convención pasiva:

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

**Con la otra polaridad.**
Si la fuente de 3 V tuviera el $+$ arriba, el extremo derecho del resistor de 4 Ω estaría en $+3\ \text{V}$ y la ecuación del nodo cambiaría en un solo signo:

$$
\frac{v_1 - 5}{2} + \frac{v_1}{8} + \frac{v_1 - 3}{4} = 0
\quad\Longrightarrow\quad
7v_1 = 26, \qquad v_1 = 3.714\ \text{V}, \qquad i_{8\Omega} = \frac{3.714}{8} = 0.464\ \text{A}
$$

La corriente pedida sería 1.86 veces mayor: la polaridad que el enunciado omite cambia el resultado, y por eso el paso 1 la resuelve antes de calcular.

??? example "Código del ejemplo 1.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap01/ejemplo_1_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_1_10.py"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_1_10.m"
        --8<-- "src/course/apuntes/cap01/ejemplo_1_10.m"
        ```

#### Problema de práctica 1.10: el método aplicado a un problema del capítulo

El problema de práctica propone aplicar el método a algunos de los problemas más difíciles del final del capítulo, sin datos propios ni respuesta (p. 23).
Aquí se aplica al [problema 1.20](../respuestas/cap01-conceptos-basicos.md#p1-20), que pide la tensión $V_o$ en el circuito de la figura 1.31 (p. 26).

![Circuito del problema 1.20: fuente de 30 V a la izquierda (+ arriba), de la que suben 6 A; en el conductor superior, un elemento de 12 V (+ a la izquierda) recorrido por 6 A hacia la derecha; en el centro, un elemento vertical con la tensión Vo (+ arriba) por el que bajan 3 A; dos elementos de 28 V (+ a la izquierda) en paralelo hacia la derecha, el superior recorrido por Io = 2 A y el del medio por 1 A; a la derecha, una fuente de tensión dependiente 5Io con el − arriba, por la que bajan 3 A.](img/cap01/fig-1-31.png)

*Paso 1: definir.*
Se pide $V_o$, la tensión del elemento central, con el $+$ arriba.
La figura da todas las corrientes y las tensiones de los elementos de 12 V y de 28 V; los elementos son cajas de las que no se conoce la ley, de modo que la respuesta tiene que salir de las conexiones y no de una relación entre tensión y corriente.
La fuente dependiente tiene polaridad $+/-$: es una fuente de tensión controlada por la corriente $I_o$ del elemento superior de 28 V.

*Paso 2: reunir lo que se sabe.*
Se rotulan el nodo $a$ (terminal $+$ de la fuente de 30 V), el nodo $b$ (punto de unión central superior), el nodo $c$ (punto de unión superior derecho) y la referencia, el conductor inferior.
Entre $a$ y $b$ está el elemento de 12 V, con el $+$ en $a$; entre $b$ y la referencia, el elemento de tensión $V_o$; entre $b$ y $c$, los dos elementos de 28 V con el $+$ en $b$; entre $c$ y la referencia, la fuente $5I_o = 5 \times 2 = 10$ V con el $-$ en $c$.

*Paso 3: elegir el camino.*
Hay dos recorridos cerrados que contienen a $V_o$: la malla de la izquierda (fuente de 30 V, elemento de 12 V, elemento central) y el lazo de la derecha (elemento central, un elemento de 28 V, fuente dependiente).
Cada uno da $V_o$ con una sola ecuación; se elige la malla de la izquierda, que no depende de la fuente controlada, y el otro lazo queda para la verificación.

*Paso 4: resolver.*
Recorrida en sentido horario, con las caídas positivas, la LTK en la malla de la izquierda da

$$
-30 + 12 + V_o = 0 \quad\Longrightarrow\quad V_o = 18\ \text{V}
$$

*Paso 5: verificación.*
Por el lazo de la derecha: la fuente dependiente fija $v_c = -10$ V (el $-$ está en $c$), y el elemento de 28 V da $v_b = v_c + 28 = 18$ V, que es $V_o$.
Las corrientes también cierran: al nodo $b$ llegan 6 A y salen $3 + 1 + 2 = 6$ A; al nodo $c$ llegan $1 + 2 = 3$ A, los que bajan por la fuente dependiente.
El balance de potencia, con la convención pasiva:

| Elemento | Cálculo | Potencia absorbida |
|---|---|---|
| Fuente de 30 V | 6 A salen por su $+$: $-30 \cdot 6$ | $-180$ W (entrega) |
| Elemento de 12 V | $12 \cdot 6$ | 72 W |
| Elemento $V_o$ | $18 \cdot 3$ | 54 W |
| Elemento superior de 28 V | $28 \cdot 2$ | 56 W |
| Elemento del medio de 28 V | $28 \cdot 1$ | 28 W |
| Fuente $5I_o$ | 3 A entran por su $-$: $-10 \cdot 3$ | $-30$ W (entrega) |

Las dos fuentes entregan $180 + 30 = 210$ W y los cuatro elementos absorben $72 + 54 + 56 + 28 = 210$ W.

*Paso 6: decidir.*
Las tres comprobaciones coinciden: $V_o = 18$ V, con el terminal $+$ arriba a mayor potencial.
Si alguna no hubiera cerrado, correspondía revisar la lectura de las polaridades, origen habitual de los errores en este tipo de circuito, y volver al paso 3.

??? example "Código del problema de práctica 1.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_1_10.py"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_1_10.m"
        --8<-- "src/course/apuntes/cap01/problema_de_practica_1_10.m"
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
- Con valores constantes, las integrales y las derivadas se reducen a productos y cocientes: $Q = I\,\Delta t$, $v = \Delta w/\Delta q$, $w = p\,\Delta t$; la potencia media de un intervalo es $P = w/\Delta t$.
- Las integrales (1.2) y (1.9) dan la carga y la energía intercambiadas en el intervalo; para el valor acumulado hace falta el valor inicial.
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
