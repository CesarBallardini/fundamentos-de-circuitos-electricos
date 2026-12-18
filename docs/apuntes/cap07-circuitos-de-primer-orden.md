# Capítulo 7: Circuitos de primer orden

El capítulo 6 presentó el capacitor y el inductor por separado; éste los estudia dentro de un circuito.
Un circuito con resistores y **un solo** elemento de almacenamiento (o varios que se pueden combinar en uno) obedece a una ecuación diferencial de primer orden, y su respuesta a una maniobra tiene siempre la misma forma: una exponencial que parte de un valor inicial y se acerca a un valor final con una velocidad fijada por la **constante de tiempo**.
Con tres números (el valor inicial, el valor final y la constante de tiempo) se escribe la respuesta completa sin resolver la ecuación diferencial cada vez.
El capítulo trata los dos circuitos posibles, *RC* y *RL*, con dos clases de excitación: la energía guardada de antemano (circuitos sin fuente) y una fuente de cd (corriente continua) que se conecta bruscamente (respuesta escalón).
También presenta el escalón, el impulso y la rampa, que son el lenguaje matemático de las conmutaciones, y cierra con circuitos con amplificadores operacionales, la simulación transitoria con *PSpice* y cuatro aplicaciones.

En una red de potencia, cada maniobra es un problema de este capítulo o del siguiente.
Cuando un interruptor abre o cierra, la red pasa de un régimen permanente a otro, y entre ambos hay un **transitorio** cuya duración la fijan las constantes de tiempo de la red.
La corriente de un cortocircuito, por ejemplo, tiene una componente que decae como la respuesta natural de un circuito *RL*, con una constante de tiempo de decenas de milisegundos que condiciona la elección de los interruptores; un banco de capacitores desconectado se descarga como un circuito *RC* a través de sus resistores internos; las bobinas de disparo y los relés auxiliares de la protección tardan en actuar lo que tarda en crecer la corriente de un circuito *RL*.
La optimización de topología trabaja con regímenes permanentes, pero cada cambio de topología que propone pasa por uno de estos transitorios, y conviene conocer su magnitud.

## Objetivos

Al terminar el capítulo se puede:

- plantear la ecuación diferencial de un circuito *RC* o *RL* con las leyes de Kirchhoff y resolverla por separación de variables;
- calcular la constante de tiempo $\tau = R_{\text{Th}}C$ o $\tau = L/R_{\text{Th}}$, incluso cuando el circuito tiene fuentes dependientes;
- obtener las condiciones iniciales a partir del circuito anterior a la maniobra, usando la continuidad de la tensión del capacitor y de la corriente del inductor;
- escribir señales conmutadas con escalones, rampas e impulsos, y evaluar integrales con la propiedad de filtrado del impulso;
- aplicar la fórmula $x(t) = x(\infty) + [x(0^+) - x(\infty)]e^{-(t - t_0)/\tau}$ a cualquier tensión o corriente de un circuito de primer orden con fuentes de cd, incluidas las maniobras sucesivas;
- separar la respuesta completa en natural más forzada, o en transitoria más permanente;
- analizar circuitos de primer orden con amplificadores operacionales;
- simular un transitorio con *PSpice* o ngspice y comparar con el cálculo a mano;
- dimensionar circuitos de retardo, descarga y precarga, y explicar el origen de la componente de cd de una corriente de cortocircuito.

## 7.1 Introducción

Aplicadas a un circuito sólo de resistores, las leyes de Kirchhoff dan ecuaciones algebraicas.
Con un capacitor o un inductor aparece una derivada, porque $i = C\,dv/dt$ y $v = L\,di/dt$, y el resultado es una ecuación diferencial; si hay un único elemento de almacenamiento, es de primer orden.
El libro lo resume en un recuadro: «Un circuito de primer orden se caracteriza por una ecuación diferencial de primer orden» (p. 254).

Hay dos maneras de excitar un circuito de primer orden:

- **sin fuente**: el capacitor o el inductor parte con energía almacenada y la entrega a los resistores; el circuito puede tener fuentes dependientes, pero no independientes;
- **con una fuente independiente de cd** que se conecta en un instante dado; en el capítulo, las fuentes son de cd (las senoidales se tratan en el capítulo 9).

Combinadas con los dos tipos de circuito dan los cuatro casos del capítulo:

```mermaid
flowchart LR
    RC[Circuito RC<br/>variable: tensión del capacitor] --> RCn["7.2 Sin fuente:<br/>v = V0 e^(−t/τ), τ = RC"]
    RC --> RCe[7.5 Respuesta escalón]
    RL[Circuito RL<br/>variable: corriente del inductor] --> RLn["7.3 Sin fuente:<br/>i = I0 e^(−t/τ), τ = L/R"]
    RL --> RLe[7.6 Respuesta escalón]
    S[7.4 Escalón, impulso, rampa] --> RCe
    S --> RLe
    RCe --> F["x = x(∞) + [x(0) − x(∞)] e^(−t/τ)"]
    RLe --> F
```

La variable que conviene buscar primero es siempre la que no puede saltar: la tensión del capacitor o la corriente del inductor.
Todas las demás se deducen de ella.

*Libro: sección 7.1, p. 254.*

## 7.2 Circuito RC sin fuente

### La ecuación y su solución

El circuito de la figura 7.1 es un capacitor $C$ cargado a $V_0$ conectado a un resistor $R$; puede ser también el equivalente de una red de varios resistores y capacitores.
La condición inicial y la energía guardada son

$$
v(0) = V_0
\tag{7.1}
$$

$$
w(0) = \tfrac{1}{2}\,C V_0^2
\tag{7.2}
$$

![Figura 7.1: un capacitor C y un resistor R en paralelo entre el nodo superior y tierra; la tensión v es común a los dos, iC baja por el capacitor e iR por el resistor.](img/cap07/fig-7-01.png)

La LCK en el nodo superior dice que la corriente que sale por el capacitor más la que sale por el resistor es cero:

$$
i_C + i_R = 0
\tag{7.3}
$$

y con $i_C = C\,dv/dt$ e $i_R = v/R$,

$$
C\,\frac{dv}{dt} + \frac{v}{R} = 0
\tag{7.4a}
$$

$$
\frac{dv}{dt} + \frac{v}{RC} = 0
\tag{7.4b}
$$

Es una ecuación de primer orden, lineal y homogénea.

Las dos corrientes están definidas hacia abajo, saliendo del nodo superior, de modo que ambas siguen la convención pasiva de signos respecto de $v$ y valen $C\,dv/dt$ y $v/R$ sin cambios de signo.
Como $v$ es positiva y decrece, $i_R$ es positiva e $i_C$ es negativa: la corriente real sube por el capacitor, que entrega energía, y baja por el resistor, que la absorbe.
La ecuación (7.4b) indica además que la pendiente de la tensión es proporcional a la propia tensión, $dv/dt = -v/(RC)$.
Cuanto menor es la tensión que queda, más lenta es la caída, y por eso la respuesta se acerca a cero sin alcanzarlo.

Para resolverla se llevan a un miembro todos los factores con $v$ y al otro los que tienen $t$, lo que exige dividir por $v$ (si $V_0 = 0$ no hay nada que resolver: la solución es $v = 0$).
Se separan las variables,

$$
\frac{dv}{v} = -\frac{dt}{RC}
\tag{7.5}
$$

y al integrar aparece una constante, que conviene escribir como $\ln A$:

$$
\ln v = -\frac{t}{RC} + \ln A
\quad\Rightarrow\quad
\ln\frac{v}{A} = -\frac{t}{RC}
\tag{7.6}
$$

Tomando exponenciales, $v = Ae^{-t/RC}$, y la condición inicial (7.1) da $A = V_0$:

$$
v(t) = V_0\,e^{-t/RC}
\tag{7.7}
$$

Es la **respuesta natural**: el comportamiento del circuito por sí solo, sin excitación externa, a partir de la energía que tenía almacenada.
Su forma depende sólo de los elementos del circuito; la energía inicial fija sólo la escala.

!!! tip "Otra forma de obtener el mismo resultado"
    Probar una solución $v = Ae^{st}$ en (7.4b) da $s + 1/(RC) = 0$: la exponencial es la única función cuya derivada es proporcional a ella misma.
    Este camino (la *ecuación característica*) es el que se generaliza a los circuitos de segundo orden del capítulo 8.

### La constante de tiempo

El producto $RC$ tiene unidades de tiempo ($\Omega \cdot \text{F} = \text{V/A} \cdot \text{A·s/V} = \text{s}$) y fija la rapidez de la caída:

$$
\tau = RC
\tag{7.8}
$$

$$
v(t) = V_0\,e^{-t/\tau}
\tag{7.9}
$$

En $t = \tau$ la tensión vale $V_0e^{-1} = 0.368\,V_0$, y así se define $\tau$: el instante en que la respuesta se ha reducido al 36.8 % de su valor inicial.
La tabla 7.1 del libro da los valores siguientes:

| $t$ | $\tau$ | $2\tau$ | $3\tau$ | $4\tau$ | $5\tau$ |
|:--|:--|:--|:--|:--|:--|
| $v(t)/V_0 = e^{-t/\tau}$ | 0.36788 | 0.13534 | 0.04979 | 0.01832 | 0.00674 |
| fracción del cambio ya ocurrida | 63.2 % | 86.5 % | 95.0 % | 98.2 % | 99.3 % |

Tres lecturas útiles:

- **Cinco constantes de tiempo** bastan, en la práctica, para dar por terminado el transitorio: queda menos del 1 %.
  Es una convención, no una propiedad física; la exponencial nunca llega a cero.
- **Cada intervalo $\tau$ la respuesta se multiplica por 0.368**, desde cualquier instante: $v(t + \tau) = 0.368\,v(t)$.
  El factor no depende del instante de partida.
- **La tangente en el origen** corta el eje de tiempo en $t = \tau$ (figura 7.3), porque la pendiente inicial de $e^{-t/\tau}$ es $-1/\tau$.
  Si la caída siguiera a su ritmo inicial, terminaría en una constante de tiempo; en el laboratorio se mide $\tau$ así, en la pantalla del osciloscopio.

La tercera lectura se obtiene al derivar (7.9):

$$
\frac{dv}{dt} = -\frac{V_0}{\tau}\,e^{-t/\tau},
\qquad
\left.\frac{dv}{dt}\right|_{t = 0} = -\frac{V_0}{\tau}
$$

La recta tangente en el origen es $v = V_0(1 - t/\tau)$, que se anula en $t = \tau$.
Lo mismo ocurre desde cualquier punto de la curva: la tangente trazada en $t_1$ parte de $v(t_1)$ con pendiente $-v(t_1)/\tau$ y corta el eje en $t_1 + \tau$.

Al despejar el tiempo en (7.9) se obtiene cuánto tarda la tensión en bajar hasta un valor $v$ dado:

$$
t = \tau\,\ln\frac{V_0}{v}
$$

La tensión se reduce a la mitad en $\tau\ln 2 = 0.693\,\tau$, a la décima parte en $\tau\ln 10 = 2.303\,\tau$ y a la centésima en $\tau\ln 100 = 4.605\,\tau$, cerca de las cinco constantes de tiempo de la convención.

Un $\tau$ pequeño da una respuesta rápida (figura 7.4): la energía se disipa en poco tiempo.
Para el circuito *RC*, más resistencia significa una descarga **más lenta**, porque la corriente que descarga el capacitor es menor.

### Corriente, potencia y energía

Con (7.9) se obtiene todo lo demás:

$$
i_R(t) = \frac{v(t)}{R} = \frac{V_0}{R}\,e^{-t/\tau}
\tag{7.10}
$$

$$
p(t) = v\,i_R = \frac{V_0^2}{R}\,e^{-2t/\tau}
\tag{7.11}
$$

$$
w_R(t) = \int_0^t p\,d\lambda = \tfrac{1}{2}\,C V_0^2\left(1 - e^{-2t/\tau}\right)
\tag{7.12}
$$

La integral de (7.12) se resuelve con la primitiva de la exponencial, $\int e^{-2\lambda/\tau}\,d\lambda = -(\tau/2)\,e^{-2\lambda/\tau}$:

$$
w_R(t) = \frac{V_0^2}{R}\left[-\frac{\tau}{2}\,e^{-2\lambda/\tau}\right]_0^t = \frac{\tau V_0^2}{2R}\left(1 - e^{-2t/\tau}\right)
$$

y como $\tau/R = C$, el factor que queda delante es $\tfrac{1}{2}CV_0^2$.

Cuando $t \to \infty$, $w_R \to \tfrac{1}{2}CV_0^2$: el resistor termina disipando exactamente la energía que el capacitor tenía al principio.
La potencia decae con constante de tiempo $\tau/2$, el doble de rápido que la tensión, porque es cuadrática.
Por eso la energía se disipa antes de lo que sugiere la curva de la tensión: en $t = \tau$ la tensión conserva el 36.8 % de su valor inicial, pero ya se disipó $1 - e^{-2} = 86.5\,\%$ de la energía, y en $t = 2\tau$, el 98.2 %.
El valor de $R$ no cambia el total disipado, sólo el tiempo en que se disipa.
La potencia inicial es $V_0^2/R$, y la energía total equivale a esa potencia mantenida durante $\tau/2$, lo que permite calcular sin integrar la energía que disipa cada resistor de un circuito sin fuente.

Todas las variables del circuito decaen con el mismo $\tau$; el libro lo dice en una nota al margen: «La constante de tiempo es la misma sin importar cómo se defina la salida» (p. 257).

### Cómo se resuelve en general

Cuando el capacitor es único y lo rodea una red de resistores (con fuentes dependientes o sin ellas), bastan dos datos:

1. la tensión inicial del capacitor, $v(0) = V_0$, que se obtiene del circuito anterior a la maniobra;
2. la constante de tiempo $\tau = R_{\text{Th}}C$, donde $R_{\text{Th}}$ es la resistencia de Thevenin que ve el capacitor desde sus terminales en el circuito posterior a la maniobra.

Con ellos, $v_C(t) = v(0)\,e^{-t/\tau}$, y las demás corrientes y tensiones se obtienen del circuito resistivo con el capacitor reemplazado por una fuente de tensión $v_C(t)$.
El error típico es calcular $\tau$ con una resistencia que no es la que ve el capacitor: hay que quitar el capacitor, mirar hacia el circuito desde sus dos terminales y combinar *todo* lo que queda conectado.

### Ejemplo 7.1 del libro: descarga en una red de resistores

En el ejemplo 7.1 (pp. 257–258), un capacitor de 0.1 F con $v_C(0) = 15\,\text{V}$ está conectado a un resistor de 5 Ω y, en paralelo, a la serie de 8 Ω y 12 Ω; se piden $v_C$, la tensión $v_x$ del resistor de 12 Ω y su corriente $i_x$ para $t > 0$.

![Figura 7.5: a la izquierda un resistor de 5 Ω y en el centro el capacitor de 0.1 F, con vC con el más arriba; a la derecha, un resistor de 8 Ω en la línea superior seguido del de 12 Ω hacia abajo, con ix hacia abajo y vx con el más arriba.](img/cap07/fig-7-05.png)

*Planteo.*
No hay fuentes: es un circuito *RC* sin fuente, y bastan la tensión inicial, que es dato, y la constante de tiempo.
Para hallar $\tau$ se quita el capacitor y se mira el circuito desde sus terminales: el resistor de 5 Ω queda en paralelo con la rama de 8 Ω y 12 Ω en serie.
Las otras dos incógnitas pertenecen a la rama derecha y se obtienen de $v_C$ con un divisor de tensión y la ley de Ohm.

*Ecuaciones.*

$$
R_{\text{eq}} = 5 \parallel (8 + 12) = \frac{5 \cdot 20}{25} = 4\,\Omega,
\qquad
\tau = R_{\text{eq}}C = 4 \cdot 0.1 = 0.4\,\text{s}
$$

$$
v_C(t) = v_C(0)\,e^{-t/\tau},
\qquad
v_x = \frac{12}{8 + 12}\,v_C,
\qquad
i_x = \frac{v_x}{12}
$$

*Solución.*
Con $1/\tau = 2.5\,\text{s}^{-1}$,

$$
v_C = 15\,e^{-2.5t}\,\text{V},
\qquad
v_x = 0.6 \cdot 15\,e^{-2.5t} = 9\,e^{-2.5t}\,\text{V},
\qquad
i_x = \frac{9}{12}\,e^{-2.5t} = 0.75\,e^{-2.5t}\,\text{A}
$$

Las tres variables decaen con la misma constante de tiempo; sólo cambia la amplitud.

*Comprobación.*
La LCK en el nodo superior debe cumplirse en todo instante.
Hacia abajo circulan $v_C/5 = 3\,e^{-2.5t}$ A por el resistor de 5 Ω, $i_x = 0.75\,e^{-2.5t}$ A por la rama derecha y $C\,dv_C/dt = 0.1 \cdot 15 \cdot (-2.5)\,e^{-2.5t} = -3.75\,e^{-2.5t}$ A por el capacitor: la suma es cero.
El balance de energía también se cumple.
El capacitor parte con $\tfrac{1}{2}(0.1)(15^2) = 11.25\,\text{J}$.
Las potencias iniciales de los resistores de 5 Ω, 8 Ω y 12 Ω son $15^2/5 = 45\,\text{W}$, $0.75^2 \cdot 8 = 4.5\,\text{W}$ y $0.75^2 \cdot 12 = 6.75\,\text{W}$; multiplicadas por $\tau/2 = 0.2\,\text{s}$ dan 9 J, 0.9 J y 1.35 J, que suman 11.25 J.

