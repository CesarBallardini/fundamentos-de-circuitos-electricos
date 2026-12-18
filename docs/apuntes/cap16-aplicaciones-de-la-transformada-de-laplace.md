# Capítulo 16: Aplicaciones de la transformada de Laplace

En el [capítulo 15](cap15-introduccion-a-la-transformada-de-laplace.md) la transformada de Laplace se usó sobre ecuaciones: primero se escribía la ecuación diferencial del circuito, después se la transformaba.
Este capítulo omite ese paso.
Cada resistor, inductor y capacitor se reemplaza por su **modelo en el dominio $s$**, con las condiciones iniciales convertidas en fuentes, y el circuito transformado se resuelve con las mismas herramientas que un circuito de cd: nodos, lazos, Thevenin, superposición.
Con esa base el capítulo presenta tres ideas que van más allá de resolver un circuito dado: la **función de transferencia** $H(s)$, que resume en un cociente de polinomios cómo responde una red a cualquier excitación; las **variables de estado**, una forma matricial de escribir las ecuaciones que admite varias entradas y varias salidas; y dos aplicaciones, la **estabilidad de redes**, que se lee en la ubicación de los polos, y la **síntesis de redes**, que parte de una función de transferencia y busca un circuito que la realice.

Para el curso de optimización de topología de redes, las tres ideas tienen un destino concreto.
Los modelos con condiciones iniciales son los de las maniobras sobre equipos que ya tienen energía guardada: un banco de capacitores o una línea que quedaron cargados al abrirse y se vuelven a conectar.
La estabilidad como ubicación de polos es el lenguaje de los estudios dinámicos de una red: un cambio de topología mueve los polos, y la pregunta es si alguno cruza al semiplano derecho.
El modelo de estado $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{z}$ es la forma en que se escriben todos los modelos dinámicos de una red (generadores, reguladores, convertidores): sus autovalores son los modos de la red.
Los ejemplos originales retoman los datos supuestos de los capítulos 7, 8 y 15 (la barra de 13.2 kV y su banco de 6 Mvar) y agregan un alimentador, un lazo de regulación de tensión y una línea larga con compensación serie.

!!! note "Convenciones de estos apuntes"
    Como en el capítulo 15, las funciones del tiempo valen cero para $t < 0$, y las tensiones senoidales de los ejemplos originales se escriben con su valor de pico $V_m$.
    En la barra de 13.2 kV, 50 Hz, $V_m = \sqrt2 \cdot 13.2/\sqrt3 = 10.778\,\text{kV}$ por fase.
    Los modelos son monofásicos (por fase), con la red trifásica equilibrada.

## Objetivos

Al terminar el capítulo se puede:

- reemplazar cada elemento por su modelo en el dominio $s$, con la condición inicial como fuente en serie o en paralelo, y elegir el modelo que conviene según el método de análisis;
- resolver en $s$ un circuito con cualquier técnica de cd (nodos, lazos, superposición, Thevenin) y controlar el resultado con los valores inicial y final;
- obtener una función de transferencia por análisis directo o por el método de la escalera, y usarla para calcular la respuesta al impulso, al escalón y a una senoide;
- escribir las ecuaciones de estado de un circuito o de una ecuación diferencial, pasar del modelo de estado a la función de transferencia y reconocer que los autovalores de $\mathbf{A}$ son los polos;
- decidir si una red es estable a partir de sus polos, y encontrar el valor de un parámetro (una ganancia, una resistencia) en el que la red deja de serlo;
- sintetizar una función de transferencia de segundo orden con un circuito *RLC* o con un amplificador operacional;
- aplicar todo lo anterior a maniobras con energía atrapada, a modelos de estado de un alimentador, a un lazo de regulación de tensión y a la resonancia de una línea con compensación serie.

## 16.1 Introducción

El libro abre el capítulo con una observación que conviene tener presente: las mismas ecuaciones diferenciales lineales describen un circuito, un sistema mecánico o un proceso térmico, y todo lo que se haga con la transformada de Laplace vale para cualquiera de ellos mientras sea **lineal**.
Por eso el capítulo habla indistintamente de circuitos y de **sistemas**: por sistema se entiende la descripción matemática de cómo una entrada produce una salida, y un circuito es un caso particular.

El recorrido del capítulo:

```mermaid
flowchart LR
    A["Circuito con<br/>condiciones iniciales"] -->|"modelos en s<br/>(16.2)"| B["Circuito en s"]
    B -->|"nodos, lazos, Thevenin<br/>(16.3)"| C["Respuesta completa Y(s)"]
    B -->|"condiciones nulas<br/>(16.4)"| D["H(s) = Y(s)/X(s)"]
    A -->|"ecuaciones de primer orden<br/>(16.5)"| E["x' = Ax + Bz"]
    E -->|"C(sI − A)⁻¹B + D"| D
    D -->|"polos<br/>(16.6.1)"| F["¿estable?"]
    D -->|"elegir elementos<br/>(16.6.2)"| G["síntesis"]
```

*Libro: sección 16.1, p. 716.*

## 16.2 Modelos de los elementos de un circuito

### El procedimiento

Resolver un circuito con la transformada de Laplace lleva tres pasos:

1. pasar el circuito al dominio $s$, elemento por elemento;
2. resolver el circuito transformado con cualquier técnica de análisis (nodos, lazos, transformación de fuentes, superposición, Thevenin);
3. invertir la solución para volver al tiempo.

El paso 2 es álgebra de circuitos de cd con números complejos dependientes de $s$, como el análisis fasorial del capítulo 10; el paso 3 es la inversión por fracciones parciales del capítulo 15.
Lo nuevo es el paso 1, y su elemento principal son las condiciones iniciales.

### Resistor

La ley de Ohm no tiene derivadas, así que se transforma sin cambios:

$$
v(t) = R\,i(t)
\quad\Longrightarrow\quad
V(s) = R\,I(s)
\tag{16.1, 16.2}
$$

### Inductor

La propiedad de derivación del capítulo 15, (15.23), establece que $\mathcal{L}[di/dt] = sI(s) - i(0^-)$: la derivada se convierte en un producto por $s$ y deja, como término independiente, el valor de la función inmediatamente antes de $t = 0$.
Aplicada a la ecuación $v = L\,di/dt$ (16.3), da

$$
V(s) = L\left[sI(s) - i(0^-)\right] = sL\,I(s) - L\,i(0^-)
\tag{16.4}
$$

La condición inicial se evalúa en $t = 0^-$, con el circuito anterior a la maniobra; el circuito que se transforma es el posterior a ella, y el modelo vale para $t > 0$.

Leída como una ecuación de lazo, dice que el inductor en $s$ es una impedancia $sL$ **en serie** con una fuente de tensión de valor $L\,i(0^-)$, orientada de modo que su tensión se resta de la de $sL$: en la figura 16.1b), su borne $-$ queda del lado del borne $+$ del elemento.
Despejando la corriente se obtiene la forma dual:

$$
I(s) = \frac{V(s)}{sL} + \frac{i(0^-)}{s}
\tag{16.5}
$$

que es la impedancia $sL$ **en paralelo** con una fuente de corriente $i(0^-)/s$ con el mismo sentido que la corriente del inductor.
Las dos fuentes tienen sentido físico: $L\,i(0^-)$ es el flujo concatenado inicial, y $i(0^-)/s$ es un escalón, la corriente que el inductor ya conducía y que sigue circulando.

![Figura 16.1: a) un inductor L con la corriente i(t) que entra por el borne +, y una flecha hacia abajo que indica la corriente inicial i(0). b) El modelo en serie: una impedancia sL en serie con una fuente de tensión Li(0−) cuyo borne − está arriba, del lado del borne + del elemento. c) El modelo en paralelo, rotulado otra vez b) en el libro: la impedancia sL en paralelo con una fuente de corriente i(0−)/s cuya flecha apunta hacia abajo, en el sentido de I(s).](img/cap16/fig-16-01.png)

!!! warning "Errata del libro"
    Figura 16.1, p. 717, rotula «b)» el tercer circuito, el modelo en paralelo; debe decir c), porque el pie de la figura nombra un inciso a), en el tiempo, y dos equivalentes en $s$, b) y c), y el circuito de arriba a la derecha ya es el b).

### Capacitor

La ecuación $i = C\,dv/dt$ (16.6) se transforma en

$$
I(s) = sC\,V(s) - C\,v(0^-)
\tag{16.7}
$$

y, despejando la tensión,

$$
V(s) = \frac{I(s)}{sC} + \frac{v(0^-)}{s}
\tag{16.8}
$$

La ecuación (16.8) es la impedancia $1/(sC)$ **en serie** con una fuente de tensión $v(0^-)/s$, un escalón con la polaridad de la tensión inicial: el capacitor que ya estaba cargado se comporta como uno descargado más una batería.
La ecuación (16.7) es la impedancia $1/(sC)$ **en paralelo** con una fuente de corriente $C\,v(0^-)$, una constante en $s$, es decir, un impulso de corriente en el tiempo: la carga $q(0^-) = C\,v(0^-)$ entregada instantáneamente en $t = 0$.
Su flecha apunta hacia el borne $+$, porque es la corriente que habría que inyectar para cargar el capacitor descargado hasta $v(0^-)$.

![Figura 16.2: a) un capacitor C con la tensión inicial v(0), positiva arriba. b) El modelo en serie: una impedancia 1/sC en serie con una fuente de tensión v(0)/s con el borne + arriba. c) El modelo en paralelo: la impedancia 1/sC en paralelo con una fuente de corriente Cv(0) cuya flecha apunta hacia arriba, hacia el borne +.](img/cap16/fig-16-02.png)

### Qué modelo usar

Las dos formas de cada elemento son equivalentes (una es la transformación de fuentes de la otra), y la elección depende sólo del método:

| Elemento | Impedancia | Modelo en serie (para lazos) | Modelo en paralelo (para nodos) |
|:--|:--|:--|:--|
| Resistor | $R$ | — | — |
| Inductor | $sL$ | fuente de tensión $L\,i(0^-)$, opuesta a la caída | fuente de corriente $i(0^-)/s$, en el sentido de $I$ |
| Capacitor | $1/(sC)$ | fuente de tensión $v(0^-)/s$, con la polaridad de $v$ | fuente de corriente $C\,v(0^-)$, hacia el borne $+$ |

Las ecuaciones (16.5) y (16.8) son duales, como anticipaba la tabla 8.1 del capítulo 8: se pasa de una a la otra intercambiando $L$ con $C$, $V$ con $I$ e $i(0)$ con $v(0)$.

La equivalencia entre las dos formas se comprueba con la transformación de fuentes del capítulo 4, que en $s$ vale sin cambios: una fuente de tensión $V_f$ en serie con una impedancia $Z$ equivale a una fuente de corriente $V_f/Z$ en paralelo con la misma $Z$.

$$
\text{Inductor: } \frac{L\,i(0^-)}{sL} = \frac{i(0^-)}{s},
\qquad
\text{capacitor: } \frac{v(0^-)/s}{1/(sC)} = C\,v(0^-)
$$

Los dos modelos dan la misma tensión y la misma corriente en los bornes del elemento, pero no en su interior.
En el modelo en serie, la corriente de la impedancia es la del elemento, y su tensión no: la tensión del elemento se mide sobre la impedancia y la fuente juntas.
En el modelo en paralelo, la tensión de la impedancia es la del elemento, y su corriente no: la corriente del elemento es la de la impedancia más la de la fuente.
Tomar la tensión de $1/(sC)$ sola como tensión del capacitor, en el modelo en serie, es el segundo error típico de la sección.

!!! tip "La polaridad de la fuente se obtiene de la ecuación, no de la memoria"
    El error más común en esta sección es dibujar la fuente de la condición inicial al revés.
    En lugar de recordar la figura, conviene escribir la ecuación del elemento con la convención pasiva ($V = sLI - Li(0^-)$ o $V = I/(sC) + v(0^-)/s$) y leer de ahí qué se suma y qué se resta.
    El control posterior también es inmediato: la respuesta invertida tiene que reproducir la condición inicial en $t = 0^+$ (para la tensión del capacitor y la corriente del inductor, que no saltan salvo con impulsos).

### Condiciones iniciales nulas: impedancia y admitancia

Si el inductor y el capacitor parten descargados, las fuentes desaparecen y los tres elementos quedan como impedancias (16.9):

$$
Z_R = R,
\qquad
Z_L = sL,
\qquad
Z_C = \frac{1}{sC}
\tag{16.11}
$$

La **impedancia en el dominio $s$** es el cociente $Z(s) = V(s)/I(s)$ con condiciones iniciales nulas (16.10), y la **admitancia** es su recíproca, $Y(s) = 1/Z(s) = I(s)/V(s)$ (16.12).
Son las impedancias del capítulo 9 con $j\omega$ reemplazado por $s$; dicho al revés, la impedancia fasorial es $Z(s)$ evaluada sobre el eje imaginario.
La tabla 16.1 del libro las resume.

### Fuentes dependientes y amplificadores operacionales

Una fuente controlada multiplica una tensión o una corriente por una constante, y por linealidad la transformada de $a\,v(t)$ es $a\,V(s)$ (16.13, 16.14): la fuente conserva su forma, con la variable de control transformada.
El amplificador operacional ideal se trata igual que en el capítulo 5: corriente nula en las entradas y tensión nula entre ellas; los capacitores y resistores que lo rodean son impedancias en $s$.

### Ejemplo 16.1 del libro: dos lazos con condiciones iniciales nulas

Un escalón unitario de tensión alimenta, a través de 1 Ω, un nodo del que baja un capacitor de $\tfrac13$ F; desde ese nodo, un resistor de 5 Ω lleva a un inductor de 1 H, cuya tensión es la salida $v_o$.
El circuito parte sin energía (p. 719).

![Figura 16.4, el circuito del ejemplo 16.1: una fuente de tensión u(t), con el + arriba, en serie con un resistor de 1 Ω llega a un nodo del que baja un capacitor de 1/3 F; de ese nodo, un resistor de 5 Ω lleva a un inductor de 1 H que baja a la referencia, sobre el que se mide vo(t), positiva arriba.](img/cap16/fig-16-04.png)

*Planteo.*
Sin energía inicial, ningún elemento lleva fuente de condición inicial y cada uno se reemplaza por su impedancia: el escalón $u(t)$ pasa a $1/s$, el inductor de 1 H a $s$ y el capacitor de $\tfrac13$ F a $3/s$.
El circuito tiene dos lazos que comparten el capacitor.
Se toman las corrientes de lazo $I_1$, en el lazo de la fuente, e $I_2$, en el del inductor, las dos en sentido horario, como en la figura 16.5 del libro.
La salida es la tensión del inductor, $V_o = sI_2$.

*Ecuaciones.*
La LTK en cada lazo, con el capacitor recorrido por $I_1 - I_2$:

$$
\frac1s = \left(1 + \frac3s\right)I_1 - \frac3s\,I_2,
\qquad
0 = -\frac3s\,I_1 + \left(s + 5 + \frac3s\right)I_2
$$

*Solución.*
La segunda ecuación, multiplicada por $s/3$, da $I_1 = \tfrac13(s^2 + 5s + 3)\,I_2$.
Reemplazada en la primera, y multiplicando todo por $3s$:

$$
3 = \left[(s + 3)(s^2 + 5s + 3) - 9\right]I_2 = (s^3 + 8s^2 + 18s)\,I_2
$$

$$
V_o(s) = sI_2 = \frac{3}{s^2 + 8s + 18} = \frac{3}{(s + 4)^2 + 2}
$$

Los polos están en $-4 \pm j\sqrt2 = -4 \pm j1.414$: son complejos, y la respuesta es una senoide amortiguada.
El par de la tabla 15.2, $\mathcal{L}[e^{-at}\,\text{sen}\,\omega t] = \omega/[(s + a)^2 + \omega^2]$, requiere $\omega = \sqrt2$ en el numerador, de modo que se escribe $V_o = (3/\sqrt2)\cdot\sqrt2/[(s + 4)^2 + 2]$ y

$$
v_o(t) = \frac{3}{\sqrt2}\,e^{-4t}\,\text{sen}\,\sqrt2\,t = 2.121\,e^{-4t}\,\text{sen}\,1.414t\ \text{V},
\qquad t \ge 0
$$

*Verificación.*

- Por análisis nodal, con $V_1$ la tensión del capacitor: la LCK da $(V_1 - 1/s)/1 + (s/3)\,V_1 + V_1/(s + 5) = 0$, es decir, $V_1 = 3(s + 5)/[s(s^2 + 8s + 18)]$, y el divisor entre el resistor de 5 Ω y el inductor, $V_o = sV_1/(s + 5)$, da la misma $V_o(s)$.
- Valores inicial y final: $v_o(0^+) = 0$ y $v_o(\infty) = 0$.
  En cd el inductor es un cortocircuito y no tiene tensión; el capacitor queda con $5/(1 + 5) = 0.8333$ V, el divisor entre los dos resistores.
- Pendiente inicial: $\lim_{s\to\infty} s \cdot sV_o(s) = 3$ V/s.
  En el circuito, en $t = 0^+$ el capacitor está descargado y recibe $(1 - 0)/1 = 1$ A, de modo que su tensión crece a $1/(1/3) = 3$ V/s; como la corriente del inductor todavía es nula, esa es también la pendiente de $v_o$.
- El máximo de $v_o$ es 0.2704 V, a los 0.2403 s.
- La integración numérica de las dos ecuaciones de estado del circuito (`solve_ivp`, DOP853, tolerancia relativa $10^{-12}$) coincide con la fórmula a menos de $10^{-11}$ V entre 0 y 3 s.

