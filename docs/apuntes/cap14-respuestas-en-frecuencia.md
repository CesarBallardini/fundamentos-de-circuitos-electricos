# Capítulo 14: Respuestas en frecuencia

Hasta el capítulo 13 cada análisis de ca se hacía a **una** frecuencia: se fijaba $\omega$, se calculaban las impedancias y se resolvía un circuito fasorial.
Este capítulo deja la amplitud de la fuente fija y hace variar $\omega$ de cero a infinito; lo que se obtiene, la **respuesta en frecuencia**, es la descripción completa del comportamiento senoidal del circuito.
La herramienta central es la **función de transferencia** $\mathbf{H}(\omega)$, el cociente entre un fasor de salida y uno de entrada.
Con ella el libro presenta la escala de decibeles y los **diagramas de Bode**, la forma habitual de dibujar $\mathbf{H}$ en escala logarítmica; la **resonancia** de los circuitos $RLC$ en serie y en paralelo, con su **factor de calidad** y su **ancho de banda**; los **filtros** pasivos y activos; el **escalamiento** de los valores de los elementos; y el análisis con PSpice y MATLAB.

Para el curso de optimización de topología de redes, la respuesta en frecuencia es la base de los **estudios de armónicas**.
Una red de potencia vista desde una barra es, a cada frecuencia, una impedancia; el gráfico de esa impedancia en función del orden armónico (el **barrido de frecuencia**) muestra dónde un banco de capacitores entra en **resonancia en paralelo** con la reactancia de la red, y por qué los **filtros sintonizados** son circuitos $RLC$ en serie ajustados ligeramente por debajo de la armónica que deben absorber.
En los apuntes del [capítulo 10](cap10-analisis-senoidal-en-estado-estable.md) ya se encontró, en la red de tres barras, una resonancia en el orden $h = 8.28$; aquí se explica con las fórmulas de las secciones 14.5 y 14.6, se reemplaza el banco por un filtro y se muestra cómo cambia el barrido.
Como conectar un banco, un filtro o una línea modifica esa impedancia en todas las frecuencias, una maniobra útil a 50 Hz puede crear un problema a 250 Hz: es una restricción que un optimizador de topología tiene que conocer.

!!! note "Convención de estos apuntes: amplitudes y cocientes"
    El libro trabaja en este capítulo con la **amplitud** de la fuente ($V_m$, $I_m$) como módulo del fasor, y escribe la potencia media como $\tfrac12 V_m^2/R$; así se mantiene aquí en los ejemplos del libro.
    Las funciones de transferencia, los decibeles, las frecuencias de resonancia y de corte, $B$ y $Q$ son **cocientes** o frecuencias, y no dependen de si los fasores son de amplitud o eficaces.
    Los ejemplos originales de redes de potencia usan, como el capítulo 10, la red de tres barras por fase con valores de pico; las potencias trifásicas (MVA, Mvar) se dan con la tensión eficaz de línea, 132 kV.
    Para fasores, impedancias y potencia, ver los apuntes de los capítulos [9](cap09-senoides-y-fasores.md), [10](cap10-analisis-senoidal-en-estado-estable.md) y [11](cap11-analisis-de-potencia-de-ca.md); el circuito $RLC$ y el factor de amortiguamiento $\zeta$ vienen del [capítulo 8](cap08-circuitos-de-segundo-orden.md).

## Objetivos

Al terminar el capítulo se puede:

- obtener la función de transferencia de un circuito (ganancia de tensión o de corriente, transferencia de impedancia o de admitancia) y ubicar sus polos y sus ceros;
- expresar ganancias en decibeles, sabiendo cuándo corresponde $10\log_{10}$ y cuándo $20\log_{10}$;
- dibujar los diagramas de Bode asintóticos de magnitud y de fase de una función en forma estándar, y estimar el error de las asíntotas cerca de cada esquina;
- leer una función de transferencia a partir de un diagrama de Bode;
- calcular $\omega_0$, $\omega_1$, $\omega_2$, $B$ y $Q$ de un circuito $RLC$ en serie o en paralelo, y la tensión o la corriente que la resonancia amplifica;
- reconocer y diseñar filtros pasabajas, pasaaltas, pasabanda y rechazabanda, pasivos y con amplificadores operacionales;
- escalar un circuito en magnitud y en frecuencia;
- obtener una respuesta en frecuencia con un barrido de ca en PSpice o en ngspice, y con MATLAB o Python;
- estimar el orden de resonancia de un banco de capacitores con la red, $h_r \approx \sqrt{S_{cc}/Q_C}$, y verificarlo con un barrido de frecuencia;
- dimensionar un filtro sintonizado de una armónica y explicar por qué se sintoniza ligeramente por debajo de ella.

## 14.1 Introducción

Si se mantiene constante la amplitud de una fuente senoidal y se recorre su frecuencia, las tensiones y las corrientes del circuito cambian de amplitud y de fase; esa variación es la respuesta en frecuencia.
Se la puede pensar como la ganancia y el desfase del circuito en función de $\omega$.
Su aplicación más directa son los **filtros**, que dejan pasar unas frecuencias y atenúan otras: los receptores de radio y televisión, la telefonía y, en las redes de potencia, la separación de la fundamental de sus armónicas.

```mermaid
flowchart LR
    A["14.2 Función de transferencia<br/>H = Y/X, polos y ceros"] --> B["14.3 Decibeles<br/>20 log H"]
    B --> C["14.4 Diagramas de Bode<br/>asíntotas por factor"]
    A --> D["14.5 Resonancia en serie<br/>ω0, ω1, ω2, B, Q"]
    D --> E["14.6 Resonancia en paralelo<br/>dual de la serie"]
    D --> F["14.7 Filtros pasivos"]
    E --> F
    F --> G["14.8 Filtros activos"]
    F --> H["14.9 Escalamiento<br/>Km, Kf"]
    C --> I["14.10 PSpice, 14.11 MATLAB<br/>barrido de ca"]
    E --> J["Redes de potencia:<br/>banco-red, filtro sintonizado,<br/>barrido de frecuencia"]
    F --> J
```

*Libro: sección 14.1, p. 614.*

## 14.2 Función de transferencia

### Salida sobre entrada, en función de la frecuencia

Una red lineal con una entrada y una salida se puede dibujar como un bloque (figura 14.1 del libro).
Si la entrada es el fasor $\mathbf{X}(\omega)$ (la tensión o la corriente de una fuente) y la salida es el fasor $\mathbf{Y}(\omega)$ (la tensión o la corriente de algún elemento), con condiciones iniciales nulas, la **función de transferencia** (también llamada **función de red**) es

$$
\mathbf{H}(\omega) = \frac{\mathbf{Y}(\omega)}{\mathbf{X}(\omega)}
\tag{14.1}
$$

El concepto no es nuevo: una impedancia es el cociente entre una tensión y una corriente, y una admitancia el inverso.
Según qué sean la entrada y la salida, hay cuatro casos:

| Nombre | Definición | Unidad | Libro |
|:--|:--|:--|:--|
| Ganancia de tensión | $\mathbf{V}_o/\mathbf{V}_i$ | adimensional | (14.2a) |
| Ganancia de corriente | $\mathbf{I}_o/\mathbf{I}_i$ | adimensional | (14.2b) |
| Transferencia de impedancia | $\mathbf{V}_o/\mathbf{I}_i$ | Ω | (14.2c) |
| Transferencia de admitancia | $\mathbf{I}_o/\mathbf{V}_i$ | S | (14.2d) |

En el capítulo, $\mathbf{X}$ e $\mathbf{Y}$ son la entrada y la salida, no la reactancia ni la admitancia; el contexto distingue el uso.
Algunos textos escriben $\mathbf{H}(j\omega)$, porque $\omega$ aparece siempre acompañada de $j$.

Para obtener $\mathbf{H}$ se pasa el circuito al dominio de la frecuencia ($R$, $j\omega L$, $1/j\omega C$) y se usa cualquier método de los capítulos 3, 4 y 10 (división de tensión, nodos, Thevenin).
Como $\mathbf{H}$ es compleja, tiene módulo $H = |\mathbf{H}|$ y fase $\phi$; la respuesta en frecuencia son las dos curvas $H(\omega)$ y $\phi(\omega)$.

### Polos y ceros

En los circuitos de elementos concentrados, $\mathbf{H}$ es un cociente de polinomios en $j\omega$:

$$
\mathbf{H}(\omega) = \frac{\mathbf{N}(\omega)}{\mathbf{D}(\omega)}
\tag{14.3}
$$

ya simplificado (sin factores comunes).
Las raíces del numerador son los **ceros** (allí $\mathbf{H} = 0$) y las del denominador son los **polos** (allí $\mathbf{H}$ se hace infinita).
Para simplificar el álgebra compleja conviene escribir $s$ en lugar de $j\omega$ mientras se opera, y volver a $j\omega$ al final; los polos y los ceros se dan como valores de $s$.
En el capítulo 15 del libro $s$ pasa a ser la variable de la transformada de Laplace, y esta sustitución es el primer contacto con ella.

!!! tip "Verificar con los extremos"
    Antes de graficar conviene evaluar $\omega \to 0$ y $\omega \to \infty$: un inductor es un cortocircuito en cd y un abierto a frecuencia infinita, y un capacitor a la inversa.
    Los dos valores límite de $\mathbf{H}$ que se leen así en el circuito deben coincidir con los de la fórmula.

### Ejemplo 14.1 del libro: un circuito $RC$ con la salida en el capacitor

Se piden la función de transferencia $\mathbf{V}_o/\mathbf{V}_s$ del circuito $RC$ de la figura 14.2 y su respuesta en frecuencia, con $v_s = V_m\cos\omega t$ (p. 615).

![Figura 14.2: circuito RC del ejemplo 14.1. a) En el dominio del tiempo: fuente vs(t) con el + arriba, resistencia R en serie y capacitor C hacia abajo, con la salida vo(t) sobre C, + arriba. b) El mismo circuito en el dominio de la frecuencia: fuente Vs, R y la impedancia 1/jωC, con la salida Vo.](img/cap14/fig-14-02.png)

*Planteo.*
En el dominio de la frecuencia la fuente es el fasor $\mathbf{V}_s$, la resistencia conserva su valor $R$ y el capacitor es la impedancia $1/j\omega C$ (figura 14.2b).
Los dos elementos están en serie y la salida es la tensión del capacitor, de modo que corresponde un divisor de tensión.
La incógnita es el cociente $\mathbf{H} = \mathbf{V}_o/\mathbf{V}_s$, y de él se obtienen el módulo $H$ y la fase $\phi$ en función de $\omega$.

*Ecuaciones.*
El divisor da la impedancia del capacitor sobre la suma de las dos; al multiplicar el numerador y el denominador por $j\omega C$ queda un único término dependiente de la frecuencia:

$$
\mathbf{H}(\omega) = \frac{1/j\omega C}{R + 1/j\omega C} = \frac{1}{1 + j\omega RC} = \frac{1}{1 + j\omega/\omega_0},
\qquad
\omega_0 = \frac{1}{RC}
$$

El módulo de un cociente es el cociente de los módulos, y su fase es la del numerador (cero) menos la del denominador:

$$
H = \frac{1}{\sqrt{1 + (\omega/\omega_0)^2}},
\qquad
\phi = -\tan^{-1}\frac{\omega}{\omega_0}
$$

La respuesta depende sólo del cociente $\omega/\omega_0$: dos circuitos con el mismo producto $RC$ tienen la misma curva.

*Solución.*
Se evalúan las dos expresiones en algunos puntos; la tabla 14.1 del libro da los mismos valores con dos cifras.

| $\omega/\omega_0$ | 0 | 1 | 2 | 3 | 10 | 20 | 100 |
|:--|--:|--:|--:|--:|--:|--:|--:|
| $H$ | 1 | 0.7071 | 0.4472 | 0.3162 | 0.0995 | 0.0499 | 0.0100 |
| $\phi$ | 0° | −45° | −63.43° | −71.57° | −84.29° | −87.14° | −89.43° |
| $20\log_{10}H$ (dB) | 0 | −3.01 | −6.99 | −10.00 | −20.04 | −26.03 | −40.00 |

En $\omega = \omega_0$, $H = 0.707$ y $\phi = -45^\circ$, y en $\omega = 10\,\omega_0$, $H = 0.0995$ y $\phi = -84.3^\circ$.
El módulo decrece de 1 a 0 sin máximos intermedios y la fase pasa de 0° a $-90^\circ$: el circuito transmite las frecuencias bajas y atenúa las altas, y es el filtro pasabajas de la sección 14.7.
Por encima de $10\,\omega_0$ el módulo se aproxima a $\omega_0/\omega$, de modo que cada factor 10 de frecuencia lo divide por 10 (20 dB menos): es la recta de $-20$ dB por década del polo simple de la sección 14.4.

*Verificación.*
Por otro camino, la tensión de la resistencia es la otra parte del divisor, $\mathbf{V}_R = \mathbf{V}_s\,j\omega RC/(1 + j\omega RC)$, y la ley de tensiones de Kirchhoff exige $\mathbf{V}_R + \mathbf{V}_o = \mathbf{V}_s$.
En $\omega_0$, con $\mathbf{V}_s = 1\angle 0^\circ$, resultan $\mathbf{V}_R = 0.7071\angle 45^\circ = 0.5 + j0.5$ y $\mathbf{V}_o = 0.7071\angle{-45^\circ} = 0.5 - j0.5$, cuya suma es 1.
Las dos tensiones están en cuadratura, y por eso se suman sus cuadrados y no sus módulos: $0.5 + 0.5 = 1$ en $\omega_0$ y $0.9901 + 0.0099 = 1$ en $10\,\omega_0$.
Los extremos se leen en el circuito: en cd el capacitor es un circuito abierto, no hay corriente ni caída en $R$ y $H = 1$; a frecuencia infinita es un cortocircuito y $H = 0$.

??? example "Código del ejemplo 14.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_1.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_1.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_1.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 14.1, p. 615, dice $\mathbf{V}_o/\mathbf{V}_s = (1/j\omega C)/(R\,+)$, con el denominador incompleto; debe decir $(1/j\omega C)/(R + 1/j\omega C)$, porque el divisor de tensión lleva en el denominador la suma de las dos impedancias en serie.

!!! warning "Errata del libro"
    Ejemplo 14.1, p. 616, dice que la respuesta de la figura 14.3 se explica «en la sección 14.6.1»; debe decir sección 14.7.1, porque el filtro pasabajas se trata en el apartado 14.7.1 y la sección 14.6 es la de resonancia en paralelo.

#### Problema de práctica 14.1: un circuito $RL$ con la salida en la bobina

Se piden la función de transferencia $\mathbf{V}_o/\mathbf{V}_s$ del circuito $RL$ de la figura 14.4, con $v_s = V_m\cos\omega t$, y su respuesta en frecuencia (p. 616).
Respuesta del libro: $j\omega L/(R + j\omega L)$, con la respuesta de la figura 14.5 ($H = 0.707$ y $\phi = 45^\circ$ en $\omega_0 = R/L$).

![Figura 14.4 del problema de práctica 14.1: la fuente vs, con el + arriba, alimenta una resistencia R en serie; la salida vo, + arriba, se toma sobre la bobina L, que baja a la línea inferior.](img/cap14/fig-14-04.png)

*Planteo.*
En el dominio de la frecuencia la bobina es la impedancia $j\omega L$, en serie con $R$; la salida es la tensión de la bobina, de modo que corresponde un divisor de tensión, como en el ejemplo 14.1 con el capacitor reemplazado por la bobina.
El libro no da valores: el resultado se expresa en función de $\omega/\omega_0$.

*Ecuaciones.*

$$
\mathbf{H}(\omega) = \frac{j\omega L}{R + j\omega L} = \frac{j\omega/\omega_0}{1 + j\omega/\omega_0},
\qquad
\omega_0 = \frac{R}{L}
$$

$$
H = \frac{\omega/\omega_0}{\sqrt{1 + (\omega/\omega_0)^2}},
\qquad
\phi = 90^\circ - \tan^{-1}\frac{\omega}{\omega_0}
$$

*Solución.*
En $\omega = 0.1\,\omega_0$, $H = 0.0995$ y $\phi = 84.29^\circ$; en $\omega_0$, $H = 0.7071$ y $\phi = 45^\circ$; en $10\,\omega_0$, $H = 0.9950$ y $\phi = 5.71^\circ$.
El módulo crece de 0 a 1 y la fase baja de 90° a 0°: el circuito atenúa las frecuencias bajas y transmite las altas, un pasaaltas, como muestra la figura 14.5 del libro.

*Verificación.*
Los extremos se leen en el circuito: en cd la bobina es un cortocircuito y $H = 0$; a frecuencia infinita es un circuito abierto, no circula corriente, no cae tensión en $R$ y $H = 1$.
Por la ley de tensiones, la tensión de la resistencia, $\mathbf{V}_s/(1 + j\omega/\omega_0)$, sumada a la de la bobina debe dar $\mathbf{V}_s$: en $\omega_0$, con $\mathbf{V}_s = 1\angle 0^\circ$, son $0.5 - j0.5$ y $0.5 + j0.5$, cuya suma es 1.
En ngspice, con $R = 1\,\Omega$ y $L = 1$ H (y una copia con 10 H), $H = 0.707107\angle 45^\circ$ en $\omega_0$ y $0.995037\angle 5.711^\circ$ en $10\,\omega_0$.

??? example "Código del problema de práctica 14.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_1.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_1.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_1.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_1.m"
        ```

### Ejemplo 14.2 del libro: ganancia de corriente, polos y ceros

Se piden la ganancia de corriente $\mathbf{I}_o/\mathbf{I}_i$ del circuito de la figura 14.6, sus polos y sus ceros (p. 617).

![Figura 14.6: circuito del ejemplo 14.2. Una fuente de corriente ii(t), con la flecha hacia arriba, alimenta dos ramas en paralelo: a la izquierda, una resistencia de 4 Ω en serie con una bobina de 2 H; a la derecha, un capacitor de 0.5 F recorrido por la corriente io(t), hacia abajo.](img/cap14/fig-14-06.png)

*Planteo.*
La fuente de corriente alimenta dos ramas en paralelo: la de $4\,\Omega$ en serie con 2 H, de impedancia $\mathbf{Z}_1 = 4 + j2\omega$, y la del capacitor de 0.5 F, de impedancia $\mathbf{Z}_C = 1/(j0.5\,\omega)$.
La salida es la corriente del capacitor, y la obtiene una división de corriente: la corriente de una rama es la total multiplicada por la impedancia de la **otra** rama y dividida por la suma de las dos.

*Ecuaciones.*

$$
\frac{\mathbf{I}_o}{\mathbf{I}_i} = \frac{\mathbf{Z}_1}{\mathbf{Z}_1 + \mathbf{Z}_C} = \frac{4 + j2\omega}{4 + j2\omega + 1/(j0.5\,\omega)}
$$

Se multiplican el numerador y el denominador por $j0.5\,\omega$ y se escribe $s = j\omega$.
El numerador queda $0.5s(4 + 2s) = s^2 + 2s$, y el denominador, el mismo polinomio más 1:

$$
\frac{\mathbf{I}_o}{\mathbf{I}_i} = \frac{s(s + 2)}{s^2 + 2s + 1},
\qquad
s = j\omega
$$

*Solución.*
Los ceros son las raíces del numerador, $s = 0$ y $s = -2$.
El denominador es un cuadrado perfecto, $s^2 + 2s + 1 = (s + 1)^2$, de modo que hay un **polo doble** en $s = -1$.
El cero en el origen tiene una lectura directa en el circuito: en cd el capacitor es un circuito abierto y no conduce.
Como el numerador y el denominador son del mismo grado, la ganancia tiende a 1 a frecuencia infinita, donde el capacitor es un cortocircuito y recibe toda la corriente.
Entre los dos extremos el módulo, $\omega\sqrt{\omega^2 + 4}/(\omega^2 + 1)$, supera la unidad (1.118 en $\omega = 1$ rad/s y 1.131 en $\omega = 2$ rad/s): la corriente de la rama inductiva queda en parte en oposición con la del capacitor, y la del capacitor resulta mayor que la de la fuente.
Una ganancia de corriente mayor que 1 en un circuito pasivo no es una ganancia de potencia.

*Verificación.*
En $\omega = 1$ rad/s, con las impedancias y sin la fórmula: $\mathbf{Z}_1 = 4 + j2\,\Omega$ y $\mathbf{Z}_C = -j2\,\Omega$, cuya suma es $4\,\Omega$, de modo que $\mathbf{I}_o/\mathbf{I}_i = (4 + j2)/4 = 1 + j0.5 = 1.118\angle 26.57^\circ$.
La fórmula da el mismo resultado: $j(j + 2)/(j + 1)^2 = (-1 + j2)/(j2) = 1 + j0.5$.
La ley de corrientes deja para la otra rama $\mathbf{I}_1 = \mathbf{I}_i - \mathbf{I}_o = -j0.5\,\mathbf{I}_i$, y la ley de Ohm lo confirma: la tensión común es $\mathbf{Z}_C\mathbf{I}_o = (1 - j2)\,\mathbf{I}_i$ (en volts por ampere), y dividida por $\mathbf{Z}_1$ da $(1 - j2)/(4 + j2) = -j0.5$.
En ngspice, con una fuente de 1 A a $\omega = 1$ rad/s, la corriente del capacitor es $1.1180\angle 26.57^\circ$ A.

??? example "Código del ejemplo 14.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_2.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_2.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_2.m"
        ```

#### Problema de práctica 14.2: una impedancia con polos complejos

Se pide la función de transferencia $\mathbf{V}_o(\omega)/\mathbf{I}_i(\omega)$ del circuito de la figura 14.7, con sus polos y sus ceros (p. 617).
Respuesta del libro: $5(s + 2)(s + 1.5)/(s^2 + 4s + 5)$, con $s = j\omega$; ceros en $-2$ y $-1.5$; polos en $-2 \pm j$.

![Figura 14.7 del problema de práctica 14.2: una fuente, con el + arriba y la tensión vo(t), entrega la corriente ii(t) hacia la derecha a dos ramas en paralelo: a la izquierda, una resistencia de 5 Ω en serie con un capacitor de 0.1 F; a la derecha, una resistencia de 3 Ω en serie con una bobina de 2 H.](img/cap14/fig-14-07.png)

*Planteo.*
La tensión $\mathbf{V}_o$ y la corriente $\mathbf{I}_i$ son las de los bornes de la fuente, de modo que el cociente es la impedancia de entrada de las dos ramas en paralelo.
Con $s = j\omega$, las ramas son $\mathbf{Z}_1 = 5 + 1/(0.1s) = 5(s + 2)/s$ y $\mathbf{Z}_2 = 3 + 2s$.

*Ecuaciones.*

$$
\frac{\mathbf{V}_o}{\mathbf{I}_i} = \frac{\mathbf{Z}_1\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2}
= \frac{5(s + 2)(2s + 3)/s}{(5s + 10 + 2s^2 + 3s)/s}
= \frac{5(s + 2)(2s + 3)}{2s^2 + 8s + 10}
= \frac{5(s + 2)(s + 1.5)}{s^2 + 4s + 5}
$$

*Solución.*
Los ceros son $s = -2$ y $s = -1.5$; los polos, las raíces de $s^2 + 4s + 5$, son $s = -2 \pm \sqrt{4 - 5} = -2 \pm j$, complejos conjugados, el caso que el ejemplo 14.2 no tiene.
El numerador desarrollado es $5s^2 + 17.5s + 15$.

*Verificación.*
Los extremos se leen en el circuito: en cd el capacitor es un circuito abierto y la bobina un cortocircuito, y queda sólo la rama de 3 Ω; la fórmula da $5 \cdot 2 \cdot 1.5/5 = 3\,\Omega$.
A frecuencia infinita la bobina es un abierto y el capacitor un cortocircuito: quedan los 5 Ω, el cociente de los coeficientes de mayor grado.
En $\omega = 1$ rad/s, con las impedancias y sin la fórmula: $\mathbf{Z}_1 = 5 - j10$ y $\mathbf{Z}_2 = 3 + j2\,\Omega$, cuyo producto es $35 - j20$ y cuya suma es $8 - j8$, de modo que $\mathbf{Z} = 3.4375 + j0.9375 = 3.5630\angle 15.26^\circ\,\Omega$; la fórmula da $(10 + j17.5)/(4 + j4)$, el mismo valor.
En ngspice, con una fuente de 1 A a $\omega = 1$ rad/s, la tensión de la fuente es $3.5630\angle 15.26^\circ$ V.