??? example "Código del ejemplo 7.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_1.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_1.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_1.m"
        ```

### Ejemplo 7.2 del libro: carga previa y descarga

En el ejemplo 7.2 (pp. 258–259), una fuente de 20 V alimenta, por un resistor de 3 Ω y un interruptor cerrado, un nodo con 9 Ω a tierra, unido por un resistor de 1 Ω a un capacitor de 20 mF; el interruptor se abre en $t = 0$ y se piden $v(t)$ para $t \ge 0$ y la energía inicial del capacitor.

![Figura 7.8: fuente de 20 V con el más arriba, resistor de 3 Ω e interruptor que se abre en t = 0 hacia un nodo con 9 Ω a tierra; desde ese nodo, un resistor de 1 Ω lleva al capacitor de 20 mF, con la tensión v con el más arriba.](img/cap07/fig-7-08.png)

*Planteo.*
Hay dos circuitos distintos, uno a cada lado de la maniobra.
Del anterior, en régimen de cd, se obtiene la tensión inicial; del posterior, ya sin fuente, la constante de tiempo.
La continuidad de la tensión del capacitor une los dos.

*Ecuaciones.*
Para $t < 0$ el capacitor es un circuito abierto, por el resistor de 1 Ω no circula corriente y la tensión del capacitor es la del resistor de 9 Ω, que forma un divisor con el de 3 Ω:

$$
v(0^-) = \frac{9}{9 + 3} \cdot 20 = 15\,\text{V} = v(0^+)
$$

Para $t > 0$ la fuente y el resistor de 3 Ω quedan desconectados, y el capacitor ve los resistores de 1 Ω y 9 Ω en serie:

$$
R_{\text{eq}} = 1 + 9 = 10\,\Omega,
\qquad
\tau = 10 \cdot 0.02 = 0.2\,\text{s}
$$

*Solución.*

$$
v(t) = 15\,e^{-t/0.2} = 15\,e^{-5t}\,\text{V},
\qquad
w_C(0) = \tfrac{1}{2}(0.02)(15^2) = 2.25\,\text{J}
$$

La fuente de 20 V sólo sirvió para cargar el capacitor: después de la maniobra el circuito es sin fuente.

*Comprobación.*
Para $t > 0$ la corriente de descarga es $i = v/10 = 1.5\,e^{-5t}$ A, igual a $-C\,dv/dt = -0.02 \cdot 15 \cdot (-5)\,e^{-5t}$ A.
Los resistores de 1 Ω y 9 Ω disipan $1.5^2 \cdot 1 \cdot 0.1 = 0.225\,\text{J}$ y $1.5^2 \cdot 9 \cdot 0.1 = 2.025\,\text{J}$ (la potencia inicial por $\tau/2 = 0.1\,\text{s}$), que suman los 2.25 J iniciales.
La tensión del resistor de 9 Ω no es una variable de estado y salta en la maniobra: vale 15 V antes y $9 \cdot 1.5 = 13.5\,\text{V}$ en $t = 0^+$, porque el resistor de 1 Ω, que antes no llevaba corriente, toma ahora 1.5 V.

??? example "Código del ejemplo 7.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_2.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_2.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_2.m"
        ```

### Ejemplo: el resistor de descarga de una unidad de capacitor

Ejemplo original.
La unidad de capacitor de 5 µF del capítulo 6 está conectada entre fase y neutro de una red de 13.2 kV, 50 Hz, y su interruptor la desconecta cuando la corriente pasa por cero, que es cuando la tensión está en su pico: queda cargada a $V_0 = \sqrt{2} \cdot 13.2/\sqrt{3} = 10.778\,\text{kV}$.
Cada unidad tiene un resistor de descarga interno en paralelo.
Como requisitos de referencia (vienen de las normas de capacitores de potencia, no del libro) se toman dos: que la tensión residual baje a 75 V o menos en 10 minutos, el valor de la IEC 60871-1, y que baje a 50 V o menos en 5 minutos, el de la IEEE Std 18 para unidades de más de 600 V.
Para un proyecto real hay que confirmarlos en la edición vigente de cada norma.

a) Calcular el máximo valor del resistor que cumple cada requisito.
b) Con $R = 20\,\text{M}\Omega$, calcular la constante de tiempo, el tiempo hasta 75 V, la tensión que queda al minuto y la potencia que el resistor disipa en servicio normal.

![Esquema del ejemplo: la red de 13.2 kV y 50 Hz, entre fase y neutro, alimenta a través de un interruptor que se abre en t = 0 la unidad de capacitor de C = 5 µF, con la tensión v con el más arriba y v(0) = 10.778 kV, en paralelo con su resistor de descarga R.](img/cap07/esquema-resistor-descarga.png)

*a) Resistor máximo.*
De (7.9), la tensión llega a $V_r$ en $t = \tau\ln(V_0/V_r)$, de modo que el requisito $t \le t_{\max}$ es $\tau \le t_{\max}/\ln(V_0/V_r)$:

$$
\text{IEC:}\quad \tau \le \frac{600\,\text{s}}{\ln(10\,778/75)} = \frac{600}{4.968} = 120.8\,\text{s}
\;\Rightarrow\;
R \le \frac{120.8}{5 \times 10^{-6}} = 24.2\,\text{M}\Omega
$$

$$
\text{IEEE:}\quad \tau \le \frac{300\,\text{s}}{\ln(10\,778/50)} = \frac{300}{5.373} = 55.8\,\text{s}
\;\Rightarrow\;
R \le 11.2\,\text{M}\Omega
$$

El segundo requisito es más exigente, sobre todo por el tiempo, que es la mitad.

*b) Con 20 MΩ.*
$\tau = 20 \times 10^6 \cdot 5 \times 10^{-6} = 100\,\text{s}$, y la tensión llega a 75 V en $100 \cdot 4.968 = 497\,\text{s}$, 8.3 minutos: cumple el requisito de 75 V en 10 minutos, no el de 50 V en 5 minutos.
Al minuto queda $10\,778\,e^{-0.6} = 5.91\,\text{kV}$, el 55 % de la tensión inicial.
La corriente inicial de descarga es apenas $10\,778/(20 \times 10^6) = 0.54\,\text{mA}$; los 290.4 J de la unidad (calculados en el capítulo 6) tardan minutos en convertirse en calor.

En servicio normal el resistor está conectado a la tensión de fase y disipa $7621^2/(20 \times 10^6) = 2.9\,\text{W}$, despreciable frente a los 91 kvar de la unidad.
Ése es el compromiso del diseño: un resistor menor descarga más rápido pero disipa más de manera permanente.

*Verificación.*
La integral de $v^2/R$ desde 0 hasta infinito da 290.4 J, la energía inicial, como predice (7.12).
Un análisis `.tran` en ngspice del circuito *RC* con la condición inicial de 10.778 kV da 5.915 kV a los 60 s y cruza los 75 V a los 496.8 s.

*Interpretación.*
Mientras la unidad conserva una tensión apreciable no se la puede volver a conectar: si la red está en el pico opuesto al de la carga residual, la diferencia de tensión puede duplicarse y la corriente de conexión es muy grande (capítulo 8).
Por eso los bancos de capacitores tienen un bloqueo que impide reconectarlos durante algunos minutos después de cada apertura, y por eso una unidad recién desconectada no se toca sin ponerla antes en cortocircuito y a tierra.

*Libro: sección 7.2, ecuaciones (7.1)–(7.12), tabla 7.1, figuras 7.1–7.10, ejemplos 7.1 y 7.2, pp. 254–259.*

## 7.3 Circuito RL sin fuente

### La ecuación y su solución

En el circuito *RL* de la figura 7.11, el dual del anterior, la variable natural es la corriente del inductor, porque es la que no puede saltar.
Si en $t = 0$ el inductor lleva una corriente $I_0$,

$$
i(0) = I_0
\tag{7.13}
$$

$$
w(0) = \tfrac{1}{2}\,L I_0^2
\tag{7.14}
$$

![Figura 7.11: un inductor L y un resistor R forman un único lazo; la corriente i circula por la rama superior del inductor hacia el resistor; vL tiene el menos arriba y el más abajo, vR el más arriba.](img/cap07/fig-7-11.png)

La LTK alrededor del lazo da

$$
v_L + v_R = 0
\tag{7.15}
$$

y con $v_L = L\,di/dt$ y $v_R = iR$, $L\,di/dt + Ri = 0$, o bien

$$
\frac{di}{dt} + \frac{R}{L}\,i = 0
\tag{7.16}
$$

Se separan las variables y se integra cada miembro entre el instante inicial, en el que la corriente vale $I_0$, y un instante $t$ cualquiera:

$$
\int_{I_0}^{i(t)} \frac{di}{i} = -\int_0^t \frac{R}{L}\,d\lambda
\quad\Rightarrow\quad
\ln i(t) - \ln I_0 = -\frac{Rt}{L}
$$

Con límites en las dos integrales no hace falta una constante de integración: la condición inicial ya está en el límite inferior.
Es el mismo cálculo de la sección 7.2, escrito de la otra manera posible.

$$
\ln\frac{i(t)}{I_0} = -\frac{Rt}{L}
\tag{7.17}
$$

$$
i(t) = I_0\,e^{-Rt/L}
\tag{7.18}
$$

La constante de tiempo es

$$
\tau = \frac{L}{R}
\tag{7.19}
$$

$$
i(t) = I_0\,e^{-t/\tau}
\tag{7.20}
$$

y también se mide en segundos ($\text{H}/\Omega = \text{V·s/A} \cdot \text{A/V} = \text{s}$).
A partir de la corriente,

$$
v_R(t) = iR = I_0 R\,e^{-t/\tau}
\tag{7.21}
$$

$$
p = v_R\,i = I_0^2 R\,e^{-2t/\tau}
\tag{7.22}
$$

$$
w_R(t) = \int_0^t p\,d\lambda = \tfrac{1}{2}\,L I_0^2\left(1 - e^{-2t/\tau}\right)
\tag{7.23}
$$

De nuevo, el resistor termina disipando toda la energía inicial del inductor.
La integral se resuelve igual que (7.12): $\int_0^t I_0^2R\,e^{-2\lambda/\tau}\,d\lambda = \tfrac{1}{2}\,\tau I_0^2R\left(1 - e^{-2t/\tau}\right)$, y como $\tau R = L$, el factor es $\tfrac{1}{2}LI_0^2$.

La tensión del inductor, con la referencia de la figura 7.11, es $v_L = L\,di/dt = -RI_0\,e^{-t/\tau}$: es negativa porque la corriente decrece, y por (7.15) es igual a $-v_R$.
En $t = 0^+$ vale $-RI_0$, cualquiera sea la tensión que tenía antes de la maniobra: la tensión de un inductor puede saltar, y cuanto mayor es $R$, mayor es el salto.
Las lecturas de la constante de tiempo de la sección 7.2 valen sin cambios: la tangente a $i(t)$ en el origen corta el eje en $t = \tau$ (figura 7.12 del libro), la corriente se reduce a la mitad en $0.693\,\tau$ y el transitorio se da por terminado en $5\tau$.

### RC frente a RL

| | Circuito *RC* sin fuente | Circuito *RL* sin fuente |
|:--|:--|:--|
| Variable de estado | $v_C$, no salta | $i_L$, no salta |
| Ecuación | $\dfrac{dv}{dt} + \dfrac{v}{RC} = 0$ | $\dfrac{di}{dt} + \dfrac{R}{L}\,i = 0$ |
| Respuesta | $V_0\,e^{-t/\tau}$ | $I_0\,e^{-t/\tau}$ |
| Constante de tiempo | $\tau = R_{\text{Th}}\,C$ | $\tau = L/R_{\text{Th}}$ |
| Más resistencia | respuesta más lenta | respuesta más rápida |
| Energía inicial | $\tfrac{1}{2}CV_0^2$ | $\tfrac{1}{2}LI_0^2$ |

La fila de la resistencia es la que da lugar a más errores.
En el *RC*, el resistor limita la corriente que descarga al capacitor; en el *RL*, el resistor es lo que se opone a que la corriente siga circulando, y cuanto mayor es, más rápido la reduce.
En el extremo, un inductor ideal en cortocircuito ($R = 0$) mantendría su corriente indefinidamente, y uno abierto ($R \to \infty$) la cortaría en un instante, con la sobretensión que se vio en el ejemplo del contactor del capítulo 6.

Igual que en el *RC*, los dos datos clave son la corriente inicial $i(0) = I_0$ y la constante de tiempo, con $R$ igual a la resistencia de Thevenin vista desde los terminales del inductor.

### Ejemplo 7.3 del libro: un circuito RL con fuente dependiente

En el ejemplo 7.3 (pp. 261–262), un inductor de 0.5 H con $i(0) = 10\,\text{A}$ está en paralelo con un resistor de 2 Ω (corriente $i_x$) y con una rama formada por 4 Ω en serie con una fuente de tensión dependiente $3i$; se piden $i(t)$ e $i_x(t)$.

![Figura 7.13: tres ramas en paralelo; a la izquierda el inductor de 0.5 H con corriente i hacia abajo; en el centro el resistor de 2 Ω con corriente ix hacia abajo; a la derecha un resistor de 4 Ω en la línea superior seguido de una fuente de tensión controlada 3i con el más arriba.](img/cap07/fig-7-13.png)

*Planteo.*
Con una fuente dependiente no se pueden combinar resistores en serie y paralelo para hallar $R_{\text{Th}}$; hay que excitar los terminales del inductor y medir.
El libro aplica una fuente de prueba de 1 V y escribe dos ecuaciones de lazo; aquí se resuelve con una ecuación de nodo, que en este circuito es más corta.

*Solución.*
Sea $V$ la tensión del nodo superior respecto del inferior.
La corriente $i$ baja por el inductor, $V/2$ baja por el resistor de 2 Ω y $(V - 3i)/4$ va por el resistor de 4 Ω hacia la fuente dependiente; la LCK da

$$
i + \frac{V}{2} + \frac{V - 3i}{4} = 0
\quad\Rightarrow\quad
\frac{3}{4}\,V = -\frac{i}{4}
\quad\Rightarrow\quad
V = -\frac{i}{3}
$$

Visto desde el inductor, el resto del circuito se comporta como un resistor: la tensión es proporcional a la corriente que el inductor le entrega, $-i$, con constante $R_{\text{Th}} = 1/3\,\Omega$.
Con $V = L\,di/dt$:

$$
0.5\,\frac{di}{dt} = -\frac{i}{3}
\quad\Rightarrow\quad
\tau = \frac{L}{R_{\text{Th}}} = \frac{0.5}{1/3} = 1.5\,\text{s}
$$

$$
i(t) = 10\,e^{-2t/3}\,\text{A},
\qquad
v(t) = V = -\frac{10}{3}\,e^{-2t/3}\,\text{V},
\qquad
i_x(t) = \frac{v}{2} = -1.667\,e^{-2t/3}\,\text{A}
$$

para $t > 0$.
La corriente $i_x$ es negativa: sube por el resistor de 2 Ω, porque la corriente del inductor debe retornar por las otras ramas.

*Verificación con una fuente de corriente de prueba.*
Si se quita el inductor y se inyecta 1 A en el nodo superior, la variable de control vale $i = -1\,\text{A}$: la corriente que baja por los terminales donde estaba el inductor es la de la fuente con el signo cambiado.
La LCK queda

$$
\frac{V}{2} + \frac{V - 3(-1)}{4} = 1
\quad\Rightarrow\quad
V = \frac{1}{3}\,\text{V}
$$

es decir $R_{\text{Th}} = V/1\,\text{A} = 1/3\,\Omega$, lo mismo que con la fuente de tensión de 1 V del libro.

*Verificación por energía.*
La energía inicial del inductor es $\tfrac{1}{2}(0.5)(10^2) = 25\,\text{J}$.
Integrando de 0 a infinito, el resistor de 2 Ω disipa 4.17 J y el de 4 Ω, 208.33 J; la fuente dependiente *entrega* 187.5 J.
El balance, $4.17 + 208.33 - 187.5 = 25\,\text{J}$, se cumple.

*Interpretación.*
Sin la fuente dependiente (reemplazada por un cortocircuito), el inductor vería 2 Ω en paralelo con 4 Ω, $R = 4/3\,\Omega$, y $\tau$ sería 0.375 s.
La fuente dependiente devuelve energía al circuito y prolonga la descarga a 1.5 s, cuatro veces más.
Con una ganancia mayor, $R_{\text{Th}}$ podría hacerse negativa y la «respuesta natural» crecería en lugar de decaer: los circuitos con fuentes dependientes (es decir, con elementos activos) pueden ser inestables, lo que con resistores, capacitores e inductores solos no ocurre.

??? example "Código del ejemplo 7.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_3.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_3.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_3.m"
        ```

### Ejemplo 7.4 del libro: corriente inicial por divisor

En el ejemplo 7.4 (p. 263), una fuente de 40 V con un resistor de 2 Ω alimenta, por un interruptor cerrado, un nodo con 12 Ω a tierra; un resistor de 4 Ω lleva de ese nodo a otro, del que cuelgan en paralelo un resistor de 16 Ω y un inductor de 2 H.
El interruptor se abre en $t = 0$ y se pide la corriente $i(t)$ del inductor para $t > 0$.

![Figura 7.16: fuente de 40 V con el más arriba, resistor de 2 Ω e interruptor que se abre en t = 0 hacia un nodo con 12 Ω a tierra; desde ese nodo, un resistor de 4 Ω lleva a un nodo con 16 Ω a tierra y con el inductor de 2 H, con i(t) hacia abajo.](img/cap07/fig-7-16.png)

*Planteo.*
Del circuito anterior a la maniobra, en régimen de cd, se obtiene la corriente inicial del inductor; del posterior, sin fuente, la resistencia que ve el inductor.

*Ecuaciones.*
Para $t < 0$ el inductor es un cortocircuito, el resistor de 16 Ω queda en paralelo con él y no lleva corriente, y el resistor de 4 Ω queda en paralelo con el de 12 Ω.
La fuente entrega

$$
i_1 = \frac{40}{2 + 4 \parallel 12} = \frac{40}{2 + 3} = 8\,\text{A}
$$

y el divisor de corriente entre 4 Ω y 12 Ω deja en la rama de 4 Ω, que es la del inductor,

$$
i(0^-) = \frac{12}{12 + 4} \cdot 8 = 6\,\text{A} = i(0^+)
$$

Para $t > 0$ la fuente y el resistor de 2 Ω quedan desconectados.
Desde los terminales del inductor se ven el resistor de 16 Ω y, en paralelo, la serie de 4 Ω y 12 Ω:

$$
R_{\text{eq}} = (12 + 4) \parallel 16 = 8\,\Omega,
\qquad
\tau = \frac{L}{R_{\text{eq}}} = \frac{2}{8} = 0.25\,\text{s}
$$

*Solución.*

$$
i(t) = 6\,e^{-t/0.25} = 6\,e^{-4t}\,\text{A},
\qquad t > 0
$$

*Comprobación.*
Antes de la maniobra el nodo de 12 Ω está a $40 - 2 \cdot 8 = 24\,\text{V}$; de él bajan $24/12 = 2\,\text{A}$ por el resistor de 12 Ω y van $24/4 = 6\,\text{A}$ hacia el inductor, que suman los 8 A de la fuente.
Después, la tensión del inductor es $v_L = L\,di/dt = 2 \cdot 6 \cdot (-4)\,e^{-4t} = -48\,e^{-4t}$ V, y esa tensión, aplicada a dos ramas de 16 Ω cada una, hace bajar $-3\,e^{-4t}$ A por cada una.
La LCK en el nodo del inductor se cumple: $6 - 3 - 3 = 0$.
La energía inicial, $\tfrac{1}{2}(2)(6^2) = 36\,\text{J}$, se reparte entre los resistores de 16 Ω, 4 Ω y 12 Ω según $3^2R \cdot \tau/2$: 18 J, 4.5 J y 13.5 J.
Las corrientes de los resistores saltan en la maniobra: la del resistor de 12 Ω pasa de 2 A hacia abajo a 3 A hacia arriba, y la del resistor de 16 Ω, de 0 a 3 A hacia arriba.

??? example "Código del ejemplo 7.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_4.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_4.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_4.m"
        ```