??? example "Código del ejemplo 16.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap16/ejemplo_16_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_16_1.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_1.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_1.m"
        ```

Problema de práctica 16.1: la fuente de 2 A entra como $2/s$, el divisor de corriente entre el capacitor ($4/s$) y la rama de $s + 4$ da $V_o = 32/[s(s + 2)^2]$, y $v_o = 8(1 - e^{-2t} - 2te^{-2t})$ V; el valor final, $8\,\text{V} = 2\,\text{A} \cdot 4\,\Omega$, es el de la fuente de corriente entera por la carga.

!!! warning "Errata del libro"
    Figura 16.6, p. 719, rotula «2u(t) V» la fuente del problema de práctica 16.1; debe decir 2u(t) A, porque el símbolo es de fuente de corriente y la respuesta del libro termina en 8 V = 2 A · 4 Ω; una fuente de tensión de 2 V llevaría la salida a 2 V.

### Ejemplo 16.2 del libro: un impulso y una tensión inicial

Una fuente de tensión $10e^{-t}u(t)$ V, en serie con 10 Ω, alimenta un nodo del que bajan un resistor de 10 Ω, un capacitor de 0.1 F y una fuente de corriente $2\delta(t)$ A que inyecta en el nodo.
El capacitor tiene $v_o(0) = 5$ V y se pide su tensión, $v_o(t)$ (p. 720).

![Figura 16.7, el circuito del ejemplo 16.2: una fuente de tensión 10e^(−t)u(t) V, con el + arriba, en serie con un resistor de 10 Ω llega al nodo superior; de él bajan un resistor de 10 Ω, un capacitor de 0.1 F con la tensión vo(t), positiva arriba, y una fuente de corriente 2δ(t) A cuya flecha apunta hacia arriba, hacia el nodo.](img/cap16/fig-16-07.png)

*Planteo.*
Hay un solo nodo con tensión desconocida, $V_o$, y para un nodo conviene el modelo en paralelo del capacitor, el de la figura 16.2c): la impedancia $1/(sC) = 10/s$ en paralelo con una fuente de corriente $C\,v_o(0) = 0.1 \cdot 5 = 0.5$ A que entra al nodo.
La fuente de tensión se transforma en $10/(s + 1)$ y el impulso de 2 A, en la constante 2.

*Ecuaciones.*
Las corrientes que entran al nodo (la del resistor de la fuente, el impulso y la fuente de la condición inicial) igualan a las que salen por el resistor y por la impedancia del capacitor:

$$
\frac{10/(s + 1) - V_o}{10} + 2 + 0.5 = \frac{V_o}{10} + \frac{V_o}{10/s}
$$

*Solución.*
Multiplicando por 10 y agrupando, $10/(s + 1) + 25 = (s + 2)\,V_o$, de donde

$$
V_o(s) = \frac{25s + 35}{(s + 1)(s + 2)} = \frac{A}{s + 1} + \frac{B}{s + 2}
$$

Los residuos se obtienen tapando cada factor: $A = (-25 + 35)/(-1 + 2) = 10$ y $B = (-50 + 35)/(-2 + 1) = 15$.

$$
v_o(t) = \left(10e^{-t} + 15e^{-2t}\right)u(t)\ \text{V}
$$

*Verificación.*

- Valor inicial: $v_o(0^+) = 25$ V, no 5 V, porque el impulso de 2 A·s entrega 2 C al capacitor de 0.1 F en el instante inicial y agrega $2/0.1 = 20$ V a los 5 V que ya tenía.
  La tensión de un capacitor no salta salvo con un impulso de corriente, y aquí lo hay.
- Por superposición, con una fuente por vez sobre la misma admitancia de nodo, $(s + 2)/10$: la fuente de tensión sola da $10/[(s + 1)(s + 2)]$, es decir, $10e^{-t} - 10e^{-2t}$; el impulso solo, $20/(s + 2)$; la condición inicial sola, $5/(s + 2)$.
  La suma es $10e^{-t} + (-10 + 20 + 5)\,e^{-2t}$.
- El término $e^{-t}$ tiene el polo de la fuente y es la respuesta forzada; el término $e^{-2t}$ tiene el polo de la red, con la constante de tiempo $(10\,\|\,10)\,\Omega \cdot 0.1\,\text{F} = 0.5$ s.
- Para $t > 0$ la respuesta satisface la ecuación del nodo en el tiempo, $0.1\,\dot v_o = (10e^{-t} - v_o)/10 - v_o/10$: los dos miembros valen $-e^{-t} - 3e^{-2t}$.

??? example "Código del ejemplo 16.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap16/ejemplo_16_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_16_2.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_2.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_2.m"
        ```

Problema de práctica 16.2: el paralelo de 2 H y 2 Ω vale $2s/(s + 1)$, el divisor de tensión da $V_o = 2s/[(s + 2)(3s + 1)]$ y $v_o = \tfrac45e^{-2t} - \tfrac{2}{15}e^{-t/3}$ V.

### Ejemplo 16.3 del libro: un inductor con corriente inicial

Un inductor que conducía $I_o$ desde una fuente de corriente pasa, en $t = 0$, a un lazo con un resistor $R$ y una fuente de cd $V_o$ (p. 721).

![Figura 16.10 del ejemplo 16.3. a) Una fuente de corriente Io, con la flecha hacia arriba, alimenta el inductor L a través del resistor R mientras el interruptor está en la posición a; en t = 0 el interruptor pasa a la posición b y conecta, en lugar de la fuente de corriente, una fuente de cd Vo con el + arriba; la corriente i(t) baja por el inductor. b) El circuito en s: la fuente Vo/s, el resistor R, la impedancia sL y la fuente LIo de la condición inicial, con su borne + abajo, en un solo lazo con la corriente I(s) en sentido horario.](img/cap16/fig-16-10.png)

*Planteo.*
Antes de la maniobra la fuente de corriente impone $i(0^-) = I_o$ en el inductor.
Para $t > 0$ queda un solo lazo, con la fuente de cd, que en $s$ es $V_o/s$, el resistor y el inductor.
Para un lazo conviene el modelo en serie: la impedancia $sL$ más una fuente de tensión $LI_o$, con el borne $+$ del lado por el que la corriente sale del inductor, de modo que en el recorrido del lazo se suma a la fuente de cd.

*Ecuaciones.*
La LTK en el lazo, recorrido en el sentido de $I(s)$:

$$
(R + sL)\,I(s) = \frac{V_o}{s} + LI_o
$$

*Solución.*
Dividiendo por $L$ y separando el segundo término en fracciones parciales, con residuos $(V_o/L)/(R/L) = V_o/R$ en $s = 0$ y $-V_o/R$ en $s = -R/L$:

$$
I(s) = \frac{I_o}{s + R/L} + \frac{V_o/L}{s\,(s + R/L)}
= \frac{I_o}{s + R/L} + \frac{V_o/R}{s} - \frac{V_o/R}{s + R/L}
$$

$$
i(t) = \left(I_o - \frac{V_o}{R}\right)e^{-t/\tau} + \frac{V_o}{R},
\qquad
\tau = \frac{L}{R}
$$

Es la fórmula general del capítulo 7, $x(t) = x(\infty) + [x(0) - x(\infty)]\,e^{-t/\tau}$, obtenida sin proponerla.
Agrupada de otra manera, $i = I_o\,e^{-t/\tau} + (V_o/R)(1 - e^{-t/\tau})$, separa la respuesta natural (la energía inicial que se disipa) de la forzada (la que impone la fuente): cada término de $I(s)$ viene de una de las dos fuentes del circuito transformado, la de la condición inicial y la de cd.
Con $I_o = 0$ queda la respuesta al escalón, $(V_o/R)(1 - e^{-t/\tau})$.

*Verificación.*

- Valor inicial: $i(0^+) = I_o - V_o/R + V_o/R = I_o$, la corriente que el inductor ya conducía.
- Valor final: $i(\infty) = V_o/R$, el de cd con el inductor en cortocircuito, igual a $\lim_{s\to0} sI(s)$.
- Sustitución en la ecuación del lazo en el tiempo, $L\,di/dt + Ri = V_o$: la derivada aporta $-(L/\tau)(I_o - V_o/R)\,e^{-t/\tau}$, que con $L/\tau = R$ cancela el término exponencial de $Ri$, y queda $V_o$.
- Con los datos supuestos de la caja de código ($R = 2\,\Omega$, $L = 1$ H, $I_o = 1$ A, $V_o = 10$ V): $\tau = 0.5$ s, la corriente pasa de 1 A a 5 A, e $i(0.5\,\text{s}) = 3.528$ A.

El problema de práctica 16.3 es el dual, con un capacitor: $v = (V_o - I_oR)\,e^{-t/RC} + I_oR$.

??? example "Código del ejemplo 16.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap16/ejemplo_16_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_16_3.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_3.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_3.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 16.3, p. 721, dice «donde $\tau = R/L$»; debe decir $\tau = L/R$, porque el polo de (16.3.3) está en $s = -R/L$, así que la exponencial se apaga con la constante de tiempo $L/R$, y $R/L$ se mide en 1/s.

!!! warning "Errata del libro"
    El recuadro de la p. 722 dice «Problema de práctica 15.4»; debe decir 16.3, porque es el problema de la figura 16.11, cuyo pie dice «Para el problema de práctica 16.3».

*Libro: sección 16.2, ecuaciones (16.1)–(16.14), figuras 16.1–16.11, tabla 16.1, ejemplos 16.1–16.3, pp. 716–722.*

## 16.3 Análisis de circuitos

### Los métodos de cd valen en $s$

Con los elementos transformados, las derivadas y las integrales se volvieron productos por $s$ y por $1/s$, y las ecuaciones del circuito son algebraicas.
Por eso todos los teoremas de los capítulos 2 a 4 se aplican sin cambios: divisores de tensión y de corriente, nodos y lazos, superposición, transformación de fuentes, Thevenin y Norton.
La única diferencia con un circuito de cd es que los coeficientes son funciones racionales de $s$ y que, al final, hay que invertir.

Dos advertencias que el libro deja implícitas:

- Un equivalente de Thevenin obtenido en $s$ es una relación entre transformadas, no un circuito del tiempo: $V_{Th}(s)$ incluye las condiciones iniciales, y $Z_{Th}(s)$, con fuentes dependientes, puede ser un cociente de polinomios que ninguna combinación de *R*, *L* y *C* positivos reproduce.
  No se invierte el circuito equivalente: se invierte la respuesta.
- La superposición vale también para las fuentes de las condiciones iniciales.
  Un circuito con una fuente externa y dos elementos cargados tiene tres fuentes en $s$, y la respuesta es la suma de las tres respuestas parciales: la de la fuente con el circuito descargado (respuesta de **estado cero**) y la de cada condición inicial con la fuente apagada (respuesta de **entrada cero**).
  Esa separación es la que usa el ejemplo de la carga atrapada, al final de la sección.

### Ejemplo 16.4 del libro: un circuito con dos condiciones iniciales

Una fuente $v_s = 10u(t)$ V alimenta, a través de un resistor de $\tfrac{10}{3}\,\Omega$, un inductor de 5 H y un capacitor de 0.1 F en paralelo.
En $t = 0$ el inductor conduce $-1$ A, medidos hacia abajo como la fuente $i(0)/s$ de la figura 16.12b), y el capacitor tiene 5 V.
Se pide la tensión del capacitor (p. 722).

![Figura 16.12: a) una fuente vs(t) en serie con un resistor de 10/3 Ω alimenta un inductor de 5 H y un capacitor de 0.1 F, conectados en paralelo entre el nodo superior y la referencia. b) El mismo circuito en s: la fuente 10/s, el resistor de 10/3 Ω, el inductor 5s en paralelo con una fuente de corriente i(0)/s que apunta hacia abajo, y el capacitor 10/s en serie con una fuente v(0)/s, debajo de él, con el borne + arriba; la tensión del nodo superior es V1.](img/cap16/fig-16-12.png)

*Planteo.*
Hay un solo nodo con tensión desconocida, $V_1$, que es la tensión del capacitor.
Para un análisis nodal conviene el modelo en paralelo de los dos elementos: el inductor con su fuente $i(0)/s$ hacia abajo (sale del nodo) y el capacitor con su fuente $C\,v(0) = 0.5$ A entrando al nodo.
La suma de corrientes que salen del nodo es

$$
\frac{V_1 - 10/s}{10/3} + \frac{V_1}{5s} + \frac{i(0)}{s} + 0.1s\,V_1 - 0.5 = 0
$$

Con $i(0) = -1$ A, y pasando las fuentes al segundo miembro:

$$
0.1\left(s + 3 + \frac{2}{s}\right)V_1 = \frac{3}{s} + \frac{1}{s} + 0.5
\quad\Longrightarrow\quad
(s^2 + 3s + 2)\,V_1 = 5s + 40
$$

*Inversión.*
Los polos son $-1$ y $-2$, las raíces del polinomio característico del paralelo *RLC*, y los residuos se obtienen tapando cada factor:

$$
V_1(s) = \frac{5s + 40}{(s + 1)(s + 2)} = \frac{35}{s + 1} - \frac{30}{s + 2},
\qquad
v_1(t) = \left(35e^{-t} - 30e^{-2t}\right)u(t)\ \text{V}
$$

*Tres controles independientes.*

- Valor inicial: $v_1(0^+) = 35 - 30 = 5$ V, la tensión inicial del capacitor.
- Pendiente inicial: de la fórmula, $v_1'(0^+) = -35 + 60 = 25$ V/s; del circuito, en $t = 0^+$ el capacitor recibe la corriente del resistor, $(10 - 5)/(10/3) = 1.5$ A, más el amperio que el inductor deja de tomar, y $2.5\,\text{A}/0.1\,\text{F} = 25$ V/s.
- Valor final: el inductor termina en cortocircuito, así que $v_1(\infty) = 0$, lo mismo que $\lim_{s\to0}sV_1(s)$.

La tensión sube primero (llega a 10.21 V en $t = \ln(12/7) = 0.539$ s) y después decae a cero, porque el inductor acaba llevando toda la corriente de la fuente.

??? example "Código del ejemplo 16.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap16/ejemplo_16_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_16_4.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_4.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_4.m"
        ```

*La corriente del inductor (problemas de práctica 16.4 y 16.5).*
De la misma solución, $I_L = V_1/(5s) + i(0)/s = (s + 8)/[s(s + 1)(s + 2)] - 1/s$, que da $i_L(t) = 3 - 7e^{-t} + 3e^{-2t}$ A: empieza en $-1$ A y termina en $10/(10/3) = 3$ A, la corriente de cd de la fuente.

*Verificación.*
La integración numérica de las dos ecuaciones de estado del circuito, $C\,dv/dt = (v_s - v)/R - i_L$ y $L\,di_L/dt = v$, coincide con $v_1(t)$ y con $i_L(t)$ a menos de $10^{-9}$ V y $10^{-9}$ A en 2001 instantes entre 0 y 10 s (`scipy.integrate.solve_ivp`, método DOP853, tolerancia relativa $10^{-12}$).

!!! warning "Errata del libro"
    Ecuación (16.4.1), p. 722, dice $-\,i(0)/s$; debe decir $+\,i(0)/s$, porque la fuente $i(0)/s$ de la figura 16.12b) apunta hacia abajo y saca corriente del nodo $V_1$: con el signo impreso e $i(0) = -1$ A la solución sería $(5s + 20)/[(s + 1)(s + 2)]$, y no la $(5s + 40)/[(s + 1)(s + 2)]$ que el libro obtiene.

El libro escribe el segundo miembro de (16.4.2) como $3/s + 1/s + 0.5$, que es lo que da el signo correcto, y el ejemplo 16.5 usa ese signo; con el impreso habría sido $3/s - 1/s + 0.5$ y la respuesta, $15e^{-t} - 10e^{-2t}$ V.

### Ejemplo 16.5 del libro: la misma respuesta por superposición

El circuito y las condiciones iniciales son los del ejemplo 16.4, y se pide otra vez la tensión del capacitor, ahora por superposición (p. 723).

![Figura 16.13 del ejemplo 16.5: tres copias del circuito en s de la figura 16.12, una debajo de otra, con la fuente 10/s y el resistor de 10/3 Ω a la izquierda, el inductor 5s en paralelo con su fuente de corriente hacia abajo en el centro, y el capacitor 10/s en serie con su fuente de tensión, + arriba, a la derecha. a) Sólo la fuente de 10/s: las fuentes de las condiciones iniciales valen 0; la tensión del nodo es V1. b) Sólo la fuente i(0)/s del inductor: la de entrada y la del capacitor valen 0; la tensión es V2. c) Sólo la fuente del capacitor, rotulada v(0): las otras dos valen 0; la tensión es V3.](img/cap16/fig-16-13.png)

*Planteo.*
El circuito en $s$ de la figura 16.12b) tiene tres fuentes independientes: la de entrada, $10/s$, y las dos de las condiciones iniciales, $i(0)/s$ y $v(0)/s$.
La figura 16.13 dibuja los tres circuitos parciales, cada uno con una sola fuente encendida y las otras dos anuladas: una fuente de tensión anulada es un cortocircuito y una de corriente, un circuito abierto.
En los tres, del nodo salen las mismas tres ramas, el resistor de $\tfrac{10}{3}\,\Omega$, el inductor $5s$ y el capacitor $10/s$, de modo que la admitancia del nodo es siempre

$$
Y(s) = \frac{3}{10} + \frac{1}{5s} + \frac{s}{10} = 0.1\left(s + 3 + \frac2s\right) = \frac{(s + 1)(s + 2)}{10s}
$$

y sólo cambia la corriente que la fuente encendida inyecta en el nodo.

*Ecuaciones.*
Con $D(s) = (s + 1)(s + 2)$, la ecuación de cada nodo es $Y(s)\,V_k = I_k$:

- a) la fuente de entrada inyecta, a través de su resistor, $I_1 = (10/s)/(10/3) = 3/s$;
- b) la fuente $i(0)/s = -1/s$ saca corriente del nodo, es decir, inyecta $I_2 = 1/s$;
- c) la fuente $v(0)/s = 5/s$, en serie con la impedancia $10/s$ del capacitor, inyecta $I_3 = (5/s)/(10/s) = 0.5$ A, el valor $C\,v(0)$ del modelo en paralelo.

*Solución.*
Dividiendo cada corriente por $Y(s)$ e invirtiendo por fracciones parciales:

| Fuente encendida | $V_k(s)$ | $v_k(t)$, en V | $v_k(0^+)$ | Extremo |
|:--|:--|:--|:--|:--|
| a) entrada, $10/s$ | $30/D$ | $30e^{-t} - 30e^{-2t}$ | 0 | máximo de 7.5 V en $t = \ln 2 = 0.693$ s |
| b) inductor, $i(0)/s$ | $10/D$ | $10e^{-t} - 10e^{-2t}$ | 0 | máximo de 2.5 V en $t = 0.693$ s |
| c) capacitor, $v(0)/s$ | $5s/D$ | $-5e^{-t} + 10e^{-2t}$ | 5 V | mínimo de $-0.625$ V en $t = \ln 4 = 1.386$ s |

$$
v(t) = v_1 + v_2 + v_3 = \left[(30 + 10 - 5)\,e^{-t} + (-30 - 10 + 10)\,e^{-2t}\right]u(t)
= \left(35e^{-t} - 30e^{-2t}\right)u(t)\ \text{V}
$$

*Verificación.*

- Los numeradores suman $30 + 10 + 5s = 5s + 40$, el del ejemplo 16.4.
- El circuito a) se resuelve también con un divisor de tensión: el paralelo del inductor y el capacitor vale $10s/(s^2 + 2)$, y $(10/s) \cdot Z_p/(10/3 + Z_p) = 30/(s^2 + 3s + 2)$.
- Las dos primeras partes comienzan en cero y la tercera en 5 V: la superposición reparte la respuesta entre la entrada y cada condición inicial.
- La parte a) es la respuesta de estado cero.
  La suma de b) y c) es la de entrada cero, y vale $(5s + 10)/D = 5/(s + 1)$, es decir, $5e^{-t}$ V: con estas condiciones iniciales el numerador cancela el factor $s + 2$, y la energía inicial sólo excita el modo más lento.

![Gráfica de la tensión del capacitor del ejemplo 16.4 durante 6 s y sus tres partes. La fuente sola sube desde cero hasta 7.5 V y decae; la corriente inicial del inductor sola sube hasta 2.5 V y decae; la tensión inicial del capacitor sola parte de 5 V, baja a un mínimo de −0.63 V y vuelve a cero. La suma, v1, parte de 5 V y llega a 10.21 V en 0.539 s.](img/cap16/grafica-superposicion.png)

??? example "Código del ejemplo 16.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap16/ejemplo_16_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_16_5.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_5.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_5.m"
        ```