??? example "Código del problema de práctica 14.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_2.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_2.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_2.m"
        ```

*Libro: sección 14.2, ecuaciones (14.1)–(14.3), figuras 14.1–14.7, ejemplos 14.1 y 14.2, pp. 614–617.*

## 14.3 La escala de decibeles

### Del bel al decibel

Los diagramas de Bode trabajan con logaritmos, y conviene recordar sus propiedades: el logaritmo de un producto es la suma de los logaritmos, el de un cociente es la diferencia, el de una potencia $P^n$ es $n\log P$, y $\log 1 = 0$.
La segunda es la que hace convenientes los decibeles: el logaritmo del inverso de un número es el mismo valor con el signo cambiado.

El **bel** mide un cociente de potencias como su logaritmo decimal, $\log_{10}(P_2/P_1)$ (ecuación 14.4); el nombre recuerda a Alexander Graham Bell.
En la práctica se usa la décima parte, el **decibel**:

$$
G_{\text{dB}} = 10\log_{10}\frac{P_2}{P_1}
\tag{14.5}
$$

Duplicar la potencia son $+3$ dB y reducirla a la mitad son $-3$ dB (ecuaciones 14.6 y 14.7); con $P_2 = P_1$ la ganancia es 0 dB.

### Tensiones y corrientes: 20 log

La red de la figura 14.8 del libro tiene una resistencia de entrada $R_1$, sobre la que se mide $V_1$, y una de carga $R_2$, sobre la que se mide $V_2$.
Con las potencias escritas con amplitudes, $P_1 = V_1^2/2R_1$ y $P_2 = V_2^2/2R_2$, el cociente de (14.5) es un producto de dos factores, y el logaritmo lo separa en dos sumandos:

$$
G_{\text{dB}} = 10\log_{10}\frac{V_2^2/R_2}{V_1^2/R_1}
= 10\log_{10}\left(\frac{V_2}{V_1}\right)^2 + 10\log_{10}\frac{R_1}{R_2}
\tag{14.8}
$$

El exponente 2 pasa delante del logaritmo como factor, y el segundo término cambia de signo al invertir su cociente:

$$
G_{\text{dB}} = 20\log_{10}\frac{V_2}{V_1} - 10\log_{10}\frac{R_2}{R_1}
\tag{14.9}
$$

Por ejemplo, con valores elegidos para ilustrar, una tensión diez veces mayor sobre una resistencia cuatro veces mayor da $20 - 6.02 = 13.98$ dB, lo mismo que el cociente de potencias, $10\log_{10}(100/4) = 13.98$ dB: la ganancia de tensión es 10, pero la de potencia es 25 y no 100.
Cuando las dos resistencias son iguales queda sólo el primer término:

$$
G_{\text{dB}} = 20\log_{10}\frac{V_2}{V_1},
\qquad
G_{\text{dB}} = 20\log_{10}\frac{I_2}{I_1}
\tag{14.10, 14.11}
$$

El factor 20 proviene del cuadrado de la relación entre potencia y tensión ($P \propto V^2$).
Tres precauciones:

- $10\log_{10}$ es para potencias; $20\log_{10}$, para tensiones y corrientes.
- El decibel compara magnitudes **del mismo tipo**; se aplica directamente a las ganancias de tensión y de corriente, (14.2a) y (14.2b), pero una transferencia de impedancia en dB necesita una referencia (por ejemplo, «dB respecto de 1 Ω»).
- Sólo entran los **módulos**; el signo y la fase se tratan por separado, en el diagrama de fase.

| $H$ | 0.001 | 0.01 | 0.1 | 0.5 | $1/\sqrt2$ | 1 | $\sqrt2$ | 2 | 10 | 20 | 100 | 1000 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| $20\log_{10}H$ (dB) | −60 | −40 | −20 | −6.02 | −3.01 | 0 | 3.01 | 6.02 | 20 | 26.02 | 40 | 60 |

La tabla, equivalente a la tabla 14.2 del libro, conviene saberla de memoria: un factor 10 son 20 dB, un factor 2 son 6 dB y un factor $\sqrt2$ son 3 dB.

!!! note "Decibeles en las redes de potencia"
    En potencia los decibeles se usan poco para tensiones de la red, que se dan en por unidad o en porcentaje; aparecen en los filtros de los equipos de medición y protección, en la atenuación de los transformadores de medida a frecuencias altas y en las comunicaciones por onda portadora.
    En un estudio de armónicas, la «amplificación» de una armónica por una resonancia suele darse como un cociente (un factor 9.7, por ejemplo), no en dB.

*Libro: sección 14.3, ecuaciones (14.4)–(14.11), figura 14.8, pp. 617–619.*

## 14.4 Diagramas de Bode

### Magnitud en dB y fase, contra el logaritmo de la frecuencia

Las frecuencias de interés suelen abarcar varias décadas, y en un eje lineal la zona de interés queda comprimida contra un extremo.
Por eso la práctica habitual es dibujar dos gráficas semilogarítmicas: la magnitud en decibeles y la fase en grados, las dos contra $\log_{10}\omega$.
Ese par de gráficas son los **diagramas de Bode**, por Hendrik W. Bode, de los Bell Telephone Laboratories.
Contienen la misma información que las curvas lineales de la sección 14.2, pero se pueden trazar casi sin cálculo.

La razón es el logaritmo.
Con $\mathbf{H} = He^{j\phi}$ (ecuación 14.12),

$$
\ln\mathbf{H} = \ln H + j\phi,
\qquad
H_{\text{dB}} = 20\log_{10}H
\tag{14.13, 14.14}
$$

la parte real del logaritmo depende sólo del módulo y la imaginaria es la fase.
Un producto de factores se convierte así en una **suma**: cada factor de $\mathbf{H}$ se dibuja por separado y los diagramas se suman.
Una **década** es un intervalo de frecuencias con cociente 10 (de 10 a 100 Hz, por ejemplo), y las pendientes se miden en dB por década.
La frecuencia cero no aparece: $\log 0 = -\infty$, así que la cd está infinitamente a la izquierda.

### La forma estándar y sus factores

Se reordena $\mathbf{H}$ de modo que cada factor valga 1 en $\omega = 0$ (salvo los del origen):

$$
\mathbf{H}(\omega) =
\frac{K(j\omega)^{\pm1}\,(1 + j\omega/z_1)\,\big[1 + j2\zeta_1\omega/\omega_k + (j\omega/\omega_k)^2\big]\cdots}
{(1 + j\omega/p_1)\,\big[1 + j2\zeta_2\omega/\omega_n + (j\omega/\omega_n)^2\big]\cdots}
\tag{14.15}
$$

Ésta es la **forma estándar**: los polos y los ceros quedan a la vista, con $z_1$, $p_1$, $\omega_k$ y $\omega_n$ como **frecuencias de esquina** (también llamadas de quiebre).
Hay cuatro clases de factores, cada uno como polo o como cero; la tabla resume sus aproximaciones de línea recta (la tabla 14.3 del libro las dibuja):

| Factor | Magnitud asintótica | Fase asintótica |
|:--|:--|:--|
| Constante $K$ | $20\log_{10}\lvert K\rvert$, plana | $0^\circ$ ($\pm 180^\circ$ si $K < 0$) |
| $(j\omega)^N$ en el origen | recta de $20N$ dB/década que pasa por 0 dB en $\omega = 1$ | $90N^\circ$ constante |
| $(1 + j\omega/z)^N$ | 0 dB hasta $z$; después $20N$ dB/década | 0° hasta $z/10$, $45N^\circ$ en $z$, $90N^\circ$ desde $10z$ |
| $\big[1 + j2\zeta\omega/\omega_k + (j\omega/\omega_k)^2\big]^N$ | 0 dB hasta $\omega_k$; después $40N$ dB/década | 0° hasta $\omega_k/10$, $90N^\circ$ en $\omega_k$, $180N^\circ$ desde $10\omega_k$ |

Un polo es el mismo factor elevado a $-N$: las pendientes y las fases cambian de signo.

### La constante y los factores en el origen

La constante $K$ no depende de la frecuencia: aporta $20\log_{10}|K|$ dB a toda la curva de magnitud, que sube o baja sin cambiar de forma, y una fase de 0° si es positiva o de $\pm 180^\circ$ si es negativa (figura 14.9 del libro).

El cero en el origen, $j\omega$, tiene módulo $\omega$ y fase de 90° a toda frecuencia.
Su magnitud, $20\log_{10}\omega$, es una función lineal de la abscisa del diagrama, que es $\log_{10}\omega$: por eso se dibuja como una recta, que pasa por 0 dB en $\omega = 1$ rad/s y sube 20 dB cada vez que la frecuencia se multiplica por 10 (figura 14.10 del libro).
Con $(j\omega)^N$ la pendiente es de $20N$ dB/década y la fase de $90N^\circ$; con $N$ negativo (polos en el origen), las dos cambian de signo.

De ahí resulta la utilidad de la forma estándar.
Como todos los demás factores valen 1 a frecuencias bajas, la asíntota de baja frecuencia del diagrama completo es la de $K(j\omega)^{\pm N}$ sola: una recta que pasa por $20\log_{10}|K|$ dB en $\omega = 1$ rad/s, horizontal si no hay factores en el origen.

### El cero simple y su error de 3 dB

Para $(1 + j\omega/z_1)$ los dos extremos son

$$
20\log_{10}\left|1 + \frac{j\omega}{z_1}\right| \to 0 \quad (\omega \to 0),
\qquad
20\log_{10}\left|1 + \frac{j\omega}{z_1}\right| \to 20\log_{10}\frac{\omega}{z_1} \quad (\omega \to \infty)
\tag{14.16, 14.17}
$$

dos rectas que se cortan en $\omega = z_1$.
Las dos resultan del módulo $\sqrt{1 + (\omega/z_1)^2}$: muy por debajo de $z_1$ el segundo sumando es despreciable y el módulo vale 1; muy por encima domina, y el módulo se aproxima a $\omega/z_1$, que en el diagrama es una recta de 20 dB/década.
El error más grande de la aproximación está en la esquina, donde el valor exacto es $20\log_{10}\sqrt2 = 3.01$ dB por encima de las asíntotas; una octava hacia cada lado (en $z_1/2$ y $2z_1$) el error ya es de 0.97 dB.
La fase $\tan^{-1}(\omega/z_1)$ vale 0, 45° y 90° en $\omega = 0$, $z_1$ e $\infty$ (ecuación 14.18); la recta de 45° por década entre $z_1/10$ y $10z_1$ tiene un error de 5.7° en sus extremos (figura 14.11 del libro).

### El polo cuadrático: el amortiguamiento determina la forma

Para $1/\big[1 + j2\zeta_2\omega/\omega_n + (j\omega/\omega_n)^2\big]$ las asíntotas son 0 dB antes de $\omega_n$ y $-40$ dB/década después (ecuaciones 14.19 y 14.20), y la fase

$$
\phi = -\tan^{-1}\frac{2\zeta_2\omega/\omega_n}{1 - \omega^2/\omega_n^2}
\tag{14.21}
$$

baja de 0° a $-180^\circ$, pasando por $-90^\circ$ exactamente en $\omega_n$; su recta tiene $-90^\circ$ por década entre $\omega_n/10$ y $10\omega_n$.
Las asíntotas son las mismas que las del polo doble $(1 + j\omega/\omega_n)^{-2}$, que es el caso $\zeta_2 = 1$, pero la curva real depende fuertemente de $\zeta_2$:

- en $\omega = \omega_n$ la parte real del factor, $1 - \omega^2/\omega_n^2$, se anula y queda sólo $j2\zeta_2$, de modo que el valor exacto es $-20\log_{10}(2\zeta_2)$ dB: $-3$ dB con $\zeta_2 = 0.707$, $+14$ dB con $\zeta_2 = 0.1$ y $+20$ dB con $\zeta_2 = 0.05$;
- si $\zeta_2 < 1/\sqrt2$ hay un **pico** por encima de la asíntota, en $\omega_n\sqrt{1 - 2\zeta_2^2}$, de altura $1/\big(2\zeta_2\sqrt{1 - \zeta_2^2}\big)$;
- cuanto menor es $\zeta_2$, más brusco es el salto de fase alrededor de $\omega_n$.

![Figura 14.12: diagramas de Bode del polo cuadrático. a) Magnitud en dB entre 0.01 ωn y 100 ωn, con la asíntota de 0 dB hasta ωn y de −40 dB/década después; las curvas exactas para ζ2 = 0.05, 0.2 y 0.4 tienen un pico cerca de ωn (casi 20 dB con 0.05), la de 0.707 queda apenas debajo de la asíntota y la de 1.5 bien debajo. b) Fase de 0° a −180°, con la recta de −90°/década entre 0.1 ωn y 10 ωn; todas las curvas pasan por −90° en ωn, más bruscas cuanto menor es ζ2.](img/cap14/fig-14-12.png)

El factor de amortiguamiento es el del capítulo 8: $\zeta < 1$ corresponde a un par de polos complejos conjugados, el caso subamortiguado, y es el que produce resonancia.
Un cero cuadrático da las mismas curvas invertidas ($+40$ dB/década y $+90^\circ$ por década).

!!! tip "Dibujar de izquierda a derecha"
    Una vez practicada la suma de factores hay un método abreviado: se parte de la asíntota de baja frecuencia (la del factor $K(j\omega)^{\pm N}$) y se avanza hacia la derecha; en cada esquina la pendiente **sube** 20 dB/década por cada cero simple y **baja** 20 dB/década por cada polo simple (40 si es cuadrático).
    El mismo razonamiento al revés sirve para leer $\mathbf{H}$ en un diagrama dado.

### Procedimiento para trazar un diagrama de Bode

Los ejemplos 14.3 a 14.5 siguen los mismos pasos:

1. **Forma estándar.** Cada factor $(j\omega + a)$ se divide por $a$ para que valga 1 en cd; la constante $K$ reúne esos cocientes.
2. **Esquinas.** Se ordenan de menor a mayor las frecuencias de esquina, y se anota en cada una si es un cero o un polo y su multiplicidad.
3. **Asíntota de baja frecuencia.** Es la de $K(j\omega)^{\pm N}$: pasa por $20\log_{10}|K|$ dB en $\omega = 1$ rad/s, con pendiente de $\pm 20N$ dB/década.
4. **Magnitud.** Se avanza hacia la derecha y en cada esquina se cambia la pendiente: $+20$ dB/década por cada cero simple, $-20$ por cada polo simple, y el doble si el factor es doble o cuadrático. El nivel en una esquina se calcula desde la anterior, con la pendiente del tramo y el logaritmo del cociente de las dos frecuencias.
5. **Fase.** Se parte de la fase de $K(j\omega)^{\pm N}$; cada factor simple agrega una rampa de $\pm 45^\circ$ por década entre un décimo y diez veces su esquina ($\pm 90^\circ$ por década si es doble o cuadrático), y las rampas se suman por tramos.
6. **Corrección.** Si se requiere la curva exacta, se corrige cerca de cada esquina: 3 dB en una esquina simple, 1 dB a una octava, y $-20\log_{10}(2\zeta)$ en una cuadrática.

Cuando dos esquinas están a menos de una década, sus correcciones se superponen, como muestran los ejemplos.

### Ejemplo 14.3 del libro: dos esquinas y un cero en el origen

Se piden los diagramas de Bode de $\mathbf{H}(\omega) = 200j\omega/\big[(j\omega + 2)(j\omega + 10)\big]$ (p. 624).
No hay circuito: el ejemplo parte de la función de transferencia, y en lugar de la figura 14.13 del libro se dibuja abajo una gráfica propia, con las curvas exactas.

*Forma estándar.*
Se saca factor común 2 y 10 de los paréntesis: $200/(2 \cdot 10) = 10$, y

$$
\mathbf{H}(\omega) = \frac{10\,j\omega}{(1 + j\omega/2)(1 + j\omega/10)}
$$

$$
H_{\text{dB}} = 20 + 20\log_{10}\omega - 20\log_{10}\left|1 + \frac{j\omega}{2}\right| - 20\log_{10}\left|1 + \frac{j\omega}{10}\right|,
\qquad
\phi = 90^\circ - \tan^{-1}\frac{\omega}{2} - \tan^{-1}\frac{\omega}{10}
$$

*Asíntotas, de izquierda a derecha.*
La constante y el cero en el origen dan una recta de $+20$ dB/década que vale 20 dB en $\omega = 1$ (es $20\log_{10}10\omega$, que cruza 0 dB en $\omega = 0.1$).
En la esquina $\omega = 2$ el primer polo anula esa pendiente: la magnitud queda plana en $20\log_{10}20 = 26.02$ dB.
En $\omega = 10$ el segundo polo la lleva a $-20$ dB/década, y la recta vuelve a 0 dB en $\omega = 200$.
La fase asintótica parte de 90°, baja con $-45^\circ$ por década desde $\omega = 0.2$ (por el polo en 2), con $-90^\circ$ por década entre 1 y 20 (los dos polos a la vez) y llega a $-90^\circ$ en $\omega = 100$.

*Valores exactos.*
En las dos esquinas el valor exacto es 22.84 dB, 3.18 dB por debajo de la meseta: casi los 3 dB de su propio polo, más 0.17 dB del otro, que está a 0.7 década.
El máximo está en $\omega = \sqrt{2 \cdot 10} = 4.472$ rad/s, donde la fase es exactamente 0° y $H = 200/12 = 16.67$, es decir 24.44 dB.
Ese resultado tiene una lectura más útil: multiplicando, $\mathbf{H} = 200s/(s^2 + 12s + 20)$, que es un **pasabanda** de segundo orden (sección 14.7) con frecuencia central $\sqrt{20}$, ancho de banda $B = 12$ rad/s y ganancia 16.67 en el centro; sus frecuencias de media potencia son $\omega = -6 + \sqrt{56} = 1.483$ y $6 + \sqrt{56} = 13.483$ rad/s.

![Gráfica propia: diagramas de Bode del ejemplo 14.3, con ω entre 0.1 y 1000 rad/s. Arriba, la magnitud exacta y la asintótica: la asíntota sube 20 dB/década, es plana en 26.02 dB entre ω = 2 y 10 y baja 20 dB/década después; la curva exacta pasa 3.18 dB debajo en las dos esquinas (22.84 dB) y tiene su máximo de 24.44 dB en ω = √20. Abajo, la fase exacta y la asintótica, de 90° a −90°, cruzando 0° en ω = √20.](img/cap14/grafica-bode-ejemplo-14-3.png)

*Verificación.*
Una fuente de transferencia `s_xfer` de ngspice con numerador $[200,\ 0]$ y denominador $[1,\ 12,\ 20]$, barrida con 20 000 puntos por década, da un máximo de 24.437 dB y la fase nula en $\omega = 4.4721$ rad/s.

??? example "Código del ejemplo 14.3"

    === "Python"

        ```python title="ejemplo_14_3.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_3.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_3.m"
        ```

#### Problema de práctica 14.3: un polo en el origen, un cero y un polo

Se piden los diagramas de Bode de $\mathbf{H}(\omega) = 5(j\omega + 2)/\big(j\omega(j\omega + 10)\big)$ (p. 625).
Respuesta del libro: los diagramas de la figura 14.14.
No hay circuito: se parte de la función de transferencia.

*Planteo.*
Se lleva $\mathbf{H}$ a la forma estándar, sacando factor común 2 del cero y 10 del polo, y se suman las asíntotas de cada factor, como en el ejemplo 14.3.

*Ecuaciones.*

$$
\mathbf{H}(\omega) = \frac{5 \cdot 2\,(1 + j\omega/2)}{10\,j\omega\,(1 + j\omega/10)} = \frac{1 + j\omega/2}{j\omega\,(1 + j\omega/10)}
$$

*Solución.*
La constante es $K = 1$ (0 dB).
El polo en el origen da una recta de $-20$ dB/década que pasa por 0 dB en $\omega = 1$; el cero con esquina en 2 rad/s suma $+20$ dB/década y el polo con esquina en 10 rad/s resta otros 20.
La asíntota de magnitud vale 20 dB en $\omega = 0.1$, baja hasta $-6.02$ dB en $\omega = 2$, queda plana hasta 10 y baja de nuevo con $-20$ dB/década: $-26.02$ dB en $\omega = 100$.
La fase parte de $-90^\circ$ (el polo en el origen); el cero suma 45° por década entre 0.2 y 20 rad/s y el polo resta 45° por década entre 1 y 100 rad/s, de modo que la asíntota sube hasta $-58.55^\circ$ en $\omega = 1$, queda constante hasta 20 y vuelve a $-90^\circ$ en $\omega = 100$.

*Verificación.*
La magnitud exacta en $\omega = 1$ es $20\log_{10}|5(2 + j)/(j(10 + j))| = 0.926$ dB, contra 0 dB de la asíntota: el cero, a una octava, suma $20\log_{10}|1 + j0.5| = 0.969$ dB, y el polo, a una década, resta 0.043 dB.
En $\omega = 100$ la exacta es $-26.06$ dB, contra $-26.02$ dB.
Los extremos de la fase: con $\omega \to 0$ y con $\omega \to \infty$, $\mathbf{H}$ se comporta como $1/j\omega$ y como $5/j\omega$, las dos con $-90^\circ$; la fase exacta vale $-69.15^\circ$ en $\omega = 1$ y $-56.31^\circ$ en $\omega = 2$ y en 10.

??? example "Código del problema de práctica 14.3"

    === "Python"

        ```python title="problema_de_practica_14_3.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_3.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_3.m"
        ```

Los tres ejemplos que siguen no tienen circuito: parten de una función de transferencia (14.4 y 14.5) o de un diagrama de Bode (14.6), y lo que se muestra es la gráfica del libro.

### Ejemplo 14.4 del libro: un polo en el origen, un polo doble y un cero

Se piden los diagramas de Bode de $\mathbf{H}(\omega) = (j\omega + 10)/\big[j\omega(j\omega + 5)^2\big]$ (p. 625).

*Planteo.*
La función tiene un polo en el origen, un polo doble con esquina en 5 rad/s y un cero simple con esquina en 10 rad/s.
Se aplica el procedimiento de la sección: forma estándar, asíntota de baja frecuencia y cambios de pendiente en las dos esquinas.

*Ecuaciones.*
Se divide el numerador por 10 y el denominador por $5^2 = 25$; la constante es $K = 10/25 = 0.4$:

$$
\mathbf{H}(\omega) = \frac{0.4\,(1 + j\omega/10)}{j\omega\,(1 + j\omega/5)^2}
$$

$$
H_{\text{dB}} = 20\log_{10}0.4 + 20\log_{10}\left|1 + \frac{j\omega}{10}\right| - 20\log_{10}\omega - 40\log_{10}\left|1 + \frac{j\omega}{5}\right|
$$

$$
\phi = \tan^{-1}\frac{\omega}{10} - 90^\circ - 2\tan^{-1}\frac{\omega}{5}
$$

*Solución.*
La magnitud asintótica tiene tres tramos:

- Por debajo de 5 rad/s sólo actúan la constante y el polo en el origen: $0.4/\omega$, una recta de $-20$ dB/década que vale $20\log_{10}0.4 = -7.96$ dB en $\omega = 1$ y llega a $-7.96 - 20\log_{10}5 = -21.94$ dB en la primera esquina.
- Entre 5 y 10 rad/s el polo doble resta 40 dB/década y la pendiente es de $-60$ dB/década; la asíntota es $10/\omega^3$ y vale $-40.00$ dB en $\omega = 10$.
- Por encima de 10 rad/s el cero devuelve 20 dB/década y la pendiente queda en $-40$ dB/década; la asíntota es $1/\omega^2$ y vale $-80$ dB en $\omega = 100$.

La fase asintótica parte de $-90^\circ$, por el polo en el origen.
El polo doble aporta una rampa de $-90^\circ$ por década entre 0.5 y 50 rad/s, y el cero, una de $+45^\circ$ por década entre 1 y 100 rad/s; sumadas, la pendiente es de $-90^\circ$ por década entre 0.5 y 1, de $-45^\circ$ por década entre 1 y 50 y de $+45^\circ$ por década entre 50 y 100, donde termina en $-180^\circ$.

| $\omega$ (rad/s) | 0.1 | 1 | 5 | 10 | 100 |
|:--|--:|--:|--:|--:|--:|
| Asíntota (dB) | 12.04 | −7.96 | −21.94 | −40.00 | −80.00 |
| Valor exacto (dB) | 12.04 | −8.26 | −26.99 | −38.93 | −79.98 |
| Fase exacta | −91.72° | −106.91° | −153.43° | −171.87° | −179.99° |

Las diferencias en las esquinas se explican con las correcciones de cada factor.
En $\omega = 5$ la curva exacta está 5.05 dB debajo de la asíntota: 6.02 dB del polo doble (dos veces 3.01) menos 0.97 dB del cero, que está a una octava.
En $\omega = 10$ está 1.07 dB arriba: 3.01 dB del cero menos $2 \times 0.97$ dB del polo doble.
La asíntota de fase baja hasta $-193.5^\circ$ en $\omega = 50$, mientras que la fase exacta nunca pasa de $-180^\circ$ (allí vale $-179.89^\circ$): es el mayor error de las rectas de fase en este ejemplo.

![Figura 14.15: diagramas de Bode asintóticos del ejemplo 14.4, entre ω = 0.1 y 100. a) Magnitud: en líneas punteadas, los términos 20 log 0.4 (recta horizontal en −8 dB), −20 log|jω| (−20 dB/década por ω = 1), 20 log|1 + jω/10| y −40 log|1 + jω/5|; en línea continua, la suma, con −20 dB/década hasta ω = 5, −60 dB/década entre 5 y 10 y −40 dB/década después. b) Fase: en punteadas, tan⁻¹(ω/10), −90° y −2 tan⁻¹(ω/5); en continua, la suma, que parte de −90°, baja con −90°/década desde 0.5, sigue con −45°/década y vuelve a subir con 45°/década hasta −180°.](img/cap14/fig-14-15.png)

*Verificación.*
Los dos extremos se obtienen sin la forma estándar, conservando en cada factor sólo el término dominante.
A frecuencias altas, $\mathbf{H} \to j\omega/\big[j\omega\,(j\omega)^2\big] = -1/\omega^2$: módulo $1/\omega^2$ ($-80$ dB en $\omega = 100$) y fase de $-180^\circ$.
A frecuencias bajas, $\mathbf{H} \to 10/(25\,j\omega) = 0.4/j\omega$: 12.04 dB en $\omega = 0.1$ y fase de $-90^\circ$.
En la primera esquina, con números complejos: $\mathbf{H}(5) = (10 + j5)/\big[j5\,(5 + j5)^2\big] = 11.180\angle 26.57^\circ/(5\angle 90^\circ \cdot 50\angle 90^\circ) = 0.04472\angle{-153.43^\circ}$, es decir $-26.99$ dB.

??? example "Código del ejemplo 14.4"

    === "Python"

        ```python title="ejemplo_14_4.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_4.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_4.m"
        ```

#### Problema de práctica 14.4: un cero en el origen y un polo doble

Se piden los diagramas de Bode de $\mathbf{H}(\omega) = 50j\omega/\big((j\omega + 4)(j\omega + 10)^2\big)$ (p. 626).
Respuesta del libro: los diagramas de la figura 14.16.
No hay circuito: se parte de la función de transferencia.

*Planteo.*
Se saca factor común 4 del polo simple y $10^2$ del doble, y se suman las asíntotas de la constante, del cero en el origen, del polo simple y del polo doble.

*Ecuaciones.*

$$
\mathbf{H}(\omega) = \frac{50\,j\omega}{4 \cdot 100\,(1 + j\omega/4)(1 + j\omega/10)^2} = \frac{0.125\,j\omega}{(1 + j\omega/4)(1 + j\omega/10)^2}
$$

*Solución.*
La constante vale $20\log_{10}0.125 = -18.06$ dB.
El cero en el origen da $+20$ dB/década desde el comienzo: $-38.06$ dB en $\omega = 0.1$ y $-6.02$ dB en la esquina de 4 rad/s; el polo simple anula la pendiente entre 4 y 10 rad/s, y el polo doble la lleva a $-40$ dB/década desde 10 rad/s: $-46.02$ dB en $\omega = 100$.
La fase parte de $+90^\circ$ (el cero en el origen); el polo simple resta 90° y el doble 180°, de modo que termina en $-180^\circ$.

*Verificación.*
En la esquina de 4 rad/s la asíntota vale $20\log_{10}(4 \cdot 0.125) = -6.02$ dB y la magnitud exacta $-10.32$ dB: el polo simple resta sus 3.01 dB y el doble, una octava y un poco antes de su esquina, $20\log_{10}|1 + j0.4|^2 = 1.29$ dB.
En $\omega = 100$ la exacta es $-46.11$ dB, contra $-46.02$ dB de la asíntota.
Los extremos de la fase: con $\omega \to 0$, $\mathbf{H} \to 0.125\,j\omega$ (90°), y con $\omega \to \infty$, $\mathbf{H} \to 50/(j\omega)^2$ ($-180^\circ$); la fase exacta en $\omega = 10$ es $-68.20^\circ$.

??? example "Código del problema de práctica 14.4"

    === "Python"

        ```python title="problema_de_practica_14_4.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_4.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_4.m"
        ```

### Ejemplo 14.5 del libro: un «polo cuadrático» con $\zeta = 3$

Se piden los diagramas de Bode de $\mathbf{H}(s) = (s + 1)/(s^2 + 60s + 100)$ (p. 626).

*Planteo.*
La función tiene un cero simple con esquina en 1 rad/s y un denominador de segundo grado.
Al llevarlo a la forma estándar se identifican $\omega_n$ y $\zeta$, y el valor de $\zeta$ indica si el factor es un par de polos complejos ($\zeta < 1$) o dos polos reales ($\zeta > 1$).

*Ecuaciones.*
Se divide el numerador y el denominador por 100:

$$
\mathbf{H}(\omega) = \frac{0.01\,(1 + j\omega)}{1 + j0.6\,\omega + (j\omega/10)^2}
$$

Comparando con (14.15), $\omega_n = 10$ rad/s y $2\zeta/\omega_n = 0.6$, es decir $2\zeta\omega_n = 60$ y $\zeta = 3$.
Como $\zeta > 1$, el «polo cuadrático» son en realidad dos polos reales, las raíces de $s^2 + 60s + 100$: $s = -30 \pm \sqrt{800}$, es decir $s = -1.716$ y $s = -58.28$ (su suma es $-60$ y su producto, 100).

$$
H_{\text{dB}} = -40 + 20\log_{10}|1 + j\omega| - 20\log_{10}\left|1 + j0.6\,\omega - \frac{\omega^2}{100}\right|,
\qquad
\phi = \tan^{-1}\omega - \tan^{-1}\frac{0.6\,\omega}{1 - \omega^2/100}
$$

*Solución.*
El libro dibuja el factor de segundo grado como un polo doble en $\omega_n = 10$ rad/s.
Con esa aproximación la magnitud es plana en $-40$ dB hasta 1 rad/s, sube 20 dB/década por el cero hasta $-20$ dB en $\omega = 10$, y desde ahí baja 20 dB/década ($+20$ del cero y $-40$ del polo doble) hasta $-40$ dB en $\omega = 100$.
La fase asintótica sube a 45° en $\omega = 1$, vuelve a 0° en 10 y llega a $-90^\circ$ en 100.
El libro controla el resultado con $\zeta = 0$, es decir con $(s + 1)/(s^2 + 100)$, en tres frecuencias; la tabla agrega los valores exactos.

| $\omega$ (rad/s) | 1 | 10 | 100 |
|:--|--:|--:|--:|
| Asíntota del libro (dB) | −40 | −20 | −40 |
| Cálculo del libro con $\zeta = 0$ (dB) | −36.90 | infinito | −39.91 |
| Valor exacto (dB) | −38.26 | −35.52 | −41.27 |
| Fase exacta | 13.78° | −5.71° | −59.35° |

La asíntota de polo doble en 10 es una aproximación deficiente.
Por eso el valor exacto en $\omega = 10$ ($-35.52$ dB) está lejos de la asíntota, 15.5 dB más abajo, mientras que en $\omega = 1$ y $\omega = 100$ los cálculos del libro con $\zeta = 0$ ($-36.90$ dB y $-39.91$ dB) se parecen a las exactas ($-38.26$ dB y $-41.27$ dB).
La fase exacta también se aparta: 13.78° en $\omega = 1$, donde la asíntota indica 45°.

![Figura 14.17: diagramas de Bode asintóticos del ejemplo 14.5, entre ω = 0.1 y 100. Magnitud (primer panel): la constante −20 log 100 da −40 dB; el cero 20 log|1 + jω| sube 20 dB/década desde ω = 1 y el polo cuadrático baja 40 dB/década desde ω = 10, de modo que la suma sube de −40 dB a −20 dB entre 1 y 10 y después baja con −20 dB/década. Fase (segundo panel): tan⁻¹ ω sube hasta 90° y el término del polo cuadrático baja hasta −180°; la suma sube a 45° en ω = 1, vuelve a 0° en 10 y llega a −90° en 100.](img/cap14/fig-14-17.png)

*Verificación.*
Por otro camino, se traza el diagrama con los dos polos reales, que es la forma estándar correcta cuando $\zeta > 1$:

$$
\mathbf{H}(\omega) = \frac{0.01\,(1 + j\omega)}{(1 + j\omega/1.716)(1 + j\omega/58.28)}
$$

Las esquinas son 1, 1.716 y 58.28 rad/s.
La asíntota es plana en $-40$ dB hasta 1 rad/s, sube 20 dB/década hasta $-40 + 20\log_{10}1.716 = -35.31$ dB en la esquina del primer polo, queda plana hasta 58.28 rad/s y baja después 20 dB/década, hasta $-40.00$ dB en $\omega = 100$.
En $\omega = 10$ esta asíntota difiere sólo 0.21 dB del valor exacto, contra los 15.5 dB de la asíntota de polo doble; en los dos extremos las dos coinciden.

??? example "Código del ejemplo 14.5"

    === "Python"

        ```python title="ejemplo_14_5.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_5.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_5.m"
        ```

!!! warning "Errata del libro"
    Figura 14.17, p. 627, rotula los dos paneles con b); el primero debe decir a), porque el pie de la figura llama a) al diagrama de magnitud y b) al de fase.

!!! warning "Errata del libro"
    Ejemplo 14.5, p. 628, dice $H_{\text{dB}} = 20\log_{10}100 - 20\log_{10}9900 = 39.91$ dB; debe decir $-39.91$ dB, porque $20\log_{10}100 = 40$ y $20\log_{10}9900 = 79.91$.

!!! warning "Errata del libro"
    Ejemplo 14.5, p. 628, dice «puesto que $\zeta = 6$»; debe decir $\zeta = 3$, porque en $s^2 + 60s + 100$ el término lineal es $2\zeta\omega_n = 60$, con $\omega_n = 10$.

#### Problema de práctica 14.5: un polo en el origen y un factor cuadrático con $\zeta = 2$

Se piden los diagramas de Bode de $\mathbf{H}(s) = 10/\big(s(s^2 + 80s + 400)\big)$ (p. 628).
Respuesta del libro: los diagramas de la figura 14.18, con $-32$ dB en $\omega = 1$, $-20$ dB/década hasta $\omega = 20$ y $-60$ dB/década después.
No hay circuito: se parte de la función de transferencia.

*Planteo.*
Se escribe el factor cuadrático en la forma estándar $1 + 2\zeta(j\omega/\omega_n) + (j\omega/\omega_n)^2$, como en el ejemplo 14.5, y se suman las asíntotas.

*Ecuaciones.*

$$
\mathbf{H}(\omega) = \frac{10}{400\,j\omega\,\big(1 + j0.2\,\omega + (j\omega)^2/400\big)},
\qquad
\omega_n = \sqrt{400} = 20\ \text{rad/s},
\qquad
2\zeta\omega_n = 80
$$

*Solución.*
$K = 10/400 = 0.025$, es decir $-32.04$ dB, y $\zeta = 80/40 = 2$.
La asíntota de magnitud es la recta de $-20$ dB/década del polo en el origen, que pasa por $-32.04$ dB en $\omega = 1$ y llega a $-32.04 - 20\log_{10}20 = -58.06$ dB en $\omega_n$; desde ahí el factor cuadrático suma $-40$ dB/década y la pendiente es de $-60$ dB/década: $-118.06$ dB en $\omega = 200$.
La fase parte de $-90^\circ$; el factor cuadrático resta 180° entre $\omega_n/10 = 2$ y $10\,\omega_n = 200$ rad/s, de modo que termina en $-270^\circ$.
Con $\zeta = 2 > 1$ el factor cuadrático es en realidad un par de polos reales, en $s = -40 \pm \sqrt{1200} = -5.359$ y $-74.641$.

*Verificación.*
En $\omega = 1$ la magnitud exacta es $-32.19$ dB, contra $-32.04$ dB de la asíntota.
En $\omega_n = 20$ el factor cuadrático vale $2\zeta\,j = j4$, y la magnitud exacta es $10/(20 \cdot 1600) = 3.125 \times 10^{-4}$, es decir $-70.10$ dB: $20\log_{10}(2\zeta) = 12.04$ dB por debajo de la asíntota, el error que la sección 14.4 asigna a un polo cuadrático en $\omega_n$.
Por eso, con $\zeta = 2$, la asíntota con una sola esquina en 20 rad/s se aparta de la curva más que la de dos polos reales en 5.359 y 74.641 rad/s.
La fase exacta en $\omega_n$ es $-180^\circ$, la de la asíntota en ese punto.

??? example "Código del problema de práctica 14.5"

    === "Python"

        ```python title="problema_de_practica_14_5.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_5.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_5.m"
        ```

### Ejemplo 14.6 del libro: la función de transferencia leída en un diagrama

Se da el diagrama de Bode de magnitud de la figura 14.19 y se pide la función de transferencia $\mathbf{H}(\omega)$ (p. 628).

![Figura 14.19: diagrama de Bode de magnitud dado en el ejemplo 14.6, con ω de 0.1 a 100 en escala logarítmica. Sube con +20 dB/década hasta 40 dB en ω = 1, queda plano en 40 dB entre 1 y 5, baja con −20 dB/década entre 5 y 20 y con −40 dB/década desde 20.](img/cap14/fig-14-19.png)

*Planteo.*
El diagrama se lee de izquierda a derecha, en el orden inverso al del trazado.
La pendiente inicial indica el factor en el origen; el nivel de esa recta, la constante $K$; y cada cambio de pendiente, un polo (si la pendiente baja) o un cero (si sube) con esquina en esa frecuencia, simple si el cambio es de 20 dB/década.

*Ecuaciones.*
La recta inicial sube 20 dB/década: hay un cero en el origen, y la asíntota de baja frecuencia es $20\log_{10}(K\omega)$.
Esa recta vale 40 dB en $\omega = 1$ rad/s, de modo que $20\log_{10}K = 40$ y $K = 10^2 = 100$.
La pendiente baja de $+20$ a 0 en 1 rad/s, de 0 a $-20$ en 5 rad/s y de $-20$ a $-40$ dB/década en 20 rad/s: tres polos simples.

$$
\mathbf{H}(\omega) = \frac{100\,j\omega}{(1 + j\omega)(1 + j\omega/5)(1 + j\omega/20)}
$$

*Solución.*
Al multiplicar cada paréntesis del denominador por su esquina aparece el factor $1 \cdot 5 \cdot 20 = 100$, que pasa al numerador:

$$
\mathbf{H}(s) = \frac{10^4\,s}{(s + 1)(s + 5)(s + 20)},
\qquad
s = j\omega
$$

La recta de $+20$ dB/década desplazada 40 dB revela un cero en el origen con $K = 100$, y cada quiebre hacia abajo, en 1, 5 y 20 rad/s, un polo simple.
Un diagrama de magnitud no distingue el signo de $K$: el libro lo toma positivo.

*Verificación.*
Se traza de nuevo la asíntota del resultado y se compara con la figura: 20 dB en $\omega = 0.1$, 40 dB en 1 y en 5, $40 - 20\log_{10}4 = 27.96$ dB en 20 y $27.96 - 40\log_{10}5 = 0$ dB en $\omega = 100$, donde la figura cruza el eje.
La curva exacta de esa función vale 19.95, 36.81, 36.56, 24.67 y $-0.18$ dB en las mismas frecuencias: como las esquinas de 1 y 5 rad/s están a menos de una década, nunca alcanza la meseta de 40 dB.

??? example "Código del ejemplo 14.6"

    === "Python"

        ```python title="ejemplo_14_6.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_6.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_6.m"
        ```

#### Problema de práctica 14.6: la función de transferencia de un diagrama con un cero y un polo doble

Se pide la función de transferencia $\mathbf{H}(\omega)$ que corresponde al diagrama de Bode de magnitud de la figura 14.20 (p. 629).
Respuesta del libro: $\mathbf{H} = 200(s + 0.5)/\big((s + 1)(s + 10)^2\big)$.

![Figura 14.20 del problema de práctica 14.6: diagrama de Bode de magnitud, con ω de 0.1 a 100 en escala logarítmica. Vale 0 dB hasta ω = 0.5, sube con +20 dB/década hasta ω = 1, queda horizontal hasta ω = 10 y baja con −40 dB/década después.](img/cap14/fig-14-20.png)

*Planteo.*
No hay circuito: la función se lee en el diagrama, como en el ejemplo 14.6.
La recta inicial horizontal no tiene factor en el origen, y su nivel da $K$; cada quiebre es un factor: hacia arriba, un cero; hacia abajo, un polo, y uno doble si la pendiente cambia en 40 dB/década.

*Ecuaciones.*

$$
\mathbf{H} = \frac{K\,(1 + s/0.5)}{(1 + s)(1 + s/10)^2},
\qquad
20\log_{10}K = 0\ \text{dB}
$$

*Solución.*
$K = 1$; el quiebre hacia arriba en 0.5 rad/s es un cero simple, el de 1 rad/s un polo simple que anula esa pendiente, y el de 10 rad/s, con un cambio de $-40$ dB/década, un polo doble.
Multiplicando el numerador y el denominador por $0.5 \cdot 10^2$, $\mathbf{H} = 2 \cdot 100\,(s + 0.5)/\big((s + 1)(s + 10)^2\big) = 200(s + 0.5)/\big((s + 1)(s + 10)^2\big)$, el resultado del libro.
La meseta entre 1 y 10 rad/s está en $20\log_{10}(1/0.5) = 6.02$ dB, una octava de subida a $+20$ dB/década.

*Verificación.*
Los extremos: $\mathbf{H}(0) = 200 \cdot 0.5/(1 \cdot 100) = 1$, los 0 dB de la recta inicial, y para $\omega$ grande $\mathbf{H} \to 200/s^2$, la pendiente de $-40$ dB/década del final.
En $\omega = 100$ la asíntota vale $6.02 - 40 = -33.98$ dB y la función exacta $-34.07$ dB.
En $\omega = 3$, en la meseta, la exacta vale 4.93 dB: las esquinas de 0.5 y 1 rad/s están a una octava y la de 10 rad/s cerca, y la curva no llega a los 6.02 dB de la asíntota.

??? example "Código del problema de práctica 14.6"

    === "Python"

        ```python title="problema_de_practica_14_6.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_6.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_6.m"
        ```

### Ejemplo propio 14.1: el filtro antialiasing de una unidad de medición fasorial

Ejemplo original, con datos supuestos: los valores son razonables para un equipo de medición, pero no corresponden a uno real.

Una **unidad de medición fasorial** (PMU) muestrea las tensiones y las corrientes de una barra y calcula sus fasores, con una referencia de tiempo común a toda la red; los sistemas de monitoreo de área amplia las usan para ver ángulos de barra en tiempo real.
Antes del conversor analógico-digital cada canal pasa por un filtro **antialiasing**: si se muestrea a $f_s$, una componente de frecuencia $f_s - 50$ Hz produce las mismas muestras que una de 50 Hz y se confundiría con la fundamental.
Supóngase un muestreo de 48 muestras por ciclo, $f_s = 2400$ Hz (la frecuencia de Nyquist es $f_s/2 = 1200$ Hz), y un filtro pasabajas **Butterworth** de segundo orden con frecuencia de corte $f_c = 400$ Hz, es decir un polo cuadrático con $\zeta = 1/\sqrt2$:

$$
\mathbf{H}(f) = \frac{1}{1 + j\sqrt2\,(f/f_c) - (f/f_c)^2},
\qquad
H(f) = \frac{1}{\sqrt{1 + (f/f_c)^4}}
$$

La segunda forma muestra por qué el Butterworth se llama de máxima planicie: su módulo no tiene pico y vale exactamente $1/\sqrt2$ ($-3.01$ dB) en $f_c$.

- a) Dibujar el diagrama de Bode y calcular la atenuación en 1200 Hz y en 2350 Hz.
- b) Calcular la ganancia y la fase a 50 Hz, y cuánto cambia la fase entre 49.5 y 50.5 Hz.
- c) Realizar el filtro como un circuito $RLC$ en serie con la salida en el capacitor, con $C = 1\,\mu\text{F}$.

*a) Atenuación.*
La asíntota es 0 dB hasta 400 Hz y $-40$ dB/década después.
En 1200 Hz ($f/f_c = 3$) el módulo exacto es $1/|{-8} + j4.243| = 0.1104$, es decir $-19.14$ dB, contra $-40\log_{10}3 = -19.08$ dB de la asíntota.
En 2350 Hz, la frecuencia que se confundiría con 50 Hz, $f/f_c = 5.875$ y el filtro atenúa 30.76 dB: lo que quede de esa componente aparece en el fasor de 50 Hz con 2.9 % de su amplitud.
Un filtro de primer orden con el mismo corte daría sólo 15.5 dB en 2350 Hz; por eso se usa uno de orden mayor.

*b) La fundamental.*
Con $f/f_c = 0.125$, el denominador es $0.98438 + j0.17678$: la ganancia es 0.99988 ($-0.0011$ dB) y la fase $-10.18^\circ$.
El diagrama asintótico diría «0° por debajo de $f_c/10 = 40$ Hz» y $-8.72^\circ$ en 50 Hz, sobre la recta de $-90^\circ$ por década; el valor exacto es mayor, y en una PMU la diferencia es significativa.
Como referencia, la norma de sincrofasores IEC/IEEE 60255-118-1 admite un error vectorial total del 1 %, que equivale a sólo $0.573^\circ$ de error de fase: un filtro que desfasa 10° tiene que estar compensado en el cálculo.
Además la compensación depende de la frecuencia de la red: entre 49.5 Hz y 50.5 Hz la fase pasa de $-10.08^\circ$ a $-10.28^\circ$, una variación de $0.21^\circ$, más de un tercio del margen de 0.573°.
Que la ganancia a 50 Hz sea prácticamente 1 no basta: en medición fasorial, la fase del filtro cerca de la fundamental es tan importante como su atenuación lejos de ella.

![Gráfica propia: diagramas de Bode del filtro Butterworth de segundo orden con corte en 400 Hz, entre 10 Hz y 10 kHz. Arriba, la magnitud exacta y la asintótica: plana hasta 400 Hz, donde la curva exacta está en −3 dB, y después −40 dB/década; se marcan −19.1 dB en 1200 Hz (Nyquist) y −30.8 dB en 2350 Hz. Abajo, la fase exacta y la asintótica, de 0° a −180°, con −90° en 400 Hz; a 50 Hz la fase exacta es −10.18°.](img/cap14/grafica-bode-antialiasing.png)

*c) Realización.*
El circuito $RLC$ en serie con la salida en $C$ tiene $\mathbf{H} = 1/(1 - \omega^2LC + j\omega RC)$, de la forma (14.15) con $\omega_n = 1/\sqrt{LC}$ y $2\zeta/\omega_n = RC$.
Con $\omega_n = 2\pi \cdot 400 = 2513.3$ rad/s y $C = 1\,\mu\text{F}$:

$$
L = \frac{1}{\omega_n^2C} = 158.31\,\text{mH},
\qquad
R = 2\zeta\sqrt{L/C} = \sqrt2 \cdot 397.89 = 562.70\,\Omega
$$

![Esquema propio: el filtro antialiasing realizado como RLC en serie. Una fuente vi, con el + arriba, alimenta en serie una resistencia R = 562.70 Ω y una bobina L = 158.31 mH; un capacitor C = 1 µF va de ahí a la línea inferior, y la salida vo, + arriba, se toma sobre el capacitor. Al pie: Butterworth de segundo orden, fc = 400 Hz, datos supuestos.](img/cap14/esquema-antialiasing.png)

En un equipo real se usaría un filtro activo con amplificador operacional, que evita el inductor; el problema 14.70 del libro (figura 14.95) analiza uno de esos Butterworth activos de segundo orden.

*Verificación.*
Un barrido `.ac dec 20000 1 10k` en ngspice del circuito de c), con $L = 158.314$ mH y $R = 562.698\,\Omega$, da el punto de $-3.0103$ dB en 400.000 Hz, $-19.138$ dB en 1200 Hz, $-30.764$ dB en 2350 Hz, una ganancia de 0.999878 en 50 Hz y una fase de $-10.181^\circ$ en 50 Hz, $-10.078^\circ$ en 49.5 Hz y $-10.284^\circ$ en 50.5 Hz.
El código del ejemplo calcula lo mismo desde la función de transferencia, sin el circuito.

??? example "Código del ejemplo propio 14.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/propio_14_1.cir"
        ```

    === "Python"

        ```python title="propio_14_1.py"
        --8<-- "src/course/apuntes/cap14/propio_14_1.py"
        ```

    === "Octave"

        ```matlab title="propio_14_1.m"
        --8<-- "src/course/apuntes/cap14/propio_14_1.m"
        ```

