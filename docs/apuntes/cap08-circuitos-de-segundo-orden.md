# Capítulo 8: Circuitos de segundo orden

El capítulo 7 resolvió los circuitos con un solo elemento de almacenamiento; éste agrega el segundo.
Cuando un circuito tiene un capacitor **y** un inductor (o dos elementos del mismo tipo que no se pueden reducir a uno), la ecuación que lo describe tiene una derivada segunda, y la respuesta a una maniobra deja de ser siempre una exponencial: puede ser una suma de dos exponenciales, o una **oscilación amortiguada**, una senoide de amplitud decreciente.
Dos números determinan cuál de las dos formas aparece: el **factor de amortiguamiento** $\alpha$, que fijan las resistencias, y la **frecuencia natural no amortiguada** $\omega_0 = 1/\sqrt{LC}$, que fijan los elementos de almacenamiento.
El capítulo los obtiene para los circuitos *RLC* en serie y en paralelo, primero sin fuente y después con una fuente de cd que se conecta bruscamente, y extiende el método a cualquier circuito de segundo orden, incluidos los que tienen amplificadores operacionales.
Cierra con la simulación con *PSpice*, la dualidad entre circuitos y dos aplicaciones.

En una red de potencia, las oscilaciones de este capítulo están en casi todas las maniobras.
La energía se intercambia entre la inductancia de la red y las capacidades de cables, barras y bancos de capacitores, y el resultado son corrientes y tensiones que oscilan a cientos o miles de hertz durante algunos milisegundos.
Al conectar un banco de capacitores circula una corriente de conexión varias veces mayor que la nominal; al conectar un segundo banco al lado de uno que ya está en servicio, la corriente puede llegar a decenas de kiloamperes; cuando un interruptor corta una falla, entre sus contactos aparece la **tensión transitoria de restablecimiento**, una oscilación que puede llegar casi al doble de la tensión de cresta de la red.
Los filtros *LC* de los convertidores electrónicos, que conectan baterías, parques solares y compensadores a la red, son también circuitos de segundo orden, y su amortiguamiento determina si una variación de carga produce una oscilación tolerable o no.
Los cuatro ejemplos originales de estos apuntes calculan esos cuatro casos con las fórmulas del capítulo.

## Objetivos

Al terminar el capítulo se puede:

- obtener los valores iniciales $x(0^+)$ y $dx(0^+)/dt$ y el valor final $x(\infty)$ de cualquier tensión o corriente de un circuito con dos elementos de almacenamiento;
- plantear la ecuación diferencial de segundo orden de un circuito *RLC* en serie o en paralelo, escribir su ecuación característica y calcular $\alpha$, $\omega_0$ y las frecuencias naturales $s_1$ y $s_2$;
- reconocer los casos sobreamortiguado, críticamente amortiguado y subamortiguado, y escribir la forma de la respuesta en cada uno;
- calcular la respuesta natural (sin fuente) y la respuesta escalón (con una fuente de cd) de los circuitos *RLC* en serie y en paralelo, imponiendo las dos condiciones iniciales;
- aplicar el procedimiento general de cuatro pasos a cualquier circuito de segundo orden, incluidos los que tienen dos inductores, dos capacitores o amplificadores operacionales;
- simular la respuesta con *PSpice* o ngspice y comparar con el cálculo a mano;
- construir el circuito dual de un circuito plano;
- estimar la corriente de conexión de un banco de capacitores, la tensión transitoria de restablecimiento de un interruptor y la respuesta de un filtro *LC* a un escalón de carga.

## 8.1 Introducción

Un circuito es de **segundo orden** cuando, después de eliminar todas las variables salvo una, queda una ecuación diferencial con derivada segunda.
Hace falta que haya dos elementos de almacenamiento que no se puedan combinar en uno solo.
El libro lo resume así: «Un circuito de segundo orden se caracteriza por una ecuación diferencial de segundo orden» (p. 314).

La figura 8.1 muestra los cuatro tipos habituales:

![Figura 8.1: a) fuente vs con R, L y C en serie; b) fuente de corriente is con R, C y L en paralelo; c) fuente vs con R1, L1 en derivación, R2 y L2 en derivación; d) fuente de corriente is con C1 en paralelo, R en serie y C2 en derivación.](img/cap08/fig-8-01.png)

- a) el *RLC* en serie;
- b) el *RLC* en paralelo;
- c) un circuito con dos inductores separados por un resistor;
- d) un circuito con dos capacitores separados por un resistor.

Los casos c) y d) muestran que no hace falta tener elementos de tipos distintos: dos inductores son de segundo orden si un resistor impide combinarlos en uno equivalente.
Sí cambia el comportamiento posible de la respuesta: en un circuito pasivo con un solo tipo de elemento la energía no tiene con qué intercambiarse y la respuesta **no puede oscilar**; las oscilaciones necesitan un capacitor y un inductor (o un elemento activo, como se ve en la sección 8.8).

El orden del capítulo repite el del capítulo 7, con un paso previo:

```mermaid
flowchart LR
    A["8.2 Valores iniciales y finales<br/>x(0), dx(0)/dt, x(∞)"] --> B["8.3 RLC serie sin fuente"]
    A --> C["8.4 RLC paralelo sin fuente"]
    B --> D["8.5 Escalón en RLC serie"]
    C --> E["8.6 Escalón en RLC paralelo"]
    D --> F["8.7 Circuitos generales<br/>(cuatro pasos)"]
    E --> F
    F --> G["8.8 Con amplificadores operacionales"]
    F --> H["8.9 PSpice"]
    B -. "8.10 dualidad" .- C
```

Igual que en el capítulo 7, las fuentes son de cd; las senoidales se tratan en el capítulo 9.
Los circuitos resonantes y los filtros, que son la aplicación más importante de los circuitos *RLC*, se estudian en el capítulo 14.

*Libro: sección 8.1, figura 8.1, p. 314.*

## 8.2 Determinación de valores iniciales y finales

### Por qué hacen falta dos datos iniciales

Una ecuación de primer orden queda resuelta con un valor inicial; una de segundo orden tiene dos constantes de integración y necesita dos: el valor de la variable y el de su derivada en $t = 0^+$.
Con el valor final, son los tres números que hay que obtener antes de resolver cualquier problema del capítulo:

$$
x(0^+), \qquad \frac{dx(0^+)}{dt}, \qquad x(\infty)
$$

Salvo aviso, en el capítulo $v$ es la tensión del capacitor e $i$ la corriente del inductor, las dos con la convención pasiva de signos.
Antes de calcular, conviene verificar la polaridad con que el problema define $v$ y el sentido de $i$: muchos errores de signo en la derivada inicial provienen de ahí.

### Lo que no puede saltar

Como en el capítulo 7, las variables de estado son continuas en la maniobra:

$$
v(0^+) = v(0^-)
\tag{8.1a}
$$

$$
i(0^+) = i(0^-)
\tag{8.1b}
$$

donde $0^-$ es el instante inmediatamente anterior a la maniobra y $0^+$ el inmediatamente posterior.
Las demás variables (corrientes de resistores y capacitores, tensiones de resistores e inductores) **sí** pueden saltar, y hay que calcularlas en $0^+$ con el circuito posterior a la maniobra.

### Las derivadas iniciales

La derivada de la tensión del capacitor y la de la corriente del inductor se obtienen de sus propias ecuaciones:

$$
\frac{dv(0^+)}{dt} = \frac{i_C(0^+)}{C},
\qquad
\frac{di(0^+)}{dt} = \frac{v_L(0^+)}{L}
$$

de modo que el problema se reduce a hallar la **corriente del capacitor** y la **tensión del inductor** en $0^+$.
Para eso se dibuja el circuito en $t = 0^+$ con el capacitor reemplazado por una fuente de tensión $v(0^+)$ y el inductor por una fuente de corriente $i(0^+)$, y se lo resuelve como un circuito resistivo.

Para la derivada de cualquier otra variable (la tensión de un resistor, por ejemplo) se derivan respecto del tiempo las ecuaciones de LCK y LTK que la relacionan con $v$ e $i$ y se evalúan en $0^+$.
Las fuentes de cd tienen derivada nula para $t > 0$.

El método usa tres circuitos resistivos, uno por instante, y en cada uno los elementos de almacenamiento se reemplazan por un modelo distinto:

| Instante | Capacitor | Inductor | Lo que se obtiene |
|:--|:--|:--|:--|
| $t = 0^-$ (régimen de cd anterior) | circuito abierto | cortocircuito | $v(0^-)$ e $i(0^-)$ |
| $t = 0^+$ (circuito posterior) | fuente de tensión $v(0^+)$ | fuente de corriente $i(0^+)$ | $i_C(0^+)$, $v_L(0^+)$ y las variables que saltan |
| $t \to \infty$ (régimen de cd posterior) | circuito abierto | cortocircuito | $x(\infty)$ |

Los modelos de la primera y la tercera fila se obtienen de las ecuaciones de los elementos con las derivadas anuladas: en régimen de cd nada cambia, de modo que $i_C = C\,dv/dt = 0$ y $v_L = L\,di/dt = 0$.
Por la misma razón, todas las derivadas valen cero en $0^-$; las de $0^+$ pueden no ser nulas porque la maniobra cambió el circuito.
Los modelos de la segunda fila expresan la continuidad: durante el instante de la maniobra el capacitor mantiene su tensión, cualquiera sea la corriente que se le pida, y el inductor mantiene su corriente, cualquiera sea la tensión que resulte.
El error más frecuente es usar en $0^+$ los modelos de régimen (capacitor abierto, inductor en cortocircuito): con ellos se obtendría siempre $i_C(0^+) = 0$ y $v_L(0^+) = 0$, es decir, derivadas iniciales nulas.

```mermaid
flowchart TD
    A["Circuito para t < 0 en régimen de cd<br/>C abierto, L en cortocircuito"] --> B["v(0−), i(0−)"]
    B --> C["Continuidad: v(0+) = v(0−), i(0+) = i(0−)"]
    C --> D["Circuito en t = 0+<br/>C → fuente de tensión v(0+)<br/>L → fuente de corriente i(0+)"]
    D --> E["i_C(0+) y v_L(0+)<br/>(y las variables que saltan)"]
    E --> F["dv(0+)/dt = i_C(0+)/C<br/>di(0+)/dt = v_L(0+)/L"]
    G["Circuito para t → ∞ en régimen de cd<br/>C abierto, L en cortocircuito"] --> H["x(∞)"]
```

### Ejemplo 8.1 del libro: valores iniciales y finales

En el circuito de la figura 8.2 (pp. 315–316), una fuente de 12 V alimenta por un resistor de 4 Ω un inductor de 0.25 H; del otro extremo del inductor van a tierra un resistor de 2 Ω, en serie con un interruptor, y un capacitor de 0.1 F.
El interruptor estuvo cerrado mucho tiempo y se abre en $t = 0$.
Se piden $i$ y $v$ en $0^+$, sus derivadas en $0^+$ y sus valores finales.

![Figura 8.2: fuente de 12 V con el + arriba; en la rama superior, el resistor de 4 Ω y el inductor de 0.25 H, con la corriente i hacia la derecha; después, a tierra, el resistor de 2 Ω en serie con un interruptor que se abre en t = 0, y a la derecha el capacitor de 0.1 F con la tensión v positiva arriba.](img/cap08/fig-8-02.png)

*Planteo.*
Se resuelven los tres circuitos resistivos de la tabla anterior.
En $0^-$ el interruptor está cerrado y el circuito en régimen: el inductor es un cortocircuito y el capacitor, un circuito abierto en paralelo con el resistor de 2 Ω.
En $0^+$ el interruptor está abierto, el resistor de 2 Ω quedó desconectado y el inductor y el capacitor están en serie; el inductor se trata como una fuente de corriente $i(0^+)$ y el capacitor como una fuente de tensión $v(0^+)$.
Para $t \to \infty$ el interruptor sigue abierto y el circuito vuelve al régimen de cd.

*Ecuaciones.*
En $0^-$ la fuente alimenta los dos resistores en serie, y el capacitor tiene la tensión del de 2 Ω:

$$
i(0^-) = \frac{12}{4 + 2},
\qquad
v(0^-) = 2\,i(0^-)
$$

En $0^+$ la corriente del inductor no tiene otro camino que el capacitor, y la LTK del único lazo relaciona las tres tensiones:

$$
i_C(0^+) = i(0^+),
\qquad
12 = 4\,i(0^+) + v_L(0^+) + v(0^+)
$$

*Solución.*
Antes de la maniobra, $i(0^-) = 2\,\text{A}$ y $v(0^-) = 4\,\text{V}$, y por continuidad

$$
i(0^+) = 2\,\text{A},
\qquad
v(0^+) = 4\,\text{V}
$$

La corriente del capacitor en $0^+$ es de 2 A, y la tensión del inductor es $v_L(0^+) = 12 - 4 \cdot 2 - 4 = 0$:

$$
\frac{dv(0^+)}{dt} = \frac{2}{0.1} = 20\,\text{V/s},
\qquad
\frac{di(0^+)}{dt} = \frac{0}{0.25} = 0
$$

Al final el capacitor abierto interrumpe la corriente; sin corriente no hay caída en el resistor de 4 Ω ni en el inductor, y el capacitor queda a la tensión de la fuente:

$$
i(\infty) = 0,
\qquad
v(\infty) = 12\,\text{V}
$$

*Verificación.*
Con el interruptor abierto el circuito es un *RLC* en serie con fuente, que se resuelve con las fórmulas de la sección 8.5; se adelantan aquí sólo como comprobación.
Con $R = 4\,\Omega$, $L = 0.25\,\text{H}$ y $C = 0.1\,\text{F}$ es $\alpha = 8\,\text{s}^{-1}$ y $\omega_0^2 = 40$, las raíces son $-8 \pm \sqrt{24}$, es decir $-3.1010$ y $-12.8990$, y las dos condiciones iniciales dan

$$
v(t) = 12 - 8.4907\,e^{-3.1010t} + 0.4907\,e^{-12.8990t}\,\text{V},
\qquad
i(t) = C\,\frac{dv}{dt} = 2.6330\,e^{-3.1010t} - 0.6330\,e^{-12.8990t}\,\text{A}
$$

En $t = 0$ resulta $v = 12 - 8.4907 + 0.4907 = 4\,\text{V}$ e $i = 2.6330 - 0.6330 = 2\,\text{A}$; la derivada de $i$ es $-3.1010 \cdot 2.6330 + 12.8990 \cdot 0.6330 = -8.165 + 8.165 = 0$; y para $t \to \infty$ quedan 12 V y 0 A.
La integración numérica de las ecuaciones del lazo da $v(0.1\,\text{s}) = 5.908\,\text{V}$, el valor de la fórmula.

*Interpretación.*
Que $di(0^+)/dt$ sea nula no significa que la corriente se mantenga en 2 A: sólo indica que parte con tangente horizontal, y después decrece hasta cero.
La tensión, en cambio, parte con pendiente positiva y sube de 4 V a 12 V sin sobrepasarlos: el circuito es sobreamortiguado y el término lento, de coeficiente negativo, es siempre mayor que el rápido.

??? example "Código del ejemplo 8.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_1.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_1.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_1.m"
        ```

#### Problema de práctica 8.1: el resistor que se pone en cortocircuito

En el circuito de la figura 8.4 una fuente de 24 V alimenta, a través de un inductor de 0.4 H, un resistor de 10 Ω que llega al nodo superior del resistor de 2 Ω y del capacitor de 1/20 F, en paralelo; un interruptor conectado en paralelo con el resistor de 10 Ω, abierto durante mucho tiempo, se cierra en $t = 0$.
Se piden $i$ y $v$ en $0^+$, sus derivadas en $0^+$ y sus valores finales (p. 316).
Respuesta del libro: a) 2 A, 4 V; b) 50 A/s, 0 V/s; c) 12 A, 24 V.

![Circuito del problema de práctica 8.1: fuente de 24 V a la derecha con el + arriba; el inductor de 0.4 H, con la corriente i hacia la izquierda, y el resistor de 10 Ω en la rama superior; un interruptor que se cierra en t = 0 en paralelo con el resistor de 10 Ω; a la izquierda, el capacitor de 1/20 F, con v positiva arriba, y el resistor de 2 Ω, en paralelo a tierra.](img/cap08/fig-8-04.png)

*Planteo.*
Se resuelven los tres circuitos resistivos de la sección 8.2.
En $0^-$ el interruptor está abierto y el circuito en régimen: el inductor es un cortocircuito, el capacitor un circuito abierto, y la fuente alimenta los resistores de 10 Ω y 2 Ω en serie.
En $0^+$ el interruptor anula el resistor de 10 Ω; el inductor se trata como una fuente de corriente $i(0^+)$ y el capacitor como una fuente de tensión $v(0^+)$.
Para $t \to \infty$ el circuito vuelve al régimen de cd con el interruptor cerrado.

*Ecuaciones.*
En $0^-$, con el capacitor a la tensión del resistor de 2 Ω:

$$
i(0^-) = \frac{24}{10 + 2},
\qquad
v(0^-) = 2\,i(0^-)
$$

En $0^+$, la LCK del nodo superior reparte la corriente del inductor entre el resistor de 2 Ω y el capacitor, y la LTK del lazo de la fuente, sin el resistor de 10 Ω, da la tensión del inductor:

$$
i_C(0^+) = i(0^+) - \frac{v(0^+)}{2},
\qquad
v_L(0^+) = 24 - v(0^+)
$$

*Solución.*
Antes de la maniobra $i(0^-) = 2\,\text{A}$ y $v(0^-) = 4\,\text{V}$, que se mantienen en $0^+$.
En $0^+$ la corriente del capacitor es $2 - 4/2 = 0$ y la tensión del inductor, $24 - 4 = 20\,\text{V}$:

$$
\frac{dv(0^+)}{dt} = \frac{0}{1/20} = 0,
\qquad
\frac{di(0^+)}{dt} = \frac{20}{0.4} = 50\,\text{A/s}
$$

Al final el inductor es un cortocircuito, el capacitor queda a la tensión de la fuente y toda la corriente pasa por el resistor de 2 Ω:

$$
i(\infty) = \frac{24}{2} = 12\,\text{A},
\qquad
v(\infty) = 24\,\text{V}
$$

*Verificación.*
Para $t > 0$, la LCK $i = v/2 + \tfrac{1}{20}\,dv/dt$ y la LTK $24 = 0.4\,di/dt + v$ dan $v'' + 10v' + 50v = 1200$: $\alpha = 5\,\text{s}^{-1}$ y $\omega_0 = \sqrt{50} = 7.0711\,\text{rad/s}$, un caso subamortiguado con $\omega_d = 5\,\text{rad/s}$.
Con $v(0) = 4\,\text{V}$ y $dv(0)/dt = 0$ resulta

$$
v(t) = 24 - 20\,e^{-5t}\left(\cos 5t + \text{sen}\,5t\right)\,\text{V},
\qquad
i(t) = \frac{v}{2} + \frac{1}{20}\,\frac{dv}{dt} = 12 - 10\,e^{-5t}\cos 5t\,\text{A}
$$

La corriente parte de $12 - 10 = 2\,\text{A}$ con pendiente $-10 \cdot (-5) = 50\,\text{A/s}$, y la tensión parte de 4 V con pendiente nula, los valores de los incisos a) y b).
Un análisis `.tran` en ngspice da $i(0^+) = 2\,\text{A}$, $v(0^+) = 4\,\text{V}$, $v(0.2\,\text{s}) = 13.8335\,\text{V}$ (la fórmula da 13.8335 V) y, a los 4 s, 12 A y 24 V.

??? example "Código del problema de práctica 8.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_1.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_1.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_1.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_1.m"
        ```

### Ejemplo 8.2 del libro: tres variables y sus derivadas

En el circuito de la figura 8.5 (pp. 317–319), una fuente $3u(t)$ A entra al nodo *a*, donde hay un resistor de 2 Ω a tierra (tensión $v_R$); un resistor de 4 Ω une *a* con el nodo *b*, y de *b* a tierra hay una rama con el capacitor de 1/2 F en serie con una fuente de 20 V y otra con el inductor de 0.6 H.
Se piden $i_L$, $v_C$ y $v_R$ en $0^+$, sus derivadas en $0^+$ y sus valores finales.

![Figura 8.5: fuente de corriente 3u(t) A hacia arriba; resistor de 2 Ω con tensión vR; resistor de 4 Ω en la rama superior; capacitor de 1/2 F con vC positiva arriba, en serie con una fuente de 20 V con el más arriba; inductor de 0.6 H con iL hacia abajo.](img/cap08/fig-8-05.png)

*Antes de la maniobra.*
Para $t < 0$ la fuente de corriente vale cero (es un circuito abierto).
En régimen de cd el inductor pone el nodo *b* a tierra, de modo que no circula corriente por los resistores y la tensión del capacitor compensa a la fuente de 20 V:

$$
i_L(0^-) = 0, \qquad v_R(0^-) = 0, \qquad v_C(0^-) = -20\,\text{V}
$$

*En $t = 0^+$.*
La continuidad da $i_L(0^+) = 0$ y $v_C(0^+) = -20\,\text{V}$.
La tensión del nodo *b* es la del capacitor más la de la fuente, $v_b = v_C + 20 = 0$: el nodo *b* sigue a 0 V aunque el inductor ya no lo fije.
Entonces los 3 A se reparten entre el resistor de 2 Ω y el de 4 Ω (que termina en 0 V), como en un divisor de corriente:

$$
v_R(0^+) = 3 \cdot (2 \parallel 4) = 3 \cdot \tfrac{4}{3} = 4\,\text{V},
\qquad
i_{4\Omega}(0^+) = \frac{4 - 0}{4} = 1\,\text{A}
$$

La tensión $v_R$ salta de 0 a 4 V; la corriente que llega a *b* (1 A) no puede ir al inductor, que todavía conduce 0 A, y entra íntegramente al capacitor.

*Derivadas.*
Con $v_L(0^+) = v_b(0^+) = 0$ y $i_C(0^+) = 1\,\text{A}$:

$$
\frac{di_L(0^+)}{dt} = \frac{0}{0.6} = 0,
\qquad
\frac{dv_C(0^+)}{dt} = \frac{1}{1/2} = 2\,\text{V/s}
$$

Para $v_R$ conviene escribir la LCK del nodo *a* con $v_b$ cualquiera, $3 = v_R/2 + (v_R - v_b)/4$, que da $v_R = 4 + v_b/3$.
Como $v_b = v_C + 20$ y la fuente de 20 V es constante,

$$
\frac{dv_R(0^+)}{dt} = \frac{1}{3}\,\frac{dv_C(0^+)}{dt} = \frac{2}{3}\,\text{V/s}
$$

El libro llega al mismo valor derivando una LCK y una LTK y resolviendo el sistema; la relación $v_R = 4 + v_b/3$ lo da en un solo paso.
La corriente del resistor de 2 Ω cambia a razón de $\tfrac{1}{2} \cdot \tfrac{2}{3} = \tfrac{1}{3}\,\text{A/s}$.

!!! warning "Errata del libro"
    Ejemplo 8.2, p. 319, dice «$v_R = 5i_R$» y obtiene $di_R(0^+)/dt = \tfrac{1}{5} \cdot \tfrac{2}{3} = \tfrac{2}{15}\,\text{A/s}$; debe decir $v_R = 2i_R$ y $\tfrac{1}{2} \cdot \tfrac{2}{3} = \tfrac{1}{3}\,\text{A/s}$, porque $v_R$ es la tensión del resistor de 2 Ω (figura 8.5).

Es un cálculo adicional, al final del inciso b): el ejemplo no pide esa derivada.

*Valores finales.*
Con el inductor otra vez en cortocircuito, $v_b = 0$ y el capacitor vuelve a $-20\,\text{V}$; el divisor de corriente da $i_L(\infty) = 3 \cdot 2/6 = 1\,\text{A}$ y $v_R(\infty) = 2 \cdot 2 = 4\,\text{V}$.

*Verificación.*
Integrando numéricamente las ecuaciones de estado ($C\,dv_C/dt = (v_R - v_b)/4 - i_L$, $L\,di_L/dt = v_b$) se obtienen las mismas pendientes en $0^+$ y los mismos valores finales.
Un análisis `.tran` en ngspice da, 1 ms después de la maniobra, $v_C = -19.998\,\text{V}$ (subió 2.0 mV, pendiente 2 V/s), $v_R = 4.000667\,\text{V}$ (pendiente 2/3 V/s) e $i_L = 1.67\,\mu\text{A}$, que crece con $t^2$ porque su derivada inicial es nula.
Los autovalores de las ecuaciones de estado son $-0.167 \pm j1.818$: el circuito es subamortiguado, de modo que $v_R$ parte de 4 V, se aleja y vuelve a 4 V oscilando.

*Interpretación.*
$v_R(0^+) = v_R(\infty) = 4\,\text{V}$ no significa que $v_R$ permanezca constante: su derivada inicial no es cero.
Por eso en un circuito de segundo orden no basta el valor inicial: dos respuestas que parten del mismo punto pueden evolucionar en sentidos distintos.

??? example "Código del ejemplo 8.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_2.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_2.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_2.m"
        ```

#### Problema de práctica 8.2: tres variables con dos fuentes de corriente

En el circuito de la figura 8.7 una fuente $2u(t)$ A entra al nodo *a*, del que va a tierra el capacitor de 1/5 F (tensión $v_C$); un resistor de 5 Ω (tensión $v_R$, corriente $i_R$ de *a* hacia *b*) une *a* con el nodo *b*, del que van a tierra el inductor de 2 H (corriente $i_L$ hacia abajo) y una fuente de 3 A que saca corriente del nodo.
Se piden $i_L$, $v_C$ y $v_R$ en $0^+$, sus derivadas en $0^+$ y sus valores finales (p. 319).
Respuesta del libro: a) −3 A, 0, 0; b) 0, 10 V/s, 0; c) −1 A, 10 V, 10 V.

![Circuito del problema de práctica 8.2: fuente de corriente 2u(t) A hacia arriba en el nodo a; el capacitor de 1/5 F, con vC positiva arriba y la corriente iC hacia abajo; el resistor de 5 Ω en la rama superior, con vR positiva a la izquierda y la corriente iR hacia la derecha; en el nodo b, el inductor de 2 H, con vL positiva arriba y la corriente iL hacia abajo, y una fuente de corriente de 3 A hacia abajo.](img/cap08/fig-8-07.png)

*Planteo.*
Para $t < 0$ la fuente $2u(t)$ vale cero y es un circuito abierto, y la de 3 A sigue conectada; en régimen el inductor es un cortocircuito y el capacitor un circuito abierto.
En $0^+$ el inductor se trata como una fuente de corriente $i_L(0^+)$ y el capacitor como una fuente de tensión $v_C(0^+)$.
Con las dos fuentes apagadas (abiertas), el capacitor, el resistor y el inductor forman un solo lazo: un *RLC* en serie.

*Ecuaciones.*
Las LCK de los nodos *a* y *b* y la tensión del resistor son

$$
2u(t) = C\,\frac{dv_C}{dt} + i_R,
\qquad
i_R = i_L + 3,
\qquad
v_R = 5\,i_R
$$

y la tensión del inductor es la del nodo *b*, $v_L = v_C - v_R$.

*Solución.*
En $0^-$ el inductor pone el nodo *b* a tierra y entrega los 3 A que saca la fuente, de modo que $i_L(0^-) = -3\,\text{A}$; el resistor no lleva corriente, $v_R(0^-) = 0$, y el nodo *a* queda a 0 V, $v_C(0^-) = 0$.
En $0^+$ la continuidad da $i_L(0^+) = -3\,\text{A}$ y $v_C(0^+) = 0$; la LCK de *b* da $i_R(0^+) = -3 + 3 = 0$, de modo que $v_R(0^+) = 0$, y la corriente de 2 A entra íntegramente al capacitor.
Con $v_L(0^+) = 0 - 0 = 0$:

$$
\frac{di_L(0^+)}{dt} = \frac{0}{2} = 0,
\qquad
\frac{dv_C(0^+)}{dt} = \frac{2}{1/5} = 10\,\text{V/s},
\qquad
\frac{dv_R(0^+)}{dt} = 5\,\frac{di_L(0^+)}{dt} = 0
$$

La última se obtiene al derivar $v_R = 5(i_L + 3)$, con la fuente de 3 A constante.
Al final el inductor vuelve a poner *b* a tierra, el capacitor está abierto y los 2 A recorren el resistor:

$$
i_R(\infty) = 2\,\text{A},
\qquad
i_L(\infty) = 2 - 3 = -1\,\text{A},
\qquad
v_R(\infty) = v_C(\infty) = 5 \cdot 2 = 10\,\text{V}
$$

*Verificación.*
El lazo serie con las fuentes apagadas tiene $\alpha = 5/(2 \cdot 2) = 1.25\,\text{s}^{-1}$ y $\omega_0 = 1/\sqrt{2 \cdot 0.2} = 1.5811\,\text{rad/s}$: subamortiguado, con $\omega_d = 0.96825\,\text{rad/s}$.
Con $v_C(0) = 0$, $dv_C(0)/dt = 10\,\text{V/s}$ y $v_C(\infty) = 10\,\text{V}$ resulta $v_C = 10 - e^{-1.25t}(10\cos 0.96825t + 2.5820\,\text{sen}\,0.96825t)$ V, que vale 7.7668 V en $t = 1\,\text{s}$.
Un análisis `.tran` en ngspice da $i_L(0^+) = -3\,\text{A}$, $v_C(1\,\text{s}) = 7.76677\,\text{V}$ y, a los 30 s, $i_L = -1\,\text{A}$, $v_C = 10\,\text{V}$ y $v_R = 10\,\text{V}$.

??? example "Código del problema de práctica 8.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_2.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_2.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_2.m"
        ```