### Ejemplo 7.5 del libro: la fuente queda en cortocircuito

En el ejemplo 7.5 (pp. 264–265), una fuente de 10 V con un resistor de 2 Ω llega a un nodo del que cuelga un interruptor abierto; desde ese nodo, un resistor de 3 Ω (tensión $v_o$) lleva a otro nodo, con un resistor de 6 Ω (corriente $i_o$) y un inductor de 2 H (corriente $i$) a tierra.
El interruptor, abierto durante mucho tiempo, se cierra en $t = 0$ y se piden $i_o$, $v_o$ e $i$ para todo $t$.

![Figura 7.19: fuente de 10 V con el más arriba y resistor de 2 Ω hacia un nodo del que baja un interruptor que se cierra en t = 0; desde ese nodo, un resistor de 3 Ω con vo (más a la izquierda) lleva al resistor de 6 Ω, con io hacia abajo, y al inductor de 2 H, con i hacia abajo.](img/cap07/fig-7-19.png)

*Planteo.*
Primero se busca la corriente del inductor, que es la única variable continua; $v_o$ e $i_o$ se deducen de ella en cada intervalo.

*Ecuaciones.*
Para $t < 0$ el inductor es un cortocircuito, que deja sin tensión al resistor de 6 Ω, de modo que $i_o = 0$, y la fuente ve 2 Ω y 3 Ω en serie:

$$
i(0^-) = \frac{10}{2 + 3} = 2\,\text{A},
\qquad
v_o(0^-) = 3 \cdot 2 = 6\,\text{V}
$$

Para $t > 0$ el interruptor cerrado une a tierra el nodo de la izquierda.
La fuente y su resistor de 2 Ω quedan en un lazo propio, y el inductor ve los resistores de 3 Ω y 6 Ω en paralelo:

$$
R_{\text{Th}} = 3 \parallel 6 = 2\,\Omega,
\qquad
\tau = \frac{L}{R_{\text{Th}}} = \frac{2}{2} = 1\,\text{s}
$$

*Solución.*

$$
i(t) = 2\,e^{-t}\,\text{A},
\qquad
v_L = L\,\frac{di}{dt} = -4\,e^{-t}\,\text{V},
\qquad t > 0
$$

El resistor de 6 Ω está en paralelo con el inductor, y el de 3 Ω también, pero con la polaridad de $v_o$ opuesta a la de $v_L$:

$$
v_o = -v_L = 4\,e^{-t}\,\text{V},
\qquad
i_o = \frac{v_L}{6} = -\tfrac{2}{3}\,e^{-t}\,\text{A},
\qquad t > 0
$$

**La corriente del inductor no cambia al cerrar, pero $v_o$ salta de 6 V a 4 V e $i_o$, de 0 a $-2/3$ A.**
Las variables que no son de estado pueden saltar, y su valor en $0^+$ se calcula con el circuito posterior a la maniobra; no se copia del instante $0^-$.

*Comprobación.*
En el nodo del inductor entra por el resistor de 3 Ω la corriente $(0 - v_L)/3 = \tfrac{4}{3}\,e^{-t}$ A, y salen $i_o + i = \left(-\tfrac{2}{3} + 2\right)e^{-t} = \tfrac{4}{3}\,e^{-t}$ A.
La energía inicial del inductor, $\tfrac{1}{2}(2)(2^2) = 4\,\text{J}$, se disipa en los resistores de 3 Ω y 6 Ω: $(4^2/3)(0.5) = 2.667\,\text{J}$ y $(4^2/6)(0.5) = 1.333\,\text{J}$.
La fuente no interviene en la descarga: para $t > 0$ entrega $10/2 = 5\,\text{A}$, que circulan por el interruptor, y disipa 50 W en el resistor de 2 Ω.

??? example "Código del ejemplo 7.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_5.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_5.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_5.m"
        ```

!!! warning "Abrir un circuito inductivo"
    En el problema de práctica 7.5 se abre la única salida de una fuente de corriente ideal, y el libro advierte que la fuente necesitaría una tensión infinita.
    Lo mismo ocurre al abrir bruscamente cualquier rama con un inductor sin otro camino para su corriente: la ecuación $v = L\,di/dt$ da una tensión que crece sin límite y que en la práctica se resuelve con un arco.
    En los problemas, la corriente del inductor debe tener un camino después de la maniobra; si no lo tiene, el modelo está incompleto.

*Libro: sección 7.3, ecuaciones (7.13)–(7.23), figuras 7.11–7.22, ejemplos 7.3–7.5, pp. 259–265.*

## 7.4 Funciones singulares

Antes de conectar fuentes, el libro introduce las herramientas matemáticas necesarias.
Una maniobra (un interruptor que se cierra, una fuente que aparece) es un cambio brusco, y para describirlo con una sola fórmula se necesitan funciones que son discontinuas o tienen derivada discontinua: las **funciones singulares** (el libro las llama también funciones de conmutación).
Las tres que se usan son el escalón, el impulso y la rampa.

### Escalón unitario

$$
u(t) =
\begin{cases}
0, & t < 0 \\
1, & t > 0
\end{cases}
\tag{7.24}
$$

No está definido en $t = 0$ y no tiene unidades, como un seno.
Reemplazando $t$ por $t - t_0$ se lo desplaza:

$$
u(t - t_0) =
\begin{cases}
0, & t < t_0 \\
1, & t > t_0
\end{cases}
\tag{7.25}
$$

$$
u(t + t_0) =
\begin{cases}
0, & t < -t_0 \\
1, & t > -t_0
\end{cases}
\tag{7.26}
$$

$u(t - t_0)$ es el escalón retardado $t_0$ segundos; $u(t + t_0)$, el adelantado.
Una regla práctica: el salto ocurre donde el argumento se hace cero.
Una tensión que vale 0 hasta $t_0$ y $V_0$ después,

$$
v(t) =
\begin{cases}
0, & t < t_0 \\
V_0, & t > t_0
\end{cases}
\tag{7.27}
$$

se escribe en una línea:

$$
v(t) = V_0\,u(t - t_0)
\tag{7.28}
$$

Una fuente de tensión $V_0u(t)$ equivale a una fuente de $V_0$ con un interruptor que, hasta $t = 0$, deja los terminales **en cortocircuito** y en $t = 0$ los pasa a la fuente (figura 7.25).
Una fuente de corriente $I_0u(t)$ equivale, en cambio, a un **circuito abierto** hasta $t = 0$ (figura 7.26).
La diferencia importa al calcular las condiciones iniciales: antes de $t = 0$, una fuente de tensión escalón se reemplaza por un cortocircuito, no por una rama abierta, y una fuente de corriente escalón, por una rama abierta.

### Impulso unitario

La derivada del escalón es el **impulso unitario** o función delta:

$$
\delta(t) = \frac{d}{dt}\,u(t) =
\begin{cases}
0, & t < 0 \\
\text{indefinida}, & t = 0 \\
0, & t > 0
\end{cases}
\tag{7.29}
$$

Se lo puede representar como un pulso de duración muy corta y amplitud muy grande cuya área vale 1:

$$
\int_{0^-}^{0^+} \delta(t)\,dt = 1
\tag{7.30}
$$

donde $0^-$ y $0^+$ son los instantes inmediatamente anterior y posterior a $t = 0$.
El área se llama **fuerza** del impulso: $10\,\delta(t)$ tiene fuerza 10, y $-4\,\delta(t - 3)$ es un impulso de fuerza $-4$ en $t = 3$.

Su propiedad más útil es el **filtrado** (o muestreo): integrado contra cualquier función continua en $t_0$, el impulso selecciona sólo el valor de la función en ese punto,

$$
\int_a^b f(t)\,\delta(t - t_0)\,dt = f(t_0),
\qquad a < t_0 < b
\tag{7.32}
$$

y en particular

$$
\int_{0^-}^{0^+} f(t)\,\delta(t)\,dt = f(0)
\tag{7.33}
$$

(la ecuación (7.31) del libro es la integral de partida, antes de evaluarla).
Si $t_0$ queda fuera del intervalo de integración, la integral vale cero.

La propiedad se justifica en dos pasos.
Como $\delta(t - t_0)$ es nula fuera de $t_0$, del integrando sólo cuenta el valor de $f$ en ese punto, y $f(t)\,\delta(t - t_0)$ puede reemplazarse por $f(t_0)\,\delta(t - t_0)$.
El factor constante $f(t_0)$ pasa fuera de la integral, y la integral que queda es el área del impulso, que vale 1:

$$
\int_a^b f(t)\,\delta(t - t_0)\,dt = f(t_0)\int_a^b \delta(t - t_0)\,dt = f(t_0)
$$

Con un pulso rectangular de ancho $\Delta$ y altura $1/\Delta$ en lugar del impulso, la integral es el promedio de $f$ sobre ese ancho; al reducir $\Delta$, el promedio tiende a $f(t_0)$, siempre que $f$ sea continua en $t_0$.
Un pulso de 1 ms de ancho, por ejemplo, necesita una altura de 1000 para tener área unitaria.
Del área unitaria se deduce también la unidad del impulso: si $t$ se mide en segundos, $\delta(t)$ se mide en $\text{s}^{-1}$.
Por eso $CV\,\delta(t)$ es una corriente, y su fuerza $CV$, una carga.

### Rampa unitaria

Integrando el escalón se obtiene la **rampa unitaria**:

$$
r(t) = \int_{-\infty}^{t} u(\lambda)\,d\lambda = t\,u(t)
\tag{7.34}
$$

$$
r(t) =
\begin{cases}
0, & t \le 0 \\
t, & t \ge 0
\end{cases}
\tag{7.35}
$$

con sus versiones retardada y adelantada,

$$
r(t - t_0) =
\begin{cases}
0, & t \le t_0 \\
t - t_0, & t \ge t_0
\end{cases}
\tag{7.36}
$$

$$
r(t + t_0) =
\begin{cases}
0, & t \le -t_0 \\
t + t_0, & t \ge -t_0
\end{cases}
\tag{7.37}
$$

Las tres funciones forman una cadena, por derivación,

$$
\delta(t) = \frac{du(t)}{dt},
\qquad
u(t) = \frac{dr(t)}{dt}
\tag{7.38}
$$

o por integración,

$$
u(t) = \int_{-\infty}^{t} \delta(\lambda)\,d\lambda,
\qquad
r(t) = \int_{-\infty}^{t} u(\lambda)\,d\lambda
\tag{7.39}
$$

Cada derivación baja un lugar en la cadena y cada integración lo sube.
Las unidades acompañan: la rampa se mide en segundos, el escalón no tiene unidades y el impulso se mide en $\text{s}^{-1}$.
Una rampa con otra pendiente se escribe con un factor delante: $5\,r(t)$ crece 5 unidades por segundo.
Hay otras funciones singulares; el capítulo usa sólo estas tres.

### Cómo escribir una forma de onda por tramos

Se recorre la gráfica de izquierda a derecha y:

- en cada **salto** de altura $\Delta$ en $t_k$ se suma $\Delta\,u(t - t_k)$;
- en cada **cambio de pendiente** $\Delta m$ en $t_k$ se suma $\Delta m\,r(t - t_k)$.

Al derivar, cada salto se convierte en un impulso de fuerza igual al salto, y cada cambio de pendiente, en un escalón.
Otra posibilidad es multiplicar cada tramo por una **función compuerta** $u(t - t_1) - u(t - t_2)$, que vale 1 entre $t_1$ y $t_2$ y cero fuera, y luego simplificar con la identidad $t\,u(t - t_0) = r(t - t_0) + t_0\,u(t - t_0)$.

La identidad se obtiene al sumar y restar $t_0$: $t\,u(t - t_0) = (t - t_0)\,u(t - t_0) + t_0\,u(t - t_0)$, y el primer término es la rampa retardada.
Para un tramo que sólo existe antes de un instante se usa el escalón invertido, $u(-t) = 1 - u(t)$, que vale 1 para $t < 0$ y 0 después; en general, $u(t_0 - t) = 1 - u(t - t_0)$.
Toda expresión obtenida se comprueba evaluándola en un instante de cada tramo, donde debe dar el valor de la gráfica.

### Ejemplo 7.6 del libro: un pulso y su derivada

En el ejemplo 7.6 (p. 269) se pide escribir con escalones el pulso de tensión de la figura 7.31, que vale 10 V entre $t = 2\,\text{s}$ y $t = 5\,\text{s}$ y cero fuera de ese intervalo, y obtener su derivada.

![Figura 7.31: forma de onda v(t) que vale cero, sube a 10 en t = 2, se mantiene en 10 hasta t = 5 y vuelve a cero; el eje de tiempo marca de 0 a 5.](img/cap07/fig-7-31.png)

*Planteo.*
La gráfica se recorre de izquierda a derecha y se anota cada salto: sube 10 V en $t = 2\,\text{s}$ y baja 10 V en $t = 5\,\text{s}$; entre los saltos es constante.

*Ecuaciones.*
Cada salto es un escalón retardado con la altura del salto:

$$
v(t) = 10\,u(t - 2) - 10\,u(t - 5) = 10\,[u(t - 2) - u(t - 5)]\,\text{V}
$$

El corchete es una función compuerta: vale 1 entre 2 s y 5 s y 0 fuera.

*Solución.*
Al derivar, por (7.38), cada escalón da un impulso con la fuerza del salto:

$$
\frac{dv}{dt} = 10\,[\delta(t - 2) - \delta(t - 5)]\,\text{V/s}
$$

Resulta un impulso positivo en la subida y uno negativo en la bajada; entre ambos, donde la señal es constante, la derivada es cero.

*Comprobación.*
La expresión, evaluada en un instante de cada tramo, da $v(1) = 0$, $v(3) = 10 - 0 = 10\,\text{V}$ y $v(6) = 10 - 10 = 0$.
Integrar la derivada desde $-\infty$ recupera la señal: hasta un instante entre 2 s y 5 s se acumula el área 10 del primer impulso, y después de 5 s, $10 - 10 = 0$.

??? example "Código del ejemplo 7.6"

    === "Python"

        ```python title="ejemplo_7_6.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_6.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_6.m"
        ```

### Ejemplo 7.7 del libro: diente de sierra

En el ejemplo 7.7 (pp. 270–272) se pide escribir con funciones singulares el diente de sierra de la figura 7.35, que crece en línea recta de 0 a 10 entre $t = 0$ y $t = 2\,\text{s}$ y cae a cero en ese instante.

![Figura 7.35: diente de sierra v(t) que crece en línea recta desde cero en t = 0 hasta 10 en t = 2 y cae verticalmente a cero en t = 2.](img/cap07/fig-7-35.png)

*Planteo.*
Recorrida de izquierda a derecha, la gráfica tiene un cambio de pendiente en $t = 0$, de 0 a $10/2 = 5$ por segundo, y en $t = 2\,\text{s}$ otro cambio de pendiente, de 5 a 0, junto con un salto de $-10$.

*Ecuaciones.*
Cada cambio de pendiente aporta una rampa, y el salto, un escalón:

$$
v_1 = 5\,r(t),
\qquad
v_2 = -5\,r(t - 2),
\qquad
v_3 = -10\,u(t - 2)
$$

La primera rampa sola crecería sin límite; la segunda anula la pendiente desde los 2 s y deja la suma en 10; el escalón la lleva a cero.

*Solución.*

$$
v(t) = 5\,r(t) - 5\,r(t - 2) - 10\,u(t - 2)
$$

Con la compuerta se llega al mismo resultado: la señal es la recta $5t$ multiplicada por $u(t) - u(t - 2)$, y la identidad $t\,u(t - 2) = r(t - 2) + 2\,u(t - 2)$ da

$$
5t\,[u(t) - u(t - 2)] = 5\,r(t) - 5\,r(t - 2) - 10\,u(t - 2)
$$

*Comprobación.*
En $t = 1\,\text{s}$ sólo actúa la primera rampa y $v = 5$.
En $t = 3\,\text{s}$, $v = 5 \cdot 3 - 5 \cdot 1 - 10 = 0$, y lo mismo en cualquier instante posterior, porque las dos rampas crecen a la par.
La derivada, $5\,u(t) - 5\,u(t - 2) - 10\,\delta(t - 2)$, es una compuerta de altura 5 y área 10 seguida de un impulso de fuerza $-10$: el área total es cero, como corresponde a una señal que parte de cero y vuelve a cero.

??? example "Código del ejemplo 7.7"

    === "Python"

        ```python title="ejemplo_7_7.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_7.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_7.m"
        ```

### Ejemplo 7.8 del libro: una señal en tres tramos

En el ejemplo 7.8 (p. 272), la señal $g(t)$ vale 3 para $t < 0$, $-2$ para $0 < t < 1$ y $2t - 4$ para $t > 1$, y se pide escribirla con escalones y rampas.

*Planteo.*
El libro no da figura; conviene dibujar la señal y buscar los saltos y los cambios de pendiente en los dos instantes de empalme, $t = 0$ y $t = 1$.

*Ecuaciones.*
En $t = 0$ la señal pasa de 3 a $-2$: un salto de $-5$.
En $t = 1$ el tercer tramo empieza en $2 \cdot 1 - 4 = -2$, el valor del segundo: no hay salto, y la pendiente pasa de 0 a 2.
El valor 3, anterior a todo cambio, es una constante.

*Solución.*

$$
g(t) = 3 - 5\,u(t) + 2\,r(t - 1)
$$

El libro llega a la misma expresión con una compuerta por tramo, $3\,u(-t) - 2\,[u(t) - u(t - 1)] + (2t - 4)\,u(t - 1)$, y la sustitución $u(-t) = 1 - u(t)$.

*Comprobación.*
$g(-1) = 3$; $g(0.5) = 3 - 5 = -2$; $g(3) = 3 - 5 + 2 \cdot 2 = 2$, igual a $2 \cdot 3 - 4$.
La derivada, $-5\,\delta(t) + 2\,u(t - 1)$, tiene un impulso donde la señal salta y vale 2 donde la señal es la recta de pendiente 2.

??? example "Código del ejemplo 7.8"

    === "Python"

        ```python title="ejemplo_7_8.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_8.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_8.m"
        ```

### Ejemplo 7.9 del libro: la propiedad de filtrado

En el ejemplo 7.9 (p. 273) se piden dos integrales con impulsos: la de $(t^2 + 4t - 2)\,\delta(t - 2)$ entre 0 y 10, y la de $\delta(t - 1)\,e^{-t}\cos t + \delta(t + 1)\,e^{-t}\,\text{sen}\,t$ sobre todo el eje de tiempo.

*Planteo.*
Por (7.32), cada impulso selecciona el valor del resto del integrando en el instante en que ocurre, siempre que ese instante esté dentro de los límites.

*Ecuaciones.*
En la primera integral el impulso está en $t_0 = 2$, dentro del intervalo de 0 a 10.
En la segunda hay dos impulsos, en $t_0 = 1$ y en $t_0 = -1$, y la integral de la suma es la suma de las integrales; los ángulos están en radianes.

*Solución.*

$$
\int_0^{10}(t^2 + 4t - 2)\,\delta(t - 2)\,dt = 2^2 + 4 \cdot 2 - 2 = 4 + 8 - 2 = 10
$$

$$
\begin{aligned}
\int_{-\infty}^{\infty}\bigl[\delta(t - 1)\,e^{-t}\cos t + \delta(t + 1)\,e^{-t}\,\text{sen}\,t\bigr]\,dt &= e^{-1}\cos 1 + e^{1}\,\text{sen}(-1) \\
&= 0.1988 - 2.2874 = -2.0886
\end{aligned}
$$

(el libro trunca la última cifra y escribe 2.2873 y $-2.0885$).

*Comprobación.*
Si cada impulso se reemplaza por un pulso gaussiano de área unitaria y se integra numéricamente, con un ancho de 0.1 se obtienen 10.0100 y $-2.1001$, y con un ancho de 0.01, 10.0001 y $-2.0887$: los resultados tienden a los del filtrado a medida que el pulso se estrecha.
Si el límite superior de la primera integral fuera 1 en lugar de 10, el impulso quedaría fuera del intervalo y el resultado sería cero.

??? example "Código del ejemplo 7.9"

    === "Python"

        ```python title="ejemplo_7_9.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_9.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_9.m"
        ```

### Qué significa un impulso en un circuito

Los impulsos no son sólo una herramienta para escribir derivadas: aparecen cuando se fuerza a una variable de estado a saltar.
Si una fuente ideal de tensión $V$ se conecta directamente a un capacitor descargado, la tensión del capacitor tendría que pasar de 0 a $V$ en un instante, y la corriente sería

$$
i = C\,\frac{dv}{dt} = C\,\frac{d}{dt}\bigl[V\,u(t)\bigr] = CV\,\delta(t)
$$

un impulso que transporta toda la carga $CV$ en tiempo cero.
Del mismo modo, interrumpir bruscamente una corriente $I_0$ en un inductor produce una tensión $-LI_0\,\delta(t)$.
En los circuitos reales siempre hay alguna resistencia o inductancia que convierte el impulso en un pulso finito, pero de amplitud muy grande y duración muy corta: es la **corriente de conexión** de un banco de capacitores, que sólo limita la inductancia de la red (capítulo 8), y la sobretensión al abrir una bobina, del capítulo 6.
Las reglas de continuidad equivalen a la afirmación de que en un circuito físico no hay impulsos de corriente en los capacitores ni de tensión en los inductores.

*Libro: sección 7.4, ecuaciones (7.24)–(7.39), figuras 7.23–7.39, ejemplos 7.6–7.9, pp. 265–273.*

## 7.5 Respuesta escalón de un circuito RC

### La ecuación con fuente

La **respuesta escalón** es la que da el circuito cuando una fuente de cd se conecta bruscamente.
En la figura 7.40a), un interruptor conecta en $t = 0$ la fuente $V_s$ a un capacitor que estaba cargado a $V_0$; la figura 7.40b) es el mismo circuito representado con una fuente $V_su(t)$.

![Figura 7.40: a) fuente Vs, resistor R e interruptor que se cierra en t = 0 sobre un capacitor C con tensión v; b) el mismo circuito con la fuente escrita como Vs u(t) y sin interruptor.](img/cap07/fig-7-40.png)

La tensión del capacitor no salta:

$$
v(0^-) = v(0^+) = V_0
\tag{7.40}
$$

La LCK en el nodo superior, con la corriente del resistor $(v - V_su(t))/R$, da

$$
\frac{dv}{dt} + \frac{v}{RC} = \frac{V_s}{RC}\,u(t)
\tag{7.41}
$$

y para $t > 0$,

$$
\frac{dv}{dt} + \frac{v}{RC} = \frac{V_s}{RC}
\tag{7.42}
$$

Antes de dividir por $C$, la LCK es $C\,dv/dt + (v - V_su(t))/R = 0$: la corriente que baja por el capacitor más la que va del nodo hacia la fuente por el resistor.
El recurso para separar variables es restar $V_s$: se pasa $v/(RC)$ al segundo miembro, $dv/dt = -(v - V_s)/(RC)$, y como $V_s$ es constante, $dv = d(v - V_s)$:

$$
\frac{dv}{v - V_s} = -\frac{dt}{RC}
\tag{7.43}
$$

Se integra entre el instante inicial, en el que $v = V_0$, y un instante $t$ cualquiera:

$$
\int_{V_0}^{v(t)} \frac{dv}{v - V_s} = -\int_0^t \frac{d\lambda}{RC}
\quad\Rightarrow\quad
\ln\bigl(v(t) - V_s\bigr) - \ln\bigl(V_0 - V_s\bigr) = -\frac{t}{RC}
$$

$$
\ln\frac{v - V_s}{V_0 - V_s} = -\frac{t}{RC}
\tag{7.44}
$$

$$
v(t) = V_s + (V_0 - V_s)\,e^{-t/\tau},
\qquad t > 0,
\quad \tau = RC
\tag{7.45}
$$

y, para todo $t$,

$$
v(t) =
\begin{cases}
V_0, & t < 0 \\
V_s + (V_0 - V_s)\,e^{-t/\tau}, & t > 0
\end{cases}
\tag{7.46}
$$

Ésta es la **respuesta completa** (o total).
La variable $v - V_s$, la distancia al valor final, obedece a la ecuación sin fuente de la sección 7.2: parte de $V_0 - V_s$ y decae con $\tau = RC$.
La respuesta escalón es, entonces, la respuesta natural desplazada al valor final.
Si $V_0 = V_s$ no hay transitorio, y si $V_0 > V_s$ el capacitor se descarga hacia $V_s$ con la misma constante de tiempo.

Si el capacitor está inicialmente descargado, $V_0 = 0$:

$$
v(t) =
\begin{cases}
0, & t < 0 \\
V_s\left(1 - e^{-t/\tau}\right), & t > 0
\end{cases}
\tag{7.47}
$$

$$
v(t) = V_s\left(1 - e^{-t/\tau}\right)u(t)
\tag{7.48}
$$

$$
i(t) = C\,\frac{dv}{dt} = \frac{V_s}{R}\,e^{-t/\tau}\,u(t)
\tag{7.49}
$$

La derivada de (7.48) para $t > 0$ es $(V_s/\tau)\,e^{-t/\tau}$, y al multiplicarla por $C$ queda $V_s/R$, porque $C/\tau = 1/R$.
La tensión alcanza el 63.2 % de $V_s$ en $\tau$, el 95 % en $3\tau$ y el 99.3 % en $5\tau$: es la segunda fila de la tabla de la sección 7.2.

La tensión del capacitor parte de cero y sube con continuidad; la corriente, en cambio, salta de cero a $V_s/R$ en $t = 0$: en ese instante el capacitor descargado se comporta como un cortocircuito, y toda la tensión de la fuente cae en el resistor.
Es la regla complementaria de la del capítulo 6: en $t = 0^+$, un capacitor descargado es un cortocircuito; en régimen de cd, un circuito abierto.

### Dos maneras de partir la respuesta

La respuesta (7.45) tiene dos sumandos, y se los puede agrupar de dos formas.

**Por su origen**, natural más forzada:

$$
v = v_n + v_f,
\qquad
v_n = V_0\,e^{-t/\tau},
\qquad
v_f = V_s\left(1 - e^{-t/\tau}\right)
\tag{7.50}
$$

$v_n$ es la descarga de la energía inicial, como si la fuente no existiera (sección 7.2); $v_f$ es lo que produce la fuente sobre el capacitor descargado.
Esta separación es un caso de superposición: una respuesta a la condición inicial con la fuente apagada, otra a la fuente con la condición inicial nula.

**Por su permanencia**, transitoria más permanente:

$$
v = v_t + v_{ss}
\tag{7.51}
$$

$$
v_t = (V_0 - V_s)\,e^{-t/\tau}
\tag{7.52a}
$$

$$
v_{ss} = V_s
\tag{7.52b}
$$

$v_t$ es la parte que tiende a cero; $v_{ss}$ (del inglés *steady state*), el **estado estable** o régimen permanente, lo que queda cuando el transitorio terminó.
Con fuentes de cd y circuitos con pérdidas, la respuesta natural es transitoria, pero la forzada tiene las dos partes: un régimen permanente y una parte transitoria $-V_se^{-t/\tau}$.

### La fórmula de los tres datos

Cualquiera sea la forma de partirla, la respuesta se escribe

$$
v(t) = v(\infty) + \bigl[v(0) - v(\infty)\bigr]\,e^{-t/\tau}
\tag{7.53}
$$

y para hallarla basta con tres datos:

1. el valor inicial $v(0)$, del circuito antes de la maniobra;
2. el valor final $v(\infty)$, del circuito después de la maniobra, con el capacitor abierto;
3. la constante de tiempo $\tau = R_{\text{Th}}C$, del circuito después de la maniobra, con las fuentes independientes apagadas.

Si la maniobra ocurre en $t_0$ en lugar de 0, la exponencial se retrasa:

$$
v(t) = v(\infty) + \bigl[v(t_0) - v(\infty)\bigr]\,e^{-(t - t_0)/\tau}
\tag{7.54}
$$

```mermaid
flowchart TD
    A[Circuito para t < 0<br/>C abierto, L en corto] --> B["v_C(0-) o i_L(0-)"]
    B --> C["Continuidad:<br/>v_C(0+) = v_C(0-), i_L(0+) = i_L(0-)"]
    D[Circuito para t > 0<br/>en régimen de cd] --> E["x(∞)"]
    F[Circuito para t > 0<br/>fuentes independientes apagadas] --> G["R_Th visto desde C o L<br/>τ = R_Th C o L / R_Th"]
    C --> H["x(t) = x(∞) + [x(0+) − x(∞)] e^(−t/τ)"]
    E --> H
    G --> H
    H --> I[Las demás variables:<br/>LCK, LTK, divisores]