*Libro: sección 14.4, ecuaciones (14.12)–(14.21), tablas 14.2 y 14.3, figuras 14.9–14.20, ejemplos 14.3–14.6, pp. 619–629.*

## 14.5 Resonancia en serie

### Reactancias iguales, impedancia resistiva

Cuando un circuito tiene inductores y capacitores, el rasgo más notable de su respuesta en frecuencia es el pico que aparece donde sus reactancias se compensan.
El libro define la **resonancia** como la condición de un circuito $RLC$ en la que la reactancia capacitiva y la inductiva tienen el mismo módulo, de modo que la impedancia resulta puramente resistiva.
Se requieren al menos un inductor y un capacitor; los circuitos resonantes son la base de los filtros selectivos.

![Figura 14.21: circuito resonante en serie. Una fuente Vs = Vm∠θ alimenta en serie una resistencia R, una inductancia jωL y una capacitancia 1/jωC; la corriente es I.](img/cap14/fig-14-21.png)

En el circuito de la figura 14.21, la impedancia de entrada es

$$
\mathbf{Z} = R + j\left(\omega L - \frac{1}{\omega C}\right)
\tag{14.23}
$$

y su parte imaginaria se anula en la **frecuencia resonante**

$$
\omega_0 = \frac{1}{\sqrt{LC}}\ \text{rad/s},
\qquad
f_0 = \frac{1}{2\pi\sqrt{LC}}\ \text{Hz}
\tag{14.26, 14.27}
$$

En resonancia:

1. $\mathbf{Z} = R$: la combinación $LC$ en serie equivale a un cortocircuito, y toda la tensión de la fuente queda sobre $R$.
2. La tensión y la corriente están en fase; el factor de potencia es 1.
3. $|\mathbf{Z}|$ es mínimo, y la corriente $I = V_m/R$ es máxima.
4. Las tensiones del inductor y del capacitor, iguales en módulo y opuestas, pueden ser **mucho mayores** que la de la fuente: $|\mathbf{V}_L| = |\mathbf{V}_C| = QV_m$, con el factor de calidad $Q$ que se define abajo.

La amplitud de la corriente es

$$
I = \frac{V_m}{\sqrt{R^2 + (\omega L - 1/\omega C)^2}}
\tag{14.28}
$$

y la potencia media, $P = \tfrac12 I^2R$, vale $\tfrac12 V_m^2/R$ en resonancia (ecuaciones 14.29 y 14.30).

El punto 4 resulta de la ley de Ohm en cada elemento, con la corriente de resonancia $V_m/R$: $|\mathbf{V}_L| = \omega_0L\,V_m/R$ y $|\mathbf{V}_C| = V_m/(\omega_0CR)$.
Las dos reactancias son iguales en $\omega_0$, de modo que las dos tensiones valen lo mismo, la de la fuente multiplicada por $\omega_0L/R$; como $\mathbf{V}_L$ adelanta 90° a la corriente y $\mathbf{V}_C$ atrasa 90°, se cancelan entre sí y no aparecen en la tensión total.

### Frecuencias de media potencia, ancho de banda y factor de calidad

Las **frecuencias de media potencia** (o de corte) $\omega_1 < \omega_0 < \omega_2$ son aquellas en las que la potencia cae a la mitad, es decir $I = 0.707\,V_m/R$, o $|\mathbf{Z}| = \sqrt2 R$ (ecuación 14.32).
Despejando,

$$
\omega_{1,2} = \mp\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}},
\qquad
\omega_0 = \sqrt{\omega_1\omega_2}
\tag{14.33, 14.34}
$$

$\omega_0$ queda en el medio **geométrico** de $\omega_1$ y $\omega_2$, no en el aritmético: la curva de $I$ es simétrica sólo si se la dibuja contra $\log\omega$.
El **ancho de banda** (de media potencia) es la diferencia

$$
B = \omega_2 - \omega_1 = \frac{R}{L}
\tag{14.35}
$$

El **factor de calidad** mide la agudeza de la resonancia.
Se define como $2\pi$ veces el cociente entre la energía máxima almacenada y la energía disipada en un período, en resonancia (ecuación 14.36); en el $RLC$ en serie, eso da

$$
Q = \frac{\omega_0L}{R} = \frac{1}{\omega_0CR},
\qquad
B = \frac{\omega_0}{Q}
\tag{14.38, 14.39}
$$

Cuanto mayor es $Q$, más **selectivo** es el circuito: responde a una banda más estrecha alrededor de $\omega_0$ y discrimina las demás frecuencias.
Si $Q \ge 10$ el circuito es **de alta $Q$**, y las frecuencias de media potencia quedan prácticamente simétricas:

$$
\omega_1 \simeq \omega_0 - \frac{B}{2},
\qquad
\omega_2 \simeq \omega_0 + \frac{B}{2}
\tag{14.40}
$$

Un circuito resonante queda caracterizado por cinco parámetros relacionados: $\omega_1$, $\omega_2$, $\omega_0$, $B$ y $Q$; con dos de ellos se calculan los demás.
Las fórmulas (14.33), (14.38) y (14.39) valen sólo para el $RLC$ en serie.

### Origen de las fórmulas de media potencia

El libro da (14.33) como resultado de despejar $\omega$ en (14.32); los pasos son los siguientes.
Elevando al cuadrado $|\mathbf{Z}| = \sqrt2R$ queda $R^2 + (\omega L - 1/\omega C)^2 = 2R^2$, es decir

$$
\omega L - \frac{1}{\omega C} = \pm R
$$

En las frecuencias de media potencia la reactancia neta tiene el mismo módulo que la resistencia: es $-R$ en $\omega_1$, donde el circuito es capacitivo y la corriente adelanta 45° a la tensión, y $+R$ en $\omega_2$, donde es inductivo y atrasa 45°.
Multiplicando cada caso por $\omega/L$ resulta una ecuación de segundo grado:

$$
\omega^2 \mp \frac{R}{L}\,\omega - \frac{1}{LC} = 0
\quad\Rightarrow\quad
\omega = \pm\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}}
$$

Cada ecuación tiene además una raíz negativa, que se descarta; el signo superior da $\omega_2$ y el inferior $\omega_1$.
De las dos expresiones se obtienen las otras relaciones sin más cálculo:

- la diferencia es $B = \omega_2 - \omega_1 = 2 \cdot R/2L = R/L$, la ecuación (14.35) con el resultado de (14.39);
- el producto es una diferencia de cuadrados, $\omega_1\omega_2 = (R/2L)^2 + 1/LC - (R/2L)^2 = 1/LC = \omega_0^2$, la ecuación (14.34).

En el ejemplo 14.7, que sigue, la reactancia neta vale $-2.000\,\Omega$ en $\omega_1 = 49\,010.0$ rad/s y $+2.000\,\Omega$ en $\omega_2 = 51\,010.0$ rad/s, con $R = 2\,\Omega$.

### Origen del factor de calidad: energía almacenada y energía disipada

En resonancia la corriente tiene amplitud $I$ y la energía pasa del inductor al capacitor y vuelve, dos veces por período.
La energía del inductor, $\tfrac12Li^2$, es máxima cuando la corriente pasa por su pico, y vale $\tfrac12LI^2$; en ese instante la tensión del capacitor es nula.
Un cuarto de período después la situación se invierte, y la energía máxima del capacitor es la misma: $\tfrac12C(I/\omega_0C)^2 = \tfrac12I^2/(\omega_0^2C) = \tfrac12LI^2$, porque $\omega_0^2 = 1/LC$.
La resistencia disipa la potencia media $\tfrac12I^2R$, y en un período $1/f_0$ la energía $\tfrac12I^2R/f_0$.
Con la definición (14.36),

$$
Q = 2\pi\,\frac{\tfrac12LI^2}{\tfrac12I^2R\,(1/f_0)} = \frac{2\pi f_0L}{R} = \frac{\omega_0L}{R}
\tag{14.37}
$$

y la segunda forma de (14.38) resulta de reemplazar $\omega_0L$ por $1/\omega_0C$.
Con $B = R/L$, el cociente $\omega_0/B$ es $\omega_0L/R$: de ahí $B = \omega_0/Q$, la ecuación (14.39).
El mismo cociente $\omega_0L/R$ es el factor que multiplica a la tensión de la fuente en $|\mathbf{V}_L| = |\mathbf{V}_C| = QV_m$.
Con los datos del ejemplo 14.7 ($L = 1$ mH, $R = 2\,\Omega$, $I = 10$ A y $f_0 = 7957.7$ Hz), la energía almacenada es de 50 mJ y la disipada en un período, de 12.57 mJ: $2\pi \cdot 50/12.57 = 25$.

!!! warning "Dos $Q$ distintas"
    El libro advierte que el factor de calidad $Q$, adimensional, no es la potencia reactiva $Q$ del capítulo 11, que se mide en VAR.
    En estos apuntes la potencia reactiva de un banco se escribe siempre con subíndice, $Q_C$, en Mvar; $Q$ sin subíndice es el factor de calidad.
    Las dos están relacionadas: en un $RLC$ en serie resonante, $Q$ es el cociente entre la potencia reactiva de la bobina (o del capacitor) y la potencia activa de la resistencia, $Q = \tfrac12 I^2\omega_0L / \tfrac12 I^2R$.

!!! warning "Errata del libro"
    Pie de figura, p. 630, dice «Figura 14.2 Circuito resonante en serie»; debe decir «Figura 14.21», porque la figura 14.2 es el circuito $RC$ del ejemplo 14.1 y el texto llama figura 14.21 al circuito $RLC$ en serie.

!!! warning "Errata del libro"
    Ecuación (14.29), p. 631, dice $P(\omega) = \tfrac12 = I^2R$; debe decir $P(\omega) = \tfrac12 I^2R$, porque la potencia media de una corriente de amplitud $I$ en una resistencia es $\tfrac12 I^2R$, como usa la ecuación (14.30).

### Ejemplo 14.7 del libro: un circuito de alta Q

En el circuito $RLC$ en serie de la figura 14.24 del libro (p. 633), $R = 2\,\Omega$, $L = 1$ mH, $C = 0.4\,\mu\text{F}$ y la fuente es $20\sin\omega t$ V.

- a) Obtener $\omega_0$, $\omega_1$ y $\omega_2$.
- b) Obtener $Q$ y $B$.
- c) Obtener la corriente (su amplitud) en $\omega_0$, $\omega_1$ y $\omega_2$.

![Figura 14.24: circuito RLC en serie del ejemplo 14.7. Una fuente de 20 sen ωt, con el + arriba, alimenta en serie una resistencia R y una bobina L, en la rama superior, y un capacitor C, en la rama derecha, que cierra el lazo por abajo.](img/cap14/fig-14-24.png)

*Planteo.*
Es el circuito resonante en serie de la sección 14.5, con todos los elementos dados: se aplican las fórmulas de la resonancia, de las frecuencias de media potencia y del factor de calidad.
La amplitud de la corriente es $V_m/|\mathbf{Z}|$, con $|\mathbf{Z}| = R$ en $\omega_0$ y $\sqrt2\,R$ en $\omega_1$ y $\omega_2$.

*Ecuaciones.*

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
\omega_{1,2} = \mp\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \frac{1}{LC}},
\qquad
B = \frac{R}{L},
\qquad
Q = \frac{\omega_0L}{R}
$$

*Solución.*

*a)*
$\omega_0 = 1/\sqrt{10^{-3} \cdot 0.4 \times 10^{-6}} = 50$ krad/s, es decir $f_0 = 7957.7$ Hz.
Con $R/2L = 1000$ s⁻¹ en (14.33),

$$
\omega_{1,2} = \mp 1000 + \sqrt{1000^2 + 2.5 \times 10^9} = \mp 1000 + 50\,010.0
\quad\Rightarrow\quad
\omega_1 = 49\,010.0,\ \ \omega_2 = 51\,010.0\ \text{rad/s}
$$

El libro redondea a 49 y 51 krad/s; la media geométrica de los valores exactos es 50 000 rad/s, y la aritmética, 50 010.

*b)*
$B = R/L = 2000$ rad/s, y $Q = \omega_0L/R = 50/2 = 25$, o bien $\omega_0/B = 25$.
Como $Q > 10$, la aproximación (14.40) da $\omega_0 \mp B/2 = 49$ y 51 krad/s, con un error de 10 rad/s (0.02 %).

*c)*
En $\omega_0$ la corriente es $20/2 = 10$ A, y en $\omega_1$ y $\omega_2$, $10/\sqrt2 = 7.071$ A.

*Más allá del libro.*
En resonancia, cada elemento reactivo soporta $QV_m = 25 \cdot 20 = 500$ V, veinticinco veces la tensión de la fuente.
Ese es el máximo de la corriente, no exactamente el de la tensión del capacitor: $|\mathbf{V}_C| = I/\omega C$ crece levemente al bajar $\omega$, y su máximo, 500.1 V, está en $\omega_0\sqrt{1 - 1/2Q^2} = 49\,980$ rad/s (7954.6 Hz), apenas por debajo de $\omega_0$.

![Gráfica propia: amplitud de la corriente de un RLC en serie con L = 1 mH y C = 0.4 µF, entre 44 y 56 krad/s, para R = 1, 2 y 5 Ω (Q = 50, 25 y 10), con la tensión de la fuente elegida en cada caso para que el pico sea 10 A. Las tres curvas tienen el máximo en ω0 = 50 krad/s; la de Q = 25, la del ejemplo 14.7, cruza 7.07 A en ω1 = 49.01 y ω2 = 51.01 krad/s; la de Q = 50 es más angosta y la de Q = 10 más ancha.](img/cap14/grafica-resonancia-serie.png)

*Verificación.*
Las dos expresiones del ancho de banda concuerdan: $\omega_2 - \omega_1 = 51\,010.0 - 49\,010.0 = 2000$ rad/s, igual a $R/L$ y a $\omega_0/Q$, y $\sqrt{\omega_1\omega_2} = 50\,000$ rad/s es $\omega_0$.
Un barrido `.ac lin` de ngspice entre 7 y 9 kHz da 10.000 A en $f_0$ y los cruces de 7.071 A en 7800.184 y 8118.493 Hz (49 010.0 y 51 010.0 rad/s).