*Libro: sección 8.2, ecuaciones (8.1a) y (8.1b), figuras 8.2–8.7, ejemplos 8.1 y 8.2, pp. 314–319.*

## 8.3 Circuito RLC en serie sin fuente

### La ecuación

En la figura 8.8, un resistor, un inductor y un capacitor forman un solo lazo, sin fuentes.
El circuito parte con la energía que almacenan el capacitor, cargado a $V_0$, y el inductor, que conduce $I_0$:

$$
v(0) = \frac{1}{C}\int_{-\infty}^{0} i\,dt = V_0
\tag{8.2a}
$$

$$
i(0) = I_0
\tag{8.2b}
$$

![Figura 8.8: lazo único con R y L en la rama superior y C a la derecha; la corriente I0 del inductor va hacia la derecha, la corriente de lazo i gira en sentido horario y V0 tiene el más arriba del capacitor.](img/cap08/fig-8-08.png)

La variable que conviene buscar es la corriente $i$ del lazo, que es la del inductor y no puede saltar.
Recorriendo el lazo con la LTK,

$$
Ri + L\,\frac{di}{dt} + \frac{1}{C}\int_{-\infty}^{t} i\,dt = 0
\tag{8.3}
$$

y derivando una vez para eliminar la integral y dividiendo por $L$,

$$
\frac{d^2 i}{dt^2} + \frac{R}{L}\,\frac{di}{dt} + \frac{i}{LC} = 0
\tag{8.4}
$$

La segunda condición inicial se obtiene al evaluar (8.3) en $t = 0$, donde la integral vale $V_0$:

$$
\frac{di(0)}{dt} = -\frac{1}{L}\,(RI_0 + V_0)
\tag{8.5}
$$

Hay que tener presente cómo están definidas las polaridades: (8.5) supone el $V_0$ de la figura 8.8, con el más del capacitor del lado hacia el que va $i$.
Si el capacitor está cargado con la polaridad opuesta respecto de la corriente elegida, $V_0$ entra con el signo cambiado; es más seguro escribir la LTK del lazo en $t = 0^+$ cada vez que usar la fórmula.

### La ecuación característica

Como en el capítulo 7, se prueba una exponencial:

$$
i = Ae^{st}
\tag{8.6}
$$

Al reemplazar en (8.4) cada derivada multiplica por $s$:

$$
Ae^{st}\left(s^2 + \frac{R}{L}\,s + \frac{1}{LC}\right) = 0
\tag{8.7}
$$

La exponencial no se anula, y $A = 0$ sería la solución trivial, así que lo que se anula es el paréntesis:

$$
s^2 + \frac{R}{L}\,s + \frac{1}{LC} = 0
\tag{8.8}
$$

Es la **ecuación característica** del circuito: sus raíces determinan el carácter de la respuesta.
Con la fórmula de la ecuación cuadrática,

$$
s_1 = -\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 - \frac{1}{LC}}
\tag{8.9a}
$$

$$
s_2 = -\frac{R}{2L} - \sqrt{\left(\frac{R}{2L}\right)^2 - \frac{1}{LC}}
\tag{8.9b}
$$

que se escriben de forma más compacta como

$$
s_1 = -\alpha + \sqrt{\alpha^2 - \omega_0^2},
\qquad
s_2 = -\alpha - \sqrt{\alpha^2 - \omega_0^2}
\tag{8.10}
$$

con

$$
\alpha = \frac{R}{2L},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}}
\tag{8.11}
$$

La ecuación característica queda entonces

$$
s^2 + 2\alpha s + \omega_0^2 = 0
\tag{8.8a}
$$

Los nombres, que se usan en el resto del libro:

| Símbolo | Nombre | Unidad |
|:--|:--|:--|
| $s_1$, $s_2$ | frecuencias naturales | Np/s (nepers por segundo) |
| $\omega_0$ | frecuencia natural no amortiguada (o frecuencia resonante) | rad/s |
| $\alpha$ | factor de amortiguamiento (o frecuencia neperiana) | Np/s |
| $\zeta = \alpha/\omega_0$ | razón de amortiguamiento | adimensional |

El neper es adimensional, como el radián; el nombre sólo recuerda que la cantidad está en un exponente real.
La forma (8.8a) es la que conviene memorizar: el coeficiente de $s$ es $2\alpha$ y el término independiente es $\omega_0^2$, cualquiera sea el circuito.

### Tres casos

Las dos raíces dan dos soluciones, $i_1 = A_1e^{s_1t}$ e $i_2 = A_2e^{s_2t}$:

$$
i_1 = A_1 e^{s_1 t},
\qquad
i_2 = A_2 e^{s_2 t}
\tag{8.12}
$$

y como (8.4) es lineal, su suma también es solución.
Es la solución general, con las dos constantes que fijan $i(0)$ y $di(0)/dt$:

$$
i(t) = A_1 e^{s_1 t} + A_2 e^{s_2 t}
\tag{8.13}
$$

El comportamiento de la respuesta depende del signo de lo que está bajo la raíz en (8.10):

| Caso | Condición | Raíces | Forma de la respuesta |
|:--|:--|:--|:--|
| Sobreamortiguado | $\alpha > \omega_0$, es decir $C > 4L/R^2$ | reales, distintas, negativas | $A_1e^{s_1t} + A_2e^{s_2t}$ |
| Críticamente amortiguado | $\alpha = \omega_0$, es decir $C = 4L/R^2$ | reales e iguales, $s = -\alpha$ | $(A_2 + A_1t)\,e^{-\alpha t}$ |
| Subamortiguado | $\alpha < \omega_0$, es decir $C < 4L/R^2$ | complejas conjugadas, $-\alpha \pm j\omega_d$ | $e^{-\alpha t}(B_1\cos\omega_d t + B_2\,\text{sen}\,\omega_d t)$ |

**Caso sobreamortiguado.**
Las dos raíces son reales y negativas, y la respuesta es la suma de dos exponenciales decrecientes:

$$
i(t) = A_1 e^{s_1 t} + A_2 e^{s_2 t}
\tag{8.14}
$$

La raíz más cercana a cero ($s_1$) es la lenta y domina al final; la otra se extingue rápidamente.

**Caso críticamente amortiguado.**
Las raíces coinciden,

$$
s_1 = s_2 = -\alpha = -\frac{R}{2L}
\tag{8.15}
$$

y (8.13) se reduce a una sola exponencial $A_3e^{-\alpha t}$, con una constante: no basta para cumplir dos condiciones iniciales.
Falta una segunda solución, que se encuentra así: con $\alpha = \omega_0$, (8.4) es $i'' + 2\alpha i' + \alpha^2 i = 0$, que se puede agrupar como

$$
\frac{d}{dt}\left(\frac{di}{dt} + \alpha i\right) + \alpha\left(\frac{di}{dt} + \alpha i\right) = 0
\tag{8.16}
$$

Llamando

$$
f = \frac{di}{dt} + \alpha i
\tag{8.17}
$$

(8.16) es $df/dt + \alpha f = 0$, una ecuación de primer orden con solución $f = A_1e^{-\alpha t}$.
Queda $di/dt + \alpha i = A_1e^{-\alpha t}$, que multiplicada por $e^{\alpha t}$ es

$$
e^{\alpha t}\,\frac{di}{dt} + e^{\alpha t}\,\alpha i = A_1
\tag{8.18}
$$

El primer miembro es la derivada de un producto:

$$
\frac{d}{dt}\left(e^{\alpha t} i\right) = A_1
\tag{8.19}
$$

e integrando, $e^{\alpha t}i = A_1t + A_2$:

$$
i = (A_1 t + A_2)\,e^{-\alpha t}
\tag{8.20}
$$

$$
i(t) = (A_2 + A_1 t)\,e^{-\alpha t}
\tag{8.21}
$$

La segunda solución es la exponencial multiplicada por $t$.
Por ejemplo, $te^{-\alpha t}$ parte de cero, llega a su máximo $e^{-1}/\alpha$ en $t = 1/\alpha$ y decae.

**Caso subamortiguado.**
Bajo la raíz queda un número negativo, y las raíces son complejas:

$$
s_1 = -\alpha + \sqrt{-(\omega_0^2 - \alpha^2)} = -\alpha + j\omega_d
\tag{8.22a}
$$

$$
s_2 = -\alpha - \sqrt{-(\omega_0^2 - \alpha^2)} = -\alpha - j\omega_d
\tag{8.22b}
$$

donde $j = \sqrt{-1}$ y $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$ es la **frecuencia natural amortiguada**.
La respuesta (8.13) queda

$$
i(t) = A_1 e^{-(\alpha - j\omega_d)t} + A_2 e^{-(\alpha + j\omega_d)t} = e^{-\alpha t}\left(A_1 e^{j\omega_d t} + A_2 e^{-j\omega_d t}\right)
\tag{8.23}
$$

y con las identidades de Euler,

$$
e^{j\theta} = \cos\theta + j\,\text{sen}\,\theta,
\qquad
e^{-j\theta} = \cos\theta - j\,\text{sen}\,\theta
\tag{8.24}
$$

$$
i(t) = e^{-\alpha t}\left[(A_1 + A_2)\cos\omega_d t + j(A_1 - A_2)\,\text{sen}\,\omega_d t\right]
\tag{8.25}
$$

Llamando $B_1 = A_1 + A_2$ y $B_2 = j(A_1 - A_2)$, que son reales porque $A_1$ y $A_2$ son complejos conjugados cuando $i$ es real,

$$
i(t) = e^{-\alpha t}\left(B_1\cos\omega_d t + B_2\,\text{sen}\,\omega_d t\right)
\tag{8.26}
$$

Es una senoide de frecuencia $\omega_d$ (período $T = 2\pi/\omega_d$) dentro de una envolvente exponencial con constante de tiempo $1/\alpha$.
La figura 8.9 del libro dibuja las tres formas, todas con $i(0) = 0$.

!!! tip "Cómo se imponen las condiciones iniciales"
    En los tres casos el procedimiento es el mismo: se escribe la forma general, se la evalúa en $t = 0$ (primera ecuación) y se evalúa su derivada en $t = 0$ (segunda ecuación).
    En el caso subamortiguado resulta directamente $B_1 = i(0)$ y $-\alpha B_1 + \omega_d B_2 = di(0)/dt$.
    En el críticamente amortiguado, $A_2 = i(0)$ y $-\alpha A_2 + A_1 = di(0)/dt$.

Una vez conocida $i(t)$, las demás variables se obtienen de ella: $v_R = Ri$, $v_L = L\,di/dt$ y $v_C = -v_R - v_L$.

### Resistencia crítica y constantes de cada caso

**Resistencia crítica.**
La frontera entre los casos, $\alpha = \omega_0$, se puede escribir como una condición sobre el resistor.
Igualando $R/(2L) = 1/\sqrt{LC}$ y despejando $R$,

$$
R_c = 2\sqrt{\frac{L}{C}},
\qquad
\zeta = \frac{\alpha}{\omega_0} = \frac{R}{R_c}
$$

Con $R > R_c$ el circuito serie es sobreamortiguado y con $R < R_c$, subamortiguado.
Las condiciones $C > 4L/R^2$, $C = 4L/R^2$ y $C < 4L/R^2$ de la tabla son la misma desigualdad despejada para $C$.
En el circuito del ejemplo 8.4, con 0.5 H y 0.02 F, $R_c = 2\sqrt{25} = 10\,\Omega$: los 9 Ω del lazo dan $\zeta = 0.9$.

**Constantes.**
Sean $I_0 = i(0)$ y $D_0 = di(0)/dt$ los dos datos iniciales.
En cada caso se evalúa la forma general en $t = 0$ y se deriva con la regla del producto antes de evaluar:

- Sobreamortiguado: $i(0) = A_1 + A_2$ y $di(0)/dt = s_1A_1 + s_2A_2$.
  El sistema $A_1 + A_2 = I_0$, $s_1A_1 + s_2A_2 = D_0$ tiene la solución

$$
A_1 = \frac{D_0 - s_2 I_0}{s_1 - s_2},
\qquad
A_2 = \frac{s_1 I_0 - D_0}{s_1 - s_2}
$$

- Críticamente amortiguado: la derivada de $(A_2 + A_1t)e^{-\alpha t}$ es $[A_1 - \alpha(A_2 + A_1t)]e^{-\alpha t}$, que en $t = 0$ vale $A_1 - \alpha A_2$.
  Entonces $A_2 = I_0$ y $A_1 = D_0 + \alpha I_0$.
- Subamortiguado: la derivada de $e^{-\alpha t}(B_1\cos\omega_d t + B_2\,\text{sen}\,\omega_d t)$ en $t = 0$ es $-\alpha B_1 + \omega_d B_2$, porque el seno se anula y el coseno vale 1.
  Entonces $B_1 = I_0$ y $B_2 = (D_0 + \alpha I_0)/\omega_d$.

En los dos últimos casos aparece la misma combinación $D_0 + \alpha I_0$: es la pendiente inicial una vez descontada la caída propia de la envolvente $e^{-\alpha t}$.

**Amplitud y fase de la respuesta subamortiguada.**
La suma de un coseno y un seno de la misma frecuencia es una sola senoide desplazada:

$$
B_1\cos\omega_d t + B_2\,\text{sen}\,\omega_d t = K\cos(\omega_d t - \theta),
\qquad
K = \sqrt{B_1^2 + B_2^2},
\qquad
\tan\theta = \frac{B_2}{B_1}
$$

de modo que $i(t) = Ke^{-\alpha t}\cos(\omega_d t - \theta)$: la curva queda entre las envolventes $\pm Ke^{-\alpha t}$ y las toca una vez cada medio período.
Entre dos toques sucesivos, separados $\pi/\omega_d$, la amplitud se multiplica por $e^{-\alpha\pi/\omega_d}$; ese factor, que depende sólo de $\zeta$, mide cuánto se atenúa la oscilación en medio ciclo.
En el ejemplo 8.4, con $B_1 = 1$ y $B_2 = 0.6882$, resulta $K = 1.2140\,\text{A}$ y $\theta = 34.54^\circ$.

### Qué dicen los tres casos

- **Lo que extingue la respuesta es el resistor**, que convierte en calor, ciclo a ciclo, la energía que los elementos tenían al principio.
  Con $R = 0$ es $\alpha = 0$, $\omega_d = \omega_0$ y la respuesta es una senoide pura que no se extingue: el circuito *LC* sin pérdidas.
  En la práctica siempre hay alguna resistencia (la de los conductores, las pérdidas del dieléctrico y del núcleo), y una oscilación sostenida sólo se consigue con un circuito activo, un oscilador.
- **La oscilación es un intercambio de energía**: el capacitor se descarga cargando el campo magnético del inductor, que después recarga el capacitor con la polaridad opuesta, y así sucesivamente.
  El libro llama **resonancia** a esa oscilación que se atenúa; sin los dos tipos de elemento el intercambio no es posible, y por eso los circuitos c) y d) de la figura 8.1 no oscilan.
- **El caso crítico es el que se extingue más rápido sin oscilar.**
  El sobreamortiguado tarda más, porque su raíz lenta $s_1$ se acerca a cero a medida que crece $\alpha$; el subamortiguado llega antes al valor final, pero lo sobrepasa y oscila alrededor.
  A simple vista, una respuesta críticamente amortiguada y una levemente sobreamortiguada son casi indistinguibles.
  La igualdad exacta $\alpha = \omega_0$ no se mantiene con las tolerancias de los componentes, y por eso en la práctica se diseña un circuito levemente sobreamortiguado, lo más cercano posible al crítico.

El efecto de la resistencia es opuesto en el circuito serie y en el paralelo: en el serie, **más** $R$ significa más amortiguamiento; en el paralelo (sección 8.4), menos.

### Ejemplo 8.3 del libro: raíces de un RLC en serie

En el lazo sin fuente de la figura 8.8 (p. 324) se toman $R = 40\,\Omega$, $L = 4\,\text{H}$ y $C = 1/4\,\text{F}$.
Se piden las raíces de la ecuación característica y el tipo de respuesta natural.

![Circuito del ejemplo 8.3: el lazo de la figura 8.8, con el resistor R = 40 Ω y el inductor L = 4 H en la rama superior y el capacitor C = 1/4 F a la derecha; la corriente de lazo i gira en sentido horario.](img/cap08/fig-8-08.png)

*Planteo.*
El tipo de respuesta depende sólo de los elementos, a través de $\alpha$ y $\omega_0$; las condiciones iniciales no intervienen, porque fijan las constantes y no las raíces.

*Ecuaciones.*
Las de (8.11) y (8.10) para el circuito serie:

$$
\alpha = \frac{R}{2L},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}
$$

*Solución.*

$$
\alpha = \frac{40}{2 \cdot 4} = 5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{4 \cdot \tfrac{1}{4}}} = 1\,\text{rad/s}
$$

$$
s_{1,2} = -5 \pm \sqrt{25 - 1} = -5 \pm 4.899
\quad\Rightarrow\quad
s_1 = -0.101,
\qquad
s_2 = -9.899
$$

Como $\alpha > \omega_0$, las raíces son reales, distintas y negativas, y la respuesta es sobreamortiguada: $i(t) = A_1e^{-0.101t} + A_2e^{-9.899t}$.

*Verificación.*
En la ecuación $s^2 + 2\alpha s + \omega_0^2 = 0$ la suma de las raíces es $-2\alpha$ y su producto, $\omega_0^2$: $-0.101 - 9.899 = -10$ y $0.10102 \cdot 9.89898 = 1.0000$.
Por la resistencia crítica se llega a la misma clasificación: $R_c = 2\sqrt{L/C} = 2\sqrt{16} = 8\,\Omega$, y los 40 Ω del lazo dan $\zeta = 40/8 = 5$.

*Interpretación.*
La constante de tiempo de la parte lenta es $1/0.101 \approx 10\,\text{s}$, aunque $L/R$ sea sólo 0.1 s: un amortiguamiento excesivo hace la respuesta **lenta**, no rápida.
Con $\zeta$ grande las dos constantes de tiempo se acercan a las de dos circuitos de primer orden: la rápida, $1/9.899 = 0.101\,\text{s}$, a $L/R = 0.1\,\text{s}$, y la lenta, $1/0.101 = 9.90\,\text{s}$, a $RC = 10\,\text{s}$.
Primero el inductor ajusta su corriente como en un circuito *RL*, y después el capacitor se descarga por el resistor como en un circuito *RC*.

??? example "Código del ejemplo 8.3"

    === "Python"

        ```python title="ejemplo_8_3.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_3.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_3.m"
        ```

#### Problema de práctica 8.3: raíces de otro RLC en serie

En el lazo sin fuente de la figura 8.8 se toman $R = 10\,\Omega$, $L = 5\,\text{H}$ y $C = 2\,\text{mF}$; se piden $\alpha$, $\omega_0$, $s_1$, $s_2$ y el tipo de respuesta natural (p. 324).
Respuesta del libro: 1, 10, $-1 \pm j9.95$, subamortiguada.

![Circuito del problema de práctica 8.3: el lazo de la figura 8.8, con el resistor R = 10 Ω y el inductor L = 5 H en la rama superior y el capacitor C = 2 mF a la derecha; la corriente de lazo i gira en sentido horario.](img/cap08/fig-8-08.png)

*Planteo.*
Como en el ejemplo 8.3, el tipo de respuesta depende sólo de $\alpha$ y $\omega_0$; las condiciones iniciales no intervienen.

*Ecuaciones.*

$$
\alpha = \frac{R}{2L},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}
$$

*Solución.*

$$
\alpha = \frac{10}{2 \cdot 5} = 1\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{5 \cdot 0.002}} = 10\,\text{rad/s}
$$

Como $\alpha < \omega_0$, la raíz es de un número negativo: $s_{1,2} = -1 \pm j\sqrt{100 - 1} = -1 \pm j9.9499$, y la respuesta es subamortiguada, $i(t) = e^{-t}(B_1\cos 9.9499t + B_2\,\text{sen}\,9.9499t)$.

*Verificación.*
La suma de las raíces es $-2 = -2\alpha$ y su producto, $1 + 99 = 100 = \omega_0^2$.
Por la resistencia crítica, $R_c = 2\sqrt{L/C} = 2\sqrt{2500} = 100\,\Omega$, y los 10 Ω dan $\zeta = 0.1$: un amortiguamiento escaso, con una oscilación de período $2\pi/9.9499 = 0.631\,\text{s}$ dentro de una envolvente de constante de tiempo 1 s.

??? example "Código del problema de práctica 8.3"

    === "Python"

        ```python title="problema_de_practica_8_3.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_3.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_3.m"
        ```

### Ejemplo 8.4 del libro: un circuito subamortiguado

En la figura 8.10 (pp. 324–326), la fuente de 10 V con su resistor de 4 Ω alimenta, a través de un interruptor, dos ramas en paralelo: el capacitor de 0.02 F en serie con 3 Ω, y el resistor de 6 Ω en serie con el inductor de 0.5 H.
El circuito está en régimen y el interruptor se abre en $t = 0$; se pide $i(t)$, la corriente que baja por la rama del inductor.

![Figura 8.10: fuente de 10 V, resistor de 4 Ω e interruptor que se abre en t = 0; después, en paralelo, el capacitor de 0.02 F (v positiva arriba) en serie con 3 Ω, y el resistor de 6 Ω en serie con el inductor de 0.5 H; la corriente i va hacia la derecha por la rama superior.](img/cap08/fig-8-10.png)

*Antes de la maniobra.*
Con el capacitor abierto, la rama de 3 Ω no lleva corriente y toda la de la fuente pasa por 6 Ω y el inductor: $i(0) = 10/(4 + 6) = 1\,\text{A}$.
La tensión del capacitor es la de la rama del inductor, $v(0) = 6 \cdot 1 = 6\,\text{V}$, porque el resistor de 3 Ω no tiene caída.

!!! warning "Errata del libro"
    Ejemplo 8.4, p. 324, dice que para $t < 0$ el inductor actúa «como circuito derivado»; debe decir **como cortocircuito**, porque en régimen de cd su tensión es nula, como dibuja la figura 8.11a).

*Después de la maniobra.*
Queda un solo lazo: el capacitor, los resistores de 3 Ω y 6 Ω (en serie, $R = 9\,\Omega$) y el inductor.
La corriente $i$ sale por el borne positivo del capacitor, de modo que el capacitor la impulsa; la LTK en $0^+$ da directamente la pendiente inicial, sin necesidad de considerar el signo de $V_0$ en (8.5):

$$
L\,\frac{di(0^+)}{dt} = v(0) - R\,i(0) = 6 - 9 = -3\,\text{V}
\quad\Rightarrow\quad
\frac{di(0^+)}{dt} = -6\,\text{A/s}
$$

Los parámetros son

$$
\alpha = \frac{9}{2 \cdot 0.5} = 9\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.5 \cdot 0.02}} = 10\,\text{rad/s},
\qquad
\omega_d = \sqrt{100 - 81} = 4.359\,\text{rad/s}
$$

Como $\alpha < \omega_0$, la respuesta es subamortiguada: $i = e^{-9t}(B_1\cos 4.359t + B_2\,\text{sen}\,4.359t)$.
Las condiciones iniciales dan $B_1 = i(0) = 1$ y $-9B_1 + 4.359B_2 = -6$, es decir $B_2 = 3/4.359 = 0.6882$:

$$
i(t) = e^{-9t}\left(\cos 4.359t + 0.6882\,\text{sen}\,4.359t\right)\,\text{A},
\qquad t > 0
$$

*Verificación por energía.*
Al abrir el interruptor el circuito almacena $\tfrac{1}{2}(0.5)(1^2) + \tfrac{1}{2}(0.02)(6^2) = 0.25 + 0.36 = 0.61\,\text{J}$.
La integral de $9\,i^2$ entre 0 e infinito da 0.6100 J: el lazo disipa exactamente esa energía.

*Verificación con el simulador.*
Un análisis `.tran` en ngspice del lazo con las condiciones iniciales `IC` da $i = 0.48670\,\text{A}$ a los 0.1 s y 0.19345 A a los 0.2 s, los valores de la fórmula.

*Interpretación.*
La razón de amortiguamiento es $\zeta = 9/10 = 0.9$: el circuito es subamortiguado, pero con poco margen.
La corriente cruza por cero a los 0.499 s, cuando la envolvente $e^{-9t}$ ya vale 0.011, y el valor más negativo que alcanza es $-2.3\,\text{mA}$ (a los 0.60 s, según la simulación).
Que la respuesta sea subamortiguada no significa que la oscilación sea visible: con $\zeta$ cerca de 1 es casi imperceptible.

??? example "Código del ejemplo 8.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_4.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_4.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_4.m"
        ```

#### Problema de práctica 8.4: un conmutador que agrega un capacitor

En el circuito de la figura 8.12 la fuente de 50 V con su resistor de 10 Ω llega a la posición *a* de un conmutador sin interrupción; la posición *b* lleva al capacitor de 1/9 F, en serie con un resistor de 5 Ω a tierra, y el contacto común va al inductor de 1 H, por el que baja la corriente $i(t)$.
El circuito está en régimen y en $t = 0$ el conmutador pasa a *b*; se pide $i(t)$ para $t > 0$ (p. 326).
Respuesta del libro: $i(t) = e^{-2.5t}(5\cos 1.6583t - 7.5378\,\text{sen}\,1.6583t)$ A.

![Circuito del problema de práctica 8.4: fuente de 50 V con el + arriba y resistor de 10 Ω hasta la posición a del conmutador; la posición b lleva al capacitor de 1/9 F y, desde él, al resistor de 5 Ω a tierra; el contacto común, que en t = 0 pasa de a a b, va al inductor de 1 H, con la corriente i(t) hacia abajo.](img/cap08/fig-8-12.png)

*Planteo.*
En $t < 0$ el inductor es un cortocircuito y conduce la corriente de la fuente.
El capacitor está conectado sólo por el resistor de 5 Ω, sin un camino cerrado, y se toma descargado, que es lo que supone la respuesta del libro.
Para $t > 0$ el inductor, el capacitor y el resistor de 5 Ω forman un *RLC* en serie sin fuente; la fuente y su resistor quedan aislados.

*Ecuaciones.*
Los valores iniciales y la pendiente inicial, de la LTK del lazo en $0^+$ (la corriente $i$ sube por el resistor de 5 Ω y atraviesa el capacitor descargado):

$$
i(0) = \frac{50}{10} = 5\,\text{A},
\qquad
v(0) = 0,
\qquad
L\,\frac{di(0^+)}{dt} = -\left[5\,i(0) + v(0)\right]
$$

$$
\alpha = \frac{5}{2 \cdot 1} = 2.5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 1/9}} = 3\,\text{rad/s}
$$

*Solución.*
La pendiente inicial es $di(0^+)/dt = -25\,\text{A/s}$.
Como $\alpha < \omega_0$, el caso es subamortiguado, con $\omega_d = \sqrt{9 - 6.25} = 1.6583\,\text{rad/s}$, e $i = e^{-2.5t}(B_1\cos 1.6583t + B_2\,\text{sen}\,1.6583t)$.
Las condiciones dan $B_1 = 5$ y $-2.5 \cdot 5 + 1.6583B_2 = -25$, es decir $B_2 = -12.5/1.6583 = -7.5378$:

$$
i(t) = e^{-2.5t}\left(5\cos 1.6583t - 7.5378\,\text{sen}\,1.6583t\right)\,\text{A},
\qquad t > 0
$$

*Verificación.*
Por energía: al pasar a *b* el circuito sólo almacena la energía del inductor, $\tfrac{1}{2}(1)(5^2) = 12.5\,\text{J}$, y la integral de $5\,i^2$ entre 0 e infinito da 12.500 J.
Un análisis `.tran` en ngspice, con el conmutador modelado por dos llaves que se abren y se cierran en el mismo nanosegundo, da $i(0^+) = 5\,\text{A}$, $i(0.5\,\text{s}) = -0.62476\,\text{A}$ e $i(1\,\text{s}) = -0.65225\,\text{A}$; la fórmula da $-0.62475\,\text{A}$ y $-0.65224\,\text{A}$.

??? example "Código del problema de práctica 8.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_4.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_4.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_4.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_4.m"
        ```

### Ejemplo propio 8.3: conexión de un banco de capacitores junto a otro en servicio