```

La fórmula se extiende a cualquier tensión o corriente $x$ del circuito por linealidad.
Para $t > 0$, si el capacitor se reemplaza por una fuente de tensión de valor $v_C(t)$, queda un circuito resistivo con fuentes constantes, y por superposición toda variable es $x = a\,v_C + b$, con $a$ y $b$ constantes.
Al sustituir (7.53), $x$ resulta una constante más una exponencial con la misma $\tau$, y los dos coeficientes se identifican con los valores extremos: $x(\infty) = a\,v_C(\infty) + b$ y $x(0^+) = a\,v_C(0^+) + b$.
La continuidad, en cambio, no se extiende: $a$ y $b$ dependen del circuito, que cambia en la maniobra, de modo que $x(0^+)$ puede diferir de $x(0^-)$.

!!! warning "Dónde falla la fórmula"
    La fórmula vale para **cualquier** tensión o corriente del circuito, no sólo para $v_C$, porque todas tienen la misma constante de tiempo.
    Sin embargo, para una variable que no es de estado (la corriente de un resistor, por ejemplo) el valor inicial que hay que usar es el de $0^+$, calculado con el capacitor reemplazado por una fuente de tensión $v_C(0^+)$; el de $0^-$ puede ser otro.
    Además, vale sólo con fuentes constantes después de la maniobra: con una fuente senoidal, el valor final no es un número sino una senoide (ver el ejemplo de la corriente de cortocircuito en la sección 7.9).

### Ejemplo 7.10 del libro: interruptor de dos posiciones

En el ejemplo 7.10 (p. 277), un capacitor de 0.5 mF cuelga del contacto móvil de un interruptor de dos posiciones: en A queda en paralelo con el resistor de 5 kΩ de un divisor alimentado por 24 V a través de 3 kΩ, y en B, conectado por 4 kΩ a una fuente de 30 V.
El interruptor estuvo mucho tiempo en A y pasa a B en $t = 0$; se piden $v(t)$ para $t > 0$ y sus valores en 1 s y en 4 s.

![Figura 7.43: fuente de 24 V con el más arriba y resistor de 3 kΩ hacia un nodo con 5 kΩ a tierra, que es la posición A de un interruptor; en t = 0 el interruptor pasa a la posición B, que lleva por 4 kΩ a una fuente de 30 V con el más arriba; el capacitor de 0.5 mF, con v con el más arriba, cuelga del contacto móvil.](img/cap07/fig-7-43.png)

*Planteo.*
Es una respuesta escalón con el capacitor cargado: se buscan los tres datos, el inicial en el circuito de la posición A y los otros dos en el de la posición B.

*Ecuaciones.*
En A, en régimen de cd, el capacitor es un circuito abierto y tiene la tensión del resistor de 5 kΩ:

$$
v(0^-) = \frac{5}{5 + 3} \cdot 24 = 15\,\text{V} = v(0^+)
$$

En B el capacitor queda en serie con 4 kΩ y la fuente de 30 V.
En régimen no circula corriente y el capacitor toma toda la tensión de la fuente; con la fuente apagada, ve sólo el resistor de 4 kΩ:

$$
v(\infty) = 30\,\text{V},
\qquad
\tau = R_{\text{Th}}C = 4 \times 10^3 \cdot 0.5 \times 10^{-3} = 2\,\text{s}
$$

*Solución.*

$$
v(t) = 30 + (15 - 30)\,e^{-t/2} = 30 - 15\,e^{-0.5t}\,\text{V},
\qquad t > 0
$$

$$
v(1) = 30 - 15\,e^{-0.5} = 20.90\,\text{V},
\qquad
v(4) = 30 - 15\,e^{-2} = 27.97\,\text{V}
$$

El divisor de la posición A ya no interviene: conserva su corriente de 3 mA, sin efecto sobre el capacitor.

*Comprobación.*
La corriente de carga es $i = C\,dv/dt = 0.5 \times 10^{-3} \cdot 7.5\,e^{-0.5t}\,\text{A} = 3.75\,e^{-0.5t}$ mA, que en $t = 0^+$ coincide con $(30 - 15)/4\,\text{k}\Omega$.
La LTK en la malla de la posición B se cumple en todo instante: $4\,\text{k}\Omega \cdot i + v = 15\,e^{-0.5t} + 30 - 15\,e^{-0.5t} = 30\,\text{V}$; en $t = 1\,\text{s}$, $9.10 + 20.90 = 30\,\text{V}$.
El balance de energía también se cumple.
La fuente de 30 V entrega la carga $C\,\Delta v = 0.5 \times 10^{-3} \cdot 15 = 7.5\,\text{mC}$, es decir $30 \cdot 7.5 \times 10^{-3} = 225\,\text{mJ}$.
El capacitor gana $\tfrac{1}{2}(0.5 \times 10^{-3})(30^2 - 15^2) = 168.75\,\text{mJ}$ y el resistor disipa $4000 \cdot (3.75 \times 10^{-3})^2 \cdot \tau/2 = 56.25\,\text{mJ}$, que suman 225 mJ.

??? example "Código del ejemplo 7.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_10.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_10.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_10.m"
        ```

### Ejemplo 7.11 del libro: dos fuentes y una corriente que salta

En el ejemplo 7.11 (pp. 278–279), una fuente $30u(t)$ V con un resistor de 10 Ω (corriente $i$) alimenta un capacitor de 1/4 F con un resistor de 20 Ω en paralelo; hasta $t = 0$, un interruptor conecta además una fuente de 10 V directamente sobre el capacitor, y en $t = 0$ se abre.
Se piden $v$ e $i$ para todo $t$.

![Figura 7.45: fuente 30u(t) V a la izquierda, resistor de 10 Ω con corriente i hacia la derecha, y luego en paralelo un resistor de 20 Ω, el capacitor de 1/4 F con tensión v y, a través de un interruptor que se abre en t = 0, una fuente de 10 V.](img/cap07/fig-7-45.png)