??? example "Código del ejemplo 14.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_7.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_7.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_7.m"
        ```

#### Problema de práctica 14.7: un $RLC$ en serie con $Q = 50$

Un circuito $RLC$ en serie tiene $R = 4\,\Omega$ y $L = 25$ mH; se piden a) el $C$ que da un factor de calidad de 50, b) $\omega_1$, $\omega_2$ y $B$, y c) la potencia promedio en $\omega_0$, $\omega_1$ y $\omega_2$, con $V_m = 100$ V (p. 634).
Respuesta del libro: a) 0.625 µF; b) 7920 rad/s, 8080 rad/s y 160 rad/s; c) 1.25 kW, 0.625 kW y 0.625 kW.

![Figura 14.21 con los valores del problema de práctica 14.7: la fuente Vs de 100 V de pico alimenta en serie una resistencia R = 4 Ω, una bobina L = 25 mH y un capacitor C = 0.625 µF; la corriente es I.](img/cap14/fig-14-21.png)

*Planteo.*
Es el circuito resonante en serie de la figura 14.21, con $C$ como incógnita.
El factor de calidad $Q = \omega_0L/R$ da $\omega_0$, y $\omega_0 = 1/\sqrt{LC}$ da $C$; después se aplican las fórmulas (14.33) y (14.39) de las frecuencias de media potencia y del ancho de banda.

*Ecuaciones.*

$$
\omega_0 = \frac{QR}{L},
\qquad
C = \frac{1}{\omega_0^2L},
\qquad
\omega_{1,2} = \mp\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \omega_0^2},
\qquad
B = \frac{R}{L}
$$

$$
P(\omega_0) = \frac{V_m^2}{2R},
\qquad
P(\omega_1) = P(\omega_2) = \frac{V_m^2}{4R}
$$

*Solución.*
a) $\omega_0 = 50 \cdot 4/0.025 = 8000$ rad/s y $C = 1/(8000^2 \cdot 0.025) = 0.625\,\mu\text{F}$.
b) $R/2L = 80$ s⁻¹, $\sqrt{80^2 + 8000^2} = 8000.40$ rad/s, de modo que $\omega_1 = 7920.40$ rad/s y $\omega_2 = 8080.40$ rad/s; $B = 4/0.025 = 160$ rad/s (el libro redondea a 7920 y 8080 rad/s).
c) En la resonancia la impedancia es $R$ y la corriente $I_m = 100/4 = 25$ A, de modo que $P = \tfrac{1}{2}I_m^2R = 1250$ W = 1.25 kW; en $\omega_1$ y $\omega_2$, $|\mathbf{Z}| = \sqrt2\,R$, la corriente es $25/\sqrt2 = 17.68$ A y la potencia, la mitad: 0.625 kW.

*Verificación.*
Las fórmulas independientes concuerdan: $B = \omega_0/Q = 8000/50 = 160$ rad/s, igual a $\omega_2 - \omega_1$, y $\sqrt{\omega_1\omega_2} = \sqrt{7920.40 \cdot 8080.40} = 8000$ rad/s, igual a $\omega_0$.
En $\omega_1$ la reactancia neta es $\omega_1L - 1/\omega_1C = 198.01 - 202.01 = -4.00\,\Omega$, igual en módulo a $R$, como corresponde a la media potencia.
En ngspice, con el capacitor de 0.625 µF y un barrido lineal, la corriente vale 17.678 A en 7920.40 y 8080.40 rad/s, y la potencia en $\omega_0$ es 1250.0 W.

??? example "Código del problema de práctica 14.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_7.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_7.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_7.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_7.m"
        ```

*Libro: sección 14.5, ecuaciones (14.22)–(14.40), figuras 14.21–14.24, ejemplo 14.7, pp. 629–634.*

## 14.6 Resonancia en paralelo

### El dual del circuito en serie

![Figura 14.25: circuito resonante en paralelo. Una fuente de corriente I = Im∠θ alimenta en paralelo una resistencia R, una inductancia jωL y una capacitancia 1/jωC; la tensión común es V.](img/cap14/fig-14-25.png)

Los circuitos de las figuras 14.25 y 14.21 son duales: la admitancia

$$
\mathbf{Y} = \frac1R + j\left(\omega C - \frac{1}{\omega L}\right)
\tag{14.42}
$$

tiene la misma forma que (14.23) con $R \to 1/R$, $L \to C$ y $C \to L$.
La parte imaginaria se anula en la misma frecuencia, $\omega_0 = 1/\sqrt{LC}$ (ecuación 14.44).
Ahora es la **tensión** $|\mathbf{V}| = I_m/|\mathbf{Y}|$ la que tiene el pico, $I_mR$ en $\omega_0$: la combinación $LC$ en paralelo equivale a un circuito abierto y toda la corriente de la fuente pasa por $R$, mientras que las corrientes del inductor y del capacitor valen $QI_m$, y pueden ser mucho mayores que la de la fuente.
Con la dualidad,

$$
B = \omega_2 - \omega_1 = \frac{1}{RC},
\qquad
Q = \frac{\omega_0}{B} = \omega_0RC = \frac{R}{\omega_0L}
\tag{14.46, 14.47}
$$

$$
\omega_{1,2} = \omega_0\sqrt{1 + \left(\frac{1}{2Q}\right)^2} \mp \frac{\omega_0}{2Q}
\tag{14.48}
$$

y para $Q \ge 10$ vuelve a valer $\omega_{1,2} \simeq \omega_0 \mp B/2$ (ecuación 14.49).
La expresión (14.48) vale también para el circuito en serie, con su propio $Q$.
En el $RLC$ en paralelo el factor de calidad **crece** con $R$: una resistencia en paralelo grande casi no consume corriente y deja oscilar la energía entre $L$ y $C$.

### De la dualidad a las fórmulas

La dualidad permite escribir los resultados del circuito en paralelo sin repetir las deducciones de la sección 14.5.
En el circuito en serie la fuente es de tensión y se suman impedancias; en el paralelo la fuente es de corriente y se suman admitancias.
Todo resultado del primero vale para el segundo si se intercambian tensión y corriente, impedancia y admitancia, y se reemplaza $R$ por $1/R$, $L$ por $C$ y $C$ por $L$:

| En serie | En paralelo |
|:--|:--|
| $\lvert\mathbf{Z}\rvert = \sqrt2R$ en $\omega_1$ y $\omega_2$ | $\lvert\mathbf{Y}\rvert = \sqrt2/R$ en $\omega_1$ y $\omega_2$ |
| $R/2L$ | $1/2RC$ |
| $B = R/L$ | $B = 1/RC$ |
| $Q = \omega_0L/R$ | $Q = \omega_0CR$ |
| $\lvert\mathbf{V}_L\rvert = \lvert\mathbf{V}_C\rvert = QV_m$ | $\lvert\mathbf{I}_C\rvert = \lvert\mathbf{I}_L\rvert = QI_m$ |

Aplicada a (14.33), la sustitución da las frecuencias de media potencia del circuito en paralelo:

$$
\omega_{1,2} = \mp\frac{1}{2RC} + \sqrt{\left(\frac{1}{2RC}\right)^2 + \frac{1}{LC}}
\tag{14.45}
$$

La forma (14.48) se obtiene de ésta con dos reemplazos: $1/2RC = B/2 = \omega_0/2Q$ y $1/LC = \omega_0^2$; al sacar $\omega_0$ de la raíz queda $\omega_0\sqrt{1 + (1/2Q)^2}$.
Esa raíz mide el error de la aproximación de alta $Q$: con $Q = 10$ vale 1.00125, de modo que tomar $\omega_0 \mp B/2$ desplaza las dos frecuencias en 0.125 % de $\omega_0$, y con $Q$ mayor el error decrece con $1/Q^2$.

La amplificación de corriente resulta, como en serie, de la ley de Ohm: en $\omega_0$ la tensión es $I_mR$, y la corriente del inductor, $I_mR/\omega_0L = QI_m$; la del capacitor, $\omega_0C\,I_mR = QI_m$.
Las dos son opuestas y se cancelan en el nodo, por lo que la fuente sólo entrega la corriente de $R$.

La tabla 14.4 del libro resume los dos circuitos:

| Característica | Circuito en serie | Circuito en paralelo |
|:--|:--|:--|
| Frecuencia resonante $\omega_0$ | $1/\sqrt{LC}$ | $1/\sqrt{LC}$ |
| Factor de calidad $Q$ | $\omega_0L/R$ o $1/\omega_0RC$ | $R/\omega_0L$ o $\omega_0RC$ |
| Ancho de banda $B$ | $\omega_0/Q = R/L$ | $\omega_0/Q = 1/RC$ |
| En resonancia | $\lvert\mathbf{Z}\rvert$ mínima, $= R$ | $\lvert\mathbf{Z}\rvert$ máxima, $= R$ |
| Lo que se amplifica | $V_L = V_C = QV_m$ | $I_L = I_C = QI_m$ |

!!! warning "Errata del libro"
    Pie de la figura 14.26, p. 634, dice «La amplitud de corriente … para el circuito resonante en serie de la figura 14.25»; debe decir la amplitud de la tensión $|\mathbf{V}|$ del circuito resonante en paralelo, porque el eje vertical está marcado en $I_mR$ y $0.707\,I_mR$ y el texto dice que esa figura dibuja $|\mathbf{V}|$.

### Ejemplo 14.8 del libro: un circuito en paralelo de alta $Q$

En el circuito $RLC$ en paralelo de la figura 14.27, $R = 8$ kΩ, $L = 0.2$ mH y $C = 8\,\mu\text{F}$, y la fuente es $10\sin\omega t$ V (p. 636).

- a) Obtener $\omega_0$, $Q$ y $B$.
- b) Obtener $\omega_1$ y $\omega_2$.
- c) Obtener la potencia disipada en $\omega_0$, $\omega_1$ y $\omega_2$.

![Figura 14.27: circuito RLC en paralelo del ejemplo 14.8. Una fuente de tensión de 10 sen ωt, con el + arriba, entrega la corriente io hacia la derecha a tres ramas en paralelo: la resistencia R, la bobina L y el capacitor C.](img/cap14/fig-14-27.png)

*Planteo.*
Los incisos a) y b) usan las fórmulas del circuito en paralelo, (14.44) a (14.47), y, si $Q$ resulta alto, la aproximación (14.49).
Para c) hay que observar qué fuente tiene la figura: una fuente de **tensión** conectada directamente sobre los tres elementos fija la tensión de $R$ a cualquier frecuencia.

*Ecuaciones.*

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = \frac{R}{\omega_0L},
\qquad
B = \frac{\omega_0}{Q} = \frac{1}{RC},
\qquad
P = \frac{V_R^2}{2R}
$$

*Solución.*

- a) $\omega_0 = 1/\sqrt{0.2 \times 10^{-3} \cdot 8 \times 10^{-6}} = 1/\sqrt{1.6 \times 10^{-9}} = 25$ krad/s. En esa frecuencia las dos reactancias valen $\omega_0L = 1/\omega_0C = 5\,\Omega$, de modo que $Q = 8000/5 = 1600$ y $B = 25\,000/1600 = 15.625$ rad/s, que coincide con $1/RC$.
- b) Con $Q$ tan alto, $\omega_{1,2} \simeq 25\,000 \mp 7.8125$, es decir $24\,992$ y $25\,008$ rad/s. La fórmula exacta (14.45) da $24\,992.1887$ y $25\,007.8137$ rad/s: la aproximación se aparta 0.0012 rad/s.
- c) La tensión de $R$ es la de la fuente, de amplitud 10 V: $P = 10^2/(2 \cdot 8000) = 6.25$ mW en $\omega_0$, y también en $\omega_1$ y $\omega_2$.

En la figura 14.27 la fuente $10\sin\omega t$ V es de tensión y está aplicada directamente sobre $R$, así que la potencia en $R$ es $V_m^2/2R = 6.25$ mW a cualquier frecuencia; la caída a la mitad, 3.125 mW en $\omega_1$ y $\omega_2$, es la del circuito de la figura 14.25, alimentado con una fuente de corriente de $I_m = 10/8000 = 1.25$ mA.

*Verificación.*
En $\omega_0$, con la ley de Ohm en cada rama: la resistencia toma $10/8000 = 1.25$ mA, el inductor $10/5 = 2$ A y el capacitor otros 2 A, opuestos a los del inductor.
Las dos corrientes reactivas se cancelan en el nodo y la fuente entrega sólo 1.25 mA; cada una es $Q$ veces esa corriente, $1600 \times 1.25$ mA $= 2$ A, como indica $|\mathbf{I}_L| = |\mathbf{I}_C| = QI_m$.
En $\omega_1$ y $\omega_2$ la admitancia vale $\sqrt2/R$ con fase de $\mp 45^\circ$.
Con la fuente de tensión, la corriente que entrega sube a 1.768 mA y la potencia de $R$ no cambia; con una fuente de corriente de 1.25 mA, la tensión baja a 7.071 V y la potencia a 3.125 mW.

??? example "Código del ejemplo 14.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_8.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_8.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_8.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 14.8, p. 636, dice que la potencia disipada en $\omega_1$ y $\omega_2$ es $V_m^2/4R = 3.125$ mW; debe decir $V_m^2/2R = 6.25$ mW, porque la fuente de tensión de la figura 14.27 está conectada directamente sobre $R$; los 3.125 mW valen si el circuito se alimenta con una fuente de corriente, como el de la figura 14.25.

#### Problema de práctica 14.8: un $RLC$ en paralelo con $Q = 50$

Un circuito resonante en paralelo tiene $R = 100$ kΩ, $L = 20$ mH y $C = 5$ nF; se piden $\omega_0$, $\omega_1$, $\omega_2$, $Q$ y $B$ (p. 636).
Respuesta del libro: 100 krad/s, 99 krad/s, 101 krad/s, 50 y 2 krad/s.

![Figura 14.25 con los valores del problema de práctica 14.8: una fuente de corriente I alimenta en paralelo una resistencia R = 100 kΩ, una bobina L = 20 mH y un capacitor C = 5 nF; la tensión común es V.](img/cap14/fig-14-25.png)

*Planteo.*
Es el circuito resonante en paralelo de la figura 14.25, con las fórmulas de la sección 14.6, duales de las del circuito en serie.

*Ecuaciones.*

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
B = \frac{1}{RC},
\qquad
Q = \omega_0RC,
\qquad
\omega_{1,2} = \mp\frac{1}{2RC} + \sqrt{\left(\frac{1}{2RC}\right)^2 + \frac{1}{LC}}
$$

*Solución.*
$\omega_0 = 1/\sqrt{0.02 \cdot 5 \times 10^{-9}} = 10^5$ rad/s = 100 krad/s; $B = 1/(10^5 \cdot 5 \times 10^{-9}) = 2000$ rad/s = 2 krad/s; $Q = 10^5 \cdot 10^5 \cdot 5 \times 10^{-9} = 50$.
Con $1/2RC = 1000$ s⁻¹, $\sqrt{1000^2 + 10^{10}} = 100\,005$ rad/s, y $\omega_1 = 99.005$ krad/s, $\omega_2 = 101.005$ krad/s; con $Q = 50$ la aproximación $\omega_0 \mp B/2 = 99$ y 101 krad/s, la del libro, difiere en 5 rad/s.

*Verificación.*
$B = \omega_0/Q = 2$ krad/s coincide con $\omega_2 - \omega_1$, y $\omega_1\omega_2 = 99\,005 \cdot 101\,005 = 1.0000 \times 10^{10} = \omega_0^2$.
En la resonancia $\omega_0L = 1/\omega_0C = 2$ kΩ: las corrientes de la bobina y del capacitor son 50 veces la de la resistencia ($R/\omega_0L = 50 = Q$), y se cancelan entre sí.
En ngspice, con una fuente de 1 A, la tensión queda en fase con la corriente en 100.000 krad/s y vale $R/\sqrt2$ en 99.005 y 101.005 krad/s.

??? example "Código del problema de práctica 14.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_8.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_8.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_8.m"
        ```

### Resonancia que no está en $1/\sqrt{LC}$

Fuera de los $RLC$ ideales en serie o en paralelo, la frecuencia en la que $\mathbf{Z}$ es real y la del máximo de $|\mathbf{Z}|$ ya no son $1/\sqrt{LC}$, ni coinciden entre sí.
La definición que se mantiene es la de la sección 14.5: la resonancia es la frecuencia en la que la impedancia (o la admitancia) de entrada es real.

### Ejemplo 14.9 del libro: resonancia de un capacitor en paralelo con una rama $R$-$L$

Se pide la frecuencia resonante del circuito de la figura 14.28: una fuente de corriente alimenta en paralelo un capacitor de 0.1 F, una resistencia de 10 Ω y una rama de 2 Ω en serie con 2 H (p. 637).

![Figura 14.28: circuito del ejemplo 14.9. Una fuente de corriente Im cos ωt, con la flecha hacia arriba, alimenta tres ramas en paralelo: un capacitor de 0.1 F, una resistencia de 10 Ω y una rama con una bobina de 2 H en serie con una resistencia de 2 Ω.](img/cap14/fig-14-28.png)

*Planteo.*
Las tres ramas están en paralelo, de modo que se suman sus admitancias, y la resonancia es la frecuencia en la que la parte imaginaria de la suma se anula.
La única admitancia que hay que separar en parte real e imaginaria es la de la rama $R$-$L$, multiplicando por el conjugado del denominador.

*Ecuaciones.*

$$
\mathbf{Y} = j0.1\,\omega + \frac{1}{10} + \frac{1}{2 + j2\omega}
= 0.1 + \frac{2}{4 + 4\omega^2} + j\left(0.1\,\omega - \frac{2\omega}{4 + 4\omega^2}\right)
$$

*Solución.*
Anulando la parte imaginaria de la admitancia, $0.1\,\omega - 2\omega/(4 + 4\omega^2) = 0$, y descartando $\omega = 0$, queda $0.1\,(4 + 4\omega^2) = 2$, es decir $\omega^2 = 4$: resulta $\omega_0 = 2$ rad/s, mientras que $1/\sqrt{LC} = 2.236$ rad/s; en $\omega_0$ la impedancia es de 5 Ω.
Ese valor es el inverso de la parte real de la admitancia, $0.1 + 2/20 = 0.2$ S.
La resistencia de 10 Ω no interviene en la condición de resonancia, porque su admitancia es real; la que desplaza la frecuencia es la de 2 Ω en serie con la bobina.
Con los símbolos $R_s$, $L$ y $C$ para la rama $R$-$L$ y el capacitor, el mismo desarrollo da una fórmula general:

$$
\omega C = \frac{\omega L}{R_s^2 + \omega^2L^2}
\quad\Rightarrow\quad
\omega_0 = \sqrt{\frac{1}{LC} - \frac{R_s^2}{L^2}}
$$

Con $1/LC = 5$ y $R_s^2/L^2 = 1$, $\omega_0 = \sqrt{5 - 1} = 2$ rad/s.
La resistencia en serie con la bobina baja la frecuencia de resonancia, y si $R_s \ge \sqrt{L/C}$ la admitancia no es real a ninguna frecuencia distinta de cero.

*Verificación.*
Con una fuente de 1 A en $\omega = 2$ rad/s, la tensión es de 5 V y las corrientes de las ramas, por la ley de Ohm, son $j0.2 \cdot 5 = j1$ A en el capacitor, 0.5 A en la resistencia de 10 Ω y $5/(2 + j4) = 0.5 - j1$ A en la rama $R$-$L$.
Su suma es $1 + j0$ A, la corriente de la fuente: las partes reactivas del capacitor y de la bobina se cancelan.
El máximo de $|\mathbf{Z}|$ no está en esa frecuencia: un barrido numérico lo ubica en 2.389 rad/s, con 5.410 Ω, y en $1/\sqrt{LC} = 2.236$ rad/s el módulo es de 5.345 Ω.
Fase nula, $1/\sqrt{LC}$ y módulo máximo son aquí tres frecuencias distintas.

??? example "Código del ejemplo 14.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_9.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_9.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_9.m"
        ```

#### Problema de práctica 14.9: una bobina en serie con un $RC$ en paralelo

Se pide la frecuencia de resonancia del circuito de la figura 14.29 (p. 637).
Respuesta del libro: 2.179 rad/s.

![Figura 14.29 del problema de práctica 14.9: una fuente Vm cos ωt, con el + arriba, alimenta una bobina de 1 H en serie; detrás de ella, un capacitor de 0.2 F y una resistencia de 10 Ω en paralelo bajan a la línea inferior.](img/cap14/fig-14-29.png)

*Planteo.*
Como en el ejemplo 14.9, la resonancia es la frecuencia en la que la impedancia de entrada es puramente resistiva, de modo que la corriente queda en fase con la fuente.
La impedancia es la de la bobina más la del paralelo de 0.2 F y 10 Ω.

*Ecuaciones.*

$$
\mathbf{Z} = j\omega + \frac{10}{1 + j2\omega} = j\omega + \frac{10(1 - j2\omega)}{1 + 4\omega^2},
\qquad
\operatorname{Im}\mathbf{Z} = \omega - \frac{20\,\omega}{1 + 4\omega^2} = 0
$$

*Solución.*
Fuera de $\omega = 0$, la parte imaginaria se anula cuando $1 + 4\omega^2 = 20$, es decir $\omega_0 = \sqrt{19/4} = 2.179$ rad/s.
No es $1/\sqrt{LC} = 1/\sqrt{0.2} = 2.236$ rad/s: la resistencia en paralelo con el capacitor desplaza la resonancia.

*Verificación.*
En $\omega_0$ la parte real vale $10/(1 + 4\omega_0^2) = 10/20 = 0.5\,\Omega$ y la reactiva $\omega_0 - 20\omega_0/20 = 0$: la fuente ve 0.5 Ω resistivos.
Los extremos: en cd, $\mathbf{Z} = 10\,\Omega$ (la bobina en cortocircuito y el capacitor abierto); a frecuencia infinita, $\mathbf{Z} \to j\omega$, inductiva.
En ngspice, la corriente de la fuente queda en fase con su tensión en $\omega = 2.17945$ rad/s.

??? example "Código del problema de práctica 14.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_9.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_9.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_9.m"
        ```

La topología del ejemplo 14.9 (un capacitor en paralelo con una rama $R$-$L$) es la de un banco de capacitores conectado a una red, el caso del ejemplo que sigue.

### Ejemplo propio 14.2: la resonancia del banco de capacitores con la red

Ejemplo original, con datos supuestos: la red, la carga y el banco son los de la red de tres barras del [capítulo 10](cap10-analisis-senoidal-en-estado-estable.md) (132 kV, 50 Hz, valores de pico por fase); el modelo de armónicas es el de ese capítulo: las reactancias inductivas se multiplican por $h$, la del banco se divide por $h$ y las resistencias no cambian.

Una carga no lineal (un rectificador, un variador de velocidad) toma de la red una corriente deformada; en un estudio de armónicas se la representa, para cada orden $h$, como una **fuente de corriente** que inyecta en su barra una corriente de frecuencia $h \cdot 50$ Hz.
Los generadores son senoidales y, a esas frecuencias, quedan como sus reactancias internas.
Vista desde la barra 2, la red es entonces una rama $R$-$L$ (las líneas, el generador y la red externa), el banco es un capacitor y la carga lineal es otra rama $R$-$L$: el circuito de la figura 14.25, alimentado por una fuente de corriente, con los detalles del ejemplo 14.9.

- a) Estimar el orden armónico de la resonancia en paralelo entre el banco de 1 mS de la barra 2 y la red, a partir de la potencia de cortocircuito.
- b) Comparar la estimación con el barrido de frecuencia de la red completa, con la carga y sin ella.
- c) Calcular cuánto amplifica la resonancia la corriente armónica inyectada.

![Esquema propio: la barra 2 a la armónica h, por fase. A la izquierda, la carga no lineal como fuente de corriente Ih, con la flecha hacia arriba, que inyecta en la barra 2; entre la barra y la línea inferior (tierra) hay tres ramas en paralelo: la red vista desde la barra, una resistencia Rred en serie con una reactancia jhXred; la carga, 200 Ω en serie con j60h Ω; y el banco, un capacitor de −j1000/h Ω. Al pie: a 50 Hz, Rred + jXred = 3.7406 + j18.6619 Ω, datos supuestos.](img/cap14/esquema-banco-red.png)

El esquema es una simplificación para leer el circuito: la red se reduce a una rama $R$-$L$ con los valores de Thevenin a 50 Hz, y la reactancia se multiplica por $h$; los barridos de b) resuelven, en cambio, la red de tres barras completa en cada frecuencia.

*a) La estimación clásica.*
A 50 Hz, la impedancia de Thevenin de la red sola vista desde la barra 2 (sin la carga ni el banco) es $\mathbf{Z}_{\text{red}} = 3.7406 + j18.6619\,\Omega$.
Con la reactancia $X_{\text{red}} = 18.662\,\Omega$ y la del banco $X_C = 1/B = 1000\,\Omega$, la resonancia ocurre donde $hX_{\text{red}} = X_C/h$:

$$
h_r = \sqrt{\frac{X_C}{X_{\text{red}}}} = \sqrt{\frac{S_{cc}}{Q_C}}
$$

La segunda forma es la de los estudios de armónicas: $S_{cc} = V^2/X_{\text{red}}$ es la **potencia de cortocircuito** trifásica de la barra y $Q_C = V^2/X_C$ la potencia reactiva del banco, las dos con la tensión eficaz de línea.
Con $V = 132$ kV,

$$
S_{cc} = \frac{132^2}{18.662} = 933.67\ \text{MVA},
\qquad
Q_C = 132^2 \cdot 10^{-3} = 17.424\ \text{Mvar},
\qquad
h_r = \sqrt{53.585} = 7.320
$$

Es el valor que el capítulo 10 había obtenido como $1/\sqrt{X_{\text{red}}B}$.
De la regla se deduce una conclusión útil sin cálculo: cuanto más «débil» es la red en esa barra (menor $S_{cc}$) o más grande el banco, **más baja** queda la resonancia, y más cerca de las armónicas 5 y 7, que son las que más abundan.

*b) El barrido de frecuencia.*
Resolviendo la red completa en cada $h$ (como en el capítulo 10, con la matriz de admitancias a la frecuencia $h \cdot 50$ Hz), la impedancia vista desde la barra 2 tiene:

- sin la carga, un pico de 4988 Ω en $h = 7.321$: la estimación de a) es prácticamente exacta, porque la resistencia de la red es pequeña;
- con la carga de $200 + j60\,\Omega$, un pico de 1166.08 Ω en $h = 8.2815$ (414.08 Hz).

![Gráfica propia: módulo de la impedancia vista desde la barra 2 con el banco de 1 mS, en función del orden armónico h entre 1 y 15. Sin la carga, un pico agudo de 4988 Ω en h = 7.32, exactamente sobre la línea vertical de la estimación √(Scc/QC) = 7.32. Con la carga de 200 + j60 Ω, un pico más bajo y ancho, de 1166 Ω en h = 8.28.](img/cap14/grafica-resonancia-banco-red.png)

La carga desplaza y amortigua la resonancia.
Su rama inductiva queda en paralelo con la de la red y baja la inductancia equivalente, lo que sube $h_r$; su resistencia absorbe energía y baja el pico más de cuatro veces, el papel de $R$ en el $RLC$ en paralelo.
Por eso los estudios de armónicas modelan las cargas con cuidado: una red vacía (de madrugada) resuena con más intensidad que una cargada.
Además, como en el ejemplo 14.9, la fase de $\mathbf{Z}_{22}$ se anula en $h = 8.240$, no en el pico: con resistencias en serie con las inductancias, «parte imaginaria nula» y «módulo máximo» dejan de coincidir.

*c) La amplificación.*
En el pico, una corriente inyectada de 1 A produce en la barra 1166 V; la corriente del banco es esa tensión dividida por su reactancia a 414 Hz, $X_C/h = 120.75\,\Omega$:

$$
\frac{I_{\text{banco}}}{I_{\text{inyectada}}} = \frac{1166.08}{120.75} = 9.66
$$

Es la versión de red de $|\mathbf{I}_C| = QI_m$: la corriente armónica circula amplificada casi diez veces entre el banco y la red, calienta el banco y puede hacer actuar sus fusibles, aunque la carga no lineal inyecte poco.
A la quinta armónica la red está por debajo de la resonancia, pero en su flanco: los 121.23 Ω con el banco, contra 75.99 Ω sin él, son el 60 % de aumento de la tensión armónica obtenido en el capítulo 10.

*Verificación.*
El mismo modelo en ngspice (líneas como $R$ y $L$, generador y red externa como inductancias a tierra, carga $R$-$L$, banco de 3.18310 µF y 1 A de ca en la barra 2), con un barrido `.ac lin 170001 250 420` (un punto cada milésimo de hertz), da el máximo de $|\mathbf{V}_2|$ en 414.075 Hz con 1166.08 V, es decir 1166.08 Ω, y la fase nula en 411.989 Hz ($h = 8.240$); sin la carga, el máximo es de 4988.21 Ω en 366.07 Hz ($h = 7.321$).
En 250 Hz, la misma red da 121.225 Ω con el banco y 75.994 Ω sin él, los valores del capítulo 10.

*Interpretación.*
Que un banco esté bien elegido a 50 Hz (corrige el factor de potencia, sostiene la tensión) no informa sobre su comportamiento a 250 o 400 Hz.
Para la optimización de topología, abrir o cerrar una línea cambia $S_{cc}$ en las barras vecinas y, con ella, el orden de resonancia de cada banco: una red mallada con $S_{cc}$ alta puede volverse, tras una maniobra, una red radial con la resonancia sobre la quinta.
Por eso, a cada configuración candidata le corresponde un barrido de frecuencia, o al menos la estimación $\sqrt{S_{cc}/Q_C}$ de cada banco.

??? example "Código del ejemplo propio 14.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/propio_14_2.cir"
        ```

    === "Python"

        ```python title="propio_14_2.py"
        --8<-- "src/course/apuntes/cap14/propio_14_2.py"
        ```

    === "Octave"

        ```matlab title="propio_14_2.m"
        --8<-- "src/course/apuntes/cap14/propio_14_2.m"
        ```

*Libro: sección 14.6, ecuaciones (14.41)–(14.49), tabla 14.4, figuras 14.25–14.29, ejemplos 14.8 (p. 636) y 14.9 (p. 637), pp. 634–637.*

## 14.7 Filtros pasivos

### Cuatro tipos