!!! warning "Errata del libro"
    Figura 16.13c), p. 723, rotula «$v(0)$» la fuente del capacitor; debe decir $v(0)/s$, como en la figura 16.12b), porque la ecuación que el libro escribe para ese circuito usa $5/s$, un escalón; una fuente $v(0) = 5$ constante en $s$ sería un impulso de tensión.

### Ejemplo 16.6 del libro: Thevenin con una fuente dependiente

Una fuente de corriente $10u(t)$ A alimenta dos ramas en paralelo: una fuente dependiente de tensión $2i_x$ en serie con 5 Ω, y un inductor de 2 H en serie con la carga de 5 Ω, por la que circula $i_x$ (p. 724).
Sin energía inicial, se piden $V_o(s)$ por el teorema de Thevenin, los valores inicial y final de $v_o$, y $v_o(t)$.

![Figura 16.14, el circuito del ejemplo 16.6: a la izquierda, la fuente de corriente is con la flecha hacia arriba; en el centro, una rama con la fuente de tensión controlada 2ix, con el + arriba, en serie con un resistor de 5 Ω; arriba, el inductor de 2 H, por el que circula Ix hacia la derecha, lleva a la rama derecha, un resistor de 5 Ω sobre el que se mide vo(t), positiva arriba.](img/cap16/fig-16-14.png)

*Planteo.*
Se retira la carga de 5 Ω y se busca el equivalente de lo que queda, visto desde los bornes de la carga, con dos ensayos: bornes abiertos, que dan $V_{Th}$, y bornes en cortocircuito, que dan $I_{sc}$.
Con una fuente dependiente, la impedancia de Thevenin no se obtiene anulando fuentes y combinando impedancias, sino como el cociente $Z_{Th} = V_{Th}/I_{sc}$.
La fuente pasa a $10/s$ y el inductor a $2s$; $V_1$ es la tensión del nodo superior, donde se unen la fuente, la rama central y el inductor.

*Ecuaciones.*
Con los bornes abiertos no circula corriente por el inductor: $I_x = 0$, la fuente dependiente vale cero y toda la corriente de la fuente pasa por el resistor de la rama central.

$$
V_{Th} = 5 \cdot \frac{10}{s} = \frac{50}{s}
$$

Con los bornes en cortocircuito, el inductor queda entre $V_1$ y la referencia, de modo que $I_x = I_{sc} = V_1/(2s)$, y la LCK en el nodo de $V_1$ es

$$
-\frac{10}{s} + \frac{V_1 - 2I_x}{5} + \frac{V_1}{2s} = 0
$$

*Solución.*
Reemplazando $I_x$ y multiplicando por $10s$ queda $[2(s - 1) + 5]\,V_1 = 100$:

$$
V_1 = \frac{100}{2s + 3},
\qquad
I_{sc} = \frac{V_1}{2s} = \frac{50}{s\,(2s + 3)},
\qquad
Z_{Th} = \frac{V_{Th}}{I_{sc}} = 2s + 3
$$

Con la carga conectada al equivalente, un divisor de tensión da la salida:

$$
V_o = \frac{5}{5 + Z_{Th}}\,V_{Th} = \frac{5}{2s + 8} \cdot \frac{50}{s} = \frac{125}{s\,(s + 4)}
$$

Los teoremas del capítulo 15 dan los extremos antes de invertir: $v_o(0^+) = \lim_{s\to\infty} sV_o = \lim_{s\to\infty} 125/(s + 4) = 0$ y $v_o(\infty) = \lim_{s\to0} 125/(s + 4) = 31.25$ V; el segundo vale porque el único polo de $sV_o$, $-4$, está a la izquierda.
Los residuos son $125/4 = 31.25$ en $s = 0$ y $125/(-4) = -31.25$ en $s = -4$:

$$
v_o(t) = 31.25\left(1 - e^{-4t}\right)u(t)\ \text{V}
$$

*Verificación.*

- $Z_{Th}$ con una fuente de prueba: con la fuente de corriente abierta, una corriente $I_t$ que entra por el borne superior de la carga recorre el inductor y la rama central, de modo que $I_x = -I_t$ y la tensión entre bornes es $2s\,I_t + 5I_t + 2I_x = (2s + 3)\,I_t$.
  La fuente dependiente resta 2 Ω a los 5 Ω de su rama: el equivalente es un resistor de 3 Ω en serie con el inductor de 2 H, y la constante de tiempo con la carga es $2/(3 + 5) = 0.25$ s, la inversa del polo.
- Sin el teorema, con la carga conectada: $I_x = V_1/(2s + 5)$ y la LCK $-10/s + (V_1 - 2I_x)/5 + I_x = 0$ dan $I_x = 25/[s(s + 4)]$ y $V_o = 5I_x$, la misma función.
- En cd, con el inductor en cortocircuito: $I_x = 6.25$ A, $V_1 = v_o = 31.25$ V, la fuente dependiente vale 12.5 V y la rama central lleva $(31.25 - 12.5)/5 = 3.75$ A; las dos ramas suman los 10 A de la fuente.
- La integración numérica de la ecuación del inductor (`solve_ivp`, DOP853, tolerancia relativa $10^{-12}$) coincide con la fórmula a menos de $10^{-10}$ V entre 0 y 3 s.

El problema de práctica 16.6 repite el método con otra fuente dependiente y da $v_o = 3.333 + 0.6667e^{-0.3t}$ V.

??? example "Código del ejemplo 16.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap16/ejemplo_16_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_16_6.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_6.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_6.m"
        ```

!!! warning "Errata del libro"
    Pie de la figura 16.15, p. 725, dice «Para el ejemplo 16.16»; debe decir ejemplo 16.6, porque la figura muestra los dos circuitos de Thevenin de ese ejemplo, y el ejemplo 16.16 es la síntesis con un amplificador operacional de la p. 743.

### Ejemplo: reconexión de un banco de capacitores con carga atrapada

Ejemplo original.
Se retoma el banco de 6 Mvar de los capítulos [8](cap08-circuitos-de-segundo-orden.md) y [15](cap15-introduccion-a-la-transformada-de-laplace.md), con sus datos supuestos: barra de 13.2 kV, 50 Hz, $L_s = 2.2185\,\text{mH}$, $R_s = 0.0697\,\Omega$ y $C = 109.61\,\mu\text{F}$ por fase.
El interruptor del banco lo desconectó en un cero de corriente, que en un capacitor coincide con un pico de tensión, y el banco quedó cargado.
Sus resistores de descarga tienen la constante de tiempo del ejemplo del [capítulo 7](cap07-circuitos-de-primer-orden.md) (20 MΩ con cada unidad de 5 µF, $\tau = 100$ s; las unidades en paralelo conservan esa $\tau$), así que medio segundo después conserva el 99.5 % de la tensión.
Un automatismo lo reconecta en ese momento, en el peor caso: el banco quedó en $v_C(0^-) = -V_m$ y el interruptor cierra cuando la fuente pasa por $+V_m$.

- a) Dibujar el circuito en $s$ con la condición inicial como fuente, y escribir $I(s)$ y $V_C(s)$.
- b) Con la fuente reemplazada por un escalón $V_m$ (el modelo del capítulo 8), calcular los picos de corriente y de tensión, y compararlos con los del banco descargado.
- c) Con la fuente real $V_m\cos\omega t$, separar la respuesta en la parte que produce la fuente y la que produce la carga atrapada.
- d) Encontrar el instante de cierre que elimina el transitorio.

*a) El circuito en $s$.*
El circuito es un *RLC* serie: la fuente $E(s)$, $R_s$, $sL_s$, y el capacitor con su modelo en serie, $1/(sC)$ más una fuente $v_0/s$ con $v_0 = v_C(0^-)$.
La inductancia parte sin corriente.

![Esquema propio del circuito en s de la reconexión del banco, por fase: a la izquierda, la fuente de la red E(s), con el + arriba; arriba, la corriente I(s) hacia la derecha, el resistor Rs de 0.0697 Ω y la impedancia sLs, con Ls de 2.2185 mH; a la derecha, bajando, la impedancia 1/(sC) del banco, con C de 109.61 µF, y la fuente v0/s de la condición inicial, con el + arriba; la tensión del banco, VC(s), se mide sobre las dos, con el + arriba. Abajo, la nota: banco con v0 = vC(0−) = −Vm (datos supuestos).](img/cap16/esquema-carga-atrapada.png)

Con $Z(s) = R_s + sL_s + 1/(sC)$, la ecuación del lazo es $E(s) = Z(s)\,I(s) + v_0/s$:

$$
I(s) = \frac{E(s) - v_0/s}{Z(s)},
\qquad
V_C(s) = \frac{I(s)}{sC} + \frac{v_0}{s}
$$

*b) Con la fuente como escalón.*
Con $E = V_m/s$ el numerador es $(V_m - v_0)/s$: sólo importa la tensión entre los contactos del interruptor en el instante del cierre.
Con $\alpha = R_s/(2L_s) = 15.71\,\text{s}^{-1}$ y $\omega_d = 2027.8\,\text{rad/s}$, como en el capítulo 15,

$$
I(s) = \frac{(V_m - v_0)/L_s}{(s + \alpha)^2 + \omega_d^2}
\quad\Longrightarrow\quad
i(t) = \frac{V_m - v_0}{\omega_dL_s}\,e^{-\alpha t}\,\text{sen}\,\omega_dt
$$

$$
v_C(t) = V_m - (V_m - v_0)\,e^{-\alpha t}\left(\cos\omega_dt + \frac{\alpha}{\omega_d}\,\text{sen}\,\omega_dt\right)
$$

La segunda fórmula se obtiene de la del banco descargado del capítulo 15 con $V_m - v_0$ en el lugar del salto; su valor inicial es $v_0$ y su valor final, $V_m$.
La tensión máxima ocurre en $t = \pi/\omega_d = 1.549$ ms y vale $V_m + (V_m - v_0)\,e^{-\alpha\pi/\omega_d}$, con $e^{-\alpha\pi/\omega_d} = 0.9760$:

| Caso | $V_m - v_0$ | Pico de $i$ (a 0.771 ms) | Pico de $v_C$ (a 1.549 ms) |
|:--|:--|:--|:--|
| Banco descargado, $v_0 = 0$ | $V_m$ | 2366.8 A | $1.976\,V_m = 21.30$ kV |
| Media carga opuesta, $v_0 = -V_m/2$ | $1.5\,V_m$ | 3550.3 A | $2.464\,V_m = 26.56$ kV |
| Carga atrapada, $v_0 = -V_m$ | $2V_m$ | 4733.7 A | $2.952\,V_m = 31.82$ kV |

La corriente se duplica y la tensión del banco llega casi a $3V_m$: la oscilación comienza en $-V_m$ y, con muy poco amortiguamiento, se refleja casi entera al otro lado del valor final $+V_m$.

*c) Con la fuente senoidal: estado cero más entrada cero.*
Con $E(s) = V_m s/(s^2 + \omega^2)$, la corriente se separa por superposición:

$$
I(s) = \underbrace{\frac{E(s)}{Z(s)}}_{\text{la fuente, banco descargado}} \; \underbrace{-\;\frac{v_0/s}{Z(s)}}_{\text{la carga atrapada, fuente apagada}}
$$

La primera parte es la del capítulo 15, con un par de polos en $\pm j\omega$ (residuo $190.13\angle 89.86^\circ$ A, el régimen de 50 Hz) y otro en $-\alpha \pm j\omega_d$ (residuo $1227.32\angle{-90.02^\circ}$ A).
La segunda vale $-(v_0/L_s)/[(s + \alpha)^2 + \omega_d^2]$: sólo tiene los polos del circuito, y su residuo en $-\alpha + j\omega_d$ es $-v_0/(2j\omega_dL_s) = 1197.87\angle{-90^\circ}$ A para $v_0 = -V_m$.

| Polo | Residuo con banco descargado | Residuo con carga atrapada $-V_m$ |
|:--|:--|:--|
| $+j314.16$ (régimen) | $190.13\angle 89.86^\circ$ A | $190.13\angle 89.86^\circ$ A |
| $-15.71 + j2027.8$ (transitorio) | $1227.32\angle{-90.02^\circ}$ A | $2425.19\angle{-90.01^\circ}$ A |

El residuo del régimen no cambia: la condición inicial no altera lo que calcula un análisis fasorial, sólo el transitorio, cuya amplitud ($2|K|$) pasa de 2454.6 A a 4850.4 A.
Los picos de la suma son 4701.9 A a los 0.765 ms y $2.884\,V_m = 31.08$ kV a los 1.531 ms en el banco, contra 2335.4 A y $1.909\,V_m = 20.58$ kV del banco descargado.

![Gráfica de la reconexión del banco durante 5 ms con la fuente coseno, en tres casos. Arriba, la corriente: con el banco descargado oscila con unos 2.3 kA de pico; con la carga atrapada de −Vm, con unos 4.7 kA; con el banco cargado a +Vm queda casi en cero. Abajo, la tensión del banco: descargado, parte de cero y llega a 20.58 kV; con carga atrapada parte de −10.78 kV y llega a 31.08 kV a los 1.53 ms; cargado a +Vm, parte de 10.78 kV y sigue suavemente a la fuente.](img/cap16/grafica-carga-atrapada.png)

*d) El cierre que no produce transitorio.*
En el modelo de cd, toda la respuesta transitoria es proporcional a $V_m - v_0$: si el interruptor cierra cuando la tensión de la fuente es igual a la que quedó atrapada en el banco ($v_0 = +V_m$, cerrando en un pico de la misma polaridad), la tensión entre contactos es nula y no hay transitorio.
Con la fuente senoidal, el residuo del polo del circuito no se anula del todo: la suma de $1227.32\angle{-90.02^\circ}$ A (la fuente) y $-1197.87\angle{-90^\circ}$ A (la carga atrapada de $+V_m$) deja $29.46\angle{-90.91^\circ}$ A, es decir, una oscilación de 58.9 A de amplitud en lugar de 4850 A.
La diferencia es el factor $1/(1 - \omega^2/\omega_0^2) = 1.0246$ del capítulo 15, que separa el residuo de la fuente del de la condición inicial.

*Verificación.*
Los residuos se calcularon con `scipy.signal.residue` sobre $I(s)$ completa y coinciden con la suma de las dos partes; la integración directa de las ecuaciones del lazo reproduce los picos.
Con los datos supuestos sin redondear, la suma de residuos da 4701.91 A a los 0.7650 ms y 31.084 kV a los 1.5311 ms.
Un análisis `.tran` en ngspice del *RLC* serie con los valores de la netlist de las diapositivas (0.0697 Ω, 2.2185 mH, 109.61 µF, `IC=-10777.8` en el capacitor y la fuente coseno), con paso de 0.2 µs, da 4701.90 A a los 0.7650 ms y 31.084 kV a los 1.5310 ms; la centésima de diferencia en la corriente viene del redondeo de los elementos.

*Interpretación.*
Desde el dominio $s$, la carga atrapada es una fuente más, y la superposición determina cuánto agrega: el mismo transitorio que la fuente, escalado por la tensión entre contactos.
El mismo mecanismo aparece en el **recierre de una línea**: al abrir una línea en vacío, su capacitancia queda cargada a la tensión de pico, y un recierre rápido en la polaridad opuesta la somete a un salto de $2V_m$, con sobretensiones del orden de $3V_m$ en un modelo concentrado.
En una línea real la capacitancia está distribuida y el transitorio es de ondas viajeras, que este modelo no representa; sin embargo, la solución es la misma que sugiere el inciso d): elegir el instante de cierre (maniobra sincronizada) o reducir la tensión entre contactos antes de cerrar (resistores de preinserción), y lo que se elige depende del estado de la red, es decir, de la topología en el momento de la maniobra.

*Libro: sección 16.3, figuras 16.12–16.17, ejemplos 16.4–16.6, pp. 722–725.*

## 16.4 Funciones de transferencia

### Definición

Dividiendo la transformada de una salida por la de una entrada, con todas las condiciones iniciales en cero, se obtiene la **función de transferencia**:

$$
H(s) = \frac{Y(s)}{X(s)}
\tag{16.15}
$$

En redes eléctricas se la llama también **función red**.
La condición de energía inicial nula es esencial: con condiciones iniciales, la salida tiene una parte que no depende de la entrada (la respuesta de entrada cero de la sección 16.3), y el cociente dejaría de ser una propiedad de la red.

Según se tome como entrada y como salida una tensión o una corriente, resultan cuatro tipos (16.16):

| $H(s)$ | Salida / entrada | Dimensión |
|:--|:--|:--|
| ganancia de tensión | $V_o(s)/V_i(s)$ | adimensional |
| ganancia de corriente | $I_o(s)/I_i(s)$ | adimensional |
| impedancia (de transferencia) | $V(s)/I(s)$ | Ω |
| admitancia (de transferencia) | $I(s)/V(s)$ | S |

Una misma red tiene tantas funciones de transferencia como pares de entrada y salida se elijan; algunos autores reservan el nombre para las dos primeras.

### Dos maneras de calcularla

- **Suponer la entrada:** se pone una entrada cualquiera $X(s)$, se calcula la salida con cualquier técnica (divisores, nodos, lazos) y se divide.
- **Método de la escalera:** se supone la salida, $1\,\text{V}$ o $1\,\text{A}$, y se recorre el circuito hacia la fuente con la ley de Ohm y las leyes de Kirchhoff, rama por rama, hasta obtener la entrada necesaria; $H(s)$ es la inversa de esa entrada.
  No requiere resolver ningún sistema de ecuaciones, y por eso conviene en las redes en escalera con muchos tramos.

Los dos métodos se apoyan en la linealidad: la salida es proporcional a la entrada, y es equivalente fijar una o la otra.
Si la salida de 1 V requiere la entrada $X_1(s)$, una entrada $X(s)$ cualquiera produce $X(s)/X_1(s)$, y el cociente entre salida y entrada es $1/X_1(s)$.
El método de la escalera sirve cuando cada paso hacia la fuente queda determinado por el anterior, como en una cadena de ramas en serie y en paralelo; en un circuito con un puente, o con una fuente dependiente controlada desde otro tramo, algún paso deja una incógnita y hay que volver a nodos o lazos.
El ejemplo 16.8 aplica los dos métodos al mismo circuito.

### Respuesta al impulso

Conocida $H(s)$, la salida para cualquier entrada es

$$
Y(s) = H(s)\,X(s)
\tag{16.17}
$$

Con $x(t) = \delta(t)$, $X(s) = 1$ y la salida es la propia función de transferencia:

$$
h(t) = \mathcal{L}^{-1}[H(s)]
\tag{16.19}
$$

La **respuesta al impulso** $h(t)$ y la función de transferencia son la misma información en los dos dominios, y (16.17) es el teorema de convolución del capítulo 15: $y = h * x$.

### Lo que dice $H(s)$ sin invertir nada

- **Polos:** son las frecuencias naturales de la red, las raíces de su ecuación característica (capítulo 8); no dependen de la entrada ni de las condiciones iniciales.
  En la respuesta completa aparecen junto con los polos de la excitación, como en todos los ejemplos del capítulo 15.
- **Ceros:** son las frecuencias complejas que la red bloquea; un cero en el origen, por ejemplo, impide que pase la cd (un capacitor en serie).
- **Ganancia de cd:** $H(0)$ es la relación entre salida y entrada en régimen de cd, si los polos están a la izquierda.
- **Respuesta en frecuencia:** $H(j\omega)$ es la función de transferencia senoidal del capítulo 14; la respuesta de régimen a $X_m\cos\omega t$ es $|H(j\omega)|X_m\cos(\omega t + \angle H(j\omega))$, que es el residuo del par de polos $\pm j\omega$.

### Origen de la respuesta de régimen senoidal

La última viñeta se demuestra con una expansión en fracciones parciales.
Con la entrada $x(t) = X_m\cos\omega t$, cuya transformada es $X_m s/(s^2 + \omega^2)$, la salida es

$$
Y(s) = H(s)\,\frac{X_m\,s}{(s - j\omega)(s + j\omega)}
$$

y tiene los polos de $H(s)$ más el par $\pm j\omega$ de la fuente.
El residuo en $s = j\omega$ se obtiene tapando el factor $s - j\omega$:

$$
K = H(j\omega)\,\frac{X_m\,j\omega}{2j\omega} = \frac{X_m}{2}\,H(j\omega)
$$

Con la regla del par complejo del capítulo 15, el par $\pm j\omega$ aporta $2|K|\cos(\omega t + \angle K)$, es decir,

$$
y_{ss}(t) = X_m\,|H(j\omega)|\cos\left(\omega t + \angle H(j\omega)\right)
$$

Los demás términos de la expansión tienen los polos de $H(s)$ y se apagan si todos están en el semiplano izquierdo.
Dos consecuencias: el análisis fasorial de los capítulos 9 a 14 es el cálculo de ese único residuo, y sólo describe la respuesta después del transitorio; y una red con algún polo a la derecha no tiene régimen permanente, aunque $H(j\omega)$ se pueda evaluar.

### Ejemplo 16.7 del libro: de un par entrada–salida a la respuesta al impulso

De un sistema lineal se conoce una sola medición: la entrada $e^{-t}u(t)$ produce la salida $10e^{-t}\cos 4t\,u(t)$.
Se piden la función de transferencia y la respuesta al impulso (p. 727); no hay circuito.

*Planteo.*
Por la definición (16.15), $H(s)$ es el cociente de las dos transformadas, siempre que el par se haya medido con el sistema en reposo.
La respuesta al impulso es su inversa, (16.19).

*Ecuaciones.*
Con los pares de la exponencial y del coseno amortiguado de la tabla 15.2:

$$
X(s) = \frac{1}{s + 1},
\qquad
Y(s) = \frac{10\,(s + 1)}{(s + 1)^2 + 4^2}
$$

*Solución.*

$$
H(s) = \frac{Y(s)}{X(s)} = \frac{10\,(s + 1)^2}{(s + 1)^2 + 16} = \frac{10\,(s^2 + 2s + 1)}{s^2 + 2s + 17}
$$

El numerador y el denominador tienen el mismo grado, así que antes de invertir se divide: $10(s^2 + 2s + 1) = 10(s^2 + 2s + 17) - 160$, y

$$
H(s) = 10 - \frac{160}{(s + 1)^2 + 16} = 10 - 40\,\frac{4}{(s + 1)^2 + 4^2}
$$

$$
h(t) = 10\,\delta(t) - 40\,e^{-t}\,\text{sen}\,4t\,u(t)
$$

Una $H(s)$ que no es estrictamente propia tiene un impulso en su respuesta al impulso: la salida copia parte de la entrada sin demora.
Los polos están en $-1 \pm j4$ y hay un cero doble en $-1$; uno de esos ceros cancela el polo de la entrada, y por eso la salida medida no contiene un término $e^{-t}$ sin coseno.

*Verificación.*

- Por convolución en el tiempo, $y = h * x$: el impulso aporta $10e^{-t}$, y el otro término, $-40\int_0^t e^{-\lambda}\,\text{sen}\,4\lambda\;e^{-(t - \lambda)}\,d\lambda = -40\,e^{-t}\,(1 - \cos 4t)/4$; la suma es $10e^{-t}\cos 4t$, la salida dada.
  La misma integral, evaluada numéricamente en 0.3 s, 1 s y 2 s, coincide con la salida dada a menos de $10^{-12}$.
- El coeficiente del impulso es $H(\infty) = 10$, y explica que la salida salte a $y(0^+) = 10$ cuando la entrada salta a 1.
- La ganancia de cd es $H(0) = 10/17 = 0.588$.

??? example "Código del ejemplo 16.7"

    === "Python"

        ```python title="ejemplo_16_7.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_7.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_7.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 16.7, p. 727, dice «De la tabla 16.2, se obtiene»; debe decir tabla 15.2, porque el capítulo 16 no tiene tabla 16.2 (su única tabla es la 16.1, de impedancias) y el par de la senoide amortiguada que se usa está en la tabla 15.2.