*Antes de la maniobra.*
Para $t < 0$, $30u(t) = 0$: esa fuente es un cortocircuito (sección 7.4), y la fuente de 10 V fija directamente la tensión del capacitor.
Así $v(0^-) = 10\,\text{V}$, y la corriente del resistor de 10 Ω, que va desde el cortocircuito hacia el nodo, vale $i(0^-) = (0 - 10)/10 = -1\,\text{A}$.

*Después de la maniobra.*
Para $t > 0$ queda la fuente de 30 V con 10 Ω, y en el nodo, 20 Ω y el capacitor.
Con el capacitor abierto, el divisor da $v(\infty) = 30 \cdot 20/30 = 20\,\text{V}$; con la fuente apagada, el capacitor ve $10 \parallel 20 = 20/3\,\Omega$, y

$$
\tau = \frac{20}{3} \cdot \frac{1}{4} = \frac{5}{3}\,\text{s},
\qquad
v(t) = 20 + (10 - 20)\,e^{-0.6t} = 20 - 10\,e^{-0.6t}\,\text{V}
$$

*La corriente, con la misma fórmula.*
El libro la obtiene sumando las corrientes del resistor de 20 Ω y del capacitor; aquí se aplica (7.53) directamente a $i$, con su propio valor en $0^+$.
En $t = 0^+$ el capacitor sigue en 10 V, pero la fuente ya vale 30 V:

$$
i(0^+) = \frac{30 - 10}{10} = 2\,\text{A},
\qquad
i(\infty) = \frac{30}{10 + 20} = 1\,\text{A},
\qquad
i(t) = 1 + (2 - 1)\,e^{-0.6t} = 1 + e^{-0.6t}\,\text{A}
$$

Usar $i(0^-) = -1\,\text{A}$ habría dado un resultado equivocado: la corriente salta de $-1$ A a 2 A en $t = 0$, mientras la tensión del capacitor es continua.
La gráfica muestra las dos variables a ambos lados de la maniobra.

![Gráfica del ejemplo 7.11 entre t = -2.5 s y t = 8 s: arriba, la tensión v vale 10 V hasta t = 0 y sube sin saltos hacia 20 V; abajo, la corriente i vale -1 A hasta t = 0, salta a 2 A y decae hacia 1 A.](img/cap07/grafica-ejemplo-7-11.png)

*Verificación.*
La LTK en la malla de la fuente, $10\,i + v = 30$, se cumple en todo $t > 0$: $10 + 10e^{-0.6t} + 20 - 10e^{-0.6t} = 30$.
Un análisis `.tran` en ngspice con el interruptor modelado como una llave controlada da $v = 14.512$ V e $i = 1.549$ A en $t = 1\,\text{s}$, y 19.502 V y 1.050 A en $t = 5\,\text{s}$, los valores de las fórmulas; inmediatamente después de $t = 0$ la corriente simulada es 1.999 A.

*Verificación por energía.*
Durante el transitorio, la fuente de 30 V entrega, por encima de su régimen permanente de 30 W, $\int_0^\infty 30\,e^{-0.6t}\,dt = 50\,\text{J}$.
De ellos, $\tfrac{1}{2}(0.25)(20^2 - 10^2) = 37.5\,\text{J}$ quedan en el capacitor y 12.5 J se disipan de más en los resistores (41.67 J más en el de 10 Ω y 29.17 J menos en el de 20 Ω, que parte con menos tensión que en régimen).

??? example "Código del ejemplo 7.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_11.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_11.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_11.m"
        ```

### Ejemplo: la precarga del enlace de cd de un convertidor

Ejemplo original.
Un sistema de almacenamiento con baterías se conecta a la red a través de un inversor, cuyo enlace de cd tiene un banco de capacitores de 10 mF.
Para cargarlo desde la batería de 800 V se usa un resistor de precarga de 20 Ω; cuando la tensión del enlace llega al 95 %, un contactor pone el resistor en cortocircuito.

a) Calcular la constante de tiempo, la corriente máxima y el tiempo de precarga.
b) Calcular la energía que disipa el resistor y compararla con la que queda en el capacitor.
c) Describir qué ocurriría sin resistor.

![Esquema del ejemplo: batería de 800 V con el más arriba, corriente i hacia la derecha por el resistor de precarga R = 20 Ω, en paralelo con un contactor que cierra al 95 %, y el capacitor del enlace de cd, C = 10 mF, con la tensión v con el más arriba.](img/cap07/esquema-precarga.png)

*a) Constante de tiempo y tiempo de precarga.*
$\tau = RC = 20 \cdot 0.01 = 0.2\,\text{s}$.
El capacitor está inicialmente descargado, de modo que en $t = 0^+$ es un cortocircuito y la corriente es máxima: $I_{\max} = 800/20 = 40\,\text{A}$.
De (7.48), la tensión llega al 95 % cuando $e^{-t/\tau} = 0.05$:

$$
t_{95} = \tau\ln 20 = 0.2 \cdot 2.996 = 0.599\,\text{s}
$$

Tres constantes de tiempo: el 95 % de la tabla de la sección 7.2.

*b) Energía.*
Hasta ese instante, el capacitor guarda $\tfrac{1}{2}(0.01)(760^2) = 2888\,\text{J}$ y el resistor disipa

$$
W_R = \int_0^{t_{95}} \frac{V_s^2}{R}\,e^{-2t/\tau}\,dt = \tfrac{1}{2}\,C V_s^2\left(1 - e^{-2t_{95}/\tau}\right) = 3200\,(1 - 0.05^2) = 3192\,\text{J}
$$

La batería entregó $V_s\,q = 800 \cdot 0.01 \cdot 760 = 6080\,\text{J} = 2888 + 3192$.
Si se dejara terminar la carga, el resistor disiparía exactamente $\tfrac{1}{2}CV_s^2 = 3200\,\text{J}$, la misma energía que termina en el capacitor, **sea cual sea el valor de $R$**: cargar un capacitor desde una fuente de tensión constante a través de un resistor tiene un rendimiento del 50 %.
El valor de $R$ sólo cambia cuánto dura la carga y cuál es la corriente máxima: con 10 Ω serían 80 A y 0.30 s.
Por eso el resistor de precarga se elige por la energía del pulso (3.2 kJ en medio segundo) y por la corriente inicial, no por su potencia continua, que es nula una vez que el contactor lo cortocircuita.

*c) Sin resistor.*
La corriente quedaría limitada sólo por la resistencia interna de la batería y de los cables, de centésimas de ohm: miles de amperes durante milisegundos, que dañan los contactos, los fusibles y los propios capacitores.
En el límite ideal sería el impulso $CV_s\,\delta(t)$ de la sección 7.4.
Al cerrar el contactor de cortocircuito al 95 % queda todavía un escalón de 40 V, que produce un pulso de corriente mucho menor y tolerable.

*Verificación.*
Un análisis `.tran` en ngspice da el cruce de 760 V en 0.5991 s, la corriente máxima de 40 A y, integrando $i^2R$ y $V_s\,i$ hasta ese instante, 3192 J y 6080 J.

*Libro: sección 7.5, ecuaciones (7.40)–(7.54), figuras 7.40–7.47, ejemplos 7.10 y 7.11, pp. 273–279.*

## 7.6 Respuesta escalón de un circuito RL

### Sin volver a integrar

El circuito de la figura 7.48 es una fuente $V_s$ que se conecta en $t = 0$ a un resistor $R$ en serie con un inductor $L$.
El libro no repite la integración de la sección anterior: propone la respuesta como suma de una parte transitoria y una permanente y ajusta la constante con la condición inicial.

$$
i = i_t + i_{ss}
\tag{7.55}
$$

La parte transitoria tiene la forma de la respuesta natural del *RL* (sección 7.3), con una amplitud $A$ por determinar:

$$
i_t = A\,e^{-t/\tau},
\qquad
\tau = \frac{L}{R}
\tag{7.56}
$$

La permanente es la corriente de régimen de cd, con el inductor en cortocircuito y toda la tensión de la fuente sobre $R$:

$$
i_{ss} = \frac{V_s}{R}
\tag{7.57}
$$

$$
i = A\,e^{-t/\tau} + \frac{V_s}{R}
\tag{7.58}
$$

La corriente del inductor, $I_0$ (que puede venir de otra fuente anterior), no salta:

$$
i(0^+) = i(0^-) = I_0
\tag{7.59}
$$

de modo que $A = I_0 - V_s/R$ y

$$
i(t) = \frac{V_s}{R} + \left(I_0 - \frac{V_s}{R}\right)e^{-t/\tau}
\tag{7.60}
$$

que es la misma fórmula de los tres datos, ahora para la corriente:

$$
i(t) = i(\infty) + \bigl[i(0) - i(\infty)\bigr]\,e^{-t/\tau}
\tag{7.61}
$$

$$
i(t) = i(\infty) + \bigl[i(t_0) - i(\infty)\bigr]\,e^{-(t - t_0)/\tau}
\tag{7.62}
$$

La última, para una maniobra en $t_0$.
Los tres datos son la corriente inicial del inductor (del circuito para $t < 0$), la corriente final (del circuito para $t > 0$, con el inductor en cortocircuito) y $\tau = L/R_{\text{Th}}$ (del circuito para $t > 0$ con las fuentes apagadas).

Si el inductor no tiene corriente inicial,

$$
i(t) = \frac{V_s}{R}\left(1 - e^{-t/\tau}\right)u(t)
\tag{7.63}
$$

(el libro la da en dos formas, (7.63a) por tramos y (7.63b) con el escalón), y la tensión del inductor es

$$
v(t) = L\,\frac{di}{dt} = V_s\,e^{-t/\tau}\,u(t)
\tag{7.64}
$$

Es el dual exacto de (7.48) y (7.49): en $t = 0^+$ el inductor sin corriente se comporta como un **circuito abierto** y recibe toda la tensión de la fuente; en régimen de cd es un cortocircuito.

### La misma respuesta con la LTK

El resultado (7.60) se obtiene también por integración, como en la sección 7.5, lo que confirma el método abreviado (es la deducción que pide el problema 7.51).
Para $t > 0$, la LTK en el lazo de la figura 7.48 es

$$
L\,\frac{di}{dt} + R\,i = V_s
\quad\Rightarrow\quad
\frac{di}{dt} = -\frac{R}{L}\left(i - \frac{V_s}{R}\right)
$$

Se separan las variables y se integra entre $I_0$ e $i(t)$:

$$
\int_{I_0}^{i(t)} \frac{di}{i - V_s/R} = -\int_0^t \frac{R}{L}\,d\lambda
\quad\Rightarrow\quad
\ln\frac{i(t) - V_s/R}{I_0 - V_s/R} = -\frac{t}{\tau}
$$

y al tomar exponenciales resulta (7.60).
La distancia al valor final, $i - V_s/R$, decae como la respuesta natural del circuito *RL*.

La tensión del inductor cuando hay corriente inicial se obtiene al derivar (7.60):

$$
v(t) = L\,\frac{di}{dt} = -\frac{L}{\tau}\left(I_0 - \frac{V_s}{R}\right)e^{-t/\tau} = \left(V_s - RI_0\right)e^{-t/\tau}
$$

En $t = 0^+$ vale $V_s - RI_0$, la tensión de la fuente menos la caída que la corriente inicial produce en $R$, y su signo indica si la corriente crece o decrece.
Con $I_0 = 0$ se reduce a (7.64).

### Ejemplo 7.12 del libro: se abre el puente de un resistor

En el ejemplo 7.12 (p. 282), una fuente de 10 V alimenta en serie un resistor de 2 Ω, uno de 3 Ω y un inductor de 1/3 H; un interruptor, cerrado durante mucho tiempo, pone en cortocircuito el resistor de 3 Ω y se abre en $t = 0$.
Se pide $i(t)$ para $t > 0$.

![Figura 7.51: fuente de 10 V con el más arriba y resistores de 2 Ω y 3 Ω en serie en la línea superior, el de 3 Ω puenteado por un interruptor que se abre en t = 0; el inductor de 1/3 H, con i hacia abajo, cierra el lazo.](img/cap07/fig-7-51.png)

*Planteo.*
La fuente sigue conectada después de la maniobra: es una respuesta escalón con corriente inicial, y se buscan los tres datos de (7.61).

*Ecuaciones.*
Para $t < 0$ el inductor es un cortocircuito y el resistor de 3 Ω está puenteado, de modo que la fuente ve sólo 2 Ω:

$$
i(0^-) = \frac{10}{2} = 5\,\text{A} = i(0^+)
$$

Para $t > 0$ los dos resistores quedan en serie con el inductor:

$$
i(\infty) = \frac{10}{2 + 3} = 2\,\text{A},
\qquad
R_{\text{Th}} = 2 + 3 = 5\,\Omega,
\qquad
\tau = \frac{1/3}{5} = \frac{1}{15}\,\text{s}
$$

*Solución.*

$$
i(t) = 2 + (5 - 2)\,e^{-15t} = 2 + 3\,e^{-15t}\,\text{A},
\qquad t > 0
$$

Agregar resistencia en serie reduce la corriente final y también la constante de tiempo.

*Comprobación.*
La comprobación natural es la LTK: $5i + L\,di/dt = 10 + 15e^{-15t} - 15e^{-15t} = 10$.
Otra es el valor en $0^+$: la corriente sigue en 5 A, los resistores toman $5 \cdot 5 = 25\,\text{V}$ y al inductor le quedan $10 - 25 = -15\,\text{V}$, lo mismo que $L\,di/dt = \tfrac{1}{3} \cdot 3 \cdot (-15) = -15\,\text{V}$ y que la expresión $V_s - RI_0$ con $R = 5\,\Omega$.
La tensión del resistor de 3 Ω salta de 0 a 15 V.
También se cumple el balance de volt-segundos de la sección 6.4: la integral de la tensión del inductor, $\int_0^\infty -15\,e^{-15t}\,dt = -1\,\text{V·s}$, es igual a $L\,[i(\infty) - i(0)] = \tfrac{1}{3}(2 - 5) = -1\,\text{V·s}$.
La integración numérica de la ecuación diferencial da $i(0.1) = 2.669\,\text{A}$, el valor de la fórmula.

??? example "Código del ejemplo 7.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_12.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_12.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_12.m"
        ```

### Ejemplo 7.13 del libro: dos maniobras sucesivas

En el ejemplo 7.13 (pp. 283–284), en $t = 0$ se cierra $S_1$, que conecta una fuente de 40 V con un resistor de 4 Ω al nodo $P$; del nodo $P$ salen un resistor de 6 Ω y un inductor de 5 H en serie, con corriente $i$.
En $t = 4\,\text{s}$ se cierra $S_2$, que conecta al mismo nodo una fuente de 10 V a través de 2 Ω.
Se pide $i(t)$, y su valor en 2 s y en 5 s.

![Figura 7.53: fuente de 40 V con resistor de 4 Ω e interruptor S1 que se cierra en t = 0 hacia el nodo P; desde P, un resistor de 6 Ω y el inductor de 5 H con corriente i hacia abajo; también desde P, el interruptor S2 que se cierra en t = 4 y conecta un resistor de 2 Ω en serie con una fuente de 10 V.](img/cap07/fig-7-53.png)

*Planteo.*
Hay tres intervalos, y en cada maniobra la corriente del inductor es la que se conserva de uno al siguiente.

*Antes de $t = 0$.*
Los dos interruptores están abiertos y no hay fuente conectada: $i(0^-) = 0$, y por continuidad $i(0^+) = 0$.

*Entre 0 y 4 s.*
El inductor ve 4 Ω + 6 Ω = 10 Ω en serie con la fuente de 40 V:

$$
i(\infty) = \frac{40}{10} = 4\,\text{A},
\qquad
\tau_1 = \frac{5}{10} = 0.5\,\text{s},
\qquad
i(t) = 4\left(1 - e^{-2t}\right)\,\text{A}
$$

En $t = 2\,\text{s}$, $i = 4(1 - e^{-4}) = 3.927\,\text{A}$, y en $t = 4\,\text{s}$, $i = 4(1 - e^{-8}) = 3.9987\,\text{A}$: después de ocho constantes de tiempo el primer transitorio terminó.

*Después de 4 s.*
Con $S_2$ cerrado, el valor final se obtiene de la LCK en $P$ con el inductor en cortocircuito:

$$
\frac{40 - v_P}{4} + \frac{10 - v_P}{2} = \frac{v_P}{6}
\quad\Rightarrow\quad
v_P = \frac{180}{11} = 16.36\,\text{V},
\qquad
i(\infty) = \frac{v_P}{6} = \frac{30}{11} = 2.727\,\text{A}
$$

Con las dos fuentes apagadas, el inductor ve 6 Ω en serie con el paralelo de 4 Ω y 2 Ω:

$$
R_{\text{Th}} = 6 + \frac{4 \cdot 2}{4 + 2} = \frac{22}{3}\,\Omega,
\qquad
\tau_2 = \frac{5}{22/3} = \frac{15}{22} = 0.682\,\text{s}
$$

$$
i(t) = 2.727 + (3.9987 - 2.727)\,e^{-(t - 4)/0.682} = 2.727 + 1.271\,e^{-1.467(t - 4)}\,\text{A},
\qquad t \ge 4
$$

(el libro redondea $i(4) = 4\,\text{A}$ y escribe 1.273 en lugar de 1.271).
En $t = 5\,\text{s}$, $i = 2.727 + 1.271\,e^{-1.467} = 3.021\,\text{A}$.

Conectar una segunda fuente **baja** la corriente del inductor, de 4 A a 2.73 A: la fuente de 10 V está por debajo de la tensión que había en $P$ (24 V) y absorbe corriente.
La constante de tiempo también cambia, porque el inductor ve otra resistencia.

*Verificación.*
Integrando numéricamente la ecuación diferencial de cada intervalo se obtiene 3.9267 A en 2 s, 3.9987 A en 4 s y 3.0206 A en 5 s.
Una simulación `.tran` en ngspice con dos llaves controladas da los mismos valores, y 2.731 A en $t = 8\,\text{s}$, ya cerca del valor final.