En una barra de 13.2 kV, 50 Hz, hay dos bancos de capacitores iguales de 6 Mvar (trifásicos, en estrella con neutro a tierra).
El banco 1 está en servicio; el banco 2 está descargado y su interruptor se cierra en el instante en que la tensión de fase pasa por su pico, el más desfavorable.
Entre los dos bancos hay 20 µH de inductancia (barras y cables) y una resistencia total del lazo de 0.05 Ω.
Esta maniobra se llama conexión *back-to-back*.
Todos los datos son supuestos, elegidos como valores ilustrativos de una subestación de distribución; no provienen del libro ni de una instalación real.

- a) Plantear el circuito del transitorio y calcular la frecuencia y el pico de la corriente de conexión.
- b) Calcular las tensiones finales de los bancos y la energía disipada en el lazo.
- c) Calcular la inductancia que limitaría el pico a 6 kA (valor supuesto como límite del interruptor).

![Esquema del ejemplo propio 8.3, por fase, la conexión back-to-back: a la izquierda, el banco 1, un capacitor C = 109.61 µF con la tensión v1 positiva arriba y v1(0) = Vm; por la rama superior, la inductancia L = 20 µH, la resistencia R = 0.05 Ω y el interruptor que se cierra en t = 0; a la derecha, el banco 2, otro capacitor de 109.61 µF con v2 positiva arriba y v2(0) = 0; abajo, el conductor común a tierra. La corriente de lazo i va hacia la derecha por la rama superior.](img/cap08/esquema-back-to-back.png)

*Planteo.*
Se trabaja con el equivalente por fase.
La tensión de fase tiene un pico $V_m = \sqrt{2} \cdot 13.2/\sqrt{3} = 10.778\,\text{kV}$.
Cada banco tiene una capacidad por fase $C = Q/(\omega V_{LL}^2) = 6 \times 10^6/(2\pi \cdot 50 \cdot 13\,200^2) = 109.61\,\mu\text{F}$ y una corriente nominal de $6 \times 10^6/(\sqrt{3} \cdot 13\,200) = 262.4\,\text{A}$ eficaces, 371.1 A de pico.

*a) El circuito.*
Durante el primer milisegundo la red casi no interviene: su inductancia (2.2 mH, ejemplo propio 8.4) es cien veces la del lazo entre los bancos.
Lo que queda es un *RLC* en serie sin fuente: el banco 1 cargado a $V_m$, la inductancia y la resistencia del lazo, y el banco 2 descargado.
Los dos capacitores en serie equivalen a $C_{\text{eq}} = C/2 = 54.81\,\mu\text{F}$, cargado a la diferencia de tensiones, $V_m$.
La corriente de lazo parte de cero, porque la del inductor no salta, y la LTK en $0^+$ da su pendiente: toda la tensión $V_m$ queda sobre el inductor,

$$
\frac{di(0^+)}{dt} = \frac{V_m}{L} = \frac{10\,778}{20 \times 10^{-6}} = 539\,\text{A/µs}
$$

Los parámetros son

$$
\alpha = \frac{R}{2L} = 1250\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{L C_{\text{eq}}}} = 30\,205\,\text{rad/s}\ (4807\,\text{Hz}),
\qquad
\zeta = 0.041
$$

Muy subamortiguado.
Con $B_1 = i(0) = 0$ y $\omega_d B_2 = di(0)/dt$,

$$
i(t) = \frac{V_m}{\omega_d L}\,e^{-\alpha t}\,\text{sen}\,\omega_d t
$$

y como $\omega_d L \approx \omega_0 L = \sqrt{L/C_{\text{eq}}}$, el pico está acotado por

$$
I_{\text{pico}} \le \frac{V_m}{Z_0},
\qquad
Z_0 = \sqrt{\frac{L}{C_{\text{eq}}}} = 0.604\,\Omega,
\qquad
\frac{V_m}{Z_0} = 17.84\,\text{kA}
$$

El máximo exacto de $i(t)$ es 16.75 kA, a los 50.7 µs (un cuarto de período, menos la caída de la envolvente).
Es **45 veces** el pico de la corriente nominal, a casi 5 kHz.
La magnitud $Z_0 = \sqrt{L/C}$, que tiene unidades de ohm, es la **impedancia característica** del lazo: el cociente entre la tensión disponible y la corriente que puede circular en una oscilación sin pérdidas.

*b) Tensiones finales y energía.*
La carga se conserva: la que tenía el banco 1 termina repartida entre los dos, cada uno a $V_m/2 = 5.389\,\text{kV}$.
La energía inicial era $\tfrac{1}{2}CV_m^2 = 6366\,\text{J}$, y la final es $2 \cdot \tfrac{1}{2}C(V_m/2)^2 = 3183\,\text{J}$: **la mitad se disipa en la resistencia del lazo, cualquiera sea su valor**.
La resistencia sólo determina la duración: la amplitud cae al 1 % en $\ln 100/\alpha = 3.7\,\text{ms}$.
(En la red real, la fuente vuelve a cargar los dos bancos a la tensión de la barra en algunos ciclos de 50 Hz.)

*c) Reactor limitador.*
Para que el pico no pase de 6 kA hace falta $Z_0 \ge V_m/6000 = 1.796\,\Omega$, es decir $L \ge Z_0^2\,C_{\text{eq}} = 176.8\,\mu\text{H}$: un reactor de unos 157 µH en serie con cada banco.
La frecuencia baja a 1.62 kHz.

*Verificación.*
La integración numérica del lazo da el pico de 16 746 A a los 50.7 µs, tensiones finales de 5388.9 V y 3183.1 J disipados en la resistencia.
El circuito del código del ejemplo, sólo el lazo con el banco 1 cargado a $V_m$ (`IC`), da en ngspice 16.746 kA a los 50.68 µs y 5.388 kV a los 10 ms.
Un análisis `.tran` en ngspice del circuito completo, con la fuente de 50 Hz, su inductancia de 2.2 mH y el banco 1 en régimen, da un pico de 17.16 kA a los 50.7 µs.
La diferencia de 2.5 % se debe a que el banco 1 en servicio no está a $V_m$ sino a 1.0246 $V_m$: un capacitor eleva la tensión de su barra en $1/(1 - Q/S_{cc})$, con $Q/S_{cc} = 6/250$ (ejemplo propio 8.4); $16.75 \cdot 1.0246 = 17.16\,\text{kA}$.
La simulación muestra además que la tensión del banco 1 cae a 0.73 kV a los 104 µs: durante un instante, toda la barra queda casi sin tensión.

*Interpretación.*
La conexión *back-to-back* es mucho más severa que la conexión de un banco solo (ejemplo propio 8.4), porque la fuente de la corriente es un capacitor cargado a través de una inductancia muy pequeña.
El pico y la frecuencia de esa corriente son dos de los valores que se especifican al comprar el interruptor de un banco, y cuando superan lo admisible se agregan reactores limitadores como el del inciso c).
El reparto de la energía por mitades es el mismo que en la carga de un capacitor a través de un resistor (capítulo 7): al conectar dos capacitores a distinta tensión siempre se pierde energía, aunque no haya resistencia visible; si $R$ fuera nula, la energía se disiparía en radiación o en un arco.

??? example "Código del ejemplo propio 8.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/propio_8_3.cir"
        ```

    === "Python"

        ```python title="propio_8_3.py"
        --8<-- "src/course/apuntes/cap08/propio_8_3.py"
        ```

    === "Octave"

        ```matlab title="propio_8_3.m"
        --8<-- "src/course/apuntes/cap08/propio_8_3.m"
        ```

*Libro: sección 8.3, ecuaciones (8.2)–(8.26), figuras 8.8–8.12, ejemplos 8.3 y 8.4, pp. 319–326.*

## 8.4 Circuito RLC en paralelo sin fuente

### La ecuación

En la figura 8.13 los tres elementos están entre los mismos dos nodos y comparten la tensión $v$; con la convención pasiva, la corriente de cada uno baja desde el nodo superior.
Las condiciones iniciales son la corriente del inductor y la tensión del capacitor:

$$
i(0) = I_0 = \frac{1}{L}\int_{-\infty}^{0} v(t)\,dt
\tag{8.27a}
$$

$$
v(0) = V_0
\tag{8.27b}
$$

![Figura 8.13: R, L y C en paralelo entre un nodo superior de tensión v y tierra; en cada elemento la corriente baja desde el nodo; I0 es la corriente inicial del inductor y V0 la tensión inicial del capacitor.](img/cap08/fig-8-13.png)

Ahora la variable que conviene buscar es la tensión común $v$, que es la del capacitor.
La LCK en el nodo superior suma las tres corrientes que bajan:

$$
\frac{v}{R} + \frac{1}{L}\int_{-\infty}^{t} v\,dt + C\,\frac{dv}{dt} = 0
\tag{8.28}
$$

Derivando y dividiendo por $C$,

$$
\frac{d^2 v}{dt^2} + \frac{1}{RC}\,\frac{dv}{dt} + \frac{v}{LC} = 0
\tag{8.29}
$$

con la ecuación característica

$$
s^2 + \frac{1}{RC}\,s + \frac{1}{LC} = 0
\tag{8.30}
$$

y las raíces

$$
s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}
\tag{8.31}
$$

$$
\alpha = \frac{1}{2RC},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}}
\tag{8.32}
$$

La frecuencia $\omega_0$ es la misma que en el serie; lo que cambia es $\alpha$, que ahora es inversamente proporcional a $R$.
En paralelo, un resistor grande casi no deja pasar corriente y casi no amortigua; en el límite $R \to \infty$ el circuito es un *LC* sin pérdidas.

La frontera $\alpha = \omega_0$ da también aquí una resistencia crítica.
Igualando $1/(2RC) = 1/\sqrt{LC}$ y despejando $R$,

$$
R_c = \frac{1}{2}\sqrt{\frac{L}{C}},
\qquad
\zeta = \frac{\alpha}{\omega_0} = \frac{R_c}{R}
$$

El circuito en paralelo es sobreamortiguado con $R < R_c$ y subamortiguado con $R > R_c$, al revés que el serie.
Con los mismos $L$ y $C$, la resistencia crítica del paralelo es la cuarta parte de la del serie, $2\sqrt{L/C}$: un resistor comprendido entre $\tfrac{1}{2}\sqrt{L/C}$ y $2\sqrt{L/C}$ da una respuesta subamortiguada en las dos conexiones.

### Los tres casos y las condiciones iniciales

Las formas de la respuesta son las de la sección 8.3, escritas para $v$:

$$
v(t) = A_1 e^{s_1 t} + A_2 e^{s_2 t}
\qquad (\alpha > \omega_0,\ L > 4R^2C)
\tag{8.33}
$$

$$
v(t) = (A_1 + A_2 t)\,e^{-\alpha t}
\qquad (\alpha = \omega_0,\ L = 4R^2C)
\tag{8.34}
$$

y, para $\alpha < \omega_0$ ($L < 4R^2C$),

$$
s_{1,2} = -\alpha \pm j\omega_d
\tag{8.35}
$$

$$
\omega_d = \sqrt{\omega_0^2 - \alpha^2}
\tag{8.36}
$$

$$
v(t) = e^{-\alpha t}\left(A_1\cos\omega_d t + A_2\,\text{sen}\,\omega_d t\right)
\tag{8.37}
$$

Las constantes se obtienen de $v(0) = V_0$ y de la derivada inicial, que se obtiene evaluando (8.28) en $t = 0$ (la integral vale $LI_0$):

$$
\frac{dv(0)}{dt} = -\frac{V_0 + RI_0}{RC}
\tag{8.38}
$$

Es la corriente inicial del capacitor dividida por $C$: en $t = 0$ el capacitor entrega la corriente que requieren el resistor ($V_0/R$) y el inductor ($I_0$).

Conocida $v(t)$, las demás variables se obtienen de ella: $i_R = v/R$, $i_C = C\,dv/dt$ y la corriente del inductor por la LCK.

!!! warning "Errata del libro"
    Sección 8.4, p. 327, dice «la tensión del capacitor es $v_C = C\,dv/dt$»; debe decir que **la corriente** del capacitor es $i_C = C\,dv/dt$, porque en el circuito en paralelo la tensión del capacitor es la propia $v$, y derivándola se obtiene la corriente.

### Serie frente a paralelo

| | *RLC* en serie | *RLC* en paralelo |
|:--|:--|:--|
| Variable que se busca primero | corriente del inductor $i$ | tensión del capacitor $v$ |
| Ecuación | $i'' + \dfrac{R}{L}\,i' + \dfrac{i}{LC} = 0$ | $v'' + \dfrac{1}{RC}\,v' + \dfrac{v}{LC} = 0$ |
| Factor de amortiguamiento | $\alpha = \dfrac{R}{2L}$ | $\alpha = \dfrac{1}{2RC}$ |
| Frecuencia natural no amortiguada | $\omega_0 = 1/\sqrt{LC}$ | $\omega_0 = 1/\sqrt{LC}$ |
| Derivada inicial | $\dfrac{di(0)}{dt} = -\dfrac{RI_0 + V_0}{L}$ | $\dfrac{dv(0)}{dt} = -\dfrac{V_0 + RI_0}{RC}$ |
| Sin pérdidas cuando | $R = 0$ | $R \to \infty$ |
| Más $R$ | más amortiguamiento | menos amortiguamiento |

Las dos columnas son duales (sección 8.10): se pasa de una a la otra intercambiando tensión con corriente, $R$ con $G = 1/R$ y $L$ con $C$.

### Ejemplo 8.5 del libro: los tres casos en un RLC en paralelo

En el circuito en paralelo de la figura 8.13 (pp. 328–329) se toman $L = 1\,\text{H}$ y $C = 10\,\text{mF}$, con $v(0) = 5\,\text{V}$ e $i(0) = 0$.
Se pide $v(t)$ para tres resistores: 1.923 Ω, 5 Ω y 6.25 Ω.

![Circuito del ejemplo 8.5: el paralelo de la figura 8.13, con el resistor R (1.923 Ω, 5 Ω o 6.25 Ω), el inductor L = 1 H, con I0 = 0, y el capacitor C = 10 mF, con V0 = 5 V, entre el nodo superior de tensión v y tierra.](img/cap08/fig-8-13.png)

*Planteo.*
Los elementos de almacenamiento y las condiciones iniciales son los mismos en los tres casos, de modo que $\omega_0$ no cambia.
El resistor modifica dos cosas: el factor de amortiguamiento, y con él la forma de la respuesta, y la pendiente inicial.
En $0^+$ el inductor no conduce corriente, así que el capacitor entrega sólo la corriente del resistor, $5/R$.

*Ecuaciones.*
De (8.32) y (8.38), con $I_0 = 0$:

$$
\omega_0 = \frac{1}{\sqrt{1 \cdot 0.01}} = 10\,\text{rad/s},
\qquad
\alpha = \frac{1}{2RC} = \frac{50}{R},
\qquad
\frac{dv(0)}{dt} = -\frac{5}{RC} = -10\,\alpha
$$

La resistencia crítica es $R_c = \tfrac{1}{2}\sqrt{L/C} = \tfrac{1}{2}\sqrt{100} = 5\,\Omega$, el segundo de los tres valores.

| $R$ (Ω) | $\alpha$ (s⁻¹) | Caso | $dv(0)/dt$ (V/s) |
|:--|:--|:--|:--|
| 1.923 | 26 | sobreamortiguado | $-260$ |
| 5 | 10 | críticamente amortiguado | $-100$ |
| 6.25 | 8 | subamortiguado | $-80$ |

El primer resistor es $50/26 = 1.923\,\Omega$, redondeado; con ese valor redondeado resulta $\alpha = 26.001$, y se toma 26, como el libro.

*Solución.*
Con $R = 1.923\,\Omega$ las raíces son $-26 \pm \sqrt{676 - 100} = -26 \pm 24$, es decir $-2$ y $-50$, y $v = A_1e^{-2t} + A_2e^{-50t}$.
Las condiciones son $A_1 + A_2 = 5$ y $-2A_1 - 50A_2 = -260$; sumando a la segunda el doble de la primera queda $-48A_2 = -250$, de donde $A_2 = 5.208$ y $A_1 = -0.2083$:

$$
v(t) = -0.2083\,e^{-2t} + 5.208\,e^{-50t}\,\text{V}
$$

Con $R = 5\,\Omega$ la raíz es doble, $s = -10$, y $v = (A_1 + A_2t)e^{-10t}$.
El valor inicial da $A_1 = 5$ y la derivada en cero, $-10A_1 + A_2 = -100$, da $A_2 = -50$:

$$
v(t) = (5 - 50t)\,e^{-10t}\,\text{V}
$$

Con $R = 6.25\,\Omega$ las raíces son $-8 \pm j\sqrt{100 - 64} = -8 \pm j6$, y $v = e^{-8t}(A_1\cos 6t + A_2\,\text{sen}\,6t)$.
El valor inicial da $A_1 = 5$ y la derivada en cero, $-8A_1 + 6A_2 = -80$, da $A_2 = -40/6 = -6.667$:

$$
v(t) = (5\cos 6t - 6.667\,\text{sen}\,6t)\,e^{-8t}\,\text{V}
$$

*Verificación.*
El circuito parte con la energía del capacitor, $\tfrac{1}{2}(0.01)(5^2) = 0.125\,\text{J}$, y termina sin energía, de modo que el resistor debe disipar 0.125 J cualquiera sea su valor.
La integral de $v^2/R$ entre 0 e infinito, calculada numéricamente con cada una de las tres expresiones, da 0.1250 J.
En el caso crítico se puede comprobar además la segunda condición inicial: la LCK da la corriente del inductor, $i = -(v/R + C\,dv/dt) = 5t\,e^{-10t}\,\text{A}$, que parte de cero.
Un análisis `.tran` en ngspice de los tres circuitos, con las condiciones iniciales cargadas en los elementos (`IC`), da a los 0.05 s $v = 0.23898\,\text{V}$, 1.51633 V y 1.88128 V; las tres expresiones dan 0.23899 V, 1.51633 V y 1.88129 V.

*Interpretación.*
Al subir $R$ baja el amortiguamiento, a la inversa que en el serie.
La gráfica dibuja las tres respuestas.
Las tres parten de 5 V, cada una con su pendiente $-5/(RC)$; la del caso subamortiguado es la única que vuelve a cruzar el cero (a los 0.11 s y a los 0.63 s), aunque la segunda oscilación es casi imperceptible.
Las otras dos cruzan el cero una sola vez (a los 0.067 s y a los 0.1 s) y vuelven a él desde valores negativos: una respuesta sin oscilación también puede cambiar de signo una vez.

![Gráfica del ejemplo 8.5: tres paneles con la tensión v entre 0 y 1 s, todas desde 5 V. Con R = 1.923 Ω cae muy rápido y baja apenas a -0.15 V; con R = 5 Ω cruza el cero y llega a -0.68 V a los 0.2 s antes de volver; con R = 6.25 Ω cruza el cero, baja a -0.90 V y oscila levemente hacia cero.](img/cap08/grafica-tres-casos.png)

??? example "Código del ejemplo 8.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_5.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_5.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_5.m"
        ```

#### Problema de práctica 8.5: un RLC en paralelo críticamente amortiguado

En el circuito en paralelo de la figura 8.13 se toman $R = 2\,\Omega$, $L = 0.4\,\text{H}$ y $C = 25\,\text{mF}$, con $v(0) = 0$ e $i(0) = 3\,\text{A}$; se pide $v(t)$ para $t > 0$ (p. 330).
Respuesta del libro: $v(t) = -120t\,e^{-10t}$ V.

![Circuito del problema de práctica 8.5: el paralelo de la figura 8.13, con el resistor R = 2 Ω, el inductor L = 0.4 H, con I0 = 3 A hacia abajo, y el capacitor C = 25 mF, con V0 = 0, entre el nodo superior de tensión v y tierra.](img/cap08/fig-8-13.png)

*Planteo.*
El circuito no tiene fuentes: la respuesta es la natural, con $v(\infty) = 0$.
En $0^+$ el capacitor, descargado, entrega la corriente que requiere el inductor, porque el resistor no conduce con tensión nula.

*Ecuaciones.*
De (8.32) y (8.38):

$$
\alpha = \frac{1}{2RC} = \frac{1}{2 \cdot 2 \cdot 0.025} = 10\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.4 \cdot 0.025}} = 10\,\text{rad/s},
\qquad
\frac{dv(0)}{dt} = -\frac{v(0) + R\,i(0)}{RC} = -\frac{0 + 2 \cdot 3}{0.05}
$$

*Solución.*
La pendiente inicial es $-120\,\text{V/s}$.
Como $\alpha = \omega_0$, el caso es críticamente amortiguado: $v = (A_1 + A_2t)e^{-10t}$.
El valor inicial da $A_1 = 0$ y la derivada en cero, $-10A_1 + A_2 = -120$, da $A_2 = -120$:

$$
v(t) = -120\,t\,e^{-10t}\,\text{V},
\qquad t > 0
$$

*Verificación.*
La LCK da la corriente del inductor, $i = -(v/R + C\,dv/dt) = (3 + 30t)\,e^{-10t}\,\text{A}$, que parte de 3 A, la segunda condición inicial.
Por energía, el inductor parte con $\tfrac{1}{2}(0.4)(3^2) = 1.8\,\text{J}$ y el resistor disipa $\int_0^\infty v^2/2\,dt = 7200 \cdot 2/20^3 = 1.8\,\text{J}$.
Un análisis `.tran` en ngspice con las condiciones iniciales en los elementos da $v(0.1\,\text{s}) = -4.41456\,\text{V}$ y $v(0.3\,\text{s}) = -1.79233\,\text{V}$; la fórmula da $-12e^{-1} = -4.41455\,\text{V}$ y $-36e^{-3} = -1.79233\,\text{V}$.

??? example "Código del problema de práctica 8.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_5.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_5.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_5.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_5.m"
        ```

### Ejemplo 8.6 del libro: un RLC en paralelo tras una maniobra

En la figura 8.15 (pp. 330–331), una fuente de 40 V con un resistor de 30 Ω alimenta, a través de un inductor de 0.4 H, un resistor de 50 Ω en paralelo con un capacitor de 20 µF.
Entre el resistor de 30 Ω y el inductor hay un interruptor a tierra, abierto hasta $t = 0$.
Se pide la tensión $v(t)$ del capacitor para $t > 0$.

![Figura 8.15: fuente de 40 V con el + arriba; en la rama superior, el resistor de 30 Ω y el inductor de 0.4 H, con la corriente i hacia la izquierda; entre los dos, a tierra, un interruptor que se cierra en t = 0; a la derecha, en paralelo, el resistor de 50 Ω y el capacitor de 20 µF con la tensión v positiva arriba.](img/cap08/fig-8-15.png)

*Planteo.*
Antes de la maniobra el circuito está en régimen de cd: el inductor es un cortocircuito, el capacitor un circuito abierto, y queda un solo lazo con la fuente y los dos resistores.
Al cerrarse, el interruptor une a tierra el extremo izquierdo del inductor.
La fuente y su resistor de 30 Ω quedan de un lado del interruptor y ya no influyen; del otro lado, el inductor, el resistor de 50 Ω y el capacitor están los tres entre el nodo superior y tierra: un *RLC* en paralelo sin fuente.
La corriente $i$ de la figura va hacia la izquierda por el inductor, es decir, sale del nodo superior, como $I_0$ en la figura 8.13; la corriente real circulaba hacia la derecha, de modo que $i(0)$ es negativa.

*Ecuaciones.*
Los valores iniciales se obtienen del lazo en régimen, y la derivada inicial de (8.38):

$$
i(0) = -\frac{40}{30 + 50},
\qquad
v(0) = 50 \cdot \frac{40}{30 + 50},
\qquad
\frac{dv(0)}{dt} = -\frac{v(0) + R\,i(0)}{RC}
$$

Con $R = 50\,\Omega$, $L = 0.4\,\text{H}$ y $C = 20\,\mu\text{F}$:

$$
\alpha = \frac{1}{2 \cdot 50 \cdot 20 \times 10^{-6}} = 500\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.4 \cdot 20 \times 10^{-6}}} = 353.55\,\text{rad/s}
$$

*Solución.*
Los valores iniciales son $i(0) = -0.5\,\text{A}$ y $v(0) = 25\,\text{V}$, y la derivada inicial es

$$
\frac{dv(0)}{dt} = -\frac{25 - 50 \cdot 0.5}{50 \cdot 20 \times 10^{-6}} = 0
$$

En $0^+$ los 0.5 A que el inductor sigue llevando hacia el nodo superior son los que toma el resistor ($25/50 = 0.5\,\text{A}$), y al capacitor no le queda corriente.
Como $\alpha > \omega_0$, el caso es sobreamortiguado, con $\alpha^2 - \omega_0^2 = 250\,000 - 125\,000 = 125\,000$:

$$
s_{1,2} = -500 \pm 353.55
\quad\Rightarrow\quad
s_1 = -853.55,
\qquad
s_2 = -146.45
$$

Con $v = A_1e^{-853.55t} + A_2e^{-146.45t}$, las condiciones son $A_1 + A_2 = 25$ y $-853.55A_1 - 146.45A_2 = 0$.
De ellas, $A_2 = 25 \cdot 853.55/(853.55 - 146.45) = 30.18$ y $A_1 = 25 - 30.18 = -5.18$:

$$
v(t) = -5.18\,e^{-854t} + 30.18\,e^{-146t}\,\text{V},
\qquad t > 0
$$

El libro redondea $\omega_0$ a 354 y obtiene $-5.156$ y $30.16$; la diferencia es de redondeo.

*Verificación.*
Al cerrarse el interruptor el paralelo almacena $\tfrac{1}{2}(20 \times 10^{-6})(25^2) = 6.25\,\text{mJ}$ en el capacitor y $\tfrac{1}{2}(0.4)(0.5^2) = 50\,\text{mJ}$ en el inductor, 56.25 mJ en total.
La integral de $v^2/50$ entre 0 e infinito da 56.25 mJ: el resistor disipa toda esa energía.
La corriente del inductor se obtiene de la LCK, $i = -(v/R + C\,dv/dt) = 0.0152\,e^{-853.55t} - 0.5152\,e^{-146.45t}\,\text{A}$, y en $t = 0$ vale $0.0152 - 0.5152 = -0.5\,\text{A}$, la segunda condición inicial.

*Interpretación.*
La tensión parte de 25 V con tangente horizontal y decae sin cambiar de signo, dominada por la raíz lenta: a los 10 ms vale 6.98 V.
Casi toda la energía inicial está en el inductor (50 de los 56.25 mJ), que la entrega al resistor a través del nodo común.
La resistencia crítica del paralelo es $\tfrac{1}{2}\sqrt{L/C} = 70.7\,\Omega$; los 50 Ω quedan por debajo, con $\zeta = 70.7/50 = 1.41$.

??? example "Código del ejemplo 8.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_6.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_6.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_6.m"
        ```

#### Problema de práctica 8.6: un RLC en paralelo que pierde su fuente

En el circuito de la figura 8.17 una fuente de corriente de 2 A alimenta, a través de un interruptor que se abre en $t = 0$, un resistor de 20 Ω, un inductor de 10 H y un capacitor de 4 mF, en paralelo; se pide la tensión $v(t)$ común para $t > 0$ (p. 331).
Respuesta del libro: $v(t) = 66.67(e^{-10t} - e^{-2.5t})$ V.

![Circuito del problema de práctica 8.6: fuente de corriente de 2 A hacia arriba y un interruptor que se abre en t = 0 en la rama superior; después, en paralelo, el resistor de 20 Ω, el inductor de 10 H y el capacitor de 4 mF, con la tensión v positiva arriba.](img/cap08/fig-8-17.png)

*Planteo.*
En $t < 0$ el circuito está en régimen: el inductor es un cortocircuito y conduce los 2 A, y la tensión común es nula.
Al abrirse el interruptor la fuente queda separada y los tres elementos forman un *RLC* en paralelo sin fuente, con $i(0) = 2\,\text{A}$ hacia abajo por el inductor y $v(0) = 0$; el valor final es $v(\infty) = 0$.

*Ecuaciones.*

$$
\alpha = \frac{1}{2 \cdot 20 \cdot 0.004} = 6.25\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{10 \cdot 0.004}} = 5\,\text{rad/s},
\qquad
\frac{dv(0)}{dt} = -\frac{v(0) + R\,i(0)}{RC} = -\frac{2}{0.004}
$$

*Solución.*
La pendiente inicial es $-500\,\text{V/s}$: el inductor mantiene sus 2 A, que ahora sólo puede tomar del capacitor.
Como $\alpha > \omega_0$, el caso es sobreamortiguado: $s_{1,2} = -6.25 \pm \sqrt{39.0625 - 25} = -6.25 \pm 3.75$, es decir $-2.5$ y $-10$.
Con $v = A_1e^{-2.5t} + A_2e^{-10t}$, las condiciones son $A_1 + A_2 = 0$ y $-2.5A_1 - 10A_2 = -500$, de donde $7.5A_1 = -500$, $A_1 = -66.67$ y $A_2 = 66.67$:

$$
v(t) = 66.67\left(e^{-10t} - e^{-2.5t}\right)\,\text{V},
\qquad t > 0
$$

*Verificación.*
La LCK da la corriente del inductor en $t = 0$: $i = -(v/R + C\,dv/dt) = -(0 - 0.004 \cdot 500) = 2\,\text{A}$, la condición inicial.
Por energía, el inductor parte con $\tfrac{1}{2}(10)(2^2) = 20\,\text{J}$ y la integral de $v^2/20$ entre 0 e infinito da 20.00 J.
Un análisis `.tran` en ngspice, con la fuente llevada a cero en 1 ns (abrir un interruptor en serie con una fuente de corriente equivale a anular su corriente), da $v(0.2\,\text{s}) = -31.413\,\text{V}$, el valor de la fórmula.
La tensión es negativa todo el tiempo, con un mínimo de $-31.50\,\text{V}$ a los $\ln 4/7.5 = 0.185\,\text{s}$.

??? example "Código del problema de práctica 8.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_6.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_6.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_6.m"
        ```

*Libro: sección 8.4, ecuaciones (8.27)–(8.38), figuras 8.13–8.17, ejemplos 8.5 y 8.6, pp. 326–331.*

## 8.5 Respuesta escalón de un circuito RLC en serie

### La ecuación con fuente

En la figura 8.18 un interruptor conecta en $t = 0$ una fuente de cd $V_s$ a un *RLC* en serie.
Ahora conviene buscar la tensión $v$ del capacitor, porque su valor final es evidente.

![Figura 8.18: fuente Vs, interruptor que se cierra en t = 0, resistor R e inductor L en la rama superior con la corriente i hacia la derecha, y capacitor C con la tensión v positiva arriba.](img/cap08/fig-8-18.png)

Para $t > 0$, la LTK del lazo es

$$
L\,\frac{di}{dt} + Ri + v = V_s
\tag{8.39}
$$

y con $i = C\,dv/dt$,

$$
\frac{d^2 v}{dt^2} + \frac{R}{L}\,\frac{dv}{dt} + \frac{v}{LC} = \frac{V_s}{LC}
\tag{8.40}
$$

El primer miembro es el de (8.4) con otra variable: la ecuación característica, y por lo tanto $\alpha$, $\omega_0$ y las raíces, **no dependen de la fuente**.

### Transitoria más permanente

La solución tiene dos partes:

$$
v(t) = v_t(t) + v_{ss}(t)
\tag{8.41}
$$

La **respuesta transitoria** $v_t$ es la que se extingue; tiene la forma de la respuesta sin fuente de la sección 8.3:

$$
v_t(t) = A_1 e^{s_1 t} + A_2 e^{s_2 t}
\qquad \text{(sobreamortiguado)}
\tag{8.42a}
$$

$$
v_t(t) = (A_1 + A_2 t)\,e^{-\alpha t}
\qquad \text{(críticamente amortiguado)}
\tag{8.42b}
$$

$$
v_t(t) = (A_1\cos\omega_d t + A_2\,\text{sen}\,\omega_d t)\,e^{-\alpha t}
\qquad \text{(subamortiguado)}
\tag{8.42c}
$$

La parte permanente, o **respuesta en estado estable** $v_{ss}$, es lo que queda cuando el transitorio terminó; con el capacitor abierto en régimen de cd, toda la tensión de la fuente queda sobre él:

$$
v_{ss}(t) = v(\infty) = V_s
\tag{8.43}
$$

Las dos partes se comprueban por sustitución en (8.40).
Con $v = V_s$ constante las dos derivadas se anulan y queda $V_s/(LC) = V_s/(LC)$: el valor final es una solución particular de la ecuación con fuente.
La transitoria, por su parte, es la solución general de la misma ecuación con el segundo miembro igual a cero, que es (8.4).
Como la ecuación es lineal, la suma de las dos también la cumple, y es la única forma que conserva dos constantes libres para las dos condiciones iniciales.

La respuesta completa es, en cada caso,

$$
v(t) = V_s + A_1 e^{s_1 t} + A_2 e^{s_2 t}
\qquad \text{(sobreamortiguado)}
\tag{8.44a}
$$

$$
v(t) = V_s + (A_1 + A_2 t)\,e^{-\alpha t}
\qquad \text{(críticamente amortiguado)}
\tag{8.44b}
$$

$$
v(t) = V_s + (A_1\cos\omega_d t + A_2\,\text{sen}\,\omega_d t)\,e^{-\alpha t}
\qquad \text{(subamortiguado)}
\tag{8.44c}
$$

Las constantes se obtienen de $v(0)$ y de $dv(0)/dt = i(0)/C$, **impuestas a la respuesta completa**, no a la transitoria sola: es el error más frecuente.
Después, $i = C\,dv/dt$ (la misma corriente para los tres elementos), $v_R = Ri$ y $v_L = L\,di/dt$.

El método vale para cualquier variable $x$ del circuito, no sólo para $v$:

$$
x(t) = x_{ss}(t) + x_t(t)
\tag{8.45}
$$

con $x_{ss} = x(\infty)$ obtenido como en la sección 8.2 y las constantes de $x_t$ ajustadas con $x(0)$ y $dx(0)/dt$.

### El caso que más se usa: capacitor descargado y sin corriente

Si el circuito parte del reposo, $v(0) = 0$ e $i(0) = 0$, y es subamortiguado, las condiciones dan $A_1 = -V_s$ y $A_2 = \alpha A_1/\omega_d$:

$$
v(t) = V_s\left[1 - e^{-\alpha t}\left(\cos\omega_d t + \frac{\alpha}{\omega_d}\,\text{sen}\,\omega_d t\right)\right],
\qquad
i(t) = \frac{V_s}{\omega_d L}\,e^{-\alpha t}\,\text{sen}\,\omega_d t
$$

Las dos expresiones se obtienen de (8.44c) en tres pasos.
El valor inicial, $v(0) = V_s + A_1 = 0$, da $A_1 = -V_s$.
La derivada de (8.44c) en $t = 0$ es $-\alpha A_1 + \omega_d A_2$, y debe ser $i(0)/C = 0$, de donde $A_2 = \alpha A_1/\omega_d = -\alpha V_s/\omega_d$.
Para la corriente se deriva el producto de la envolvente por el corchete: los dos términos en coseno se cancelan y quedan los dos en seno,

$$
\frac{d}{dt}\left[e^{-\alpha t}\left(\cos\omega_d t + \frac{\alpha}{\omega_d}\,\text{sen}\,\omega_d t\right)\right]
= -\left(\omega_d + \frac{\alpha^2}{\omega_d}\right)e^{-\alpha t}\,\text{sen}\,\omega_d t
= -\frac{\omega_0^2}{\omega_d}\,e^{-\alpha t}\,\text{sen}\,\omega_d t
$$

porque $\omega_d^2 + \alpha^2 = \omega_0^2$.
Entonces $i = C\,dv/dt = CV_s(\omega_0^2/\omega_d)\,e^{-\alpha t}\,\text{sen}\,\omega_d t$, y con $C\omega_0^2 = 1/L$ resulta la expresión de arriba.

La derivada de $v$ es proporcional a $\text{sen}\,\omega_d t$, así que el primer máximo de $v$ está en $t = \pi/\omega_d$ y vale

$$
v_{\max} = V_s\left(1 + e^{-\alpha\pi/\omega_d}\right)
$$

Sin pérdidas, el capacitor llega al **doble** de la tensión de la fuente; con amortiguamiento, a algo menos.
El exceso relativo, $e^{-\alpha\pi/\omega_d}$, se llama **sobrepaso** (*overshoot*).
La corriente es máxima cerca de $t = \pi/(2\omega_d)$, con un valor acotado por $V_s/\sqrt{L/C}$.

### Ejemplo 8.7 del libro: los tres casos de la respuesta escalón

En la figura 8.19 (pp. 333–336), una fuente de 24 V alimenta por un resistor $R$ un inductor de 1 H y un capacitor de 0.25 F; un resistor de 1 Ω está en paralelo con el capacitor hasta que un interruptor lo desconecta en $t = 0$.
Se piden $v(t)$ e $i(t)$ para $R = 5\,\Omega$, $R = 4\,\Omega$ y $R = 1\,\Omega$.

![Figura 8.19: fuente de 24 V con el + arriba; en la rama superior, el resistor R y el inductor de 1 H, con la corriente i hacia la derecha; a tierra, el capacitor de 0.25 F con la tensión v positiva arriba; a la derecha, un interruptor que se abre en t = 0 y desconecta el resistor de 1 Ω, que estaba en paralelo con el capacitor.](img/cap08/fig-8-19.png)

*Planteo.*
Antes de la maniobra el circuito está en régimen: el inductor es un cortocircuito y el capacitor, un circuito abierto con la tensión del resistor de 1 Ω.
Después queda el *RLC* en serie con fuente de la figura 8.18, cuyo valor final es $v(\infty) = 24\,\text{V}$ cualquiera sea $R$.
El resistor $R$ interviene dos veces: en las condiciones iniciales, porque limita la corriente previa, y en $\alpha$.

*Ecuaciones.*
Los valores iniciales, los parámetros y la derivada inicial son

$$
i(0) = \frac{24}{R + 1},
\qquad
v(0) = 1 \cdot i(0),
\qquad
\frac{dv(0)}{dt} = \frac{i(0)}{C} = 4\,i(0)
$$

$$
\omega_0 = \frac{1}{\sqrt{1 \cdot 0.25}} = 2\,\text{rad/s},
\qquad
\alpha = \frac{R}{2L} = \frac{R}{2},
\qquad
R_c = 2\sqrt{\frac{L}{C}} = 4\,\Omega
$$

| $R$ (Ω) | $i(0)$ (A) | $v(0)$ (V) | $dv(0)/dt$ (V/s) | $\alpha$ (s⁻¹) | Caso |
|:--|:--|:--|:--|:--|:--|
| 5 | 4 | 4 | 16 | 2.5 | sobreamortiguado |
| 4 | 4.8 | 4.8 | 19.2 | 2 | críticamente amortiguado |
| 1 | 12 | 12 | 48 | 0.5 | subamortiguado |

En cada caso se escribe la respuesta completa, $v = 24 + v_t$, se le imponen $v(0)$ y $dv(0)/dt$, y la corriente se obtiene como $i = C\,dv/dt$.

*Solución.*
Con $R = 5\,\Omega$ las raíces son $-2.5 \pm \sqrt{6.25 - 4} = -2.5 \pm 1.5$, es decir $-1$ y $-4$, y $v = 24 + A_1e^{-t} + A_2e^{-4t}$.
Las condiciones son $24 + A_1 + A_2 = 4$ y $-A_1 - 4A_2 = 16$; sumándolas queda $-3A_2 = -4$, de donde $A_2 = 4/3$ y $A_1 = -64/3$:

$$
v(t) = 24 + \tfrac{4}{3}\left(-16e^{-t} + e^{-4t}\right)\,\text{V},
\qquad
i(t) = \tfrac{4}{3}\left(4e^{-t} - e^{-4t}\right)\,\text{A}
$$

Con $R = 4\,\Omega$ la raíz es doble, $s = -2$, y $v = 24 + (A_1 + A_2t)e^{-2t}$.
El valor inicial da $A_1 = 4.8 - 24 = -19.2$ y la derivada en cero, $-2A_1 + A_2 = 19.2$, da $A_2 = -19.2$:

$$
v(t) = 24 - 19.2\,(1 + t)\,e^{-2t}\,\text{V},
\qquad
i(t) = (4.8 + 9.6t)\,e^{-2t}\,\text{A}
$$

Con $R = 1\,\Omega$ es $\omega_d = \sqrt{4 - 0.25} = 1.936\,\text{rad/s}$ y $v = 24 + (A_1\cos 1.936t + A_2\,\text{sen}\,1.936t)e^{-0.5t}$.
El valor inicial da $A_1 = 12 - 24 = -12$ y la derivada en cero, $-0.5A_1 + 1.936A_2 = 48$, da $A_2 = 42/1.936 = 21.69$:

$$
v(t) = 24 + (21.69\,\text{sen}\,1.936t - 12\cos 1.936t)\,e^{-0.5t}\,\text{V},
\qquad
i(t) = (3.1\,\text{sen}\,1.936t + 12\cos 1.936t)\,e^{-0.5t}\,\text{A}
$$

Esta tensión llega a 38.99 V a los 0.94 s, cuando la corriente pasa por cero.

*Verificación.*
Las tres corrientes reproducen su valor inicial: $\tfrac{4}{3}(4 - 1) = 4\,\text{A}$, 4.8 A y 12 A.
Además, en los tres casos la LTK en $0^+$ deja $v_L(0^+) = 24 - R\,i(0) - v(0) = 24 - (R + 1)\,i(0) = 0$, de modo que cada corriente debe partir con pendiente nula.
Las tres expresiones lo cumplen: $\tfrac{4}{3}(-4 + 4) = 0$, $9.6 - 2 \cdot 4.8 = 0$ y $3.0984 \cdot 1.9365 - 0.5 \cdot 12 = 0$ (con una cifra más en el coeficiente 3.1 y en $\omega_d$).

El balance de energía entre $t = 0$ e infinito da otra comprobación.
La fuente entrega $24\,C\,[24 - v(0)]$, el capacitor gana $\tfrac{1}{2}C[24^2 - v(0)^2]$, el inductor cede $\tfrac{1}{2}L\,i(0)^2$ y el resto se disipa en $R$; la última columna es la integral de $R\,i^2$ calculada numéricamente.

| $R$ (Ω) | Fuente (J) | Capacitor (J) | Inductor (J) | Balance (J) | $\int R\,i^2\,dt$ (J) |
|:--|:--|:--|:--|:--|:--|
| 5 | 120 | $+70$ | $-8$ | 58 | 58.00 |
| 4 | 115.2 | $+69.12$ | $-11.52$ | 57.6 | 57.60 |
| 1 | 72 | $+54$ | $-72$ | 90 | 90.00 |

*Interpretación.*
La figura 8.20 del libro superpone las tres tensiones: la crítica es la que se acerca más rápido a 24 V sin sobrepasarlo.
Con $R = 1\,\Omega$ el capacitor supera los 24 V en un 62 %, más que el límite de $1 + e^{-\alpha\pi/\omega_d}$ del caso en reposo, porque el inductor ya traía 12 A: sus 72 J iniciales son la mayor parte de lo que después disipa el resistor.

??? example "Código del ejemplo 8.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_7.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_7.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_7.m"
        ```

!!! warning "Errata del libro"
    Figura 8.20, p. 336, dice 0, 5, 10, 15, 20, **35**, 30, 35, 40 en el eje vertical; debe decir 25 entre 20 y 30, porque la escala es uniforme, de 5 en 5.

#### Problema de práctica 8.7: un capacitor que pasa a otra fuente

En el circuito de la figura 8.21 una fuente de 12 V con un resistor de 1 Ω alimenta un resistor de 2 Ω a tierra y, en la posición *a* de un interruptor, el capacitor de 1/40 F (tensión $v$); en la posición *b* el capacitor queda en serie con un inductor de 2.5 H, un resistor de 10 Ω (tensión $v_R$, positiva del lado de la fuente) y una fuente de 10 V.
Después de mucho tiempo en *a*, el interruptor pasa a *b* en $t = 0$; se piden $v(t)$ y $v_R(t)$ para $t > 0$ (p. 336).
Respuesta del libro: $v(t) = 10 - (1.1547\,\text{sen}\,3.464t + 2\cos 3.464t)\,e^{-2t}$ V y $v_R(t) = 2.31\,e^{-2t}\,\text{sen}\,3.464t$ V.

![Circuito del problema de práctica 8.7: fuente de 12 V con el + arriba, resistor de 1 Ω y resistor de 2 Ω a tierra; el interruptor, que en t = 0 pasa de a a b, une el capacitor de 1/40 F, con v positiva arriba, con el divisor (a) o con la rama de la derecha (b): el inductor de 2.5 H, el resistor de 10 Ω con vR positiva a la derecha, y la fuente de 10 V con el + arriba.](img/cap08/fig-8-21.png)

*Planteo.*
En $t < 0$ el capacitor, abierto en régimen, tiene la tensión del resistor de 2 Ω, y la rama del inductor, abierta en *b*, no conduce.
Para $t > 0$ el capacitor, el inductor, el resistor de 10 Ω y la fuente de 10 V forman un *RLC* en serie con fuente, con $v(\infty) = 10\,\text{V}$.
Sea $i$ la corriente del lazo, de *b* hacia la fuente de 10 V; el capacitor la entrega, de modo que $i = -C\,dv/dt$.

*Ecuaciones.*

$$
v(0) = 12 \cdot \frac{2}{1 + 2} = 8\,\text{V},
\qquad
i(0) = 0,
\qquad
\frac{dv(0^+)}{dt} = -\frac{i(0)}{C} = 0
$$

$$
\alpha = \frac{10}{2 \cdot 2.5} = 2\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{2.5/40}} = 4\,\text{rad/s}
$$

*Solución.*
Como $\alpha < \omega_0$, el caso es subamortiguado, con $\omega_d = \sqrt{16 - 4} = 3.4641\,\text{rad/s}$, y $v = 10 + e^{-2t}(A\cos 3.4641t + B\,\text{sen}\,3.4641t)$.
El valor inicial da $A = 8 - 10 = -2$ y la derivada en cero, $-2A + 3.4641B = 0$, da $B = -4/3.4641 = -1.1547$:

$$
v(t) = 10 - \left(2\cos 3.4641t + 1.1547\,\text{sen}\,3.4641t\right)e^{-2t}\,\text{V},
\qquad t > 0
$$

Al derivar, los términos en coseno se cancelan y queda $dv/dt = 9.2376\,e^{-2t}\,\text{sen}\,3.4641t$ V/s.
La corriente $C\,dv/dt = 0.23094\,e^{-2t}\,\text{sen}\,3.4641t$ A entra al capacitor: viene de la fuente de 10 V y recorre el resistor del borne + al −, de modo que

$$
v_R(t) = 10 \cdot 0.23094\,e^{-2t}\,\text{sen}\,3.4641t = 2.3094\,e^{-2t}\,\text{sen}\,3.4641t\,\text{V},
\qquad t > 0
$$

*Verificación.*
La LTK del lazo en $0^+$, $v = L\,di/dt + 10\,i + 10$ con $i = 0$, da $di/dt = (8 - 10)/2.5 = -0.8\,\text{A/s}$, y con ella $d^2v(0^+)/dt^2 = -(di/dt)/C = 32\,\text{V/s}^2$.
La fórmula da lo mismo: $(\alpha^2 - \omega_d^2)A - 2\alpha\omega_d B = (4 - 12)(-2) + 2 \cdot 2 \cdot 3.4641 \cdot 1.1547 = 16 + 16 = 32\,\text{V/s}^2$.
Un análisis `.tran` en ngspice da $v(0^+) = 8\,\text{V}$, $v(0.5\,\text{s}) = 9.69885\,\text{V}$ y $v_R(0.5\,\text{s}) = 0.838559\,\text{V}$, los valores de las dos fórmulas.

??? example "Código del problema de práctica 8.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_7.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_7.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_7.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_7.m"
        ```

### Ejemplo propio 8.4: corriente de conexión de un banco de capacitores

Un banco de capacitores de 6 Mvar, 13.2 kV, 50 Hz (el del ejemplo propio 8.3) se conecta a una barra cuya potencia de cortocircuito es 250 MVA, con $X/R = 10$.
La potencia de cortocircuito y la relación $X/R$ también son valores supuestos, del orden de los de una barra de distribución.
El banco está descargado y el interruptor cierra cuando la tensión de fase pasa por su pico $V_m = 10.778\,\text{kV}$.

- a) Modelar el transitorio como la respuesta escalón de un *RLC* en serie y calcular su frecuencia.
- b) Calcular el pico de la corriente de conexión y la sobretensión máxima del banco.
- c) Repetir si el banco conservara una carga residual de $-V_m$ (reconexión demasiado rápida).
- d) Comparar con una simulación con la fuente senoidal real.

![Esquema del ejemplo propio 8.4, por fase, la conexión del banco con el modelo de cd: a la izquierda, la red como una fuente de cd Vm = 10.778 kV con el + arriba; por la rama superior, su resistencia Rs = 0.0697 Ω, su inductancia Ls = 2.2185 mH y el interruptor que se cierra en t = 0; a la derecha, el banco, un capacitor C = 109.61 µF descargado, con la tensión v positiva arriba; abajo, el conductor común a tierra. La corriente i va hacia la derecha por la rama superior.](img/cap08/esquema-conexion-banco.png)

*Planteo.*
La red vista desde la barra es una fuente detrás de su impedancia de cortocircuito, y el banco descargado es un capacitor en reposo: el cierre aplica un escalón a un *RLC* en serie.

*a) Modelo.*
Por fase, $X_s = V_{LL}^2/S_{cc} = 13\,200^2/(250 \times 10^6) = 0.697\,\Omega$, de modo que

$$
L_s = \frac{X_s}{\omega} = 2.2185\,\text{mH},
\qquad
R_s = \frac{X_s}{10} = 0.0697\,\Omega,
\qquad
C = 109.61\,\mu\text{F}
$$

El transitorio dura pocos milisegundos, y en ese lapso la tensión de la fuente, que estaba en su pico, cambia poco: se la puede reemplazar por una fuente de cd de valor $V_m$.
Queda la figura 8.18 con $V_s = V_m$, $v(0) = 0$ e $i(0) = 0$.

$$
\alpha = \frac{R_s}{2L_s} = 15.7\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{L_sC}} = 2027.9\,\text{rad/s},
\qquad
f_0 = 322.7\,\text{Hz}
$$

Como $\omega_0^2 = 1/(L_sC)$ y $\omega L_s \cdot \omega C = Q/S_{cc}$, la frecuencia de la oscilación se puede escribir

$$
f_0 = f\,\sqrt{\frac{S_{cc}}{Q}} = 50\sqrt{\frac{250}{6}} = 322.7\,\text{Hz}
$$

una fórmula práctica: la frecuencia de conexión de un banco crece con la potencia de cortocircuito de la barra y baja con el tamaño del banco.

*b) Corriente y tensión.*
Con $\zeta = 0.0077$, las fórmulas del caso en reposo se aplican directamente.
La impedancia característica es $Z_0 = \sqrt{L_s/C} = 4.499\,\Omega$, y

$$
i_{\max} \approx \frac{V_m}{Z_0} = \frac{10\,778}{4.499} = 2396\,\text{A},
\qquad
v_{\max} = V_m\left(1 + e^{-\alpha\pi/\omega_d}\right) = 1.976\,V_m = 21.30\,\text{kV}
$$

El máximo exacto de la corriente es 2367 A, a los 0.77 ms: 6.4 veces el pico de la corriente nominal (371 A).
Sin amortiguamiento, esa relación sería exactamente $\sqrt{S_{cc}/Q} = 6.45$.
La tensión del banco llega casi al doble de la cresta de la red a los 1.55 ms.

![Gráfica de la conexión del banco durante 6 ms, modelo de cd. Arriba, la corriente comienza en cero, llega a 2.37 kA a los 0.77 ms y oscila a 323 Hz; una línea marca el pico nominal de 0.37 kA. Abajo, la tensión del banco comienza en cero, llega a 21.30 kV a los 1.55 ms, casi el doble de Vm = 10.78 kV, y oscila alrededor de Vm.](img/cap08/grafica-conexion-banco.png)

La corriente está un cuarto de período adelantada respecto de la tensión: es máxima cuando el banco pasa por $V_m$ y se anula en el pico de tensión.

*c) Con carga residual.*
Si el banco conserva $-V_m$, la tensión que impulsa la corriente es $V_m - (-V_m) = 2V_m$: la corriente se duplica (4734 A) y la tensión oscila alrededor de $V_m$ con una amplitud inicial de $2V_m$, hasta 2.95 $V_m$ = 31.8 kV.
Por eso los bancos tienen un bloqueo que impide reconectarlos hasta que el resistor de descarga del capítulo 7 baje la tensión residual.

*d) Verificación con la fuente senoidal.*
Un análisis `.tran` en ngspice con la fuente $V_m\cos\omega t$, cerrando en $t = 0$, da un primer pico de corriente de 2335 A a los 0.76 ms y una tensión máxima de 20.58 kV = 1.909 $V_m$ a los 1.51 ms (la integración numérica da el mismo resultado).
El modelo de cd sobrestima la tensión en 3.5 %, porque en 1.5 ms la fuente real ya bajó a $\cos(2\pi \cdot 50 \cdot 1.51\,\text{ms}) = 0.89$ de su pico; para la corriente, el error es de 1.3 %.
La misma simulación con el modelo de cd reproduce 2367 A y 21.30 kV, y con el banco a $-V_m$, 4734 A y 31.8 kV (el circuito del código del ejemplo).

*Interpretación.*
En una red real la oscilación se amortigua mucho antes que con $\alpha = 15.7\,\text{s}^{-1}$, porque las cargas conectadas a la barra también disipan; aun así, la sobretensión de casi 2 por unidad en el primer medio ciclo de la oscilación es la que viaja por la red y la que llega a las demás instalaciones.
Para reducirla se usan interruptores con cierre sincronizado (que cierran cuando la tensión pasa por cero, y entonces el escalón es casi nulo) o resistores o reactores de preinserción.
Comparado con el ejemplo propio 8.3, la conexión de un banco solo es siete veces menos severa que la *back-to-back*: aquí la corriente la limita la inductancia de la red, de milihenrios, y allá sólo la de las barras, de microhenrios.

??? example "Código del ejemplo propio 8.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/propio_8_4.cir"
        ```

    === "Python"

        ```python title="propio_8_4.py"
        --8<-- "src/course/apuntes/cap08/propio_8_4.py"
        ```

    === "Octave"

        ```matlab title="propio_8_4.m"
        --8<-- "src/course/apuntes/cap08/propio_8_4.m"
        ```

*Libro: sección 8.5, ecuaciones (8.39)–(8.45), figuras 8.18–8.21, ejemplo 8.7, pp. 331–336.*

## 8.6 Respuesta escalón de un circuito RLC en paralelo

### La ecuación con fuente

El dual del caso anterior es la figura 8.22: una fuente de corriente de cd $I_s$, que un interruptor deja de cortocircuitar en $t = 0$, alimenta un *RLC* en paralelo.
Ahora conviene buscar la corriente $i$ del inductor, cuyo valor final es evidente.

![Figura 8.22: fuente de corriente Is, interruptor en paralelo con ella que se abre en t = 0, y R, L y C en paralelo; la corriente i baja por el inductor y v es la tensión común, positiva arriba.](img/cap08/fig-8-22.png)

La LCK en el nodo superior, para $t > 0$, es

$$
\frac{v}{R} + i + C\,\frac{dv}{dt} = I_s
\tag{8.46}
$$

y con $v = L\,di/dt$, dividiendo por $LC$,

$$
\frac{d^2 i}{dt^2} + \frac{1}{RC}\,\frac{di}{dt} + \frac{i}{LC} = \frac{I_s}{LC}
\tag{8.47}
$$

con la misma ecuación característica que (8.29).
La solución se separa en una parte natural, que se extingue, y una forzada, que es el valor final:

$$
i(t) = i_t(t) + i_{ss}(t)
\tag{8.48}
$$

En régimen de cd el inductor es un cortocircuito y conduce toda la corriente de la fuente, $i_{ss} = i(\infty) = I_s$:

$$
i(t) =
\begin{cases}
I_s + A_1 e^{s_1 t} + A_2 e^{s_2 t} & \text{(sobreamortiguado)} \\
I_s + (A_1 + A_2 t)\,e^{-\alpha t} & \text{(críticamente amortiguado)} \\
I_s + (A_1\cos\omega_d t + A_2\,\text{sen}\,\omega_d t)\,e^{-\alpha t} & \text{(subamortiguado)}
\end{cases}
\tag{8.49}
$$

Las constantes se obtienen de $i(0)$ y de $di(0)/dt = v(0)/L$.
Después, $v = L\,di/dt$ (la misma tensión para los tres elementos), $i_R = v/R$ e $i_C = C\,dv/dt$.
Igual que en el serie, cualquier variable se puede buscar directamente,

$$
x(t) = x_{ss}(t) + x_t(t)
\tag{8.50}
$$

con su propio valor final y sus propias condiciones iniciales.

### El caso en reposo

El caso que parte del reposo es el dual del de la sección 8.5.
Con $i(0) = 0$ y $v(0) = 0$, y una respuesta subamortiguada, el valor inicial da $A_1 = -I_s$ y la derivada inicial, $-\alpha A_1 + \omega_d A_2 = v(0)/L = 0$, da $A_2 = -\alpha I_s/\omega_d$:

$$
i(t) = I_s\left[1 - e^{-\alpha t}\left(\cos\omega_d t + \frac{\alpha}{\omega_d}\,\text{sen}\,\omega_d t\right)\right],
\qquad
v(t) = L\,\frac{di}{dt} = \frac{I_s}{\omega_d C}\,e^{-\alpha t}\,\text{sen}\,\omega_d t
$$

La derivada del corchete es la misma de la sección 8.5, y el factor $L\omega_0^2$ que resulta es $1/C$.
La corriente del inductor llega a $I_s(1 + e^{-\alpha\pi/\omega_d})$ en $t = \pi/\omega_d$, y la tensión común queda acotada por $I_s\sqrt{L/C}$: en el circuito en paralelo la impedancia característica acota una tensión y no una corriente.
El ejemplo propio 8.5, el del filtro *LC*, es este caso.

### Ejemplo 8.8 del libro: respuesta escalón de un RLC en paralelo

En la figura 8.23 (pp. 337–339), una fuente de corriente de 4 A está en paralelo con un inductor de 20 H; un interruptor que se cierra en $t = 0$ los une con un resistor de 20 Ω a tierra, un capacitor de 8 mF a tierra y otro resistor de 20 Ω en serie con una fuente $30u(-t)$ V.
Se piden la corriente $i(t)$ del inductor y la corriente $i_R(t)$ del resistor de 20 Ω que va a tierra.

![Figura 8.23: fuente de corriente de 4 A hacia arriba, en paralelo con el inductor de 20 H, por el que baja la corriente i; un interruptor que se cierra en t = 0 en la rama superior; después, a tierra, el resistor de 20 Ω, con la corriente iR hacia abajo, y el capacitor de 8 mF con la tensión v positiva arriba; a la derecha, otro resistor de 20 Ω en serie con la fuente 30u(−t) V, con el + arriba.](img/cap08/fig-8-23.png)

*Planteo.*
Para $t < 0$ el interruptor abierto separa dos circuitos independientes, los dos en régimen.
A la izquierda, el inductor es un cortocircuito y conduce toda la corriente de la fuente.
A la derecha, la fuente $30u(-t)$ vale 30 V y alimenta los dos resistores en serie; el capacitor, abierto, tiene la tensión del resistor que va a tierra.
Para $t > 0$ el interruptor une las dos partes y la fuente de tensión vale cero, es decir, es un cortocircuito: su resistor en serie también queda a tierra, en paralelo con el otro.
Resulta el *RLC* en paralelo con fuente de corriente de la figura 8.22, con $R = 20 \parallel 20 = 10\,\Omega$ e $I_s = 4\,\text{A}$.

*Ecuaciones.*
Los valores iniciales, la derivada inicial y el valor final son

$$
i(0) = 4\,\text{A},
\qquad
v(0) = \frac{20}{20 + 20} \cdot 30,
\qquad
\frac{di(0)}{dt} = \frac{v(0)}{L},
\qquad
i(\infty) = I_s = 4\,\text{A}
$$

y los parámetros,

$$
\alpha = \frac{1}{2 \cdot 10 \cdot 8 \times 10^{-3}} = 6.25\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{20 \cdot 8 \times 10^{-3}}} = 2.5\,\text{rad/s}
$$

*Solución.*
La tensión inicial es $v(0) = 15\,\text{V}$ y la pendiente inicial, $di(0)/dt = 15/20 = 0.75\,\text{A/s}$.
Como $\alpha > \omega_0$, el caso es sobreamortiguado, con $\alpha^2 - \omega_0^2 = 39.0625 - 6.25 = 32.8125$:

$$
s_{1,2} = -6.25 \pm 5.7282
\quad\Rightarrow\quad
s_1 = -11.978,
\qquad
s_2 = -0.5218
$$

De (8.49), $i = 4 + A_1e^{-11.978t} + A_2e^{-0.5218t}$.
El valor inicial, $4 + A_1 + A_2 = 4$, da $A_1 = -A_2$; la derivada en cero, $-11.978A_1 - 0.5218A_2 = 0.75$, queda $(11.978 - 0.5218)A_2 = 0.75$, de donde $A_2 = 0.75/11.456 = 0.0655$:

$$
i(t) = 4 + 0.0655\left(e^{-0.5218t} - e^{-11.978t}\right)\,\text{A},
\qquad t > 0
$$

La tensión común es $v = L\,di/dt = 15.68\,e^{-11.978t} - 0.683\,e^{-0.5218t}\,\text{V}$, y la corriente del resistor de 20 Ω,

$$
i_R(t) = \frac{v}{20} = 0.784\,e^{-11.978t} - 0.0342\,e^{-0.5218t}\,\text{A}
$$

(el libro, con $A_2$ ya redondeado a 0.0655, da 0.785).

*Verificación.*
La tensión reproduce su valor inicial: $15.68 - 0.683 = 15.00\,\text{V}$.
La LCK en $0^+$ da la corriente del capacitor, $4 - 15/10 - 4 = -1.5\,\text{A}$, y con ella $dv(0^+)/dt = -1.5/0.008 = -187.5\,\text{V/s}$; la expresión de $v$ da $-11.9782 \cdot 15.6832 + 0.52178 \cdot 0.68317 = -187.5\,\text{V/s}$.
Por energía: el inductor empieza y termina con 4 A, y la fuente de corriente entrega $4\int v\,dt = 4L\,[i(\infty) - i(0)] = 0$, de modo que los resistores deben disipar la energía inicial del capacitor, $\tfrac{1}{2}(0.008)(15^2) = 0.9\,\text{J}$.
La integral de $v^2/10$ entre 0 e infinito da 0.9000 J.

*Interpretación.*
La corriente del inductor casi no se aparta de 4 A: sube hasta 4.054 A a los 0.27 s y vuelve con la constante de tiempo lenta, $1/0.5218 = 1.92\,\text{s}$.
El capacitor se descarga con la raíz rápida, cuya constante de tiempo, $1/11.978 = 0.083\,\text{s}$, es casi $RC = 0.08\,\text{s}$.
Después la tensión queda levemente negativa (el término $-0.683\,e^{-0.5218t}$), porque $v = L\,di/dt$ y la corriente del inductor está volviendo a 4 A.
La resistencia crítica es $\tfrac{1}{2}\sqrt{L/C} = 25\,\Omega$ y los 10 Ω dan $\zeta = 2.5$.

??? example "Código del ejemplo 8.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_8.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_8.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_8.m"
        ```

#### Problema de práctica 8.8: un LC en paralelo sin resistor

En el circuito de la figura 8.24 una fuente $20u(t)$ A alimenta un capacitor de 0.2 F (tensión $v$) y un inductor de 5 H (corriente $i$ hacia abajo), en paralelo y sin resistor; se piden $i(t)$ y $v(t)$ para $t > 0$ (p. 339).
Respuesta del libro: $i(t) = 20(1 - \cos t)$ A y $v(t) = 100\,\text{sen}\,t$ V.

![Circuito del problema de práctica 8.8: fuente de corriente 20u(t) A hacia arriba; el capacitor de 0.2 F, con v positiva arriba, y el inductor de 5 H, con la corriente i hacia abajo, en paralelo.](img/cap08/fig-8-24.png)

*Planteo.*
Antes del escalón no hay fuente y los dos elementos están descargados: $i(0) = 0$ y $v(0) = 0$.
Para $t > 0$ es el *RLC* en paralelo de la figura 8.22 con $R \to \infty$: $\alpha = 0$, y la corriente del inductor tiende a $I_s = 20\,\text{A}$.

*Ecuaciones.*
De (8.47) sin el término del resistor,

$$
\frac{d^2 i}{dt^2} + \frac{i}{LC} = \frac{20}{LC},
\qquad
\omega_0 = \frac{1}{\sqrt{5 \cdot 0.2}} = 1\,\text{rad/s},
\qquad
\frac{di(0)}{dt} = \frac{v(0)}{L} = 0
$$

*Solución.*
Con $\alpha = 0$ es $\omega_d = \omega_0$ y $i = 20 + A\cos t + B\,\text{sen}\,t$; el valor inicial da $A = -20$ y la derivada en cero, $B = 0$:

$$
i(t) = 20\left(1 - \cos t\right)\,\text{A},
\qquad
v(t) = L\,\frac{di}{dt} = 5 \cdot 20\,\text{sen}\,t = 100\,\text{sen}\,t\,\text{V},
\qquad t > 0
$$

Sin resistor la oscilación no se atenúa: la corriente oscila entre 0 y 40 A alrededor de su valor final.

*Verificación.*
La LCK, $C\,dv/dt + i = 20$, se cumple: $0.2 \cdot 100\cos t + 20 - 20\cos t = 20$.
Por energía, en $t = \pi$ el capacitor está descargado y el inductor conduce 40 A, $\tfrac{1}{2}(5)(40^2) = 4000\,\text{J}$; la fuente entregó $\int_0^\pi 20 \cdot 100\,\text{sen}\,t\,dt = 4000\,\text{J}$.
Un análisis `.tran` en ngspice, con integración trapezoidal (la de Gear amortigua levemente una oscilación sin pérdidas), da $i(1\,\text{s}) = 9.19395\,\text{A}$, $v(1\,\text{s}) = 84.1471\,\text{V}$ y una corriente máxima de 40.0 A.

??? example "Código del problema de práctica 8.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_8.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_8.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_8.m"
        ```

### Ejemplo propio 8.5: filtro *LC* de un enlace de cd ante un escalón de carga

Un convertidor (el inversor de un sistema de baterías, por ejemplo) toma su energía de un bus de 800 V a través de un filtro *LC*: un inductor de 1 mH en serie y un capacitor de 2 mF entre el bus del convertidor y tierra.
Para amortiguar el filtro, en paralelo con el inductor hay un resistor de 0.5 Ω, que en régimen no disipa potencia porque el inductor lo cortocircuita.
El convertidor está en vacío y en $t = 0$ empieza a tomar 100 A.
Los valores son supuestos, elegidos para que los cálculos den valores redondos; no corresponden a un equipo determinado.

| Elemento | Entre | Valor |
|:--|:--|:--|
| Fuente de cd ideal | $s$ y tierra | 800 V |
| Inductor $L$ | $s$ y $o$ | 1 mH |
| Resistor $R_d$ | $s$ y $o$ | 0.5 Ω |
| Capacitor $C$ | $o$ y tierra | 2 mF |
| Carga (fuente de corriente) | de $o$ a tierra | $100\,u(t)$ A |

![Esquema del ejemplo propio 8.5, el filtro LC: a la izquierda, el bus de cd, una fuente de 800 V con el + arriba, entre tierra y el nodo s; entre s y o, en paralelo, el inductor L = 1 mH arriba, con la corriente i hacia o, y el resistor Rd = 0.5 Ω abajo, con la tensión v positiva del lado de s; del nodo o a tierra, el capacitor C = 2 mF con vo positiva arriba y, a la derecha, la carga del convertidor, una fuente de corriente de 100u(t) A que baja de o a tierra.](img/cap08/esquema-filtro-lc.png)

- a) Mostrar que la corriente del inductor obedece a la ecuación del *RLC* en paralelo con fuente de corriente.
- b) Calcular la corriente del inductor y la tensión $v_o$ de la carga.
- c) Calcular la caída máxima de la tensión y compararla con el filtro sin resistor y con el resistor que da amortiguamiento crítico.

*Planteo.*
El bus es una fuente de tensión constante y el convertidor, una fuente de corriente que salta de 0 a 100 A.
Antes del escalón no circula corriente y el capacitor está a 800 V; la variable de estado que conviene es la corriente del inductor.

*a) El circuito equivalente.*
Sea $v = 800 - v_o$ la tensión sobre el paralelo de $L$ y $R_d$, positiva del lado del bus.
La LCK en el nodo $o$ establece que la corriente que llega por $L$ y $R_d$ se reparte entre el capacitor y la carga: $i + v/R_d = C\,dv_o/dt + I_o$.
Como la fuente de 800 V es constante, $dv_o/dt = -dv/dt$, y queda

$$
\frac{v}{R_d} + i + C\,\frac{dv}{dt} = I_o
$$

que es (8.46) con $R = R_d$ e $I_s = I_o$.
Con la fuente de tensión apagada (un cortocircuito), $L$, $R_d$ y $C$ quedan los tres entre el nodo $o$ y tierra: un *RLC* en paralelo.

*b) La respuesta.*
Antes del escalón, $i(0) = 0$ y $v(0) = 0$ (el capacitor está a 800 V), de modo que $di(0)/dt = v(0)/L = 0$.

$$
\alpha = \frac{1}{2R_dC} = \frac{1}{2 \cdot 0.5 \cdot 2 \times 10^{-3}} = 500\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{10^{-3} \cdot 2 \times 10^{-3}}} = 707.1\,\text{rad/s},
\qquad
\omega_d = \sqrt{707.1^2 - 500^2} = 500\,\text{rad/s}
$$

El caso es subamortiguado, con $\zeta = 0.707$: la oscilación amortiguada tiene $\omega_d = 500\,\text{rad/s}$, es decir 79.6 Hz, por debajo de los 112.5 Hz de $\omega_0$.
De (8.49), $i = 100 + e^{-500t}(A_1\cos 500t + A_2\,\text{sen}\,500t)$; $i(0) = 0$ da $A_1 = -100$ y $di(0)/dt = -500A_1 + 500A_2 = 0$ da $A_2 = -100$:

$$
i(t) = 100 - 100\,e^{-500t}\left(\cos 500t + \text{sen}\,500t\right)\,\text{A}
$$

$$
v(t) = L\,\frac{di}{dt} = 100\,e^{-500t}\,\text{sen}\,500t\,\text{V},
\qquad
v_o(t) = 800 - 100\,e^{-500t}\,\text{sen}\,500t\,\text{V}
$$

En el instante del escalón la carga se alimenta toda del capacitor (el inductor no puede cambiar su corriente bruscamente), y la tensión empieza a caer; la corriente del inductor sube, la caída se detiene y la tensión vuelve a 800 V.

*c) Caída máxima.*
La derivada de $e^{-500t}\,\text{sen}\,500t$ se anula cuando $\tan 500t = 1$, es decir en $t = \pi/2000 = 1.571\,\text{ms}$:

$$
\Delta v_{\max} = 100\,e^{-\pi/4}\,\text{sen}\,\frac{\pi}{4} = 32.24\,\text{V}
$$

un 4.0 % de la tensión del bus.
La corriente del inductor llega a $100(1 + e^{-\pi}) = 104.3\,\text{A}$ a los 6.28 ms: un sobrepaso de 4.3 %.

| Filtro | $\zeta$ | Caída máxima | Comportamiento |
|:--|:--|:--|:--|
| Sin $R_d$ | 0 | $I_oZ_0 = 100\sqrt{L/C} = 70.7\,\text{V}$ | oscila a 112.5 Hz sin atenuarse |
| $R_d = 0.5\,\Omega$ | 0.707 | 32.2 V | una sola oscilación visible |
| $R_d = \tfrac{1}{2}\sqrt{L/C} = 0.354\,\Omega$ | 1 | 26.0 V | crítico, sin oscilación |

En el caso crítico, $v = (I_o/C)\,t\,e^{-\alpha t}$ con $\alpha = \omega_0$, y su máximo es $I_o/(Ce\,\omega_0) = 26.0\,\text{V}$, a los 1.41 ms.

![Gráfica de la tensión vo de la carga durante 20 ms tras el escalón de 100 A. Sin Rd oscila entre 729 y 871 V sin apagarse; con Rd = 0.5 Ω baja a 767.8 V a los 1.57 ms y vuelve a 800 V con una sola oscilación visible; con Rd = 0.354 Ω baja a 774 V y vuelve sin oscilar.](img/cap08/grafica-filtro-lc.png)

En la gráfica, el caso crítico es el que menos cae y no tiene sobrepaso; con 0.5 Ω la tensión cae 6 V más y, al volver, sobrepasa el valor final en sólo 1.4 V (a los 7.85 ms); sin resistor, la oscilación de ±70.7 V no se atenúa.

*Verificación.*
La integración numérica del circuito y un análisis `.tran` en ngspice dan una tensión mínima de 767.76 V a los 1.57 ms y una corriente máxima del inductor de 104.32 A; con $R_d = 0.354\,\Omega$, la caída máxima en ngspice es de 26.01 V.

*Verificación por energía.*
El resistor de amortiguamiento disipa en total $\int_0^\infty v^2/R_d\,dt = 5.000\,\text{J}$, exactamente $\tfrac{1}{2}LI_o^2$.
El resultado no es casual.
La fuente de 800 V entrega lo mismo que si la tensión de la carga no hubiera variado, porque la carga que el capacitor cede al principio la recupera al final.
La carga, en cambio, recibe $I_o\int_0^\infty v\,dt = I_o\,L\,i(\infty) = LI_o^2$ menos que con tensión constante.
De esa diferencia, $\tfrac{1}{2}LI_o^2$ queda almacenada en el inductor y el resto, $\tfrac{1}{2}LI_o^2$, se disipa en $R_d$, cualquiera sea su valor.

*Interpretación.*
Sin amortiguamiento, el filtro *LC* convierte cada escalón de carga en una oscilación permanente; con el control de un convertidor agregado, esa oscilación puede incluso crecer, porque un convertidor que regula su potencia se comporta, ante pequeñas variaciones, como una resistencia negativa.
Por eso los filtros de los convertidores se diseñan amortiguados (en este ejemplo, con $\zeta = 0.707$), y con el amortiguamiento ubicado donde no disipe en régimen.

??? example "Código del ejemplo propio 8.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/propio_8_5.cir"
        ```

    === "Python"

        ```python title="propio_8_5.py"
        --8<-- "src/course/apuntes/cap08/propio_8_5.py"
        ```

    === "Octave"

        ```matlab title="propio_8_5.m"
        --8<-- "src/course/apuntes/cap08/propio_8_5.m"
        ```

*Libro: sección 8.6, ecuaciones (8.46)–(8.50), figuras 8.22–8.24, ejemplo 8.8, pp. 336–339.*

## 8.7 Circuitos generales de segundo orden

### Los cuatro pasos

Con el serie y el paralelo resueltos, el mismo método sirve para cualquier circuito de segundo orden con fuentes constantes, tenga o no amplificadores operacionales.
Para una variable $x$ (tensión o corriente):

1. Obtener las condiciones iniciales $x(0)$ y $dx(0)/dt$ y el valor final $x(\infty)$, como en la sección 8.2.
2. Apagar las fuentes independientes, plantear la LCK y la LTK, llegar a una ecuación diferencial de segundo orden (o directamente a la ecuación característica) y escribir la respuesta transitoria $x_t$ con dos constantes, según el caso de amortiguamiento.
3. Tomar como respuesta forzada el valor final:

$$
x_{ss}(t) = x(\infty)
\tag{8.51}
$$

4. Sumar las dos,

$$
x(t) = x_t(t) + x_{ss}(t)
\tag{8.52}
$$

y ajustar las dos constantes con $x(0)$ y $dx(0)/dt$.

```mermaid
flowchart TD
    A["1. x(0), dx(0)/dt, x(∞)<br/>(sección 8.2)"] --> D
    B["2. Fuentes apagadas:<br/>ecuación característica, s1 y s2"] --> C{"¿α frente a ω0?"}
    C -->|"α > ω0"| C1["A1 e^(s1 t) + A2 e^(s2 t)"]
    C -->|"α = ω0"| C2["(A1 + A2 t) e^(−αt)"]
    C -->|"α < ω0"| C3["(A1 cos ωd t + A2 sen ωd t) e^(−αt)"]
    C1 --> D["4. x = x_t + x(∞)<br/>constantes con x(0) y dx(0)/dt"]
    C2 --> D
    C3 --> D
    E["3. x_ss = x(∞)"] --> D
```

Al apagar las fuentes, un circuito que parecía complicado suele reducirse a un *RLC* en serie o en paralelo, y entonces $\alpha$ y $\omega_0$ se obtienen de las fórmulas de las secciones 8.3 y 8.4; o a un circuito de primer orden, si los dos elementos de almacenamiento se pueden combinar, y entonces vale el capítulo 7.
Cuando no se reduce a ninguno de los dos, la ecuación característica se obtiene de las ecuaciones de lazo o de nodo con las derivadas reemplazadas por $s$ (y las integrales por $1/s$): es el **determinante** del sistema igualado a cero.
Ese reemplazo es una anticipación de la transformada de Laplace, con la que el libro vuelve sobre estos problemas en los capítulos 15 y 16.

### Ejemplo 8.9 del libro: un circuito que no es serie ni paralelo

En la figura 8.25 (pp. 339–341), una fuente de 12 V alimenta por un resistor de 4 Ω y un inductor de 1 H un nodo del que van a tierra un capacitor de 1/2 F y, a través de un interruptor que se cierra en $t = 0$, un resistor de 2 Ω.
Se piden la tensión $v(t)$ del capacitor y la corriente $i(t)$ del inductor para $t > 0$.

![Figura 8.25: fuente de 12 V con el + arriba; en la rama superior, el resistor de 4 Ω y el inductor de 1 H, con la corriente i hacia la derecha; desde ese nodo, a tierra, el resistor de 2 Ω en serie con un interruptor que se cierra en t = 0, y a la derecha el capacitor de 1/2 F con la tensión v positiva arriba.](img/cap08/fig-8-25.png)

*Planteo.*
Se siguen los cuatro pasos, con $v$ como variable.
Con el interruptor cerrado y la fuente apagada, el resistor de 4 Ω queda en serie con el inductor y el de 2 Ω en paralelo con el capacitor: el circuito no es un *RLC* en serie ni en paralelo, y la ecuación característica se obtiene de sus propias ecuaciones.
Se llama *a* al nodo común del inductor, el capacitor y el resistor de 2 Ω.

*Ecuaciones.*
Paso 1.
En $0^-$ el interruptor está abierto y el capacitor, en régimen, impide la corriente: $i(0^-) = 0$ y $v(0^-) = 12\,\text{V}$, que se mantienen en $0^+$.
La LCK en *a* para $t > 0$ reparte la corriente del inductor entre el resistor de 2 Ω y el capacitor:

$$
i = \frac{v}{2} + \frac{1}{2}\,\frac{dv}{dt}
$$

En $0^+$ da $0 = 12/2 + i_C(0^+)$, es decir $i_C(0^+) = -6\,\text{A}$: el capacitor entrega toda la corriente del resistor que se acaba de conectar, y

$$
\frac{dv(0^+)}{dt} = \frac{-6}{1/2} = -12\,\text{V/s}
$$

Al final, con el inductor en cortocircuito y el capacitor abierto, $i(\infty) = 12/(4 + 2) = 2\,\text{A}$ y $v(\infty) = 2 \cdot 2 = 4\,\text{V}$.

Paso 2.
Con la fuente apagada, la LTK del lazo izquierdo es

$$
4i + \frac{di}{dt} + v = 0
$$

Reemplazando las derivadas por $s$, la LCK queda $i = \tfrac{1}{2}(1 + s)\,v$ y la LTK, $(4 + s)\,i + v = 0$; al sustituir la primera en la segunda,

$$
\left[\tfrac{1}{2}(4 + s)(1 + s) + 1\right]v = 0
\quad\Rightarrow\quad
s^2 + 5s + 6 = 0
$$

con raíces $-2$ y $-3$: sobreamortiguado.
El libro llega a la misma ecuación sustituyendo en el dominio del tiempo, $v'' + 5v' + 6v = 0$.

Pasos 3 y 4.
La respuesta forzada es $v(\infty) = 4\,\text{V}$, y la completa, $v = 4 + Ae^{-2t} + Be^{-3t}$.

*Solución.*
Las condiciones son $4 + A + B = 12$ y $-2A - 3B = -12$; sumando a la segunda el doble de la primera queda $-B = 4$, de donde $B = -4$ y $A = 12$:

$$
v(t) = 4 + 12e^{-2t} - 4e^{-3t}\,\text{V},
\qquad t > 0
$$

La corriente se obtiene de la LCK en *a*, que vale también con la fuente encendida:

$$
i(t) = \frac{v}{2} + \frac{1}{2}\,\frac{dv}{dt} = 2 - 6e^{-2t} + 4e^{-3t}\,\text{A},
\qquad t > 0
$$

*Verificación.*
La LTK del lazo izquierdo con la fuente encendida, $12 = 4i + di/dt + v$, no se usó para obtener $i$ y debe cumplirse término a término.
Las constantes dan $4 \cdot 2 + 4 = 12$; los términos en $e^{-2t}$, $4(-6) + 12 + 12 = 0$; los términos en $e^{-3t}$, $4 \cdot 4 - 12 - 4 = 0$.
La corriente parte de $2 - 6 + 4 = 0$ con pendiente $12 - 12 = 0$, como corresponde a $v_L(0^+) = 12 - 4 \cdot 0 - 12 = 0$.
La integración numérica de las dos ecuaciones da $v(1\,\text{s}) = 5.425\,\text{V}$ e $i(1\,\text{s}) = 1.387\,\text{A}$, los valores de las fórmulas.

*Interpretación.*
Es la maniobra inversa de la del ejemplo 8.1, en un circuito con la misma disposición: allá se desconectaba el resistor en paralelo con el capacitor y aquí se conecta.
En $s^2 + 5s + 6$ se lee $\alpha = 2.5\,\text{s}^{-1}$ y $\omega_0 = \sqrt{6} = 2.449\,\text{rad/s}$, con $\zeta = 1.02$: un circuito casi crítico.
Ninguna de las dos fórmulas de $\alpha$ lo habría dado, porque aquí $2\alpha = R_1/L + 1/(R_2C) = 4 + 1$ reúne el término del serie y el del paralelo.

??? example "Código del ejemplo 8.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_9.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_9.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_9.m"
        ```

#### Problema de práctica 8.9: una fuente de corriente que se conecta

En el circuito de la figura 8.28 hay tres ramas entre el nodo superior y tierra: un resistor de 10 Ω en serie con un capacitor de 1/20 F (tensión $v$), una fuente de 2 A en serie con un interruptor que se cierra en $t = 0$, y un resistor de 4 Ω en serie con un inductor de 2 H (corriente $i$ hacia abajo).
Se piden $v$ e $i$ para $t > 0$ (p. 341).
Respuesta del libro: $v(t) = 8(1 - e^{-5t})$ V e $i(t) = 2(1 - e^{-5t})$ A.

![Circuito del problema de práctica 8.9: a la izquierda, el resistor de 10 Ω y el capacitor de 1/20 F, con v positiva arriba, en serie; al centro, la fuente de corriente de 2 A hacia arriba en serie con un interruptor que se cierra en t = 0; a la derecha, el resistor de 4 Ω y el inductor de 2 H, con la corriente i hacia abajo, en serie.](img/cap08/fig-8-28.png)

*Planteo.*
Para $t < 0$ la rama de la fuente está abierta: una fuente de corriente en serie con un interruptor abierto no entrega corriente, y el circuito está en reposo, $v(0) = 0$ e $i(0) = 0$.
Con la fuente apagada (abierta), el resistor de 10 Ω, el capacitor, el resistor de 4 Ω y el inductor forman un solo lazo: un *RLC* en serie con $R = 14\,\Omega$.

*Ecuaciones.*
En $0^+$ el inductor no conduce, de modo que los 2 A van a la rama del capacitor; la tensión del nodo superior es $10 \cdot 2 + v(0) = 20\,\text{V}$, y como el resistor de 4 Ω no conduce, toda ella cae en el inductor:

$$
\frac{dv(0^+)}{dt} = \frac{2}{1/20} = 40\,\text{V/s},
\qquad
\frac{di(0^+)}{dt} = \frac{20}{2} = 10\,\text{A/s}
$$

Al final los 2 A recorren la rama del inductor, y el capacitor queda a la tensión del nodo:

$$
i(\infty) = 2\,\text{A},
\qquad
v(\infty) = 4 \cdot 2 = 8\,\text{V}
$$

$$
\alpha = \frac{14}{2 \cdot 2} = 3.5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{2/20}} = 3.1623\,\text{rad/s}
$$

*Solución.*
Como $\alpha > \omega_0$, el caso es sobreamortiguado: $s_{1,2} = -3.5 \pm \sqrt{12.25 - 10} = -3.5 \pm 1.5$, es decir $-2$ y $-5$.
Con $v = 8 + A_1e^{-2t} + A_2e^{-5t}$, las condiciones son $A_1 + A_2 = -8$ y $-2A_1 - 5A_2 = 40$, de donde $A_2 = -8$ y $A_1 = 0$.
Con $i = 2 + B_1e^{-2t} + B_2e^{-5t}$, son $B_1 + B_2 = -2$ y $-2B_1 - 5B_2 = 10$, de donde $B_2 = -2$ y $B_1 = 0$:

$$
v(t) = 8\left(1 - e^{-5t}\right)\,\text{V},
\qquad
i(t) = 2\left(1 - e^{-5t}\right)\,\text{A},
\qquad t > 0
$$

Las condiciones iniciales no excitan la raíz $-2$, y las dos respuestas tienen la forma de las de un circuito de primer orden.