Un **filtro** selecciona frecuencias: transmite las señales de una banda elegida y atenúa, o rechaza, las de fuera de ella.
Es **pasivo** si sólo tiene $R$, $L$ y $C$, y **activo** si además tiene elementos activos, como amplificadores operacionales (sección 14.8).
Según la banda que deja pasar hay cuatro tipos (figura 14.30 del libro); la tabla, equivalente a la tabla 14.5, da los valores de $H$ que los identifican en los filtros de primer y segundo orden:

| Tipo | Deja pasar | $H(0)$ | $H(\infty)$ | $H(\omega_c)$ o $H(\omega_0)$ |
|:--|:--|:-:|:-:|:-:|
| Pasabajas | $\omega < \omega_c$ | 1 | 0 | $1/\sqrt2$ |
| Pasaaltas | $\omega > \omega_c$ | 0 | 1 | $1/\sqrt2$ |
| Pasabanda | $\omega_1 < \omega < \omega_2$ | 0 | 0 | 1 |
| Rechazabanda | fuera de $\omega_1 < \omega < \omega_2$ | 1 | 1 | 0 |

Aquí $\omega_c$ es la **frecuencia de corte** (de los pasabajas y pasaaltas) y $\omega_0$ la **frecuencia central** (de los pasabanda y rechazabanda).
Evaluar $H(0)$ y $H(\infty)$ basta para clasificar un filtro: es el método abreviado que usa el ejemplo 14.10 del libro.

### Los cuatro circuitos básicos

Todos se obtienen de los circuitos $RC$ y $RLC$ en serie, eligiendo de qué elementos se toma la salida:

| Filtro | Circuito | $\mathbf{H}(\omega)$ | Frecuencia | Libro |
|:--|:--|:--|:--|:--|
| Pasabajas | $RC$, salida en $C$ | $\dfrac{1}{1 + j\omega RC}$ | $\omega_c = 1/RC$ | (14.50), (14.51) |
| Pasaaltas | $RC$, salida en $R$ | $\dfrac{j\omega RC}{1 + j\omega RC}$ | $\omega_c = 1/RC$ | (14.52), (14.53) |
| Pasabanda | $RLC$ en serie, salida en $R$ | $\dfrac{R}{R + j(\omega L - 1/\omega C)}$ | $\omega_0 = 1/\sqrt{LC}$ | (14.54), (14.55) |
| Rechazabanda | $RLC$ en serie, salida en $LC$ | $\dfrac{j(\omega L - 1/\omega C)}{R + j(\omega L - 1/\omega C)}$ | $\omega_0 = 1/\sqrt{LC}$ | (14.56), (14.57) |

- La frecuencia de corte es la de media potencia, donde $H$ cae al 70.71 % de su máximo; en el diagrama de Bode es la frecuencia de esquina. El libro también la llama frecuencia de atenuación.
- Con un $RL$ también se forman: la salida en $R$ da un pasabajas y la salida en $L$ un pasaaltas.
- El pasabanda y el rechazabanda son el circuito resonante en serie: $\omega_1$, $\omega_2$, $B$ y $Q$ se calculan con las fórmulas de la sección 14.5. En el rechazabanda (también llamado **de muesca**), $\omega_0$ es la frecuencia de rechazo y $B$ el ancho de banda de rechazo.
- Con los mismos $R$, $L$ y $C$, el pasabanda y el rechazabanda suman exactamente 1 a toda frecuencia: sus salidas son las dos partes de la misma tensión de entrada.
- Un pasabanda también se puede formar con un pasabajas y un pasaaltas en cascada, pero en un circuito pasivo la segunda etapa **carga** a la primera y la función de transferencia no es el producto de las dos.
- Ningún filtro pasivo tiene ganancia mayor que 1; para eso se requieren elementos activos.

### Origen de las frecuencias de corte

Las frecuencias de la tabla se obtienen igualando el módulo de cada función a $1/\sqrt2$ de su máximo, que en los cuatro circuitos es 1.

En el pasabajas, $H = 1/\sqrt{1 + (\omega RC)^2}$ vale $1/\sqrt2$ cuando $(\omega_cRC)^2 = 1$: en la frecuencia de corte la reactancia del capacitor iguala a la resistencia, $1/\omega_cC = R$.
En el pasaaltas, $H = \omega RC/\sqrt{1 + (\omega RC)^2}$, y la condición es la misma: $\omega_c = 1/RC$.
Los dos filtros usan el mismo circuito y difieren sólo en el elemento del que se toma la salida, por lo que sus frecuencias de corte coinciden.

En el pasabanda y el rechazabanda conviene escribir la reactancia neta de la rama, $X = \omega L - 1/\omega C$:

$$
H_{\text{pasabanda}} = \frac{R}{\sqrt{R^2 + X^2}},
\qquad
H_{\text{rechazabanda}} = \frac{|X|}{\sqrt{R^2 + X^2}}
$$

En $\omega_0$ la reactancia se anula: el primero vale 1 y el segundo 0.
Los dos valen $1/\sqrt2$ donde $X = \pm R$, que es la condición (14.32) de la sección 14.5: las frecuencias de corte de los dos filtros son las de media potencia $\omega_1$ y $\omega_2$ del circuito resonante en serie, (14.33), y su ancho de banda es $B = R/L$.
Como las dos salidas son la tensión de $R$ y la tensión de la rama $LC$ de un mismo lazo, la ley de tensiones de Kirchhoff da $\mathbf{H}_{\text{pasabanda}} + \mathbf{H}_{\text{rechazabanda}} = (R + jX)/(R + jX) = 1$.
Las dos tensiones están en cuadratura, y por eso lo que suma 1 son los cuadrados de los módulos, no los módulos.

!!! warning "Errata del libro"
    Recuadro de la p. 639, dice que un filtro pasabajas deja pasar «únicamente las frecuencias de cd superiores a la frecuencia de corte»; debe decir las frecuencias desde cd hasta la frecuencia de corte, porque un pasabajas tiene $H(0) = 1$ y atenúa por encima de $\omega_c$; tal como está, la frase describe un pasaaltas.

### Ejemplo 14.10 del libro: clasificar un filtro y hallar su corte

Se pide el tipo de filtro del circuito de la figura 14.39 y su frecuencia de corte, con $R = 2$ kΩ, $L = 2$ H y $C = 2\,\mu\text{F}$ (p. 640).

![Figura 14.39: circuito del ejemplo 14.10. Una fuente vi(t), con el + arriba, alimenta una bobina L en serie; detrás de ella, una resistencia R y un capacitor C en paralelo, y la salida vo(t), + arriba, sobre el capacitor.](img/cap14/fig-14-39.png)

*Planteo.*
El inductor está en serie y la salida se toma sobre $R$ y $C$ en paralelo: es un divisor de tensión entre $sL$ y $\mathbf{Z}_p = R \parallel 1/sC$, con $s = j\omega$.
El tipo de filtro se decide con $H(0)$ y $H(\infty)$ y la tabla de la sección.
La frecuencia de corte es aquella en la que el módulo cae a $1/\sqrt2$ del valor de cd.

*Ecuaciones.*

$$
\mathbf{Z}_p = \frac{R/sC}{R + 1/sC} = \frac{R}{1 + sRC},
\qquad
\mathbf{H}(s) = \frac{\mathbf{Z}_p}{sL + \mathbf{Z}_p} = \frac{R}{s^2RLC + sL + R}
$$

Con $s = j\omega$ y dividiendo por $R$,

$$
\mathbf{H}(\omega) = \frac{R}{R - \omega^2RLC + j\omega L} = \frac{1}{1 - \omega^2LC + j\omega L/R}
$$

y la condición de corte, $H^2 = 1/2$, es

$$
(1 - \omega_c^2LC)^2 + \left(\frac{\omega_cL}{R}\right)^2 = 2
$$

*Solución.*
Con $H(0) = 1$ y $H(\infty) = 0$ es un pasabajas, y de segundo orden, porque el denominador es de segundo grado: lejos del corte la magnitud baja 40 dB/década.
Los productos son $LC = 4 \times 10^{-6}$ s² y $L/R = 10^{-3}$ s; con $\omega_c$ en krad/s la condición queda $(1 - 4\omega_c^2)^2 + \omega_c^2 = 2$, una ecuación bicuadrada:

$$
16\,\omega_c^4 - 7\,\omega_c^2 - 1 = 0
\quad\Rightarrow\quad
\omega_c^2 = \frac{7 \pm \sqrt{49 + 64}}{32} = 0.55094\ \text{o}\ -0.11344
$$

Sólo sirve la raíz positiva: $\omega_c = \sqrt{0.55094} = 0.7423$ krad/s, es decir $\omega_c = 742$ rad/s (118.1 Hz).

La forma estándar de la sección 14.4 agrega una lectura que el libro no hace.
El denominador es un polo cuadrático con $\omega_n = 1/\sqrt{LC} = 500$ rad/s y $2\zeta/\omega_n = L/R$, es decir $\zeta = 0.25$.
Como $\zeta < 1/\sqrt2$, la respuesta tiene un pico de 2.066 (6.30 dB) en 467.7 rad/s antes de caer, y en $\omega_n$ vale $1/2\zeta = 2$: por eso el corte de $-3$ dB respecto de cd queda por encima de $\omega_n$.

*Verificación.*
Con las impedancias en $\omega = 742.255$ rad/s, sin la fórmula: $\mathbf{Z}_p = 203.77 - j604.99\,\Omega$ y $j\omega L = j1484.51\,\Omega$, de modo que $\mathbf{H} = \mathbf{Z}_p/(j\omega L + \mathbf{Z}_p) = -0.6019 - j0.3711 = 0.7071\angle{-148.34^\circ}$.
Sustituyendo la raíz en la condición de corte: $(1 - 4 \cdot 0.55094)^2 + 0.55094 = 1.44904 + 0.55094 = 2.0000$.

??? example "Código del ejemplo 14.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_10.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_10.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_10.m"
        ```

#### Problema de práctica 14.10: un pasaaltas $RL$ con carga

Para el circuito de la figura 14.40, con $R_1 = R_2 = 100\,\Omega$ y $L = 2$ mH, se piden la función de transferencia $\mathbf{V}_o/\mathbf{V}_i$, el tipo de filtro y la frecuencia de corte (p. 641).
Respuesta del libro: $\mathbf{H} = \dfrac{R_2}{R_1 + R_2}\,\dfrac{j\omega}{j\omega + \omega_c}$, filtro pasaaltas, $\omega_c = R_1R_2/\big((R_1 + R_2)L\big) = 25$ krad/s.

![Figura 14.40 del problema de práctica 14.10: la fuente vi(t), con el + arriba, alimenta una resistencia R1 en serie; detrás de ella, una bobina L y una resistencia R2 en paralelo bajan a la línea inferior, y la salida vo(t), + arriba, se toma sobre R2.](img/cap14/fig-14-40.png)

*Planteo.*
La salida es la tensión del paralelo de $L$ y $R_2$, en serie con $R_1$: un divisor de tensión con la impedancia del paralelo, $\mathbf{Z}_p = j\omega LR_2/(R_2 + j\omega L)$.
El tipo de filtro se lee en los extremos, como en el ejemplo 14.10, y el corte es donde el módulo cae a $1/\sqrt2$ de su valor de la banda pasante.

*Ecuaciones.*

$$
\mathbf{H} = \frac{\mathbf{Z}_p}{R_1 + \mathbf{Z}_p} = \frac{j\omega LR_2}{R_1R_2 + j\omega L(R_1 + R_2)}
= \frac{R_2}{R_1 + R_2}\,\frac{j\omega}{j\omega + \omega_c},
\qquad
\omega_c = \frac{R_1R_2}{(R_1 + R_2)L}
$$

*Solución.*
$\mathbf{H}(0) = 0$ y $\mathbf{H}(\infty) = R_2/(R_1 + R_2) = 0.5$: el circuito es un pasaaltas, con ganancia 0.5 en la banda pasante.
$\omega_c = 100 \cdot 100/(200 \cdot 0.002) = 25\,000$ rad/s = 25 krad/s, es decir $f_c = 3978.9$ Hz.
El corte es el de un único polo, porque el factor $j\omega/(j\omega + \omega_c)$ es de primer orden.

*Verificación.*
Los extremos se leen en el circuito: en cd la bobina pone $R_2$ en cortocircuito y $v_o = 0$; a frecuencia infinita la bobina es un abierto y queda el divisor de dos resistencias iguales, 0.5.
En $\omega = 25$ krad/s, con las impedancias: $\mathbf{Z}_p = j50 \cdot 100/(100 + j50) = 20 + j40\,\Omega$ y $\mathbf{H} = (20 + j40)/(120 + j40) = 0.3536\angle 45^\circ$, es decir $0.5/\sqrt2$.
En ngspice, el barrido da $|\mathbf{H}| = 0.5/\sqrt2$ en $\omega = 25\,000$ rad/s.

??? example "Código del problema de práctica 14.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_10.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_10.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_10.m"
        ```

### Ejemplo 14.11 del libro: un rechazabanda para 200 Hz

Se piden $L$ y $C$ del rechazabanda de la figura 14.37 del libro para que rechace una senoide de 200 Hz, con $R = 150\,\Omega$ y un ancho de banda de 100 Hz (p. 642).
El libro no dibuja el circuito con estos valores (remite a la figura 14.37); el esquema propio lo muestra.

![Esquema propio del ejemplo 14.11: rechazabanda RLC en serie. Una fuente vi, con el + arriba, alimenta una resistencia R = 150 Ω en serie; detrás, una bobina L = 0.2387 H y un capacitor C = 2.653 µF en serie bajan a la línea inferior, y la salida vo, + arriba, se toma sobre el conjunto de L y C. Al pie: rechaza 200 Hz, B = 100 Hz.](img/cap14/esquema-ejemplo-14-11.png)

*Planteo.*
El rechazabanda es el $RLC$ en serie con la salida sobre la rama $LC$, de modo que valen las fórmulas de la sección 14.5.
Hay dos condiciones y dos incógnitas: el ancho de banda $B = R/L$ determina $L$, y la frecuencia de rechazo $\omega_0 = 1/\sqrt{LC}$ determina después $C$.
Las dos frecuencias dadas están en hertz y las fórmulas, en rad/s.

*Ecuaciones.*

$$
L = \frac{R}{B},
\qquad
C = \frac{1}{\omega_0^2L}
$$

*Solución.*
$B = 2\pi \cdot 100 = 628.32$ rad/s y $\omega_0 = 2\pi \cdot 200 = 1256.64$ rad/s.
Un rechazabanda para 200 Hz con $B = 100$ Hz y $R = 150\,\Omega$ necesita $L = R/B = 150/200\pi = 0.2387$ H y $C = 1/\omega_0^2L = 2.653\,\mu\text{F}$.
El factor de calidad es $Q = \omega_0/B = 2$: el circuito no es de alta $Q$, y la aproximación (14.40) no corresponde.
Las frecuencias de media potencia exactas, con $R/2L = 314.16$ s⁻¹ en (14.33), son $\mp 314.16 + 1295.31$ rad/s, es decir 156.16 Hz y 256.16 Hz, y no 150 y 250 Hz: su diferencia es de 100 Hz y su media geométrica, de 200 Hz.

*Verificación.*
Se evalúa (14.56) con los elementos obtenidos.
En 200 Hz, $\omega L = 1/\omega C = 300\,\Omega$: la reactancia neta es nula y $H = 0$.
En 156.16 Hz la reactancia neta es $-150\,\Omega$ y en 256.16 Hz, $+150\,\Omega$, iguales en módulo a $R$: $H = 150/\sqrt{150^2 + 150^2} = 0.7071$.
Lejos de la muesca el filtro deja pasar la señal: $H = 0.9912$ en 50 Hz y 0.9946 en 1 kHz.
En 150 y 250 Hz, las frecuencias que daría la aproximación simétrica, $H$ vale 0.759 y 0.669.
En ngspice, el barrido del circuito con estos elementos pone la corriente en fase con la fuente en 200.00 Hz y da $H = 0.7071$ en 156.155 y 256.155 Hz, separadas 100.00 Hz.

??? example "Código del ejemplo 14.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_11.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_11.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_11.m"
        ```

#### Problema de práctica 14.11: un pasabanda entre 20.1 y 20.3 kHz

Se piden $L$, $C$ y $Q$ de un pasabanda $RLC$ en serie como el de la figura 14.35, con $R = 20$ kΩ y frecuencias de corte de 20.1 y 20.3 kHz (p. 642).
Respuesta del libro: 15.92 H, 3.9 pF y 101.

![Figura 14.35 con los valores del problema de práctica 14.11: la fuente vi(t), con el + arriba, alimenta en serie una bobina L = 15.92 H y un capacitor C = 3.900 pF; la resistencia R = 20 kΩ va de ahí a la línea inferior, y la salida vo(t), + arriba, se toma sobre R.](img/cap14/fig-14-35.png)

*Planteo.*
Es el caso opuesto al del ejemplo 14.11: un pasabanda de alta $Q$, con la salida sobre $R$.
Las dos frecuencias de corte dan el ancho de banda $B = R/L$, que determina $L$, y su media geométrica es la frecuencia central, $\omega_0 = \sqrt{\omega_1\omega_2} = 1/\sqrt{LC}$, que determina $C$.

*Ecuaciones.*

$$
B = 2\pi(f_2 - f_1),
\qquad
L = \frac{R}{B},
\qquad
\omega_0 = 2\pi\sqrt{f_1f_2},
\qquad
C = \frac{1}{\omega_0^2L},
\qquad
Q = \frac{\omega_0}{B}
$$

*Solución.*
$B = 2\pi \cdot 200 = 1256.64$ rad/s y $L = 20\,000/1256.64 = 15.92$ H.
$f_0 = \sqrt{20.1 \cdot 20.3} = 20.19975$ kHz, $\omega_0 = 126\,918.8$ rad/s y $C = 1/(\omega_0^2L) = 3.9006$ pF.
$Q = 20.19975/0.2 = 101.0$.
Una bobina de casi 16 H para una frecuencia de 20 kHz es un valor poco práctico: con $R = 20$ kΩ, un $Q$ de 101 lleva a una reactancia de $QR \approx 2$ MΩ en $\omega_0$.

*Verificación.*
Con los elementos hallados, (14.33) da $R/2L = 628.32$ s⁻¹ y $\omega_{1,2} = \mp 628.32 + \sqrt{628.32^2 + 1/LC}$, que corresponden a 20.100 y 20.300 kHz: las frecuencias pedidas, sin la aproximación de alta $Q$.
La reactancia en $\omega_0$, $\omega_0L = 2.020$ MΩ, es $Q$ veces $R$.
En ngspice, el barrido del circuito con estos elementos da $|\mathbf{H}| = 0.7071$ en 20.100 y 20.300 kHz.

??? example "Código del problema de práctica 14.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_11.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_11.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_11.m"
        ```

### El filtro sintonizado: un resonante en serie conectado a la barra

En las redes de potencia el filtro pasivo más común es el **filtro sintonizado simple**: una rama $R$-$L$-$C$ en serie, conectada entre la barra y tierra, cuya resonancia en serie se ubica en la armónica que se quiere absorber.
Visto con los circuitos de esta sección, cumple dos funciones a la vez:

- Para la corriente armónica que inyecta la carga, la rama es un camino de impedancia mínima ($\approx R$) en su frecuencia de sintonía: la corriente del filtro es la salida de un **pasabanda**.
- Para la tensión de la barra, con la impedancia de la red en serie, es el **rechazabanda** de la figura 14.37 del libro: la tensión se toma sobre la rama, y en la sintonía la rama casi la cortocircuita.

A 50 Hz la rama es capacitiva, así que el filtro también entrega potencia reactiva, como un banco; en la práctica, muchos filtros son bancos de capacitores a los que se agregó un reactor en serie.

Su diseño usa tres datos: la reactancia $X_f$ que debe tener a la frecuencia fundamental (es decir, la potencia reactiva que entrega), el orden de sintonía $h_t$ y el factor de calidad $Q$ de la rama en la sintonía.
Como a 50 Hz $X_f = X_C - X_L$ y en $h_t$ las reactancias se igualan, $h_tX_L = X_C/h_t$:

$$
X_C = \frac{X_f}{1 - 1/h_t^2},
\qquad
X_L = \frac{X_C}{h_t^2},
\qquad
R = \frac{h_tX_L}{Q}
$$

con $X_C$ y $X_L$ a 50 Hz; la última es (14.38), $Q = \omega_0L/R$, escrita con la reactancia a la frecuencia de sintonía.

### Ejemplo propio 14.3: un filtro de quinta armónica en lugar del banco

Ejemplo original, con datos supuestos: la red, la carga y la inyección de quinta armónica (25 A de pico en la barra 2) son las del ejemplo del [capítulo 10](cap10-analisis-senoidal-en-estado-estable.md) y del ejemplo propio 14.2; el orden de sintonía y el factor de calidad del filtro son valores típicos elegidos para el ejemplo.

Se reemplaza el banco de 1 mS de la barra 2 por un filtro sintonizado que entregue la **misma potencia reactiva** a 50 Hz ($X_f = 1000\,\Omega$, 17.424 Mvar a 132 kV), sintonizado en $h_t = 4.7$ con $Q = 40$.

- a) Calcular $R$, $L$ y $C$ del filtro, su ancho de banda y la sobretensión que soportan los capacitores a 50 Hz.
- b) Dibujar $|\mathbf{Z}_f|$ en función de $h$ y calcular la impedancia del filtro en la quinta armónica.
- c) Hacer el barrido de frecuencia de la barra 2 con el filtro y compararlo con el del banco.
- d) Calcular la tensión de quinta armónica en la barra 2 y comparar con el capítulo 10.
- e) Explicar por qué el filtro se sintoniza en 4.7 y no en 5.

![Esquema propio: la barra 2 a la armónica h con el filtro en lugar del banco, por fase. A la izquierda, la carga no lineal como fuente de corriente I5 (los 25 A de pico de quinta armónica), con la flecha hacia arriba, que inyecta en la barra 2; entre la barra y tierra, tres ramas en paralelo: la red, Rred en serie con jhXred; la carga, 200 Ω en serie con j60h Ω; y el filtro, 5.5714 Ω, j47.416h Ω y −j1047.416/h Ω en serie. Al pie: filtro sintonizado en h = 4.7 con Q = 40, datos supuestos.](img/cap14/esquema-filtro-quinta.png)

Las reactancias del filtro, como las de la red y la carga, se dan a 50 Hz y se escalan con $h$; los valores de $R$, $X_L$ y $X_C$ se obtienen en a).

*a) Los elementos.*
Con $h_t^2 = 22.09$,

$$
X_C = \frac{1000}{1 - 1/22.09} = 1047.416\,\Omega,
\qquad
X_L = \frac{1047.416}{22.09} = 47.416\,\Omega,
\qquad
R = \frac{4.7 \cdot 47.416}{40} = 5.5714\,\Omega
$$

$$
C = \frac{1}{2\pi \cdot 50 \cdot 1047.416} = 3.0390\,\mu\text{F},
\qquad
L = \frac{47.416}{2\pi \cdot 50} = 150.93\,\text{mH},
\qquad
f_t = \frac{1}{2\pi\sqrt{LC}} = 235\ \text{Hz}
$$

El ancho de banda es $B = f_t/Q = 5.875$ Hz (de $h = 4.6416$ a $4.7591$): con $Q = 40$ el filtro es muy selectivo.
A 50 Hz la corriente de la rama es $V/1000\,\Omega$ y la tensión del capacitor, $V \cdot X_C/X_f = 1.0474\,V$: el reactor en serie eleva un 4.7 % la tensión de los capacitores respecto de la de la barra, en general $h_t^2/(h_t^2 - 1)$, y hay que elegirlos con esa tensión nominal.

*b) La impedancia del filtro.*
$|\mathbf{Z}_f(h)| = \sqrt{R^2 + (hX_L - X_C/h)^2}$ vale 1000 Ω a 50 Hz, cae a $R = 5.57\,\Omega$ en $h = 4.7$ y vuelve a crecer; por debajo de 4.7 la rama es capacitiva y por encima, inductiva.
En la quinta armónica, $\mathbf{Z}_f(5) = 5.5714 + j(237.079 - 209.483) = 28.153\angle 78.59^\circ\,\Omega$: ya es inductiva, porque la sintonía quedó por debajo.

![Gráfica propia: módulo de la impedancia del filtro sintonizado en escala logarítmica, en función del orden armónico h entre 1 y 15, con las curvas de X_C/h (punteada a trazos, decreciente) y h X_L (punteada, creciente). La impedancia vale 1000 Ω a 50 Hz, donde es capacitiva; baja hasta un mínimo agudo de R = 5.57 Ω en h = 4.7 (235 Hz), donde las dos reactancias se cruzan, y sube después siguiendo a h X_L, del lado inductivo. En h = 5 vale 28.2 Ω.](img/cap14/grafica-filtro-sintonizado.png)

*c) El barrido de frecuencia.*
Con el filtro en lugar del banco, la impedancia vista desde la barra 2 tiene:

- un **mínimo** de 5.47 Ω en $h = 4.704$, casi en la sintonía (ligeramente menor que $R$, porque la red queda en paralelo);
- un **pico** de 251.22 Ω en $h = 4.060$ (202.98 Hz), y ya no el de 1166 Ω en 8.28;
- en $h = 5$, 20.55 Ω, contra 121.23 Ω con el banco y 75.99 Ω sin compensación; en $h = 7$, 66.1 Ω contra 353.0 Ω con el banco.

El pico nuevo es inevitable.
Por debajo de $h_t$ el filtro es capacitivo y forma, con la reactancia de la red, otra resonancia en paralelo; su orden se estima igual que en la sección 14.6, con la inductancia del filtro sumada a la de la red, porque a esas frecuencias la rama equivale a un capacitor más pequeño:

$$
h_p \approx \sqrt{\frac{X_C}{X_{\text{red}} + X_L}} = \sqrt{\frac{1047.416}{18.662 + 47.416}} = 3.98
$$

(la carga lo desplaza a 4.06, como desplazaba la del banco).
Un filtro no elimina la resonancia: la **baja** a una zona sin armónicas importantes y la deja mucho más amortiguada, porque cerca de la sintonía el filtro tiene poca impedancia.

![Gráfica propia: barrido de frecuencia de la barra 2 de la red de tres barras, módulo de la impedancia entre h = 1 y 15. Sin compensación la curva crece casi recta hasta 215 Ω; con el banco de 1 mS tiene un pico de 1166 Ω en h = 8.28; con el filtro sintonizado en 4.7 tiene un pico de 251 Ω en h = 4.06, un mínimo de 5.5 Ω en h = 4.70 y queda por debajo de la curva sin compensación desde ahí hasta h = 15. Una línea vertical marca la quinta armónica.](img/cap14/grafica-barrido-banco-filtro.png)

*d) La quinta armónica.*
Con los mismos 25 A inyectados en la barra 2, $|\mathbf{V}_{2(5)}| = 25 \cdot 20.547 = 513.7$ V, el 0.48 % de la tensión fundamental de 106.27 kV.
Con el banco eran 3030.6 V (2.85 %) y sin compensación, 1900 V (1.79 %): el filtro baja la armónica seis veces respecto del banco.
Como valor de referencia, la norma IEEE 519 recomienda no pasar de 1.5 % por armónica en barras de 69 a 161 kV: el banco (2.85 %) y la red sin compensación (1.79 %) lo superan, y sólo el filtro (0.48 %) queda por debajo.
El filtro absorbe 18.25 A de los 25 A (el 73 %); el resto va a la red y a la carga.

*e) Por qué 4.7 y no 5.*
Dos razones, las dos de la respuesta en frecuencia:

- **La deriva de la sintonía.** Los capacitores pierden capacidad con la temperatura, el envejecimiento o la falla de elementos internos, y $h_t = 1/\big(2\pi \cdot 50\sqrt{LC}\big)$ sube: con $C$ un 5 % menor, $h_t$ pasa de 4.7 a 4.822. Si el filtro estuviera sintonizado en 5 exacto, una deriva así dejaría la quinta por debajo de la sintonía, en el flanco que lleva al pico paralelo; sintonizado en 4.7, la quinta queda siempre del lado inductivo, lejos del pico.
- **El pico paralelo.** Con la sintonía en 5 exacto, el pico paralelo subiría de 4.06 a 4.25: más cerca de la armónica que se quiere filtrar.

Además, un filtro sintonizado exactamente absorbería también la quinta armónica de otras cargas de la red, y podría sobrecargarse.
Por eso el $Q$ del filtro (40) no se elige tan alto como se pudiera: un $Q$ menor ensancha el valle y hace al filtro menos sensible a la deriva, a cambio de más pérdidas en $R$.

*Verificación.*
En ngspice, con un barrido `.ac lin 170001 190 360` (un punto cada milésimo de hertz), la rama sola (5.571361 Ω, 150.929 mH, 3.03900 µF), alimentada con 1 V, tiene la corriente en fase con la tensión en 235.000 Hz y los puntos de $\sqrt2R$ en 232.081 y 237.956 Hz ($h = 4.6416$ y 4.7591).
En la red completa, el mismo barrido da el pico de 251.217 Ω en 202.978 Hz, el mínimo de 5.4745 Ω en 235.217 Hz, 20.547 Ω en 250 Hz y 66.094 Ω en 350 Hz; con 1 A inyectado, la corriente del filtro vale 0.7299 A en 250 Hz (18.25 A con 25 A) y llega a 3.917 A en 204.45 Hz.

*Interpretación.*
Ese último número muestra el costo del pico paralelo: una corriente de 204 Hz (por ejemplo, las armónicas pares de orden bajo que aparecen al energizar un transformador) se amplifica casi cuatro veces dentro del filtro.
Para la optimización de topología, un filtro se comporta como un banco a 50 Hz, pero su barrido depende de la red igual que el del banco: si una maniobra baja $S_{cc}$, $h_p$ baja también, y conviene verificar que no caiga sobre una armónica presente.