Problema de práctica 16.7: con $H = 2s/(s + 6)$ y $X = 1/(s + 3)$, la salida es $-2e^{-3t} + 4e^{-6t}$, y $h = 2\delta(t) - 12e^{-6t}$.

### Ejemplo 16.8 del libro: una impedancia de transferencia por dos métodos

En el circuito de la figura 16.18, ya en $s$, la fuente entrega la corriente $I_o$ a dos ramas en paralelo: una con la impedancia $s$ y un resistor de 4 Ω, y otra con un capacitor de impedancia $1/(2s)$ y un resistor de 2 Ω, cuya tensión es $V_o$.
Se pide $H(s) = V_o/I_o$ (p. 728).

![Figura 16.18, el circuito del ejemplo 16.8, ya en s: una fuente V(s), con el + arriba, entrega Io a través de un resistor de 1 Ω a un nodo superior; de ese nodo baja I1 por una rama con la impedancia s y un resistor de 4 Ω, y sigue I2 por un capacitor de impedancia 1/(2s) hacia un resistor de 2 Ω que baja a la referencia, sobre el que se mide Vo, positiva arriba.](img/cap16/fig-16-18.png)

*Planteo.*
La entrada es una corriente y la salida una tensión, así que $H(s)$ es una impedancia de transferencia, en ohms.
El resistor de 1 Ω en serie con la fuente no interviene: conduce $I_o$ cualquiera sea su valor, y sólo cambiaría la tensión que la fuente necesita.
Se aplican los dos métodos de la sección: suponer la entrada, con un divisor de corriente, y suponer la salida, con la escalera.

*Ecuaciones.*
Método 1, con $I_o$ dada: la rama de salida, de impedancia $2 + 1/(2s)$, recibe la parte de $I_o$ que fija la impedancia de la otra rama, $s + 4$.

$$
I_2 = \frac{s + 4}{(s + 4) + 2 + 1/(2s)}\,I_o,
\qquad
V_o = 2I_2
$$

Método 2, con $V_o = 1$ V, desde la salida hacia la fuente:

$$
I_2 = \frac{1}{2},
\qquad
V_1 = I_2\left(2 + \frac{1}{2s}\right) = \frac{4s + 1}{4s},
\qquad
I_1 = \frac{V_1}{s + 4},
\qquad
I_o = I_1 + I_2
$$

*Solución.*
Con el método 1, multiplicando el numerador y el denominador por $2s$:

$$
H(s) = \frac{V_o}{I_o} = \frac{2\,(s + 4)}{s + 6 + 1/(2s)} = \frac{4s\,(s + 4)}{2s^2 + 12s + 1}
$$

Con el método 2, como $(4s + 1) + 2s(s + 4) = 2s^2 + 12s + 1$,

$$
I_o = \frac{4s + 1}{4s\,(s + 4)} + \frac12 = \frac{2s^2 + 12s + 1}{4s\,(s + 4)},
\qquad
H(s) = \frac{1}{I_o} = \frac{4s\,(s + 4)}{2s^2 + 12s + 1}
$$

La función tiene ceros en 0 y en $-4$, y polos reales en $-5.915$ y $-0.0845$.

*Verificación.*

- En $s = 0$ el capacitor es un circuito abierto y la rama de salida no conduce: $H(0) = 0$, el cero en el origen.
- Para $s \to \infty$ el inductor es un circuito abierto y toda la corriente pasa por la rama de salida: $H(\infty) = 2\,\Omega$, el cociente $4s^2/2s^2$ de los términos de mayor grado.
- En $s = -4$ la impedancia de la otra rama, $s + 4$, se anula y esa rama toma toda la corriente: es el segundo cero.
- Con un valor numérico, $s = 1$: la escalera da $I_o = 0.75$ A y $H = 1.3333\,\Omega$; la fórmula, $20/15 = 1.3333\,\Omega$.
- El problema de práctica 16.8 pide la otra rama, y se obtiene de la misma escalera: $I_1/I_o = (4s + 1)/(2s^2 + 12s + 1)$.
  Sumada con $I_2/I_o = H/2$ da 1, como exige la LCK.

??? example "Código del ejemplo 16.8"

    === "Python"

        ```python title="ejemplo_16_8.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_8.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_8.m"
        ```

### Ejemplo 16.9 del libro: una función de transferencia y tres respuestas

Una fuente $V_i$ alimenta, a través de 1 Ω, un nodo $a$ con un resistor de 1 Ω a tierra; de ese nodo sale un inductor de 1 H (impedancia $s$) hacia una carga de 1 Ω, cuya tensión es $V_o$.
Se piden la función de transferencia $V_o/V_i$, la respuesta al impulso y las respuestas a $u(t)$ y a $8\cos 2t$ (p. 729).

![Figura 16.19: una fuente Vi en serie con un resistor de 1 Ω llega al nodo a; entre a y el nodo inferior b hay otro resistor de 1 Ω; desde a, un inductor de impedancia s lleva a un resistor de carga de 1 Ω, sobre el que se mide Vo.](img/cap16/fig-16-19.png)

*a) Por el método de la escalera.*
El libro usa dos divisores de tensión; aquí se usa el otro método.
Con $V_o = 1$ V, la carga y el inductor llevan 1 A, y la tensión del nodo $a$ es $V_a = 1 \cdot (s + 1) = s + 1$.
El resistor de 1 Ω del nodo $a$ lleva $s + 1$ A, así que por el resistor de entrada pasan $(s + 1) + 1 = s + 2$ A, y la fuente tiene que valer $V_i = V_a + 1 \cdot (s + 2) = 2s + 3$.
Entonces

$$
H(s) = \frac{V_o}{V_i} = \frac{1}{2s + 3} = \frac{1/2}{s + 3/2}
$$

Un polo en $-1.5$ y ningún cero finito.
La ganancia de cd es $H(0) = 1/3$: con el inductor en cortocircuito, la fuente ve 1 Ω en serie con dos resistores de 1 Ω en paralelo, y el divisor da $0.5/1.5$.

*b) Respuesta al impulso.*
$h(t) = \tfrac12\,e^{-1.5t}\,u(t)$.

*c) Respuesta al escalón.*
$V_o = 1/[2s(s + 1.5)] = \tfrac13\left[1/s - 1/(s + 1.5)\right]$, y $v_o = \tfrac13\left(1 - e^{-1.5t}\right)$ V; el valor final es $H(0)$.

*d) Respuesta a $8\cos 2t$.*
Ahora $V_i = 8s/(s^2 + 4)$ y

$$
V_o(s) = \frac{4s}{(s + 1.5)(s^2 + 4)}
$$

El residuo del polo de la red es $4(-1.5)/(2.25 + 4) = -0.96$, y el del polo $s = j2$ de la fuente es $K = 2/(1.5 + j2) = 0.8\angle{-53.13^\circ}$; con la regla del par complejo del capítulo 15,

$$
v_o(t) = -0.96\,e^{-1.5t} + 1.6\cos(2t - 53.13^\circ)\ \text{V}
= \tfrac{24}{25}\left(-e^{-1.5t} + \cos 2t + \tfrac43\,\text{sen}\,2t\right)\ \text{V}
$$

que es la forma en que la escribe el libro, con los coeficientes $-24/25$, $24/25$ y $64/25$ de su método algebraico.

*Controles.*
El término de régimen es el análisis fasorial: $8H(j2) = 8/(3 + j4) = 1.6\angle{-53.13^\circ}$.
El valor inicial es $v_o(0^+) = -0.96 + 0.96 = 0$, como debe ser, porque la tensión de la carga es la corriente del inductor por 1 Ω.
La integración numérica del circuito con la fuente coseno (`solve_ivp`, DOP853, tolerancia relativa $10^{-12}$) coincide con la fórmula a menos de $10^{-11}$ V entre 0 y 10 s.