*Verificación.*
La LCK del nodo superior, $C\,dv/dt + i = 2$, se cumple: $\tfrac{1}{20} \cdot 40e^{-5t} + 2 - 2e^{-5t} = 2$.
Las dos ramas tienen la misma tensión, $10\,C\,dv/dt + v = 4i + 2\,di/dt$: a la izquierda $20e^{-5t} + 8 - 8e^{-5t}$, a la derecha $8 - 8e^{-5t} + 20e^{-5t}$, las dos iguales a $8 + 12e^{-5t}$.
Un análisis `.tran` en ngspice, con la corriente de la fuente llevada de 0 a 2 A en 1 ns, da $v(0.2\,\text{s}) = 5.05696\,\text{V}$ e $i(0.2\,\text{s}) = 1.26424\,\text{A}$, los valores de las fórmulas, y 8 V y 2 A a los 3 s.

??? example "Código del problema de práctica 8.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_9.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_9.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_9.m"
        ```

### Ejemplo 8.10 del libro: dos inductores

En la figura 8.29 (pp. 341–343), una fuente $7u(t)$ V alimenta un resistor de 3 Ω y un inductor de 1/2 H, que llegan a un resistor de 1 Ω (tensión $v_o$) en paralelo con un inductor de 1/5 H.
Se pide $v_o(t)$ para $t > 0$.

![Figura 8.29: fuente 7u(t) V, resistor de 3 Ω e inductor de 1/2 H en la rama superior; resistor de 1 Ω vertical con vo positiva arriba; inductor de 1/5 H a la derecha; corrientes de lazo i1 e i2 en sentido horario.](img/cap08/fig-8-29.png)

Los dos inductores no se pueden combinar (el resistor de 1 Ω los separa), así que el circuito es de segundo orden aunque no tenga capacitores.
El libro obtiene primero $i_1$ e $i_2$ y de ellas $v_o$; aquí se busca $v_o$ directamente y la ecuación característica se obtiene del determinante de las ecuaciones de lazo.

*Ecuación característica.*
Con la fuente apagada, las ecuaciones de lazo, con las derivadas reemplazadas por $s$, son

$$
\left(4 + \tfrac{1}{2}s\right)i_1 - i_2 = 0,
\qquad
-i_1 + \left(1 + \tfrac{1}{5}s\right)i_2 = 0
$$

y el determinante igualado a cero es

$$
\left(4 + \tfrac{1}{2}s\right)\left(1 + \tfrac{1}{5}s\right) - 1 = \tfrac{1}{10}s^2 + 1.3s + 3 = 0
\quad\Rightarrow\quad
s^2 + 13s + 30 = 0
$$

con raíces $-3$ y $-10$: sobreamortiguado.

*Condiciones de $v_o$.*
Las corrientes de los inductores parten de cero, así que $v_o(0^+) = 1 \cdot (i_1 - i_2) = 0$.
El inductor de 1/5 H tiene la tensión $v_o$, nula, y su corriente no cambia: $di_2(0^+)/dt = 0$.
Por el de 1/2 H, la LTK del lazo izquierdo da $7 = 3 \cdot 0 + v_{L1} + 0$, y $di_1(0^+)/dt = 7/(1/2) = 14\,\text{A/s}$.
Entonces

$$
\frac{dv_o(0^+)}{dt} = \frac{di_1(0^+)}{dt} - \frac{di_2(0^+)}{dt} = 14\,\text{V/s}
$$

Al final, el inductor de 1/5 H pone en cortocircuito al resistor de 1 Ω: $v_o(\infty) = 0$ (y por los dos inductores circulan $7/3\,\text{A}$).

*Solución.*
$v_o = Ae^{-3t} + Be^{-10t}$, con $A + B = 0$ y $-3A - 10B = 14$, de donde $A = 2$ y $B = -2$:

$$
v_o(t) = 2\left(e^{-3t} - e^{-10t}\right)\,\text{V},
\qquad t > 0
$$

*Verificación.*
La integración numérica de las dos ecuaciones de lazo da los mismos valores ($v_o = 0.7459\,\text{V}$ a los 0.1 s, 0.4328 V a los 0.5 s), y también $i_1 = \tfrac{7}{3} - \tfrac{4}{3}e^{-3t} - e^{-10t}$ A, la expresión del libro.
La tensión es máxima cuando $3e^{-3t} = 10e^{-10t}$, en $t = \ln(10/3)/7 = 0.172\,\text{s}$, y vale 0.836 V; ngspice da 0.8357 V a los 0.172 s.

*Interpretación.*
La tensión $v_o$ es un pulso: parte de cero, porque los inductores no conducen corriente al principio, y vuelve a cero, porque al final el inductor de 1/5 H cortocircuita el resistor.
Las dos raíces reales dan dos constantes de tiempo, 1/3 s y 1/10 s, que no son las de ningún inductor por separado (cada uno con los resistores de su lazo tendría $0.5/4 = 0.125\,\text{s}$ y $0.2/1 = 0.2\,\text{s}$): el resistor común acopla los dos inductores, y las raíces son propiedades del circuito entero, más separadas entre sí que esos dos valores.

??? example "Código del ejemplo 8.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_10.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_10.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_10.m"
        ```

#### Problema de práctica 8.10: dos capacitores separados por un resistor

En el circuito de la figura 8.32 una fuente $5u(t)$ V alimenta, a través de un resistor de 1 Ω, el nodo $v_1$, con un capacitor de 1/2 F a tierra; otro resistor de 1 Ω (tensión $v_o$, positiva del lado de $v_1$) lleva al nodo $v_2$, con un capacitor de 1/3 F a tierra.
Se pide $v_o(t)$ para $t > 0$, con la sugerencia de hallar primero $v_1$ y $v_2$ (p. 343).
Respuesta del libro: $v_o(t) = 2(e^{-t} - e^{-6t})$ V, $t > 0$.

![Circuito del problema de práctica 8.10: fuente 5u(t) V con el + arriba; resistor de 1 Ω hasta el nodo v1, con el capacitor de 1/2 F a tierra; otro resistor de 1 Ω, con vo positiva a la izquierda, hasta el nodo v2, con el capacitor de 1/3 F a tierra.](img/cap08/fig-8-32.png)

*Planteo.*
Dos capacitores que un resistor separa no se pueden combinar: el circuito es de segundo orden, sin inductores.
Antes del escalón los capacitores están descargados, y al final no circula corriente, de modo que $v_1(\infty) = v_2(\infty) = 5\,\text{V}$ y $v_o(\infty) = 0$.
La ecuación característica se obtiene del determinante de las dos LCK con la fuente apagada.

*Ecuaciones.*
Las LCK de los nodos $v_1$ y $v_2$ son

$$
\frac{v_s - v_1}{1} = \frac{1}{2}\,\frac{dv_1}{dt} + \frac{v_1 - v_2}{1},
\qquad
\frac{v_1 - v_2}{1} = \frac{1}{3}\,\frac{dv_2}{dt}
$$

y con $v_s = 0$ y las derivadas reemplazadas por $s$,

$$
\left(2 + \tfrac{1}{2}s\right)\left(1 + \tfrac{1}{3}s\right) - 1 = \tfrac{1}{6}s^2 + \tfrac{7}{6}s + 1 = 0
\quad\Rightarrow\quad
s^2 + 7s + 6 = 0
$$

con raíces $-1$ y $-6$: sobreamortiguado.
En $0^+$, $v_o(0^+) = 0$; por el primer resistor entran 5 A, que van al capacitor de 1/2 F, y el de 1/3 F no recibe corriente:

$$
\frac{dv_o(0^+)}{dt} = \frac{dv_1(0^+)}{dt} - \frac{dv_2(0^+)}{dt} = \frac{5}{1/2} - 0 = 10\,\text{V/s}
$$

*Solución.*
Con $v_o = Ae^{-t} + Be^{-6t}$, las condiciones son $A + B = 0$ y $-A - 6B = 10$, de donde $A = 2$ y $B = -2$:

$$
v_o(t) = 2\left(e^{-t} - e^{-6t}\right)\,\text{V},
\qquad t > 0
$$

*Verificación.*
Siguiendo la sugerencia: la segunda LCK da $dv_2/dt = 3v_o$, y con $v_2(0) = 0$, $v_2 = 5 - 6e^{-t} + e^{-6t}$ V; entonces $v_1 = v_2 + v_o = 5 - 4e^{-t} - e^{-6t}$ V, que también parte de cero.
La primera LCK, que no se usó, se cumple término a término: por el resistor de la fuente entran $4e^{-t} + e^{-6t}$, y salen $\tfrac{1}{2}(4e^{-t} + 6e^{-6t}) = 2e^{-t} + 3e^{-6t}$ por el capacitor y $v_o = 2e^{-t} - 2e^{-6t}$ por el segundo resistor.
Un análisis `.tran` en ngspice da $v_o(0.5\,\text{s}) = 1.11349\,\text{V}$ y $v_o(2\,\text{s}) = 0.270658\,\text{V}$, los valores de la fórmula.

??? example "Código del problema de práctica 8.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_10.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_10.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_10.m"
        ```

### Ejemplo propio 8.7: tensión transitoria de restablecimiento al despejar una falla

El interruptor de un alimentador de la barra de 13.2 kV del ejemplo propio 8.4 ($S_{cc} = 250\,\text{MVA}$, $L_s = 2.2185\,\text{mH}$) despeja una falla franca en sus propios bornes.
Del lado de la barra hay una capacidad a tierra de 20 nF (barras, aisladores pasantes, transformadores de medición) y el efecto amortiguador de las cargas y las líneas conectadas se representa con una resistencia de 1000 Ω a tierra.
Se trabaja con el equivalente por fase, sin la resistencia de la fuente.
La capacidad y la resistencia son valores supuestos, de un orden razonable para una barra de media tensión; el resultado sirve para ver la forma y el orden de magnitud, no para elegir un interruptor.

- a) Explicar por qué, en el instante en que el interruptor corta, la tensión de la fuente está en su pico.
- b) Calcular la tensión que aparece entre los contactos (la tensión transitoria de restablecimiento, TTR o TRV por sus siglas en inglés): su pico, el instante del pico y la velocidad media de crecimiento.
- c) Ver cómo cambia el pico con la resistencia de amortiguamiento.

![Esquema del ejemplo propio 8.7, por fase, el corte de la falla con el modelo de cd: a la izquierda, la red como una fuente de cd Vm = 10.778 kV con el + arriba y, en serie, su inductancia Ls = 2.2185 mH hasta el nodo de la barra; de la barra a tierra, el capacitor C = 20 nF y el resistor R = 1000 Ω en paralelo; a la derecha de la barra, el interruptor que se abre en t = 0, con la tensión v entre sus contactos positiva del lado de la barra, y después la falla franca, un conductor a tierra.](img/cap08/esquema-ttr.png)

*Planteo.*
Se trabaja con el equivalente por fase y se reemplaza la fuente por su valor en el instante del corte; el transitorio es la respuesta escalón del circuito que queda al abrirse el interruptor.

*a) El instante del corte.*
La corriente de falla, limitada por la inductancia de la red, es $V_m/(\omega L_s) = 15.46\,\text{kA}$ de pico (10.93 kA eficaces) y atrasa 90° respecto de la tensión.
El arco del interruptor se extingue cuando la corriente pasa por cero, y en ese instante la tensión de la fuente está en su pico, $V_m = 10.778\,\text{kV}$.
Inmediatamente antes, la falla mantenía la barra a 0 V; inmediatamente después, la barra queda unida a la fuente sólo a través de $L_s$, y el lado de la falla sigue a 0 V.
La tensión entre los contactos es la tensión de la barra.

*b) El circuito y su respuesta.*
Durante las decenas de microsegundos que dura el transitorio, la fuente casi no cambia y se la reemplaza por una de cd de valor $V_m$.
El circuito es la fuente, $L_s$ y, en el nodo de la barra, $C$ y $R$ en paralelo a tierra: no es un *RLC* serie ni paralelo, pero **con la fuente apagada** $L_s$, $C$ y $R$ quedan en paralelo, y la ecuación característica es la del *RLC* en paralelo:

$$
\alpha = \frac{1}{2RC} = 25\,000\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{L_sC}} = 150\,126\,\text{rad/s}\ (23.9\,\text{kHz}),
\qquad
\zeta = 0.167
$$

con $\omega_d = 148\,030\,\text{rad/s}$.
Las condiciones son $v(0) = 0$ (la falla la tenía a cero), $dv(0)/dt = [i_L(0) - v(0)/R]/C = 0$ (la corriente del inductor era nula) y $v(\infty) = V_m$.
Es la misma forma que la conexión de un capacitor en reposo del ejemplo propio 8.4:

$$
v(t) = V_m\left[1 - e^{-\alpha t}\left(\cos\omega_d t + \frac{\alpha}{\omega_d}\,\text{sen}\,\omega_d t\right)\right]
$$

El pico está en $t = \pi/\omega_d = 21.2\,\mu\text{s}$ y vale

$$
v_{\max} = V_m\left(1 + e^{-\alpha\pi/\omega_d}\right) = 1.588\,V_m = 17.12\,\text{kV}
$$

La velocidad media de crecimiento hasta el pico es $17.12\,\text{kV}/21.2\,\mu\text{s} = 0.81\,\text{kV/µs}$.
El cociente $v_{\max}/V_m$ se llama **factor de amplitud** de la TTR.

*c) Efecto del amortiguamiento.*
Sin resistencia, el factor de amplitud sería 2 (21.56 kV en 20.9 µs, 1.03 kV/µs).
Con distintas resistencias, de la fórmula anterior:

| $R$ (Ω) | $\zeta$ | Factor de amplitud | Tiempo al pico (µs) |
|:--|:--|:--|:--|
| 300 | 0.555 | 1.123 | 25.2 |
| 500 | 0.333 | 1.330 | 22.2 |
| 1000 | 0.167 | 1.588 | 21.2 |
| 3000 | 0.056 | 1.840 | 21.0 |
| $\infty$ | 0 | 2.000 | 20.9 |

Por debajo de $R = \tfrac{1}{2}\sqrt{L_s/C} = 166.5\,\Omega$ la TTR ya no tendría sobrepaso.

![Gráfica de la tensión entre los contactos durante 100 µs. Sin resistencia oscila entre 0 y 21.56 kV; con R = 1000 Ω llega a 17.12 kV a los 21.2 µs y oscila amortiguada alrededor de Vm = 10.78 kV; con R = 300 Ω sube a 12.10 kV y se asienta casi sin oscilar.](img/cap08/grafica-ttr.png)

El tiempo al pico casi no cambia con $R$, porque lo fija sobre todo $\omega_0$; lo que cambia es la altura del pico, y con ella la pendiente media.

*Verificación.*
La integración numérica y un análisis `.tran` en ngspice con la fuente senoidal real ($V_m\cos\omega t$, con $i_L(0) = 0$ y $v(0) = 0$) dan un pico de 17.118 kV a los 21.22 µs: en 21 µs la fuente de 50 Hz prácticamente no varió.
El circuito del código del ejemplo, con el modelo de cd y tres copias del nodo de la barra, da en ngspice los factores de amplitud 1.588, 1.123 y 1.840 para 1000, 300 y 3000 Ω.

*Interpretación.*
Después de cortar, el medio entre los contactos tiene que recuperar su rigidez dieléctrica más rápido de lo que crece la TTR; si no, el arco se reenciende y la corriente de falla vuelve a circular.
Por eso las normas de interruptores (por ejemplo IEC 62271-100 e IEEE C37.04, mencionadas aquí sólo como referencia) describen la TTR que un interruptor debe soportar con una envolvente que, en su forma más simple, se resume en un valor de pico y una velocidad de crecimiento: las dos magnitudes que calcula este ejemplo.
Una capacidad mayor del lado de la barra baja $\omega_0$ y hace más lenta la TTR, y por eso a veces se agregan capacitores junto al interruptor.
En un sistema trifásico el primer polo que corta suele soportar una tensión mayor que la de este equivalente por fase, y las normas lo tienen en cuenta con un factor que depende de la puesta a tierra de la red.

??? example "Código del ejemplo propio 8.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/propio_8_7.cir"
        ```

    === "Python"

        ```python title="propio_8_7.py"
        --8<-- "src/course/apuntes/cap08/propio_8_7.py"
        ```

    === "Octave"

        ```matlab title="propio_8_7.m"
        --8<-- "src/course/apuntes/cap08/propio_8_7.m"
        ```

*Libro: sección 8.7, ecuaciones (8.51) y (8.52), figuras 8.25–8.32, ejemplos 8.9 y 8.10, pp. 339–343.*

## 8.8 Circuitos de segundo orden con amplificadores operacionales

Un circuito con un amplificador operacional y dos elementos de almacenamiento que no se pueden combinar es de segundo orden, y se resuelve con los mismos cuatro pasos.
En la práctica esos dos elementos son capacitores: un inductor ocupa lugar, pesa y disipa, y una de las razones de usar amplificadores operacionales es obtener respuestas de segundo orden (incluso oscilatorias) sin ellos.
Con un solo tipo de elemento pasivo el circuito puede oscilar porque el amplificador, que es un elemento activo, cumple el papel de intercambiar la energía.
Estos circuitos se usan como filtros y osciladores.

### Ejemplo 8.11 del libro: dos capacitores y un seguidor

En el circuito de la figura 8.33 (pp. 344–346), $R_1$ va de la fuente $v_s$ al nodo 1; $R_2$, del nodo 1 a la entrada no inversora; $C_1$, de esa entrada a tierra; y $C_2$, del nodo 1 a la salida, que está conectada a la entrada inversora (seguidor de tensión).
Con $R_1 = R_2 = 10\,\text{k}\Omega$, $C_1 = 20\,\mu\text{F}$ y $C_2 = 100\,\mu\text{F}$, se pide $v_o(t)$ para $t > 0$ cuando $v_s = 10u(t)$ mV.

![Figura 8.33: fuente vs con el + arriba; R1 hasta el nodo 1, de tensión v1; R2 del nodo 1 al nodo 2, la entrada no inversora del amplificador operacional; C1 del nodo 2 a tierra, con vo positiva arriba; C2 del nodo 1 a la salida vo, con v2 positiva del lado del nodo 1; la salida está unida a la entrada inversora. Flechas de corriente en R1, R2, C2 y C1.](img/cap08/fig-8-33.png)

*Planteo.*
Es un filtro activo paso bajas de segundo orden (conocido como Sallen-Key).
El amplificador ideal impone dos condiciones: sus entradas no toman corriente y están a la misma tensión.
Como la entrada inversora está unida a la salida, la entrada no inversora, y con ella $C_1$, está a $v_o$: el seguidor copia la tensión de $C_1$ en la salida.
Las variables de estado son las tensiones de los dos capacitores, $v_o$ en $C_1$ y $v_2 = v_1 - v_o$ en $C_2$.
Se escribe la LCK en el nodo 1 y en la entrada no inversora, se elimina $v_1$ y se aplican los cuatro pasos a la ecuación que resulta para $v_o$.

*Ecuaciones.*
En el nodo 1, la corriente que llega por $R_1$ se reparte entre $C_2$ y $R_2$; en la entrada no inversora, la corriente de $R_2$ pasa entera a $C_1$:

$$
\frac{v_s - v_1}{R_1} = C_2\,\frac{d(v_1 - v_o)}{dt} + \frac{v_1 - v_o}{R_2},
\qquad
\frac{v_1 - v_o}{R_2} = C_1\,\frac{dv_o}{dt}
$$

De la segunda, $v_1 - v_o = R_2C_1\,dv_o/dt$, de modo que $v_1 = v_o + R_2C_1\,dv_o/dt$ y $d(v_1 - v_o)/dt = R_2C_1\,d^2v_o/dt^2$.
Al reemplazar en la primera,

$$
\frac{v_s - v_o}{R_1} - \frac{R_2C_1}{R_1}\,\frac{dv_o}{dt} = R_2C_1C_2\,\frac{d^2v_o}{dt^2} + C_1\,\frac{dv_o}{dt}
$$

y dividiendo por $R_2C_1C_2$ y ordenando,

$$
\frac{d^2 v_o}{dt^2} + \left(\frac{1}{R_1C_2} + \frac{1}{R_2C_2}\right)\frac{dv_o}{dt} + \frac{v_o}{R_1R_2C_1C_2} = \frac{v_s}{R_1R_2C_1C_2}
$$

Comparando con $s^2 + 2\alpha s + \omega_0^2$, el coeficiente de la derivada primera es $2\alpha$ y el de $v_o$ es $\omega_0^2$.

*Solución.*
Con los valores dados, $1/(R_1C_2) = 1/(R_2C_2) = 1\,\text{s}^{-1}$ y $1/(R_1R_2C_1C_2) = 5\,\text{s}^{-2}$:

$$
\frac{d^2 v_o}{dt^2} + 2\,\frac{dv_o}{dt} + 5v_o = 5v_s
$$

de donde $\alpha = 1\,\text{s}^{-1}$, $\omega_0 = \sqrt{5} = 2.236\,\text{rad/s}$ y $\omega_d = \sqrt{5 - 1} = 2\,\text{rad/s}$: las raíces son $-1 \pm j2$ y la respuesta es subamortiguada.
Para $v_s = 10u(t)$ mV, el valor final es $v_o(\infty) = v_s = 10\,\text{mV}$ (en régimen no circula corriente por los resistores), los capacitores parten descargados, $v_o(0) = 0$ y $dv_o(0)/dt = (v_1 - v_o)/(R_2C_1) = 0$.
La respuesta completa es $v_o = 10 + e^{-t}(A\cos 2t + B\,\text{sen}\,2t)$ mV; el valor inicial da $A = -10$ y la derivada en cero, $-A + 2B = 0$, da $B = -5$:

$$
v_o(t) = 10 - e^{-t}\left(10\cos 2t + 5\,\text{sen}\,2t\right)\,\text{mV},
\qquad t > 0
$$

*Verificación.*
Las dos condiciones se verifican al evaluar en $t = 0$: $10 - 10 = 0$ y $-(-10 + 10) = 0$.
La derivada de la respuesta es $dv_o/dt = 25\,e^{-t}\,\text{sen}\,2t$ mV/s, y con ella la tensión del nodo 1 es

$$
v_1(t) = v_o + R_2C_1\,\frac{dv_o}{dt} = v_o + 0.2\,\frac{dv_o}{dt} = 10 - 10\,e^{-t}\cos 2t\,\text{mV}
$$

que parte de cero, como exige la continuidad de la tensión de $C_2$, y termina en 10 mV, sin caída en $R_1$.
La LCK del nodo 1, que no se usó para obtener $v_1$, se comprueba en un instante cualquiera: a los 0.3 s, $v_o = 1.794\,\text{mV}$, $v_1 = 3.886\,\text{mV}$ y $v_2 = 2.091\,\text{mV}$; por $R_1$ llegan $(10 - 3.886)/10 = 0.611\,\mu\text{A}$, y salen $0.209\,\mu\text{A}$ por $R_2$ y $C_2\,dv_2/dt = 100 \times 10^{-6} \cdot 4.023 \times 10^{-3} = 0.402\,\mu\text{A}$ por $C_2$.

*Interpretación.*
La derivada se anula por primera vez en $t = \pi/2 = 1.571\,\text{s}$, donde la salida llega a $10(1 + e^{-\pi/2}) = 12.08\,\text{mV}$: un sobrepaso de 20.8 %, el de la fórmula del caso en reposo con $\alpha\pi/\omega_d = \pi/2$.
La razón de amortiguamiento es $\zeta = \alpha/\omega_0 = 1/\sqrt{5} = 0.45$.
Con resistores iguales, $\omega_0 = 1/(R\sqrt{C_1C_2})$ y $\zeta = \sqrt{C_1/C_2}$: el producto de los capacitores fija la frecuencia y su cociente, el amortiguamiento.

??? example "Código del ejemplo 8.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_11.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_11.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_11.m"
        ```

#### Problema de práctica 8.11: dos etapas RC separadas por un seguidor

En el circuito de la figura 8.34, $R_1$ lleva la fuente $v_s$ a un nodo con $C_1$ a tierra; ese nodo entra a un amplificador operacional conectado como seguidor de tensión, cuya salida alimenta por $R_2$ la salida $v_o$, con $C_2$ a tierra.
Con $v_s = 4u(t)$ V, $R_1 = R_2 = 10\,\text{k}\Omega$, $C_1 = 20\,\mu\text{F}$ y $C_2 = 100\,\mu\text{F}$, se pide $v_o(t)$ para $t > 0$ (p. 346).
Respuesta del libro: $v_o(t) = 4 - 5e^{-t} + e^{-5t}$ V, $t > 0$.

![Circuito del problema de práctica 8.11: fuente vs con el + arriba; R1 hasta un nodo con C1 a tierra, unido a la entrada no inversora de un amplificador operacional cuya salida está unida a la entrada inversora; desde la salida, R2 hasta el terminal vo, con C2 a tierra.](img/cap08/fig-8-34.png)

*Planteo.*
Sea $v_1$ la tensión de $C_1$.
El seguidor copia $v_1$ en su salida sin tomar corriente de $C_1$, de modo que las dos etapas no se cargan entre sí: la primera es un *RC* alimentado por $v_s$ y la segunda, un *RC* alimentado por $v_1$.
Los capacitores parten descargados y, al final, sin corriente por los resistores, $v_o(\infty) = 4\,\text{V}$.

*Ecuaciones.*
Con $\tau_1 = R_1C_1 = 0.2\,\text{s}$ y $\tau_2 = R_2C_2 = 1\,\text{s}$,

$$
\tau_1\,\frac{dv_1}{dt} + v_1 = v_s,
\qquad
\tau_2\,\frac{dv_o}{dt} + v_o = v_1
$$

Al eliminar $v_1$, la ecuación de $v_o$ tiene la característica $(\tau_1 s + 1)(\tau_2 s + 1) = 0.2s^2 + 1.2s + 1 = 0$, es decir $s^2 + 6s + 5 = 0$: $\alpha = 3\,\text{s}^{-1}$ y $\omega_0 = \sqrt{5} = 2.2361\,\text{rad/s}$, sobreamortiguado, con raíces $-1$ y $-5$.
Las condiciones iniciales son $v_o(0) = 0$ y $dv_o(0)/dt = [v_1(0) - v_o(0)]/\tau_2 = 0$.

*Solución.*
Con $v_o = 4 + A_1e^{-t} + A_2e^{-5t}$, las condiciones son $A_1 + A_2 = -4$ y $-A_1 - 5A_2 = 0$, de donde $A_1 = -5$ y $A_2 = 1$:

$$
v_o(t) = 4 - 5e^{-t} + e^{-5t}\,\text{V},
\qquad t > 0
$$

*Verificación.*
De la segunda ecuación, $v_1 = v_o + \tau_2\,dv_o/dt = 4 - 5e^{-t} + e^{-5t} + 5e^{-t} - 5e^{-5t} = 4(1 - e^{-5t})$, que es la respuesta de la primera etapa, de constante de tiempo 0.2 s.
Un análisis `.tran` en ngspice, con el amplificador operacional como una fuente controlada de ganancia $10^6$, da $v_o(1\,\text{s}) = 2.16734\,\text{V}$ (la fórmula da $4 - 5e^{-1} + e^{-5} = 2.16734\,\text{V}$) y 4.000 V a los 12 s.

??? example "Código del problema de práctica 8.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_11.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_11.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_11.m"
        ```

*Libro: sección 8.8, figuras 8.33 y 8.34, ejemplo 8.11, pp. 344–346.*

## 8.9 Análisis de circuitos RLC con PSpice

### Lo mismo que en el capítulo 7

Para el simulador un circuito *RLC* no requiere un tratamiento especial: el análisis transitorio (`.tran`) integra las ecuaciones paso a paso, con las condiciones iniciales calculadas por un análisis de cd previo o cargadas a mano en cada elemento (`IC`).
Dos detalles importan más que en el capítulo 7:

- **El paso de tiempo** debe ser pequeño frente al período de la oscilación, $2\pi/\omega_d$, y no sólo frente a $1/\alpha$; si no, el simulador recorta los picos.
- **El tiempo final** lo fija la raíz más lenta: unas cuatro o cinco veces $1/|s_1|$ en el caso sobreamortiguado, o $1/\alpha$ en el subamortiguado.

Las formas de onda por tramos (un pulso, una escalera) se describen con una fuente lineal por tramos, `VPWL` en *PSpice* o `PWL` en ngspice, con flancos de un milisegundo o menos en lugar de saltos verticales.

### Ejemplo 8.12 del libro en ngspice

Un pulso de 12 V que dura 2 s (figura 8.35a, pp. 346–348) se aplica a la red de la figura 8.35b): un resistor de 60 Ω en serie, otro de 60 Ω a tierra, y después un inductor de 3 H en serie con un capacitor de 1/27 F, sobre el que se mide $v$.
Se pide $v(t)$ entre 0 y 4 s.

![Figura 8.35: a) pulso vs de 12 V entre 0 y 2 s; b) fuente vs, resistor de 60 Ω en serie, resistor de 60 Ω a tierra, inductor de 3 H en serie y capacitor de 1/27 F a tierra con la tensión v positiva arriba.](img/cap08/fig-8-35.png)