??? example "Código del ejemplo 7.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_13.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_13.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_13.m"
        ```

### Ejemplo: el tiempo de actuación de una bobina de disparo

Ejemplo original.
Cuando un relé de protección ordena la apertura de un interruptor de potencia, cierra un contacto que conecta la bobina de disparo del interruptor a la batería de 110 V cd de la subestación.
La bobina tiene $R = 22\,\Omega$ y $L = 0.11\,\text{H}$, y libera el mecanismo de apertura cuando su corriente llega a 3 A.

a) Calcular el tiempo desde el cierre del contacto hasta la liberación, con la batería a su tensión nominal.
b) Repetir con la batería al 80 % y al 70 %.
c) Determinar la tensión por debajo de la cual la bobina no dispara nunca.

![Esquema del ejemplo: batería de 110 V con el más arriba y contacto del relé que se cierra en t = 0, con la corriente i hacia la derecha, en serie con la bobina de disparo, R = 22 Ω y L = 0.11 H, que libera el mecanismo con 3 A.](img/cap07/esquema-bobina-disparo.png)

*a) Tensión nominal.*
La bobina no tiene corriente inicial; para $t > 0$ es un *RL* serie con la batería:

$$
\tau = \frac{0.11}{22} = 5\,\text{ms},
\qquad
i(\infty) = \frac{110}{22} = 5\,\text{A},
\qquad
i(t) = 5\left(1 - e^{-t/5\,\text{ms}}\right)\,\text{A}
$$

Despejando el instante $t_d$ en que la corriente alcanza el umbral $I_d$ (la misma fórmula que usa el libro en el ejemplo 7.21):

$$
t_d = \tau\,\ln\frac{i(0) - i(\infty)}{I_d - i(\infty)} = 5\,\ln\frac{0 - 5}{3 - 5} = 5\,\ln 2.5 = 4.58\,\text{ms}
$$

En $t = 0^+$ toda la tensión cae sobre la inductancia y la corriente crece a $110/0.11 = 1000\,\text{A/s}$; con esa pendiente llegaría a 3 A en 3 ms, pero la caída en $R$ reduce la pendiente y tarda 4.58 ms.

*b) Batería baja.*
La constante de tiempo no depende de la tensión; lo que cambia es el valor final, y con él la fracción del recorrido que hay que cubrir:

| Tensión | $i(\infty)$ | $I_d/i(\infty)$ | $t_d$ |
|:--|:--|:--|:--|
| 110 V (100 %) | 5 A | 60 % | $5\ln 2.5 = 4.58$ ms |
| 88 V (80 %) | 4 A | 75 % | $5\ln 4 = 6.93$ ms |
| 77 V (70 %) | 3.5 A | 86 % | $5\ln 7 = 9.73$ ms |

*c) Tensión mínima.*
La corriente nunca pasa de $V/R$; si ese valor es menor que 3 A, el mecanismo no se libera aunque el contacto siga cerrado.
El límite es $V = 3 \cdot 22 = 66\,\text{V}$, el 60 % de la nominal; cerca de ese valor el tiempo crece sin límite, porque el logaritmo tiende a infinito.

*Verificación.*
Una simulación `.tran` en ngspice de los tres circuitos da los cruces de 3 A en 4.581 ms, 6.931 ms y 9.730 ms, y 3.161 A en $t = \tau$, el 63.2 % de 5 A.

*Interpretación.*
Como referencia, fuera del libro: las normas de aparamenta de alta tensión (la serie IEC 62271) piden en general que los disparadores de apertura funcionen con la tensión auxiliar de cd entre el 70 % y el 110 % de la nominal; esta bobina dispara en todo ese rango, pero con la batería al 70 % tarda el doble.
Esos milisegundos se suman al tiempo del relé y al tiempo mecánico del interruptor, y el estudio de coordinación de protecciones debe incluirlos.
Es el mismo fenómeno que el tiempo de retardo de un relevador de la sección 7.9; aquí, con consecuencias sobre cuánto dura una falla en la red.

*Libro: sección 7.6, ecuaciones (7.55)–(7.64), figuras 7.48–7.54, ejemplos 7.12 y 7.13, pp. 280–284.*

## 7.7 Circuitos de primer orden con amplificadores operacionales

Un amplificador operacional con un solo capacitor (o un solo inductor) forma un circuito de primer orden; el integrador y el diferenciador del capítulo 6 son los ejemplos más simples.
Los inductores rara vez se usan con amplificadores operacionales, por lo que la sección trata sólo circuitos *RC*, con el capacitor en uno de tres lugares: en la entrada, en el lazo de retroalimentación o en la salida.

Las herramientas son las ya conocidas: análisis nodal con las dos reglas del amplificador ideal (no entra corriente por sus entradas y, con retroalimentación negativa, las dos entradas tienen la misma tensión), o el equivalente de Thevenin visto desde el capacitor seguido de la fórmula de los tres datos.
Dos observaciones evitan la mayoría de los errores:

- **La continuidad vale sólo para la tensión del capacitor.**
  La salida del amplificador puede saltar en $t = 0$; su valor en $0^+$ se calcula con el capacitor reemplazado por una fuente de tensión igual a su valor inicial.
- **Al calcular $\tau$ el amplificador no se apaga.**
  Se apagan sólo las fuentes independientes; el amplificador ideal sigue imponiendo la tierra virtual y su salida sigue siendo una fuente de tensión ideal, de resistencia interna nula.
  Por eso la resistencia que ve el capacitor suele ser un solo resistor del circuito: el que está entre el capacitor y un nodo cuya tensión fija el amplificador.

Los tres ejemplos del libro recorren las tres ubicaciones: el primero es un circuito sin fuente y los otros dos son respuestas escalón.

### Ejemplo 7.14 del libro: capacitor en la entrada

En el ejemplo 7.14 (pp. 285–286), un capacitor de 5 µF cargado a $v(0) = 3\,\text{V}$ une el nodo 1, que tiene un resistor $R_1 = 20\,\text{k}\Omega$ a tierra, con la entrada inversora de un amplificador operacional (nodo 2), cuya retroalimentación es $R_f = 80\,\text{k}\Omega$ y cuya entrada no inversora está a tierra.
No hay fuentes y se pide $v_o$ para $t > 0$.

![Figura 7.55: a) el capacitor C, con v (más a la izquierda), va del nodo 1, con R1 a tierra, a la entrada inversora (nodo 2); Rf va de esa entrada a la salida vo y la entrada no inversora (nodo 3) está a tierra; b) el mismo circuito con 20 kΩ, 80 kΩ y 3 V en el capacitor, para calcular vo(0+); c) el capacitor reemplazado por una fuente de corriente de 1 A.](img/cap07/fig-7-55.png)

*Planteo.*
La entrada no inversora está a tierra y hay retroalimentación negativa, de modo que el nodo 2 es una tierra virtual.
Se escribe la LCK en los nodos 1 y 2: la primera da la ecuación diferencial de $v$, y la segunda, la salida a partir de la corriente del capacitor.

*Ecuaciones.*
Con el nodo 2 a 0 V, la tensión del nodo 1 es la del capacitor, $v_1 = v$.
En el nodo 1, la corriente que llega desde tierra por $R_1$ es la que entra al capacitor:

$$
\frac{0 - v}{R_1} = C\,\frac{dv}{dt}
\quad\Rightarrow\quad
\frac{dv}{dt} + \frac{v}{R_1C} = 0
$$

Es la ecuación (7.4b) con $\tau = R_1C$: el capacitor se descarga sólo por $R_1$.
En el nodo 2 no entra corriente al amplificador, y la corriente del capacitor continúa por $R_f$ hacia la salida:

$$
C\,\frac{dv}{dt} = \frac{0 - v_o}{R_f}
\quad\Rightarrow\quad
v_o = -R_fC\,\frac{dv}{dt}
$$

*Solución.*

$$
\tau = 20 \times 10^3 \cdot 5 \times 10^{-6} = 0.1\,\text{s},
\qquad
v(t) = 3\,e^{-10t}\,\text{V}
$$

$$
v_o = -(80 \times 10^3)(5 \times 10^{-6})\left(-30\,e^{-10t}\right) = 12\,e^{-10t}\,\text{V},
\qquad t > 0
$$

La salida salta de 0 a 12 V en $t = 0$ aunque $v$ es continua.
El resultado equivale a $v_o = (R_f/R_1)\,v = 4v$: la corriente $v/R_1$ que el capacitor hace circular por $R_1$ recorre también $R_f$.

*Comprobación.*
La fórmula de los tres datos aplicada a $v_o$, que es el segundo método del libro, da el mismo resultado.
En $0^+$ el capacitor equivale a una fuente de 3 V; por $R_1$ circulan $3/20\,\text{k}\Omega = 150\,\mu\text{A}$, que en $R_f$ dan $v_o(0^+) = 150\,\mu\text{A} \cdot 80\,\text{k}\Omega = 12\,\text{V}$.
El valor final es $v_o(\infty) = 0$, porque no hay fuentes, y una fuente de prueba de 1 A en lugar del capacitor (panel c de la figura) produce 20 kV entre sus terminales, es decir $R_{\text{eq}} = 20\,\text{k}\Omega$.
Por energía, el capacitor parte con $\tfrac{1}{2}(5 \times 10^{-6})(3^2) = 22.5\,\mu\text{J}$, que es lo que disipa $R_1$: $(3^2/20\,000)(0.05) = 22.5\,\mu\text{J}$.
El resistor $R_f$ disipa además $(12^2/80\,000)(0.05) = 90\,\mu\text{J}$, que no provienen del capacitor: los entrega el amplificador operacional desde su alimentación.

??? example "Código del ejemplo 7.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_14.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_14.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_14.m"
        ```

### Ejemplo 7.15 del libro: capacitor en la retroalimentación

En el ejemplo 7.15 (pp. 286–287), un interruptor conecta en $t = 0$ una fuente de 3 V, a través de 10 kΩ, al nodo $v_1$, que tiene 20 kΩ a tierra y va a la entrada no inversora; la entrada inversora tiene 20 kΩ a tierra y, hacia la salida, un resistor de 50 kΩ en paralelo con un capacitor de 1 µF descargado.
Se piden la tensión $v$ del capacitor y la salida $v_o$.

![Figura 7.57: fuente de 3 V con el más arriba, resistor de 10 kΩ e interruptor que se cierra en t = 0 hacia el nodo v1, con 20 kΩ a tierra, que va a la entrada no inversora; la entrada inversora tiene 20 kΩ a tierra y, hacia la salida vo, el paralelo de 50 kΩ y el capacitor de 1 µF, con v con el más a la izquierda.](img/cap07/fig-7-57.png)

*Planteo.*
Es una respuesta escalón, y se aplica (7.53) a la tensión del capacitor, que es la variable continua; la salida se obtiene de ella.
La tensión $v$ se mide con el más del lado de la entrada inversora.

*Ecuaciones.*
Para $t > 0$ la entrada no inversora no toma corriente y $v_1$ resulta del divisor:

$$
v_1 = \frac{20}{20 + 10} \cdot 3 = 2\,\text{V}
$$

En ese lazo no hay elementos de almacenamiento, así que $v_1$ es constante desde $t = 0^+$, y la entrada inversora, por la retroalimentación negativa, está también a 2 V.
El capacitor tiene un terminal en la entrada inversora y el otro en la salida: $v = v_1 - v_o$.
El primer dato es $v(0) = 0$.
En régimen el capacitor es un circuito abierto y queda un amplificador no inversor:

$$
v_o(\infty) = \left(1 + \frac{50}{20}\right)v_1 = 3.5 \cdot 2 = 7\,\text{V},
\qquad
v(\infty) = 2 - 7 = -5\,\text{V}
$$

Con la fuente apagada, las dos entradas quedan a 0 V y la salida sigue siendo una fuente ideal, de modo que el capacitor ve sólo el resistor de 50 kΩ que tiene en paralelo:

$$
\tau = 50 \times 10^3 \cdot 10^{-6} = 0.05\,\text{s}
$$

*Solución.*

$$
v(t) = -5 + \bigl[0 - (-5)\bigr]\,e^{-20t} = 5\left(e^{-20t} - 1\right)\,\text{V},
\qquad t > 0
$$

$$
v_o(t) = v_1 - v(t) = 7 - 5\,e^{-20t}\,\text{V},
\qquad t > 0
$$

En $0^+$ el capacitor descargado es un cortocircuito y el circuito es un seguidor, con $v_o = 2\,\text{V}$; en régimen es un no inversor de ganancia 3.5, con $v_o = 7\,\text{V}$.

*Comprobación.*
La LCK en la entrada inversora, que el libro no escribe, debe cumplirse en todo instante.
La corriente que baja a tierra por el resistor de 20 kΩ, $2/20\,\text{k}\Omega = 100\,\mu\text{A}$, es constante y llega desde la salida, repartida entre el resistor de 50 kΩ y el capacitor.
Por el resistor llegan $(v_o - 2)/50\,\text{k}\Omega = 100\left(1 - e^{-20t}\right)\mu\text{A}$, y por el capacitor, $C\,dv_o/dt = 100\,e^{-20t}\,\mu\text{A}$: la suma es 100 µA.
En $t = \tau = 0.05\,\text{s}$, por ejemplo, $v_o = 5.161\,\text{V}$ y las dos corrientes valen 63.21 µA y 36.79 µA.

??? example "Código del ejemplo 7.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_15.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_15.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_15.m"
        ```

### Ejemplo 7.16 del libro: capacitor en la salida

En el ejemplo 7.16 (p. 288), un amplificador inversor con $R_1 = 20\,\text{k}\Omega$ y $R_f = 50\,\text{k}\Omega$ recibe $v_i = 2u(t)$ V; su salida alimenta por $R_2 = 10\,\text{k}\Omega$ el nodo de $v_o$, donde están en paralelo $R_3 = 10\,\text{k}\Omega$ y $C = 2\,\mu\text{F}$.
Se pide la respuesta escalón $v_o(t)$.

![Figura 7.59: fuente vi con el más arriba y R1 hacia la entrada inversora, Rf de esa entrada a la salida y la entrada no inversora a tierra; desde la salida, R2 lleva al nodo de vo (más arriba), con R3 y el capacitor C en paralelo hacia tierra.](img/cap07/fig-7-59.png)

*Planteo.*
El capacitor está fuera del lazo de retroalimentación, y lo que tiene conectado es un circuito resistivo alimentado por la salida del amplificador.
Ese circuito se reemplaza por su equivalente de Thevenin y se usa la respuesta escalón (7.48).

*Ecuaciones.*
Sin el capacitor, la salida del amplificador es la de un inversor, y $R_2$ y $R_3$ forman un divisor; para $t > 0$:

$$
V_{ab} = -\frac{R_f}{R_1}\,v_i = -\frac{50}{20} \cdot 2 = -5\,\text{V},
\qquad
V_{\text{Th}} = \frac{R_3}{R_2 + R_3}\,V_{ab} = -2.5\,\text{V}
$$

La salida de un amplificador ideal tiene resistencia nula y, con $v_i$ apagada, es un cortocircuito a tierra:

$$
R_{\text{Th}} = R_2 \parallel R_3 = 5\,\text{k}\Omega,
\qquad
\tau = R_{\text{Th}}C = 5 \times 10^3 \cdot 2 \times 10^{-6} = 0.01\,\text{s}
$$

*Solución.*
El capacitor está descargado en $t = 0$, porque $v_i = 0$ para $t < 0$:

$$
v_o(t) = -2.5\left(1 - e^{-100t}\right)u(t) = 2.5\left(e^{-100t} - 1\right)u(t)\,\text{V}
$$

La salida del amplificador salta a $-5$ V en $t = 0$; $v_o$, que es la tensión de un capacitor, parte de cero y tiende a $-2.5$ V.

*Comprobación.*
Con análisis nodal, el otro camino que menciona el libro, la LCK en el nodo de $v_o$ es $(V_{ab} - v_o)/R_2 = v_o/R_3 + C\,dv_o/dt$.
En $t = 0^+$ llegan $(-5 - 0)/10\,\text{k}\Omega = -500\,\mu\text{A}$, por $R_3$ no circula corriente y el capacitor toma $2 \times 10^{-6} \cdot (-250)\,\text{A} = -500\,\mu\text{A}$.
En $t = \tau = 0.01\,\text{s}$, $v_o = -1.580\,\text{V}$: llegan $-341.97\,\mu\text{A}$, que se reparten en $-158.03\,\mu\text{A}$ por $R_3$ y $-183.94\,\mu\text{A}$ por el capacitor.
En régimen circulan $-250\,\mu\text{A}$ por $R_2$ y por $R_3$, y ninguna corriente por el capacitor.

??? example "Código del ejemplo 7.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_16.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_16.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_16.m"
        ```

!!! note "Para la red"
    Los relés de protección digitales filtran cada entrada analógica con un filtro *RC* (a menudo activo) antes de muestrearla, para eliminar las frecuencias altas.
    Ese filtro es un circuito de primer orden: retrasa la señal unas pocas constantes de tiempo, y ese retraso forma parte del tiempo de actuación del relé, como la bobina de disparo de la sección 7.6.

*Libro: sección 7.7, figuras 7.55–7.62, ejemplos 7.14–7.16, pp. 284–289.*

## 7.8 Análisis transitorio con PSpice

### Qué hace el simulador

*PSpice* (y ngspice, el simulador libre que usan estos apuntes para verificar) resuelve el circuito paso a paso en el tiempo.
El libro advierte en una nota al margen que la palabra se usa en un sentido amplio: «PSpice usa "transitorio" en el sentido de "función del tiempo"» (p. 289); la simulación sigue aunque la respuesta no se extinga.

El procedimiento tiene dos partes:

1. **Condiciones iniciales.**
   Se calculan con un análisis de cd del circuito anterior a la maniobra (capacitores abiertos, inductores en cortocircuito) y se cargan en cada elemento como `IC`, o bien se deja que el simulador las obtenga directamente, dibujando los interruptores con su instante de maniobra (`Sw_tclose`, `Sw_topen` en *PSpice*); en este caso calcula primero el punto de operación con los interruptores en su estado inicial.
2. **Análisis transitorio** (`.tran`), con un tiempo final de al menos 5τ y un paso de impresión mucho menor que τ.