??? example "Código del ejemplo 16.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap16/ejemplo_16_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_16_9.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_9.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_9.m"
        ```

!!! warning "Errata del libro"
    Pie de la figura 16.19, p. 729, dice «Para el ejemplo 16.19»; debe decir ejemplo 16.9, porque es la figura que cita el enunciado del ejemplo 16.9, y el capítulo sólo llega hasta el ejemplo 16.16.

El problema de práctica 16.9 repite todo con otra red, de función de transferencia $2/(s + 4)$, y da $3.2\left(-e^{-4t} + \cos 2t + \tfrac12\,\text{sen}\,2t\right)$ V para la entrada coseno.

*Libro: sección 16.4, ecuaciones (16.15)–(16.19), figuras 16.18–16.20, ejemplos 16.7–16.9, pp. 726–730.*

## 16.5 Variables de estado

### Por qué otra formulación

Una función de transferencia vincula una entrada con una salida.
Muchos sistemas tienen varias entradas y varias salidas (la figura 16.21 del libro dibuja uno con $m$ entradas y $p$ salidas), y describirlos con funciones de transferencia exige una por cada par.
El **método de variables de estado** describe el comportamiento interno del sistema con un conjunto de variables, y de él se obtienen todas las salidas para todas las entradas.
El libro lo presenta en pocas páginas, como introducción a un tema que en control y en sistemas de potencia ocupa cursos enteros.

### Las variables de estado

Las variables de estado son las que, conocidas en un instante junto con las entradas desde ese instante, determinan todo el comportamiento futuro; cualquier otra tensión o corriente se obtiene de ellas con ecuaciones algebraicas.
La definición del libro:

> «Una variable de estado es una propiedad física que caracteriza el estado de un sistema, sin considerar cómo alcanzó dicho estado el sistema.» (p. 731)

En un circuito, las variables de estado naturales son las **corrientes de los inductores** y las **tensiones de los capacitores**: son las que guardan la energía y las que no pueden saltar, es decir, las mismas condiciones iniciales que la sección 16.2 convirtió en fuentes.
Un circuito con $n$ elementos almacenadores independientes tiene $n$ variables de estado, y su orden es $n$.

### La forma estándar

Las ecuaciones del circuito se escriben como un sistema de ecuaciones diferenciales de **primer orden**, una por variable de estado, más las ecuaciones algebraicas de las salidas:

$$
\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{z}
\tag{16.21a}
$$

$$
\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{z}
\tag{16.21b}
$$

donde $\mathbf{x}$ es el vector de estado ($n$ componentes), $\mathbf{z}$ el de entradas ($m$), $\mathbf{y}$ el de salidas ($p$), y el punto indica derivada respecto del tiempo.
Las matrices tienen nombre:

| Matriz | Dimensión | Nombre en el libro | Qué describe |
|:--|:--|:--|:--|
| $\mathbf{A}$ | $n \times n$ | matriz del sistema | cómo evoluciona el estado por sí solo |
| $\mathbf{B}$ | $n \times m$ | matriz de acoplamiento de entrada | cómo las entradas mueven el estado |
| $\mathbf{C}$ | $p \times n$ | matriz de salida | qué combinación del estado se mide |
| $\mathbf{D}$ | $p \times m$ | matriz de alimentación hacia delante | qué parte de la entrada pasa directo a la salida |

Con una sola entrada y una sola salida, $m = p = 1$: $\mathbf{B}$ es una columna, $\mathbf{C}$ una fila y $\mathbf{D}$ un número.
La ecuación (16.21a) dice cómo cambia el estado, y por eso es diferencial; la (16.21b) es algebraica, porque cualquier otra magnitud del circuito es, en cada instante, una combinación del estado y de las entradas.

!!! warning "Errata del libro"
    Definición que sigue a (16.20), p. 731, dice $\dot{\mathbf{x}}(t)$ para el vector de componentes $x_1(t), \ldots, x_n(t)$; debe decir $\mathbf{x}(t)$, porque es el vector de estado sin derivar, y el libro define a continuación $\dot{\mathbf{x}}(t)$ como el vector de las derivadas $\dot x_1(t), \ldots, \dot x_n(t)$.

### Del modelo de estado a la función de transferencia

Transformando (16.21a) con condiciones nulas, $s\mathbf{X} = \mathbf{A}\mathbf{X} + \mathbf{B}\mathbf{Z}$, es decir $(s\mathbf{I} - \mathbf{A})\mathbf{X} = \mathbf{B}\mathbf{Z}$, y

$$
\mathbf{X}(s) = (s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B}\,\mathbf{Z}(s)
\tag{16.22}
$$

Llevado a (16.21b), la **matriz de transferencia** es

$$
\mathbf{H}(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}
\tag{16.24}
$$

con un elemento $H_{kj}(s)$ por cada par salida–entrada.
Casi siempre $\mathbf{D} = \mathbf{0}$ y queda $\mathbf{H} = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B}$ (16.25), estrictamente propia.

Dos consecuencias que el libro usa sin enunciarlas:

- **Los polos son los autovalores de $\mathbf{A}$.**
  La inversa es la adjunta dividida por el determinante, $(s\mathbf{I} - \mathbf{A})^{-1} = \operatorname{adj}(s\mathbf{I} - \mathbf{A})/\det(s\mathbf{I} - \mathbf{A})$, así que todas las funciones de transferencia del sistema comparten el denominador $\det(s\mathbf{I} - \mathbf{A})$, el polinomio característico de $\mathbf{A}$.
  Los polos son una propiedad de la red, no del par entrada–salida (salvo que un cero cancele alguno).
- **Las condiciones iniciales se incorporan directamente.**
  Sin suponerlas nulas, la transformada de (16.21a) da $\mathbf{X}(s) = (s\mathbf{I} - \mathbf{A})^{-1}\left[\mathbf{x}(0) + \mathbf{B}\mathbf{Z}(s)\right]$: el estado inicial es una entrada más, como las fuentes de las condiciones iniciales de la sección 16.2.

El libro sugiere MATLAB para estos cálculos; en Python, `scipy.signal.ss2tf` pasa de $(\mathbf{A}, \mathbf{B}, \mathbf{C}, \mathbf{D})$ a la función de transferencia, `numpy.linalg.eigvals` da los autovalores y `scipy.signal.lsim` simula la respuesta a entradas cualesquiera.

### El procedimiento para un circuito

1. Elegir como variables de estado las corrientes de los inductores y las tensiones de los capacitores, con sentidos que respeten la convención pasiva.
2. Con las leyes de Kirchhoff, expresar la tensión de cada inductor y la corriente de cada capacitor en función de las variables de estado y de las entradas; eliminar las demás variables del circuito.
   Es el paso laborioso.
3. Escribir las salidas en función del estado y de las entradas, y ordenar todo en la forma (16.21).

Un sistema descrito por una ecuación diferencial de orden $n$ también se lleva a la forma estándar: se toman como estado la salida y sus $n - 1$ primeras derivadas, y la última ecuación de estado es la propia ecuación diferencial despejada (ejemplo 16.12 del libro).

### Ejemplo 16.10 del libro: el modelo de estado de un circuito de segundo orden

Una fuente $v_s$ alimenta, a través de un inductor $L$, un resistor $R$ y un capacitor $C$ conectados en paralelo; la salida es la corriente $i_x$ del resistor.
Con $R = 1\,\Omega$, $C = 0.25$ F y $L = 0.5$ H, se piden el modelo de estado y $H(s) = I_x/V_s$ (p. 733).

![Figura 16.22: una fuente vs alimenta un inductor L, que lleva la corriente i hacia el nodo 1, con la tensión vL marcada + a la izquierda; desde el nodo 1 bajan un resistor R, con la corriente ix, y un capacitor C, con la tensión v positiva arriba; la corriente del capacitor es ic.](img/cap16/fig-16-22.png)

*Ecuaciones de estado.*
El estado lo forman $i$, que circula por el inductor, y $v$, la tensión sobre el capacitor.
En el nodo 1 la corriente del inductor se reparte entre el resistor y el capacitor, $i = v/R + C\dot v$; en el lazo exterior, $v_s = L\,\dot{\imath} + v$.
Despejando las derivadas:

$$
\dot v = -\frac{v}{RC} + \frac{i}{C},
\qquad
\dot{\imath} = -\frac{v}{L} + \frac{v_s}{L},
\qquad
i_x = \frac{v}{R}
$$

$$
\begin{bmatrix}\dot v \\ \dot{\imath}\end{bmatrix}
=
\begin{bmatrix}-1/(RC) & 1/C \\ -1/L & 0\end{bmatrix}
\begin{bmatrix}v \\ i\end{bmatrix}
+
\begin{bmatrix}0 \\ 1/L\end{bmatrix} v_s,
\qquad
i_x = \begin{bmatrix}1/R & 0\end{bmatrix}\begin{bmatrix}v \\ i\end{bmatrix}
$$

Con los valores dados, $\mathbf{A} = \begin{bmatrix}-4 & 4 \\ -2 & 0\end{bmatrix}$, $\mathbf{B} = \begin{bmatrix}0 \\ 2\end{bmatrix}$ y $\mathbf{C} = \begin{bmatrix}1 & 0\end{bmatrix}$.

*Función de transferencia.*

$$
s\mathbf{I} - \mathbf{A} = \begin{bmatrix}s + 4 & -4 \\ 2 & s\end{bmatrix},
\qquad
(s\mathbf{I} - \mathbf{A})^{-1} = \frac{1}{s^2 + 4s + 8}\begin{bmatrix}s & 4 \\ -2 & s + 4\end{bmatrix}
$$

$$
H(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B}
= \frac{\begin{bmatrix}1 & 0\end{bmatrix}\begin{bmatrix}8 \\ 2s + 8\end{bmatrix}}{s^2 + 4s + 8}
= \frac{8}{s^2 + 4s + 8}
$$

*Controles.*
Los autovalores de $\mathbf{A}$ son $-2 \pm j2$, las raíces del denominador.
Por el camino directo, el paralelo de $R$ y $C$ vale $4/(s + 4)$, el divisor de tensión con $sL = 0.5s$ da $V = 8V_s/(s^2 + 4s + 8)$, e $I_x = V/1\,\Omega$: lo mismo.
La respuesta al escalón unitario (que es lo que pide el problema 16.51, con estas mismas matrices) es $i_x = 1 - e^{-2t}(\cos 2t + \text{sen}\,2t)$ A, con el valor final $H(0) = 1$ A que da el circuito de cd ($L$ en cortocircuito, $C$ abierto).

??? example "Código del ejemplo 16.10"

    === "Python"

        ```python title="ejemplo_16_10.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_10.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_10.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 16.10, p. 733, escribe $(s\mathbf{I} - \mathbf{A})^{-1}$ como «adjunto de $\mathbf{A}$» sobre «determinante de $\mathbf{A}$»; debe decir adjunto y determinante de $(s\mathbf{I} - \mathbf{A})$, porque eso es lo que se invierte: el determinante de $\mathbf{A}$ es el número 8, y el denominador que el propio libro escribe a la derecha es $s^2 + 4s + 8$.

Problema de práctica 16.10: con $R_1 = 1$, $R_2 = 2$, $C = 0.5$ y $L = 0.2$, $\mathbf{A} = \begin{bmatrix}-2 & -2 \\ 5 & -10\end{bmatrix}$, $\mathbf{B} = \begin{bmatrix}2 \\ 0\end{bmatrix}$, $\mathbf{C} = \begin{bmatrix}0 & 2\end{bmatrix}$, y $\det(s\mathbf{I} - \mathbf{A}) = s^2 + 12s + 30$ da $H = 20/(s^2 + 12s + 30)$.

### Ejemplo 16.11 del libro: dos entradas y dos salidas

El circuito de la figura 16.24 tiene dos fuentes de tensión, $v_s$ y $v_i$, que se toman como entradas, y dos salidas: la tensión $v_o$ del resistor de 2 Ω y la corriente $i_o$ del resistor de 3 Ω.
Se piden el modelo de estado y la función de transferencia (p. 734).

![Figura 16.24, el circuito del ejemplo 16.11: a la izquierda, la fuente vs, con el + arriba, entrega i1 a través de un resistor de 1 Ω al nodo 1; del nodo 1 baja el inductor de 1/6 H con la corriente i hacia abajo; entre los nodos 1 y 2 hay un resistor de 2 Ω con la tensión vo, + a la izquierda; del nodo 2 baja el capacitor de 1/3 F con la tensión v, positiva arriba; del nodo 2, un resistor de 3 Ω, por el que sale io hacia la derecha, llega a la fuente vi, con el + arriba.](img/cap16/fig-16-24.png)

*Planteo.*
El estado lo forman la tensión $v$ del capacitor de $\tfrac13$ F, que es la del nodo 2, y la corriente $i$ del inductor de $\tfrac16$ H, que baja del nodo 1 a la referencia.
Cada ecuación de estado expresa la tensión del inductor, $\tfrac16\,\dot{\imath}$, o la corriente del capacitor, $\tfrac13\,\dot v$, en función de $v$, $i$, $v_s$ y $v_i$.
Las leyes de Kirchhoff introducen tres variables auxiliares que hay que eliminar: la corriente $i_1$ de la fuente $v_s$, y las dos salidas, $v_o$ e $i_o$.

*Ecuaciones.*
Cinco relaciones describen el circuito:

$$
\begin{aligned}
\text{lazo de } v_s \text{ y el inductor:} \quad & v_s = i_1 + \tfrac16\,\dot{\imath} \\
\text{lazo de } v_s \text{ y el capacitor:} \quad & v_s = i_1 + v_o + v \\
\text{nodo 1:} \quad & i_1 = i + \tfrac12\,v_o \\
\text{nodo 2:} \quad & \tfrac12\,v_o = \tfrac13\,\dot v + i_o \\
\text{rama de } v_i\text{:} \quad & i_o = \tfrac13\,(v - v_i)
\end{aligned}
$$

*Solución.*
La ecuación del nodo 1 da $v_o = 2(i_1 - i)$; llevada al lazo del capacitor, $v_s = 3i_1 - 2i + v$, de donde

$$
i_1 = \frac{2i - v + v_s}{3},
\qquad
v_o = 2\,(i_1 - i) = -\frac23\,(v + i - v_s)
$$

Con $i_1$ en el lazo del inductor, y con $v_o$ e $i_o$ en el nodo 2, quedan las dos ecuaciones de estado:

$$
\dot{\imath} = 6v_s - 6i_1 = 2v - 4i + 4v_s,
\qquad
\dot v = \tfrac32\,v_o - 3i_o = -2v - i + v_s + v_i
$$

Ordenadas con $\mathbf{x} = [v,\ i]^T$, $\mathbf{z} = [v_s,\ v_i]^T$ e $\mathbf{y} = [v_o,\ i_o]^T$:

$$
\mathbf{A} = \begin{bmatrix}-2 & -1 \\ 2 & -4\end{bmatrix},
\qquad
\mathbf{B} = \begin{bmatrix}1 & 1 \\ 4 & 0\end{bmatrix},
\qquad
\mathbf{C} = \begin{bmatrix}-2/3 & -2/3 \\ 1/3 & 0\end{bmatrix},
\qquad
\mathbf{D} = \begin{bmatrix}2/3 & 0 \\ 0 & -1/3\end{bmatrix}
$$

Las salidas dependen también de las entradas, así que $\mathbf{D} \ne \mathbf{0}$: $v_o$ contiene $\tfrac23\,v_s$ e $i_o$ contiene $-\tfrac13\,v_i$.
Para la matriz de transferencia, $\det(s\mathbf{I} - \mathbf{A}) = (s + 2)(s + 4) + 2 = s^2 + 6s + 10$, y

$$
(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B}
= \frac{1}{s^2 + 6s + 10}\begin{bmatrix}s + 4 & -1 \\ 2 & s + 2\end{bmatrix}\begin{bmatrix}1 & 1 \\ 4 & 0\end{bmatrix}
= \frac{1}{s^2 + 6s + 10}\begin{bmatrix}s & s + 4 \\ 4s + 10 & 2\end{bmatrix}
$$

$$
\mathbf{H}(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}
= \frac{1}{s^2 + 6s + 10}
\begin{bmatrix}
\tfrac23\,s\,(s + 1) & -\tfrac23\,(s + 6) \\
\tfrac13\,s & -\tfrac13\,(s + 2)(s + 3)
\end{bmatrix}
$$

Los autovalores, $-3 \pm j1$, son el denominador común $s^2 + 6s + 10$ de las cuatro funciones de transferencia.
Las dos de la diagonal tienen numerador de segundo grado, el del denominador: son las que reciben el aporte de $\mathbf{D}$.

*Verificación.*

- En cd el inductor es un cortocircuito y deja el nodo 1 en la referencia: $v_s$ sólo hace circular $i_1$ y no llega a ninguna salida, de acuerdo con el factor $s$ de la primera columna.
  Para $v_i$, el divisor entre 3 Ω y 2 Ω da $v = 0.4\,v_i$, $v_o = -0.4\,v_i$ e $i_o = (0.4 - 1)\,v_i/3 = -0.2\,v_i$, los valores de la segunda columna en $s = 0$: $-\tfrac23 \cdot 6/10$ y $-\tfrac13 \cdot 6/10$.
- Para $s \to \infty$ el inductor es un circuito abierto y el capacitor un cortocircuito: $v_o = \tfrac23\,v_s$, el divisor entre 1 Ω y 2 Ω, e $i_o = -\tfrac13\,v_i$.
  Es la matriz $\mathbf{D}$, a la que tiende $\mathbf{H}(s)$.
- Un análisis nodal del circuito en $s$, evaluado en $s = 1.3$, da $V_o = 0.10227$ e $I_o = 0.02223$ con $V_s = 1$, y $V_o = -0.24970$ e $I_o = -0.24269$ con $V_i = 1$: los mismos valores que $\mathbf{H}(1.3)$.

??? example "Código del ejemplo 16.11"

    === "Python"

        ```python title="ejemplo_16_11.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_11.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_11.m"
        ```

Problema de práctica 16.11: en un circuito alimentado por dos fuentes de corriente, la LCK en el nodo del capacitor y la LTK en el inductor dan $\mathbf{A} = \begin{bmatrix}-2 & -2 \\ 4 & -8\end{bmatrix}$, con $i_o = i + i_2$ como salida que depende directamente de una entrada.

### Ejemplo 16.12 del libro: de una ecuación diferencial al modelo de estado

Un sistema con entrada $z(t)$ y salida $y(t)$ obedece la ecuación $\ddot y + 3\dot y + 2y = 5z$.
Se piden el modelo de estado y la función de transferencia (p. 736); no hay circuito.

*Planteo.*
La ecuación es de segundo orden, así que hacen falta dos variables de estado.
Se eligen la salida y su derivada, $x_1 = y$ y $x_2 = \dot y$, de modo que cada ecuación de estado tenga una sola derivada primera.

*Ecuaciones.*
La primera ecuación de estado es la definición de $x_2$; la segunda es la ecuación diferencial despejada para su derivada más alta, $\ddot y = \dot x_2$:

$$
\dot x_1 = x_2,
\qquad
\dot x_2 = -2x_1 - 3x_2 + 5z
$$

*Solución.*

$$
\begin{bmatrix}\dot x_1 \\ \dot x_2\end{bmatrix}
=
\begin{bmatrix}0 & 1 \\ -2 & -3\end{bmatrix}
\begin{bmatrix}x_1 \\ x_2\end{bmatrix}
+
\begin{bmatrix}0 \\ 5\end{bmatrix} z,
\qquad
y = \begin{bmatrix}1 & 0\end{bmatrix}\begin{bmatrix}x_1 \\ x_2\end{bmatrix}
$$

La última fila de $\mathbf{A}$ son los coeficientes de la ecuación con el signo cambiado.
Para la función de transferencia, $\det(s\mathbf{I} - \mathbf{A}) = s(s + 3) + 2 = (s + 1)(s + 2)$:

$$
s\mathbf{I} - \mathbf{A} = \begin{bmatrix}s & -1 \\ 2 & s + 3\end{bmatrix},
\qquad
(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B}
= \frac{1}{(s + 1)(s + 2)}\begin{bmatrix}s + 3 & 1 \\ -2 & s\end{bmatrix}\begin{bmatrix}0 \\ 5\end{bmatrix}
= \frac{1}{(s + 1)(s + 2)}\begin{bmatrix}5 \\ 5s\end{bmatrix}
$$

$$
H(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} = \frac{5}{(s + 1)(s + 2)}
$$

*Verificación.*