??? example "Código del ejemplo propio 14.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/propio_14_3.cir"
        ```

    === "Python"

        ```python title="propio_14_3.py"
        --8<-- "src/course/apuntes/cap14/propio_14_3.py"
        ```

    === "Octave"

        ```matlab title="propio_14_3.m"
        --8<-- "src/course/apuntes/cap14/propio_14_3.m"
        ```

*Libro: sección 14.7, ecuaciones (14.50)–(14.57), tabla 14.5, figuras 14.30–14.40, ejemplos 14.10 y 14.11, pp. 637–642.*

## 14.8 Filtros activos

### Por qué agregar un amplificador operacional

Los filtros pasivos tienen tres limitaciones: no pueden dar ganancia mayor que 1, suelen necesitar inductores grandes y caros, y tienen un desempeño deficiente a frecuencias bajas, por debajo de la banda de audio.
Los **filtros activos**, hechos con resistencias, capacitores y amplificadores operacionales, evitan los inductores (se pueden integrar), pueden amplificar y, con seguidores de tensión, independizan cada etapa de lo que tiene antes y después: se diseñan las etapas por separado y se conectan en **cascada**, y como los diagramas de Bode son logarítmicos, se suman.
Su desventaja es que dependen de una fuente de alimentación y son menos robustos; la mayoría trabaja por debajo de unos 100 kHz.
Los filtros se clasifican por su **orden** (el número de polos) y por su tipo de diseño (Butterworth, por ejemplo, como el del ejemplo propio 14.1).

### Primer orden: el inversor con impedancias

La base es el amplificador inversor de la figura 14.41 del libro, con $\mathbf{H} = -\mathbf{Z}_f/\mathbf{Z}_i$ (ecuación 14.58); una de las dos impedancias debe ser reactiva.

![Figura 14.42: pasabajas activo de primer orden. Amplificador operacional inversor con Ri en la entrada y, en la realimentación, Rf en paralelo con Cf; la tensión de entrada es Vi y la de salida Vo.](img/cap14/fig-14-42.png)

Con $\mathbf{Z}_i = R_i$ y $\mathbf{Z}_f = R_f \parallel 1/j\omega C_f$ (figura 14.42), el paralelo se reduce multiplicando el numerador y el denominador por $j\omega C_f$:

$$
\mathbf{Z}_f = \frac{R_f/j\omega C_f}{R_f + 1/j\omega C_f} = \frac{R_f}{1 + j\omega C_fR_f}
\tag{14.59}
$$

y al dividir por $-R_i$ resulta

$$
\mathbf{H}(\omega) = -\frac{R_f}{R_i}\,\frac{1}{1 + j\omega C_fR_f},
\qquad
\omega_c = \frac{1}{R_fC_f}
\tag{14.60, 14.61}
$$

Es el pasabajas (14.50) con ganancia de cd $-R_f/R_i$; la esquina no depende de $R_i$, así que el mismo circuito puede sumar varias entradas con la misma frecuencia de corte.

![Figura 14.43: pasaaltas activo de primer orden. Amplificador operacional inversor con Ri en serie con Ci en la entrada y Rf en la realimentación; la tensión de entrada es Vi y la de salida Vo.](img/cap14/fig-14-43.png)

Con $\mathbf{Z}_i = R_i + 1/j\omega C_i$ y $\mathbf{Z}_f = R_f$ (figura 14.43):

$$
\mathbf{H}(\omega) = -\frac{j\omega C_iR_f}{1 + j\omega C_iR_i},
\qquad
\omega_c = \frac{1}{R_iC_i}
\tag{14.63, 14.64}
$$

que tiende a $-R_f/R_i$ a alta frecuencia.
Se obtiene de $-R_f/(R_i + 1/j\omega C_i)$, multiplicando el numerador y el denominador por $j\omega C_i$.
En los dos circuitos la frecuencia de corte la fija la resistencia que acompaña al capacitor: $R_f$ en el pasabajas, donde están en paralelo, y $R_i$ en el pasaaltas, donde están en serie.

### Ejemplo 14.12 del libro: un pasabajas activo con ganancia 4

Se pide diseñar un filtro activo pasabajas con ganancia de cd de 4 y frecuencia de corte de 500 Hz (p. 646).

![Esquema propio del ejemplo 14.12: pasabajas activo inversor. La entrada vi llega por Ri = 400 Ω a la entrada inversora del amplificador operacional; entre esa entrada y la salida vo hay, en paralelo, Rf = 1.6 kΩ y Cf = 0.2 µF; la entrada no inversora va a tierra. Al pie: ganancia de cd −4, corte en 497 Hz.](img/cap14/esquema-ejemplo-14-12.png)

*Planteo.*
El circuito es el de la figura 14.42, con tres elementos por determinar: $R_i$, $R_f$ y $C_f$.
Las especificaciones dan sólo dos ecuaciones, la frecuencia de corte (14.61) y el módulo de la ganancia de cd, de modo que uno de los tres valores se elige; el libro elige el capacitor, $C_f = 0.2\,\mu\text{F}$, porque los capacitores se fabrican en menos valores que las resistencias.

*Ecuaciones.*

$$
\omega_c = 2\pi f_c = \frac{1}{R_fC_f},
\qquad
|H(0)| = \frac{R_f}{R_i} = 4
$$

*Solución.*
Un pasabajas activo con ganancia de cd 4 y corte en 500 Hz, eligiendo $C_f = 0.2\,\mu\text{F}$, lleva $R_f = 1/(2\pi \cdot 500 \cdot 0.2 \times 10^{-6}) = 1.59$ kΩ y $R_i = R_f/4 = 397.9\,\Omega$; el libro forma el circuito de la figura 14.42 con los valores normalizados $R_f = 1.6$ kΩ y $R_i = 400\,\Omega$, que mantienen la ganancia 4 y desplazan el corte a $1/(2\pi \cdot 1600 \cdot 0.2 \times 10^{-6}) = 497.4$ Hz.
El libro imprime $R_i = 397.5\,\Omega$, que es la cuarta parte de 1.59 kΩ ya redondeado; con $R_f = 1591.5\,\Omega$ el cociente es 397.9 Ω.
La ganancia de cd es $-4$: el circuito invierte, y la especificación se refiere al módulo.
El orden del cálculo importa: $R_f$ interviene en las dos condiciones y $R_i$ sólo en la ganancia, por lo que se fija primero el corte con $R_f$ y después la ganancia con $R_i$.

*Verificación.*
Con los valores normalizados y $\mathbf{V}_i = 1\angle 0^\circ$ V en 500 Hz, por las corrientes del nodo de la entrada inversora, que está a 0 V.
La impedancia de realimentación es $\mathbf{Z}_f = 1600 \parallel (-j1591.5) = 795.8 - j800.0\,\Omega$, y $\mathbf{V}_o = -\mathbf{Z}_f/400 = -1.989 + j2.000$ V, de módulo 2.821 (9.01 dB) y fase de 134.85°.
Ese módulo es $4/\sqrt2 = 2.828$ con un 0.3 % de diferencia, porque 500 Hz queda apenas por encima del corte real, 497.4 Hz, donde vale exactamente 2.828 con fase de 135°.
La corriente de $R_i$ es $1/400 = 2.500$ mA; la de $R_f$, $2.821/1600 = 1.763$ mA, y la de $C_f$, $2.821/1591.5 = 1.772$ mA, en cuadratura con la anterior: $\sqrt{1.763^2 + 1.772^2} = 2.500$ mA, la misma que entra por $R_i$.
Lejos del corte, el módulo es 3.980 en 50 Hz y 0.396 en 5 kHz, una década más arriba, donde ya baja 20 dB/década.

??? example "Código del ejemplo 14.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_12.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_12.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_12.m"
        ```

#### Problema de práctica 14.12: un pasaaltas activo de ganancia 5

Se pide diseñar un filtro pasaaltas con una ganancia de alta frecuencia de 5 y una frecuencia de corte de 2 kHz, con un capacitor de 0.1 µF (p. 647).
Respuesta del libro: $R_i = 800\,\Omega$ y $R_f = 4$ kΩ.

![Figura 14.43 con los valores del problema de práctica 14.12: amplificador operacional inversor con Ri = 795.8 Ω en serie con Ci = 0.1 µF en la entrada y Rf = 3.979 kΩ en la realimentación; la tensión de entrada es Vi y la de salida Vo.](img/cap14/fig-14-43.png)

*Planteo.*
Es el pasaaltas activo de primer orden de la figura 14.43, el dual del ejemplo 14.12: hay dos condiciones (la ganancia y el corte) y el capacitor está dado.

*Ecuaciones.*

$$
\mathbf{H} = -\frac{R_f}{R_i}\,\frac{j\omega R_iC_i}{1 + j\omega R_iC_i},
\qquad
\omega_c = \frac{1}{R_iC_i},
\qquad
|\mathbf{H}(\infty)| = \frac{R_f}{R_i} = 5
$$

*Solución.*
$R_i = 1/(2\pi \cdot 2000 \cdot 0.1 \times 10^{-6}) = 795.8\,\Omega$ y $R_f = 5R_i = 3979\,\Omega$; el libro los redondea a 800 Ω y 4 kΩ, con los que el corte queda en 1989 Hz y la ganancia sigue siendo 5.

*Verificación.*
Los extremos: en cd el capacitor es un abierto y $\mathbf{H}(0) = 0$; a frecuencia infinita es un cortocircuito y queda el inversor de ganancia $-R_f/R_i = -5$.
En el corte, $\omega R_iC_i = 1$ y $|\mathbf{H}| = 5/\sqrt2 = 3.536$.
En ngspice, con un amplificador operacional ideal (ganancia $10^8$) y los valores sin redondear, el módulo vale $5/\sqrt2$ en 2.000 kHz y 4.99999 en 1 MHz.

??? example "Código del problema de práctica 14.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_12.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_12.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_12.m"
        ```

### Pasabanda: pasabajas, pasaaltas e inversor en cascada

![Figura 14.45: filtro activo pasabanda de tres etapas. Etapa 1: pasabajas inversor con R en la entrada y R en paralelo con C1 en la realimentación, que fija ω2. Etapa 2: pasaaltas inversor con R en serie con C2 en la entrada y R en la realimentación, que fija ω1. Etapa 3: inversor con Ri y Rf, que da la ganancia.](img/cap14/fig-14-45.png)

Las tres etapas de la figura 14.45, cada una con un signo menos, dan

$$
\mathbf{H}(\omega) = -\frac{R_f}{R_i}\,\frac{1}{1 + j\omega C_1R}\,\frac{j\omega C_2R}{1 + j\omega C_2R},
\qquad
\omega_2 = \frac{1}{RC_1},
\quad
\omega_1 = \frac{1}{RC_2}
\tag{14.65–14.67}
$$

con $\omega_0 = \sqrt{\omega_1\omega_2}$, $B = \omega_2 - \omega_1$ y $Q = \omega_0/B$ (ecuaciones 14.68 a 14.70).
En la frecuencia central el módulo no es $R_f/R_i$, porque cada etapa atenúa levemente la otra; la **ganancia en la banda** es

$$
K = \frac{R_f}{R_i}\,\frac{\omega_2}{\omega_1 + \omega_2}
\tag{14.73}
$$

El factor $\omega_2/(\omega_1 + \omega_2)$ se obtiene escribiendo (14.65) con las esquinas y evaluando en $\omega_0$:

$$
\mathbf{H}(\omega) = -\frac{R_f}{R_i}\,\frac{j\omega\,\omega_2}{(\omega_1 + j\omega)(\omega_2 + j\omega)}
\tag{14.71}
$$

El producto del denominador es $\omega_1\omega_2 - \omega^2 + j\omega(\omega_1 + \omega_2)$, y en $\omega_0$ su parte real se anula, porque $\omega_0^2 = \omega_1\omega_2$.
Queda $j\omega_0(\omega_1 + \omega_2)$, que se simplifica con el $j\omega_0$ del numerador: el módulo es $(R_f/R_i)\,\omega_2/(\omega_1 + \omega_2)$ y la fase, de 180°, la de las tres inversiones.
Con las esquinas del ejemplo 14.13, 250 y 3000 Hz, el factor vale $3000/3250 = 0.923$.

Se debe tener en cuenta la notación: $\omega_1$ y $\omega_2$ son aquí las **frecuencias de esquina** de cada etapa, no las de media potencia del conjunto.
Coinciden aproximadamente sólo si las dos esquinas están muy separadas; si no, cada factor de primer orden sigue atenuando en la esquina del otro, como muestra el ejemplo siguiente.

### Ejemplo 14.13 del libro: un pasabanda de 250 a 3000 Hz

Diseñar un pasabanda como el de la figura 14.45 (arriba) que deje pasar de 250 Hz a 3000 Hz, con $K = 10$ y $R = 20$ kΩ (p. 647).

![Figura 14.45 con los valores del ejemplo 14.13: en la etapa 1, R = 20 kΩ en la entrada y R = 20 kΩ en paralelo con C1 = 2.653 nF en la realimentación; en la etapa 2, R = 20 kΩ en serie con C2 = 31.83 nF en la entrada y R = 20 kΩ en la realimentación; en la etapa 3, Ri = 10 kΩ y Rf = 108.3 kΩ.](img/cap14/fig-14-45.png)

*Diseño.*
Las esquinas fijan los capacitores:

$$
C_2 = \frac{1}{2\pi f_1R} = \frac{1}{2\pi \cdot 250 \cdot 20\,000} = 31.83\,\text{nF},
\qquad
C_1 = \frac{1}{2\pi f_2R} = 2.653\,\text{nF}
$$

y (14.73), despejada, la ganancia del inversor: $R_f/R_i = K(f_1 + f_2)/f_2 = 10 \cdot 3250/3000 = 10.833$; con $R_i = 10$ kΩ, $R_f = 108.3$ kΩ.

*Evaluación.*
Las tres etapas dan $\mathbf{V}_o/\mathbf{V}_i = -6.897 \times 10^{-3}s/\big[(1 + 6.366 \times 10^{-4}s)(1 + 5.305 \times 10^{-5}s)\big]$.
En la frecuencia central, $f_0 = \sqrt{250 \cdot 3000} = 866.03$ Hz, el módulo es exactamente 10.
En $f = 250$ Hz el primer factor del denominador es $1 + j1$ y el segundo $1 + j0.0833$, y en 3000 Hz son $1 + j12$ y $1 + j1$; en los dos casos

$$
|\mathbf{H}| = 10.833 \cdot 0.7071 \cdot 0.99654 = 7.634,
\qquad
\angle\mathbf{H} = \mp 139.76^\circ
$$

El libro concluye que esas son las frecuencias de corte, pero 7.634 es el 76.3 % de $K$ ($-2.35$ dB), no el 70.7 %.
Las frecuencias de media potencia reales, donde $|\mathbf{H}| = 10/\sqrt2 = 7.071$, son **216.36 Hz y 3466.36 Hz**: el filtro deja pasar una banda de 3250 Hz, más ancha que los 2750 Hz pedidos.
El resultado es razonable para un diseño de primer orden: las esquinas de 250 y 3000 Hz están a poco más de una década, y cada etapa todavía atenúa un 0.35 % en la esquina de la otra, lo que basta para desplazar los puntos de $-3$ dB.
Si se quisiera que los puntos de media potencia cayeran en 250 y 3000 Hz, habría que separar más las esquinas y volver a calcular $K$.

![Gráfica propia: módulo de la función de transferencia del pasabanda activo del ejemplo 14.13 entre 10 Hz y 100 kHz, en escala logarítmica de frecuencia. El máximo, 10, está en 866 Hz. En las esquinas de diseño, 250 y 3000 Hz, el módulo es 7.63; la recta horizontal de 0.707 K = 7.07 corta la curva en 216 Hz y 3466 Hz, las frecuencias de media potencia reales.](img/cap14/grafica-pasabanda-activo.png)

*Verificación.*
Los extremos confirman el tipo de filtro: en cd el capacitor $C_2$ de la segunda etapa es un circuito abierto y $\mathbf{H}(0) = 0$; a frecuencia infinita $C_1$ pone en cortocircuito la realimentación de la primera etapa y $\mathbf{H} \to 0$.
Las tres etapas en ngspice, con amplificadores operacionales ideales (fuentes controladas de ganancia $10^8$) y los elementos sin redondear, dan $|\mathbf{H}| = 7.634$ en 250 y en 3000 Hz, el valor de la evaluación.

??? example "Código del ejemplo 14.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_13.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_13.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_13.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 14.13, p. 648, dice para la tercera etapa «$\mathbf{V}_o = 10.83\mathbf{V}_2$»; debe decir $\mathbf{V}_o = -10.83\mathbf{V}_2$, porque la tercera etapa es un inversor (la expresión siguiente del libro ya lleva el signo menos).

!!! warning "Errata del libro"
    Ejemplo 14.13, p. 648, dice «Sea $j2\pi \times 25°$»; debe decir «Sea $s = j2\pi \times 250$», porque la comprobación se hace en la esquina inferior, 250 Hz (con ese valor $6.366 \times 10^{-4}s = j1$, como sigue en el libro).

!!! warning "Errata del libro"
    Ejemplo 14.13, p. 648, dice «$s = j2\pi \times 3\,000 = j18.849$ kΩ»; debe decir $j18.85$ krad/s, porque $s = j\omega$ es una frecuencia angular, no una resistencia.

!!! warning "Errata del libro"
    Ejemplo 14.13, p. 648, dice que $129.94\angle{-90^\circ}/\big[(12.042\angle 85.24^\circ)(1.4142\angle 45^\circ)\big] = (0.7071)10.791\angle{-18.61^\circ}$; debe decir $(0.7071)10.791\angle{-220.24^\circ}$, es decir $7.630\angle 139.76^\circ$, porque el ángulo del cociente es el del numerador menos los del denominador: $-90^\circ - 85.24^\circ - 45^\circ = -220.24^\circ$.

### Rechazabanda: pasabajas y pasaaltas en paralelo

Un rechazabanda activo se forma sumando, con un amplificador sumador, las salidas de un pasabajas que fija $\omega_1$ y de un pasaaltas que fija $\omega_2$, con $\omega_2 > \omega_1$ (figuras 14.46 y 14.47 del libro): por debajo de $\omega_1$ pasa la señal del pasabajas, por encima de $\omega_2$ la del pasaaltas, y entre las dos ninguna pasa por completo.
Con el pasabajas en $\omega_1$ y el pasaaltas en $\omega_2$,

$$
\mathbf{H}(\omega) = \frac{R_f}{R_i}\left(\frac{1}{1 + j\omega/\omega_1} + \frac{j\omega/\omega_2}{1 + j\omega/\omega_2}\right)
= \frac{R_f}{R_i}\,\frac{1 + j2\omega/\omega_2 + (j\omega)^2/\omega_1\omega_2}{(1 + j\omega/\omega_1)(1 + j\omega/\omega_2)}
$$

En los dos extremos la ganancia es $K = R_f/R_i$ (ecuación 14.76), y en $\omega_0 = \sqrt{\omega_1\omega_2}$ el numerador se reduce a $j2\omega_0/\omega_2$:

$$
|\mathbf{H}(\omega_0)| = \frac{R_f}{R_i}\,\frac{2\omega_1}{\omega_1 + \omega_2}
\tag{14.77}
$$

La muesca es tanto más profunda cuanto más separadas están las esquinas: con $\omega_2 = 10\,\omega_1$ el filtro baja a $0.18K$ en $\omega_0$.
Una muesca angosta y profunda (un $Q$ alto) no se puede lograr así: se requiere un filtro de segundo orden, como el $RLC$ de la sección 14.7.

!!! warning "Errata del libro"
    Ecuación (14.75) y primer paso de (14.77), p. 646, ponen el pasabajas en $\omega_2$ y el pasaaltas en $\omega_1$, con $(j\omega)^2/\omega_1\omega_1$ en el numerador; debe decir el pasabajas en $\omega_1$ y el pasaaltas en $\omega_2$, con $(j\omega)^2/\omega_1\omega_2$, porque así lo fija la figura 14.46, y con las esquinas impresas la ganancia en $\omega_0$ sería $2\omega_2/(\omega_1 + \omega_2) > K$, un pico y no el resultado $2\omega_1/(\omega_1 + \omega_2)$ de (14.77).

#### Problema de práctica 14.13: un rechazabanda activo con $Q = 10$

Se pide diseñar un filtro de muesca como el de la figura 14.47, con $\omega_0 = 20$ krad/s, $K = 5$ y $Q = 10$, usando $R = R_i = 10$ kΩ (p. 648).
Respuesta del libro: $C_1 = 4.762$ nF, $C_2 = 5.263$ nF y $R_f = 50$ kΩ.

![Figura 14.47 del problema de práctica 14.13: la entrada vi alimenta dos etapas inversoras. Arriba, un pasabajas: R en la entrada y R en paralelo con C1 en la realimentación. Abajo, un pasaaltas: R en serie con C2 en la entrada y R en la realimentación. Las dos salidas llegan, cada una por una resistencia Ri, a un sumador inversor con Rf en la realimentación, cuya salida es vo.](img/cap14/fig-14-47.png)

*Planteo.*
El rechazabanda suma un pasabajas, que fija la esquina inferior $\omega_1$, y un pasaaltas, que fija la superior $\omega_2$ (figura 14.46 del libro).
En la figura 14.47, $C_1$ está en la realimentación de la etapa superior, el pasabajas, y $C_2$ en la entrada de la inferior, el pasaaltas.
Las esquinas salen de $\omega_0 = \sqrt{\omega_1\omega_2}$ y $B = \omega_2 - \omega_1 = \omega_0/Q$, y la ganancia de las bandas pasantes es $K = R_f/R_i$ (14.76).

*Ecuaciones.*

$$
B = \frac{\omega_0}{Q},
\qquad
\omega_{1,2} = \mp\frac{B}{2} + \sqrt{\frac{B^2}{4} + \omega_0^2},
\qquad
C_1 = \frac{1}{R\omega_1},
\qquad
C_2 = \frac{1}{R\omega_2},
\qquad
R_f = KR_i
$$

*Solución.*
$B = 20/10 = 2$ krad/s, $\omega_1 = 19.025$ krad/s y $\omega_2 = 21.025$ krad/s; con la aproximación de alta $Q$, $\omega_0 \mp B/2 = 19$ y 21 krad/s, la que usa el libro.
$C_1 = 1/(10^4 \cdot 19\,025) = 5.256$ nF y $C_2 = 1/(10^4 \cdot 21\,025) = 4.756$ nF (5.263 y 4.762 nF con 19 y 21 krad/s); $R_f = 5 \cdot 10 = 50$ kΩ.
El libro asigna los dos capacitores al revés: con $C_1 = 4.762$ nF el pasabajas corta en 21 krad/s, por encima del pasaaltas.

*Verificación.*
Con (14.74), $\mathbf{H} = (R_f/R_i)\big(1/(1 + j\omega RC_1) + j\omega RC_2/(1 + j\omega RC_2)\big)$; en cd vale 5, la ganancia pedida, y también a frecuencia infinita.
En $\omega_0$, con los capacitores hallados, $|\mathbf{H}| = 2\omega_1K/(\omega_1 + \omega_2) = 4.750$: hay muesca, pero de sólo $-0.45$ dB.
Con los capacitores del libro, $|\mathbf{H}(\omega_0)| = 5.250 = 1.05K$: un realce, sin banda rechazada.
Es el límite de primer orden descrito arriba: un $Q$ de 10 fija las esquinas, pero no da una muesca de $Q = 10$.
En ngspice, con amplificadores operacionales ideales (ganancia $10^8$) y los capacitores hallados, $|\mathbf{H}| = 4.7503$ en $\omega_0$.

!!! warning "Errata del libro"
    Problema de práctica 14.13, p. 648, da en la respuesta $C_1 = 4.762$ nF y $C_2 = 5.263$ nF; debe decir $C_1 = 5.263$ nF y $C_2 = 4.762$ nF, porque $C_1$ está en el pasabajas, que fija la esquina inferior de 19 krad/s, y $C_2$ en el pasaaltas, que fija la superior de 21 krad/s; con los valores impresos la ganancia en $\omega_0$ es $1.05K$ y no hay banda rechazada.

??? example "Código del problema de práctica 14.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_13.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_13.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_13.m"
        ```

*Libro: sección 14.8, ecuaciones (14.58)–(14.77), figuras 14.41–14.47, ejemplos 14.12 y 14.13, pp. 642–648.*

## 14.9 Escalamiento

### Calcular con 1 Ω, 1 H y 1 F, y escalar después

Muchos ejemplos del libro usan valores convenientes para el cálculo ($1\,\Omega$, 1 H, 1 F) que no son prácticos; el **escalamiento** permite diseñar con ellos y llevar después el circuito a valores reales.
Los filtros se tabulan así, como **prototipos normalizados** con frecuencia de corte de 1 rad/s y resistencias de 1 Ω.
Hay dos escalamientos, y se pueden combinar:

- **De magnitud (o de impedancia)**: todas las impedancias se multiplican por $K_m$ y la frecuencia no cambia. Como $\mathbf{Z}_R = R$, $\mathbf{Z}_L = j\omega L$ y $\mathbf{Z}_C = 1/j\omega C$ (ecuación 14.78), eso requiere $R' = K_mR$, $L' = K_mL$ y $C' = C/K_m$ (ecuación 14.80). La respuesta en frecuencia no cambia: $\omega_0$, $Q$ y $B$ quedan iguales, y también las ganancias adimensionales (14.2a) y (14.2b).
- **De frecuencia**: la respuesta se desplaza a lo largo del eje de frecuencia, $\omega' = K_f\omega$, manteniendo las impedancias. Para que $j\omega'L' = j\omega L$ se requiere $L' = L/K_f$, y para el capacitor $C' = C/K_f$; $R$ no cambia (ecuaciones 14.82 y 14.83). Las frecuencias resonantes, de esquina y los anchos de banda se multiplican por $K_f$, y $Q$ queda igual (ecuaciones 14.84 y 14.85).

Las dos juntas:

$$
R' = K_mR,
\qquad
L' = \frac{K_m}{K_f}L,
\qquad
C' = \frac{1}{K_mK_f}C,
\qquad
\omega' = K_f\omega
\tag{14.86}
$$

!!! tip "El sistema por unidad es un escalamiento de magnitud"
    Expresar una red en por unidad divide todas las impedancias por $Z_{\text{base}} = V_{\text{base}}^2/S_{\text{base}}$: es un escalamiento de magnitud con $K_m = 1/Z_{\text{base}}$, y por eso no altera ninguna resonancia ni ningún cociente de tensiones.
    Con 132 kV y 100 MVA, $Z_{\text{base}} = 174.24\,\Omega$, y la reactancia de 1000 Ω del banco del ejemplo propio 14.2 vale 5.739 por unidad.

### Origen de las fórmulas de escalamiento

Las dos reglas resultan de exigir que cada impedancia cambie como se pide.

En el escalamiento de magnitud, la impedancia de cada elemento se multiplica por $K_m$ a la misma frecuencia.
Para el inductor, $j\omega L' = K_m\,j\omega L$ da $L' = K_mL$; para el capacitor, $1/j\omega C' = K_m/j\omega C$ da $C' = C/K_m$, de modo que el capacitor se **divide** por el factor.
El producto $L'C' = (K_mL)(C/K_m) = LC$ no cambia, y con él la frecuencia de resonancia:

$$
\omega_0' = \frac{1}{\sqrt{L'C'}} = \frac{1}{\sqrt{LC}} = \omega_0
\tag{14.81}
$$

En el escalamiento de frecuencia, cada elemento debe tener a la frecuencia $K_f\omega$ la impedancia que tenía a $\omega$.
Para el inductor, $jK_f\omega L' = j\omega L$ da $L' = L/K_f$; para el capacitor, $1/(jK_f\omega C') = 1/j\omega C$ da $C' = C/K_f$: los dos se dividen por el factor, y la resistencia, que no depende de la frecuencia, queda igual.
Ahora el producto $L'C'$ es $LC/K_f^2$:

$$
\omega_0' = \frac{1}{\sqrt{(L/K_f)(C/K_f)}} = \frac{K_f}{\sqrt{LC}} = K_f\,\omega_0
\tag{14.84}
$$

Para el $RLC$ en serie, $B' = R/L' = K_fR/L = K_fB$ (ecuación 14.85), y $Q = \omega_0'/B'$ no cambia.
Un error frecuente es multiplicar el capacitor por $K_m$, como la resistencia y el inductor: la impedancia de un capacitor es inversamente proporcional a $C$, y por eso una impedancia mayor requiere un capacitor menor.

### Ejemplo 14.14 del libro: un Butterworth de cuarto orden a 50 kHz

La figura 14.48a) es un pasabajas Butterworth de cuarto orden normalizado ($\omega_c = 1$ rad/s, resistencias de 1 Ω); se pide escalarlo a 50 kHz con resistencias de 10 kΩ (p. 651).

![Figura 14.48: a) filtro pasabajas Butterworth normalizado: fuente vs con resistencia de 1 Ω, capacitor de 0.765 F a tierra, bobina de 1.848 H en serie, capacitor de 1.848 F a tierra, bobina de 0.765 H en serie y carga de 1 Ω, sobre la que se mide vo. b) el mismo filtro escalado: 10 kΩ, 243.5 pF, 58.82 mH, 588.2 pF, una bobina rotulada «24.35 H» (debe decir mH) y 10 kΩ.](img/cap14/fig-14-48.png)