Un detalle de *PSpice*: la corriente `I(L1)` se mide del terminal 1 al terminal 2 del símbolo; si el inductor quedó dibujado al revés, la gráfica resulta con el signo cambiado, y el libro grafica `-I(L1)` en el ejemplo 7.17.
En ngspice ocurre lo mismo con el orden de los nodos en la línea del elemento.

### Ejemplo 7.17 del libro: escalón en un RL con PSpice

En el ejemplo 7.17 (pp. 289–290), una fuente de corriente de 6 A con un resistor de 2 Ω en paralelo se conecta en $t = 0$, por un interruptor, a la serie de un resistor de 4 Ω y un inductor de 3 H; se pide $i(t)$ para $t > 0$ con *PSpice*.

![Figura 7.63: fuente de corriente de 6 A hacia arriba en paralelo con 2 Ω; un interruptor que se cierra en t = 0 las conecta con la serie de un resistor de 4 Ω y el inductor de 3 H, con i(t) hacia abajo.](img/cap07/fig-7-63.png)

*Planteo.*
El libro da el resultado a mano en una línea y lo usa para juzgar la simulación; aquí se desarrolla ese cálculo, que es una respuesta escalón *RL* sin corriente inicial.

*Ecuaciones.*
Antes de la maniobra la rama del inductor está abierta: $i(0^-) = 0 = i(0^+)$.
En régimen el inductor es un cortocircuito y la fuente de 6 A se reparte entre 2 Ω y 4 Ω; con la fuente de corriente apagada, que es un circuito abierto, el inductor ve los dos resistores en serie:

$$
i(\infty) = \frac{2}{2 + 4} \cdot 6 = 2\,\text{A},
\qquad
R_{\text{Th}} = 2 + 4 = 6\,\Omega,
\qquad
\tau = \frac{3}{6} = 0.5\,\text{s}
$$

*Solución.*

$$
i(t) = 2 + (0 - 2)\,e^{-t/0.5} = 2\left(1 - e^{-2t}\right)\,\text{A},
\qquad t > 0
$$

Es la curva que muestra la simulación: vale 1.264 A en 0.5 s, una constante de tiempo, y 1.987 A en 2.5 s, el tiempo final de $5\tau$ que elige el libro.
En la simulación del libro la curva se obtiene como `-I(L1)`, por la orientación del símbolo del inductor.

*Comprobación.*
Con una transformación de fuente, los 6 A en paralelo con 2 Ω equivalen a $6 \cdot 2 = 12\,\text{V}$ en serie con 2 Ω, y el circuito es un lazo único con $L\,di/dt + 6i = 12$.
Al sustituir la solución, $3 \cdot 4\,e^{-2t} + 12 - 12\,e^{-2t} = 12$.
En $t = 0^+$ el inductor sin corriente es un circuito abierto: los 6 A circulan por el resistor de 2 Ω, el inductor recibe 12 V y la pendiente inicial es $12/3 = 4\,\text{A/s}$, igual a $i(\infty)/\tau$.

??? example "Código del ejemplo 7.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_17.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_17.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_17.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_17.m"
        ```

### Ejemplo 7.18 del libro en ngspice

En el ejemplo 7.18 (pp. 290–292), en $t = 0$ un interruptor conecta al capacitor de 0.1 F, por la izquierda, la fuente de 30 V con su divisor de 12 Ω y 6 Ω, y otro interruptor desconecta, por la derecha, la fuente de 4 A con sus resistores de 6 Ω y 3 Ω; se pide $v(t)$.

![Figura 7.67a): fuente de 30 V, resistor de 12 Ω e interruptor que se cierra en t = 0 hacia un nodo con 6 Ω a tierra; desde ese nodo sale el capacitor de 0.1 F, con la tensión v(t) positiva del lado izquierdo; del otro lado del capacitor, otro nodo con 6 Ω a tierra y un interruptor que se abre en t = 0 hacia un nodo con 3 Ω a tierra y una fuente de 4 A.](img/cap07/fig-7-67.png)

*A mano.*
Antes de $t = 0$ el capacitor abierto deja la fuente de 4 A sobre $6 \parallel 3 = 2\,\Omega$, y su terminal derecho queda a 8 V; el izquierdo, con sólo un resistor a tierra, a 0 V: $v(0) = -8\,\text{V}$.
Después, el capacitor ve hacia la izquierda el equivalente de Thevenin de la fuente con el divisor, $30 \cdot 6/18 = 10\,\text{V}$ detrás de $12 \parallel 6 = 4\,\Omega$, en serie con el resistor de 6 Ω de la derecha: $R_{\text{Th}} = 10\,\Omega$, $\tau = 1\,\text{s}$, $v(\infty) = 10\,\text{V}$ y

$$
v(t) = 10 + (-8 - 10)\,e^{-t} = 10 - 18\,e^{-t}\,\text{V}
$$

*Con el simulador.*
Este archivo de entrada reproduce el método 2 del libro (los interruptores definen solos la condición inicial); cada interruptor es una llave controlada por una fuente auxiliar que cambia de valor en $t = 0$:

```text
* Ejemplo 7.18: interruptor izquierdo se cierra, derecho se abre en t = 0
V30 n1 0 30
R12 n1 n2 12
S1  n2 x  c1 0 llave
R6a x  0  6
C1  x  y  0.1
R6b y  0  6
S2  y  z  c2 0 llave
R3  z  0  3
I4  0  z  4
Vc1 c1 0 PWL(0 0 1u 1)
Vc2 c2 0 PWL(0 1 1u 0)
.model llave sw vt=0.5 vh=0.1 ron=1u roff=1e12
.tran 1m 5
.end
```

La simulación da $v = -8.000$, $-0.918$, 3.378, 7.564 y 9.670 V en 0, 0.5, 1, 2 y 4 s, los mismos valores de $10 - 18e^{-t}$.
Todas las simulaciones de los ejemplos de estos apuntes se hicieron así.

??? example "Código del ejemplo 7.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_18.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_18.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_18.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_18.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_18.m"
        ```

*Libro: sección 7.8, figuras 7.63–7.72, ejemplos 7.17 y 7.18, pp. 289–293.*

## 7.9 Aplicaciones

Los circuitos *RC* y *RL* aparecen en filtros de fuentes de cd, en circuitos de suavizado, en integradores y diferenciadores, y en toda aplicación que requiere un retardo.
El libro elige dos aplicaciones *RC* y dos *RL*.
En todas, la pregunta es la misma: cuánto tarda una exponencial en llegar a un umbral, y para eso sirve una fórmula general, que se obtiene al despejar $t$ en la fórmula de los tres datos:

$$
t_{\text{umbral}} = \tau\,\ln\frac{x(0) - x(\infty)}{x_{\text{umbral}} - x(\infty)}
$$

Sólo tiene solución si el umbral está entre el valor inicial y el final.

El despeje tiene tres pasos.
De $x_{\text{umbral}} = x(\infty) + [x(0) - x(\infty)]\,e^{-t/\tau}$ se aísla la exponencial, $e^{-t/\tau} = [x_{\text{umbral}} - x(\infty)]/[x(0) - x(\infty)]$; se invierte la fracción, lo que cambia el signo del exponente; y se toma el logaritmo natural.
El cociente es la distancia inicial al valor final dividida por la distancia que falta al llegar al umbral.
Si el umbral está entre los dos valores, el cociente es mayor que 1 y el tiempo es positivo; si coincide con el valor final, el tiempo es infinito.
Con $x(0) = 0$ queda la forma que el libro da en el ejemplo 7.19, $t_0 = \tau\ln\{-v(\infty)/[v(t_0) - v(\infty)]\}$.

### 7.9.1 Circuitos de retraso

En la figura 7.73, una fuente de 110 V carga un capacitor de 0.1 µF a través de un resistor fijo $R_1$ y uno variable $R_2$, y en paralelo con el capacitor hay una lámpara de neón que no conduce hasta que su tensión llega a 70 V.
Al llegar, la lámpara enciende, su resistencia cae, el capacitor se descarga rápido a través de ella, la lámpara se apaga y el ciclo vuelve a empezar: un **oscilador de relajación**, como las balizas intermitentes de una obra vial.
Moviendo $R_2$ se cambia $\tau = (R_1 + R_2)C$ y, con ella, el ritmo.

![Figura 7.73: batería de 110 V con el más arriba, resistor R1, interruptor S y resistor variable R2 en serie, que cargan el capacitor C de 0.1 µF; en paralelo con el capacitor, la lámpara de neón de 70 V.](img/cap07/fig-7-73.png)

### Ejemplo 7.19 del libro: el circuito de retraso

En el ejemplo 7.19 (p. 294), el circuito de la figura 7.73 tiene $R_1 = 1.5\,\text{M}\Omega$ y $R_2$ ajustable entre 0 y 2.5 MΩ; se piden los valores extremos de la constante de tiempo y el tiempo que tarda la lámpara en encender por primera vez después de cerrar el interruptor, con $R_2$ en su valor máximo.

*Planteo.*
Mientras la lámpara no conduce es un circuito abierto, y el capacitor de 0.1 µF se carga desde 110 V a través de $R_1 + R_2$: una respuesta escalón *RC* con el capacitor descargado.
El encendido ocurre cuando la tensión cruza el umbral de 70 V.

*Ecuaciones.*

$$
\tau = (R_1 + R_2)\,C,
\qquad
v_C(t) = 110\left(1 - e^{-t/\tau}\right)\,\text{V},
\qquad
v_C(t_0) = 70\,\text{V}
$$

*Solución.*
Con $R_2 = 0$ y con $R_2 = 2.5\,\text{M}\Omega$, las constantes de tiempo extremas son

$$
\tau_{\min} = 1.5 \times 10^6 \cdot 0.1 \times 10^{-6} = 0.15\,\text{s},
\qquad
\tau_{\max} = 4 \times 10^6 \cdot 0.1 \times 10^{-6} = 0.4\,\text{s}
$$

Con $\tau = 0.4\,\text{s}$, de $70 = 110(1 - e^{-t_0/\tau})$ resulta $e^{-t_0/\tau} = 40/110 = 4/11$, y

$$
t_0 = \tau\,\ln\frac{11}{4} = 0.4 \cdot 1.0116 = 0.405\,\text{s}
$$

*Comprobación.*
Al sustituir, $110(1 - e^{-0.4046/0.4}) = 70.0\,\text{V}$.
La fórmula general del umbral da el mismo valor: $t_0 = 0.4\,\ln[(0 - 110)/(70 - 110)] = 0.4\,\ln 2.75$.
El tiempo es apenas mayor que una constante de tiempo, porque 70 V es el 63.6 % de 110 V y en $t = \tau$ se alcanza el 63.2 %.
Con $R_2 = 0$ el mismo cálculo da $0.15\ln 2.75 = 0.152\,\text{s}$: el primer encendido se ajusta entre 0.15 s y 0.40 s.
La corriente de carga es de decenas de microamperes: va de $110/4\,\text{M}\Omega = 27.5\,\mu\text{A}$ al principio a $40/4\,\text{M}\Omega = 10\,\mu\text{A}$ en el encendido.

??? example "Código del ejemplo 7.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_19.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_19.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_19.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_19.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_19.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 7.19, p. 294, dice que la condición $v(t_0) < v(\infty)$ «no se satisface» en este ejemplo; debe decir que sí se satisface, porque $v(t_0) = 70\,\text{V}$ es menor que $v(\infty) = 110\,\text{V}$, y si no se cumpliera la tensión no llegaría nunca al umbral y la lámpara no encendería ni una vez.

El libro lo afirma inmediatamente después de enunciar que la lámpara enciende repetidamente si y sólo si se cumple esa condición.

Una precisión sobre ese enunciado: después del primer destello el capacitor no vuelve a cero, sino a la tensión a la que la lámpara se apaga, de modo que los intervalos siguientes son más cortos que $t_0$.
El problema 7.85 calcula ese período con las dos tensiones de la lámpara.

### 7.9.2 Unidad de flash fotográfico

El flash de la figura 7.75 carga un capacitor desde una fuente de cd de alta tensión a través de un resistor grande $R_1$ (posición 1 del interruptor) y lo descarga sobre la lámpara, de resistencia baja $R_2$ (posición 2).

![Figura 7.75: fuente de alta tensión de cd vs con el más arriba y resistor R1 hacia la posición 1 de un interruptor cuyo contacto móvil va al capacitor C, con i hacia abajo y v con el más arriba; la posición 2 lleva al resistor R2 de la lámpara.](img/cap07/fig-7-75.png)

Carga lenta y descarga rápida, cada una en unas cinco constantes de tiempo:

$$
t_{\text{carga}} = 5R_1C
\tag{7.65}
$$

$$
t_{\text{descarga}} = 5R_2C
\tag{7.66}
$$

El circuito convierte una fuente que entrega poca corriente durante mucho tiempo en un pulso de mucha corriente durante poco tiempo; el mismo principio se usa en la soldadura por puntos y en los transmisores de radar.

### Ejemplo 7.20 del libro: el flash

En el ejemplo 7.20 (p. 296), un flash tiene un resistor limitador de 6 kΩ, un capacitor de 2000 µF que se carga a 240 V y una lámpara de 12 Ω; se piden la corriente máxima de carga, el tiempo de carga, la corriente máxima de descarga, la energía almacenada y la potencia media en la lámpara.

*Planteo.*
Son dos circuitos *RC* con el mismo capacitor: la carga desde la fuente por $R_1$, que es una respuesta escalón, y la descarga sobre $R_2$, que es un circuito sin fuente.
En ambos la corriente es máxima en el primer instante y el proceso se da por terminado en $5\tau$.

*Ecuaciones.*

$$
I_1 = \frac{V_s}{R_1},
\qquad
t_{\text{carga}} = 5R_1C,
\qquad
I_2 = \frac{V_s}{R_2},
\qquad
t_{\text{descarga}} = 5R_2C
$$

$$
W = \tfrac{1}{2}\,C V_s^2,
\qquad
p = \frac{W}{t_{\text{descarga}}}
$$

*Solución.*

$$
I_1 = \frac{240}{6000} = 40\,\text{mA},
\qquad
\tau_1 = 6000 \cdot 0.002 = 12\,\text{s},
\qquad
t_{\text{carga}} = 5 \cdot 12 = 60\,\text{s}
$$

$$
I_2 = \frac{240}{12} = 20\,\text{A},
\qquad
\tau_2 = 12 \cdot 0.002 = 24\,\text{ms},
\qquad
t_{\text{descarga}} = 5 \cdot 0.024 = 0.12\,\text{s}
$$

$$
W = \tfrac{1}{2}(0.002)(240^2) = 57.6\,\text{J},
\qquad
p = \frac{57.6}{0.12} = 480\,\text{W}
$$

La corriente de descarga es 500 veces la de carga, la relación $R_1/R_2$, y la descarga es 500 veces más corta.
Esa potencia media es una medida aproximada: al principio de la descarga la lámpara recibe $240^2/12 = 4.8\,\text{kW}$, diez veces más.

*Comprobación.*
La carga almacenada es $q = CV_s = 0.002 \cdot 240 = 0.48\,\text{C}$; repartida en 60 s da una corriente media de 8 mA, la quinta parte de la máxima, como corresponde a una exponencial integrada sobre $5\tau$.
Durante la carga completa la fuente entrega $V_s\,q = 240 \cdot 0.48 = 115.2\,\text{J}$: la mitad queda en el capacitor y la otra mitad, 57.6 J, se disipa en $R_1$, el resultado del ejemplo de la precarga de la sección 7.5.
A los 60 s el capacitor tiene $240(1 - e^{-5}) = 238.4\,\text{V}$, el 99.3 %, y en los 0.12 s de la descarga la lámpara recibe $57.6\,(1 - e^{-10}) = 57.597\,\text{J}$, casi toda la energía.

??? example "Código del ejemplo 7.20"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_20.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_20.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_20.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_20.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_20.m"
        ```

### 7.9.3 Circuitos relevadores

Un **relevador** (relé) es un interruptor accionado por un electroimán (figura 7.77): al cerrar el circuito de la bobina, la corriente crece como en un *RL* y, cuando el campo alcanza la fuerza necesaria, el contacto móvil del otro circuito se cierra.
El intervalo entre ambos cierres es el **tiempo de retardo del relevador**.

![Figura 7.77: a) batería Vs, interruptor S1 y bobina arrollada sobre un núcleo, cuyo campo magnético cierra el interruptor S2 de otro circuito; b) el modelo del circuito de la bobina: Vs, S1, la resistencia R y la inductancia L en serie.](img/cap07/fig-7-77.png)

### Ejemplo 7.21 del libro: el retardo de un relevador

En el ejemplo 7.21 (pp. 297–298), la bobina de un relevador tiene 150 Ω y 30 mH, se alimenta con una batería de 12 V y cierra el contacto cuando su corriente llega a 50 mA; se pide el tiempo de retardo.

*Planteo.*
El circuito de la bobina es el *RL* serie de la figura 7.77b), sin corriente inicial: una respuesta escalón, de la que se busca el instante en que cruza un umbral.

*Ecuaciones.*

$$
i(0) = 0,
\qquad
i(\infty) = \frac{12}{150} = 80\,\text{mA},
\qquad
\tau = \frac{L}{R} = \frac{30 \times 10^{-3}}{150} = 0.2\,\text{ms}
$$

$$
i(t) = 80\left(1 - e^{-t/\tau}\right)\,\text{mA},
\qquad
i(t_d) = 50\,\text{mA}
$$

*Solución.*
De $50 = 80(1 - e^{-t_d/\tau})$ resulta $e^{-t_d/\tau} = 30/80 = 3/8$, y

$$
t_d = \tau\,\ln\frac{8}{3} = 0.2 \cdot 0.9808 = 0.196\,\text{ms}
$$

*Comprobación.*
Al sustituir, $80(1 - e^{-0.1962/0.2}) = 50.0\,\text{mA}$.
El retardo es algo menor que una constante de tiempo, porque 50 mA es el 62.5 % del valor final y en $t = \tau$ se alcanza el 63.2 %.
La pendiente inicial da una cota inferior: en $0^+$ toda la tensión cae en la inductancia y la corriente crece a $12/0.03 = 400\,\text{A/s}$; a ese ritmo llegaría a 50 mA en 0.125 ms, y la caída en la resistencia lo alarga a 0.196 ms.
La bobina de disparo de la sección 7.6 es el mismo problema, con valores de potencia.

??? example "Código del ejemplo 7.21"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_21.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_21.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_21.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_21.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_21.m"
        ```