*Planteo.*
Visto desde el inductor, la fuente con los dos resistores de 60 Ω es un equivalente de Thevenin de $12/2 = 6\,\text{V}$ (mientras dura el pulso) detrás de $60 \parallel 60 = 30\,\Omega$.
El pulso se trata como dos maniobras: un escalón de subida en $t = 0$, con el circuito en reposo, y uno de bajada en $t = 2\,\text{s}$, que parte del estado alcanzado en ese instante.

*Ecuaciones.*
Queda un *RLC* en serie con $R = 30\,\Omega$, $L = 3\,\text{H}$ y $C = 1/27\,\text{F}$:

$$
\alpha = \frac{30}{6} = 5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{3/27}} = 3\,\text{rad/s},
\qquad
s_{1,2} = -5 \pm 4 = -1,\ -9
$$

Sobreamortiguado.

*Solución.*
Entre 0 y 2 s, partiendo de $v(0) = 0$ e $i(0) = 0$ hacia $v(\infty) = 6\,\text{V}$: $v = 6 + A_1e^{-t} + A_2e^{-9t}$ con $A_1 + A_2 = -6$ y $-A_1 - 9A_2 = 0$, es decir $A_2 = 0.75$ y $A_1 = -6.75$:

$$
v(t) = 6 - 6.75\,e^{-t} + 0.75\,e^{-9t}\,\text{V},
\qquad 0 < t < 2\,\text{s}
$$

con $v(1) = 3.517\,\text{V}$ y $v(2) = 5.086\,\text{V}$.
En $t = 2\,\text{s}$ el pulso termina, el equivalente de Thevenin pasa a 0 V y el circuito sigue sin fuente, con las mismas raíces, desde $v(2) = 5.086\,\text{V}$ e $i(2) = C\,dv/dt = (6.75e^{-2} - 6.75e^{-18})/27 = 33.83\,\text{mA}$:

$$
v(t) = 5.836\,e^{-(t-2)} - 0.750\,e^{-9(t-2)}\,\text{V},
\qquad 2 < t < 4\,\text{s}
$$

con $v(3) = 2.147\,\text{V}$ y $v(4) = 0.790\,\text{V}$.
(El coeficiente $-0.75$ del segundo tramo es exacto: el término $0.75e^{-9t}$ del primero ya se había extinguido en $t = 2$ y el escalón de bajada lo vuelve a crear con el signo opuesto.)

!!! warning "Errata del libro"
    Ejemplo 8.12, p. 346, dice en el paso 4 «se trata de un circuito *RLC* en paralelo»; debe decir **en serie**, porque tras el Thevenin el resistor de 30 Ω, el inductor y el capacitor forman un solo lazo.

!!! warning "Errata del libro"
    Ejemplo 8.12, p. 347, dice «$0 = 9A_2 - A_2 + 6$»; debe decir $0 = -9A_2 + A_2 + 6$, porque $A_1 = -9A_2$.

!!! warning "Errata del libro"
    Ejemplo 8.12, p. 347, dice $v(1) = -3.552\,\text{V}$; debe decir $v(1) = 3.517\,\text{V}$, porque es lo que da la suma $-2.483 + 0.0001 + 6$ y lo que muestra la figura 8.37.

Con la conexión en serie, las raíces $-1$ y $-9$ se obtienen de $\alpha = R/(2L)$, y con el signo corregido la comprobación da $A_2 = 0.75$.

*Verificación con el simulador.*
Este archivo reproduce el circuito con el pulso descrito por tramos:

```text
* Ejemplo 8.12: pulso de 12 V entre 0 y 2 s; 60 ohm, 60 ohm a tierra, 3 H y 1/27 F
Vs  s 0 PWL(0 0 1m 12 2 12 2.001 0)
R1  s a 60
R2  a 0 60
L1  a b 3
C1  b 0 {1/27}
.tran 1m 4
.meas tran v1 FIND v(b) AT=1
.meas tran v2 FIND v(b) AT=2
.meas tran v3 FIND v(b) AT=3
.meas tran v4 FIND v(b) AT=4
.end
```

La simulación da 3.516, 5.086, 2.148 y 0.790 V en 1, 2, 3 y 4 s; las diferencias de un milivolt se deben al flanco de 1 ms del pulso.
El máximo, 5.09 V, está inmediatamente después del final del pulso: la corriente del inductor sigue cargando el capacitor unos 18 ms más (el cálculo a mano da el máximo en $t = 2 + \ln(6.75/5.836)/8 = 2.018\,\text{s}$).

??? example "Código del ejemplo 8.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_12.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_12.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_12.m"
        ```

#### Problema de práctica 8.12: un pulso en un RLC en paralelo

El pulso de 12 V y 2 s de la figura 8.35a) se aplica al circuito de la figura 8.38: la fuente $v_s$, un resistor de 5 Ω en serie y, a tierra, un capacitor de 1 mF y un inductor de 2 H, por el que baja la corriente $i$.
Se pide $i(t)$ entre 0 y 4 s con *PSpice* (p. 348).
Respuesta del libro: la curva de la figura 8.39, que sube hasta unos 2.4 A mientras dura el pulso y vuelve a cero después.

![Circuito del problema de práctica 8.12: fuente vs con el + arriba; resistor de 5 Ω en serie; a tierra, el capacitor de 1 mF y el inductor de 2 H, con la corriente i hacia abajo.](img/cap08/fig-8-38.png)

*Planteo.*
La fuente con su resistor equivale a una fuente de corriente $v_s/5$ en paralelo con 5 Ω (Norton): queda un *RLC* en paralelo con fuente de corriente.
El pulso se trata como dos maniobras, como en el ejemplo 8.12: entre 0 y 2 s, con $I_s = 12/5 = 2.4\,\text{A}$ y el circuito en reposo; desde 2 s, sin fuente y con el estado alcanzado.

*Ecuaciones.*

$$
\alpha = \frac{1}{2 \cdot 5 \cdot 10^{-3}} = 100\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{2 \cdot 10^{-3}}} = 22.361\,\text{rad/s}
$$

Sobreamortiguado: $s_{1,2} = -100 \pm \sqrt{10\,000 - 500}$, es decir $s_1 = -2.5321$ y $s_2 = -197.47$.
En el primer tramo, $i(0) = 0$ y $di(0)/dt = v(0)/L = 0$; en el segundo, $i$ y $di/dt$ parten de sus valores en $t = 2\,\text{s}$.

*Solución.*
Entre 0 y 2 s, $i = 2.4 + A_1e^{s_1t} + A_2e^{s_2t}$ con $A_1 + A_2 = -2.4$ y $s_1A_1 + s_2A_2 = 0$, de donde $A_1 = -2.4312$ y $A_2 = 0.031174$:

$$
i(t) = 2.4 - 2.4312\,e^{-2.5321t} + 0.031174\,e^{-197.47t}\,\text{A},
\qquad 0 < t < 2\,\text{s}
$$

con $i(1) = 2.2067\,\text{A}$, $i(2) = 2.38464\,\text{A}$ y $v(2) = L\,di/dt = 0.0778\,\text{V}$.
Desde 2 s el valor final es cero; con esos dos datos,

$$
i(t) = 2.4158\,e^{-2.5321(t - 2)} - 0.031174\,e^{-197.47(t - 2)}\,\text{A},
\qquad 2 < t < 4\,\text{s}
$$

con $i(3) = 0.19205\,\text{A}$ e $i(4) = 0.015267\,\text{A}$.
Como en el ejemplo 8.12, el coeficiente del término rápido cambia sólo de signo: el del primer tramo ya se había extinguido en $t = 2\,\text{s}$.

*Verificación.*
Las dos raíces se separan como en un circuito con dos constantes de tiempo independientes: $1/2.5321 = 0.395\,\text{s}$ es casi $L/R = 0.4\,\text{s}$, y $1/197.47 = 5.06\,\text{ms}$, casi $RC = 5\,\text{ms}$; por eso la curva de la figura 8.39 se parece a la de un circuito *RL*.
Un análisis `.tran` en ngspice, con el pulso descrito por tramos, da 2.20673, 2.38464, 0.192045 y 0.0152666 A en 1, 2, 3 y 4 s, los valores de las fórmulas.

??? example "Código del problema de práctica 8.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_12.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_12.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_12.m"
        ```

### Ejemplo 8.13 del libro: una maniobra simulada y resuelta a mano

En la figura 8.40 (pp. 348–349), un interruptor de dos posiciones une un capacitor de 1/42 F y un inductor de 7 H, en paralelo, con una fuente de 4 A y su resistor de 5 Ω (posición *a*) o con un resistor de 6 Ω (posición *b*).
El interruptor pasa de *a* a *b* en $t = 0$; se pide la corriente $i(t)$ del inductor entre 0 y 3 s, con *PSpice*.

![Figura 8.40: fuente de corriente de 4 A hacia arriba en paralelo con el resistor de 5 Ω; un interruptor que en t = 0 pasa de la posición a a la b; en a, el lado de la fuente; en b, el resistor de 6 Ω a tierra; a la derecha, unidos al interruptor, el capacitor de 1/42 F y el inductor de 7 H, por el que baja la corriente i(t).](img/cap08/fig-8-40.png)

*Planteo.*
El libro hace dos simulaciones: un análisis de cd con el interruptor en *a*, del que lee las condiciones iniciales, y un análisis transitorio del circuito con el interruptor en *b*, con esas condiciones cargadas en los elementos.
A mano se siguen los mismos dos pasos.
En *a* y en régimen, el inductor es un cortocircuito en paralelo con el resistor de 5 Ω y con el capacitor.
En *b* la fuente queda aislada, y el resistor de 6 Ω, el inductor y el capacitor forman un *RLC* en paralelo sin fuente.

*Ecuaciones.*
El cortocircuito del inductor conduce toda la corriente de la fuente y anula la tensión común:

$$
i(0) = 4\,\text{A},
\qquad
v(0) = 0,
\qquad
\frac{di(0)}{dt} = \frac{v(0)}{L} = 0
$$

Para $t > 0$, con $R = 6\,\Omega$, $L = 7\,\text{H}$ y $C = 1/42\,\text{F}$:

$$
\alpha = \frac{1}{2RC} = \frac{42}{12} = 3.5\,\text{s}^{-1},
\qquad
\omega_0^2 = \frac{1}{LC} = \frac{42}{7} = 6\,\text{s}^{-2}
$$

La corriente del inductor obedece a (8.47) con $I_s = 0$, de modo que su valor final es cero y su forma, la de la respuesta natural.

*Solución.*
Como $\alpha^2 = 12.25 > 6$, el caso es sobreamortiguado: $s_{1,2} = -3.5 \pm \sqrt{6.25} = -3.5 \pm 2.5$, es decir $-1$ y $-6$.
Con $i = A_1e^{-t} + A_2e^{-6t}$, las condiciones son $A_1 + A_2 = 4$ y $-A_1 - 6A_2 = 0$; sumándolas queda $-5A_2 = 4$, de donde $A_2 = -0.8$ y $A_1 = 4.8$:

$$
i(t) = 4.8\,e^{-t} - 0.8\,e^{-6t}\,\text{A},
\qquad t > 0
$$

Es la curva que da *PSpice*; a los 3 s quedan 0.24 A.

*Verificación.*
La tensión común es $v = L\,di/dt = -33.6\,(e^{-t} - e^{-6t})\,\text{V}$, que parte de cero, como $v(0)$.
La LCK del nodo superior, $i + v/6 + C\,dv/dt = 0$, se cumple término a término: en $e^{-t}$, $4.8 - 5.6 + 0.8 = 0$; en $e^{-6t}$, $-0.8 + 5.6 - 4.8 = 0$.
Por energía: el inductor parte con $\tfrac{1}{2}(7)(4^2) = 56\,\text{J}$ y el capacitor sin energía; la integral de $v^2/6$ entre 0 e infinito da 56.00 J.

*Interpretación.*
La tensión es negativa durante todo el transitorio: el inductor mantiene su corriente hacia abajo, y esa corriente sube por el resistor y el capacitor, desde tierra hacia el nodo superior.
Su valor más negativo es $-19.57\,\text{V}$, a los $\ln 6/5 = 0.358\,\text{s}$.
El libro gira el inductor y el capacitor en el esquema para que la corriente entre por el terminal 1; en ngspice el equivalente es respetar el orden de los nodos.

??? example "Código del ejemplo 8.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_13.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_13.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_13.m"
        ```

#### Problema de práctica 8.13: el problema de práctica 8.7 en el simulador

Se pide la tensión $v(t)$ del capacitor del circuito de la figura 8.21 (problema de práctica 8.7) entre 0 y 2 s, obtenida con *PSpice* (p. 349).
Respuesta del libro: la curva de la figura 8.43, que sube de 8 V hasta algo más de 10.3 V cerca de 1 s y se asienta en 10 V.

![Circuito del problema de práctica 8.13 (el de la figura 8.21): fuente de 12 V, resistor de 1 Ω y resistor de 2 Ω a tierra; el interruptor que en t = 0 pasa de a a b, con el capacitor de 1/40 F, v positiva arriba; en b, el inductor de 2.5 H, el resistor de 10 Ω y la fuente de 10 V.](img/cap08/fig-8-21.png)

*Planteo.*
La simulación necesita el interruptor de dos posiciones; en ngspice se lo modela con dos llaves controladas por tensión, una que se abre y otra que se cierra en el mismo nanosegundo, y el análisis `.tran` parte del punto de operación de cd con el interruptor en *a*.
El cálculo a mano es el del problema de práctica 8.7, y con él se ubican los puntos que conviene medir.

*Ecuaciones.*
Del problema de práctica 8.7, $v = 10 - (2\cos 3.4641t + 1.1547\,\text{sen}\,3.4641t)\,e^{-2t}$ V.
Su derivada es proporcional a $\text{sen}\,3.4641t$, de modo que el primer máximo está en $t = \pi/\omega_d$ y vale

$$
v_{\max} = 10 + 2\,e^{-\alpha\pi/\omega_d} = 10 + 2\,e^{-2\pi/3.4641}
$$

*Solución.*
El máximo está en $t = \pi/3.4641 = 0.9069\,\text{s}$ y vale $10 + 2e^{-1.8138} = 10.3261\,\text{V}$.
En $t = 0.5\,\text{s}$ la tensión vale 9.6989 V, y en $t = 2\,\text{s}$, 9.9580 V: todavía 42 mV por debajo de 10 V, poco después del mínimo de la oscilación, que está en $t = 2\pi/\omega_d = 1.814\,\text{s}$ y vale $10 - 2e^{-3.6276} = 9.947\,\text{V}$.

*Verificación con el simulador.*
El análisis `.tran` en ngspice da un máximo de 10.3261 V, $v(0.5\,\text{s}) = 9.69885\,\text{V}$ y $v(2\,\text{s}) = 9.95801\,\text{V}$, los valores de la fórmula, y la forma de la curva de la figura 8.43.

??? example "Código del problema de práctica 8.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_13.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_13.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_13.m"
        ```

*Libro: sección 8.9, figuras 8.35–8.43, ejemplos 8.12 y 8.13, pp. 346–349.*

## 8.10 Dualidad

### Pares duales

La ecuación (8.4) del *RLC* en serie y la (8.29) del *RLC* en paralelo son la misma ecuación con los papeles cambiados: la corriente ocupa el lugar de la tensión, la resistencia el de la conductancia y la inductancia el de la capacitancia.
Dos circuitos son **duales** si, al escribir el análisis de lazo de uno y el análisis nodal del otro, resultan ecuaciones idénticas salvo por el nombre de las variables.
Resolver uno es resolver el otro: (8.32) es la dual de (8.11).

La tabla 8.1 del libro da los pares:

| Elemento o concepto | Dual |
|:--|:--|
| Resistencia $R$ | Conductancia $G$ |
| Inductancia $L$ | Capacitancia $C$ |
| Tensión $v$ | Corriente $i$ |
| Fuente de tensión | Fuente de corriente |
| Nodo | Lazo |
| Trayectoria en serie | Trayectoria en paralelo |
| Circuito abierto | Cortocircuito |
| LTK | LCK |
| Thevenin | Norton |

Hay límites:

- **La potencia no tiene dual**: el principio vale para relaciones lineales y la potencia es cuadrática.
- **Algunos elementos no tienen dual**, aunque sean lineales: la inductancia mutua del capítulo 13 es el ejemplo que da el libro.
- **Sólo los circuitos planos** (los que se dibujan sin cruces) tienen dual, porque el método necesita que cada lazo sea una malla bien definida.

### Cómo dibujar el dual

No hace falta escribir ecuaciones; hay un procedimiento gráfico:

1. Marcar un nodo dentro de cada malla del circuito, y ubicar el nodo de referencia del dual por fuera de todo el dibujo.
2. Unir los nodos con líneas que crucen un elemento cada una, y reemplazar cada elemento cruzado por su dual: el elemento compartido por dos mallas queda entre los dos nodos correspondientes; el que está sólo en una malla, entre ese nodo y la referencia.
   Un elemento de $R$ ohms pasa a ser uno de $R$ siemens, es decir de $1/R$ ohms; uno de $L$ henrys, uno de $L$ faradios, y viceversa.
3. Polaridades: una fuente de tensión que impulsa la corriente de malla en sentido horario se convierte en una fuente de corriente que va de la referencia hacia el nodo de esa malla.

Un interruptor también tiene dual: uno en serie que se cierra pasa a ser uno en paralelo que se abre, porque un circuito abierto es el dual de un cortocircuito.
Ante la duda, se escriben las ecuaciones de lazo del original y las de nodo del dual y se comparan.

### Ejemplo 8.14 del libro: el dual de dos mallas

Se pide el dual del circuito de la figura 8.44 (p. 351), que tiene dos mallas: la primera con la fuente de 6 V, el resistor de 2 Ω, el interruptor que se cierra en $t = 0$ y el inductor de 2 H; la segunda, con el inductor (compartido) y el capacitor de 10 mF.

![Figura 8.44: fuente de 6 V, resistor de 2 Ω e interruptor que se cierra en t = 0 en la rama superior; inductor de 2 H y capacitor de 10 mF en paralelo a la derecha.](img/cap08/fig-8-44.png)

*Planteo.*
Se aplica el procedimiento gráfico: un nodo 1 dentro de la primera malla, un nodo 2 dentro de la segunda y la referencia 0 por fuera del dibujo.
Cada elemento se clasifica según las mallas a las que pertenece: el que está en una sola queda entre el nodo de esa malla y la referencia, y el compartido, entre los dos nodos.
El valor numérico se conserva y cambia la magnitud: ohms por siemens, henrys por farads, volts por amperes.

*Solución.*

| Elemento del original | Mallas | Elemento del dual | Entre los nodos |
|:--|:--|:--|:--|
| Fuente de 6 V | 1 | fuente de 6 A | de 0 hacia 1 |
| Resistor de 2 Ω | 1 | conductancia de 2 S, es decir 0.5 Ω | 1 y 0 |
| Interruptor en serie que se cierra en $t = 0$ | 1 | interruptor en paralelo que se abre en $t = 0$ | 1 y 0 |
| Inductor de 2 H | 1 y 2 | capacitor de 2 F | 1 y 2 |
| Capacitor de 10 mF | 2 | inductor de 10 mH | 2 y 0 |

La fuente de 6 V impulsa la corriente de la malla 1 en sentido horario, y por eso la fuente de 6 A apunta de la referencia al nodo 1.
La figura 8.45 muestra la construcción sobre el circuito original y el dual redibujado.

![Figura 8.45: a) el circuito original con los nodos 1, 2 y 0 y las líneas que cruzan cada elemento; b) el dual redibujado: fuente de 6 A, resistor de 0.5 Ω e interruptor que se abre en t = 0 entre el nodo 1 y tierra, capacitor de 2 F entre los nodos 1 y 2, e inductor de 10 mH del nodo 2 a tierra.](img/cap08/fig-8-45.png)

*Verificación.*
Para $t > 0$, las mallas del original dan $6 = 2i_1 + 2\,d(i_1 - i_2)/dt$ y $2\,d(i_2 - i_1)/dt + 100\int i_2\,dt = 0$.
Los nodos del dual dan $6 = 2v_1 + 2\,d(v_1 - v_2)/dt$ (el resistor de 0.5 Ω tiene una conductancia de 2 S) y $2\,d(v_2 - v_1)/dt + 100\int v_2\,dt = 0$ (el inductor de 10 mH): las mismas ecuaciones con $v$ en lugar de $i$.

Las fórmulas de las secciones 8.3 y 8.4 dan una segunda comprobación, independiente de las ecuaciones.
Con la fuente apagada, el original es un *RLC* en paralelo (2 Ω, 2 H y 10 mF) y el dual, un *RLC* en serie (0.5 Ω, 10 mH y 2 F):

$$
\alpha = \frac{1}{2 \cdot 2 \cdot 0.01} = 25\,\text{s}^{-1}
\quad\text{y}\quad
\alpha = \frac{0.5}{2 \cdot 0.01} = 25\,\text{s}^{-1};
\qquad
\omega_0^2 = \frac{1}{2 \cdot 0.01} = 50\,\text{s}^{-2}
\quad\text{en los dos}
$$

Los dos circuitos tienen las mismas raíces, $-1.021$ y $-48.98$.
Los valores finales también se corresponden: en el original el inductor termina con $6/2 = 3\,\text{A}$, y en el dual el capacitor de 2 F termina con $6 \cdot 0.5 = 3\,\text{V}$.

??? example "Código del ejemplo 8.14"

    === "Python"

        ```python title="ejemplo_8_14.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_14.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_14.m"
        ```

#### Problema de práctica 8.14: el dual de una fuente de corriente con dos ramas

Se pide el dual del circuito de la figura 8.46 (p. 351): una fuente de 50 mA; una rama central con un capacitor de 3 F en serie con un resistor de 10 Ω; y un inductor de 4 H a la derecha.
Respuesta del libro: el circuito de la figura 8.47.

![Circuito del problema de práctica 8.14 (figura 8.46): fuente de corriente de 50 mA hacia arriba a la izquierda; al centro, el capacitor de 3 F y el resistor de 10 Ω en serie; a la derecha, el inductor de 4 H.](img/cap08/fig-8-46.png)

*Planteo.*
Se aplica el procedimiento gráfico: un nodo 1 dentro de la malla de la izquierda, un nodo 2 dentro de la de la derecha y la referencia por fuera del dibujo.
La fuente está sólo en la malla 1; el capacitor y el resistor, en serie, son compartidos por las dos mallas; el inductor está sólo en la malla 2.
Dos elementos en serie compartidos por las mismas mallas pasan a ser dos elementos en paralelo entre los mismos nodos.

*Solución.*

| Elemento del original | Mallas | Elemento del dual | Entre los nodos |
|:--|:--|:--|:--|
| Fuente de 50 mA | 1 | fuente de 50 mV | de 0 a 1, con el + en 1 |
| Capacitor de 3 F | 1 y 2 | inductor de 3 H | 1 y 2 |
| Resistor de 10 Ω | 1 y 2 | conductancia de 10 S, es decir 0.1 Ω | 1 y 2 |
| Inductor de 4 H | 2 | capacitor de 4 F | 2 y 0 |

La fuente de 50 mA sube por la rama izquierda e impulsa la corriente de la malla 1 en sentido horario, de modo que su dual fija el nodo 1 en +50 mV.

![Dual del problema de práctica 8.14 (figura 8.47): fuente de 50 mV con el + arriba; en la rama superior, el inductor de 3 H en paralelo con el resistor de 0.1 Ω; a la derecha, el capacitor de 4 F a tierra.](img/cap08/fig-8-47.png)

*Verificación.*
Con $i_1 = 50\,\text{mA}$ fijada por la fuente, la malla 2 del original es $4\,di_2/dt + 10\,(i_2 - i_1) + \tfrac{1}{3}\int (i_2 - i_1)\,dt = 0$; con $v_1 = 50\,\text{mV}$ fijada por la fuente, el nodo 2 del dual es $4\,dv_2/dt + 10\,(v_2 - v_1) + \tfrac{1}{3}\int (v_2 - v_1)\,dt = 0$: la misma ecuación con $v$ en lugar de $i$.
Con las fuentes apagadas, el original es un *RLC* en serie (10 Ω, 4 H, 3 F) y el dual, uno en paralelo (0.1 Ω, 3 H, 4 F):

$$
\alpha = \frac{10}{2 \cdot 4} = 1.25\,\text{s}^{-1}
\quad\text{y}\quad
\alpha = \frac{1}{2 \cdot 0.1 \cdot 4} = 1.25\,\text{s}^{-1};
\qquad
\omega_0 = \frac{1}{\sqrt{12}} = 0.28868\,\text{rad/s}
\quad\text{en los dos}
$$

Los valores finales también se corresponden: en el original el capacitor termina abierto y los 50 mA recorren el inductor; en el dual el inductor termina en cortocircuito y el capacitor queda a 50 mV.

??? example "Código del problema de práctica 8.14"

    === "Python"

        ```python title="problema_de_practica_8_14.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_14.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_14.m"
        ```

### Ejemplo 8.15 del libro: el dual de tres mallas

Se pide el dual del circuito de la figura 8.48 (pp. 351–352), de tres mallas, con una fuente de 10 V, un capacitor de 2 F, un inductor de 5 H, un resistor de 20 Ω y una fuente de corriente de 3 A.

![Figura 8.48: tres mallas con corrientes i1, i2 e i3 en sentido horario. A la izquierda, la fuente de 10 V con el + arriba; entre las mallas 1 y 2, el capacitor de 2 F; arriba de la malla 2, el inductor de 5 H; entre las mallas 2 y 3, el resistor de 20 Ω; a la derecha, la fuente de corriente de 3 A hacia arriba.](img/cap08/fig-8-48.png)

*Planteo.*
Se marcan los nodos 1, 2 y 3, uno dentro de cada malla, y la referencia 0 por fuera.
Hay dos elementos compartidos (el capacitor, entre las mallas 1 y 2, y el resistor, entre las mallas 2 y 3) y tres que pertenecen a una sola malla (la fuente de tensión, el inductor y la fuente de corriente).
Las polaridades de las dos fuentes se deciden con la regla del sentido horario.

*Solución.*

| Elemento del original | Mallas | Elemento del dual | Entre los nodos |
|:--|:--|:--|:--|
| Fuente de 10 V | 1 | fuente de 10 A | de 0 hacia 1 |
| Capacitor de 2 F | 1 y 2 | inductor de 2 H | 1 y 2 |
| Inductor de 5 H | 2 | capacitor de 5 F | 2 y 0 |
| Resistor de 20 Ω | 2 y 3 | conductancia de 20 S, es decir 1/20 Ω | 2 y 3 |
| Fuente de 3 A | 3 | fuente de 3 V | 3 y 0 |

La fuente de 10 V impulsa $i_1$ en sentido horario, y su dual apunta de la referencia al nodo 1.
La fuente de 3 A sube por la rama derecha, contra el sentido horario de la malla 3, de modo que fija $i_3 = -3\,\text{A}$; la fuente de 3 V del dual se conecta con el borne positivo en la referencia y fija $v_3 = -3\,\text{V}$.

*Verificación.*
Las ecuaciones de malla del original y las de nodo del dual, escritas una debajo de otra, coinciden al cambiar $i$ por $v$:

$$
\begin{aligned}
10 &= \tfrac{1}{2}\int (i_1 - i_2)\,dt, &
\tfrac{1}{2}\int (i_2 - i_1)\,dt + 5\,\frac{di_2}{dt} + 20\,(i_2 - i_3) &= 0, &
i_3 &= -3 \\[4pt]
10 &= \tfrac{1}{2}\int (v_1 - v_2)\,dt, &
\tfrac{1}{2}\int (v_2 - v_1)\,dt + 5\,\frac{dv_2}{dt} + 20\,(v_2 - v_3) &= 0, &
v_3 &= -3
\end{aligned}
$$

En el original, el término con la integral es la tensión del capacitor de 2 F; en el dual, la corriente del inductor de 2 H.
Las soluciones también se corresponden.
En el original la fuente fija en 10 V la tensión del capacitor, y la malla 2 queda $5\,di_2/dt + 20\,(i_2 + 3) = 10$, con valor final $i_2(\infty) = -2.5\,\text{A}$ y constante de tiempo $5/20 = 0.25\,\text{s}$.
En el dual la fuente fija en 10 A la corriente del inductor, y el nodo 2 queda $5\,dv_2/dt + 20\,(v_2 + 3) = 10$, con $v_2(\infty) = -2.5\,\text{V}$ y la misma constante de tiempo, ahora $C/G = 5/20\,\text{s}$.

*Interpretación.*
Aunque tiene dos elementos de almacenamiento, este circuito no es de segundo orden: la fuente de tensión ideal impone la tensión del capacitor, que deja de ser una variable libre, y sólo el inductor evoluciona.
El dual hereda esa propiedad, con los papeles cambiados.