*Planteo.*
El prototipo corta en $\omega_c = 1$ rad/s y se pide que corte en 50 kHz: es un escalamiento de frecuencia, y el factor es el cociente de las dos frecuencias **angulares**.
Las resistencias pasan de 1 Ω a 10 kΩ: es un escalamiento de magnitud.
Se aplican los dos a la vez, con (14.86), a los cuatro elementos reactivos.

*Ecuaciones.*
Cada inductor se multiplica por $K_m/K_f$ y cada capacitor por $1/K_mK_f$:

$$
\frac{K_m}{K_f} = \frac{10^4}{\pi \times 10^5} = 3.1831 \times 10^{-2},
\qquad
\frac{1}{K_mK_f} = \frac{1}{\pi \times 10^9} = 3.1831 \times 10^{-10}
$$

*Solución.*
Los factores son $K_f = 2\pi \cdot 50 \times 10^3 = \pi \times 10^5$ y $K_m = 10^4/1 = 10^4$, y con (14.86):

$$
L_1' = \frac{10^4}{\pi \times 10^5}\,1.848 = 58.82\,\text{mH},
\quad
L_2' = 24.35\,\text{mH},
\quad
C_1' = \frac{0.765}{\pi \times 10^9} = 243.5\,\text{pF},
\quad
C_2' = 588.2\,\text{pF}
$$

*Verificación.*
Resolviendo la escalera, el prototipo tiene $|\mathbf{H}(0)| = 0.5$ (el divisor entre las dos resistencias de 1 Ω) y en $\omega = 1$ rad/s está 3.013 dB por debajo; el circuito escalado da el mismo resultado en 50 kHz.
La comparación se extiende a toda la curva, tomando en el circuito escalado la frecuencia $K_f$ veces mayor que en el prototipo:

| Prototipo, $\omega$ (rad/s) | Escalado, $f$ (kHz) | $\lvert\mathbf{H}\rvert$ en los dos | Respecto de cd (dB) |
|:--|--:|--:|--:|
| 0.5 | 25 | 0.49902 | −0.017 |
| 1 | 50 | 0.35346 | −3.013 |
| 2 | 100 | 0.03120 | −24.096 |
| 10 | 500 | 0.00005 | −79.994 |

Una octava por encima del corte la atenuación es de 24.1 dB y una década por encima, de 80 dB: es la pendiente de $-80$ dB/década de un filtro de cuarto orden.
Otra comprobación es la de las impedancias en el corte, que deben quedar multiplicadas por $K_m$: la bobina de 1.848 H tiene 1.848 Ω en 1 rad/s, y la de 58.82 mH, $2\pi \cdot 50 \times 10^3 \cdot 0.05882 = 18.48$ kΩ en 50 kHz; el capacitor de 0.765 F tiene 1.307 Ω, y el de 243.5 pF, 13.07 kΩ.
Los 3.013 dB, y no 3.010, se deben a que los valores del prototipo están dados con tres decimales.
En ngspice, el circuito escalado con los elementos sin redondear da $|\mathbf{H}| = 0.353461$ en 50 kHz y 0.0312014 en 100 kHz, los valores de la tabla.

??? example "Código del ejemplo 14.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_14.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_14.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_14.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 14.14, p. 651, compara el circuito escalado con el prototipo de la «figura 1.48a)»; debe decir figura 14.48a), porque el prototipo de este ejemplo es el de la figura 14.48a), como dice su enunciado.

!!! warning "Errata del libro"
    Figura 14.48b), p. 651, rotula la segunda bobina con «24.35 H»; debe decir 24.35 mH, porque $L_2' = 0.765 \times 10^4/(\pi \times 10^5) = 0.02435$ H, como calcula el texto del ejemplo.

#### Problema de práctica 14.14: un Butterworth de tercer orden a 10 kHz

El filtro de la figura 14.49 es un pasabajas Butterworth de tercer orden normalizado a $\omega_c = 1$ rad/s; se pide escalarlo a una frecuencia de corte de 10 kHz con capacitores de 15 nF (p. 651).
Respuesta del libro: $R_1' = R_2' = 1\,061$ kΩ, $C_1' = C_2' = 15$ nF, $L' = 33.77$ mH.

![Figura 14.49 del problema de práctica 14.14: la fuente vs, con el + arriba, alimenta una resistencia de 1 Ω en serie; siguen un capacitor de 1 F a tierra, una bobina de 2 H en serie, otro capacitor de 1 F a tierra y la carga de 1 Ω, sobre la que se mide vo.](img/cap14/fig-14-49.png)

*Planteo.*
Hay un escalamiento de frecuencia, de 1 rad/s a $2\pi \cdot 10^4$ rad/s, y uno de magnitud, que no está dado por las resistencias sino por el capacitor: el de 1 F debe quedar en 15 nF.
Se aplican las fórmulas (14.86) del ejemplo 14.14, despejando $K_m$ de la del capacitor.

*Ecuaciones.*

$$
K_f = 2\pi \times 10^4,
\qquad
C' = \frac{C}{K_mK_f}
\;\Rightarrow\;
K_m = \frac{C}{K_fC'},
\qquad
R' = K_mR,
\qquad
L' = \frac{K_m}{K_f}\,L
$$

*Solución.*
$K_f = 62\,831.9$ y $K_m = 1/(62\,831.9 \cdot 15 \times 10^{-9}) = 1061.03$.
Las resistencias de 1 Ω pasan a $R_1' = R_2' = 1061\,\Omega = 1.061$ kΩ, los dos capacitores a 15 nF y la bobina de 2 H a $L' = 1061.03 \cdot 2/62\,831.9 = 33.77$ mH.

*Verificación.*
Las impedancias en el corte quedan multiplicadas por $K_m$: la bobina de 2 H tiene 2 Ω en 1 rad/s, y la de 33.77 mH, $2\pi \cdot 10^4 \cdot 0.03377 = 2122$ Ω en 10 kHz; el capacitor de 1 F tiene 1 Ω, y el de 15 nF, $1/(2\pi \cdot 10^4 \cdot 15 \times 10^{-9}) = 1061$ Ω.
La escalera del prototipo tiene $|\mathbf{H}| = 0.5/\sqrt{1 + \omega^6}$: 0.35355 en $\omega = 1$ y 0.06202 en $\omega = 2$.
En ngspice, el circuito escalado da $|\mathbf{H}| = 0.353553$ en 10 kHz y 0.0620174 en 20 kHz, los mismos valores.

!!! warning "Errata del libro"
    Problema de práctica 14.14, p. 651, da en la respuesta «$R_1' = R_2' = 1\,061$ kΩ»; debe decir 1.061 kΩ, porque con capacitores de 1 F que pasan a 15 nF y $K_f = 2\pi \times 10^4$ resulta $K_m = 1/(15 \times 10^{-9} \cdot 2\pi \times 10^4) = 1061$, y las resistencias de 1 Ω pasan a 1061 Ω.

??? example "Código del problema de práctica 14.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_14.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_14.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_14.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_14.m"
        ```

### Ejemplo propio 14.4: el filtro de quinta armónica a otra frecuencia y a otra tensión

Ejemplo original, con datos supuestos: se parte del filtro del ejemplo propio 14.3 (5.5714 Ω, 150.93 mH, 3.0390 µF; 17.424 Mvar a 132 kV y 50 Hz, sintonizado en $h = 4.7$ con $Q = 40$).

- a) Escalarlo para una red de 60 Hz, conservando el orden de sintonía y la potencia reactiva.
- b) Escalarlo para una barra de 13.2 kV y 50 Hz, conservando la potencia reactiva.
- c) Hacer las dos cosas a la vez.

![Esquema propio: el filtro de quinta y sus tres versiones escaladas, cada una como una rama de la barra a tierra con R, L y C en serie. 132 kV y 50 Hz: 5.5714 Ω, 150.93 mH y 3.0390 µF. 132 kV y 60 Hz: 5.5714 Ω, 125.77 mH y 2.5325 µF. 13.2 kV y 50 Hz: 0.055714 Ω, 1.5093 mH y 303.90 µF. 13.2 kV y 60 Hz: 0.055714 Ω, 1.2577 mH y 253.25 µF. Al pie: todas sintonizadas en h = 4.7, con Q = 40 y 17.424 Mvar, datos supuestos.](img/cap14/esquema-filtro-escalado.png)

El esquema anticipa los resultados de a), b) y c), uno por rama, para compararlos directamente.

*a) Escalamiento de frecuencia.*
Pasar de 50 a 60 Hz con el mismo $h_t$ equivale a desplazar toda la respuesta por $K_f = 1.2$: la sintonía va de 235 a 282 Hz, que es $4.7 \times 60$.
$R$ no cambia, $L' = 150.93/1.2 = 125.77$ mH y $C' = 3.0390/1.2 = 2.5325\,\mu\text{F}$.
Las reactancias a la nueva fundamental son las mismas, así que $X_f$ sigue siendo 1000 Ω y la potencia reactiva 17.424 Mvar; $Q$ no cambia.

*b) Escalamiento de magnitud.*
Para entregar la misma potencia reactiva con una tensión diez veces menor, las impedancias tienen que dividirse por $(132/13.2)^2 = 100$: $K_m = 0.01$.
$R' = 0.055714\,\Omega$, $L' = 1.5093$ mH y $C' = 303.90\,\mu\text{F}$; $X_f = 10\,\Omega$ y $Q_C = 13.2^2/10 = 17.424$ Mvar.
La sintonía (235 Hz) y $Q = 40$ no cambian: en por unidad de cada barra, los dos filtros son idénticos.

*c) Las dos a la vez.*
Con (14.86), $R' = 0.055714\,\Omega$, $L' = (0.01/1.2)\,150.93 = 1.2577$ mH y $C' = 3.0390/(0.01 \cdot 1.2) = 253.25\,\mu\text{F}$: sintonizado en 282 Hz ($h = 4.7$ a 60 Hz), con $Q = 40$ y 17.424 Mvar.

*Verificación.*
Recalculando cada circuito escalado desde sus elementos: la frecuencia de sintonía, $1/2\pi\sqrt{L'C'}$, da 282.00, 235.00 y 282.00 Hz; $Q = \omega_tL'/R'$ da 40.000 en los tres casos; $|X_L - X_C|$ a la fundamental da 1000, 10 y 10 Ω, y $V^2/|X_L - X_C|$, 17.424 Mvar en los tres.
En ngspice, cada rama escalada, alimentada con 1 A, tiene la tensión en fase con la corriente en 282.00, 235.00 y 282.00 Hz, y un módulo de 1000.02, 10.0002 y 10.0002 Ω a su fundamental: la reactancia neta con la resistencia en serie.

*Interpretación.*
En un estudio de armónicas el escalamiento es implícito: se trabaja en por unidad (escalamiento de magnitud) y con el orden armónico $h$ en lugar de la frecuencia (un escalamiento de frecuencia con $K_f = 1/\omega_1$). Por eso las conclusiones de la red de 132 kV, como la resonancia en $h \approx \sqrt{S_{cc}/Q_C}$, se trasladan sin cambios a cualquier nivel de tensión y a redes de 60 Hz.

??? example "Código del ejemplo propio 14.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/propio_14_4.cir"
        ```

    === "Python"

        ```python title="propio_14_4.py"
        --8<-- "src/course/apuntes/cap14/propio_14_4.py"
        ```

    === "Octave"

        ```matlab title="propio_14_4.m"
        --8<-- "src/course/apuntes/cap14/propio_14_4.m"
        ```

*Libro: sección 14.9, ecuaciones (14.78)–(14.86), figuras 14.48 y 14.49, ejemplo 14.14, pp. 648–651.*

## 14.10 Respuesta en frecuencia utilizando PSpice

### El barrido de ca

PSpice obtiene la respuesta en frecuencia con un **barrido de ca** (AC Sweep): resuelve el circuito en estado senoidal estable a una serie de frecuencias de todas las fuentes independientes, entre una frecuencia inicial y una final, en hertz.
Hay tres tipos de barrido:

- **Lineal**: puntos igualmente espaciados; conviene para una banda estrecha, como la que rodea una resonancia.
- **Por octava**: espaciado logarítmico, con un número fijo de puntos por octava (un factor 2).
- **Por década**: espaciado logarítmico, con un número fijo de puntos por década (un factor 10); es el adecuado para los diagramas de Bode.

Un barrido lineal sobre una banda amplia concentra los puntos en un extremo y deja el otro casi vacío.
Para elegir los extremos conviene un bosquejo de la respuesta (las esquinas, la resonancia); en circuitos complicados, prueba y error.
Para graficar se agregan sufijos a la tensión o la corriente: M para la amplitud, P para la fase y dB para $20\log_{10}$ de la amplitud.

En estos apuntes se usa ngspice, que lee la misma descripción de circuito.
El barrido se pide con `.ac lin <puntos> <f_inicio> <f_fin>`, `.ac oct <puntos por octava> …` o `.ac dec <puntos por década> …`, y los resultados se leen con `vm()`, `vp()` y `vdb()`.
Con `meas` se miden directamente un máximo, la frecuencia en que la curva cruza un valor o el valor en una frecuencia dada; es como se verificaron los números de estos apuntes.

### Ejemplo 14.15 del libro: el barrido de un pasabajas $RC$ con carga

Se pide la respuesta en frecuencia del circuito de la figura 14.50, con la salida $v_o$ sobre el capacitor, mediante un barrido de ca (p. 652).

![Figura 14.50: circuito del ejemplo 14.15. Entre los bornes de entrada vs (+ arriba) y los de salida vo (+ arriba), una resistencia de 8 kΩ en serie en la línea superior y, en paralelo con la salida, una resistencia de 1 kΩ y un capacitor de 1 µF.](img/cap14/fig-14-50.png)

*Planteo.*
Antes de simular conviene saber qué debe mostrar la gráfica, para elegir los extremos del barrido y reconocer un resultado erróneo.
El circuito es un divisor de tensión entre la resistencia de 8 kΩ y el paralelo de 1 kΩ con 1 µF: de él se obtienen la ganancia de cd y la frecuencia de corte, y el barrido debe abarcar esa frecuencia.

*Ecuaciones.*
El paralelo de la salida es $\mathbf{Z}_p = 1000/(1 + j\omega \cdot 10^{-3})$, con $RC = 10^3 \cdot 10^{-6} = 10^{-3}$ s, y el divisor da

$$
\mathbf{H}(\omega) = \frac{\mathbf{Z}_p}{8000 + \mathbf{Z}_p} = \frac{1000}{9000 + j8\omega} = \frac{1}{9 + j16\pi \times 10^{-3}f}
$$

con $\omega = 2\pi f$ y $f$ en Hz.

*Solución.*
En el circuito de la figura 14.50 (8 kΩ en serie y, a la salida, 1 µF en paralelo con 1 kΩ), $\mathbf{H} = 1/(9 + j16\pi \times 10^{-3}f)$, con $f$ en Hz: un pasabajas con $H(0) = 1/9 = 0.111$ y corte en $f_c = 9/(16\pi \times 10^{-3}) = 179.05$ Hz.
El corte está donde la parte imaginaria del denominador iguala a la real; allí $H = 0.111/\sqrt2 = 0.0786$ y la fase es de $-45^\circ$.
El libro lo barre en forma lineal de 1 a 1000 Hz con 50 puntos.
El barrido debe mostrar una curva que parte de 0.111 y decrece sin máximos:

| $f$ (Hz) | 1 | 100 | 179.05 | 500 | 1000 |
|:--|--:|--:|--:|--:|--:|
| $H$ | 0.1111 | 0.0970 | 0.0786 | 0.0375 | 0.0196 |
| $20\log_{10}H$ (dB) | −19.08 | −20.26 | −22.10 | −28.53 | −34.16 |
| $\phi$ | −0.32° | −29.18° | −45.00° | −70.30° | −79.85° |

Con 50 puntos entre 1 y 1000 Hz, el paso es de $999/49 = 20.4$ Hz, y sólo 9 puntos quedan por debajo del corte: el barrido lineal alcanza para una gráfica en escala lineal como la del libro, pero para un diagrama de Bode corresponde uno por década.

*Verificación.*
Por el equivalente de Thevenin visto desde el capacitor, sin escribir el divisor con impedancias.
La tensión de circuito abierto es el divisor resistivo, $\mathbf{V}_{Th} = \mathbf{V}_s \cdot 1/(8 + 1) = \mathbf{V}_s/9$, y la resistencia, $R_{Th} = 8 \parallel 1 = 0.8889$ kΩ.
El capacitor queda en un circuito $RC$ simple con $\tau = R_{Th}C = 0.8889$ ms: la ganancia de cd es $1/9$ y $\omega_c = 1/\tau = 1125$ rad/s, es decir $f_c = 1125/2\pi = 179.05$ Hz.
La resistencia de carga de 1 kΩ baja la ganancia de 1 a $1/9$ y sube el corte nueve veces respecto del $RC$ sin carga, $1/(2\pi \cdot 8000 \cdot 10^{-6}) = 19.9$ Hz.

??? example "Código del ejemplo 14.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_15.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_15.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_15.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 14.15, p. 653, dice $\mathbf{H}(\omega) = 1/(9 + j16\pi \times 10^{-3})$; debe decir $1/(9 + j16\pi \times 10^{-3}f)$, porque sin la frecuencia la expresión es una constante; se obtiene de la línea anterior del libro, $1000/(9000 + j\omega 8)$, con $\omega = 2\pi f$.

!!! warning "Errata del libro"
    Ejemplo 14.15, p. 652, dice «la tensión de salida vs»; debe decir de entrada, porque $v_s$ es la fuente que excita el circuito, mientras que la salida es $v_o$, la tensión del capacitor.

#### Problema de práctica 14.15: el barrido de una red de adelanto

Se pide la respuesta en frecuencia del circuito de la figura 14.53 con un barrido lineal de 1 Hz a 1000 Hz con 100 puntos (p. 653).
Respuesta del libro: los diagramas de la figura 14.54, con el módulo de la salida entre 0.25 V y 1 V y la fase con un máximo cercano a 37°.

![Figura 14.53 del problema de práctica 14.15: entre el borne de entrada + de vs y el de salida + de vo hay, en serie, un capacitor de 1 µF en paralelo con una resistencia de 6 kΩ; la salida se toma sobre una resistencia de 2 kΩ a la línea inferior, común a la entrada y a la salida.](img/cap14/fig-14-53.png)

*Planteo.*
El barrido de ngspice da la curva; para saber qué debe mostrar se escribe antes la función de transferencia: un divisor entre la impedancia del paralelo de 6 kΩ y 1 µF, $\mathbf{Z}_1 = 6000/(1 + j\omega \cdot 6 \times 10^{-3})$, y la resistencia de 2 kΩ.

*Ecuaciones.*

$$
\mathbf{H} = \frac{2000}{2000 + \mathbf{Z}_1} = 0.25\,\frac{1 + j\omega/\omega_z}{1 + j\omega/\omega_p},
\qquad
\omega_z = \frac{1}{6000 \cdot 10^{-6}} = 166.7\ \text{rad/s},
\qquad
\omega_p = \frac{8000}{6000 \cdot 2000 \cdot 10^{-6}} = 666.7\ \text{rad/s}
$$

*Solución.*
$\mathbf{H}(0) = 2/8 = 0.25$ (el capacitor abierto) y $\mathbf{H}(\infty) = 1$ (el capacitor en cortocircuito); el cero está en $f_z = 26.53$ Hz y el polo en $f_p = 106.10$ Hz: es una red de adelanto de fase.
La fase es máxima en $\sqrt{\omega_z\omega_p} = 333.3$ rad/s, es decir 53.05 Hz, donde vale $\tan^{-1}2 - \tan^{-1}0.5 = 36.87^\circ$ y $|\mathbf{H}| = \sqrt{0.25 \cdot 1} = 0.5$.
En 1 Hz, $|\mathbf{H}| = 0.2502$, y en 1 kHz, $0.9948\angle 4.54^\circ$: con 1 V de entrada, la curva del módulo va de 0.25 V a casi 1 V, como la figura 14.54.

*Verificación.*
En ngspice, con un barrido lineal de 1 a 1001 Hz en pasos de 0.01 Hz (más fino que los 100 puntos del libro, para leer el máximo de la fase sin error de muestreo), $|\mathbf{H}| = 0.250166$ en 1 Hz, 0.994768 en 1 kHz, la fase en 1 kHz es $4.537^\circ$ y el máximo de la fase, $36.870^\circ$.

??? example "Código del problema de práctica 14.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_15.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_15.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_15.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_15.m"
        ```

### Ejemplo 14.16 del libro: un resonante en serie en ngspice

Se piden los diagramas de Bode de la tensión del capacitor de 4 µF en el circuito de la figura 14.55 del libro (p. 654): una fuente de 10 V de ca en serie con 2 Ω y 10 mH.

![Figura 14.55: esquema de PSpice del ejemplo 14.16. La fuente de ca V1 (ACMAG = 10 V, ACPHASE = 0) alimenta en serie R1 = 2 Ω y L1 = 10 mH; el capacitor C1 = 4u (4 µF) va del extremo de L1 a la tierra, nodo 0, y un marcador de tensión V señala el nodo superior de C1.](img/cap14/fig-14-55.png)

$\omega_0 = 1/\sqrt{10^{-2} \cdot 4 \times 10^{-6}} = 5$ krad/s, es decir $f_0 = 795.77$ Hz, y $Q = \omega_0L/R = 25$; el libro barre por década de 300 a 3000 Hz con 50 puntos por década, y sus diagramas confirman la resonancia en 795.8 Hz.

En ngspice, la descripción es:

```text
ejemplo 14.16
V1 1 0 ac 10
R1 1 2 2
L1 2 3 10m
C1 3 0 4u
.ac dec 50 300 3000
.end
```

*Resultados.*
En la resonancia, $|\mathbf{V}_C| = QV_m = 250$ V, es decir $20\log_{10}250 = 47.96$ dB; la fase de $\mathbf{V}_C$ pasa por $-90^\circ$ en 795.77 Hz.
El máximo de $|\mathbf{V}_C|$ es 250.05 V en 795.46 Hz, apenas por debajo de $f_0$, como en el ejemplo 14.7.

*Lo que el barrido del libro no muestra.*
Con 50 puntos por década, dos puntos vecinos están a un factor $10^{1/50} = 1.047$: junto al pico, entre 789.1 y 826.3 Hz, hay 37.2 Hz, más que el ancho de banda del circuito, $B = f_0/Q = 31.8$ Hz.
La muestra más alta del barrido está en 789.1 Hz con 47.32 dB: el pico dibujado queda 0.64 dB por debajo del real.
Para medir un pico agudo hay que usar un barrido lineal estrecho alrededor de $f_0$, o muchos más puntos por década.

*Verificación.*
El barrido del libro (`.ac dec 50 300 3000`) da en ngspice un máximo de 47.319 dB en 789.08 Hz.
Un barrido `.ac lin 200001 700 900` (un punto cada milésimo de hertz) da 250.000 V en 795.7747 Hz, la fase de $-90^\circ$ en 795.7747 Hz y el máximo de 250.05 V en 795.456 Hz, que coinciden con $f_0 = 1/2\pi\sqrt{LC}$ y con $\omega_0\sqrt{1 - 1/2Q^2}$.

??? example "Código del ejemplo 14.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_16.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_16.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_16.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 14.16, p. 654, dice $f_0 = \omega/2\pi = 795.8$ Hz; debe decir $f_0 = \omega_0/2\pi$, porque la frecuencia que se convierte a hertz es la resonante, $\omega_0 = 5$ krad/s, de la misma línea.

#### Problema de práctica 14.16: los diagramas de Bode de un $RLC$ en paralelo

Se piden con ngspice los diagramas de Bode de $V_o$ en la red de la figura 14.57, de 1 kHz a 100 kHz con 20 puntos por década (p. 655).
Respuesta del libro: los diagramas de la figura 14.58, con un pico de 60 dB cerca de 8 kHz y la fase de 90° a $-90^\circ$.

![Figura 14.57 del problema de práctica 14.16: una fuente de corriente de 1∠0° A, con la flecha hacia arriba, alimenta en paralelo una bobina de 0.4 mH, un capacitor de 1 µF y una resistencia de 1 kΩ, sobre la que se mide Vo.](img/cap14/fig-14-57.png)

*Planteo.*
Es el resonante en paralelo de la sección 14.6, excitado con 1 A: $\mathbf{V}_o$ es la impedancia del paralelo, en volts por ampere.

*Ecuaciones.*

$$
\mathbf{V}_o = \frac{1}{1/R + j\omega C + 1/(j\omega L)},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
Q = R\sqrt{\frac{C}{L}},
\qquad
B = \frac{1}{RC}
$$

*Solución.*
$\omega_0 = 1/\sqrt{0.4 \times 10^{-3} \cdot 10^{-6}} = 50$ krad/s, $f_0 = 7.958$ kHz; allí $\mathbf{V}_o = R \cdot 1\ \text{A} = 1000$ V, 60 dB.
$Q = 1000\sqrt{10^{-6}/0.4 \times 10^{-3}} = 50$ y $B = 1/(1000 \cdot 10^{-6}) = 1000$ rad/s, es decir 159.15 Hz.
En 1 kHz domina la bobina: $|\mathbf{V}_o| = 8.14$ dB con fase $89.85^\circ$; en 100 kHz domina el capacitor: 4.09 dB con fase $-89.91^\circ$.

*Verificación.*
En $\omega_0$, $\omega_0L = 1/\omega_0C = 20\,\Omega$: las corrientes de la bobina y del capacitor son de 50 A, $Q$ veces la de la resistencia, y se cancelan.
En ngspice, el barrido con 20 000 puntos por década (para medir el pico y los cruces sin error de interpolación) da la fase nula en 7.9577 kHz, un máximo de 60.000 dB, $B = 159.16$ Hz, 8.143 dB y $89.854^\circ$ en 1 kHz y 4.092 dB y $-89.908^\circ$ en 100 kHz.

??? example "Código del problema de práctica 14.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_16.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_16.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_16.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_16.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_16.m"
        ```

*Libro: sección 14.10, figuras 14.50–14.58, ejemplos 14.15 y 14.16, pp. 652–655.*

## 14.11 Computación con MATLAB

MATLAB describe un sistema por los coeficientes del numerador y del denominador de $\mathbf{H}(s)$, en potencias decrecientes de $s$, y con ellos:

- `bode(num, den)` dibuja los diagramas de Bode, eligiendo automáticamente el intervalo y los puntos; para el ejemplo 14.3, `num = [200 0]` y `den = [1 12 20]`, porque $\mathbf{H} = 200s/(s^2 + 12s + 20)$ (figura 14.59 del libro);
- `step(num, den)` dibuja la **respuesta escalón**, la salida cuando la entrada es el escalón unitario; el libro la aplica a $12/(s^2 + 3s + 12)$, un sistema subamortiguado con $\omega_n = 3.464$ rad/s y $\zeta = 0.433$, cuya respuesta tiene un sobrepaso del 22 % en $t = 1.006$ s (figura 14.60);
- `y = lsim(num, den, x, t)` calcula la respuesta a una entrada cualquiera $x(t)$ dada en los instantes $t$; el libro calcula la de $(s + 4)/(s^3 + 2s^2 + 5s + 10)$ a $x(t) = 10e^{-t}$ (figura 14.61).

En Python, el módulo `scipy.signal` tiene funciones equivalentes (`bode`, `step`, `lsim`), y las gráficas propias de estos apuntes evalúan directamente $\mathbf{H}(j\omega)$ con números complejos.
La respuesta escalón y `lsim` adelantan los capítulos 15 y 16 del libro, donde $s$ pasa a ser la variable de Laplace.

!!! warning "Errata del libro"
    Pie de la figura 14.61, p. 657, dice $\mathbf{H}(s) = (s + 4)/(s^2 + 2s^2 + 5s + 10)$; debe decir $(s + 4)/(s^3 + 2s^2 + 5s + 10)$, porque el denominador es de tercer grado, como el vector `den = [1 2 5 10]` del texto.

*Libro: sección 14.11, figuras 14.59–14.61, pp. 655–657.*

## 14.12 Aplicaciones

Los resonantes y los filtros están en la electrónica, las comunicaciones y los sistemas de potencia; el libro da como ejemplo un rechazabanda en la frecuencia de la red para quitar el zumbido que se introduce en circuitos electrónicos.
Desarrolla una aplicación de resonancia y dos de filtros.

### 14.12.1 Receptor de radio

Un receptor de AM necesita un resonante (un pasabanda) para elegir una emisora entre todas las que capta la antena.
El receptor **superheterodino** de la figura 14.62 del libro evita tener que resintonizar todas las etapas: un **mezclador** combina la señal elegida con la de un **oscilador local**, sintonizado junto con la etapa de RF (los dos capacitores variables giran con un mismo eje), y produce la suma y la diferencia de las dos frecuencias.
El oscilador va siempre 455 kHz por encima de la emisora, de modo que la diferencia es una **frecuencia intermedia** (FI) fija de 455 kHz, en la que trabajan todas las etapas siguientes; el detector extrae después el audio.
En la figura, una emisora de 800 kHz y un oscilador de 1255 kHz dan 2055 kHz y 455 kHz.

!!! warning "Errata del libro"
    Sección 14.12.1, p. 658, da 445 kHz para la FI; debe decir 455 kHz, porque es el valor de la figura 14.62 y la diferencia $1255 - 800$ del mismo párrafo.

!!! warning "Errata del libro"
    Sección 14.12.1, p. 658, dice «señal entrante de 1 255 kHz» y «(1 225 + 800 = 2 055 kHz)»; debe decir señal entrante de 800 kHz, oscilador local de 1255 kHz y $1255 + 800 = 2055$ kHz, porque así lo muestra la figura 14.62 y $1225 + 800$ es 2025.

### Ejemplo 14.17 del libro: el capacitor variable de un sintonizador de AM

El sintonizador de la figura 14.63 es un $LC$ en paralelo con $L = 1\,\mu\text{H}$; se pide el intervalo de valores de $C$ que cubre la banda de AM, de 540 a 1600 kHz (p. 659).

![Figura 14.63: sintonizador del ejemplo 14.17. Entre la antena y tierra, un capacitor variable C y una bobina L en paralelo forman el sintonizador; en paralelo con ellos está la resistencia de entrada R del amplificador de RF, A, encerrado en un recuadro de trazos.](img/cap14/fig-14-63.png)

*Planteo.*
El circuito es el resonante en paralelo de la sección 14.6, con la resistencia de entrada del amplificador en el lugar de $R$.
La emisora elegida es aquella cuya frecuencia coincide con la de resonancia, que no depende de $R$: se despeja $C$ de $\omega_0 = 1/\sqrt{LC}$ y se evalúa en los dos extremos de la banda.

*Ecuaciones.*

$$
f_0 = \frac{1}{2\pi\sqrt{LC}}
\quad\Rightarrow\quad
C = \frac{1}{4\pi^2f_0^2L}
$$

*Solución.*
El sintonizador es un $LC$ en paralelo con $L = 1\,\mu\text{H}$; para cubrir la banda de AM, de 540 a 1600 kHz, $C = 1/(4\pi^2f_0^2L)$ debe variar entre 9.9 nF (en 1600 kHz) y 86.9 nF (en 540 kHz).
El extremo alto de la banda corresponde al capacitor menor y el bajo, al mayor.
Como $f_0 \propto 1/\sqrt C$, un factor de 2.96 en frecuencia requiere un factor de 8.8 en capacidad ($2.963^2 = 8.78$).

*Verificación.*
En resonancia las dos reactancias son iguales, y se calculan por separado.
En 1600 kHz, $\omega_0L = 2\pi \cdot 1.6 \times 10^6 \cdot 10^{-6} = 10.05\,\Omega$ y $1/\omega_0C = 1/(2\pi \cdot 1.6 \times 10^6 \cdot 9.895 \times 10^{-9}) = 10.05\,\Omega$; en 540 kHz las dos valen 3.393 Ω, con $C = 86.87$ nF.
En el otro sentido, los valores redondeados a 9.9 y 86.9 nF resuenan en 1599.6 y 539.9 kHz.
En ngspice, cada capacitor sin redondear con la bobina de 1 µH, en paralelo con una resistencia supuesta de 10 kΩ (la resonancia no depende de ella), pone la tensión en fase con la corriente de la fuente en 1600.0 y 540.0 kHz.

??? example "Código del ejemplo 14.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_17.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_17.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_17.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_17.m"
        ```

#### Problema de práctica 14.17: el capacitor variable de un sintonizador de FM

El sintonizador de un receptor de FM, de 88 a 108 MHz, es un $RLC$ en paralelo con una bobina de 4 µH; se pide el intervalo de valores del capacitor variable que cubre la banda (p. 659).
Respuesta del libro: de 0.543 pF a 0.818 pF.

![Figura 14.63 con los valores del problema de práctica 14.17: entre la antena y tierra, el capacitor variable C y la bobina L = 4 µH en paralelo forman el sintonizador, en paralelo con la resistencia de entrada R del amplificador de RF.](img/cap14/fig-14-63.png)

*Planteo.*
Como en el ejemplo 14.17, la emisora elegida es la de la frecuencia de resonancia, que no depende de $R$: se despeja $C$ de $f_0 = 1/(2\pi\sqrt{LC})$ en los dos extremos de la banda.

*Ecuaciones.*

$$
C = \frac{1}{4\pi^2f_0^2L}
$$

*Solución.*
En 108 MHz, $C = 1/(4\pi^2 \cdot (108 \times 10^6)^2 \cdot 4 \times 10^{-6}) = 0.543$ pF; en 88 MHz, 0.818 pF.
El extremo alto de la banda corresponde al capacitor menor; como la frecuencia varía en un factor $108/88 = 1.227$, la capacidad varía en $1.227^2 = 1.506$.

*Verificación.*
En resonancia las dos reactancias son iguales: en 108 MHz, $\omega_0L = 2\pi \cdot 108 \times 10^6 \cdot 4 \times 10^{-6} = 2714.3\,\Omega$ y $1/\omega_0C = 1/(2\pi \cdot 108 \times 10^6 \cdot 0.5429 \times 10^{-12}) = 2714.3\,\Omega$.
En ngspice, cada capacitor sin redondear con la bobina de 4 µH, en paralelo con una resistencia supuesta de 10 kΩ, pone la tensión en fase con la corriente de la fuente en 108.000 y 88.000 MHz.

??? example "Código del problema de práctica 14.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_17.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_17.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_17.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_17.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_17.m"
        ```

### 14.12.2 Teléfono de tonos por teclas

Cada tecla de un teléfono de tonos genera la suma de dos senoides, una del **grupo bajo** (697, 770, 852 o 941 Hz, según la fila) y otra del **grupo alto** (1209, 1336 o 1477 Hz, según la columna); la tecla 6, por ejemplo, da 770 y 1477 Hz.
En la central, un pasabajas y un pasaaltas separan los dos grupos, unos limitadores convierten cada tono en onda cuadrada, y siete pasabandas, uno por tono, seguidos de detectores, identifican el par (figura 14.65 del libro).

### Ejemplo 14.18 del libro: el pasabanda de 770 Hz

Se pide diseñar el pasabanda BP2 de la figura 14.65 del libro, centrado en 770 Hz, con un $RLC$ en serie y la resistencia de 600 Ω de los circuitos telefónicos (p. 661).
El libro remite al circuito genérico de la figura 14.35; el esquema propio lo dibuja con estos valores.

![Esquema propio del ejemplo 14.18: pasabanda RLC en serie BP2. Una fuente vi, con el + arriba, alimenta en serie una bobina L = 0.616 H y un capacitor C = 69.36 nF; una resistencia R = 600 Ω va de ahí a la línea inferior, y la salida vo, + arriba, se toma sobre R. Al pie: centro en 770 Hz, de 697 a 852 Hz.](img/cap14/esquema-ejemplo-14-18.png)

*Planteo.*
El enunciado no da el ancho de banda: el libro lo toma entre los tonos vecinos del grupo bajo, 697 y 852 Hz, como frecuencias de media potencia.
Con eso el diseño es el del ejemplo 14.11: el ancho de banda determina $L$ y la frecuencia central, $C$.

*Ecuaciones.*

$$
B = 2\pi(f_2 - f_1),
\qquad
L = \frac{R}{B},
\qquad
C = \frac{1}{4\pi^2f_0^2L}
$$

*Solución.*
El pasabanda BP2 (770 Hz) se hace con un $RLC$ en serie y la resistencia de 600 Ω de los circuitos telefónicos; si se le pide dejar pasar de 697 a 852 Hz, $B = 2\pi(852 - 697) = 973.9$ rad/s, $L = R/B = 0.616$ H y $C = 1/(4\pi^2 \cdot 770^2 L) = 69.36$ nF.
El factor de calidad es $Q = \omega_0/B = 4838.1/973.9 = 4.97$, que no llega a 10.
Las dos condiciones no son del todo compatibles: la frecuencia central de un $RLC$ es la media geométrica de las de media potencia, y $\sqrt{697 \cdot 852} = 770.6$ Hz, no 770.
Con los elementos obtenidos, (14.33) da frecuencias de media potencia en 696.4 y 851.4 Hz: el ancho es de 155 Hz, como se pidió, y el centro está en 770 Hz.

*Verificación.*
Se evalúa el módulo de (14.54) con $R = 600\,\Omega$, $L = 0.616$ H y $C = 69.36$ nF en los cuatro tonos del grupo bajo y en el más bajo del grupo alto:

| $f$ (Hz) | 697 | 770 | 852 | 941 | 1209 |
|:--|--:|--:|--:|--:|--:|
| $H$ | 0.710 | 1.000 | 0.705 | 0.446 | 0.211 |
| $20\log_{10}H$ (dB) | −2.97 | 0.00 | −3.04 | −7.01 | −13.52 |

En 770 Hz, $\omega_0L = 1/\omega_0C = 2980\,\Omega$ y la salida es la entrada.
En ngspice, el barrido del circuito con los elementos sin redondear da la resonancia en 770.00 Hz y $H = 0.7071$ en 696.39 y 851.39 Hz, los valores de (14.33).
Los tonos vecinos se atenúan sólo 3 dB: con el ancho de banda elegido por el libro, un único circuito de segundo orden distingue poco un tono del siguiente, y por eso la figura 14.65 pone detectores después de los filtros.

??? example "Código del ejemplo 14.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_18.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_18.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_18.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_18.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_18.m"
        ```

!!! warning "Errata del libro"
    Encabezado de la p. 660, dice «14.11.2 Teléfono de tonos por teclas»; debe decir 14.12.2, porque es la segunda aplicación de la sección 14.12.

#### Problema de práctica 14.18: el pasabanda BP6 de 1336 Hz

Se pide repetir el ejemplo 14.18 para el pasabanda BP6 (p. 661).
Respuesta del libro: 0.356 H y 39.83 nF.

![Figura 14.35 con los valores del problema de práctica 14.18: la fuente vi(t), con el + arriba, alimenta en serie una bobina L = 0.3563 H y un capacitor C = 39.83 nF; la resistencia R = 600 Ω va de ahí a la línea inferior, y la salida vo(t), + arriba, se toma sobre R.](img/cap14/fig-14-35.png)

*Planteo.*
El BP6 deja pasar el tono de 1336 Hz del grupo alto; como en el ejemplo 14.18, su ancho de banda se toma entre los tonos vecinos del mismo grupo, 1209 y 1477 Hz, y el filtro es un $RLC$ en serie con la salida sobre $R = 600\,\Omega$.

*Ecuaciones.*

$$
B = 2\pi(f_2 - f_1),
\qquad
L = \frac{R}{B},
\qquad
C = \frac{1}{4\pi^2f_0^2L}
$$

*Solución.*
$B = 2\pi(1477 - 1209) = 1683.9$ rad/s, $L = 600/1683.9 = 0.3563$ H y $C = 1/(4\pi^2 \cdot 1336^2 \cdot 0.3563) = 39.83$ nF.
$Q = \omega_0/B = 8394.3/1683.9 = 4.985$.
Como en el ejemplo 14.18, las dos condiciones no son del todo compatibles: $\sqrt{1209 \cdot 1477} = 1336.3$ Hz, no 1336.

*Verificación.*
Con los elementos hallados, (14.33) da las frecuencias de media potencia en 1208.70 y 1476.70 Hz: el ancho es de 268 Hz, como se pidió, y su media geométrica es 1336 Hz.
El módulo de $\mathbf{H} = R/\big(R + j(\omega L - 1/\omega C)\big)$ vale 0.708 en 1209 Hz, 1 en 1336 Hz, 0.706 en 1477 Hz y 0.270 ($-11.37$ dB) en 941 Hz, el tono más alto del grupo bajo.
En ngspice, el barrido del circuito con los elementos sin redondear da la resonancia en 1336.00 Hz y $H = 0.7071$ en 1208.70 y 1476.70 Hz.

??? example "Código del problema de práctica 14.18"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_18.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_18.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_18.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_18.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_18.m"
        ```

### 14.12.3 Red de separación

La **red de separación** (crossover) de la figura 14.66 del libro reparte la salida de un amplificador entre un altavoz de agudos (tweeter, de unos 3 kHz a 20 kHz) y uno de graves (woofer, hasta unos 3 kHz).
Con los altavoces modelados como resistencias, el de agudos recibe la señal a través de un capacitor (un pasaaltas $RC$) y el de graves a través de una bobina (un pasabajas $RL$):

$$
\mathbf{H}_1 = \frac{j\omega R_1C}{1 + j\omega R_1C},
\qquad
\mathbf{H}_2 = \frac{R_2}{R_2 + j\omega L}
\tag{14.87, 14.88}
$$

Se eligen los elementos para que las dos frecuencias de corte coincidan en la **frecuencia de cruce** $f_c$.

### Ejemplo 14.19 del libro: una red de separación con cruce en 2.5 kHz

En la red de separación de la figura 14.66 los dos altavoces son resistencias de 6 Ω; se piden $C$ y $L$ para que la frecuencia de cruce sea de 2.5 kHz (p. 662).

![Figura 14.66: red de separación del ejemplo 14.19. a) Un canal de un amplificador estéreo alimenta el altavoz de alta frecuencia S1 a través de un capacitor C y el de baja frecuencia S2 a través de una bobina L. b) Modelo equivalente: una fuente Vs, con el + arriba, alimenta dos ramas en paralelo, C en serie con R1 (tensión V1 sobre R1) y L en serie con R2 (tensión V2 sobre R2).](img/cap14/fig-14-66.png)