### 7.9.4 Circuito de encendido de un automóvil

La bujía necesita miles de volts entre sus electrodos y la batería da 12 V.
La bobina de encendido (figura 7.78) resuelve la diferencia con $v = L\,di/dt$: con el interruptor cerrado, la corriente crece hasta $V_s/R$ en unas cinco constantes de tiempo,

$$
t_{\text{carga}} = 5\,\frac{L}{R}
\tag{7.67}
$$

y al abrirlo bruscamente la corriente cae a cero en un tiempo muy corto, la tensión alcanza un valor muy alto y se produce la chispa, que dura hasta que se disipa la energía de la bobina.

![Figura 7.78: batería Vs, interruptor y resistor R en serie, alimentando el inductor L (bobina de encendido, con corriente i y tensión v) que está conectado en paralelo con la bujía; una flecha señala el entrehierro entre los electrodos.](img/cap07/fig-7-78.png)

### Ejemplo 7.22 del libro: la bobina de encendido

En el ejemplo 7.22 (p. 299), un solenoide de 4 Ω y 6 mH se usa en un circuito de encendido como el de la figura 7.78, con una batería de 12 V; se piden la corriente final con el interruptor cerrado, la energía almacenada y la tensión en el entrehierro si el interruptor tarda 1 µs en abrir.

*Planteo.*
Con el interruptor cerrado es una respuesta escalón *RL*, de la que sólo interesa el valor final.
En la apertura la corriente cae de ese valor a cero en un tiempo dado, y la tensión se estima con $v = L\,di/dt$, tomando la caída como lineal.

*Ecuaciones.*

$$
I = \frac{V_s}{R},
\qquad
W = \tfrac{1}{2}\,L I^2,
\qquad
V \approx L\,\frac{\Delta I}{\Delta t}
$$

*Solución.*

$$
I = \frac{12}{4} = 3\,\text{A},
\qquad
W = \tfrac{1}{2}(0.006)(3^2) = 27\,\text{mJ},
\qquad
V = 0.006 \cdot \frac{3}{10^{-6}} = 18\,\text{kV}
$$

La corriente llega a su valor final en $5L/R = 5 \cdot 1.5\,\text{ms} = 7.5\,\text{ms}$, por (7.67).
La tensión obtenida es 1500 veces la de la batería.

*Comprobación.*
Por energía: si los 27 mJ se entregan en 1 µs, la potencia media es $27 \times 10^{-3}/10^{-6} = 27\,\text{kW}$, igual a la tensión de 18 kV por la corriente media de una caída lineal, $3/2 = 1.5\,\text{A}$.
El valor es una estimación: supone una caída lineal y deja de lado la capacitancia de la bobina, que en un circuito real limita el pico.
Es el cálculo del contactor del capítulo 6, con la sobretensión usada deliberadamente.
En la red, el mismo mecanismo aparece cuando un interruptor corta antes de su paso por cero la pequeña corriente de magnetización de un transformador en vacío o de un reactor (el llamado **corte de corriente**), y la sobretensión resultante se controla con descargadores.

??? example "Código del ejemplo 7.22"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap07/ejemplo_7_22.cir"
        ```

    === "Python"

        ```python title="ejemplo_7_22.py"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_22.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_7_22.m"
        --8<-- "src/course/apuntes/cap07/ejemplo_7_22.m"
        ```

### Ejemplo: la componente de cd de una corriente de cortocircuito

Ejemplo original.
Una barra de 13.2 kV, 50 Hz, tiene una corriente de cortocircuito trifásico de 10 kA eficaces, y la red vista desde la barra tiene una relación $X/R = 14.14$, elegida para que la constante de tiempo sea $\tau = L/R = X/(\omega R) = 45\,\text{ms}$.
Ese valor no proviene del libro: es la constante de tiempo de la componente de cd que la norma de interruptores IEC 62271-100 toma como referencia normal.
Una falla ocurre en una fase en el instante en que su tensión pasa por cero.
Calcular la corriente de falla, su valor de pico y cuánto queda de la componente de cd cuando el interruptor separa sus contactos, 50 ms después.

![Esquema del ejemplo: fuente Vm sen(ωt + α), con el más arriba, entre el neutro y la línea; R = 0.0538 Ω y L = 2.42 mH en serie hasta la barra, con la corriente i hacia la barra; la falla, un interruptor que se cierra en t = 0, une la barra con el neutro.](img/cap07/esquema-cortocircuito.png)

*Modelo.*
Cada fase es, vista desde la falla, una fuente senoidal en serie con $R$ y $L$, que hasta la falla llevaba una corriente despreciable frente a la de falla:

$$
v(t) = V_m\,\text{sen}(\omega t + \alpha),
\qquad
L\,\frac{di}{dt} + R\,i = v(t),
\qquad
i(0) = 0
$$

con $V_m = \sqrt{2} \cdot 13\,200/\sqrt{3} = 10.778\,\text{kV}$, $\omega = 2\pi \cdot 50 = 314.16\,\text{rad/s}$ y $\alpha = 0$ (cruce por cero de la tensión).
La impedancia es $Z = 7621/10\,000 = 0.7621\,\Omega$, de la que se obtienen $R = Z/\sqrt{1 + 14.14^2} = 0.0538\,\Omega$, $X = \omega L = 0.7602\,\Omega$ y $L = 2.42\,\text{mH}$.

*Respuesta forzada y natural.*
La fuente ya no es constante, pero la idea de la sección 7.5 sigue siendo válida: respuesta completa igual a forzada más natural.
La forzada es la corriente de régimen senoidal, que se calcula en el capítulo 9 y aquí se toma como dato:

$$
i_f(t) = I_m\,\text{sen}(\omega t + \alpha - \theta),
\qquad
I_m = \frac{V_m}{\sqrt{R^2 + (\omega L)^2}} = 14.14\,\text{kA},
\qquad
\theta = \arctan\frac{\omega L}{R} = 85.95^\circ
$$

La natural es la del circuito *RL*, $A\,e^{-t/\tau}$.
La corriente del inductor no salta, así que $i(0) = 0$ fija $A = -I_m\,\text{sen}(\alpha - \theta)$:

$$
i(t) = I_m\left[\text{sen}(\omega t + \alpha - \theta) - \text{sen}(\alpha - \theta)\,e^{-t/\tau}\right]
$$

Con $\alpha = 0$:

$$
i(t) = \underbrace{I_m\,\text{sen}(\omega t - \theta)}_{\text{componente de ca}} + \underbrace{I_m\,\text{sen}\,\theta\;e^{-t/\tau}}_{\text{componente de cd}}
$$

La componente de cd comienza con $I_m\,\text{sen}\,\theta = 14.11\,\text{kA}$, el valor exacto necesario para que la suma sea cero en $t = 0$: el régimen exigiría empezar en $-14.11$ kA, y la continuidad de la corriente del inductor lo impide.
Si la falla ocurriera con $\alpha = \theta$ (cerca del pico de la tensión), la componente de cd sería nula y la corriente comenzaría directamente en régimen.

*Pico.*
La corriente total es máxima cerca de medio ciclo después, cuando la componente de ca llega a su pico y la de cd todavía ha decaído poco:

$$
i_{\text{pico}} \approx I_m\left(1 + e^{-10\,\text{ms}/45\,\text{ms}}\right) = 14.14 \cdot 1.80 = 25.5\,\text{kA}
$$

El cálculo exacto (máximo numérico de $i(t)$) da 25.52 kA en $t = 9.59\,\text{ms}$, es decir $\kappa = 25.52/14.14 = 1.804$ veces la amplitud de la componente de ca, o 2.55 veces la corriente eficaz de 10 kA.
El método de cálculo de cortocircuitos de la IEC 60909 (tampoco es del libro) estima ese factor con la fórmula empírica $\kappa = 1.02 + 0.98\,e^{-3R/X}$, que aquí da 1.813, un valor próximo.
Ese pico es el que fija los esfuerzos electrodinámicos sobre barras y aisladores y la capacidad de cierre de los interruptores.

![Corriente de cortocircuito durante 120 ms: la componente de ca oscila con 14.1 kA de amplitud, la componente de cd comienza en 14.1 kA y decae, y la corriente total comienza en cero, llega a un pico de 25.5 kA a los 9.59 ms y se vuelve simétrica; a los 50 ms, una línea de puntos marca la separación de contactos, con la componente de cd en 4.64 kA.](img/cap07/grafica-cortocircuito.png)

*En la separación de contactos.*
A los 50 ms la componente de cd vale $14.11\,e^{-50/45} = 4.64\,\text{kA}$, el 33 % de la amplitud de la componente de ca: el interruptor tiene que cortar una corriente asimétrica, y la constante de tiempo de referencia de 45 ms es la que se usa para fijar ese porcentaje en función del instante de separación de los contactos.
A los 100 ms quedan 1.53 kA; la componente de cd dura unas $5\tau = 225\,\text{ms}$.

*Verificación.*
Una simulación `.tran` en ngspice del circuito *RL* con fuente senoidal da el pico de 25.52 kA a los 9.59 ms y los valores instantáneos de la fórmula: 18.75 kA a los 50 ms, $-10.39$ kA a los 60 ms y $-12.58$ kA a los 100 ms.
La integración numérica de la ecuación diferencial coincide en los mismos puntos.
Con la falla en el ángulo que maximiza la componente de cd ($\alpha = \theta - 90^\circ = -4.05^\circ$) el pico es 25.49 kA, apenas menor: el máximo absoluto del pico no coincide exactamente con el de la componente de cd, pero la diferencia es de 0.1 %.

*Interpretación.*
Es la respuesta escalón de un circuito *RL* con otra fuente: lo que no puede saltar es la corriente del inductor, y el transitorio que lo compensa decae con $\tau = L/R = X/(\omega R)$.
Las redes de transmisión, con $X/R$ grande, tienen componentes de cd más largas que las de distribución; cerca de los generadores, $\tau$ puede superar los 100 ms.
Los estudios de cortocircuito de los capítulos posteriores calculan sólo la componente de ca (con fasores), y la de cd se agrega con factores como $\kappa$, que resumen en un número el cálculo de este ejemplo.

*Libro: sección 7.9, ecuaciones (7.65)–(7.67), figuras 7.73–7.78, ejemplos 7.19–7.22, pp. 293–299.*

## 7.10 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Circuito *RC* sin fuente | $v(t) = V_0\,e^{-t/\tau}$, $\tau = R_{\text{Th}}C$ | (7.7)–(7.9) |
| Circuito *RL* sin fuente | $i(t) = I_0\,e^{-t/\tau}$, $\tau = L/R_{\text{Th}}$ | (7.18)–(7.20) |
| Energía disipada | $\tfrac{1}{2}CV_0^2(1 - e^{-2t/\tau})$, $\tfrac{1}{2}LI_0^2(1 - e^{-2t/\tau})$ | (7.12), (7.23) |
| Escalón, impulso, rampa | $\delta = du/dt$, $u = dr/dt$, $r(t) = t\,u(t)$ | (7.24)–(7.39) |
| Filtrado del impulso | $\int_a^b f(t)\,\delta(t - t_0)\,dt = f(t_0)$ | (7.32) |
| Respuesta escalón *RC* | $v = V_s + (V_0 - V_s)e^{-t/\tau}$ | (7.45) |
| Respuesta escalón *RL* | $i = V_s/R + (I_0 - V_s/R)e^{-t/\tau}$ | (7.60) |
| Fórmula de los tres datos | $x(t) = x(\infty) + [x(t_0^+) - x(\infty)]e^{-(t - t_0)/\tau}$ | (7.53), (7.54), (7.61), (7.62) |
| Tiempo hasta un umbral | $t = \tau\ln\dfrac{x(0) - x(\infty)}{x_{\text{umbral}} - x(\infty)}$ | 7.9 |
| Carga y descarga | $t \approx 5\tau$ | (7.65)–(7.67) |

| | $t = 0^+$ (sin energía previa) | Régimen de cd |
|:--|:--|:--|
| Capacitor | cortocircuito | circuito abierto |
| Inductor | circuito abierto | cortocircuito |

Ideas que conviene retener:

- Un circuito con un solo elemento de almacenamiento, reducido a su equivalente de Thevenin, es un *RC* o un *RL* simple; todas sus variables cambian con la misma constante de tiempo.
- Primero se busca la variable que no salta (tensión del capacitor o corriente del inductor); las demás se deducen de ella y pueden saltar en la maniobra.
- La respuesta completa se puede partir en natural más forzada (por su origen) o en transitoria más permanente (por su duración); con fuentes de cd, la fórmula de los tres datos resuelve casi todos los problemas.
- $\tau$ se calcula con las fuentes independientes apagadas pero con las dependientes y los amplificadores en su lugar; una fuente dependiente puede alargar, acortar o incluso desestabilizar la respuesta.
- En el *RC*, más resistencia hace la respuesta más lenta; en el *RL*, más rápida.
- Cargar un capacitor a través de un resistor desde una fuente constante disipa en el resistor tanta energía como la que queda en el capacitor, cualquiera sea $R$.
- La componente de cd de una corriente de cortocircuito es la respuesta natural de la red *RL*; su constante de tiempo $X/(\omega R)$ fija el pico de la corriente y la asimetría que debe cortar el interruptor.

## Para practicar

Problemas del libro (pp. 301–312), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 7.2 Circuito *RC* sin fuente | [7.1](../respuestas/cap07-circuitos-de-primer-orden.md#p7-1), [7.4](../respuestas/cap07-circuitos-de-primer-orden.md#p7-4), [7.7](../respuestas/cap07-circuitos-de-primer-orden.md#p7-7), [7.10](../respuestas/cap07-circuitos-de-primer-orden.md#p7-10) | 7.1 a 7.10 |
| 7.3 Circuito *RL* sin fuente | [7.11](../respuestas/cap07-circuitos-de-primer-orden.md#p7-11), [7.14](../respuestas/cap07-circuitos-de-primer-orden.md#p7-14), [7.17](../respuestas/cap07-circuitos-de-primer-orden.md#p7-17), [7.21](../respuestas/cap07-circuitos-de-primer-orden.md#p7-21) | 7.11 a 7.23 |
| 7.4 Funciones singulares | [7.24](../respuestas/cap07-circuitos-de-primer-orden.md#p7-24), [7.26](../respuestas/cap07-circuitos-de-primer-orden.md#p7-26), [7.30](../respuestas/cap07-circuitos-de-primer-orden.md#p7-30), [7.35](../respuestas/cap07-circuitos-de-primer-orden.md#p7-35) | 7.24 a 7.38 |
| 7.5 Respuesta escalón de un circuito *RC* | [7.39](../respuestas/cap07-circuitos-de-primer-orden.md#p7-39), [7.42](../respuestas/cap07-circuitos-de-primer-orden.md#p7-42), [7.45](../respuestas/cap07-circuitos-de-primer-orden.md#p7-45), [7.49](../respuestas/cap07-circuitos-de-primer-orden.md#p7-49) | 7.39 a 7.50 |
| 7.6 Respuesta escalón de un circuito *RL* | [7.51](../respuestas/cap07-circuitos-de-primer-orden.md#p7-51), [7.53](../respuestas/cap07-circuitos-de-primer-orden.md#p7-53), [7.58](../respuestas/cap07-circuitos-de-primer-orden.md#p7-58), [7.61](../respuestas/cap07-circuitos-de-primer-orden.md#p7-61) | 7.51 a 7.65 |
| 7.7 Circuitos de primer orden con amplificadores operacionales | [7.66](../respuestas/cap07-circuitos-de-primer-orden.md#p7-66), [7.68](../respuestas/cap07-circuitos-de-primer-orden.md#p7-68), [7.71](../respuestas/cap07-circuitos-de-primer-orden.md#p7-71), [7.73](../respuestas/cap07-circuitos-de-primer-orden.md#p7-73) | 7.66 a 7.75 |
| 7.8 Análisis transitorio con *PSpice* | [7.76](../respuestas/cap07-circuitos-de-primer-orden.md#p7-76), [7.78](../respuestas/cap07-circuitos-de-primer-orden.md#p7-78), [7.80](../respuestas/cap07-circuitos-de-primer-orden.md#p7-80) | 7.76 a 7.81 |
| 7.9 Aplicaciones | [7.82](../respuestas/cap07-circuitos-de-primer-orden.md#p7-82), [7.84](../respuestas/cap07-circuitos-de-primer-orden.md#p7-84), [7.85](../respuestas/cap07-circuitos-de-primer-orden.md#p7-85), [7.87](../respuestas/cap07-circuitos-de-primer-orden.md#p7-87) | 7.82 a 7.87 |
| Problemas de mayor extensión | [7.88](../respuestas/cap07-circuitos-de-primer-orden.md#p7-88), [7.89](../respuestas/cap07-circuitos-de-primer-orden.md#p7-89) | 7.88 a 7.92 |

Los problemas 7.35 a 7.38 piden resolver directamente ecuaciones diferenciales de primer orden, y el 7.51, deducir la respuesta escalón con la LTK en lugar de usar la fórmula de los tres datos: son útiles para no depender del procedimiento.
El 7.85 completa el oscilador de relajación de la sección 7.9 con las tensiones de encendido y apagado de la lámpara, y el 7.87, con el resistor de descarga de la bobina de un motor de cd, es del mismo tipo que el ejemplo del resistor de descarga del banco de capacitores.
Los problemas de la sección 7.8 se pueden hacer con ngspice siguiendo el archivo del ejemplo 7.18; dos de ellos, el 7.76 y el 7.81, repiten con simulación los problemas 7.49 y 7.65.
Los problemas marcados con asterisco (7.50 y 7.57) son los de mayor dificultad.
Las preguntas de repaso de las pp. 300–301 sirven como autoevaluación rápida.