??? example "Código del ejemplo 8.15"

    === "Python"

        ```python title="ejemplo_8_15.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_15.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_15.m"
        ```

#### Problema de práctica 8.15: el dual de tres mallas con dos fuentes

Se pide el dual del circuito de la figura 8.50 (p. 352): un resistor de 5 Ω en la rama superior; debajo, un capacitor de 0.2 F y un inductor de 4 H en serie entre los extremos; un resistor de 3 Ω desde el punto común de esos dos elementos hasta la rama inferior; una fuente de corriente de 2 A a la izquierda y una fuente de tensión a la derecha.
Respuesta del libro: el circuito de la figura 8.51.

![Circuito del problema de práctica 8.15 (figura 8.50): resistor de 5 Ω en la rama superior; debajo, el capacitor de 0.2 F y el inductor de 4 H en serie, con el resistor de 3 Ω a tierra desde su punto común; a la izquierda, la fuente de corriente de 2 A hacia arriba; a la derecha, una fuente de tensión con el + arriba, rotulada sólo «2» en el libro (es de 20 V).](img/cap08/fig-8-50.png)

!!! warning "Errata del libro"
    Figura 8.50, p. 352, dice «2» junto a la fuente de tensión, sin unidad; debe decir 20 V, porque en el dual de la figura 8.51 esa fuente se convierte en la fuente de 20 A.

*Planteo.*
Las tres mallas son la superior (malla 2: el resistor de 5 Ω, el capacitor y el inductor), la inferior izquierda (malla 1: la fuente de 2 A, el capacitor y el resistor de 3 Ω) y la inferior derecha (malla 3: el resistor de 3 Ω, el inductor y la fuente de 20 V).
Se marcan los nodos 1, 2 y 3 dentro de ellas y la referencia por fuera; los elementos compartidos son el capacitor (mallas 1 y 2), el inductor (2 y 3) y el resistor de 3 Ω (1 y 3).

*Solución.*

| Elemento del original | Mallas | Elemento del dual | Entre los nodos |
|:--|:--|:--|:--|
| Fuente de 2 A | 1 | fuente de 2 V | de 0 a 1, con el + en 1 |
| Capacitor de 0.2 F | 1 y 2 | inductor de 0.2 H | 1 y 2 |
| Resistor de 5 Ω | 2 | conductancia de 5 S, es decir 1/5 Ω | 2 y 0 |
| Inductor de 4 H | 2 y 3 | capacitor de 4 F | 2 y 3 |
| Resistor de 3 Ω | 1 y 3 | conductancia de 3 S, es decir 1/3 Ω | 1 y 3 |
| Fuente de 20 V | 3 | fuente de 20 A | del nodo 3 a 0 |

La fuente de 2 A sube por la izquierda, en el sentido horario de la malla 1, y su dual tiene el + en el nodo 1.
La fuente de 20 V tiene el + arriba: al recorrer la malla 3 en sentido horario se baja por ella del + al −, en contra de la corriente de malla, y por eso su dual saca la corriente del nodo 3 hacia la referencia.

![Dual del problema de práctica 8.15 (figura 8.51): fuente de 2 V con el + arriba en el nodo 1; el inductor de 0.2 H del nodo 1 al nodo 2; el resistor de 1/5 Ω del nodo 2 a tierra; el capacitor de 4 F del nodo 2 al nodo 3; el resistor de 1/3 Ω en la rama superior, del nodo 1 al nodo 3; la fuente de corriente de 20 A hacia abajo, del nodo 3 a tierra.](img/cap08/fig-8-51.png)

*Verificación.*
Con $i_1 = 2\,\text{A}$ fijada por la fuente, las mallas 2 y 3 del original son

$$
5\,i_2 + 5\int (i_2 - i_1)\,dt + 4\,\frac{d(i_2 - i_3)}{dt} = 0,
\qquad
4\,\frac{d(i_3 - i_2)}{dt} + 3\,(i_3 - i_1) + 20 = 0
$$

y con $v_1 = 2\,\text{V}$, los nodos 2 y 3 del dual son las mismas ecuaciones con $v$ en lugar de $i$: en el nodo 2, la conductancia de 5 S, el inductor de 0.2 H ($\tfrac{1}{0.2}\int$) y el capacitor de 4 F; en el nodo 3, el capacitor, la conductancia de 3 S y los 20 A que salen.
Con las fuentes apagadas, el determinante de las mallas 2 y 3 del original y el de los nodos 2 y 3 del dual, multiplicados por $s$, son el mismo polinomio:

$$
\left(5 + \frac{5}{s} + 4s\right)(3 + 4s) - (4s)^2 = 0
\quad\Rightarrow\quad
32s^2 + 35s + 15 = 0
$$

con $\alpha = 35/64 = 0.54688\,\text{s}^{-1}$ y $\omega_0 = \sqrt{15/32} = 0.68465\,\text{rad/s}$ en los dos circuitos: subamortiguados, con las mismas raíces.

??? example "Código del problema de práctica 8.15"

    === "Python"

        ```python title="problema_de_practica_8_15.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_15.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_15.m"
        ```

*Libro: sección 8.10, tabla 8.1, figuras 8.44–8.51, ejemplos 8.14 y 8.15, pp. 350–352.*

## 8.11 Aplicaciones

La mayor parte de los usos de los circuitos *RLC* (filtros, circuitos sintonizados, limitadores) trabaja con señales alternas y se estudia después de los fasores.
Con lo que se sabe hasta aquí, que son fuentes de cd y maniobras, el libro analiza dos casos.

### 8.11.1 Sistema de encendido de un automóvil

La parte del encendido que genera la alta tensión (figura 8.52) es un *RLC* en serie: la batería de 12 V, la resistencia de 4 Ω del cableado, la bobina de encendido (8 mH) y un capacitor de 1 µF (el «condensador») en paralelo con el interruptor que abre el circuito (el platino o el encendido electrónico).

### Ejemplo 8.16 del libro: la tensión de la bobina de encendido

En el circuito de la figura 8.52 (pp. 353–355) el interruptor estuvo cerrado mucho tiempo y se abre en $t = 0$.
Se pide la tensión $v_L(t)$ de la bobina para $t > 0$.

![Figura 8.52: batería de 12 V, resistor de 4 Ω y capacitor de 1 µF con tensión vC, en paralelo con un interruptor que se abre en t = 0; inductor de 8 mH (bobina de encendido) con tensión vL y corriente i hacia abajo; a la derecha, la bujía.](img/cap08/fig-8-52.png)

*Planteo.*
Con el interruptor cerrado el capacitor está en cortocircuito y, en régimen, la bobina es otro cortocircuito: la batería alimenta sólo el resistor de 4 Ω.
Al abrir, el capacitor queda en serie con el resistor y la bobina: un *RLC* en serie con fuente de cd.
Se aplican los cuatro pasos a la corriente $i$ del lazo, cuyo valor final es cero porque el capacitor termina abierto, y después $v_L = L\,di/dt$.

*Ecuaciones.*
Los valores iniciales se obtienen del régimen anterior, y la pendiente inicial, de la LTK del lazo en $0^+$:

$$
i(0) = \frac{12}{4},
\qquad
v_C(0) = 0,
\qquad
12 = 4\,i(0^+) + v_L(0^+) + v_C(0^+)
$$

Los parámetros del lazo son

$$
\alpha = \frac{4}{2 \cdot 0.008} = 250\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.008 \cdot 10^{-6}}} = 11\,180\,\text{rad/s},
\qquad
\omega_d \approx \omega_0
$$

El amortiguamiento es escaso ($\zeta = 0.022$): $\omega_d = 11\,177.5\,\text{rad/s}$ difiere de $\omega_0$ en menos de 0.03 %, y se toma $\omega_d = 11\,180\,\text{rad/s}$, como el libro.

*Solución.*
Con el interruptor cerrado la bobina lleva $i(0) = 3\,\text{A}$.
Al abrir, la LTK da $v_L(0^+) = 12 - 4 \cdot 3 - 0 = 0$, de modo que $di(0^+)/dt = 0$, e $i(\infty) = 0$.
Con $i = e^{-250t}(A\cos 11\,180t + B\,\text{sen}\,11\,180t)$, las condiciones dan $A = 3$ y $-250A + 11\,180B = 0$, es decir $B = 250 \cdot 3/11\,180 = 0.0671$.
Al derivar, los términos en coseno se cancelan, porque su coeficiente es $-\alpha A + \omega_d B = 0$, y queda el seno con el coeficiente $-(\omega_d A + \alpha B) = -(33\,540 + 17)\,\text{A/s}$:

$$
v_L(t) = L\,\frac{di}{dt} = -268\,e^{-250t}\,\text{sen}\,11\,180t\,\text{V}
$$

El libro toma el pico donde el seno vale 1, en $t_0 = \pi/(2 \cdot 11\,180) = 140.5\,\mu\text{s}$, y obtiene $v_L(t_0) = -268e^{-250t_0} = -259\,\text{V}$.
El máximo exacto de $e^{-\alpha t}\,\text{sen}\,\omega_d t$ está antes, donde $\tan\omega_d t = \omega_d/\alpha$, a los 138.5 µs, y vale prácticamente lo mismo ($-259.2\,\text{V}$).

*Verificación.*
La amplitud se puede estimar sin resolver el circuito, con la impedancia característica de la sección 8.3: una corriente de 3 A que oscila en un lazo con $Z_0 = \sqrt{L/C} = \sqrt{0.008/10^{-6}} = 89.44\,\Omega$ produce una tensión de amplitud $3 \cdot 89.44 = 268.3\,\text{V}$, el coeficiente de $v_L$.
La LTK da además la tensión del capacitor, $v_C = 12 - 4i - v_L$: en $t = 0$ vale $12 - 12 - 0 = 0$, la condición inicial, y en el instante del pico, con $i = 0.13\,\text{A}$, vale $12 - 0.5 + 259.2 = 270.7\,\text{V}$.
Esa es la tensión que aparece entre los contactos del interruptor.

??? example "Código del ejemplo 8.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_16.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_16.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_16.m"
        ```

!!! warning "Errata del libro"
    (8.16.5), p. 354, dice $i_t(t) = e^{-\alpha}(A\cos\omega_d t + B\,\text{sen}\,\omega_d t)$; debe decir $e^{-\alpha t}$, porque la envolvente depende del tiempo, como se usa en (8.16.7).

Los 259 V están lejos de los 6000 a 10 000 V que necesita la bujía; la bobina de encendido es en realidad un transformador (capítulo 13) que multiplica esa tensión.
El mecanismo es el de la sección 8.3: al abrir el interruptor, la energía magnética de la bobina ($\tfrac{1}{2} \cdot 0.008 \cdot 3^2 = 36\,\text{mJ}$) pasa al capacitor, y la corriente $i$ y la tensión $v_L$ oscilan a 1.78 kHz.
Sin el capacitor, la corriente se cortaría bruscamente y el arco se produciría en los contactos del interruptor en lugar de en la bujía.

#### Problema de práctica 8.16: la tensión del capacitor del encendido

En el circuito de encendido de la figura 8.52 (el del ejemplo 8.16), se pide la tensión $v_C$ del capacitor para $t > 0$ (p. 355).
Respuesta del libro: $v_C(t) = 12 - 12e^{-250t}\cos 11\,180t + 267.7e^{-250t}\,\text{sen}\,11\,180t$ V.

![Circuito del problema de práctica 8.16 (el de la figura 8.52): batería de 12 V, resistor de 4 Ω y capacitor de 1 µF, con vC, en paralelo con el interruptor que se abre en t = 0; bobina de 8 mH con la corriente i hacia abajo.](img/cap08/fig-8-52.png)

*Planteo.*
Es el mismo lazo serie del ejemplo 8.16, con otra variable: la tensión del capacitor, cuyo valor final es el de la batería.
El interruptor cerrado mantenía el capacitor descargado y la bobina con la corriente de régimen.

*Ecuaciones.*

$$
v_C(0) = 0,
\qquad
i(0) = \frac{12}{4} = 3\,\text{A},
\qquad
\frac{dv_C(0^+)}{dt} = \frac{i(0)}{C} = \frac{3}{10^{-6}} = 3 \times 10^6\,\text{V/s},
\qquad
v_C(\infty) = 12\,\text{V}
$$

Del ejemplo 8.16, $\alpha = 250\,\text{s}^{-1}$ y $\omega_0 = 11\,180\,\text{rad/s}$; el caso es subamortiguado, con $\omega_d = 11\,177.5\,\text{rad/s}$.

*Solución.*
Con $v_C = 12 + e^{-250t}(A\cos\omega_d t + B\,\text{sen}\,\omega_d t)$, el valor inicial da $A = -12$ y la derivada en cero, $-250A + \omega_dB = 3 \times 10^6$, da $B = (3 \times 10^6 - 3000)/11\,177.5 = 268.13$:

$$
v_C(t) = 12 - 12\,e^{-250t}\cos 11\,177.5t + 268.13\,e^{-250t}\,\text{sen}\,11\,177.5t\,\text{V}
$$

El libro escribe 267.7, que coincide con $268 - 0.268$: la resta de la verificación siguiente hecha con el coeficiente de $v_L$ redondeado a 268 V.

*Verificación.*
La LTK del lazo da $v_C = 12 - 4i - v_L$, con $i$ y $v_L$ del ejemplo 8.16: el término en coseno es $-4 \cdot 3 = -12$, y el término en seno, $268.39 - 4 \cdot 0.06710 = 268.13$, el mismo coeficiente.
Un análisis `.tran` en ngspice da $v_C(50\,\mu\text{s}) = 142.357\,\text{V}$ y $v_C(100\,\mu\text{s}) = 242.004\,\text{V}$; la fórmula da 142.356 V y 242.003 V.

??? example "Código del problema de práctica 8.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_16.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_16.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_16.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_16.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_16.m"
        ```

### 8.11.2 Circuitos suavizadores

En una transmisión digital, el receptor recibe números; un convertidor digital-analógico (D/A) los convierte en tensión, pero sostiene cada valor hasta que llega el siguiente, y lo que entrega es una escalera.
Para recuperar una señal continua se la pasa por un circuito **suavizador**, que puede ser un *RLC*.
Es el nombre del título de la sección, el que usan estos apuntes y las diapositivas; en el texto y en el resumen el libro también lo llama circuito «de alisamiento», «alisador» o «nivelador» (pp. 353–357).

### Ejemplo 8.17 del libro: un suavizador ante una escalera

En el ejemplo 8.17 del libro (pp. 355–356), la escalera vale 4 V entre 0 y 1 s, 10 V entre 1 y 2 s, $-2\,\text{V}$ entre 2 y 3 s y cero después, y alimenta un *RLC* en serie de 1 Ω, 1 H y 1 F con la salida en el capacitor.
Se pide la tensión de salida $v_0(t)$.

![Figura 8.54 b): fuente vs con el + arriba entre los nodos 0 y 1; el resistor de 1 Ω del nodo 1 al 2 y el inductor de 1 H del nodo 2 al 3; el capacitor de 1 F del nodo 3 a tierra, con la salida v0 positiva arriba.](img/cap08/fig-8-54.png)

*Planteo.*
El libro lo resuelve sólo con *PSpice*.
A mano se resuelve por superposición: la escalera es la suma de cuatro escalones, uno por cada salto, y el circuito es lineal y parte del reposo, de modo que la salida es la suma de las respuestas a cada escalón.
Cada una de ellas es la respuesta desde el reposo de la sección 8.5, multiplicada por la altura del salto y desplazada al instante en que ocurre.

*Ecuaciones.*
Los saltos son de $+4\,\text{V}$ en $t = 0$, $+6\,\text{V}$ en 1 s, $-12\,\text{V}$ en 2 s y $+2\,\text{V}$ en 3 s:

$$
v_s(t) = 4u(t) + 6u(t - 1) - 12u(t - 2) + 2u(t - 3)\,\text{V}
$$

Los parámetros del lazo son $\alpha = R/(2L) = 0.5\,\text{s}^{-1}$, $\omega_0 = 1\,\text{rad/s}$ y $\omega_d = \sqrt{1 - 0.25} = 0.8660\,\text{rad/s}$, con $\alpha/\omega_d = 0.5774$.
La respuesta a un escalón unitario desde el reposo es, para $t > 0$,

$$
g(t) = 1 - e^{-0.5t}\left(\cos 0.8660t + 0.5774\,\text{sen}\,0.8660t\right)
$$

y cero para $t < 0$, de modo que

$$
v_0(t) = 4g(t) + 6g(t - 1) - 12g(t - 2) + 2g(t - 3)\,\text{V}
$$

*Solución.*
La respuesta unitaria vale $g(1) = 0.34030$, $g(2) = 0.84943$, $g(3) = 1.12435$ y $g(4) = 1.15312$, y con esos cuatro valores se obtiene la salida en los instantes de los saltos:

| $t$ (s) | Suma | $v_0$ (V) |
|:--|:--|:--|
| 1 | $4 \cdot 0.34030$ | 1.361 |
| 2 | $4 \cdot 0.84943 + 6 \cdot 0.34030$ | 5.440 |
| 3 | $4 \cdot 1.12435 + 6 \cdot 0.84943 - 12 \cdot 0.34030$ | 5.510 |
| 4 | $4 \cdot 1.15312 + 6 \cdot 1.12435 - 12 \cdot 0.84943 + 2 \cdot 0.34030$ | 1.846 |

La salida llega a un máximo de 6.51 V a los 2.47 s, baja hasta $-1.14\,\text{V}$ a los 5.88 s y después tiende a cero.

*Verificación.*
La integración numérica de las ecuaciones del lazo, tramo por tramo y con la escalera como fuente, da 1.3612, 5.4395, 5.5104 y 1.8461 V en 1, 2, 3 y 4 s, y el máximo de 6.508 V a los 2.467 s.
La simulación en ngspice de la caja de código, con la escalera descrita por tramos, da los mismos cuatro valores.

*Interpretación.*
Con $\alpha = 0.5$ y $\omega_0 = 1\,\text{rad/s}$, el circuito tiene $\zeta = 0.5$: su respuesta a un escalón tendría un sobrepaso de 16 % y llegaría al pico a los $\pi/\omega_d = 3.63\,\text{s}$, mucho después de que termina cada escalón de 1 s.
Por eso la salida no alcanza a seguir los saltos: es una curva suave que sigue a la escalera con retraso.
El escalón de 10 V termina a los 2 s y la salida sigue subiendo casi medio segundo más, sin pasar de 6.51 V; el de $-2\,\text{V}$ aparece en la salida como un mínimo de $-1.14\,\text{V}$, casi 3 s después de terminado.
Un suavizador mejor (menos retrasado) tendría una frecuencia natural más cercana a la de muestreo; el diseño de esos filtros es tema del capítulo 14.

??? example "Código del ejemplo 8.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/ejemplo_8_17.cir"
        ```

    === "Python"

        ```python title="ejemplo_8_17.py"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_8_17.m"
        --8<-- "src/course/apuntes/cap08/ejemplo_8_17.m"
        ```

#### Problema de práctica 8.17: otra escalera en el suavizador

Se pide repetir el ejemplo 8.17 con la salida del convertidor D/A de la figura 8.56: 8 V entre 0 y 1 s, 7 V entre 1 y 2 s, $-3\,\text{V}$ entre 2 y 3 s, $-1\,\text{V}$ entre 3 y 4 s y cero después (p. 356).
Respuesta del libro: la curva de la figura 8.57 (simulación con *PSpice*).

![Escalera del problema de práctica 8.17 (figura 8.56): vs vale 8 V entre 0 y 1 s, 7 V entre 1 y 2 s, −3 V entre 2 y 3 s, −1 V entre 3 y 4 s y cero después; el eje vertical rotula los valores negativos como «ñ1» y «ñ3», que son −1 y −3.](img/cap08/fig-8-56.png)

![Circuito del problema de práctica 8.17 (figura 8.54 b): fuente vs entre los nodos 0 y 1; el resistor de 1 Ω del nodo 1 al 2 y el inductor de 1 H del nodo 2 al 3; el capacitor de 1 F del nodo 3 a tierra, con la salida v0.](img/cap08/fig-8-54.png)

*Planteo.*
Como en el ejemplo 8.17, el circuito es lineal y parte del reposo: la salida es la suma de las respuestas a los escalones de la escalera, cada una igual a la respuesta unitaria $g(t)$ multiplicada por la altura del salto y desplazada al instante en que ocurre.

*Ecuaciones.*
Los saltos son de $+8\,\text{V}$ en $t = 0$, $-1\,\text{V}$ en 1 s, $-10\,\text{V}$ en 2 s, $+2\,\text{V}$ en 3 s y $+1\,\text{V}$ en 4 s:

$$
v_0(t) = 8g(t) - g(t - 1) - 10g(t - 2) + 2g(t - 3) + g(t - 4)\,\text{V}
$$

con la respuesta unitaria del ejemplo 8.17, $g(t) = 1 - e^{-0.5t}(\cos 0.8660t + 0.5774\,\text{sen}\,0.8660t)$, que vale $g(1) = 0.34030$, $g(2) = 0.84943$, $g(3) = 1.12435$, $g(4) = 1.15312$ y $g(5) = 1.07459$.

*Solución.*

| $t$ (s) | Suma | $v_0$ (V) |
|:--|:--|:--|
| 1 | $8 \cdot 0.34030$ | 2.722 |
| 2 | $8 \cdot 0.84943 - 0.34030$ | 6.455 |
| 3 | $8 \cdot 1.12435 - 0.84943 - 10 \cdot 0.34030$ | 4.742 |
| 4 | $8 \cdot 1.15312 - 1.12435 - 10 \cdot 0.84943 + 2 \cdot 0.34030$ | 0.287 |
| 5 | $8 \cdot 1.07459 - 1.15312 - 10 \cdot 1.12435 + 2 \cdot 0.84943 + 0.34030$ | $-1.761$ |

La salida llega a un máximo de 6.80 V a los 2.26 s, baja hasta $-1.85\,\text{V}$ a los 5.29 s y después tiende a cero.

*Verificación.*
Un análisis `.tran` en ngspice, con la escalera descrita por tramos, da 2.7224, 6.4551, 4.74242, 0.286973, $-1.7608$ y $-1.48937\,\text{V}$ en 1, 2, 3, 4, 5 y 6 s; la suma de las respuestas unitarias da 2.7224, 6.4551, 4.7424, 0.28697, $-1.7608$ y $-1.4894\,\text{V}$.
Como en el ejemplo 8.17, la salida sigue a la escalera con retraso y sin sus saltos: el escalón de $-3\,\text{V}$ aparece como un mínimo de $-1.85\,\text{V}$ más de 2 s después.

??? example "Código del problema de práctica 8.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_17.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_8_17.py"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_17.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_8_17.m"
        --8<-- "src/course/apuntes/cap08/problema_de_practica_8_17.m"
        ```

*Libro: sección 8.11, figuras 8.52–8.57, ejemplos 8.16 y 8.17, pp. 353–356.*

## 8.12 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Continuidad | $v(0^+) = v(0^-)$, $i(0^+) = i(0^-)$ | (8.1) |
| Derivadas iniciales | $dv(0^+)/dt = i_C(0^+)/C$, $di(0^+)/dt = v_L(0^+)/L$ | 8.2 |
| Ecuación característica | $s^2 + 2\alpha s + \omega_0^2 = 0$ | (8.8a) |
| Frecuencias naturales | $s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$ | (8.10), (8.31) |
| *RLC* en serie | $\alpha = R/(2L)$, $\omega_0 = 1/\sqrt{LC}$ | (8.11) |
| *RLC* en paralelo | $\alpha = 1/(2RC)$, $\omega_0 = 1/\sqrt{LC}$ | (8.32) |
| Resistencia crítica ($\alpha = \omega_0$) | $2\sqrt{L/C}$ en serie, $\tfrac{1}{2}\sqrt{L/C}$ en paralelo | 8.3, 8.4 |
| Sobreamortiguado ($\alpha > \omega_0$) | $A_1e^{s_1t} + A_2e^{s_2t}$ | (8.14), (8.33) |
| Críticamente amortiguado ($\alpha = \omega_0$) | $(A_1 + A_2t)\,e^{-\alpha t}$ | (8.21), (8.34) |
| Subamortiguado ($\alpha < \omega_0$) | $e^{-\alpha t}(A_1\cos\omega_d t + A_2\,\text{sen}\,\omega_d t)$, $\omega_d = \sqrt{\omega_0^2 - \alpha^2}$ | (8.26), (8.37) |
| Respuesta escalón | $x(t) = x(\infty) + x_t(t)$; constantes con $x(0)$ y $dx(0)/dt$ | (8.44), (8.49), (8.52) |
| Pico de un escalón desde el reposo | $x(\infty)\left(1 + e^{-\alpha\pi/\omega_d}\right)$ en $t = \pi/\omega_d$ | 8.5 |
| Corriente máxima de una oscilación | $\le V/Z_0$, $Z_0 = \sqrt{L/C}$ | 8.3, 8.5 |

!!! warning "Errata del libro"
    Resumen, p. 357, punto 2, dice «$\omega_0 = 1/0\sqrt{LC}$»; debe decir $\omega_0 = 1/\sqrt{LC}$, como en (8.11) y (8.32), porque el «0» es un resto de tipografía.

Ideas que conviene retener:

- Un circuito de segundo orden necesita tres datos además de su ecuación: $x(0)$, $dx(0)/dt$ y $x(\infty)$; la derivada inicial se obtiene de la corriente del capacitor o de la tensión del inductor en $0^+$.
- La ecuación característica depende sólo del circuito con las fuentes apagadas; las fuentes de cd sólo agregan el valor final.
- $\omega_0$ es la misma en serie y en paralelo; $\alpha$ crece con $R$ en el serie y decrece con $R$ en el paralelo.
- La respuesta oscila sólo si hay intercambio de energía entre un capacitor y un inductor (o un elemento activo); el amortiguamiento crítico es el más rápido sin sobrepaso.
- Con poco amortiguamiento, un escalón lleva el capacitor casi al doble del valor final, y la corriente al cociente entre la tensión y la impedancia característica $\sqrt{L/C}$: eso es la sobretensión y la corriente de conexión de un banco de capacitores, y la tensión transitoria de restablecimiento de un interruptor.
- Al conectar dos capacitores a distinta tensión se pierde la mitad de la energía, cualquiera sea la resistencia del lazo.
- Los circuitos duales comparten las ecuaciones; basta resolver uno.

## Para practicar

Problemas del libro (pp. 358–367), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 8.2 Determinación de valores iniciales y finales | [8.1](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-1), [8.3](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-3), [8.5](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-5) | 8.1 a 8.6 |
| 8.3 Circuito *RLC* en serie sin fuente | [8.7](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-7), [8.10](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-10), [8.13](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-13), [8.16](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-16) | 8.7 a 8.21 |
| 8.4 Circuito *RLC* en paralelo sin fuente | [8.22](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-22), [8.23](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-23), [8.24](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-24) | 8.22 a 8.25 |
| 8.5 Respuesta escalón de un circuito *RLC* en serie | [8.26](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-26), [8.30](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-30), [8.33](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-33), [8.39](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-39) | 8.26 a 8.44 |
| 8.6 Respuesta escalón de un circuito *RLC* en paralelo | [8.45](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-45), [8.47](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-47), [8.50](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-50) | 8.45 a 8.52 |
| 8.7 Circuitos generales de segundo orden | [8.53](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-53), [8.55](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-55), [8.58](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-58) | 8.53 a 8.62 |
| 8.8 Circuitos de segundo orden con amplificadores operacionales | [8.63](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-63), [8.65](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-65) | 8.63 a 8.67 |
| 8.9 Análisis de circuitos *RLC* con *PSpice* | [8.68](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-68), [8.70](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-70) | 8.68 a 8.73 |
| 8.10 Dualidad | [8.74](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-74), [8.75](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-75) | 8.74 a 8.77 |
| 8.11 Aplicaciones | [8.78](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-78), [8.79](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-79) | 8.78 y 8.79 |
| Problemas de mayor extensión | [8.80](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-80), [8.81](../respuestas/cap08-circuitos-de-segundo-orden.md#p8-81) | 8.80 a 8.83 |

Los problemas 8.8 a 8.11 dan directamente la ecuación diferencial y sirven para practicar la parte matemática sin el circuito; el 8.12 y el 8.13 piden elegir $C$ o $R$ para un tipo de amortiguamiento dado.
Los de la sección 8.9 (y el 8.73, que repite el 8.25 con simulación) se pueden hacer con ngspice siguiendo el archivo del ejemplo 8.12.
El 8.79, sobre el capacitor que hay que agregar a una carga inductiva para amortiguamiento crítico, y el 8.80 y el 8.81, de diseño a partir de constantes de tiempo y frecuencias, son los más cercanos a los ejemplos originales de estos apuntes.
Los problemas con asterisco (8.21, 8.37, 8.41, 8.42 y 8.67) son los que el libro señala como de mayor dificultad.
Las preguntas de repaso de las pp. 357–358 sirven como autoevaluación rápida.