*Planteo.*
Las dos ramas están en paralelo sobre la fuente, de modo que cada una es un divisor de tensión independiente de la otra: un pasaaltas $RC$ con la salida en $R_1$ y un pasabajas $RL$ con la salida en $R_2$.
Se iguala a $2\pi f_c$ la frecuencia de corte de cada una.

*Ecuaciones.*
De (14.87) y (14.88), las frecuencias de corte son las de la tabla de la sección 14.7:

$$
\omega_c = \frac{1}{R_1C} = \frac{R_2}{L}
\quad\Rightarrow\quad
C = \frac{1}{2\pi f_cR_1},
\qquad
L = \frac{R_2}{2\pi f_c}
$$

*Solución.*
Con altavoces de 6 Ω y cruce en 2.5 kHz, $C = 1/(2\pi f_cR_1) = 10.61\,\mu\text{F}$ y $L = R_2/2\pi f_c = 382\,\mu\text{H}$.
En la frecuencia de cruce las dos reactancias valen 6 Ω, lo mismo que cada altavoz, y cada rama entrega $1/\sqrt2$ de la tensión de la fuente.
Una década por debajo y una por encima, el reparto es el siguiente:

| $f$ (Hz) | 250 | 2500 | 25 000 |
|:--|--:|--:|--:|
| $H_1$ (agudos) | 0.0995 | 0.7071 | 0.9950 |
| $H_2$ (graves) | 0.9950 | 0.7071 | 0.0995 |

*Verificación.*
Por la impedancia que ve el amplificador, que no interviene en el diseño.
En 2.5 kHz las ramas son $6 - j6\,\Omega$ y $6 + j6\,\Omega$; su producto es $36 + 36 = 72$ y su suma 12, de modo que el paralelo vale $72/12 = 6\,\Omega$, resistivo.
El mismo cálculo en 250 Hz y en 25 kHz da también 6 Ω: como $L/C = 381.97 \times 10^{-6}/10.610 \times 10^{-6} = 36 = R^2$, la red presenta al amplificador una carga de 6 Ω a toda frecuencia.
La potencia se reparte sin pérdida, porque $H_1^2 + H_2^2 = 0.0099 + 0.9901 = 1$ en 250 Hz y $0.5 + 0.5 = 1$ en el cruce.
En ngspice, con los elementos sin redondear, cada rama cae a $1/\sqrt2$ de la tensión de la fuente en 2500.0 Hz.

??? example "Código del ejemplo 14.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/ejemplo_14_19.cir"
        ```

    === "Python"

        ```python title="ejemplo_14_19.py"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_19.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_14_19.m"
        --8<-- "src/course/apuntes/cap14/ejemplo_14_19.m"
        ```

*Más allá del libro.*
Con $R_1 = R_2$ y el mismo $f_c$, las dos funciones suman exactamente 1 a toda frecuencia ($\mathbf{H}_1 + \mathbf{H}_2 = 1$), y también la potencia total: $|\mathbf{H}_1|^2 + |\mathbf{H}_2|^2 = 1$.
En el cruce, cada altavoz recibe la mitad de la potencia, y entre los dos reproducen el espectro completo sin hueco ni realce.

!!! warning "Errata del libro"
    Pie de la figura 14.67, p. 662, cita la red de separación de la figura 14.63; debe decir figura 14.66, porque la 14.63 es el sintonizador del ejemplo 14.17.

#### Problema de práctica 14.19: una red de separación con altavoces de 8 Ω

Si cada altavoz de la figura 14.66 tiene una resistencia de 8 Ω y $C = 10\,\mu\text{F}$, se piden $L$ y la frecuencia de cruce (p. 663).
Respuesta del libro: 0.64 mH y 1.989 kHz.

![Figura 14.66 con los valores del problema de práctica 14.19: en el modelo b), la fuente Vs alimenta dos ramas en paralelo, C = 10 µF en serie con R1 = 8 Ω y L = 0.64 mH en serie con R2 = 8 Ω.](img/cap14/fig-14-66.png)

*Planteo.*
A diferencia del ejemplo 14.19, el dato es el capacitor y no la frecuencia: el pasaaltas $RC$ fija el cruce, y la bobina se elige para que el pasabajas $RL$ corte en la misma frecuencia.

*Ecuaciones.*

$$
\omega_c = \frac{1}{R_1C},
\qquad
\frac{R_2}{L} = \omega_c
\;\Rightarrow\;
L = R_1R_2C
$$

*Solución.*
$\omega_c = 1/(8 \cdot 10 \times 10^{-6}) = 12\,500$ rad/s, es decir $f_c = 1989.4$ Hz = 1.989 kHz, y $L = 8 \cdot 8 \cdot 10 \times 10^{-6} = 0.64$ mH.

*Verificación.*
En el cruce las dos reactancias valen 8 Ω: $1/(2\pi \cdot 1989.4 \cdot 10^{-5}) = 8.000\,\Omega$ y $2\pi \cdot 1989.4 \cdot 0.64 \times 10^{-3} = 8.000\,\Omega$, iguales a cada altavoz, y cada rama entrega $1/\sqrt2$ de la tensión de la fuente.
Como $L/C = 0.64 \times 10^{-3}/10^{-5} = 64 = R^2$, la red presenta al amplificador una carga de 8 Ω a toda frecuencia, como la de 6 Ω del ejemplo 14.19.
En ngspice, cada rama cae a $1/\sqrt2$ de la tensión de la fuente en 1989.44 Hz.

??? example "Código del problema de práctica 14.19"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_19.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_14_19.py"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_19.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_14_19.m"
        --8<-- "src/course/apuntes/cap14/problema_de_practica_14_19.m"
        ```

### En las redes de potencia

Las mismas ideas aparecen en la red, con frecuencias mucho más bajas y potencias mucho mayores:

- **Filtros de armónicas**: los filtros sintonizados de la sección 14.7, a menudo varios en paralelo (quinta, séptima, undécima) y un filtro amortiguado (un pasaaltas) para las órdenes superiores.
- **Barrido de frecuencia**: el gráfico de $|\mathbf{Z}(h)|$ de una barra, como el de las secciones 14.6 y 14.7, es la herramienta básica de un estudio de armónicas, y se repite para cada configuración de la red.
- **Medición**: los transformadores de medida, los relés y las unidades de medición fasorial filtran sus señales (el antialiasing de la sección 14.4) y deben medir correctamente la fundamental cuando la frecuencia de la red se aparta de 50 Hz.
- **Onda portadora**: las líneas de alta tensión llevan señales de comunicación de decenas o cientos de kHz; unas trampas de onda (resonantes en paralelo en serie con la línea) las retienen dentro del tramo, mientras dejan pasar los 50 Hz.

*Libro: sección 14.12, ecuaciones (14.87) y (14.88), figuras 14.62–14.67, ejemplos 14.17–14.19, pp. 657–663.*

## 14.13 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Función de transferencia | $\mathbf{H}(\omega) = \mathbf{Y}(\omega)/\mathbf{X}(\omega)$; ceros: $\mathbf{H} = 0$; polos: $\mathbf{H} \to \infty$ | (14.1)–(14.3) |
| Decibeles | potencias: $10\log_{10}(P_2/P_1)$; tensiones y corrientes: $20\log_{10}(V_2/V_1)$ | (14.5), (14.10) |
| Forma estándar | factores $K$, $(j\omega)^{\pm1}$, $(1 + j\omega/z)$, $\big[1 + j2\zeta\omega/\omega_k + (j\omega/\omega_k)^2\big]$ | (14.15) |
| Asíntotas | cero simple: $+20$ dB/década y $+45^\circ$/década; cuadrático: $+40$ dB/década; error en la esquina: 3 dB, o $-20\log_{10}2\zeta$ | tabla 14.3 |
| Resonancia en serie | $\omega_0 = 1/\sqrt{LC}$, $Q = \omega_0L/R$, $B = R/L$, $V_L = V_C = QV_m$ | (14.26), (14.38), (14.39) |
| Resonancia en paralelo | $\omega_0 = 1/\sqrt{LC}$, $Q = R/\omega_0L = \omega_0RC$, $B = 1/RC$, $I_L = I_C = QI_m$ | (14.44), (14.47) |
| Media potencia | $\omega_0 = \sqrt{\omega_1\omega_2}$, $B = \omega_2 - \omega_1 = \omega_0/Q$; si $Q \ge 10$, $\omega_{1,2} \simeq \omega_0 \mp B/2$ | (14.34), (14.40), (14.48) |
| Filtros pasivos | pasabajas y pasaaltas $RC$: $\omega_c = 1/RC$; pasabanda y rechazabanda $RLC$: $\omega_0 = 1/\sqrt{LC}$ | (14.50)–(14.57) |
| Filtros activos | $\mathbf{H} = -\mathbf{Z}_f/\mathbf{Z}_i$; pasabanda en cascada: $K = (R_f/R_i)\,\omega_2/(\omega_1 + \omega_2)$ | (14.58), (14.73) |
| Escalamiento | $R' = K_mR$, $L' = (K_m/K_f)L$, $C' = C/(K_mK_f)$, $\omega' = K_f\omega$ | (14.86) |
| Barrido de ca | lineal para una banda estrecha, por década para Bode; el paso debe ser menor que $B$ | sección 14.10 |
| Resonancia banco-red | $h_r \approx \sqrt{X_C/X_{\text{red}}} = \sqrt{S_{cc}/Q_C}$ | |
| Filtro sintonizado | $X_C = X_f/(1 - 1/h_t^2)$, $X_L = X_C/h_t^2$, $R = h_tX_L/Q$; pico paralelo en $h_p \approx \sqrt{X_C/(X_{\text{red}} + X_L)}$ | |

Ideas que conviene retener:

- Una función de transferencia se obtiene con los mismos métodos del capítulo 10; lo nuevo es considerarla como función de $\omega$, y verificar sus límites en cd y a frecuencia infinita.
- En un diagrama de Bode cada polo o cero aporta una recta; las esquinas se leen como cambios de pendiente, y los errores de las asíntotas se concentran cerca de ellas, sobre todo en los polos cuadráticos poco amortiguados.
- La resonancia en serie amplifica tensiones y la resonancia en paralelo amplifica corrientes, en un factor $Q$; un $Q$ alto da selectividad, pero también sobretensiones o sobrecorrientes en los elementos reactivos.
- Fuera de los $RLC$ ideales, la frecuencia de fase nula y la del máximo no coinciden; el barrido de frecuencia las encuentra sin hipótesis previas.
- Un banco de capacitores conectado a una red inductiva forma un resonante en paralelo en $h_r \approx \sqrt{S_{cc}/Q_C}$; las cargas lo desplazan y lo amortiguan, y cada maniobra que cambia $S_{cc}$ lo mueve.
- Un filtro sintonizado es un resonante en serie; se sintoniza ligeramente por debajo de la armónica, y siempre crea un pico paralelo por debajo de su sintonía.
- Las esquinas de diseño de un filtro de primer orden en cascada no son sus frecuencias de media potencia: hay que calcularlas o medirlas.
- El escalamiento (y el sistema por unidad, que es uno) no cambia la forma de la respuesta: el mismo estudio vale a cualquier tensión, y en términos de $h$, a 50 o a 60 Hz.

!!! warning "Errata del libro"
    Resumen, p. 664, ítem 11, dice que un rechazabanda deja pasar las frecuencias fuera de un rango «$(\omega_1 > \omega > \omega_2)$»; debe decir $\omega < \omega_1$ u $\omega > \omega_2$, porque con $\omega_1 < \omega_2$ ninguna frecuencia cumple esa desigualdad.

## Para practicar

Problemas del libro (pp. 665–673), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 14.2 Función de transferencia | [14.1](../respuestas/cap14-respuestas-en-frecuencia.md#p14-1), [14.3](../respuestas/cap14-respuestas-en-frecuencia.md#p14-3), [14.6](../respuestas/cap14-respuestas-en-frecuencia.md#p14-6) | 14.1 a 14.6 |
| 14.3 La escala de decibeles | [14.7](../respuestas/cap14-respuestas-en-frecuencia.md#p14-7), [14.8](../respuestas/cap14-respuestas-en-frecuencia.md#p14-8) | 14.7 y 14.8 |
| 14.4 Diagramas de Bode | [14.10](../respuestas/cap14-respuestas-en-frecuencia.md#p14-10), [14.12](../respuestas/cap14-respuestas-en-frecuencia.md#p14-12), [14.16](../respuestas/cap14-respuestas-en-frecuencia.md#p14-16), [14.22](../respuestas/cap14-respuestas-en-frecuencia.md#p14-22) | 14.9 a 14.24 |
| 14.5 Resonancia en serie | [14.25](../respuestas/cap14-respuestas-en-frecuencia.md#p14-25), [14.26](../respuestas/cap14-respuestas-en-frecuencia.md#p14-26), [14.28](../respuestas/cap14-respuestas-en-frecuencia.md#p14-28) | 14.25 a 14.30 |
| 14.6 Resonancia en paralelo | [14.32](../respuestas/cap14-respuestas-en-frecuencia.md#p14-32), [14.35](../respuestas/cap14-respuestas-en-frecuencia.md#p14-35), [14.39](../respuestas/cap14-respuestas-en-frecuencia.md#p14-39), [14.40](../respuestas/cap14-respuestas-en-frecuencia.md#p14-40) | 14.31 a 14.46 |
| 14.7 Filtros pasivos | [14.47](../respuestas/cap14-respuestas-en-frecuencia.md#p14-47), [14.53](../respuestas/cap14-respuestas-en-frecuencia.md#p14-53), [14.55](../respuestas/cap14-respuestas-en-frecuencia.md#p14-55), [14.58](../respuestas/cap14-respuestas-en-frecuencia.md#p14-58) | 14.47 a 14.59 |
| 14.8 Filtros activos | [14.60](../respuestas/cap14-respuestas-en-frecuencia.md#p14-60), [14.63](../respuestas/cap14-respuestas-en-frecuencia.md#p14-63), [14.67](../respuestas/cap14-respuestas-en-frecuencia.md#p14-67) | 14.60 a 14.70 |
| 14.9 Escalamiento | [14.72](../respuestas/cap14-respuestas-en-frecuencia.md#p14-72), [14.75](../respuestas/cap14-respuestas-en-frecuencia.md#p14-75), [14.77](../respuestas/cap14-respuestas-en-frecuencia.md#p14-77) | 14.71 a 14.83 |
| 14.10 Respuesta en frecuencia utilizando PSpice | [14.84](../respuestas/cap14-respuestas-en-frecuencia.md#p14-84), [14.90](../respuestas/cap14-respuestas-en-frecuencia.md#p14-90), [14.91](../respuestas/cap14-respuestas-en-frecuencia.md#p14-91) | 14.84 a 14.92 |
| 14.12 Aplicaciones | [14.93](../respuestas/cap14-respuestas-en-frecuencia.md#p14-93), [14.95](../respuestas/cap14-respuestas-en-frecuencia.md#p14-95), [14.96](../respuestas/cap14-respuestas-en-frecuencia.md#p14-96) | 14.93 a 14.97 |
| Problemas de mayor extensión | [14.98](../respuestas/cap14-respuestas-en-frecuencia.md#p14-98), [14.99](../respuestas/cap14-respuestas-en-frecuencia.md#p14-99), [14.100](../respuestas/cap14-respuestas-en-frecuencia.md#p14-100) | 14.98 a 14.104 |

La sección 14.11 no tiene problemas propios; el 14.18 lleva el ícono de MATLAB, y cualquiera de los de la sección 14.4 se puede comprobar con `bode` o con `scipy.signal`.
Los problemas marcados con asterisco son el 14.44, el 14.70 y el 14.79; el 14.70 (un Butterworth activo de segundo orden) es el que más se acerca al filtro antialiasing de la sección 14.4.
Llevan el ícono de problema de diseño el 14.27, el 14.31, el 14.51, el 14.53, el 14.54, el 14.67 a 14.70 y el 14.94 a 14.96.
Los problemas de la sección 14.10 y el 14.104 piden PSpice; se resuelven igual en ngspice con `.ac` y `meas`, cuidando que el paso del barrido sea menor que el ancho de banda de cualquier resonancia.

Los más cercanos a los ejemplos originales de estos apuntes: el 14.26 y el 14.30 (una bobina con resistencia propia en serie con un capacitor, que es un filtro sintonizado); el 14.99 (un circuito en serie del que se conocen las reactancias a una frecuencia, como $h_t = \sqrt{X_C/X_L}$); el 14.39 (un circuito «tanque», la topología del banco conectado a la red); el 14.25 (la impedancia de un $RLC$ en serie a un cuarto, la mitad, el doble y cuatro veces la resonancia, un barrido en cinco puntos); el 14.54 y el 14.58 (rechazabandas $RLC$); el 14.12 (un polo cuadrático con $\zeta > 1$, como el ejemplo 14.5); y el 14.77 (un $RLC$ en serie escalado, como el filtro llevado a 60 Hz y a 13.2 kV).

Las preguntas de repaso de la p. 664 sirven como autoevaluación rápida.