- Transformando la ecuación directamente con condiciones nulas, $(s^2 + 3s + 2)\,Y = 5Z$: la misma función.
- Los autovalores de $\mathbf{A}$ son $-1$ y $-2$, las raíces del denominador.
- El segundo elemento de $(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B}$ es $s$ veces el primero: $X_2 = sX_1$, la transformada de $x_2 = \dot x_1$.
- Ante un escalón unitario, $Y = 5/[s(s + 1)(s + 2)]$ tiene residuos 2.5, $-5$ y 2.5, y $y(t) = 2.5 - 5e^{-t} + 2.5e^{-2t}$.
  El valor final, $H(0) = 2.5$, es el que deja la ecuación con las derivadas anuladas, $2y = 5$, y los valores iniciales $y(0) = 0$ e $\dot y(0) = 5 - 5 = 0$ son los del sistema en reposo.
  La integración numérica del modelo de estado (`solve_ivp`, DOP853, tolerancia relativa $10^{-12}$) coincide con esa fórmula a menos de $10^{-11}$ entre 0 y 8 s.

El procedimiento vale para cualquier orden: con $x_1 = y$, $x_2 = \dot y$, …, $x_n = y^{(n-1)}$, las primeras $n - 1$ filas de $\mathbf{A}$ tienen un 1 a la derecha de la diagonal y la última lleva los coeficientes de la ecuación con el signo cambiado.

??? example "Código del ejemplo 16.12"

    === "Python"

        ```python title="ejemplo_16_12.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_12.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_12.m"
        ```

Problema de práctica 16.12: la ecuación de tercer orden con coeficientes 6, 11 y 6 da la misma estructura con tres estados, y los autovalores $-1$, $-2$ y $-3$.

### Ejemplo: modelo de estado de un tramo de alimentador

Ejemplo original, con datos supuestos: el tramo es de 8 km de un alimentador aéreo de 13.2 kV, 50 Hz, con los parámetros por kilómetro del [capítulo 12](cap12-circuitos-trifasicos.md), $0.30 + j0.38\,\Omega/\text{km}$ por fase; al final hay un banco de capacitores de 1.2 Mvar y una carga de 3 MW que se representa como un resistor.
Por fase: $R = 2.4\,\Omega$, $L = 3.04/\omega = 9.677\,\text{mH}$, $C = 1.2 \times 10^6/(\omega \cdot 13\,200^2) = 21.92\,\mu\text{F}$ y $R_c = 13\,200^2/(3 \times 10^6) = 58.08\,\Omega$.
El circuito es el de la figura 16.22 con un resistor $R$ en serie con el inductor.
Tiene dos entradas: la tensión $v_s$ de la barra de la subestación y una corriente $i_d$ que se toma del final del tramo, que representa una perturbación (por ejemplo, el arranque de un motor de 150 A de pico, atrasado 60°, a partir de $t = 40$ ms; también datos supuestos).

![Esquema propio del tramo de alimentador, por fase: a la izquierda, la fuente senoidal vs de la subestación, con el + arriba; arriba, la corriente i hacia la derecha, el resistor R de 2.4 Ω y el inductor L de 9.677 mH, el tramo de 8 km, hasta el final del tramo; de ahí bajan tres ramas en paralelo: el capacitor C del banco, de 21.92 µF, con la tensión v, positiva arriba; el resistor Rc de la carga, de 58.08 Ω; y la fuente de corriente id de la perturbación, con la flecha hacia abajo, que saca corriente del final del tramo. Datos supuestos.](img/cap16/esquema-alimentador-estado.png)

- a) Escribir el modelo de estado con $\mathbf{x} = [v,\ i]^T$, $\mathbf{z} = [v_s,\ i_d]^T$ y las dos variables de estado como salidas.
- b) Calcular los autovalores de $\mathbf{A}$ y explicar qué los determina.
- c) Obtener la matriz de transferencia e interpretar cada elemento.
- d) Simular con `scipy.signal.lsim` la energización del tramo en un pico de tensión seguida de la perturbación, y verificar con ngspice.

*a) Ecuaciones de estado.*
La LTK a lo largo del tramo y la LCK al final dan

$$
L\,\frac{di}{dt} = v_s - R\,i - v,
\qquad
C\,\frac{dv}{dt} = i - \frac{v}{R_c} - i_d
$$

$$
\mathbf{A} =
\begin{bmatrix}-\dfrac{1}{R_cC} & \dfrac{1}{C} \\ -\dfrac{1}{L} & -\dfrac{R}{L}\end{bmatrix}
=
\begin{bmatrix}-785.40 & 45\,616 \\ -103.34 & -248.02\end{bmatrix},
\qquad
\mathbf{B} =
\begin{bmatrix}0 & -\dfrac{1}{C} \\ \dfrac{1}{L} & 0\end{bmatrix}
=
\begin{bmatrix}0 & -45\,616 \\ 103.34 & 0\end{bmatrix}
$$

con $\mathbf{C} = \mathbf{I}$ y $\mathbf{D} = \mathbf{0}$.

*b) Autovalores.*

$$
\det(s\mathbf{I} - \mathbf{A}) = s^2 + \left(\frac{R}{L} + \frac{1}{R_cC}\right)s + \frac{1 + R/R_c}{LC}
= s^2 + 1033.42\,s + 4.9088 \times 10^6
$$

Los autovalores son $-516.71 \pm j2154.49$: un modo que oscila a 342.9 Hz, con $\zeta = 0.233$, y se apaga con una constante de tiempo de $1/516.71 = 1.94$ ms.
El amortiguamiento tiene dos fuentes, la resistencia del tramo ($R/L = 248.0\,\text{s}^{-1}$) y la carga ($1/(R_cC) = 785.4\,\text{s}^{-1}$), y la contribución de la carga es tres veces mayor: sin carga, la parte real sería $-R/(2L) = -124.0\,\text{s}^{-1}$, cuatro veces menor, y el mismo tramo oscilaría mucho más tiempo en una madrugada con poco consumo.

*c) La matriz de transferencia.*
Con $D(s) = s^2 + 1033.42\,s + 4.9088 \times 10^6$:

$$
\mathbf{H}(s) =
\frac{1}{D(s)}
\begin{bmatrix}
\dfrac{1}{LC} & -\dfrac{1}{C}\left(s + \dfrac{R}{L}\right) \\
\dfrac{1}{L}\left(s + \dfrac{1}{R_cC}\right) & \dfrac{1}{LC}
\end{bmatrix}
$$

- $H_{11} = V/V_s$: cuánto de la tensión de la barra llega al final; en cd vale $R_c/(R + R_c) = 0.960$.
- $H_{21} = I/V_s$: la admitancia de entrada del tramo.
- $H_{12} = V/I_d$: menos la impedancia que ve la carga mirando hacia la red, con la barra en cortocircuito; en cd, $-R\,\|\,R_c = -2.305\,\Omega$.
  Es la sensibilidad de la tensión a un cambio de carga, la que usan los estudios de calidad de tensión.
- $H_{22} = I/I_d$: qué parte de la corriente extra viene por el tramo y qué parte aportan el banco y la carga.

Las cuatro comparten el denominador $D(s)$: los modos son del tramo, no de la entrada que se considere.

*d) Simulación.*
La entrada es una matriz con dos columnas, $v_s(t) = V_m\cos\omega t$ e $i_d(t) = 150\cos(\omega t - 60^\circ)$ A desde los 40 ms, y `lsim` integra el modelo con paso de 2 µs.

![Gráfica de la simulación del tramo de alimentador durante 100 ms. Arriba, la tensión al final del tramo: sube a 14.72 kV a los 1.41 ms, oscila amortiguada unos milisegundos y se asienta en una senoide de 10.54 kV de pico; en t = 40 ms, marcado con una línea de trazos y el rótulo carga extra, aparece un pequeño transitorio y la amplitud baja a unos 9.98 kV. Abajo, la corriente del tramo: un pico de 499 A a los 0.77 ms, oscilaciones que se apagan, unos 195 A de pico en régimen y unos 260 A después de los 40 ms.](img/cap16/grafica-alimentador-estado.png)

| Magnitud | Valor |
|:--|:--|
| Pico de $v$ en la energización | 14.72 kV $= 1.366\,V_m$, a los 1.41 ms |
| Pico de $i$ en la energización | 499.0 A, a los 0.77 ms |
| Régimen antes de la perturbación | $v$: 10.54 kV de pico $= 0.978\,V_m$; $i$: 195.4 A |
| Régimen después de la perturbación | $v$: 9.98 kV de pico (562 V menos) |

El régimen antes de la perturbación es la caída de tensión del capítulo 11: 2.2 %, menos que el 4 % de la ganancia de cd, porque el banco compensa parte de la caída en la reactancia.

*Verificación.*
Antes de los 40 ms la simulación de `lsim`, con su paso de 2 µs, coincide con la forma cerrada $\mathcal{L}^{-1}[H_{11}(s)\,V_ms/(s^2 + \omega^2)]$, obtenida por residuos, a menos de 1 mV (la mayor diferencia es 0.48 mV).
Un análisis `.tran` en ngspice del mismo circuito ($L = 9.67662$ mH, $C = 21.92217\,\mu$F), con la perturbación como fuente de corriente controlada por el tiempo y paso de 2 µs, da 14.720 kV a los 1.413 ms, 499.05 A a los 0.771 ms, y 686.66 V y 9959.2 V a los 45 y 60 ms, contra 686.68 V y 9959.2 V de `lsim`.
La integración con `solve_ivp` (DOP853, tolerancia relativa $10^{-12}$) da 686.65 V a los 45 ms: las centésimas que separan a los dos simuladores vienen del escalón de la perturbación, que cada uno distribuye de manera distinta dentro de un paso.

*Interpretación.*
Los modelos dinámicos de una red son modelos de estado como éste, con muchos más estados: cada generador, regulador, convertidor y carga dinámica agrega los suyos, y las líneas y transformadores los acoplan.
El cálculo de los autovalores de la matriz $\mathbf{A}$ de toda la red (el análisis de pequeña señal) indica qué modos tiene, a qué frecuencia oscilan y cuánto se amortiguan.
Como la matriz depende de qué está conectado, cada cambio de topología la cambia, y un problema de optimización de topología puede tener que verificar que ningún autovalor quede mal amortiguado en la configuración que elige.

*Libro: sección 16.5, ecuaciones (16.20)–(16.25), figuras 16.21–16.25, ejemplos 16.10–16.12, pp. 730–737.*

## 16.6 Aplicaciones

El libro marca esta sección como opcional (†).
Hasta aquí la transformada se usó para analizar circuitos, obtener funciones de transferencia y resolver ecuaciones integrodiferenciales; la sección agrega dos aplicaciones en las que $H(s)$ se examina sin invertirla: la **estabilidad de redes** y la **síntesis de redes**.

### 16.6.1 Estabilidad de una red

#### Definición y criterio

Para el libro, la estabilidad se juzga por la respuesta al impulso: la red es estable cuando $h(t)$ queda acotada y se asienta en un valor finito para $t \to \infty$ (16.26), e inestable cuando crece sin límite.
Como $h(t)$ es la inversa de $H(s) = N(s)/D(s)$ (16.27), la condición se traduce en dos requisitos sobre $H(s)$:

- **$H(s)$ estrictamente propia** (grado de $N$ menor que el de $D$).
  Si no lo es, la división (16.29) deja un polinomio en $s$, que en el tiempo son impulsos y derivadas de impulsos en $h(t)$; una red así amplifica sin límite las componentes de alta frecuencia.
- **Todos los polos en el semiplano izquierdo.**
  Con polos simples $-p_1, \ldots, -p_n$, la expansión en fracciones parciales da $h(t) = \left(k_1e^{-p_1t} + \cdots + k_ne^{-p_nt}\right)u(t)$ (16.30), y cada término decae sólo si la parte real de su polo es negativa.

El criterio, en palabras del libro:

> «Un circuito es estable cuando todos los polos de su función de transferencia $H(s)$ están en la mitad izquierda del plano $s$.» (p. 738)

| Ubicación de los polos | $h(t)$ | Clasificación |
|:--|:--|:--|
| Todos con parte real negativa | suma de exponenciales que se apagan | estable |
| Alguno simple sobre el eje $j\omega$, el resto a la izquierda | una constante o una senoide que no se apaga | en el límite (marginalmente estable) |
| Alguno con parte real positiva, o repetido sobre el eje | crece sin límite | inestable |

!!! note "El caso del eje $j\omega$"
    El libro trata como inestable el circuito *LC* sin resistencia, cuyos polos están sobre el eje, y llama oscilador a un circuito diseñado para tener allí sus polos (16.33).
    Las dos lecturas son coherentes: la respuesta al impulso de un *LC* es una senoide acotada, pero no se asienta, y si se lo excita con una senoide de su propia frecuencia la respuesta crece como $t\,\text{sen}\,\omega_0t$ (un polo doble sobre el eje).
    En la práctica, un sistema con polos sobre el eje está en el límite de estabilidad, y cualquier perturbación de los parámetros lo desplaza hacia un lado o hacia el otro.

#### Las redes pasivas no pueden ser inestables

Un circuito formado sólo por resistores, inductores y capacitores (más fuentes independientes) no puede tener una respuesta que crezca sin límite con las fuentes apagadas: no hay un elemento que aporte la energía.
El libro lo muestra con el *RLC* serie, cuya función de transferencia hacia el capacitor es

$$
H(s) = \frac{1/(LC)}{s^2 + (R/L)\,s + 1/(LC)}
\tag{16.31}
$$

con polos $p_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$, $\alpha = R/(2L)$, $\omega_0 = 1/\sqrt{LC}$ (16.32): con $R$, $L$ y $C$ positivos, los dos tienen parte real negativa.

La función se obtiene del divisor de tensión $(1/sC)/(R + sL + 1/sC)$, multiplicando el numerador y el denominador por $sC$ y dividiendo por $LC$.
Que los polos queden a la izquierda se comprueba en los tres casos del capítulo 8.
Si $\alpha > \omega_0$, la raíz es real y menor que $\alpha$, y los dos polos son reales y negativos.
Si $\alpha = \omega_0$, hay un polo doble en $-\alpha$.
Si $\alpha < \omega_0$, la raíz es imaginaria y los polos son $-\alpha \pm j\omega_d$, con parte real $-\alpha$.
En los tres, la suma de los polos es $-R/L$ y su producto, $1/(LC)$.
Sólo con $R = 0$ se anula $\alpha$ y los polos quedan en $\pm j\omega_0$, sobre el eje: es el circuito *LC* ideal de la nota anterior, que un circuito real no alcanza porque siempre tiene alguna resistencia.

!!! warning "Errata del libro"
    Ecuación (16.31), p. 738, dice $1/L$ en el numerador; debe decir $1/(LC)$, porque se obtiene al multiplicar por $sC$ el numerador y el denominador de $(1/sC)/(R + sL + 1/sC)$ y dividir por $LC$; con $1/L$ la ganancia de cd, $H(0)$, valdría $C$ en lugar de 1, y con el capacitor abierto en cd la salida tiene que ser igual a la entrada.

!!! warning "Errata del libro"
    Definición que sigue a (16.32), p. 738, dice $\omega_0 = 1/LC$; debe decir $\omega_0 = 1/\sqrt{LC}$, porque el término independiente del denominador de (16.31) es $\omega_0^2 = 1/(LC)$, como en el capítulo 8, y $1/(LC)$ se mide en $1/\text{s}^2$, no en rad/s.

Un circuito con **fuentes dependientes** o **amplificadores operacionales**, en cambio, puede entregar energía y ser inestable: la fuente controlada puede comportarse como una resistencia negativa.
Esa es la idea que reaparece en el ejemplo de la línea compensada, al final de la sección.

### Ejemplo 16.13 del libro: una fuente controlada que desestabiliza

El circuito de la figura 16.28, ya en $s$, tiene dos lazos: la fuente $V_i$ y un resistor $R$ en el primero, un capacitor de impedancia $1/(sC)$ en la rama común, y en el segundo otro resistor $R$ y una fuente de tensión controlada por la corriente del primero, $kI_1$.
Se pide para qué valores de $k$ es estable (p. 739).

![Figura 16.28, el circuito del ejemplo 16.13, en s: a la izquierda, la fuente Vi, con el + arriba; arriba, dos resistores R; en la rama central, un capacitor de impedancia 1/sC; a la derecha, la fuente de tensión controlada kI1, en rombo, con el + abajo; las corrientes de lazo I1 e I2 circulan en sentido horario.](img/cap16/fig-16-28.png)

*Planteo.*
La estabilidad depende sólo de los polos, y no hace falta elegir una salida: al resolver las ecuaciones de lazo por determinantes, cualquier corriente es un cofactor dividido por el determinante $\Delta$ del sistema, de modo que los polos de todas las funciones de transferencia son los ceros de $\Delta$.
Se toman las corrientes de lazo $I_1$ e $I_2$ en sentido horario.
El circuito tiene un solo elemento almacenador, así que es de primer orden y se espera un solo polo.

*Ecuaciones.*
La LTK en cada lazo; en el segundo, la fuente controlada, con el borne $+$ abajo, aporta $-kI_1$ al recorrerla en sentido horario:

$$
V_i = \left(R + \frac{1}{sC}\right)I_1 - \frac{1}{sC}\,I_2,
\qquad
0 = -\left(k + \frac{1}{sC}\right)I_1 + \left(R + \frac{1}{sC}\right)I_2
$$

La matriz de coeficientes no es simétrica, como lo sería en un circuito sin fuentes dependientes: la diferencia entre sus dos elementos fuera de la diagonal es $k$.

*Solución.*
Al desarrollar el determinante, los términos en $1/(sC)^2$ se cancelan:

$$
\Delta = \left(R + \frac{1}{sC}\right)^2 - \frac{1}{sC}\left(k + \frac{1}{sC}\right)
= R^2 + \frac{2R - k}{sC}
= \frac{sR^2C + 2R - k}{sC}
$$

El numerador es de primer grado, y su raíz es el único polo:

$$
p = \frac{k - 2R}{R^2C}
$$

El polo es negativo, y el circuito estable, si $k < 2R$.
Con $k = 2R$ el polo está en el origen, en el límite; con $k > 2R$ es positivo y la respuesta crece como $e^{pt}$: la fuente controlada entrega más energía de la que disipan los dos resistores.

*Verificación.*

- Con $k = 0$ la fuente controlada es un cortocircuito y el circuito es pasivo: el capacitor ve los dos resistores en paralelo, $R/2$, la constante de tiempo es $RC/2$ y el polo, $-2/(RC)$, como da la fórmula.
- Por análisis nodal, con $V_a$ la tensión del capacitor: $I_1 = (V_i - V_a)/R$, el borne superior de la fuente controlada está a $-kI_1$, y la LCK $I_1 = sC\,V_a + (V_a + kI_1)/R$ da $V_a/V_i = (R - k)/(sR^2C + 2R - k)$, con el mismo denominador.
- Con los datos supuestos de la caja de código, $R = 1\,\Omega$ y $C = 1$ F: el polo está en $-1\,\text{s}^{-1}$ con $k = 1\,\Omega$ y en $+1\,\text{s}^{-1}$ con $k = 3\,\Omega$; el límite es $k = 2\,\Omega$.

??? example "Código del ejemplo 16.13"

    === "Python"

        ```python title="ejemplo_16_13.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_13.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_13.m"
        ```

Problema de práctica 16.13: con una fuente de corriente controlada $\beta V_o$ entre dos celdas *RC*, el polo es $-(1/R + \beta)/C$, y el circuito es estable si $\beta > -1/R$.

### Ejemplo 16.14 del libro: el borde de estabilidad de un filtro activo

Un filtro activo tiene la función de transferencia $H(s) = k/[s^2 + (4 - k)\,s + 1]$, y se pide para qué valores de $k$ es estable (pp. 739–740).
El libro no da el circuito.

*Planteo.*
El denominador es de segundo grado, $s^2 + bs + c$, con $b = 4 - k$ y $c = 1$.
El parámetro $k$ aparece también en el numerador, pero ahí sólo cambia la ganancia: los polos son las raíces del denominador.

*Ecuaciones.*

$$
p_{1,2} = \frac{-b \pm \sqrt{b^2 - 4c}}{2},
\qquad
p_1 + p_2 = -b,
\qquad
p_1\,p_2 = c
$$

*Solución.*
Como el producto de los polos es $c = 1 > 0$, los dos tienen el mismo signo si son reales, y la misma parte real, $-b/2$, si son complejos.
En los dos casos están a la izquierda si y sólo si $b > 0$:

$$
4 - k > 0 \quad\Longrightarrow\quad k < 4
$$

| $k$ | $b = 4 - k$ | Polos | Respuesta al impulso |
|:--|:--|:--|:--|
| 1 | 3 | $-2.618$ y $-0.382$ | dos exponenciales que se apagan |
| 2 | 2 | $-1$, doble | $t\,e^{-t}$, críticamente amortiguada |
| 3 | 1 | $-0.5 \pm j0.866$ | senoide amortiguada |
| 4 | 0 | $\pm j1$ | $4\,\text{sen}\,t$: oscila a 1 rad/s sin apagarse |
| 5 | $-1$ | $+0.5 \pm j0.866$ | $5.774\,e^{0.5t}\,\text{sen}\,0.866t$: crece |
| 6 | $-2$ | $+1$, doble | $6t\,e^{t}$: crece sin oscilar |

Con $k = 5$ la amplitud de la oscilación se duplica cada $\ln 2/0.5 = 1.386$ s.

*Verificación.*
En cada fila la suma de los polos es $k - 4$ y su producto es 1; las raíces se calcularon con `numpy.roots`.
En $k = 4$ el denominador es $s^2 + 1$, la forma (16.33) de un oscilador con $\omega_0 = 1$ rad/s.

??? example "Código del ejemplo 16.14"

    === "Python"

        ```python title="ejemplo_16_14.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_14.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_14.m"
        ```

Problema de práctica 16.14: con $H = 1/[s^2 + (10 + \alpha)s + 25]$, estable si $\alpha > -10$; con $\alpha = -10$ oscila a 5 rad/s.

!!! tip "Segundo orden: basta con examinar los signos"
    Un polinomio $s^2 + bs + c$ tiene sus dos raíces a la izquierda si y sólo si $b > 0$ y $c > 0$ (la suma de las raíces es $-b$ y el producto es $c$).
    En el ejemplo 16.14 sólo hay que examinar $b$ porque $c = 1$.
    Desde el tercer orden, que todos los coeficientes sean positivos es necesario pero **no** suficiente, como muestra el ejemplo siguiente; el criterio general (Routh–Hurwitz) no está en el libro, pero el borde siempre se puede encontrar reemplazando $s = j\omega$ en el denominador.

### Ejemplo: estabilidad de un lazo de regulación de tensión

Ejemplo original, con datos supuestos: es un modelo muy simplificado del regulador de tensión de un generador, con constantes de tiempo elegidas para el ejemplo.
El regulador compara la tensión del generador $v_G$ con una referencia $v_{\text{ref}}$ y amplifica la diferencia con una ganancia $K$.
Cada etapa se representa como un retardo de primer orden, $1/(1 + \tau s)$, la función de transferencia de un circuito *RC* del capítulo 7: el amplificador con $\tau_A = 0.1$ s, la excitatriz con $\tau_E = 0.4$ s y el campo del generador con $\tau_G = 1$ s; la medición es ideal.

- a) Escribir el modelo de estado del lazo y su polinomio característico.
- b) Encontrar la ganancia con la que los polos llegan al eje $j\omega$, y la frecuencia de la oscilación.
- c) Con $K = 10$ y con $K = 5$, dar los polos, el error de régimen y el sobrepico ante un escalón de la referencia.
- d) Interpretar el conflicto entre precisión y estabilidad.

![Diagrama de bloques propio del lazo de regulación de tensión, en s: la referencia Vref(s) entra por el + de un sumador; su salida, el error E(s) = Vref(s) − VG(s), pasa por el controlador K y el amplificador 1/(1 + 0.1s), agrupados como regulador, que dan VA(s); luego por la excitatriz 1/(1 + 0.4s), que da VE(s), y por el campo del generador 1/(1 + s), agrupados como planta, que dan la salida VG(s). Desde la salida, la realimentación, una medición ideal de ganancia 1, vuelve al − del sumador. Datos supuestos: tau A = 0.1 s, tau E = 0.4 s, tau G = 1 s.](img/cap16/esquema-lazo-regulacion.png)

El diagrama de bloques muestra el lazo en $s$: el sumador forma el error $E(s) = V_{\text{ref}}(s) - V_G(s)$, y cada bloque multiplica su entrada por su función de transferencia.

*a) Modelo de estado.*
Con las salidas de las tres etapas como estado, $\mathbf{x} = [v_A,\ v_E,\ v_G]^T$:

$$
\tau_A\dot v_A = K(v_{\text{ref}} - v_G) - v_A,
\qquad
\tau_E\dot v_E = v_A - v_E,
\qquad
\tau_G\dot v_G = v_E - v_G
$$

$$
\mathbf{A} = \begin{bmatrix}-10 & 0 & -10K \\ 2.5 & -2.5 & 0 \\ 0 & 1 & -1\end{bmatrix},
\qquad
\mathbf{B} = \begin{bmatrix}10K \\ 0 \\ 0\end{bmatrix},
\qquad
\mathbf{C} = \begin{bmatrix}0 & 0 & 1\end{bmatrix}
$$

Los ceros de $\mathbf{A}$ indican que cada etapa sólo depende de la anterior; el $-10K$ de la esquina es la retroalimentación (también llamada realimentación), que cierra el lazo.
El polinomio característico es

$$
\det(s\mathbf{I} - \mathbf{A}) = (s + 10)(s + 2.5)(s + 1) + 25K = s^3 + 13.5s^2 + 37.5s + 25(1 + K)
$$

y la función de transferencia de la referencia a la tensión es $T(s) = 25K/\det(s\mathbf{I} - \mathbf{A})$.
Con $K = 0$ los polos son los del lazo abierto, $-10$, $-2.5$ y $-1$.

*b) El borde de la estabilidad.*
Un polo sobre el eje, $s = j\omega$, anula la parte real y la imaginaria del polinomio:

$$
\text{imaginaria: } -\omega^3 + 37.5\,\omega = 0 \;\Rightarrow\; \omega = \sqrt{37.5} = 6.124\,\text{rad/s},
\qquad
\text{real: } -13.5\,\omega^2 + 25(1 + K) = 0 \;\Rightarrow\; K = 19.25
$$

El arreglo de Routh–Hurwitz, que no está en el libro, llega al mismo valor: su fila de $s^1$ vale $[13.5 \cdot 37.5 - 25(1 + K)]/13.5$, que cambia de signo en $K = 19.25$.
Con $K = 19.25$ el lazo oscila a 0.975 Hz; el tercer polo queda en $-13.5$ (la suma de los tres es siempre $-13.5$, la traza de $\mathbf{A}$).
Para $K < 19.25$ los tres polos están a la izquierda; para $K > 19.25$ el par complejo pasa a la derecha.
Con $K = 25$, por ejemplo, los polos son $-14.11$ y $+0.304 \pm j6.781$, y la oscilación duplica su amplitud cada 2.3 s, aunque todos los coeficientes del polinomio sigan siendo positivos.

*c) Dos ganancias estables.*
Ante un escalón unitario de la referencia, el valor final es $T(0) = K/(1 + K)$, y el error de régimen, $1/(1 + K)$:

| $K$ | Polos | Valor final | Error | Pico de $v_G$ | Sobrepico |
|:--|:--|:--|:--|:--|:--|
| 5 | $-11.36$, $-1.069 \pm j3.473$ | 0.833 | 16.7 % | 1.133 a 1.00 s | 36 % |
| 10 | $-12.27$, $-0.615 \pm j4.694$ | 0.909 | 9.1 % | 1.469 a 0.75 s | 61.5 % |
| 19.25 | $-13.5$, $\pm j6.124$ | (no se asienta) | — | — | — |

![Gráfica en dos paneles. A la izquierda, el plano s con el lugar de los polos del lazo cuando K va de 0 a 30: desde los polos de lazo abierto en −1, −2.5 y −10, uno se va hacia la izquierda sobre el eje real y los otros dos se juntan cerca de −1.7 y suben en un par complejo que cruza el eje jω en ±j6.12 con K = 19.25; se marcan los polos para K = 5, 10, 19.25 y 25. A la derecha, la respuesta al escalón de la tensión del generador durante 6 s: con K = 5 llega a 1.133 y se asienta en 0.833; con K = 10 llega a 1.469 y oscila varias veces alrededor de 0.909.](img/cap16/grafica-polos-regulador.png)

*d) Precisión contra estabilidad.*
Para que la tensión siga a la referencia con poco error hace falta una ganancia grande, pero cada aumento de $K$ acerca el par dominante al eje: con $K = 10$, el amortiguamiento del par es apenas $\zeta = 0.615/4.734 = 0.13$.
El límite de estabilidad impone un error de régimen de al menos $1/20.25 = 4.9$ %.
Los reguladores reales resuelven el conflicto cambiando la estructura del lazo (con acción integral, o con una retroalimentación estabilizadora que agrega un cero), y eso es diseño de sistemas de control, fuera del libro.
Lo que este ejemplo muestra es el método: plantear el modelo de estado, calcular sus autovalores, y encontrar el parámetro con el que cruzan el eje.

*Verificación.*
Los autovalores de $\mathbf{A}$ calculados con `numpy.linalg.eigvals` coinciden con las raíces del polinomio para todos los $K$ de la tabla; con $K = 19$ la parte real del par es $-0.0143$ y con $K = 19.5$, $+0.0142$, así que el cruce está en 19.25.
La respuesta al escalón obtenida por residuos y la integración numérica de las tres ecuaciones de estado (`solve_ivp`, DOP853, tolerancia relativa $10^{-12}$) coinciden a menos de $10^{-11}$ (pico de 1.46859 a los 0.7509 s con $K = 10$).

*Interpretación.*
Cada lazo de control de una red (reguladores de tensión, de velocidad, controles de convertidores) agrega polos que la ganancia y la red mueven.
En un estudio real, el generador ve la red a través de su impedancia, que depende de la topología; una maniobra que debilita la red cambia los parámetros del lazo y puede llevar un par de polos bien amortiguado cerca del eje.

### Ejemplo: una línea con compensación serie (más allá del libro)

Ejemplo original, que extiende el capítulo con un fenómeno que el libro no trata, la **resonancia subsincrónica**.
Datos supuestos, del orden de los de una línea de transmisión larga: una línea de 500 kV, 50 Hz y 400 km, con $0.028 + j0.32\,\Omega/\text{km}$ por fase, sale de una central cuyo generador y transformador suman $0.5 + j80\,\Omega$ referidos a 500 kV.
Para aumentar la potencia transmisible, la línea tiene un **capacitor serie** que compensa el 50 % de su reactancia: $X_C = 64\,\Omega$.
Ocurre una falla trifásica franca en el extremo de la línea, en el cruce por cero de la tensión, con la corriente previa despreciable, como en el cortocircuito del capítulo 15.

![Esquema propio del lazo de falla, por fase y referido a 500 kV: a la izquierda, la fuente senoidal v = Vm sen ωt, con el + arriba y Vm = 408.248 kV; arriba, la corriente i hacia la derecha, el resistor R de 11.7 Ω y el inductor L de 0.662085 H, que reúnen generador, transformador y línea, y el capacitor serie C de 49.7359 µF, con la tensión vC, + a la izquierda; a la derecha, un interruptor que se cierra en t = 0 representa la falla en el extremo de la línea. Datos supuestos.](img/cap16/esquema-compensacion-serie.png)

- a) Obtener la admitancia $Y(s) = I(s)/V(s)$ del lazo de falla, con sus polos y ceros, y compararla con la de la línea sin compensar.
- b) Calcular la corriente de falla por fracciones parciales y compararla con la de la línea sin compensar.
- c) Determinar el efecto sobre los polos si el generador, a esa frecuencia, se comporta como una resistencia negativa.

*a) Polos y ceros.*
Por fase, $R = 11.2 + 0.5 = 11.7\,\Omega$, $X_L = 128 + 80 = 208\,\Omega$, $L = X_L/\omega = 0.662085$ H y $C = 1/(\omega X_C) = 49.7359\,\mu\text{F}$; $V_m = \sqrt2 \cdot 500/\sqrt3 = 408.248$ kV.
Se dan seis cifras porque los picos de la parte b) son sensibles a ellas: con $L = 0.6621$ H y $C = 49.74\,\mu$F, el máximo de la corriente baja a 5069.1 A y la tensión del capacitor, a $-430.00$ kV.

$$
Y(s) = \frac{1}{R + sL + \dfrac{1}{sC}} = \frac{s/L}{s^2 + (R/L)\,s + 1/(LC)}
$$

Hay un cero en el origen (el capacitor bloquea la cd) y dos polos en $-8.836 \pm j174.04$, es decir, un modo de 27.70 Hz con $\zeta = 0.051$.
La frecuencia natural es $\omega_0 = \omega\sqrt{X_C/X_L} = 174.26\,\text{rad/s}$, menor que la de la red porque $X_C < X_L$: es una frecuencia **subsincrónica**.
Sin el capacitor, $Y(s) = 1/(R + sL)$ tiene un único polo real en $-R/L = -17.67\,\text{s}^{-1}$, el de la componente de cd del capítulo 15.
La compensación transforma ese polo real en un par complejo muy cerca del eje, que se apaga con una constante de tiempo $2L/R = 113.2$ ms, el doble que la componente de cd ($L/R = 56.6$ ms).

*b) La corriente de falla.*
Con $V(s) = V_m\omega/(s^2 + \omega^2)$, $I(s) = V(s)\,Y(s)$ tiene dos pares de polos:

| Par de polos | Residuo $K$ (polo de arriba) | Término |
|:--|:--|:--|
| $\pm j314.16$ (la red) | $1412.87\angle{-175.36^\circ}$ A | $2825.7\cos(\omega t - 175.36^\circ)$ A |
| $-8.836 \pm j174.04$ (la línea compensada) | $1414.69\angle 5.48^\circ$ A | $2829.4\,e^{-8.836t}\cos(174.04t + 5.48^\circ)$ A |

El término de régimen es el fasor $V_m/(R + j(X_L - X_C)) = V_m/(11.7 + j144)$, de 2825.7 A de pico: la compensación baja la reactancia neta y aumenta la corriente de falla (sin capacitor serían 1959.6 A).
En $t = 0$ los dos términos valen $-2816.5$ A y $+2816.5$ A y se cancelan, para que la corriente parta de cero; el de la línea, en lugar de una componente de cd, es una oscilación de 27.7 Hz que tarda en apagarse: a los 100 ms todavía tiene 1169 A de amplitud, y a los 200 ms, 483 A.
El máximo de $|i|$ es 5069.4 A a los 19.23 ms; sin compensación, el pico es 3606.6 A a los 9.67 ms.
La tensión del capacitor serie llega a $-430.1$ kV a los 25.3 ms, 2.4 veces su valor de régimen ($2825.7 \cdot 64 = 180.8$ kV de pico), y por eso esos bancos llevan protecciones propias contra sobretensión.

![Gráfica en dos paneles. A la izquierda, el plano s: un cero en el origen, los polos de la fuente en ±j314 marcados con cuadrados, y los polos de la línea compensada en −8.8 ± j174 para Rn = 0, que se corren hacia la derecha a −5.1 para Rn = 5 Ω, a −1.3 para Rn = 10 Ω y a +2.5 para Rn = 15 Ω, ya en el semiplano derecho. A la derecha, la corriente de falla durante 300 ms: sin compensación, una senoide de unos 2 kA desplazada por una componente de cd que se apaga; con compensación del 50 %, una senoide mayor modulada por una oscilación de 27.7 Hz que tarda en apagarse, con un mínimo de −5.07 kA a los 19.2 ms.](img/cap16/grafica-compensacion-serie.png)

*c) El generador como resistencia negativa.*
Una corriente de 27.7 Hz en el estator de un generador que gira a 50 Hz produce un campo que gira más despacio que el rotor; para esa corriente, la máquina se asemeja a un generador de inducción con deslizamiento negativo, y presenta una **resistencia aparente negativa**.
Además, el rotor ve la diferencia, $50 - 27.7 = 22.3$ Hz, y si el eje de la turbina y el generador tiene un modo torsional mecánico cerca de esa frecuencia, las dos oscilaciones se refuerzan.
Un modelo muy simplificado de esos efectos (datos supuestos) es una resistencia $-R_n$ en serie con el lazo, que cambia la parte real de los polos a $-(R - R_n)/(2L)$:

| $R_n$ | Polos | Estado |
|:--|:--|:--|
| 0 | $-8.836 \pm j174.04$ | estable, poco amortiguado |
| 5 Ω | $-5.060 \pm j174.19$ | estable, menos amortiguado |
| 10 Ω | $-1.284 \pm j174.26$ | estable, cerca del borde |
| 12 Ω | $+0.227 \pm j174.26$ | inestable: la oscilación crece |
| 15 Ω | $+2.492 \pm j174.25$ | inestable, el caso que muestra la gráfica |

El umbral es $R_n = R = 11.7\,\Omega$.
Es la sección 16.6.1 aplicada a una red: mientras todo sea pasivo, los polos no pueden cruzar el eje; un elemento que entrega energía a la frecuencia del modo (aquí, la máquina) puede desplazarlos al semiplano derecho.

*Verificación.*
Los residuos de `scipy.signal.residue` reproducen la integración numérica de la ecuación del lazo (`solve_ivp`, DOP853, tolerancia relativa $10^{-12}$) a menos de $10^{-8}$ A en los 300 ms.
Un análisis `.tran` en ngspice del *RLC* serie con la fuente senoidal, con los valores de seis cifras y paso de 2 µs, da $-5069.4$ A a los 19.227 ms, $-4966.9$ A, $-2560.3$ A y $-3271.1$ A a los 20, 100 y 200 ms, y una tensión mínima del capacitor de $-430.07$ kV a los 25.29 ms, los mismos valores que la suma de residuos.

*Interpretación.*
La frecuencia del modo, $f\sqrt{X_C/X_L}$, depende de la reactancia total del lazo, es decir, de qué está conectado: sacar de servicio una línea paralela, cambiar el grado de compensación o conectar otro generador la mueve.
Por eso la resonancia subsincrónica es un problema de topología: una configuración que en régimen permanente es favorable (más potencia transmitida gracias al capacitor) puede dejar un modo electromecánico mal amortiguado, y la única manera de detectarlo es examinar los polos del sistema completo.
El estudio detallado (modelos de la máquina y del eje, filtros y controles de amortiguamiento) está fuera del alcance del libro y de estos apuntes.

### 16.6.2 Síntesis de red

#### El problema inverso

El análisis de redes parte de un circuito y obtiene su función de transferencia; la **síntesis de redes** recorre el camino inverso: dada una función de transferencia, busca un circuito que la realice.
El análisis tiene una sola respuesta; la síntesis puede tener muchas (muchos circuitos realizan la misma $H(s)$) o ninguna (no toda función racional se puede construir con ciertos elementos: una red pasiva no puede tener polos en el semiplano derecho).
Conviene hacerla en el dominio $s$, donde la comparación es entre coeficientes de polinomios.

El procedimiento de los ejemplos del libro tiene tres pasos: elegir una topología, calcular su función de transferencia en forma general, e igualar sus coeficientes con los de la función pedida.
Como suele haber más elementos que ecuaciones, algunos valores se eligen libremente (un resistor de 10 kΩ, por ejemplo) y los demás se despejan.

### Ejemplo 16.15 del libro: un circuito *RLC* para una función dada

Se pide realizar $H(s) = V_o/V_i = 10/(s^2 + 3s + 10)$ con el circuito de la figura 16.30a): un inductor $L$ en serie desde la fuente y, a la salida, un capacitor $C$ y un resistor $R$ en paralelo.
Primero con $R = 5\,\Omega$ y después con $R = 1\,\Omega$ (p. 741).

![Figura 16.30 del ejemplo 16.15. a) Una fuente vi(t), con el + arriba, alimenta a través de un inductor L un nodo del que bajan a tierra un capacitor C y un resistor R, sobre el que se mide vo(t), positiva arriba. b) El mismo circuito en s, con la impedancia sL, el capacitor 1/sC y el resistor R, y las corrientes de lazo i1 e i2 en sentido horario.](img/cap16/fig-16-30.png)

*Planteo.*
La topología está dada, así que quedan los otros dos pasos de la síntesis: obtener su función de transferencia con $R$, $L$ y $C$ como símbolos, e igualar coeficientes con la función pedida.
El circuito tiene un solo nodo con tensión desconocida, que además es la salida, y por eso el análisis nodal es el más breve.

*Ecuaciones.*
La LCK en el nodo de salida:

$$
\frac{V_o - V_i}{sL} + sC\,V_o + \frac{V_o}{R} = 0
$$

Multiplicando por $sLR$ y agrupando, $(s^2RLC + sL + R)\,V_o = R\,V_i$; dividiendo por $RLC$:

$$
\frac{V_o}{V_i} = \frac{1/(LC)}{s^2 + \dfrac{1}{RC}\,s + \dfrac{1}{LC}}
$$

Igualando con $10/(s^2 + 3s + 10)$ quedan dos ecuaciones para tres incógnitas:

$$
\frac{1}{LC} = 10,
\qquad
\frac{1}{RC} = 3
$$

*Solución.*
Fijado $R$, la segunda ecuación da $C = 1/(3R)$ y la primera, $L = 0.1/C = 0.3R$:

| $R$ | $C = 1/(3R)$ | $L = 0.1/C$ |
|:--|:--|:--|
| a) 5 Ω | $1/15$ F $= 66.67$ mF | 1.5 H |
| b) 1 Ω | $1/3$ F $= 333.3$ mF | 0.3 H |

*Verificación.*

- Con los valores sin redondear: a) $1/(1.5 \cdot \tfrac{1}{15}) = 10$ y $1/(5 \cdot \tfrac{1}{15}) = 3$; b) $1/(0.3 \cdot \tfrac13) = 10$ y $1/(1 \cdot \tfrac13) = 3$.
- Evaluando el divisor de tensión con los elementos, $H = Z_p/(sL + Z_p)$ con $Z_p = R/(1 + sRC)$, en $s = j2$: los dos diseños dan $0.8333 - j0.8333 = 1.1785\angle{-45^\circ}$, el valor de $10/(6 + j6)$.
- La función pedida tiene $H(0) = 1$, como el circuito en cd, con el inductor en cortocircuito y el capacitor abierto; sus polos están en $-1.5 \pm j2.784$, con $\omega_0 = \sqrt{10} = 3.162$ rad/s y $\zeta = 0.474$.
- El diseño a) es el b) con todas las impedancias multiplicadas por 5: $R$ y $L$ por 5, y $C$ dividido por 5.
  Es el escalamiento de magnitud de la sección 14.9, que no altera un cociente de tensiones; cada valor de $R$ da un circuito de la familia $L = 0.3R$, $C = 1/(3R)$, y eso es lo que significa que la síntesis tenga muchas soluciones.

El libro lo comprueba con un análisis de lazos para un escalón.

??? example "Código del ejemplo 16.15"

    === "Python"

        ```python title="ejemplo_16_15.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_15.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_15.m"
        ```

Problema de práctica 16.15: el *RLC* serie con la salida sobre $R$ da $(R/L)\,s/[s^2 + (R/L)s + 1/(LC)]$; para $4s/(s^2 + 4s + 20)$ con $R = 2\,\Omega$, $L = 0.5$ H y $C = 0.1$ F.

### Ejemplo 16.16 del libro: un filtro de segundo orden con un amplificador operacional

Se pide sintetizar (p. 743)

$$
T(s) = \frac{V_o(s)}{V_s(s)} = \frac{10^6}{s^2 + 100s + 10^6}
$$

con la topología de la figura 16.32: cuatro admitancias y un amplificador operacional conectado como seguidor de tensión.

![Figura 16.32: la fuente Vs alimenta la admitancia Y1 hasta el nodo 1, de tensión V1; del nodo 1 sale Y2 hacia la salida Vo y Y3 hacia el nodo 2, de tensión V2, que es la entrada no inversora del amplificador operacional; del nodo 2 baja Y4 a tierra; la salida del amplificador, Vo, está unida a su entrada inversora.](img/cap16/fig-16-32.png)

*La función de transferencia de la topología.*
El seguidor impone $V_2 = V_o$.
En el nodo 2, $(V_1 - V_o)Y_3 = V_oY_4$, de donde $V_1 = V_o(Y_3 + Y_4)/Y_3$.
En el nodo 1, $(V_s - V_1)Y_1 = (V_1 - V_o)Y_2 + (V_1 - V_o)Y_3$.
Reemplazando $V_1$:

$$
\frac{V_o}{V_s} = \frac{Y_1Y_3}{Y_1Y_3 + Y_4\,(Y_1 + Y_2 + Y_3)}
\tag{16.16.5}
$$

*La elección de los elementos.*
El numerador pedido es una constante, así que $Y_1Y_3$ no puede depender de $s$: $Y_1$ e $Y_3$ son resistores.
La función es de segundo orden, así que hacen falta dos capacitores: $Y_2 = sC_1$, $Y_4 = sC_2$.
Con $Y_1 = 1/R_1$ e $Y_3 = 1/R_2$:

$$
\frac{V_o}{V_s} = \frac{\dfrac{1}{R_1R_2C_1C_2}}{s^2 + \dfrac{R_1 + R_2}{R_1R_2C_1}\,s + \dfrac{1}{R_1R_2C_1C_2}}
$$

*Igualando coeficientes.*
Hay dos ecuaciones y cuatro incógnitas:

$$
\frac{1}{R_1R_2C_1C_2} = 10^6,
\qquad
\frac{R_1 + R_2}{R_1R_2C_1} = 100
$$

Eligiendo $R_1 = R_2 = 10\,\text{k}\Omega$, la segunda da $C_1 = 2 \times 10^4/(100 \cdot 10^8) = 2\,\mu\text{F}$, y la primera, $C_2 = 1/(10^6 \cdot 10^8 \cdot 2 \times 10^{-6}) = 5\,\text{nF}$.

![Figura 16.33: el mismo circuito con los valores elegidos: R1 = 10 kΩ y R2 = 10 kΩ en serie desde la fuente Vs hasta la entrada no inversora; C1 = 2 µF desde el punto entre los dos resistores hasta la salida Vo; C2 = 5 nF desde la entrada no inversora a tierra; el amplificador operacional como seguidor.](img/cap16/fig-16-33.png)

*Controles e interpretación.*
La función pedida tiene $\omega_0 = 1000$ rad/s (159.2 Hz) y $2\zeta\omega_0 = 100$, es decir $\zeta = 0.05$ y un factor de calidad $Q = 10$: polos en $-50 \pm j998.7$, muy cerca del eje.
Con resistores iguales, esta topología da $Q = \tfrac12\sqrt{C_1/C_2}$, y la relación $C_1/C_2 = 400$ que resultó de la síntesis es $(2Q)^2$: un filtro muy selectivo exige capacitores muy distintos.
Evaluando numéricamente el análisis nodal del circuito de la figura 16.33 en $s = j300$ se obtiene el mismo valor complejo que $T(j300)$.
Los dos coeficientes del denominador son positivos para cualquier elección de resistores y capacitores positivos, así que, por la regla del segundo orden de la sección 16.6.1, este circuito es estable siempre, aunque tenga un elemento activo; con un amplificador de ganancia mayor que 1 en la misma topología eso deja de estar garantizado.

??? example "Código del ejemplo 16.16"

    === "Python"

        ```python title="ejemplo_16_16.py"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_16_16.m"
        --8<-- "src/course/apuntes/cap16/ejemplo_16_16.m"
        ```

*Libro: sección 16.6, ecuaciones (16.26)–(16.33), figuras 16.26–16.34, ejemplos 16.13–16.16, pp. 737–745.*

## 16.7 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Resistor | $V = RI$ | (16.2) |
| Inductor | $V = sLI - Li(0^-)$, o $I = V/(sL) + i(0^-)/s$ | (16.4), (16.5) |
| Capacitor | $V = I/(sC) + v(0^-)/s$, o $I = sCV - Cv(0^-)$ | (16.8), (16.7) |
| Impedancias (condiciones nulas) | $R$, $sL$, $1/(sC)$; $Y = 1/Z$ | (16.11), (16.12) |
| Función de transferencia | $H(s) = Y(s)/X(s)$, condiciones nulas | (16.15) |
| Salida y respuesta al impulso | $Y = HX$; $h(t) = \mathcal{L}^{-1}[H(s)]$ | (16.17), (16.19) |
| Modelo de estado | $\dot{\mathbf{x}} = \mathbf{A}\mathbf{x} + \mathbf{B}\mathbf{z}$, $\mathbf{y} = \mathbf{C}\mathbf{x} + \mathbf{D}\mathbf{z}$ | (16.21) |
| Matriz de transferencia | $\mathbf{H}(s) = \mathbf{C}(s\mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}$ | (16.24) |
| Polos | raíces de $\det(s\mathbf{I} - \mathbf{A})$ = autovalores de $\mathbf{A}$ | — |
| Estabilidad | $H$ estrictamente propia y todos los polos con parte real negativa | (16.26)–(16.30) |
| *RLC* serie | polos $-\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$, siempre a la izquierda si $R > 0$ | (16.32) |
| Segundo orden | $s^2 + bs + c$ estable $\Leftrightarrow$ $b > 0$ y $c > 0$ | — |

!!! warning "Errata del libro"
    Resumen, p. 746, ítem 2, dice para el capacitor $v_C = \int i\,dt \to V_C = 1/(sC) - v(0^-)/s$; debe decir $v_C = (1/C)\int i\,dt \to V_C = I/(sC) + v(0^-)/s$, como la ecuación (16.8), porque al modelo impreso le falta la corriente $I$ y tiene el signo de la condición inicial cambiado: con el capacitor aislado ($I = 0$) daría $-v(0^-)/s$, menos la tensión inicial.

Ideas que conviene retener:

- En $s$, la condición inicial de un inductor o de un capacitor es una fuente: en serie, de tensión; en paralelo, de corriente. La polaridad se obtiene de la ecuación del elemento.
- Todas las técnicas de cd valen en $s$; la superposición separa la respuesta de estado cero (las fuentes) de la de entrada cero (cada condición inicial).
- Una maniobra sobre un equipo con energía atrapada produce el mismo transitorio que con el equipo descargado, escalado por la tensión entre contactos en el instante del cierre; el régimen no cambia.
- La función de transferencia se define con condiciones nulas, es la transformada de la respuesta al impulso, y su valor en $j\omega$ es la respuesta en frecuencia.
- El modelo de estado admite varias entradas y salidas; todas sus funciones de transferencia comparten el denominador $\det(s\mathbf{I} - \mathbf{A})$, y los polos son los autovalores de $\mathbf{A}$.
- Una red es estable si todos sus polos están a la izquierda; una red pasiva siempre lo es, y sólo un elemento que entrega energía (una fuente controlada, un amplificador, un lazo de control, una máquina) puede llevar polos al semiplano derecho.
- El borde de la estabilidad se encuentra reemplazando $s = j\omega$; en un lazo de control, la ganancia que lo alcanza limita la precisión.
- La síntesis de redes elige una topología e iguala coeficientes; tiene muchas soluciones, y algunos valores se eligen libremente.
- En una red de potencia, los polos dependen de la topología: abrir o cerrar una línea, conectar un banco o un capacitor serie mueve los modos, y un modo mal amortiguado es tan importante como una sobrecarga.

## Para practicar

Problemas del libro (pp. 747–754), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 16.2 y 16.3 Modelos de los elementos y análisis de circuitos | [16.1](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-1), [16.3](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-3), [16.19](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-19), [16.23](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-23), [16.24](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-24) | 16.1 a 16.29 |
| 16.4 Funciones de transferencia | [16.30](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-30), [16.31](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-31), [16.33](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-33), [16.40](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-40), [16.42](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-42) | 16.30 a 16.42 |
| 16.5 Variables de estado | [16.43](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-43), [16.45](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-45), [16.48](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-48), [16.51](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-51), [16.52](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-52) | 16.43 a 16.52 |
| 16.6 Aplicaciones | [16.53](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-53), [16.54](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-54), [16.55](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-55), [16.56](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-56) | 16.53 a 16.59 |
| Problemas de mayor extensión | [16.61](../respuestas/cap16-aplicaciones-de-la-transformada-de-laplace.md#p16-61) | 16.60 a 16.62 |

Los problemas marcados con asterisco, como de mayor complejidad, son el 16.14, el 16.16, el 16.49, el 16.50 y el 16.51.

Los más cercanos a los temas de estos apuntes: el 16.19 y el 16.23 (circuitos con dos condiciones iniciales, como el ejemplo 16.4); el 16.24 (un capacitor cargado a 12 V que la maniobra conecta a un inductor: la condición inicial es la única fuente, como la parte de entrada cero de la reconexión del banco); el 16.42 (respuesta al impulso con un polo doble); el 16.51, que es el modelo de estado del ejemplo 16.10 con una entrada escalón (su respuesta está en la sección 16.5 de estos apuntes); el 16.52, que usa las matrices $\mathbf{A}$ y $\mathbf{B}$ del ejemplo 16.11, con $\mathbf{C}$ y $\mathbf{D}$ multiplicadas por 3 y dos entradas escalón; el 16.50, que es el problema de práctica 16.12; y el 16.53 y el 16.54 (estabilidad de un *RLC* paralelo y de dos sistemas en cascada).

!!! warning "Errata del libro"
    Pie de la figura 16.80, p. 754, dice «Para el problema 16.67»; debe decir problema 16.60, porque es la figura que cita el enunciado del 16.60 y el capítulo termina en el problema 16.62.

!!! warning "Errata del libro"
    Pie de la figura 16.81, p. 754, dice «Para el problema 16.69»; debe decir problema 16.62, porque es la figura que cita el enunciado del 16.62 y el capítulo termina en ese problema.

Las preguntas de repaso de las pp. 746–747 sirven como autoevaluación rápida.
