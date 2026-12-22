# Capítulo 2: Leyes básicas

El capítulo 1 definió las magnitudes de un circuito: carga, corriente, tensión, potencia y energía.
Este capítulo da las reglas que permiten calcularlas en un circuito concreto.
Son tres: la ley de Ohm, que liga tensión y corriente dentro de un resistor, y las dos leyes de Kirchhoff, que imponen restricciones a cómo se reparten corrientes y tensiones según la forma en que los elementos están conectados.
Con ellas se justifican las herramientas de cálculo rápido de uso frecuente: resistores en serie y en paralelo, divisores de tensión y de corriente, y la transformación entre redes en estrella y en delta.
Todo se trabaja con circuitos resistivos alimentados por fuentes de valor constante o que varía en el tiempo, pero las leyes valen igual para capacitores, inductores y fasores, como se verá en los capítulos siguientes.

Para el análisis de redes de potencia este capítulo es la base.
Una red eléctrica es un grafo: las barras (subestaciones) son los nodos, las líneas y transformadores son las ramas.
La ley de corrientes de Kirchhoff en cada barra es el balance que resuelve un flujo de carga, y el conteo de nodos, ramas y lazos de la sección 2.3 dice cuántos caminos cerrados tiene la red y, por lo tanto, cuántos grados de libertad hay al reconfigurar su topología.

## Objetivos

Al terminar el capítulo se puede:

- calcular la resistencia de un conductor a partir de su material y su geometría, y aplicar la ley de Ohm con la convención pasiva de signos;
- calcular la potencia que disipa un resistor con la forma que mejor use los datos disponibles;
- contar ramas, nodos y lazos independientes de una red y decidir, para cada par de elementos, si forman una conexión serie, una paralelo o ninguna de las dos;
- escribir la ley de corrientes de Kirchhoff (LCK) en un nodo o en una frontera cerrada y la ley de tensiones de
  Kirchhoff (LTK) en un lazo, con signos coherentes;
- reducir una red de resistores a una resistencia equivalente y recorrer el camino inverso con divisores de tensión y de corriente;
- reemplazar una delta por una estrella (y al revés) cuando no hay resistores en serie ni en paralelo;
- comprobar cualquier resultado con un balance de potencia;
- dimensionar los resistores de un voltímetro, un amperímetro y un óhmetro analógicos.

## 2.1 Introducción

El capítulo se organiza en tres bloques.
Primero, las leyes (Ohm y Kirchhoff) y el vocabulario topológico que necesitan (nodo, rama, lazo).
Las leyes de Kirchhoff son dos: la **ley de corrientes de Kirchhoff (LCK)** dice que la suma algebraica de las
corrientes que entran a un nodo es cero, y la **ley de tensiones de Kirchhoff (LTK)**, que la suma algebraica de las
tensiones alrededor de un lazo es cero; la sección 2.4 las desarrolla.
Después, las técnicas de simplificación que se deducen de esas leyes.
Por último, dos aplicaciones: sistemas de iluminación y medidores de corriente continua.

```mermaid
flowchart LR
    A[Ley de Ohm<br/>v = iR] --> D[Serie y paralelo]
    B[LCK<br/>nodos] --> D
    C[LTK<br/>lazos] --> D
    D --> E[Divisores de<br/>tensión y corriente]
    D --> F[Estrella-delta]
    E --> G[Aplicaciones:<br/>iluminación, medidores]
    F --> G
```

*Libro: sección 2.1, pp. 29–30.*

## 2.2 Ley de Ohm

### Resistencia y resistividad

Todo material frena, en mayor o menor medida, el movimiento de cargas.
Esa propiedad se llama resistencia, se indica con $R$ y se mide en ohms ($\Omega$).
Para un conductor de sección uniforme depende de tres cosas: el material, el largo y el área de la sección.

$$
R = \rho\,\frac{\ell}{A}
\tag{2.1}
$$

En la ecuación (2.1), $\ell$ es el largo del conductor en metros, $A$ el área de su sección transversal en metros cuadrados y $\rho$ la resistividad, en $\Omega\cdot\text{m}$, que es propia del material.
La intuición es la de una cañería: un caño más largo opone más resistencia al paso del agua y uno más ancho, menos.

Los dos factores geométricos se justifican con las reglas que las secciones 2.5 y 2.6 deducen para resistores en serie y en paralelo.
Un conductor del doble de largo equivale a dos tramos iguales puestos uno a continuación del otro y recorridos por la misma corriente: las caídas de tensión se suman y la resistencia se duplica.
Un conductor del doble de sección equivale a dos conductores iguales puestos lado a lado y sometidos a la misma tensión: la corriente total se duplica y la resistencia se reduce a la mitad.
Por eso $R$ es proporcional a $\ell$ e inversamente proporcional a $A$.

La sección se da casi siempre en milímetros cuadrados, y $1\,\text{mm}^2 = 10^{-6}\,\text{m}^2$.
Un metro de alambre de cobre de $1\,\text{mm}^2$ tiene

$$
R = \frac{1.72\times10^{-8}\cdot 1}{10^{-6}} = 0.0172\,\Omega = 17.2\,\text{m}\Omega
$$

y el mismo alambre de aluminio, $28\,\text{m}\Omega$, un 63 % más.

La tabla 2.1 del libro da la resistividad de once materiales; los valores cubren más de veinte órdenes de magnitud:

| Material | $\rho$ ($\Omega\cdot\text{m}$) | Tipo |
|:--|--:|:--|
| Plata | $1.64\times10^{-8}$ | conductor |
| Cobre | $1.72\times10^{-8}$ | conductor |
| Oro | $2.45\times10^{-8}$ | conductor |
| Aluminio | $2.8\times10^{-8}$ | conductor |
| Carbón | $4\times10^{-5}$ | semiconductor |
| Germanio | $47\times10^{-2}$ | semiconductor |
| Silicio | $6.4\times10^{2}$ | semiconductor |
| Papel | $10^{10}$ | aislante |
| Mica | $5\times10^{11}$ | aislante |
| Vidrio | $10^{12}$ | aislante |
| Teflón | $3\times10^{12}$ | aislante |

El cobre y el aluminio son los metales de las líneas y los cables de potencia: el cobre conduce mejor, el aluminio pesa y cuesta menos, por eso domina en las líneas aéreas.

La ecuación (2.1) tiene dos condiciones de validez.
La sección debe ser uniforme a lo largo del conductor; si no lo es, el conductor se divide en tramos y se suman sus resistencias.
Además, la resistividad depende de la temperatura, de modo que la resistencia de un mismo elemento cambia entre frío y caliente; cada valor de la tabla corresponde a una temperatura dada.

El elemento de circuito que modela esta propiedad es el **resistor**, que sólo tiene resistencia.
Es el elemento pasivo más simple.

### La ley

En un resistor ideal la tensión entre sus terminales es proporcional a la corriente que lo atraviesa, $v \propto i$ (ecuación 2.2); la constante de proporcionalidad es la resistencia.

$$
v = iR
\tag{2.3}
$$

$$
R = \frac{v}{i}
\tag{2.4}
$$

Aquí $v$ es la tensión entre los terminales del resistor, en volts, $i$ la corriente que lo atraviesa, en amperes, y $R$ su resistencia, en ohms.
Por lo tanto $1\,\Omega = 1\,\text{V/A}$.
La misma relación se lee de tres maneras, según el dato que falte: $v = iR$, $i = v/R$ o $R = v/i$.

La ecuación (2.3) supone la **convención pasiva**: la corriente entra por el terminal marcado $+$ de $v$.
El motivo es físico.
En un resistor las cargas pierden energía al atravesarlo, así que la corriente circula del terminal de mayor potencial al de menor potencial.
Con la flecha de $i$ entrando por el $+$, una corriente positiva corresponde a una tensión positiva y la constante $R$ resulta positiva.

Si la referencia de corriente se eligió entrando por el terminal $-$, la corriente que entra por el $+$ es $-i$, y la misma ley da $v = (-i)R$, es decir, $v = -iR$.
El resistor no cambia: las flechas de referencia se dibujaron en sentido opuesto.

![Tres esquemas de un resistor R con su tensión v, el + arriba y el − abajo. a) La flecha de la corriente i entra por el terminal de arriba, el +: v = iR. b) La flecha de i entra por el terminal de abajo, el −: v = −iR. c) Una batería Vs, con el + arriba, alimenta al resistor: la corriente i sale del + de la batería y entra al resistor por su +, así que v = Vs e i = Vs/R.](img/cap02/esquema-convencion-pasiva.png)

En c) la corriente sale de la batería por su terminal $+$ y entra al resistor por el suyo: el resistor cumple la
convención pasiva y absorbe la potencia $p = vi = V_s^2/R$, que la batería entrega.

!!! warning "Error típico"
    Escribir siempre $v = iR$ sin mirar el dibujo.
    Antes de usar la ley, verificar que la flecha de $i$ entra por el $+$ de $v$; si no, va el signo menos.

### Los dos extremos: cortocircuito y circuito abierto

Con $R = 0$ la ley de Ohm da, para cualquier corriente,

$$
v = iR = 0
\tag{2.5}
$$

Es un **cortocircuito**, el modelo de un cable ideal.
El libro lo resume así: «Un cortocircuito es un elemento de circuito con resistencia que se aproxima a cero» (p. 32).
Con $R \to \infty$ la corriente es nula para cualquier tensión finita:

$$
i = \lim_{R \to \infty} \frac{v}{R} = 0
\tag{2.6}
$$

Es un **circuito abierto**, el modelo de un interruptor abierto o de un cable cortado.

!!! warning "Errata del libro"
    (2.6), p. 32, dice $R - \infty$ bajo el límite; debe decir $R \to \infty$, porque la resistencia tiende a infinito y no se le resta nada.

| | Cortocircuito | Circuito abierto |
|:--|:--|:--|
| Resistencia | $R = 0$ | $R \to \infty$ |
| Tensión | $v = 0$ | cualquiera |
| Corriente | cualquiera | $i = 0$ |

La corriente en un cortocircuito y la tensión en un circuito abierto no las fija el elemento: las fija el resto del circuito.
Cada extremo determina una sola de las dos variables y deja libre la otra.

!!! warning "Error típico"
    Suponer que entre los terminales de un circuito abierto no hay tensión, o que por un cortocircuito no circula corriente.
    Entre los contactos de un interruptor abierto conectado a la red está toda la tensión de la red, y por un cable ideal puede circular una corriente grande con tensión nula.

### Resistores reales

Hay resistores fijos y variables.
Los fijos se fabrican bobinados, con un alambre de aleación metálica, o con compuestos de carbono; en los circuitos actuales predominan los de montaje superficial y los integrados.
El **potenciómetro** es un resistor variable con un tercer terminal, un cursor que se desliza sobre el material resistivo: al moverlo, la resistencia entre el cursor y cada extremo cambia, mientras que la suma de las dos se mantiene.

Un resistor es **lineal** si cumple la ley de Ohm con una $R$ que no depende de la corriente: su característica $i$-$v$ es una recta por el origen, y la pendiente de esa recta, con $v$ en el eje vertical, es $R$.
En un resistor **no lineal** el cociente $v/i$ cambia con el punto de trabajo y la característica es una curva.
Una lámpara incandescente, cuyo filamento aumenta de resistencia al calentarse, o un diodo no son lineales; en este curso, salvo que se diga otra cosa, todos los resistores son lineales.

![Dos gráficas de tensión v en función de la corriente i: a) una recta que pasa por el origen, de pendiente R; b) una curva que pasa por el origen y cuya pendiente cambia con la corriente.](img/cap02/fig-2-07.png)

### Conductancia

La inversa de la resistencia es la **conductancia**, que mide la facilidad con que un elemento conduce corriente:

$$
G = \frac{1}{R} = \frac{i}{v}
\tag{2.7}
$$

Se mide en siemens, $1\,\text{S} = 1\,\text{A/V}$ (ecuación 2.8); en textos antiguos aparece el mho, de símbolo ℧, que es la misma unidad.
Un mismo resistor se describe con cualquiera de los dos números: $10\,\Omega$ equivalen a $0.1\,\text{S}$.
Con la conductancia la ley de Ohm se lee al revés, corriente en función de tensión:

$$
i = Gv
\tag{2.9}
$$

Es la forma natural cuando muchos elementos comparten la misma tensión, como en el análisis nodal del capítulo 3 o en la matriz de admitancias de una red de potencia.

### Potencia en un resistor

El capítulo 1 definió la potencia absorbida por un elemento con la convención pasiva, $p = vi$ (ecuación 1.7).
En un resistor la ley de Ohm permite eliminar una de las dos variables.
Reemplazando $v = iR$,

$$
p = vi = (iR)\,i = i^2 R
$$

y reemplazando $i = v/R$,

$$
p = vi = v\,\frac{v}{R} = \frac{v^2}{R}
$$

Las dos formas se reúnen en la ecuación (2.10), y con $R = 1/G$ se obtiene la (2.11):

$$
p = vi = i^2 R = \frac{v^2}{R}
\tag{2.10}
$$

$$
p = vi = v^2 G = \frac{i^2}{G}
\tag{2.11}
$$

Se elige la forma que usa los datos disponibles: $i^2R$ cuando se conoce la corriente, como en elementos en serie, y $v^2/R$ cuando se conoce la tensión, como en elementos en paralelo.

Dos consecuencias.
La potencia es una función no lineal, cuadrática, de la corriente o de la tensión: duplicar la corriente cuadruplica el calor, por eso las redes transmiten a alta tensión y baja corriente.
Además, como $R > 0$ y $G > 0$, $p \ge 0$ siempre: un resistor nunca entrega energía al circuito, sólo la convierte en calor.
El resultado no depende de las referencias: con la flecha de $i$ entrando por el terminal $-$, la potencia absorbida es $p = -vi$ y la ley es $v = -iR$, de modo que $p = -(-iR)\,i = i^2R$, otra vez positiva.

### Ejemplo 2.1 del libro: la resistencia de una plancha

Una plancha eléctrica toma $2\,\text{A}$ cuando se conecta a $120\,\text{V}$; se pide su resistencia (p. 34).

*Planteo.*
Eléctricamente, la plancha es un resistor: convierte en calor toda la energía que recibe.
Los datos son la tensión entre sus terminales y la corriente que la atraviesa, tomadas con la convención pasiva; la incógnita es $R$.
No hay circuito que dibujar ni conexiones que analizar.

*Ecuaciones.*
La ley de Ohm despejada, ecuación (2.4): $R = v/i$.

*Solución.*

$$
R = \frac{v}{i} = \frac{120}{2} = 60\,\Omega
$$

*Verificación.*
Las tres formas de la potencia deben coincidir: $vi = 120 \cdot 2 = 240\,\text{W}$, $i^2R = 2^2 \cdot 60 = 240\,\text{W}$ y $v^2/R = 120^2/60 = 240\,\text{W}$.
Con la conductancia, $G = 1/60 = 16.67\,\text{mS}$ e $i = Gv = 2\,\text{A}$, el dato de partida.
El valor obtenido es el de la plancha en funcionamiento: la resistencia de un elemento calefactor cambia con la temperatura, y un óhmetro mediría otro valor con la plancha fría.

??? example "Código del ejemplo 2.1"

    === "Python"

        ```python title="ejemplo_2_1.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_1.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_1.m"
        ```

#### Problema de práctica 2.1: la corriente de un tostador

Se pide la corriente que toma un tostador cuyo elemento calefactor es un resistor de $12\,\Omega$ conectado a $110\,\text{V}$ (p. 34).
Respuesta del libro: $i = 9.167\,\text{A}$.

*Planteo.*
Es el ejemplo 2.1 con la incógnita cambiada: se conocen la resistencia y la tensión, y se busca la corriente.
Como en el ejemplo, el elemento es un resistor que convierte en calor toda la energía que recibe, y la corriente se toma con la convención pasiva.

*Ecuaciones.*
La ley de Ohm despejada para la corriente: $i = v/R$.

*Solución.*

$$
i = \frac{v}{R} = \frac{110}{12} = 9.167\,\text{A}
$$

*Verificación.*
Las tres formas de la potencia coinciden: $vi = 110 \cdot 9.1667 = 1008.3\,\text{W}$, $i^2R = 9.1667^2 \cdot 12 = 1008.3\,\text{W}$ y $v^2/R = 12\,100/12 = 1008.3\,\text{W}$.
Un tostador de alrededor de 1 kW es un valor habitual para ese aparato, de modo que el orden de magnitud también es razonable.

??? example "Código del problema de práctica 2.1"

    === "Python"

        ```python title="problema_de_practica_2_1.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_1.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_1.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_1.m"
        ```

### Ejemplo 2.2 del libro: corriente, conductancia y potencia

Una fuente de $30\,\text{V}$ alimenta un resistor de $5\,\text{k}\Omega$; se piden la corriente $i$, la conductancia $G$ y la potencia $p$ del resistor (p. 34).

![Figura 2.8 del libro: una fuente de 30 V, con el + arriba, conectada a un resistor de 5 kΩ; la corriente i baja por el resistor, cuya tensión v tiene el + arriba.](img/cap02/fig-2-08.png)

*Planteo.*
La fuente y el resistor están conectados al mismo par de nodos, así que la tensión del resistor es la de la fuente: $v = 30\,\text{V}$.
La corriente $i$ de la figura entra al resistor por el terminal $+$ de $v$: se cumple la convención pasiva y la ley de Ohm se escribe sin signo.

*Ecuaciones.*
La ley de Ohm, $i = v/R$; la definición de conductancia, $G = 1/R$ (ecuación 2.7); y la potencia, $p = vi$.

*Solución.*

$$
i = \frac{v}{R} = \frac{30}{5\times10^{3}} = 6\,\text{mA},
\qquad
G = \frac{1}{R} = \frac{1}{5\times10^{3}} = 0.2\,\text{mS}
$$

$$
p = vi = 30 \cdot 6\times10^{-3} = 180\,\text{mW}
$$

Con la resistencia en kiloohms y la tensión en volts, la corriente resulta directamente en miliamperes y la potencia en miliwatts.

*Verificación.*
Las otras dos formas de la potencia dan el mismo resultado: $i^2R = (6\times10^{-3})^2 \cdot 5\times10^{3} = 180\,\text{mW}$ y $v^2G = 30^2 \cdot 0.2\times10^{-3} = 180\,\text{mW}$.
La corriente también se obtiene con la conductancia: $i = Gv = 0.2\,\text{mS} \cdot 30\,\text{V} = 6\,\text{mA}$.
Balance de potencia: la misma corriente sale de la fuente por su terminal $+$, de modo que la fuente entrega $30 \cdot 6\,\text{mA} = 180\,\text{mW}$, lo que el resistor absorbe.

??? example "Código del ejemplo 2.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_2.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_2.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_2.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_2.m"
        ```

#### Problema de práctica 2.2: fuente de corriente y resistor

En el circuito de la figura 2.9 se piden la tensión $v$, la conductancia $G$ y la potencia $p$ del resistor (p. 34).
Respuesta del libro: $v = 20\,\text{V}$, $G = 100\,\mu\text{S}$, $p = 40\,\text{mW}$.

![Figura 2.9 del libro: una fuente de corriente de 2 mA con la flecha hacia arriba, conectada a un resistor de 10 kΩ; la corriente i baja por el resistor, cuya tensión v tiene el + arriba.](img/cap02/fig-2-09.png)

*Planteo.*
Es el ejemplo 2.2 con la fuente cambiada: ahora la fuente fija la corriente y no la tensión.
La fuente y el resistor forman un único lazo, de modo que la corriente del resistor es la de la fuente, $i = 2\,\text{mA}$, y entra por el terminal $+$ de $v$: la ley de Ohm se escribe sin signo.

*Ecuaciones.*
La ley de Ohm, $v = iR$; la conductancia, $G = 1/R$; y la potencia, $p = vi$.

*Solución.*

$$
v = iR = 2\times10^{-3} \cdot 10\times10^{3} = 20\,\text{V},
\qquad
G = \frac{1}{10\times10^{3}} = 100\,\mu\text{S},
\qquad
p = vi = 20 \cdot 2\times10^{-3} = 40\,\text{mW}
$$

*Verificación.*
Las otras dos formas de la potencia dan lo mismo: $i^2R = (2\times10^{-3})^2 \cdot 10^{4} = 40\,\text{mW}$ y $v^2G = 400 \cdot 10^{-4} = 40\,\text{mW}$.
Balance de potencia: la fuente tiene los mismos $20\,\text{V}$ con el $+$ arriba y su corriente sale por ese terminal, de modo que entrega $20 \cdot 2\,\text{mA} = 40\,\text{mW}$, lo que el resistor absorbe.

??? example "Código del problema de práctica 2.2"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_2.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_2.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_2.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_2.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_2.m"
        ```

### Ejemplo 2.3 del libro: una fuente que varía en el tiempo

Una fuente de tensión $v = 20 \operatorname{sen} \pi t\,\text{V}$ se conecta a un resistor de $5\,\text{k}\Omega$; se piden la corriente y la potencia del resistor (p. 35).
El libro no dibuja el circuito: es la misma conexión de la figura 2.8 con otra fuente.

![Esquema propio del ejemplo 2.3: una fuente senoidal v = 20 sen πt V, con el + arriba, conectada a un resistor de 5 kΩ; la corriente i baja por el resistor y entra por el + de su tensión v.](img/cap02/esquema-fuente-senoidal-5k.png)

*Planteo.*
La ley de Ohm no exige que la tensión sea constante: relaciona los valores de $v$ e $i$ en cada instante.
Como en el ejemplo 2.2, el resistor tiene la tensión de la fuente y la corriente se toma con la convención pasiva.

*Ecuaciones.*
Para todo $t$: $i(t) = v(t)/R$ y $p(t) = v(t)\,i(t)$.

*Solución.*

$$
i = \frac{v}{R} = \frac{20 \operatorname{sen} \pi t}{5\times10^{3}} = 4 \operatorname{sen} \pi t\,\text{mA}
$$

$$
p = vi = 20 \operatorname{sen} \pi t \cdot 4 \operatorname{sen} \pi t = 80 \operatorname{sen}^2 \pi t\,\text{mW}
$$

La corriente es otra senoide, en fase con la tensión y de $4\,\text{mA}$ de pico.
Con la identidad $\operatorname{sen}^2 x = \tfrac{1}{2}(1 - \cos 2x)$ la potencia se escribe

$$
p = 40\,(1 - \cos 2\pi t)\,\text{mW}
$$

es decir, un valor constante de $40\,\text{mW}$ más una oscilación del doble de frecuencia: la tensión se repite cada $2\,\text{s}$ y la potencia cada $1\,\text{s}$.
La potencia nunca es negativa: oscila entre $0$ y $80\,\text{mW}$ y su promedio es $40\,\text{mW}$, porque el valor medio de $\operatorname{sen}^2$ es $1/2$.

*Verificación.*
En tres instantes:

| $t$ (s) | $v$ (V) | $i$ (mA) | $p = vi$ (mW) |
|:--|--:|--:|--:|
| 0.25 | 14.14 | 2.828 | 40 |
| 0.5 | 20 | 4 | 80 |
| 1.5 | $-20$ | $-4$ | 80 |

En $t = 1.5\,\text{s}$ la tensión y la corriente son negativas a la vez y su producto sigue siendo positivo: el resistor absorbe en los dos semiciclos.
La integral numérica de $p$ sobre un período de $2\,\text{s}$ (caja de código) da una energía de $80\,\text{mJ}$, es decir, un promedio de $80/2 = 40\,\text{mW}$.
El promedio de la potencia y el valor eficaz se retoman en el capítulo 11.

??? example "Código del ejemplo 2.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_3.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_3.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_3.m"
        ```

#### Problema de práctica 2.3: corriente y resistencia a partir de la potencia

Un resistor conectado a una fuente $v = 10\cos t\,\text{V}$ absorbe una potencia instantánea de $20\cos^2 t\,\text{mW}$; se piden la corriente $i$ y la resistencia $R$ (p. 35).
Respuesta del libro: $i = 2\cos t\,\text{mA}$, $R = 5\,\text{k}\Omega$.

![Esquema propio del problema de práctica 2.3: una fuente senoidal v = 10 cos t V, con el + arriba, conectada a un resistor R; la corriente i baja por el resistor y entra por el + de su tensión v.](img/cap02/esquema-fuente-coseno-r.png)

*Planteo.*
Es el ejemplo 2.3 al revés: se conocen la tensión y la potencia en cada instante, y se buscan la corriente y la resistencia.
El resistor tiene la tensión de la fuente, y con la convención pasiva $p = vi$ en cada instante; la corriente se obtiene dividiendo la potencia por la tensión, salvo en los instantes en que $\cos t = 0$, en los que las dos valen cero.

*Ecuaciones.*

$$
i(t) = \frac{p(t)}{v(t)}, \qquad R = \frac{v(t)}{i(t)}
$$

*Solución.*

$$
i = \frac{20\cos^2 t\,\text{mW}}{10\cos t\,\text{V}} = 2\cos t\,\text{mA},
\qquad
R = \frac{10\cos t\,\text{V}}{2\cos t\,\text{mA}} = 5\,\text{k}\Omega
$$

El cociente $v/i$ no depende del instante, como corresponde a un resistor lineal; la corriente está en fase con la tensión.

*Verificación.*
Con $R = 5\,\text{k}\Omega$ se reconstruye la potencia dada: $v^2/R = 100\cos^2 t/5000 = 0.02\cos^2 t\,\text{W} = 20\cos^2 t\,\text{mW}$.
En un instante cualquiera, $t = 1\,\text{s}$: $\cos 1 = 0.540302$, $v = 5.40302\,\text{V}$, $i = 1.080605\,\text{mA}$ y $vi = 5.83853\,\text{mW}$, igual a $20 \cdot 0.540302^2 = 5.83853\,\text{mW}$.

??? example "Código del problema de práctica 2.3"

    === "Python"

        ```python title="problema_de_practica_2_3.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_3.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_3.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_3.m"
        ```

### Ejemplo propio 2.1: un calentador y su cable

Un calentador de $1500\,\text{W}$ para $220\,\text{V}$ se conecta con un alargue de cobre de $25\,\text{m}$ de dos conductores de $1.5\,\text{mm}^2$ de sección.
Se pide la resistencia, la corriente y la conductancia del calentador, y la caída de tensión y la pérdida en el alargue.

![Lazo con la fuente de 220 V a la izquierda, con el + arriba; la corriente i sale por el + y recorre el conductor de ida del alargue, un resistor Rc/2 de 25 m, llega al calentador R, a la derecha, y vuelve por el conductor de vuelta, otro resistor Rc/2 de 25 m. Los conductores son de cobre de 1.5 mm²; el calentador es de 1500 W a 220 V.](img/cap02/esquema-calentador-cable.png)

*Planteo.*
El calentador se modela como un resistor.
Conocidas $p$ y $v$, conviene $p = v^2/R$.
El alargue tiene dos conductores, ida y vuelta, así que el largo recorrido por la corriente es $\ell = 50\,\text{m}$.

*Ecuaciones.*
Para el calentador, $R = v^2/p$, $i = p/v$ y $G = 1/R$; para el alargue, $R_c = \rho\,\ell/A$, con la resistividad del cobre de la tabla 2.1, $\rho = 1.72\times10^{-8}\,\Omega\cdot\text{m}$.

*Solución.*

$$
R = \frac{v^2}{p} = \frac{220^2}{1500} = 32.27\,\Omega,
\qquad
i = \frac{p}{v} = 6.818\,\text{A},
\qquad
G = \frac{1}{R} = 30.99\,\text{mS}
$$

$$
R_c = \rho\,\frac{\ell}{A} = \frac{1.72\times10^{-8}\cdot 50}{1.5\times10^{-6}} = 0.5733\,\Omega
$$

Caída en el alargue: $i R_c = 3.909\,\text{V}$.
Pérdida: $i^2 R_c = 26.65\,\text{W}$.

*Verificación.*
El cálculo supuso que la corriente es la del calentador solo.
Resolviendo el conjunto como dos resistores en serie (sección 2.5), $i = 220/(32.27 + 0.5733) = 6.699\,\text{A}$ y la pérdida en el cable es $25.73\,\text{W}$: la aproximación erraba en menos del 4 %.
Con esa corriente el calentador recibe $216.2\,\text{V}$ y entrega $1448\,\text{W}$, menos que su valor nominal.

??? example "Código del ejemplo propio 2.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/propio_2_1.cir"
        ```

    === "Python"

        ```python title="propio_2_1.py"
        --8<-- "src/course/apuntes/cap02/propio_2_1.py"
        ```

    === "Octave"

        ```matlab title="propio_2_1.m"
        --8<-- "src/course/apuntes/cap02/propio_2_1.m"
        ```

*Libro: sección 2.2, ecuaciones (2.1)–(2.11), figuras 2.1–2.7, tabla 2.1, ejemplos 2.1–2.3, pp. 30–35.*

## 2.3 Nodos, ramas y lazos

### Definiciones

Para aplicar las leyes de Kirchhoff hace falta describir cómo están conectados los elementos, sin importar qué son.
Esa descripción es la **topología** de la red.
Una red es cualquier interconexión de elementos, y un circuito es una red que tiene al menos un camino cerrado; al hablar de topología se usa la palabra «red», aunque en este contexto las dos se refieren a lo mismo.
La topología usa tres conceptos:

- **Rama**: un elemento de dos terminales (fuente, resistor).
- **Nodo**: un punto donde se unen dos o más ramas. Todos los puntos unidos por cables ideales forman un único nodo, aunque en el dibujo aparezcan como varios puntos.
- **Lazo**: un camino cerrado que sale de un nodo, recorre otros sin repetir ninguno y vuelve al de partida.

Un conjunto de lazos es **independiente** cuando cada uno agrega al menos una rama que los anteriores no usaban; cada lazo independiente aporta una ecuación nueva de la ley de tensiones de Kirchhoff (LTK, sección 2.4).

![Circuito con fuente de 10 V en serie con un resistor de 5 Ω entre los nodos a y b, y entre los nodos b y c un resistor de 2 Ω, uno de 3 Ω y una fuente de corriente de 2 A en paralelo; los óvalos marcan los nodos b y c.](img/cap02/fig-2-10.png)

En la figura 2.10 hay cinco ramas (dos fuentes y tres resistores) y sólo tres nodos: los óvalos muestran que los tres puntos de arriba a la derecha son el nodo $b$ y los cuatro puntos de abajo son el nodo $c$.
La razón es la ley de Ohm con $R = 0$: entre los dos extremos de un cable ideal no hay tensión, de modo que todos los puntos que une están al mismo potencial y se comportan como uno solo.
La figura 2.11 dibuja el mismo circuito con cada nodo reducido a un solo punto, lo que hace evidente el conteo.

![El circuito de la figura 2.10 redibujado con sólo tres puntos de conexión: a, b y c; entre b y c quedan el resistor de 2 Ω, el de 3 Ω y la fuente de 2 A, y entre a y c la fuente de 10 V.](img/cap02/fig-2-11.png)

En la figura 2.11 se pueden trazar seis lazos.
Tres pasan por la fuente de 10 V y el resistor de 5 Ω y vuelven de $b$ a $c$ por una de las tres ramas que unen esos nodos; los otros tres se forman con dos de esas tres ramas.
Sólo tres son independientes.
Un conjunto posible es el que propone el libro: el lazo $a$-$b$-$c$-$a$ que vuelve por el resistor de 2 Ω, el lazo de los resistores de 2 Ω y 3 Ω, y el lazo del resistor de 3 Ω con la fuente de corriente.
Tomados en ese orden, el segundo agrega el resistor de 3 Ω y el tercero la fuente de 2 A.
La ecuación de cualquiera de los otros tres lazos se obtiene sumando o restando las de éstos, y no aporta información nueva.

### El teorema de la topología de redes

Si una red conexa tiene $b$ ramas, $n$ nodos y $l$ lazos independientes,

$$
b = l + n - 1
\tag{2.12}
$$

La forma de recordarlo es pensar en un **árbol**: un conjunto de ramas que une los $n$ nodos sin formar ningún lazo necesita exactamente $n - 1$ ramas.
La primera rama une dos nodos y cada una de las siguientes incorpora un nodo más, de ahí el $n - 1$.
Cada rama que se agrega a ese árbol cierra un lazo nuevo, así que hay $b - (n - 1)$ lazos independientes.
En la figura 2.10: $l = 5 - 3 + 1 = 3$.

El teorema anticipa cuántas ecuaciones de Kirchhoff independientes admite una red: $n - 1$ de corrientes, una por nodo menos uno, y $l$ de tensiones, una por lazo independiente (sección 2.4).
La red debe ser conexa, es decir, de una sola pieza; si está formada por partes sin conexión entre sí, el conteo se hace en cada parte.

### Serie y paralelo

- Un grupo de elementos está **en serie** si forma una cadena en la que cada nodo intermedio no tiene ninguna otra conexión: por todos pasa la misma corriente.
- Un grupo de elementos está **en paralelo** si todos tienen sus dos extremos en el mismo par de nodos: por eso comparten la tensión.

Las dos consecuencias se deducen de las leyes de la sección 2.4.
En un nodo al que sólo llegan dos elementos, la corriente que deja uno no tiene otro camino que el otro: es la ley de corrientes en ese nodo.
Dos elementos conectados al mismo par de nodos forman un lazo entre los dos, y la ley de tensiones en ese lazo obliga a que sus tensiones sean iguales.

En la figura 2.10, la fuente de 10 V y el resistor de 5 Ω están en serie; los resistores de 2 Ω y 3 Ω y la fuente de 2 A están en paralelo (todos van de $b$ a $c$).
El resistor de 5 Ω y el de 2 Ω no están ni en serie ni en paralelo: el nodo $b$ que comparten tiene otras ramas conectadas, y sus otros extremos van a nodos distintos.

!!! warning "Error típico"
    Decidir «serie» o «paralelo» por la posición en el dibujo.
    La única prueba válida es topológica: en serie, el nodo compartido no tiene otras ramas; en paralelo, los dos extremos coinciden.

### Ejemplo 2.4 del libro: ramas, nodos, serie y paralelo

Una fuente de $10\,\text{V}$ y un resistor de $5\,\Omega$ alimentan un resistor de $6\,\Omega$ y una fuente de corriente de $2\,\text{A}$; se pide contar las ramas y los nodos y decir qué elementos están en serie y cuáles en paralelo (pp. 36–37).

![Figura 2.12 del libro: a la izquierda una fuente de 10 V con el + arriba; arriba un resistor de 5 Ω; en el medio baja un resistor de 6 Ω y a la derecha una fuente de corriente de 2 A que inyecta hacia arriba; un conductor inferior une las tres ramas.](img/cap02/fig-2-12.png)

*Planteo.*
Las ramas se cuentan por elementos.
Para los nodos se agrupan todos los puntos unidos por conductores ideales, como hace la figura 2.13.
La conexión de cada par de elementos se decide con la prueba topológica: qué nodos comparten y qué más llega a esos nodos.

![Figura 2.13 del libro: el mismo circuito con sus tres nodos marcados: el 1 en el terminal + de la fuente, el 2 encerrado en un óvalo que reúne los extremos superiores del resistor de 6 Ω y de la fuente de 2 A, y el 3 encerrado en un óvalo que abarca toda la línea inferior.](img/cap02/fig-2-13.png)

*Solución.*
Hay cuatro elementos, luego $b = 4$ ramas: la fuente de 10 V, el resistor de $5\,\Omega$, el de $6\,\Omega$ y la fuente de 2 A.
Hay $n = 3$ nodos: el 1, entre la fuente de tensión y el resistor de $5\,\Omega$; el 2, que reúne el extremo derecho del $5\,\Omega$ y los extremos superiores del $6\,\Omega$ y de la fuente de $2\,\text{A}$; y el 3, toda la línea inferior.

| Rama | Entre nodos |
|:--|:--|
| Fuente de 10 V | 1 y 3 |
| Resistor de $5\,\Omega$ | 1 y 2 |
| Resistor de $6\,\Omega$ | 2 y 3 |
| Fuente de 2 A | 2 y 3 |

La fuente de 10 V y el resistor de $5\,\Omega$ comparten el nodo 1, al que no llega nada más: están en serie.
El resistor de $6\,\Omega$ y la fuente de 2 A van los dos del nodo 2 al 3: están en paralelo.
El resistor de $5\,\Omega$ y el de $6\,\Omega$ comparten el nodo 2, pero a ese nodo llega también la fuente de corriente: no están en serie ni en paralelo.
Por la ecuación (2.12) hay $l = 4 - 3 + 1 = 2$ lazos independientes, que pueden ser las dos ventanas del dibujo; el tercer lazo, el contorno exterior, es la combinación de las dos.

*Verificación.*
El libro no calcula tensiones ni corrientes en este ejemplo; al resolver el circuito se confirma la clasificación.
Con el nodo 3 como referencia, la ley de corrientes en el nodo 2 (sección 2.4) da $(10 - v_2)/5 + 2 = v_2/6$, de donde $v_2 = 120/11 = 10.91\,\text{V}$.
La corriente que sale de la fuente de 10 V por su terminal $+$ es la misma que recorre el resistor de $5\,\Omega$ del nodo 1 al 2, $(10 - 10.91)/5 = -0.182\,\text{A}$: una sola corriente para los dos elementos en serie.
El signo negativo indica que esa corriente circula en realidad del nodo 2 al 1.
El resistor de $6\,\Omega$ y la fuente de 2 A tienen la misma tensión, $10.91\,\text{V}$: una sola tensión para los dos elementos en paralelo.
En el nodo 2 entran $-0.182 + 2 = 1.818\,\text{A}$ y salen $10.91/6 = 1.818\,\text{A}$ por el resistor de $6\,\Omega$.

??? example "Código del ejemplo 2.4"

    === "Python"

        ```python title="ejemplo_2_4.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_4.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_4.m"
        ```

#### Problema de práctica 2.4: ramas, nodos y conexiones de otro circuito

Se piden las ramas y los nodos del circuito de la figura 2.14 y qué elementos están en serie o en paralelo (p. 37).
Respuesta del libro: cinco ramas y tres nodos; los resistores de $1\,\Omega$ y $2\,\Omega$ están en paralelo, y también el de $4\,\Omega$ y la fuente de $10\,\text{V}$.

![Figura 2.14 del libro: a la izquierda, dos resistores verticales de 1 Ω y 2 Ω; arriba, un resistor de 5 Ω; a la derecha, una fuente de 10 V con el + arriba y un resistor vertical de 4 Ω; un conductor inferior une todas las ramas.](img/cap02/fig-2-14.png)

*Planteo.*
Como en el ejemplo 2.4, cada elemento es una rama, y los nodos se obtienen agrupando los puntos unidos por conductores ideales.
Dos elementos están en paralelo si unen el mismo par de nodos, y en serie si comparten un nodo al que no llega nada más.

*Solución.*
Hay $b = 5$ ramas: los resistores de $1\,\Omega$, $2\,\Omega$, $5\,\Omega$ y $4\,\Omega$, y la fuente de $10\,\text{V}$.
Hay $n = 3$ nodos: el 1 reúne los extremos superiores de los resistores de $1\,\Omega$ y $2\,\Omega$ con el izquierdo del de $5\,\Omega$; el 2 reúne el extremo derecho del de $5\,\Omega$ con los superiores de la fuente y del resistor de $4\,\Omega$; el 3 es toda la línea inferior.

| Rama | Entre nodos |
|:--|:--|
| Resistor de $1\,\Omega$ | 1 y 3 |
| Resistor de $2\,\Omega$ | 1 y 3 |
| Resistor de $5\,\Omega$ | 1 y 2 |
| Fuente de 10 V | 2 y 3 |
| Resistor de $4\,\Omega$ | 2 y 3 |

Los resistores de $1\,\Omega$ y $2\,\Omega$ unen los nodos 1 y 3: están en paralelo.
La fuente y el resistor de $4\,\Omega$ unen los nodos 2 y 3: están en paralelo.
El resistor de $5\,\Omega$ no está en serie con ningún elemento, porque a cada uno de sus nodos llegan otros dos.
Por la ecuación (2.12) hay $l = 5 - 3 + 1 = 3$ lazos independientes: las tres ventanas del dibujo.
La figura 2.15 del libro, que muestra la respuesta, rotula $3\,\Omega$ el resistor que la figura 2.14 da como $5\,\Omega$; el valor no cambia la topología.

*Verificación.*
Al resolver el circuito, los elementos en paralelo tienen la misma tensión.
La fuente fija el nodo 2 en $10\,\text{V}$, que es también la tensión del resistor de $4\,\Omega$.
La LCK en el nodo 1, $(10 - v_1)/5 = v_1/1 + v_1/2$, da $v_1 = 20/17 = 1.1765\,\text{V}$, la tensión común de los resistores de $1\,\Omega$ y $2\,\Omega$, que llevan $1.1765\,\text{A}$ y $0.5882\,\text{A}$.
Por el de $5\,\Omega$ pasan $(10 - 1.1765)/5 = 1.7647\,\text{A}$, la suma de esas dos corrientes: el resistor de $5\,\Omega$ está en serie con el paralelo de los dos, no con uno solo.

??? example "Código del problema de práctica 2.4"

    === "Python"

        ```python title="problema_de_practica_2_4.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_4.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_4.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_4.m"
        ```

### Ejemplo propio 2.8: topología de una red de tres barras

Una red de potencia simple tiene un nodo de referencia 0 (tierra) y tres barras, 1, 2 y 3.
Sus elementos son:

| Rama | Entre nodos | Representa |
|:--|:--|:--|
| Fuente de tensión $V_s$ | 1 y 0 | generador |
| $R_{12}$ | 1 y 2 | línea |
| $R_{23}$ | 2 y 3 | línea |
| $R_{13}$ | 1 y 3 | línea |
| $R_{2}$ | 2 y 0 | carga |
| $R_{3}$ | 3 y 0 | carga |

![Esquema de la red de tres barras. Las barras 1, 2 y 3 están en fila: R12 une 1 con 2, R23 une 2 con 3 y R13 une 1 con 3 por un conductor superior. La fuente Vs, el generador, va de la barra 1 al conductor inferior, que es el nodo de referencia 0 (tierra); las cargas R2 y R3 van de las barras 2 y 3 al mismo conductor.](img/cap02/esquema-red-tres-barras.png)

Se pide contar ramas, nodos y lazos independientes, e identificar elementos en serie o en paralelo.

*Planteo.*
Como en el ejemplo 2.4, cada elemento es una rama y se describe por los dos nodos que une (la tabla anterior).
Los nodos son las tres barras y la tierra.

*Ecuaciones.*
El número de lazos independientes es $l = b - n + 1$ (ecuación 2.12).
Dos ramas están en paralelo si unen el mismo par de nodos, y en serie si comparten un nodo al que no llega ninguna otra rama.

*Solución.*
Hay $b = 6$ ramas y $n = 4$ nodos, así que $l = 6 - 4 + 1 = 3$.
Un conjunto independiente es: el lazo 0-1-2-0 (fuente, $R_{12}$, $R_2$), el triángulo de líneas 1-2-3-1 ($R_{12}$, $R_{23}$, $R_{13}$) y el lazo 0-2-3-0 ($R_2$, $R_{23}$, $R_3$); cada uno agrega una rama nueva ($V_s$, luego $R_{13}$, luego $R_3$).
Ningún par está en serie: cada barra tiene tres ramas conectadas.
Ningún par está en paralelo: no hay dos ramas entre los mismos dos nodos.
Esta red no se puede resolver con reducciones serie-paralelo; hace falta la transformación estrella-delta (sección 2.7) o los métodos sistemáticos del capítulo 3.

*Verificación.*
Si se abre la línea $R_{13}$ (por mantenimiento, por ejemplo), quedan $b = 5$ ramas y $l = 5 - 4 + 1 = 2$ lazos: desapareció el triángulo de líneas.
Abrir o cerrar líneas cambia $l$ sin cambiar $n$; es lo que hace la optimización de topología de una red.

??? example "Código del ejemplo propio 2.8"

    === "Python"

        ```python title="propio_2_8.py"
        --8<-- "src/course/apuntes/cap02/propio_2_8.py"
        ```

    === "Octave"

        ```matlab title="propio_2_8.m"
        --8<-- "src/course/apuntes/cap02/propio_2_8.m"
        ```

*Libro: sección 2.3, ecuación (2.12), figuras 2.10–2.15, ejemplo 2.4, pp. 35–37.*

## 2.4 Leyes de Kirchhoff

La ley de Ohm describe cada elemento por separado; las leyes de Kirchhoff describen las conexiones.
Juntas alcanzan para resolver cualquier circuito resistivo.

### Ley de corrientes (LCK)

La LCK expresa la conservación de la carga en un nodo: un nodo ideal no acumula carga, así que lo que entra en cada instante sale en ese mismo instante.
En palabras del libro, establece que «la suma algebraica de las corrientes que entran a un nodo (o frontera cerrada) es de cero» (p. 37).

$$
\sum_{n=1}^{N} i_n = 0
\tag{2.13}
$$

En la ecuación (2.13), $N$ es el número de ramas conectadas al nodo e $i_n$ la corriente de la rama $n$, contada con su signo.
La suma es algebraica: se elige un signo para las corrientes que entran (por ejemplo $+$) y el opuesto para las que salen, y se respeta en todo el nodo.
La forma equivalente, más conveniente para escribir sin errores, es:

$$
\sum i_{\text{entran}} = \sum i_{\text{salen}}
$$

**Origen de la ley.**
Sean $i_1(t), i_2(t), i_3(t), \dots$ las corrientes que entran al nodo, cada una con su signo, e $i_T(t)$ su suma:

$$
i_T(t) = i_1(t) + i_2(t) + i_3(t) + \cdots
\tag{2.14}
$$

La integral de cada corriente en el tiempo es la carga que esa rama aportó al nodo, $q_k(t) = \int i_k(t)\,dt$, de modo que al integrar los dos miembros se obtiene la carga neta acumulada en el nodo:

$$
q_T(t) = q_1(t) + q_2(t) + q_3(t) + \cdots
\tag{2.15}
$$

La carga no se crea ni se destruye, y un nodo es un punto de conexión ideal que no puede almacenarla: $q_T(t) = 0$ en todo instante.
Una función que vale cero en todo instante tiene derivada nula, y la derivada de $q_T$ es $i_T$; por lo tanto $i_T(t) = 0$, que es la ecuación (2.13).
La deducción no usa ninguna propiedad de los elementos conectados al nodo: la LCK vale en cada instante, con corrientes constantes o variables y con elementos lineales o no lineales.

![Nodo al que llegan cinco corrientes: i1, i3 e i4 apuntan hacia el nodo; i2 e i5 apuntan hacia afuera.](img/cap02/fig-2-16.png)

Para el nodo de la figura 2.16, con $i_1$, $i_3$, $i_4$ entrando e $i_2$, $i_5$ saliendo, la suma algebraica es

$$
i_1 + (-i_2) + i_3 + i_4 + (-i_5) = 0
\tag{2.16}
$$

y al pasar al otro miembro los términos negativos queda $i_1 + i_3 + i_4 = i_2 + i_5$.

!!! warning "Errata del libro"
    (2.17), p. 38, dice $i_1 + i_3 + i_4 = i_2 + i_3$; debe decir $i_1 + i_3 + i_4 = i_2 + i_5$, porque las corrientes que salen del nodo son $i_2$ e $i_5$, e $i_3$ ya figura en el lado de las que entran.

Las flechas son referencias, no el sentido real: una corriente que resulta negativa circula en sentido contrario al de su flecha.

**Cuántas ecuaciones.**
En una red de $n$ nodos sólo $n - 1$ ecuaciones de la LCK son independientes.
Cada corriente de rama sale de un nodo y entra a otro, así que al sumar las ecuaciones de los $n$ nodos cada corriente aparece una vez con cada signo y el resultado es $0 = 0$.
La ecuación de un nodo cualquiera es, entonces, la suma de las demás cambiada de signo, y no agrega información.

**Frontera cerrada.**
La LCK vale para cualquier superficie cerrada que corte al circuito, no sólo para un punto: la corriente neta que atraviesa la frontera es cero.
Se demuestra sumando las ecuaciones de todos los nodos encerrados: la corriente de cada rama interior aparece dos veces, con signos opuestos, y se cancela; quedan sólo las corrientes de las ramas que cruzan la frontera.
Un nodo es el caso particular de una frontera contraída a un punto.
Es útil para obtener una corriente sin calcular lo que ocurre en su interior.
En la red de tres barras del ejemplo propio 2.8, una frontera que encierra las barras 2 y 3 es cruzada por las líneas $R_{12}$ y $R_{13}$ y por las cargas $R_2$ y $R_3$: la corriente que llega por las dos líneas es igual a la que toman las dos cargas, cualquiera sea la corriente de $R_{23}$.

**Fuentes de corriente en paralelo.**
Dos redes son equivalentes cuando tienen la misma relación entre tensión y corriente en sus terminales.
Varias fuentes de corriente conectadas al mismo par de nodos $a$ y $b$ equivalen a una sola, cuyo valor $I_T$ se obtiene de la LCK en el nodo $a$.
En la figura 2.18 del libro, $I_1$ e $I_3$ inyectan hacia $a$ e $I_2$ extrae; con $I_T$ definida saliendo de $a$ hacia el resto del circuito, $I_T + I_2 = I_1 + I_3$, es decir,

$$
I_T = I_1 - I_2 + I_3
\tag{2.18}
$$

Se suman algebraicamente: la equivalente es la suma de las que apuntan en un sentido menos las que apuntan en el otro.
Por el mismo motivo, dos fuentes de corriente distintas no pueden estar en serie: violarían la LCK en el nodo que comparten.

### Ley de tensiones (LTK)

La LTK expresa la conservación de la energía: si una carga recorre un camino cerrado y vuelve al punto de partida, vuelve al mismo potencial.
Por lo tanto, si se suman con su signo las tensiones de todos los elementos de un lazo, el resultado es cero.

$$
\sum_{m=1}^{M} v_m = 0
\tag{2.19}
$$

En la ecuación (2.19), $M$ es el número de ramas del lazo y $v_m$ la tensión de la rama $m$, contada con su signo.

**Origen de la ley.**
La tensión de un elemento es la diferencia de potencial entre sus terminales, es decir, la energía que una unidad de carga pierde o gana al atravesarlo.
Si a los nodos de un lazo de $M$ ramas se les asignan los potenciales $\varphi_1, \varphi_2, \dots, \varphi_M$, en el orden en que se los recorre, la tensión de cada rama es la diferencia entre los potenciales de sus dos nodos, y la suma a lo largo del lazo es

$$
(\varphi_1 - \varphi_2) + (\varphi_2 - \varphi_3) + \cdots + (\varphi_M - \varphi_1) = 0
$$

porque cada potencial aparece una vez sumando y una vez restando.
Como la LCK, la LTK no depende de qué elementos forman el lazo ni de que sean lineales.

![Lazo con cinco elementos: fuente v1, resistores con tensiones v2 y v3, fuente v4 y un elemento genérico con tensión v5; una flecha indica el recorrido en sentido horario.](img/cap02/fig-2-19.png)

**Regla de signos.**
Se elige un sentido de recorrido.
Cada tensión entra en la suma con el signo del primer terminal que se encuentra al llegar al elemento.
Entrar por el terminal $+$ significa pasar de un potencial mayor a uno menor, una caída, y la tensión se anota con signo positivo; entrar por el $-$ es una subida y se anota con signo negativo.
En la figura 2.19, recorriendo en sentido horario desde la fuente $v_1$, se entra por el $-$ de $v_1$, por el $+$ de $v_2$ y de $v_3$, por el $-$ de $v_4$ y por el $+$ de $v_5$:

$$
-v_1 + v_2 + v_3 - v_4 + v_5 = 0
\tag{2.20}
$$

Reordenando, las caídas (se entra por $+$) igualan a las subidas (se entra por $-$):

$$
v_2 + v_3 + v_5 = v_1 + v_4
\tag{2.21}
$$

Recorrer el lazo al revés, en sentido antihorario, da $+v_1 - v_5 + v_4 - v_3 - v_2 = 0$: todos los signos cambian a la vez y la ecuación es la misma.
El sentido de recorrido es indistinto, siempre que se mantenga en todo el lazo.

**Cuántas ecuaciones.**
Sólo los $l$ lazos independientes de la sección 2.3 dan ecuaciones nuevas.
La ecuación de un lazo que se forma al unir otros dos es la suma de las ecuaciones de esos dos, porque las tensiones de las ramas compartidas aparecen con signos opuestos y se cancelan.

**Fuentes de tensión en serie.**
Varias fuentes de tensión en serie entre los terminales $a$ y $b$ equivalen a una sola.
En la figura 2.20 del libro, $V_1$ y $V_2$ tienen el $+$ hacia $a$ y $V_3$ está invertida; la LTK en el lazo que cierran con la tensión $V_{ab}$ de los terminales da $-V_{ab} + V_1 + V_2 - V_3 = 0$, es decir,

$$
V_{ab} = V_1 + V_2 - V_3
\tag{2.23}
$$

Se suman algebraicamente, con el signo que corresponda a su polaridad.
Dos fuentes de tensión distintas no pueden estar en paralelo: violarían la LTK en el lazo que forman.
En la práctica, dos baterías de tensiones distintas conectadas en paralelo hacen circular una corriente que sólo limitan sus resistencias internas.

!!! tip "Procedimiento para plantear un circuito"
    1. Asignar una tensión y una corriente a cada elemento, respetando la convención pasiva en los resistores.
    2. Escribir la ley de Ohm en cada resistor.
    3. Escribir la LCK en $n - 1$ nodos (el restante da una ecuación repetida).
    4. Escribir la LTK en $l$ lazos independientes.
    5. Resolver y comprobar con un balance de potencia: la suma de las potencias absorbidas por todos los elementos debe ser cero.

El conteo es consistente: con $b$ ramas hay $2b$ incógnitas ($v$ e $i$ de cada una), y la ley de Ohm (o la definición de cada fuente) da $b$ ecuaciones, la LCK $n - 1$ y la LTK $l = b - n + 1$; en total $2b$.
En la práctica no se escriben las $2b$ ecuaciones por separado.
Si la ley de Ohm se sustituye al plantear cada término, quedan como incógnitas sólo las corrientes o sólo las tensiones, y en un circuito de un solo lazo o de un solo par de nodos, una única incógnita; así se resuelven los ejemplos 2.5 a 2.8.

### Ejemplo 2.5 del libro: un solo lazo

En un lazo con una fuente de $20\,\text{V}$ y dos resistores, de $2\,\Omega$ y $3\,\Omega$, se piden las tensiones $v_1$ y $v_2$ con las polaridades de la figura (p. 40).

![Figura 2.21 del libro. a) Lazo con una fuente de 20 V con el + arriba, un resistor de 2 Ω arriba con su tensión v1 (+ a la izquierda) y un resistor de 3 Ω a la derecha con su tensión v2 (− arriba, + abajo). b) El mismo lazo con la corriente i en sentido horario.](img/cap02/fig-2-21.png)

*Planteo.*
Hay un solo lazo, así que los tres elementos llevan la misma corriente; se la llama $i$ y se la toma en sentido horario, como en la parte b) de la figura.
Con $i$ como única incógnita, la ley de Ohm expresa las dos tensiones pedidas.
En el resistor de $2\,\Omega$ la corriente entra por el terminal $+$ de $v_1$ y vale la convención pasiva; en el de $3\,\Omega$ entra por el terminal $-$ de $v_2$, y la ley lleva signo menos.

*Ecuaciones.*
Ley de Ohm en cada resistor:

$$
v_1 = 2i,
\qquad
v_2 = -3i
$$

LTK recorriendo el lazo en sentido horario desde la fuente: se entra por el $-$ de la fuente, por el $+$ de $v_1$ y por el $-$ de $v_2$:

$$
-20 + v_1 - v_2 = 0
$$

*Solución.*
Al reemplazar las tensiones por sus expresiones en $i$,

$$
-20 + 2i + 3i = 0
\quad\Rightarrow\quad
5i = 20
\quad\Rightarrow\quad
i = 4\,\text{A}
$$

$$
v_1 = 2 \cdot 4 = 8\,\text{V},
\qquad
v_2 = -3 \cdot 4 = -12\,\text{V}
$$

El signo de $v_2$ indica que la polaridad real del resistor de $3\,\Omega$ es la opuesta a la dibujada: su terminal de mayor potencial es el de arriba, por donde entra la corriente.

*Verificación.*
Balance de potencia: la corriente sale de la fuente por su terminal $+$, y la fuente entrega $20 \cdot 4 = 80\,\text{W}$; los resistores absorben $4^2 \cdot 2 = 32\,\text{W}$ y $4^2 \cdot 3 = 48\,\text{W}$, que suman $80\,\text{W}$.
Con el divisor de tensión de la sección 2.5, los $20\,\text{V}$ se reparten en $20 \cdot \tfrac{2}{5} = 8\,\text{V}$ y $20 \cdot \tfrac{3}{5} = 12\,\text{V}$, este último con el $+$ arriba, es decir, $v_2 = -12\,\text{V}$ con la referencia de la figura.

??? example "Código del ejemplo 2.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_5.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_5.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_5.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 2.5, p. 40, dice $5i = 0$ después de $-20 + 2i + 3i = 0$; debe decir $5i = 20$, porque el término de la fuente pasa al otro lado con signo positivo, y sólo así resulta $i = 4\,\text{A}$.

#### Problema de práctica 2.5: un lazo con dos fuentes de tensión

Se piden las tensiones de los dos resistores del lazo de la figura 2.22 (p. 41).
Respuesta del libro: $12\,\text{V}$ y $-6\,\text{V}$.

![Figura 2.22 del libro: lazo con una fuente de 10 V a la izquierda (+ arriba), un resistor de 4 Ω arriba con la tensión v1 (+ a la izquierda), una fuente de 8 V a la derecha con el + abajo y un resistor de 2 Ω abajo con la tensión v2 (+ a la izquierda).](img/cap02/fig-2-22.png)

!!! warning "Errata del libro"
    Problema de práctica 2.5, p. 41, dice que se hallen $v_o$ y $v_2$; debe decir $v_1$ y $v_2$, porque la figura 2.22 rotula $v_1$ la tensión del resistor de $4\,\Omega$ y no tiene ninguna $v_o$.

*Planteo.*
Todos los elementos están en serie: una sola corriente $i$, que se toma en sentido horario, sale de la fuente de $10\,\text{V}$ por su terminal $+$.
Esa corriente entra al resistor de $4\,\Omega$ por el $+$ de $v_1$, de modo que $v_1 = 4i$; al de $2\,\Omega$ lo recorre de derecha a izquierda y entra por el $-$ de $v_2$, de modo que $v_2 = -2i$.
La fuente de $8\,\text{V}$ tiene el $+$ abajo: al recorrerla de arriba hacia abajo se pasa de $-$ a $+$, una subida.

*Ecuaciones.*
LTK en sentido horario, con las caídas positivas:

$$
-10 + v_1 - 8 - v_2 = 0
\quad\Longrightarrow\quad
-10 + 4i - 8 + 2i = 0
$$

*Solución.*
$6i = 18$, de donde $i = 3\,\text{A}$, y

$$
v_1 = 4 \cdot 3 = 12\,\text{V}, \qquad v_2 = -2 \cdot 3 = -6\,\text{V}
$$

Las dos fuentes empujan la corriente en el mismo sentido: sus tensiones se suman, $10 + 8 = 18\,\text{V}$, y se reparten entre los dos resistores en la proporción $4 : 2$.

*Verificación.*
Balance de potencia: los resistores absorben $4 \cdot 3^2 + 2 \cdot 3^2 = 36 + 18 = 54\,\text{W}$.
La corriente sale por el $+$ de la fuente de $10\,\text{V}$, que entrega $30\,\text{W}$, y también por el $+$ de la de $8\,\text{V}$, que entrega $24\,\text{W}$: $30 + 24 = 54\,\text{W}$.

??? example "Código del problema de práctica 2.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_5.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_5.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_5.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_5.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_5.m"
        ```

### Ejemplo propio 2.3: lazo con una fuente dependiente

Un único lazo, recorrido en sentido horario, contiene en este orden:

| Elemento | Valor | Orientación respecto de $i$ |
|:--|:--|:--|
| Fuente independiente | $18\,\text{V}$ | $i$ sale por su terminal $+$ |
| Resistor $R_1$ | $2\,\Omega$ | convención pasiva |
| Fuente de tensión controlada por corriente | $4i$ (V) | $i$ entra por su terminal $+$ |
| Resistor $R_2$ | $3\,\Omega$ | convención pasiva |

![Lazo rectangular recorrido en sentido horario por la corriente i. A la izquierda, la fuente de 18 V con el + arriba; arriba, R1 = 2 Ω con el + a la izquierda; a la derecha, la fuente controlada 4i (V), un rombo con el + arriba; abajo, R2 = 3 Ω con el + a la derecha.](img/cap02/esquema-lazo-fuente-dependiente.png)

Se pide $i$, la tensión de cada elemento y el balance de potencia.

*Planteo.*
Al recorrer el lazo en el sentido de $i$, en la fuente de 18 V se entra por el terminal $-$ y en los otros tres elementos por el $+$.
La tensión de la fuente dependiente se escribe directamente en función de la incógnita $i$.

*Ecuaciones.*
LTK en el sentido de $i$, con la ley de Ohm en cada resistor:

$$
-18 + 2i + 4i + 3i = 0
$$

*Solución.*

$$
9i = 18
\quad\Rightarrow\quad
i = 2\,\text{A}
$$

Tensiones: $v_{R_1} = 4\,\text{V}$, $v_{\text{dep}} = 4 \cdot 2 = 8\,\text{V}$, $v_{R_2} = 6\,\text{V}$; suman $18\,\text{V}$, como exige la LTK.

*Verificación (balance de potencia).*
La fuente de 18 V entrega $18 \cdot 2 = 36\,\text{W}$.
Absorben: $R_1$, $2^2 \cdot 2 = 8\,\text{W}$; la fuente dependiente, $8 \cdot 2 = 16\,\text{W}$; $R_2$, $2^2 \cdot 3 = 12\,\text{W}$.
Total absorbido: $36\,\text{W}$.
Una fuente controlada por su propia corriente y orientada así se comporta como un resistor de $4\,\Omega$.

??? example "Código del ejemplo propio 2.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/propio_2_3.cir"
        ```

    === "Python"

        ```python title="propio_2_3.py"
        --8<-- "src/course/apuntes/cap02/propio_2_3.py"
        ```

    === "Octave"

        ```matlab title="propio_2_3.m"
        --8<-- "src/course/apuntes/cap02/propio_2_3.m"
        ```

### Ejemplo 2.6 del libro: LTK con una fuente controlada por tensión

Un lazo contiene dos fuentes independientes, de $12\,\text{V}$ y $4\,\text{V}$, dos resistores, de $4\,\Omega$ y $6\,\Omega$, y una fuente de tensión controlada de valor $2v_o$, donde $v_o$ es la tensión del resistor de $6\,\Omega$; se piden $v_o$ e $i$ (p. 41).

![Figura 2.23 del libro. a) Lazo con la fuente de 12 V a la izquierda (+ arriba), arriba el resistor de 4 Ω con la corriente i hacia la derecha y la fuente controlada 2vo (+ a la izquierda), a la derecha la fuente de 4 V (− arriba, + abajo) y abajo el resistor de 6 Ω con vo (+ a la izquierda). b) El mismo lazo con la corriente de lazo i en sentido horario.](img/cap02/fig-2-23.png)

*Planteo.*
Hay un solo lazo y, por lo tanto, una sola corriente $i$, tomada en sentido horario.
La fuente controlada agrega una segunda incógnita, su variable de control $v_o$, y hacen falta dos ecuaciones: la LTK del lazo y la relación entre $v_o$ e $i$, que es la ley de Ohm en el resistor de $6\,\Omega$.
Una fuente controlada se escribe en la LTK como cualquier otra fuente de tensión, con su valor en función de la variable de control.

*Ecuaciones.*
Recorriendo el lazo en el sentido de $i$ se entra por el $-$ de la fuente de 12 V, por el $+$ de la fuente controlada y por el $-$ de la fuente de 4 V; en cada resistor la caída en el sentido de la corriente es $iR$:

$$
-12 + 4i + 2v_o - 4 + 6i = 0
$$

En el resistor de $6\,\Omega$ la corriente $i$ entra por el terminal $-$ de $v_o$, así que la ley de Ohm lleva signo:

$$
v_o = -6i
$$

*Solución.*
Al reemplazar $v_o$ en la LTK,

$$
-16 + 10i + 2(-6i) = 0
\quad\Rightarrow\quad
-16 - 2i = 0
\quad\Rightarrow\quad
i = -8\,\text{A}
$$

$$
v_o = -6 \cdot (-8) = 48\,\text{V}
$$

El signo de $i$ dice que la corriente circula en sentido antihorario.
La fuente controlada tiene $2v_o = 96\,\text{V}$.

*Verificación.*
Balance de potencia, con $i = -8\,\text{A}$ en sentido horario.
La fuente controlada recibe la corriente $i$ por su terminal $+$ y absorbe $96 \cdot (-8) = -768\,\text{W}$: entrega $768\,\text{W}$.
Los resistores absorben $(-8)^2 \cdot 4 = 256\,\text{W}$ y $(-8)^2 \cdot 6 = 384\,\text{W}$.
En la fuente de 12 V la corriente $i$ sale por el $+$, de modo que entrega $12 \cdot (-8) = -96\,\text{W}$, es decir, absorbe $96\,\text{W}$; en la de 4 V ocurre lo mismo y absorbe $32\,\text{W}$.
Total absorbido: $256 + 384 + 96 + 32 = 768\,\text{W}$, lo que entrega la fuente controlada.

Otra lectura del resultado: como $2v_o = -12i$, la fuente controlada se comporta, en el sentido de $i$, como un resistor de $-12\,\Omega$.
La resistencia total del lazo es $4 + 6 - 12 = -2\,\Omega$, y las dos fuentes independientes impulsan la corriente en sentido horario con $12 + 4 = 16\,\text{V}$: $i = 16/(-2) = -8\,\text{A}$.
Una resistencia negativa entrega potencia en lugar de disiparla, y por eso la fuente controlada es el único elemento que entrega en este circuito.

??? example "Código del ejemplo 2.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_6.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_6.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_6.m"
        ```

#### Problema de práctica 2.6: un lazo con una fuente controlada por tensión

Se piden $v_x$ y $v_o$ en el circuito de la figura 2.24 (p. 41).
Respuesta del libro: $v_x = 10\,\text{V}$, $v_o = -5\,\text{V}$.

![Figura 2.24 del libro: lazo con una fuente de 35 V a la izquierda (+ arriba), un resistor de 10 Ω arriba con la tensión vx (+ a la izquierda), una fuente de tensión controlada 2vx a la derecha (+ arriba) y un resistor de 5 Ω abajo con la tensión vo (+ a la izquierda).](img/cap02/fig-2-24.png)

*Planteo.*
Es el caso del ejemplo 2.6: un solo lazo, con una fuente de tensión controlada por la tensión $v_x$ de un resistor del mismo lazo.
Con la corriente $i$ en sentido horario, $i$ entra al resistor de $10\,\Omega$ por el $+$ de $v_x$ y al de $5\,\Omega$ por el $-$ de $v_o$:

$$
v_x = 10i, \qquad v_o = -5i
$$

La fuente controlada tiene el $+$ arriba: al recorrerla hacia abajo hay una caída de $2v_x$.

*Ecuaciones.*

$$
-35 + v_x + 2v_x - v_o = 0
\quad\Longrightarrow\quad
-35 + 10i + 20i + 5i = 0
$$

*Solución.*
$35i = 35$, es decir $i = 1\,\text{A}$, y

$$
v_x = 10\,\text{V}, \qquad v_o = -5\,\text{V}
$$

*Verificación.*
Balance de potencia: el resistor de $10\,\Omega$ absorbe $10\,\text{W}$ y el de $5\,\Omega$, $5\,\text{W}$; la fuente controlada, con $2v_x = 20\,\text{V}$ y la corriente entrando por su $+$, absorbe $20\,\text{W}$.
El total absorbido, $35\,\text{W}$, es lo que entrega la fuente de $35\,\text{V}$ con $1\,\text{A}$ saliendo por su $+$.

??? example "Código del problema de práctica 2.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_6.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_6.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_6.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_6.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_6.m"
        ```

### Ejemplo 2.7 del libro: LCK con una fuente controlada por corriente

Entre el nodo $a$ y el conductor inferior hay tres ramas en paralelo: una fuente de corriente de $3\,\text{A}$, una fuente de corriente controlada de valor $0.5i_o$ y un resistor de $4\,\Omega$, por el que circula $i_o$; se piden $i_o$ y $v_o$ (p. 42).

![Figura 2.25 del libro: entre el nodo a, arriba, y el conductor inferior, tres ramas en paralelo: a la izquierda la fuente de corriente controlada 0.5io, en el centro el resistor de 4 Ω con la corriente io hacia abajo y la tensión vo (+ arriba), y a la derecha la fuente de 3 A; las dos fuentes inyectan hacia arriba.](img/cap02/fig-2-25.png)

*Planteo.*
Es el caso dual del ejemplo 2.6: un solo par de nodos, así que las tres ramas tienen la misma tensión $v_o$, y la ecuación útil es la LCK en el nodo $a$.
Las incógnitas son $i_o$, que además es la variable de control de la fuente, y $v_o$.
La corriente $i_o$ baja por el resistor y entra por el terminal $+$ de $v_o$: vale la convención pasiva.

*Ecuaciones.*
Al nodo $a$ entran las corrientes de las dos fuentes y sale la del resistor:

$$
3 + 0.5i_o = i_o
$$

Ley de Ohm en el resistor: $v_o = 4i_o$.

*Solución.*

$$
0.5i_o = 3
\quad\Rightarrow\quad
i_o = 6\,\text{A},
\qquad
v_o = 4 \cdot 6 = 24\,\text{V}
$$

La fuente controlada inyecta $0.5 \cdot 6 = 3\,\text{A}$, tanto como la independiente.

*Verificación.*
Balance de potencia: el resistor absorbe $v_o i_o = 24 \cdot 6 = 144\,\text{W}$; en cada fuente la corriente de $3\,\text{A}$ sale por el terminal de mayor potencial, el nodo $a$, y cada una entrega $24 \cdot 3 = 72\,\text{W}$, en total $144\,\text{W}$.

Otra lectura del resultado: como $i_o = v_o/4$, la fuente controlada inyecta $0.5\,v_o/4 = v_o/8$, una corriente proporcional a la tensión de sus propios terminales, y equivale a una conductancia de $-\tfrac{1}{8}\,\text{S}$ entre $a$ y el conductor inferior.
Sumada con la del resistor, $\tfrac{1}{4} - \tfrac{1}{8} = \tfrac{1}{8}\,\text{S}$, y la fuente de $3\,\text{A}$ sobre esa conductancia da $v_o = 3/\tfrac{1}{8} = 24\,\text{V}$.

??? example "Código del ejemplo 2.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_7.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_7.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_7.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_7.m"
        ```

!!! warning "Error típico"
    Tratar el valor de una fuente controlada como un dato.
    Su valor se conoce sólo después de resolver: en la ecuación se escribe en función de la variable de control, y esa variable se relaciona con las incógnitas mediante la ley de Ohm, con su signo.

#### Problema de práctica 2.7: un nodo con una fuente controlada por corriente

Se piden $v_o$ e $i_o$ en el circuito de la figura 2.26 (p. 42).
Respuesta del libro: $v_o = 8\,\text{V}$, $i_o = 4\,\text{A}$.

![Figura 2.26 del libro: cuatro ramas en paralelo entre un conductor superior y uno inferior: una fuente de 6 A con la flecha hacia arriba, un resistor de 2 Ω por el que baja io, una fuente de corriente controlada io/4 con la flecha hacia abajo y un resistor de 8 Ω con la tensión vo (+ arriba).](img/cap02/fig-2-26.png)

*Planteo.*
Es el caso del ejemplo 2.7: las cuatro ramas unen los mismos dos nodos y tienen la misma tensión $v_o$, con el $+$ arriba.
La corriente $i_o$ entra al resistor de $2\,\Omega$ por el $+$, de modo que $i_o = v_o/2$; la fuente controlada saca $i_o/4$ del nodo superior.

*Ecuaciones.*
LCK en el nodo superior: lo que entra por la fuente de $6\,\text{A}$ sale por las otras tres ramas.

$$
6 = i_o + \frac{i_o}{4} + \frac{v_o}{8}, \qquad i_o = \frac{v_o}{2}
$$

*Solución.*

$$
6 = \frac{v_o}{2} + \frac{v_o}{8} + \frac{v_o}{8} = \frac{3v_o}{4}
\quad\Longrightarrow\quad
v_o = 8\,\text{V}, \qquad i_o = 4\,\text{A}
$$

Los $6\,\text{A}$ se reparten en $4\,\text{A}$ por el resistor de $2\,\Omega$, $1\,\text{A}$ por la fuente controlada y $1\,\text{A}$ por el resistor de $8\,\Omega$.

*Verificación.*
Balance de potencia: la fuente de $6\,\text{A}$ entrega $6 \cdot 8 = 48\,\text{W}$; los resistores absorben $4^2 \cdot 2 = 32\,\text{W}$ y $8^2/8 = 8\,\text{W}$, y la fuente controlada, cuya corriente entra por el terminal $+$ de $v_o$, absorbe $8 \cdot 1 = 8\,\text{W}$; $32 + 8 + 8 = 48\,\text{W}$.

??? example "Código del problema de práctica 2.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_7.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_7.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_7.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_7.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_7.m"
        ```

### Ejemplo 2.8 del libro: dos lazos con un nodo común

Una fuente de $30\,\text{V}$ alimenta, a través de un resistor de $8\,\Omega$, un nodo $a$ del que cuelgan hacia abajo un resistor de $3\,\Omega$ y otro de $6\,\Omega$; hay que hallar todas las corrientes y tensiones (pp. 42–43).

![Fuente de 30 V en serie con un resistor de 8 Ω hasta el nodo a; desde a bajan un resistor de 3 Ω y otro de 6 Ω; se marcan las corrientes i1, i2, i3, las tensiones v1, v2, v3 y los lazos 1 y 2.](img/cap02/fig-2-27.png)

*Planteo.*
Hay seis incógnitas, tres corrientes y tres tensiones, pero la ley de Ohm las liga por pares ($v_1 = 8i_1$, $v_2 = 3i_2$, $v_3 = 6i_3$, las tres con la convención pasiva), así que sólo tres son independientes.
El circuito tiene $b = 4$ ramas y $n = 3$ nodos: admite $n - 1 = 2$ ecuaciones de la LCK, de las que una sólo dice que la fuente lleva la corriente $i_1$, y $l = 2$ de la LTK.
El libro escribe tres ecuaciones con las corrientes como incógnitas.
Otra forma, más corta, es tomar como única incógnita la tensión $v_a$ del nodo $a$ respecto del nodo inferior.

*Ecuaciones.*
Por la LTK en el lazo 2, $-v_2 + v_3 = 0$, es decir, $v_2 = v_3 = v_a$, y por la LTK en el lazo 1, $-30 + v_1 + v_2 = 0$, es decir, $v_1 = 30 - v_a$.
Con la ley de Ohm cada corriente queda en función de $v_a$, y la LCK en $a$, $i_1 = i_2 + i_3$, cierra el sistema:

$$
\frac{30 - v_a}{8} = \frac{v_a}{3} + \frac{v_a}{6}
$$

*Solución.*
Como $\tfrac{1}{3} + \tfrac{1}{6} = \tfrac{1}{2}$, al multiplicar ambos lados por 8 queda

$$
30 - v_a = 4 v_a
\quad\Rightarrow\quad
v_a = 6\,\text{V}
$$

Entonces $i_1 = 24/8 = 3\,\text{A}$, $i_2 = 6/3 = 2\,\text{A}$, $i_3 = 6/6 = 1\,\text{A}$, $v_1 = 24\,\text{V}$ y $v_2 = v_3 = 6\,\text{V}$.

*Verificación.*
LCK en $a$: $3 = 2 + 1$.
La fuente entrega $30 \cdot 3 = 90\,\text{W}$ y los resistores absorben $72 + 12 + 6 = 90\,\text{W}$.
El planteo del libro, con las corrientes como incógnitas, es el sistema

$$
\begin{aligned}
i_1 - i_2 - i_3 &= 0 \\
8i_1 + 3i_2 &= 30 \\
-3i_2 + 6i_3 &= 0
\end{aligned}
$$

(la LCK en $a$ y la LTK en cada lazo), cuya solución numérica es la misma: $i_1 = 3\,\text{A}$, $i_2 = 2\,\text{A}$, $i_3 = 1\,\text{A}$.
Una tercera comprobación usa las reglas de las secciones 2.5 y 2.6: los resistores de $3\,\Omega$ y $6\,\Omega$ en paralelo equivalen a $2\,\Omega$, y el divisor de tensión da $v_a = 30 \cdot \tfrac{2}{8 + 2} = 6\,\text{V}$.
Esta idea, tomar tensiones de nodo como incógnitas, es el análisis nodal del capítulo 3.

??? example "Código del ejemplo 2.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_8.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_8.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_8.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 2.8, p. 43, dice $v_2 = 6\,\text{A}$ y $v_3 = 6\,\text{A}$; debe decir $v_2 = 6\,\text{V}$ y $v_3 = 6\,\text{V}$, porque son tensiones, $3 \cdot 2$ y $6 \cdot 1$ en ohms por amperes.

#### Problema de práctica 2.8: corrientes y tensiones de dos lazos

Se piden las tres corrientes y las tres tensiones de los resistores del circuito de la figura 2.28 (p. 43).
Respuesta del libro: $v_1 = 3\,\text{V}$, $v_2 = 2\,\text{V}$, $v_3 = 5\,\text{V}$, $i_1 = 1.5\,\text{A}$, $i_2 = 0.25\,\text{A}$, $i_3 = 1.25\,\text{A}$.

![Figura 2.28 del libro: fuente de 5 V a la izquierda (+ arriba); resistor de 2 Ω arriba a la izquierda con v1 (+ a la izquierda) e i1 hacia la derecha; resistor de 8 Ω vertical en el centro con v2 (+ arriba) e i2 hacia abajo; resistor de 4 Ω arriba a la derecha con v3 (+ a la izquierda) e i3 hacia la derecha; fuente de 3 V a la derecha con el + abajo.](img/cap02/fig-2-28.png)

*Planteo.*
Es el mismo circuito del ejemplo 1.10, ahora con todas sus tensiones y corrientes.
Hay seis incógnitas: la ley de Ohm da tres relaciones, $v_1 = 2i_1$, $v_2 = 8i_2$ y $v_3 = 4i_3$, porque cada corriente entra por el $+$ de su tensión; las otras tres salen de la LCK en el nodo central y de la LTK en los dos lazos.
La fuente de $3\,\text{V}$ tiene el $+$ abajo, de modo que el extremo derecho del resistor de $4\,\Omega$ está a $-3\,\text{V}$ de la línea inferior.

*Ecuaciones.*

$$
i_1 = i_2 + i_3, \qquad -5 + v_1 + v_2 = 0, \qquad -v_2 + v_3 - 3 = 0
$$

*Solución.*
De las dos LTK, $v_1 = 5 - v_2$ y $v_3 = v_2 + 3$; en la LCK, con la ley de Ohm,

$$
\frac{5 - v_2}{2} = \frac{v_2}{8} + \frac{v_2 + 3}{4}
\quad\Longrightarrow\quad
20 - 4v_2 = v_2 + 2v_2 + 6
\quad\Longrightarrow\quad
v_2 = 2\,\text{V}
$$

Entonces $v_1 = 3\,\text{V}$, $v_3 = 5\,\text{V}$, $i_1 = 3/2 = 1.5\,\text{A}$, $i_2 = 2/8 = 0.25\,\text{A}$ e $i_3 = 5/4 = 1.25\,\text{A}$.

*Verificación.*
Los valores coinciden con los del ejemplo 1.10, que resolvió el mismo circuito por análisis nodal y por análisis de lazo: allí $v_1 = 2\,\text{V}$ era la tensión del nodo central, la $v_2$ de aquí.
Balance de potencia: la fuente de $5\,\text{V}$ entrega $5 \cdot 1.5 = 7.5\,\text{W}$ y la de $3\,\text{V}$, cuya corriente $i_3$ sale por su $+$, $3 \cdot 1.25 = 3.75\,\text{W}$; los resistores absorben $4.5 + 0.5 + 6.25 = 11.25\,\text{W}$.

??? example "Código del problema de práctica 2.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_8.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_8.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_8.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_8.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_8.m"
        ```

*Libro: sección 2.4, ecuaciones (2.13)–(2.23), figuras 2.16–2.28, ejemplos 2.5–2.8, pp. 37–43.*

## 2.5 Resistores en serie y división de tensión

### Resistencia equivalente en serie

![Fuente v entre los terminales a y b alimentando dos resistores R1 y R2 en serie, con tensiones v1 y v2 y corriente i.](img/cap02/fig-2-29.png)

Por los dos resistores de la figura 2.29 circula la misma corriente $i$, porque al nodo que los une no llega nada más.
La deducción tiene tres pasos.
La ley de Ohm en cada resistor, con la convención pasiva:

$$
v_1 = iR_1,
\qquad
v_2 = iR_2
\tag{2.24}
$$

La LTK en el lazo, recorrido en sentido horario desde la fuente:

$$
-v + v_1 + v_2 = 0
\tag{2.25}
$$

Y la combinación de las dos:

$$
v = v_1 + v_2 = i\,(R_1 + R_2)
\tag{2.26}
$$

La ecuación (2.26) tiene la forma de la ley de Ohm para un solo resistor, $v = iR_{\text{eq}}$ (ecuación 2.28).
Desde los terminales $a$-$b$, el par se comporta como un único resistor:

$$
R_{\text{eq}} = R_1 + R_2
\tag{2.29}
$$

Con $N$ resistores en serie la LTK tiene $N$ caídas, $v = iR_1 + iR_2 + \cdots + iR_N$, y la corriente sigue siendo factor común:

$$
R_{\text{eq}} = R_1 + R_2 + \cdots + R_N = \sum_{n=1}^{N} R_n
\tag{2.30}
$$

«Equivalente» significa que la relación entre $v$ e $i$ en los terminales es la misma; lo que ocurre dentro (cuánta tensión tiene cada resistor) se pierde al reemplazar y se recupera después.
La resistencia en serie siempre es mayor que la mayor de las resistencias sumadas.
Si una de las resistencias es mucho mayor que las demás, la suma es aproximadamente esa resistencia.

### Divisor de tensión

De la ecuación (2.26), la corriente es

$$
i = \frac{v}{R_1 + R_2}
\tag{2.27}
$$

y al reemplazarla en la ecuación (2.24) cada resistor recibe una parte de $v$ proporcional a su resistencia:

$$
v_1 = \frac{R_1}{R_1 + R_2}\,v,
\qquad
v_2 = \frac{R_2}{R_1 + R_2}\,v
\tag{2.31}
$$

Con $N$ resistores el razonamiento es el mismo, con la suma de todos en el denominador:

$$
v_n = \frac{R_n}{R_1 + R_2 + \cdots + R_N}\,v
\tag{2.32}
$$

El resistor mayor recibe la mayor tensión.
Por ejemplo, con $10\,\Omega$ y $30\,\Omega$ en serie sobre $20\,\text{V}$, el de $30\,\Omega$ recibe tres cuartos: $15\,\text{V}$, y el de $10\,\Omega$, el cuarto restante, $5\,\text{V}$.

Tres propiedades sirven para controlar un resultado:

- Las fracciones $R_n/\sum R_k$ suman uno, de modo que las tensiones parciales suman $v$: es la LTK.
- La potencia se reparte en la misma proporción que la tensión, porque $p_n = i^2 R_n$ con la misma $i$: en el ejemplo, la corriente es $20/40 = 0.5\,\text{A}$ y los resistores disipan $2.5\,\text{W}$ y $7.5\,\text{W}$.
- En los extremos, si $R_2 = 0$ toda la tensión queda en $R_1$, y si $R_2 \to \infty$ (circuito abierto) la corriente es nula y toda la tensión aparece entre los terminales abiertos.

!!! warning "Error típico"
    Usar el divisor de tensión cuando algo más está conectado al nodo intermedio.
    La fórmula sólo vale si por los resistores pasa la misma corriente; si al punto medio se le conecta una carga, primero hay que combinarla con el resistor correspondiente.

En el divisor de $10\,\Omega$ y $30\,\Omega$, una carga de $30\,\Omega$ conectada en paralelo con el resistor de $30\,\Omega$ forma con él un equivalente de $15\,\Omega$ (sección 2.6).
La tensión del punto medio ya no es $15\,\text{V}$ sino $20 \cdot \tfrac{15}{10 + 15} = 12\,\text{V}$, y la corriente de la fuente sube de $0.5\,\text{A}$ a $0.8\,\text{A}$.
Un divisor mantiene su tensión sólo si la carga toma una corriente mucho menor que la del propio divisor.

*Libro: sección 2.5, ecuaciones (2.24)–(2.32), figuras 2.29–2.30, pp. 43–44.*

## 2.6 Resistores en paralelo y división de corriente

### Resistencia equivalente en paralelo

![Fuente v conectada entre el nodo a y el nodo b, con dos resistores R1 y R2 en paralelo entre esos nodos y corrientes i1 e i2.](img/cap02/fig-2-31.png)

En la figura 2.31 los dos resistores están conectados al mismo par de nodos, $a$ y $b$, y comparten la tensión $v$.
La deducción es la dual de la serie.
La ley de Ohm en cada resistor, $v = i_1R_1 = i_2R_2$, da las corrientes:

$$
i_1 = \frac{v}{R_1},
\qquad
i_2 = \frac{v}{R_2}
\tag{2.33}
$$

La LCK en el nodo $a$, donde entra la corriente total $i$ y salen $i_1$ e $i_2$:

$$
i = i_1 + i_2
\tag{2.34}
$$

!!! warning "Errata del libro"
    (2.34), p. 45, dice $i_1 = i_1 + i_2$; debe decir $i = i_1 + i_2$, porque es la LCK en el nodo $a$, donde entra la corriente total $i$ y salen $i_1$ e $i_2$.

Y la combinación de las dos, con la tensión como factor común:

$$
i = \frac{v}{R_1} + \frac{v}{R_2} = v\left(\frac{1}{R_1} + \frac{1}{R_2}\right) = \frac{v}{R_{\text{eq}}}
\tag{2.35}
$$

El último paso define $R_{\text{eq}}$ como la resistencia única que toma la misma corriente con la misma tensión:

$$
\frac{1}{R_{\text{eq}}} = \frac{1}{R_1} + \frac{1}{R_2}
\tag{2.36}
$$

Sumando las dos fracciones, $1/R_{\text{eq}} = (R_1 + R_2)/(R_1R_2)$, e invirtiendo:

$$
R_{\text{eq}} = \frac{R_1 R_2}{R_1 + R_2}
\tag{2.37}
$$

La fórmula «producto sobre suma» vale **sólo para dos** resistores.
Para $N$ resistores la LCK tiene $N$ corrientes y se suman las inversas:

$$
\frac{1}{R_{\text{eq}}} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots + \frac{1}{R_N}
\tag{2.38}
$$

Tres o más resistores también se pueden combinar de a dos por vez con la ecuación (2.37): $2 \parallel 3 \parallel 6 = 1.2 \parallel 6 = 1\,\Omega$, lo mismo que da la suma de inversas, $\tfrac{1}{2} + \tfrac{1}{3} + \tfrac{1}{6} = 1\,\text{S}$.

Si los $N$ son iguales a $R$, $R_{\text{eq}} = R/N$ (ecuación 2.39): cuatro resistores de $100\,\Omega$ en paralelo dan $25\,\Omega$, y dos iguales, la mitad de uno.

!!! warning "Errata del libro"
    P. 45, dice «Si $R_1 = R_2 = + \cdots + R_N = R$»; debe decir $R_1 = R_2 = \cdots = R_N = R$, porque la condición de la ecuación (2.39) es que los $N$ resistores sean iguales, no una suma.

La resistencia en paralelo siempre es menor que la menor de las resistencias combinadas: agregar un camino más nunca dificulta el paso de la corriente.
En la ecuación (2.36), $1/R_{\text{eq}}$ es mayor que cada uno de los sumandos, y por lo tanto $R_{\text{eq}}$ es menor que $R_1$ y que $R_2$.
Si una resistencia es mucho mayor que la otra, el equivalente es apenas menor que la menor: $1\,\text{k}\Omega \parallel 10\,\Omega = 9.90\,\Omega$.
Se usa el símbolo $\parallel$ para la combinación en paralelo: $6\,\Omega \parallel 3\,\Omega = 2\,\Omega$.

### Con conductancias, la forma inversa

Con $G_n = 1/R_n$, la ecuación (2.38) es una suma: las conductancias en paralelo se suman, igual que las resistencias en serie.

$$
G_{\text{eq}} = G_1 + G_2 + \cdots + G_N
\tag{2.40}
$$

La razón está en la ley de Ohm escrita como $i = Gv$: en paralelo la tensión es común y las corrientes $G_nv$ se suman.
En serie ocurre lo contrario: la ecuación (2.30), escrita con conductancias, es la regla de las inversas,

$$
\frac{1}{G_{\text{eq}}} = \frac{1}{G_1} + \frac{1}{G_2} + \cdots + \frac{1}{G_N}
\tag{2.41}
$$

y para dos conductancias en serie, $G_{\text{eq}} = G_1G_2/(G_1 + G_2)$.

| | Serie | Paralelo |
|:--|:--|:--|
| Comparten | la corriente | la tensión |
| Resistencias | se suman | se suman las inversas |
| Conductancias | se suman las inversas | se suman |
| Equivalente | mayor que la mayor | menor que la menor |
| Divisor | de tensión, proporcional a $R_n$ | de corriente, proporcional a $G_n$ |

### Divisor de corriente

El problema es el dual del divisor de tensión: se conoce la corriente total $i$ que entra al nodo $a$ de la figura 2.31 y se buscan $i_1$ e $i_2$.
La tensión común es la que la corriente total produce sobre el resistor equivalente:

$$
v = iR_{\text{eq}} = \frac{i\,R_1 R_2}{R_1 + R_2}
\tag{2.42}
$$

Al dividirla por $R_1$ y por $R_2$, como indica la ecuación (2.33), en cada caso se cancela la resistencia de la propia rama y queda la de la otra:

$$
i_1 = \frac{R_2}{R_1 + R_2}\,i,
\qquad
i_2 = \frac{R_1}{R_1 + R_2}\,i
\tag{2.43}
$$

Los índices están cruzados: la corriente de $R_1$ lleva $R_2$ en el numerador.
La corriente se reparte en proporción inversa a las resistencias, y la rama de menor resistencia recibe más corriente.
Por ejemplo, $3\,\text{A}$ que llegan a un paralelo de $6\,\Omega$ y $3\,\Omega$ se reparten en $\tfrac{3}{9} \cdot 3 = 1\,\text{A}$ por el de $6\,\Omega$ y $\tfrac{6}{9} \cdot 3 = 2\,\text{A}$ por el de $3\,\Omega$; la tensión común es $3 \cdot 2 = 6\,\text{V}$ en los dos.

Si se dividen el numerador y el denominador de la ecuación (2.43) por $R_1R_2$, desaparece el cruce:

$$
i_1 = \frac{G_1}{G_1 + G_2}\,i,
\qquad
i_2 = \frac{G_2}{G_1 + G_2}\,i
\tag{2.44}
$$

Con $N$ ramas la tensión común es $v = i/(G_1 + G_2 + \cdots + G_N)$ y la corriente de cada rama, $i_n = G_nv$:

$$
i_n = \frac{G_n}{G_1 + G_2 + \cdots + G_N}\,i
\tag{2.45}
$$

Es la misma forma que la ecuación (2.32), con conductancias en lugar de resistencias y corrientes en lugar de tensiones.
Con tres ramas de $2\,\Omega$, $3\,\Omega$ y $6\,\Omega$ y una corriente total de $6\,\text{A}$, las conductancias son $\tfrac{1}{2}$, $\tfrac{1}{3}$ y $\tfrac{1}{6}\,\text{S}$, suman $1\,\text{S}$, y las corrientes son $3\,\text{A}$, $2\,\text{A}$ y $1\,\text{A}$.
La fórmula cruzada de la ecuación (2.43) no se extiende a tres ramas: con más de dos se usan las conductancias.

!!! warning "Error típico"
    Poner en el numerador del divisor de corriente la resistencia de la propia rama, como en el divisor de tensión.
    Un control rápido: la rama de menor resistencia debe recibir la corriente mayor, y las corrientes parciales deben sumar la total.

**Casos extremos.**
Si $R_2 = 0$ (cortocircuito), la ecuación (2.43) da $i_1 = 0$ e $i_2 = i$: toda la corriente va por $R_2$ y, por la ecuación (2.37), $R_{\text{eq}} = 0$; el cortocircuito «anula» lo que tiene en paralelo.
Si $R_2 \to \infty$ (circuito abierto), toda la corriente va por $R_1$ y el límite de la ecuación (2.37) es $R_{\text{eq}} = R_1$.

Con las reglas de esta sección y de la anterior, una red de resistores vista desde dos terminales se reduce a una sola resistencia equivalente, que presenta en esos terminales la misma relación entre tensión y corriente que la red original.
La resistencia equivalente se define siempre entre dos terminales: la misma red, vista desde otro par, da otro valor.

### Reducir y volver

La estrategia para un circuito con una sola fuente y resistores es siempre la misma:

```mermaid
flowchart TD
    A[Circuito original] --> B[Buscar pares en serie o en paralelo<br/>empezando por el extremo lejano a la fuente]
    B --> C[Reemplazar por su equivalente]
    C --> D{¿Queda un solo<br/>resistor?}
    D -- no --> B
    D -- sí --> E[Corriente de la fuente<br/>con la ley de Ohm]
    E --> F[Volver hacia atrás:<br/>divisores de tensión y de corriente]
    F --> G[Balance de potencia]
```

### Ejemplo 2.9 del libro: resistencia equivalente de una red serie-paralelo

Se busca la resistencia vista desde los dos terminales de la izquierda en una red de siete resistores (pp. 47–48).

![Red de resistores vista desde dos terminales: arriba 4 Ω hasta un nodo del que salen 1 Ω en serie con 5 Ω y, hacia abajo, 2 Ω seguido de 6 Ω y 3 Ω en paralelo; abajo un resistor de 8 Ω vuelve al terminal inferior.](img/cap02/fig-2-34.png)

*Planteo.*
Conviene nombrar los nodos antes de combinar.
Sea $x$ el nodo al final del resistor de $4\,\Omega$ y $y$ el nodo al final del de $8\,\Omega$ (toda la línea inferior a la derecha de ese resistor).
Entre $x$ e $y$ hay dos caminos, y la corriente que llega por el $4\,\Omega$ sale por el $8\,\Omega$.

*Solución.*
Camino derecho: $1 + 5 = 6\,\Omega$, en serie porque el nodo de la esquina no tiene otra conexión.
Camino central: el $6\,\Omega$ y el $3\,\Omega$ van ambos del nodo bajo el $2\,\Omega$ hasta $y$, así que están en paralelo: $6 \parallel 3 = 2\,\Omega$; en serie con el $2\,\Omega$ suman $4\,\Omega$.
Los dos caminos unen $x$ con $y$, luego están en paralelo: $6 \parallel 4 = 24/10 = 2.4\,\Omega$.
Finalmente los terminales ven en serie el $4\,\Omega$, esos $2.4\,\Omega$ y el $8\,\Omega$:

$$
R_{\text{eq}} = 4 + 2.4 + 8 = 14.4\,\Omega
$$

*Verificación.*
Inyectando $1\,\text{A}$ en el terminal superior y resolviendo las tensiones de nodo del circuito original (cálculo numérico) se obtiene una tensión de $14.4\,\text{V}$ entre terminales, es decir $14.4\,\Omega$.
Con esa corriente de prueba, entre $x$ e $y$ hay $1 \cdot 2.4 = 2.4\,\text{V}$, que hacen circular $2.4/6 = 0.4\,\text{A}$ por el camino derecho y $2.4/4 = 0.6\,\text{A}$ por el central; esta última se reparte en $0.2\,\text{A}$ por el resistor de $6\,\Omega$ y $0.4\,\text{A}$ por el de $3\,\Omega$.
La suma de las potencias de los siete resistores debe ser la del equivalente, $1^2 \cdot 14.4 = 14.4\,\text{W}$:

| Resistor ($\Omega$) | 4 | 1 | 5 | 2 | 6 | 3 | 8 |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Corriente (A) | 1 | 0.4 | 0.4 | 0.6 | 0.2 | 0.4 | 1 |
| Potencia $i^2R$ (W) | 4 | 0.16 | 0.8 | 0.72 | 0.24 | 0.48 | 8 |

Las potencias suman $14.4\,\text{W}$.
Control de razonabilidad: el resultado debe superar los $12\,\Omega$ de los dos resistores que siempre están en el camino, y lo hace.

??? example "Código del ejemplo 2.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_9.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_9.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_9.m"
        ```

#### Problema de práctica 2.9: resistencia equivalente de una escalera

Se pide la resistencia equivalente $R_{eq}$ entre los terminales del circuito de la figura 2.36 (p. 48).
Respuesta del libro: $R_{eq} = 6\,\Omega$.

![Figura 2.36 del libro: desde los terminales de la izquierda, un resistor de 2 Ω arriba y uno de 1 Ω abajo llegan a un resistor vertical de 6 Ω; sigue un resistor de 3 Ω arriba hasta un resistor vertical de 4 Ω; al final, un resistor de 4 Ω arriba, uno de 5 Ω vertical a la derecha y uno de 3 Ω abajo cierran la última ventana.](img/cap02/fig-2-36.png)

*Planteo.*
Como en el ejemplo 2.9, se reduce desde el extremo más alejado de los terminales.
Los resistores de $4\,\Omega$ (arriba), $5\,\Omega$ y $3\,\Omega$ (abajo) de la última ventana forman un único camino entre los extremos del resistor vertical de $4\,\Omega$: están en serie, y esa serie está en paralelo con él.
El conductor inferior une los extremos de abajo de los resistores verticales de $6\,\Omega$ y $4\,\Omega$, de modo que forman un solo nodo.

*Ecuaciones.*
Serie, $R_s = R_1 + R_2$; paralelo de dos, $R_p = R_1R_2/(R_1 + R_2)$.

*Solución.*

$$
(4 + 5 + 3) \parallel 4 = \frac{12 \cdot 4}{16} = 3\,\Omega,
\qquad
(3 + 3) \parallel 6 = 3\,\Omega
$$

$$
R_{eq} = 2 + 3 + 1 = 6\,\Omega
$$

Los resistores de $2\,\Omega$ y $1\,\Omega$ están en serie con el resto, aunque uno esté arriba y el otro abajo: la corriente que entra por un terminal recorre los dos.

*Verificación.*
Con una corriente de $1\,\text{A}$ entre los terminales, la potencia absorbida por todos los resistores tiene que ser $R_{eq} \cdot 1^2 = 6\,\text{W}$.
La tensión del resistor de $6\,\Omega$ es $1 \cdot 3 = 3\,\text{V}$, de modo que lleva $0.5\,\text{A}$ y la rama de $3\,\Omega$ los otros $0.5\,\text{A}$; el resistor vertical de $4\,\Omega$ tiene $0.5 \cdot 3 = 1.5\,\text{V}$ y lleva $0.375\,\text{A}$, y la serie de $12\,\Omega$, $0.125\,\text{A}$.
Las potencias suman $2 + 1 + 0.5^2 \cdot 6 + 0.5^2 \cdot 3 + 0.375^2 \cdot 4 + 0.125^2 \cdot 12 = 2 + 1 + 1.5 + 0.75 + 0.5625 + 0.1875 = 6\,\text{W}$.

??? example "Código del problema de práctica 2.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_9.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_9.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_9.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_9.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_9.m"
        ```

### Ejemplo 2.10 del libro: resistencia equivalente con resistores que se cruzan

Se pide la resistencia $R_{ab}$ entre los terminales $a$ y $b$ de una red de ocho resistores, dos de los cuales se cruzan en el dibujo (pp. 48–49).

![Figura 2.37 del libro: del terminal a sale un resistor de 10 Ω hasta el nodo c; de c, 1 Ω hasta el nodo d, y de d, 1 Ω y luego 5 Ω que bajan a la línea inferior b; de c baja un resistor de 3 Ω a b y de d uno de 4 Ω a b; en diagonal, 6 Ω une c con el extremo derecho de la línea b y 12 Ω une el extremo izquierdo de la línea b con d, cruzándose sin conexión. Toda la línea inferior es el nodo b.](img/cap02/fig-2-37.png)

*Planteo.*
La dificultad está en el dibujo, no en los cálculos.
El resistor de $6\,\Omega$ y el de $12\,\Omega$ se cruzan en diagonal sin conectarse (el libro dibuja un puente en el cruce), y toda la línea inferior es un solo nodo, $b$.
Conviene listar cada resistor por el par de nodos que une, sin mirar su posición:

| Entre | Resistores |
|:--|:--|
| $a$ y $c$ | $10\,\Omega$ |
| $c$ y $d$ | $1\,\Omega$ |
| $c$ y $b$ | $3\,\Omega$ y $6\,\Omega$ |
| $d$ y $b$ | $4\,\Omega$, $12\,\Omega$ y la rama de $1\,\Omega$ y $5\,\Omega$ en serie |

*Solución.*
Los resistores que comparten los dos nodos están en paralelo.
Entre $c$ y $b$:

$$
3 \parallel 6 = \frac{3 \cdot 6}{3 + 6} = 2\,\Omega
$$

Entre $d$ y $b$, la rama serie vale $1 + 5 = 6\,\Omega$, porque al punto que une esos dos resistores no llega nada más, y

$$
12 \parallel 4 = \frac{12 \cdot 4}{12 + 4} = 3\,\Omega,
\qquad
3 \parallel 6 = 2\,\Omega
$$

Queda una escalera: desde $c$, el camino por $d$ vale $1 + 2 = 3\,\Omega$ y está en paralelo con los $2\,\Omega$ directos de $c$ a $b$:

$$
3 \parallel 2 = \frac{3 \cdot 2}{3 + 2} = 1.2\,\Omega
$$

Por último, el resistor de $10\,\Omega$ está en serie con ese equivalente:

$$
R_{ab} = 10 + 1.2 = 11.2\,\Omega
$$

*Verificación.*
Se inyecta $1\,\text{A}$ en $a$ y se toma $b$ como referencia; el sistema de nodos (caja de código) da $v_a = 11.2\,\text{V}$, $v_c = 1.2\,\text{V}$ y $v_d = 0.8\,\text{V}$.
Con esas tensiones, de $c$ salen $1.2/3 = 0.4\,\text{A}$ y $1.2/6 = 0.2\,\text{A}$ hacia $b$ y $(1.2 - 0.8)/1 = 0.4\,\text{A}$ hacia $d$, que suman el ampere inyectado.
De $d$ salen hacia $b$ $0.8/4 = 0.2\,\text{A}$, $0.8/12 = 0.0667\,\text{A}$ y $0.8/6 = 0.1333\,\text{A}$, que suman los $0.4\,\text{A}$ que llegan desde $c$.
La potencia total de los ocho resistores es $10 + 0.16 + 0.48 + 0.24 + 0.16 + 0.0533 + 0.1067 = 11.2\,\text{W}$ (el último término reúne los dos resistores de la rama serie), igual a $1^2 \cdot R_{ab}$.

??? example "Código del ejemplo 2.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_10.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_10.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_10.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_10.m"
        ```

#### Problema de práctica 2.10: resistencia equivalente con diagonales

Se pide $R_{ab}$ en el circuito de la figura 2.39 (p. 49).
Respuesta del libro: $R_{ab} = 11\,\Omega$.

![Figura 2.39 del libro: del terminal a sale un resistor de 8 Ω hasta un nodo central x; desde x salen un resistor de 20 Ω por arriba y uno de 5 Ω hacia un nodo de la derecha, una diagonal de 20 Ω hacia la esquina inferior derecha, una diagonal de 18 Ω hacia el terminal b y un resistor vertical de 9 Ω hacia el nodo inferior central; un resistor de 1 Ω baja por la derecha hasta la esquina inferior derecha, y uno de 2 Ω une esa esquina con el nodo inferior central, que un conductor une con b.](img/cap02/fig-2-39.png)

*Planteo.*
Se nombran los nodos: $x$ el nodo central al que llega el resistor de $8\,\Omega$, $y$ el nodo de la derecha donde terminan los resistores de $20\,\Omega$ (arriba) y $5\,\Omega$, y $z$ la esquina inferior derecha.
El terminal $b$ y el nodo inferior central están unidos por un conductor: son el mismo nodo.
Los resistores de $20\,\Omega$ y $5\,\Omega$ unen $x$ con $y$ (paralelo); el de $1\,\Omega$ va de $y$ a $z$; la diagonal de $20\,\Omega$ va de $x$ a $z$; los de $18\,\Omega$ y $9\,\Omega$ van de $x$ a $b$, y el de $2\,\Omega$ de $z$ a $b$.

*Ecuaciones.*
Serie, $R_s = R_1 + R_2$; paralelo, $1/R_p = \sum 1/R_k$.

*Solución.*

$$
20 \parallel 5 = 4\,\Omega,
\qquad
(4 + 1) \parallel 20 = 4\,\Omega \quad \text{(de $x$ a $z$)}
$$

$$
18 \parallel 9 \parallel (4 + 2) = \frac{1}{1/18 + 1/9 + 1/6} = 3\,\Omega \quad \text{(de $x$ a $b$)},
\qquad
R_{ab} = 8 + 3 = 11\,\Omega
$$

*Verificación.*
Con $1\,\text{A}$ entrando por $a$, la potencia absorbida tiene que ser $11\,\text{W}$.
La tensión de $x$ a $b$ es $3\,\text{V}$: el resistor de $18\,\Omega$ lleva $1/6\,\text{A}$, el de $9\,\Omega$ $1/3\,\text{A}$ y el camino por $z$ $0.5\,\text{A}$, que da $2\,\text{V}$ de $x$ a $z$ y $1\,\text{V}$ en el resistor de $2\,\Omega$.
De $x$ a $z$, la diagonal de $20\,\Omega$ lleva $0.1\,\text{A}$ y el camino superior $0.4\,\text{A}$, que se reparten $0.08\,\text{A}$ por el de $20\,\Omega$ y $0.32\,\text{A}$ por el de $5\,\Omega$.
Potencias: $8 + 0.5 + 1 + 0.5 + 0.2 + 0.128 + 0.512 + 0.16 = 11\,\text{W}$.

??? example "Código del problema de práctica 2.10"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_10.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_10.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_10.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_10.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_10.m"
        ```

### Ejemplo 2.11 del libro: conductancia equivalente

Se pide la conductancia equivalente $G_{\text{eq}}$ entre dos terminales de una red de cuatro resistores cuyos valores están dados en siemens: $6\,\text{S}$ entre los terminales y, también entre ellos, $5\,\text{S}$ en serie con el paralelo de $8\,\text{S}$ y $12\,\text{S}$ (pp. 49–50).

![Figura 2.40 del libro, con sus tres partes una al lado de la otra. a) Entre dos terminales, un resistor de 6 S; un resistor de 5 S en serie lleva a 8 S y 12 S en paralelo. b) El circuito reducido: 6 S y, en serie con 5 S, 20 S. c) El circuito a) con los valores en ohms: 1/6, 1/5, 1/8 y 1/12 Ω.](img/cap02/fig-2-40.png)

*Planteo.*
La topología se analiza igual que con resistencias; lo que cambia son las reglas de combinación, que se intercambian.
En paralelo las conductancias se suman (ecuación 2.40) y en serie se combinan con la regla de las inversas (ecuación 2.41), que para dos es producto sobre suma.
Se reduce desde el extremo alejado de los terminales.

*Solución.*
Los resistores de $8\,\text{S}$ y $12\,\text{S}$ están en paralelo:

$$
8 + 12 = 20\,\text{S}
$$

Ese equivalente está en serie con el de $5\,\text{S}$, como muestra la parte b) de la figura:

$$
\frac{20 \cdot 5}{20 + 5} = 4\,\text{S}
$$

Y esa rama está en paralelo con el resistor de $6\,\text{S}$:

$$
G_{\text{eq}} = 6 + 4 = 10\,\text{S}
$$

*Verificación.*
La parte c) de la figura es el mismo circuito con cada valor en ohms: $\tfrac{1}{6}$, $\tfrac{1}{5}$, $\tfrac{1}{8}$ y $\tfrac{1}{12}\,\Omega$.
Con las reglas de las resistencias, $\tfrac{1}{8} \parallel \tfrac{1}{12} = 0.05\,\Omega$, en serie con $\tfrac{1}{5}$ da $0.25\,\Omega$, y en paralelo con $\tfrac{1}{6}$, $R_{\text{eq}} = 0.1\,\Omega$, es decir, $G_{\text{eq}} = 10\,\text{S}$.
Otra comprobación aplica $1\,\text{V}$ entre los terminales: el resistor de $6\,\text{S}$ toma $6\,\text{A}$ y la rama serie, de $4\,\text{S}$, toma $4\,\text{A}$, en total $10\,\text{A}$.
Dentro de la rama serie esa corriente de $4\,\text{A}$ produce $4/5 = 0.8\,\text{V}$ sobre el resistor de $5\,\text{S}$ y $4/20 = 0.2\,\text{V}$ sobre el paralelo, que suman el volt aplicado; el resistor de $8\,\text{S}$ lleva $8 \cdot 0.2 = 1.6\,\text{A}$ y el de $12\,\text{S}$, $2.4\,\text{A}$.
En serie, la tensión mayor queda sobre la conductancia menor.

??? example "Código del ejemplo 2.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_11.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_11.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_11.m"
        ```

#### Problema de práctica 2.11: conductancia equivalente

Se pide la conductancia equivalente $G_{eq}$ del circuito de la figura 2.41, cuyos elementos están dados como conductancias (p. 50).
Respuesta del libro: $G_{eq} = 4\,\text{S}$.

![Figura 2.41 del libro: del conductor superior bajan una conductancia de 8 S a la izquierda y una de 4 S a la derecha, hasta un conductor horizontal intermedio; de ahí bajan una de 2 S a la izquierda, hasta el terminal inferior, y una de 6 S a la derecha; una de 12 S une el extremo inferior de la de 6 S con el terminal inferior.](img/cap02/fig-2-41.png)

*Planteo.*
Con conductancias las reglas se invierten respecto de las resistencias: en paralelo se suman, y en serie se combinan como $G_1G_2/(G_1 + G_2)$ (ejemplo 2.11).
El conductor horizontal intermedio une los extremos inferiores de las conductancias de $8\,\text{S}$ y $4\,\text{S}$: las dos van del conductor superior a ese nodo y están en paralelo.
Las de $6\,\text{S}$ y $12\,\text{S}$ forman un único camino del nodo intermedio al terminal inferior y están en serie; ese camino está en paralelo con la de $2\,\text{S}$.

*Ecuaciones.*

$$
G_{\text{paralelo}} = G_1 + G_2,
\qquad
G_{\text{serie}} = \frac{G_1G_2}{G_1 + G_2}
$$

*Solución.*

$$
8 + 4 = 12\,\text{S},
\qquad
2 + \frac{6 \cdot 12}{6 + 12} = 2 + 4 = 6\,\text{S},
\qquad
G_{eq} = \frac{12 \cdot 6}{12 + 6} = 4\,\text{S}
$$

*Verificación.*
Con resistencias: $1/8 \parallel 1/4 = 1/12\,\Omega$; $1/6 + 1/12 = 0.25\,\Omega$, en paralelo con $0.5\,\Omega$, da $1/6\,\Omega$; en total, $1/12 + 1/6 = 0.25\,\Omega$, es decir $G_{eq} = 1/0.25 = 4\,\text{S}$.

??? example "Código del problema de práctica 2.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_11.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_11.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_11.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_11.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_11.m"
        ```

### Ejemplo 2.12 del libro: reducir y volver

Una fuente de $12\,\text{V}$ alimenta, a través de un resistor de $4\,\Omega$, un resistor de $6\,\Omega$ y otro de $3\,\Omega$ conectados entre los nodos $a$ y $b$; se piden la tensión $v_o$ y la corriente $i_o$ del resistor de $3\,\Omega$ y la potencia que disipa (pp. 50–51).

![Figura 2.42 del libro. a) Fuente de 12 V (+ arriba) con la corriente i hacia la derecha por un resistor de 4 Ω hasta el nodo a; de a bajan al nodo b un resistor de 6 Ω y uno de 3 Ω, éste con la tensión vo (+ arriba) y la corriente io. b) El mismo circuito con el paralelo reemplazado por 2 Ω.](img/cap02/fig-2-42.png)

*Planteo.*
Es el método completo de la sección en un circuito pequeño: reducir hasta que la fuente vea un solo resistor, calcular su corriente y volver con divisores.
Los resistores de $6\,\Omega$ y $3\,\Omega$ están en paralelo; al reemplazarlos por su equivalente, $v_o$ se conserva, porque es la tensión entre $a$ y $b$, los terminales del equivalente, mientras que $i_o$ deja de aparecer en el circuito reducido y se recupera después.

*Ecuaciones.*
Reducción, con las ecuaciones (2.37) y (2.29); divisor de tensión (2.31) en el circuito reducido; divisor de corriente (2.43) en el original.

*Solución.*

$$
6 \parallel 3 = \frac{6 \cdot 3}{6 + 3} = 2\,\Omega,
\qquad
i = \frac{12}{4 + 2} = 2\,\text{A}
$$

En el circuito reducido, parte b) de la figura, los $12\,\text{V}$ se dividen entre los resistores de $4\,\Omega$ y $2\,\Omega$:

$$
v_o = \frac{2}{4 + 2} \cdot 12 = 4\,\text{V}
$$

De vuelta en el circuito original, la corriente $i$ se divide entre los resistores de $6\,\Omega$ y $3\,\Omega$, y el de $3\,\Omega$ lleva la resistencia de la otra rama en el numerador:

$$
i_o = \frac{6}{6 + 3} \cdot 2 = \frac{4}{3} = 1.333\,\text{A}
$$

$$
p_o = v_o\,i_o = 4 \cdot \frac{4}{3} = 5.333\,\text{W}
$$

Cada resultado tiene un segundo camino: $v_o = 2i = 4\,\text{V}$ con la ley de Ohm en el equivalente, e $i_o = v_o/3 = 1.333\,\text{A}$ con la ley de Ohm en el resistor de $3\,\Omega$.

*Verificación.*
LCK en $a$: el resistor de $6\,\Omega$ lleva $4/6 = 0.667\,\text{A}$, y $0.667 + 1.333 = 2\,\text{A}$.
Balance de potencia: la fuente entrega $12 \cdot 2 = 24\,\text{W}$; los resistores absorben $2^2 \cdot 4 = 16\,\text{W}$, $4^2/6 = 2.667\,\text{W}$ y $5.333\,\text{W}$, que suman $24\,\text{W}$.

??? example "Código del ejemplo 2.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_12.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_12.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_12.m"
        ```

#### Problema de práctica 2.12: tensiones, corrientes y potencias de dos paralelos en serie

En el circuito de la figura 2.43 se piden $v_1$ y $v_2$, $i_1$ e $i_2$, y las potencias disipadas en los resistores de $12\,\Omega$ y $40\,\Omega$ (p. 51).
Respuesta del libro: $v_1 = 5\,\text{V}$, $i_1 = 416.7\,\text{mA}$, $p_1 = 2.083\,\text{W}$, $v_2 = 10\,\text{V}$, $i_2 = 250\,\text{mA}$, $p_2 = 2.5\,\text{W}$.

![Figura 2.43 del libro: fuente de 15 V a la izquierda (+ arriba); del nodo superior salen un resistor de 12 Ω, con v1 (+ a la izquierda) e i1 hacia la derecha, y uno de 6 Ω, hasta un nodo intermedio; de ese nodo bajan a la línea inferior un resistor de 10 Ω y uno de 40 Ω, con v2 (+ arriba) e i2 hacia abajo.](img/cap02/fig-2-43.png)

*Planteo.*
El conductor del resistor de $6\,\Omega$ cruza el conductor vertical que baja del de $12\,\Omega$; el cruce sin salto es una unión, de modo que los dos resistores van del nodo superior al mismo nodo intermedio $n$ y están en paralelo.
Los de $10\,\Omega$ y $40\,\Omega$ unen $n$ con la línea inferior y también están en paralelo.
Como en el ejemplo 2.12, se reduce el circuito, se calculan las tensiones con el divisor de tensión y se vuelve al circuito original con la ley de Ohm.

*Ecuaciones.*

$$
v_2 = \frac{R_{\text{abajo}}}{R_{\text{arriba}} + R_{\text{abajo}}} \cdot 15,
\qquad
v_1 = 15 - v_2
$$

*Solución.*
$R_{\text{arriba}} = 12 \parallel 6 = 4\,\Omega$ y $R_{\text{abajo}} = 10 \parallel 40 = 8\,\Omega$:

$$
v_2 = \frac{8}{12} \cdot 15 = 10\,\text{V},
\qquad
v_1 = 5\,\text{V}
$$

$$
i_1 = \frac{5}{12} = 416.7\,\text{mA},
\quad
p_1 = \frac{5^2}{12} = 2.083\,\text{W},
\qquad
i_2 = \frac{10}{40} = 250\,\text{mA},
\quad
p_2 = \frac{10^2}{40} = 2.5\,\text{W}
$$

*Verificación.*
La fuente entrega $15/12 = 1.25\,\text{A}$.
Por los resistores de arriba pasan $0.41667 + 5/6 = 0.41667 + 0.83333 = 1.25\,\text{A}$, y por los de abajo $1 + 0.25 = 1.25\,\text{A}$: se cumple la LCK en los dos nodos.
Balance de potencia: $15 \cdot 1.25 = 18.75\,\text{W}$ entregados, y $2.0833 + 4.1667 + 10 + 2.5 = 18.75\,\text{W}$ absorbidos.

??? example "Código del problema de práctica 2.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_12.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_12.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_12.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_12.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_12.m"
        ```

### Ejemplo 2.13 del libro: divisor de corriente y balance de potencia

Una fuente de corriente de $30\,\text{mA}$ alimenta un resistor de $9\,\text{k}\Omega$ en paralelo con una rama de $6\,\text{k}\Omega$ y $12\,\text{k}\Omega$ en serie; se piden la tensión $v_o$, la potencia que entrega la fuente y la que absorbe cada resistor (pp. 51–52).

![Figura 2.44 del libro. a) Fuente de corriente de 30 mA que inyecta hacia arriba, en paralelo con un resistor de 9 kΩ, con la tensión vo (+ arriba), y con una rama formada por 6 kΩ arriba y 12 kΩ a la derecha. b) El mismo circuito con la rama reducida a 18 kΩ; io sale de la fuente, i1 baja por el de 9 kΩ e i2 va hacia el de 18 kΩ.](img/cap02/fig-2-44.png)

*Planteo.*
Los resistores de $6\,\text{k}\Omega$ y $12\,\text{k}\Omega$ están en serie y equivalen a $18\,\text{k}\Omega$.
En el circuito reducido, parte b) de la figura, la corriente de la fuente se divide entre dos ramas, la de $9\,\text{k}\Omega$ ($i_1$) y la de $18\,\text{k}\Omega$ ($i_2$), y $v_o$ es la tensión común de las dos.
Con las resistencias en kiloohms y las corrientes en miliamperes, las tensiones resultan en volts y las potencias en miliwatts.

*Ecuaciones.*
Divisor de corriente (2.43) para $i_1$ e $i_2$; ley de Ohm para $v_o$; $p = vi$ para la fuente e $i^2R$ o $v^2/R$ para cada resistor.

*Solución.*

$$
i_1 = \frac{18}{9 + 18} \cdot 30 = 20\,\text{mA},
\qquad
i_2 = \frac{9}{9 + 18} \cdot 30 = 10\,\text{mA}
$$

$$
v_o = 9\,\text{k}\Omega \cdot 20\,\text{mA} = 18\,\text{k}\Omega \cdot 10\,\text{mA} = 180\,\text{V}
$$

La rama de $9\,\text{k}\Omega$, de la mitad de resistencia que la otra, lleva el doble de corriente.
La corriente sale de la fuente por el terminal de mayor potencial, y la fuente entrega

$$
p_o = v_o\,i_o = 180 \cdot 30\,\text{mA} = 5.4\,\text{W}
$$

Los resistores absorben $i_2^2 R = (10\,\text{mA})^2 \cdot 12\,\text{k}\Omega = 1.2\,\text{W}$, $(10\,\text{mA})^2 \cdot 6\,\text{k}\Omega = 0.6\,\text{W}$ y $v_o^2/R = 180^2/9000 = 3.6\,\text{W}$.

*Verificación.*
Balance de potencia: $1.2 + 0.6 + 3.6 = 5.4\,\text{W}$, lo que entrega la fuente.
Por otro camino, la fuente ve $9 \parallel 18 = 6\,\text{k}\Omega$, y $v_o = 30\,\text{mA} \cdot 6\,\text{k}\Omega = 180\,\text{V}$.
Dentro de la rama serie, el divisor de tensión reparte esos $180\,\text{V}$ en $180 \cdot \tfrac{6}{18} = 60\,\text{V}$ y $180 \cdot \tfrac{12}{18} = 120\,\text{V}$, que con los $10\,\text{mA}$ dan otra vez $0.6\,\text{W}$ y $1.2\,\text{W}$.

??? example "Código del ejemplo 2.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_13.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_13.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_13.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 2.13, pp. 51 y 52, dice «los resistores de 6 y 12 Ω» y «el resistor de 6 Ω»; debe decir 6 y 12 kΩ, y 6 kΩ, porque así están en la figura 2.44, y sólo con kiloohms la suma da los 18 kΩ y la potencia los 0.6 W que el propio libro calcula.

#### Problema de práctica 2.13: una fuente de corriente y tres ramas

En el circuito de la figura 2.45 se piden a) $v_1$ y $v_2$, b) la potencia disipada en los resistores de $3\,\text{k}\Omega$ y $20\,\text{k}\Omega$, y c) la potencia que entrega la fuente de corriente (p. 52).
Respuesta del libro: a) $15\,\text{V}$ y $20\,\text{V}$; b) $75\,\text{mW}$ y $20\,\text{mW}$; c) $200\,\text{mW}$.

![Figura 2.45 del libro: una fuente de 10 mA con la flecha hacia arriba en el centro; a su derecha, resistores verticales de 5 kΩ y 20 kΩ (v2, + arriba); a su izquierda, un resistor de 1 kΩ arriba lleva a un resistor vertical de 3 kΩ (v1, + arriba).](img/cap02/fig-2-45.png)

*Planteo.*
La fuente inyecta $10\,\text{mA}$ en el nodo superior $N$.
Del nodo $N$ a la línea inferior hay tres caminos: el resistor de $5\,\text{k}\Omega$, el de $20\,\text{k}\Omega$ y la serie de $1\,\text{k}\Omega$ y $3\,\text{k}\Omega$; los tres tienen la tensión $v_2$.
La tensión $v_1$ es la parte de $v_2$ que queda en el resistor de $3\,\text{k}\Omega$.

*Ecuaciones.*

$$
v_2 = 10\,\text{mA} \cdot (5 \parallel 20 \parallel 4)\,\text{k}\Omega,
\qquad
v_1 = \frac{3}{1 + 3}\,v_2
$$

*Solución.*

$$
5 \parallel 20 \parallel 4 = \frac{1}{0.2 + 0.05 + 0.25} = 2\,\text{k}\Omega,
\qquad
v_2 = 20\,\text{V},
\qquad
v_1 = 15\,\text{V}
$$

$$
p_{3\text{k}} = \frac{15^2}{3000} = 75\,\text{mW},
\qquad
p_{20\text{k}} = \frac{20^2}{20\,000} = 20\,\text{mW},
\qquad
p_{\text{fuente}} = 20 \cdot 10\,\text{mA} = 200\,\text{mW}
$$

*Verificación.*
Divisor de corriente: por el de $5\,\text{k}\Omega$ pasan $4\,\text{mA}$, por el de $20\,\text{k}\Omega$ $1\,\text{mA}$ y por la rama serie $5\,\text{mA}$; suman los $10\,\text{mA}$ de la fuente.
Balance de potencia: $80 + 20 + 25 + 75 = 200\,\text{mW}$ en los resistores de $5$, $20$, $1$ y $3\,\text{k}\Omega$, lo que entrega la fuente.

??? example "Código del problema de práctica 2.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_13.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_13.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_13.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_13.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_13.m"
        ```

### Ejemplo propio 2.5: una red en escalera

Una fuente de $30\,\text{V}$ está conectada entre el nodo 1 ($+$) y tierra.

| Resistor | Valor | Entre |
|:--|:--|:--|
| $R_1$ | $4\,\Omega$ | nodo 1 y nodo $a$ |
| $R_2$ | $12\,\Omega$ | nodo $a$ y tierra |
| $R_3$ | $2\,\Omega$ | nodo $a$ y nodo $b$ |
| $R_4$ | $4\,\Omega$ | nodo $b$ y tierra |

![Red en escalera. La fuente de 30 V, con el + arriba, va de tierra al nodo 1; R1 = 4 Ω une el nodo 1 con el nodo a, R3 = 2 Ω une a con b, y R2 = 12 Ω y R4 = 4 Ω bajan de a y de b al conductor inferior, que es tierra. La corriente i sale de la fuente hacia R1; en el nodo a, i_R2 baja por R2 e i_R3 sigue hacia R3.](img/cap02/esquema-red-escalera.png)

Se pide la corriente $i$ de la fuente, las tensiones $v_a$ y $v_b$ y las corrientes de $R_2$ y $R_3$.

*Planteo.*
Es una escalera: tramos en serie ($R_1$, $R_3$) y peldaños a tierra ($R_2$, $R_4$).
Se reduce desde el extremo lejano y se vuelve con divisores.

*Ecuaciones.*
Serie, $R_s = R_1 + R_2$; paralelo de dos, $R_p = R_1R_2/(R_1 + R_2)$; divisor de tensión, $v_k = \frac{R_k}{R_1 + R_2}\,v$; divisor de corriente, $i_1 = \frac{R_2}{R_1 + R_2}\,i$.

*Solución (reducir).*
$R_3$ y $R_4$ están en serie (al nodo $b$ no llega nada más): $6\,\Omega$.
Ese equivalente y $R_2$ van ambos de $a$ a tierra: $12 \parallel 6 = 72/18 = 4\,\Omega$.
La fuente ve $R_{\text{eq}} = 4 + 4 = 8\,\Omega$, así que $i = 30/8 = 3.75\,\text{A}$.

*Solución (volver).*
Entre el nodo 1 y tierra hay un divisor formado por $R_1$ y el equivalente de $4\,\Omega$:

$$
v_a = \frac{4}{4 + 4}\,30 = 15\,\text{V}
$$

En el nodo $a$ la corriente se divide entre la rama de $12\,\Omega$ y la de $6\,\Omega$:

$$
i_{R_2} = \frac{6}{12 + 6}\,3.75 = 1.25\,\text{A},
\qquad
i_{R_3} = \frac{12}{12 + 6}\,3.75 = 2.5\,\text{A}
$$

Sobre la rama $R_3 + R_4$ hay $15\,\text{V}$, y otro divisor de tensión da $v_b = \frac{4}{2 + 4}\,15 = 10\,\text{V}$.

*Verificación.*
LCK en $a$: $1.25 + 2.5 = 3.75\,\text{A}$.
La fuente entrega $30 \cdot 3.75 = 112.5\,\text{W}$; los resistores absorben $3.75^2 \cdot 4 = 56.25$, $1.25^2 \cdot 12 = 18.75$, $2.5^2 \cdot 2 = 12.5$ y $2.5^2 \cdot 4 = 25\,\text{W}$, que suman $112.5\,\text{W}$.

??? example "Código del ejemplo propio 2.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/propio_2_5.cir"
        ```

    === "Python"

        ```python title="propio_2_5.py"
        --8<-- "src/course/apuntes/cap02/propio_2_5.py"
        ```

    === "Octave"

        ```matlab title="propio_2_5.m"
        --8<-- "src/course/apuntes/cap02/propio_2_5.m"
        ```

*Libro: sección 2.6, ecuaciones (2.33)–(2.45), figuras 2.31–2.45, ejemplos 2.9–2.13, pp. 45–52.*

## 2.7 Transformaciones estrella-delta

### Cuando no hay serie ni paralelo

![Red puente: fuente vs en serie con R1 alimenta un rombo formado por R2, R3, R5 y R6, con R4 cruzando entre los vértices laterales.](img/cap02/fig-2-46.png)

En el puente de la figura 2.46 ningún par de resistores del rombo está en serie ni en paralelo: cada vértice tiene tres ramas.
La red de tres barras del ejemplo propio 2.8 tiene el mismo problema.
La solución es reemplazar un grupo de tres resistores por otro grupo de tres que sea equivalente visto desde sus tres terminales, elegido de modo que después sí aparezcan combinaciones serie y paralelo.

Los dos grupos de tres terminales son:

- **Estrella (Y) o T**: tres resistores $R_1$, $R_2$, $R_3$ que salen de un nodo central $n$ hacia los terminales $a$, $b$, $c$.
- **Delta (Δ) o π**: tres resistores que forman un triángulo entre $a$, $b$, $c$; se nombra $R_a$ al lado **opuesto** al vértice $a$ (el que une $b$ con $c$), y lo mismo con $R_b$ y $R_c$.

![a) Estrella: R1, R2 y R3 unidos en un nodo central, hacia los terminales 1, 3 y la línea inferior que une 2 con 4; b) la misma red dibujada como T.](img/cap02/fig-2-47.png)

![a) Delta: Rc arriba entre los terminales 1 y 3, Rb y Ra bajando hacia la línea inferior que une 2 con 4; b) la misma red dibujada como π.](img/cap02/fig-2-48.png)

En las figuras 2.47 y 2.48 los terminales 2 y 4 están unidos por un cable, así que cada red tiene tres terminales efectivos.

![Delta con lados Ra (entre b y c), Rb (entre a y c) y Rc (entre a y b), superpuesta con una estrella de nodo central n y ramas R1 hacia a, R2 hacia b y R3 hacia c.](img/cap02/fig-2-49.png)

### Origen de las fórmulas

Para que las dos redes sean equivalentes, la resistencia vista entre cada par de terminales, con el tercero libre, debe ser la misma.
Con la notación de la figura 2.49 y $\Sigma = R_a + R_b + R_c$ para la suma de los tres lados de la delta, cada par de terminales da una ecuación.
Entre $a$ y $b$, la estrella presenta $R_1$ y $R_2$ en serie (por $R_3$ no circula corriente, porque $c$ está libre), y la delta presenta el lado $R_c$ en paralelo con el camino $R_b + R_a$ que pasa por $c$:

$$
R_1 + R_2 = \frac{R_c\,(R_a + R_b)}{\Sigma}
$$

Del mismo modo, entre $b$ y $c$ y entre $a$ y $c$:

$$
R_2 + R_3 = \frac{R_a\,(R_b + R_c)}{\Sigma},
\qquad
R_1 + R_3 = \frac{R_b\,(R_a + R_c)}{\Sigma}
$$

Son las ecuaciones (2.47b), (2.47c) y (2.47a) del libro, que las escribe con los terminales numerados de las figuras 2.47 y 2.48: el terminal 1 es $a$, el 3 es $b$ y la línea que une 2 con 4 es $c$.

!!! warning "Errata del libro"
    (2.47c), p. 53, dice $R_{34} = R_2 = R_3$; debe decir $R_{34} = R_2 + R_3$, porque entre los terminales 3 y 4 la estrella presenta $R_2$ y $R_3$ en serie.

Al sumar las tres ecuaciones, cada rama de la estrella aparece dos veces y cada producto de dos lados de la delta también:

$$
R_1 + R_2 + R_3 = \frac{R_aR_b + R_bR_c + R_cR_a}{\Sigma}
$$

Restando de esta suma la ecuación del par $b$-$c$ se elimina todo lo que contiene $R_a$ y queda $R_1 = R_bR_c/\Sigma$; restando la del par $a$-$c$ queda $R_2$, y restando la del par $a$-$b$, $R_3$.
El libro llega al mismo resultado por otro camino: resta dos de las ecuaciones para obtener $R_1 - R_2$ (ecuación 2.48) y la combina con la tercera.

La deducción se apoya sólo en la condición de igual resistencia entre cada par de terminales.
Las tres condiciones bastan porque cada red tiene tres resistores: tres ecuaciones determinan las tres incógnitas.

### De delta a estrella

$$
R_1 = \frac{R_b R_c}{R_a + R_b + R_c}
\tag{2.49}
$$

$$
R_2 = \frac{R_c R_a}{R_a + R_b + R_c}
\tag{2.50}
$$

$$
R_3 = \frac{R_a R_b}{R_a + R_b + R_c}
\tag{2.51}
$$

La regla, citada del libro: «Cada resistor de la red Y es el producto de los resistores de las dos ramas Δ adyacentes dividido entre la suma de los tres resistores de Δ» (p. 54).
«Adyacentes» quiere decir los dos lados del triángulo que llegan al vértice donde termina esa rama de la estrella.
Así, $R_1$ termina en el vértice $a$, al que llegan los lados $R_b$ y $R_c$; el lado opuesto, $R_a$, no figura en el numerador.

Para aplicar la transformación se agrega un nodo nuevo, $n$, que es el centro de la estrella, y se quitan los tres lados de la delta; los terminales $a$, $b$ y $c$ quedan donde estaban.
Como cada producto de dos lados es menor que el producto de uno de ellos por la suma de los tres, cada rama de la estrella es menor que cualquiera de los dos lados que llegan a su vértice.

### Ejemplo 2.14 del libro: de delta a estrella

Se pide la estrella equivalente a una delta con $R_a = 15\,\Omega$, $R_b = 10\,\Omega$ y $R_c = 25\,\Omega$ (p. 55).

![Figura 2.50 del libro. a) Delta con Rc = 25 Ω arriba entre los terminales a y b, Rb = 10 Ω a la izquierda entre a y c, y Ra = 15 Ω a la derecha entre b y c. b) La estrella equivalente sobre el mismo triángulo punteado: R1 = 5 Ω hacia a, R2 = 7.5 Ω hacia b y R3 = 3 Ω hacia c.](img/cap02/fig-2-50.png)

*Planteo.*
Cada lado de la delta lleva la letra del vértice opuesto: $R_c = 25\,\Omega$ une $a$ con $b$, $R_b = 10\,\Omega$ une $a$ con $c$ y $R_a = 15\,\Omega$ une $b$ con $c$.
Las incógnitas son las tres ramas de la estrella: $R_1$ hacia $a$, $R_2$ hacia $b$ y $R_3$ hacia $c$.

*Ecuaciones.*
Las ecuaciones (2.49) a (2.51), con el denominador común $R_a + R_b + R_c = 15 + 10 + 25 = 50\,\Omega$.

*Solución.*
Para cada rama se multiplican los dos lados que llegan a su vértice:

$$
R_1 = \frac{R_bR_c}{50} = \frac{10 \cdot 25}{50} = 5\,\Omega,
\qquad
R_2 = \frac{R_cR_a}{50} = \frac{25 \cdot 15}{50} = 7.5\,\Omega
$$

$$
R_3 = \frac{R_aR_b}{50} = \frac{15 \cdot 10}{50} = 3\,\Omega
$$

*Verificación.*
La resistencia entre cada par de terminales debe coincidir en las dos redes:

| Par | Estrella | Delta |
|:--|:--|:--|
| $a$-$b$ | $5 + 7.5 = 12.5\,\Omega$ | $25 \parallel (15 + 10) = 12.5\,\Omega$ |
| $b$-$c$ | $7.5 + 3 = 10.5\,\Omega$ | $15 \parallel (10 + 25) = 10.5\,\Omega$ |
| $a$-$c$ | $5 + 3 = 8\,\Omega$ | $10 \parallel (15 + 25) = 8\,\Omega$ |

La transformación inversa, con las ecuaciones (2.53) a (2.55) de la subsección siguiente, devuelve la delta: la suma de productos es $5 \cdot 7.5 + 7.5 \cdot 3 + 3 \cdot 5 = 75$, y $75/5 = 15\,\Omega$, $75/7.5 = 10\,\Omega$ y $75/3 = 25\,\Omega$.

??? example "Código del ejemplo 2.14"

    === "Python"

        ```python title="ejemplo_2_14.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_14.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_14.m"
        ```

### De estrella a delta

Las fórmulas inversas se obtienen de las ecuaciones (2.49) a (2.51) sin resolver otro sistema.
Se forma la suma de los productos de las ramas de la estrella tomadas de a dos; cada producto tiene denominador $\Sigma^2$ y en el numerador el factor común $R_aR_bR_c$:

$$
R_1R_2 + R_2R_3 + R_3R_1
= \frac{R_aR_bR_c\,(R_c + R_a + R_b)}{\Sigma^2}
= \frac{R_aR_bR_c}{R_a + R_b + R_c}
\tag{2.52}
$$

Al dividir la ecuación (2.52) por $R_1 = R_bR_c/\Sigma$ se cancelan $R_b$, $R_c$ y $\Sigma$ y queda $R_a$; lo mismo ocurre con $R_2$ y $R_3$:

$$
R_a = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_1}
\tag{2.53}
$$

$$
R_b = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_2}
\tag{2.54}
$$

$$
R_c = \frac{R_1 R_2 + R_2 R_3 + R_3 R_1}{R_3}
\tag{2.55}
$$

El numerador es el mismo en las tres; el denominador es la rama de la estrella **opuesta** al lado de la delta que se calcula, es decir, la que no toca ninguno de los dos vértices de ese lado.
Para aplicar la transformación se quitan las tres ramas de la estrella y su nodo central, y se conectan los tres lados de la delta entre los terminales.

#### Problema de práctica 2.14: de estrella a delta

Se pide la red delta equivalente a la red estrella de la figura 2.51 (p. 56).
Respuesta del libro: $R_a = 140\,\Omega$, $R_b = 70\,\Omega$, $R_c = 35\,\Omega$.

![Figura 2.51 del libro: red estrella con R1 = 10 Ω hacia el terminal a, R2 = 20 Ω hacia el terminal b y R3 = 40 Ω hacia el terminal c.](img/cap02/fig-2-51.png)

*Planteo.*
Es el camino inverso del ejemplo 2.14.
En la delta, $R_a$ es el lado opuesto al vértice $a$ (entre $b$ y $c$), $R_b$ el opuesto a $b$ y $R_c$ el opuesto a $c$.

*Ecuaciones.*
Las ecuaciones (2.53) a (2.55): el numerador común es $R_1R_2 + R_2R_3 + R_3R_1$ y cada lado se divide por la rama de la estrella opuesta.

*Solución.*

$$
R_1R_2 + R_2R_3 + R_3R_1 = 200 + 800 + 400 = 1400\,\Omega^2
$$

$$
R_a = \frac{1400}{10} = 140\,\Omega,
\qquad
R_b = \frac{1400}{20} = 70\,\Omega,
\qquad
R_c = \frac{1400}{40} = 35\,\Omega
$$

*Verificación.*
La transformación inversa, ecuaciones (2.49) a (2.51), devuelve la estrella: $\Sigma = 245\,\Omega$, $R_1 = 70 \cdot 35/245 = 10\,\Omega$, $R_2 = 35 \cdot 140/245 = 20\,\Omega$ y $R_3 = 140 \cdot 70/245 = 40\,\Omega$.
Entre $a$ y $b$, con $c$ abierto, la estrella presenta $10 + 20 = 30\,\Omega$, y la delta $35 \parallel (140 + 70) = 35 \cdot 210/245 = 30\,\Omega$.

??? example "Código del problema de práctica 2.14"

    === "Python"

        ```python title="problema_de_practica_2_14.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_14.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_14.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_14.m"
        ```

### Caso equilibrado

Las redes están equilibradas cuando los tres resistores de cada una son iguales: $R_1 = R_2 = R_3 = R_Y$ y $R_a = R_b = R_c = R_\Delta$ (ecuación 2.56).

!!! warning "Errata del libro"
    (2.56), p. 55, dice $R_a = R_b = R_c = R_d$; debe decir $R_a = R_b = R_c = R_\Delta$, porque la ecuación (2.57) llama $R_\Delta$ al valor común de la delta.

Con tres lados iguales, la ecuación (2.49) da $R_Y = R_\Delta \cdot R_\Delta/(3R_\Delta)$, y la (2.53), $R_\Delta = 3R_Y^2/R_Y$:

$$
R_Y = \frac{R_\Delta}{3},
\qquad
R_\Delta = 3R_Y
\tag{2.57}
$$

Una delta de tres resistores de $30\,\Omega$ equivale a una estrella de tres resistores de $10\,\Omega$.
Que la estrella tenga resistores menores es razonable: entre dos terminales, la estrella pone dos resistores en serie, mientras que la delta ofrece dos caminos en paralelo.
En el ejemplo, entre dos terminales la estrella presenta $10 + 10 = 20\,\Omega$ y la delta $30 \parallel 60 = 20\,\Omega$.
Este caso es el habitual en sistemas trifásicos equilibrados, donde cargas y bobinados se conectan en estrella o en delta y se pasa de una forma a la otra con este factor 3.

!!! tip "Cómo elegir qué transformar"
    Se busca un triángulo (o una estrella) cuya transformación deje resistores en serie o en paralelo.
    La transformación conserva las tensiones de los tres terminales, pero no las corrientes internas: una vez reducido el circuito, las corrientes de los resistores originales se calculan volviendo al circuito original con las tensiones de nodo.

### Ejemplo propio 2.6: un puente con una delta

Una fuente de $100\,\text{V}$ está entre los nodos $a$ ($+$) y $b$.
Del nodo $a$ salen dos resistores hacia los nodos $c$ y $d$; entre $c$ y $d$ hay un resistor que cruza, y desde $c$ y $d$ otros dos bajan a $b$ (la forma de la figura 2.46 sin $R_1$).
La notación de dos subíndices indica los nodos de cada resistor:

| Resistor | $R_{ac}$ | $R_{ad}$ | $R_{cd}$ | $R_{cb}$ | $R_{db}$ |
|:--|:--:|:--:|:--:|:--:|:--:|
| Valor ($\Omega$) | 20 | 50 | 30 | 14 | 5 |

![Puente en forma de rombo: el nodo a arriba, c a la izquierda, d a la derecha y b abajo. Rac = 20 Ω une a con c, Rad = 50 Ω une a con d, Rcb = 14 Ω une c con b, Rdb = 5 Ω une d con b, y Rcd = 30 Ω cruza de c a d, con la corriente i_cd de c hacia d. La fuente de 100 V, a la izquierda, tiene el + hacia a y el − hacia b; la corriente i sale por el + hacia a.](img/cap02/esquema-puente-delta.png)

Se pide $R_{ab}$, la corriente $i$ de la fuente y la corriente en $R_{cd}$.

*Planteo.*
Los resistores de 20, 50 y 30 Ω forman la delta $a$-$c$-$d$.
Se la reemplaza por una estrella con nodo central $n$; los resistores de 14 y 5 Ω quedan en serie con ramas de la estrella.

*Ecuaciones.*
Ecuaciones (2.49) a (2.51) para la estrella; después, serie, paralelo y la ley de Ohm con las tensiones de nodo de $c$ y $d$.

*Solución (transformar).*
La suma de la delta es $\Sigma = 20 + 50 + 30 = 100\,\Omega$.
Cada rama de la estrella es el producto de los dos lados que llegan a su vértice, dividido por $\Sigma$:

$$
R_{an} = \frac{20 \cdot 50}{100} = 10\,\Omega,
\qquad
R_{cn} = \frac{20 \cdot 30}{100} = 6\,\Omega,
\qquad
R_{dn} = \frac{50 \cdot 30}{100} = 15\,\Omega
$$

*Solución (reducir).*
De $n$ a $b$ hay dos caminos: por $c$, $6 + 14 = 20\,\Omega$, y por $d$, $15 + 5 = 20\,\Omega$; en paralelo dan $10\,\Omega$.

$$
R_{ab} = 10 + 10 = 20\,\Omega,
\qquad
i = \frac{100}{20} = 5\,\text{A}
$$

*Solución (volver).*
Como los dos caminos valen lo mismo, cada uno lleva $2.5\,\text{A}$.
Tomando $b$ como referencia: $v_c = 2.5 \cdot 14 = 35\,\text{V}$ y $v_d = 2.5 \cdot 5 = 12.5\,\text{V}$.
Estas tensiones de nodo valen también en el circuito original, así que

$$
i_{cd} = \frac{35 - 12.5}{30} = 0.75\,\text{A}\quad\text{(de } c \text{ hacia } d\text{)}
$$

*Verificación.*
Corrientes que salen de $a$ por los resistores originales: $(100 - 35)/20 = 3.25\,\text{A}$ y $(100 - 12.5)/50 = 1.75\,\text{A}$, que suman los $5\,\text{A}$ de la fuente.
LCK en $c$: entran $3.25\,\text{A}$, salen $0.75$ hacia $d$ y $2.5$ hacia $b$.
Potencias absorbidas: $211.25 + 153.125 + 16.875 + 87.5 + 31.25 = 500\,\text{W}$, igual a $100 \cdot 5$ entregados por la fuente.
El puente estaría equilibrado ($i_{cd} = 0$) si $R_{ac}R_{db} = R_{ad}R_{cb}$; aquí $100 \ne 700$.

??? example "Código del ejemplo propio 2.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/propio_2_6.cir"
        ```

    === "Python"

        ```python title="propio_2_6.py"
        --8<-- "src/course/apuntes/cap02/propio_2_6.py"
        ```

    === "Octave"

        ```matlab title="propio_2_6.m"
        --8<-- "src/course/apuntes/cap02/propio_2_6.m"
        ```

!!! warning "Error típico"
    Buscar la corriente de $R_{cd}$ en una rama de la estrella.
    La estrella es un reemplazo visto desde afuera; el resistor de 30 Ω ya no existe en el circuito transformado.

### Ejemplo 2.15 del libro: dos estrellas y una delta

Una fuente de $120\,\text{V}$ entre $a$ y $b$ alimenta una red de seis resistores con dos nodos internos, $c$ y $n$; se piden la resistencia equivalente $R_{ab}$ y la corriente $i$ de la fuente (pp. 56–58).

![Figura 2.52 del libro: la fuente de 120 V (+ arriba) entre los terminales a y b, con la corriente i entrando por a. De a bajan 12.5 Ω hasta el nodo c, 10 Ω hasta el nodo n y, a la derecha, 30 Ω directamente hasta b; un resistor de 5 Ω une c con n; de c bajan 15 Ω y de n 20 Ω hasta b.](img/cap02/fig-2-52.png)

*Planteo.*
Los resistores, por los nodos que unen, son: $12.5\,\Omega$ ($a$-$c$), $10\,\Omega$ ($a$-$n$), $5\,\Omega$ ($c$-$n$), $15\,\Omega$ ($c$-$b$), $20\,\Omega$ ($n$-$b$) y $30\,\Omega$ ($a$-$b$).
Salvo el de $30\,\Omega$, que está en paralelo con todo lo demás, ningún par está en serie ni en paralelo: a los nodos $c$ y $n$ llegan tres resistores.
En la red hay dos estrellas, centradas en $n$ y en $c$, y tres deltas ($a$-$c$-$n$, $c$-$n$-$b$ y $a$-$n$-$b$); basta transformar una.
Se elige, como el libro, la estrella centrada en $n$: sus ramas van a $a$ ($10\,\Omega$), a $b$ ($20\,\Omega$) y a $c$ ($5\,\Omega$), y la delta que la reemplaza une esos tres nodos, entre los cuales ya hay resistores con los que quedará en paralelo.

*Ecuaciones.*
Las ecuaciones (2.53) a (2.55): cada lado de la delta es la suma de productos de las ramas de a dos, dividida por la rama opuesta.

*Solución (transformar).*
La suma de productos es $10 \cdot 20 + 20 \cdot 5 + 5 \cdot 10 = 350$.
El lado opuesto a la rama de $a$ une $b$ con $c$; el opuesto a la rama de $b$ une $a$ con $c$; el opuesto a la rama de $c$ une $a$ con $b$:

$$
R_{bc} = \frac{350}{10} = 35\,\Omega,
\qquad
R_{ac} = \frac{350}{20} = 17.5\,\Omega,
\qquad
R_{ab}' = \frac{350}{5} = 70\,\Omega
$$

*Solución (reducir).*
El nodo $n$ desaparece y cada lado nuevo queda en paralelo con un resistor que ya estaba:

$$
70 \parallel 30 = \frac{70 \cdot 30}{100} = 21\,\Omega \quad (a\text{-}b),
\qquad
12.5 \parallel 17.5 = \frac{12.5 \cdot 17.5}{30} = 7.292\,\Omega \quad (a\text{-}c)
$$

$$
15 \parallel 35 = \frac{15 \cdot 35}{50} = 10.5\,\Omega \quad (c\text{-}b)
$$

Los equivalentes $a$-$c$ y $c$-$b$ están en serie, y su suma, en paralelo con el equivalente $a$-$b$:

$$
R_{ab} = (7.292 + 10.5) \parallel 21 = \frac{17.792 \cdot 21}{17.792 + 21} = 9.632\,\Omega,
\qquad
i = \frac{120}{9.632} = 12.46\,\text{A}
$$

*Verificación.*
El libro lo comprueba con la transformación contraria (la delta $c$-$a$-$n$ a estrella) y llega a $9.631\,\Omega$; la diferencia es de redondeo de los valores intermedios.
Una comprobación que no usa ninguna transformación es la LCK en los nodos $c$ y $n$ del circuito original, con $b$ como referencia y $v_a = 120\,\text{V}$:

$$
\begin{aligned}
\frac{v_c - 120}{12.5} + \frac{v_c - v_n}{5} + \frac{v_c}{15} &= 0 \\
\frac{v_n - 120}{10} + \frac{v_n - v_c}{5} + \frac{v_n}{20} &= 0
\end{aligned}
$$

La solución numérica es $v_c = 70.82\,\text{V}$ y $v_n = 74.75\,\text{V}$.
La corriente de la fuente es la suma de las tres que salen de $a$: $(120 - 70.82)/12.5 + (120 - 74.75)/10 + 120/30 = 3.934 + 4.525 + 4 = 12.46\,\text{A}$, y $R_{ab} = 120/12.46 = 9.63\,\Omega$.
Balance de potencia: los seis resistores absorben $193.5 + 204.7 + 3.1 + 334.4 + 279.4 + 480.0 = 1495.1\,\text{W}$, y la fuente entrega $120 \cdot 12.459 = 1495.1\,\text{W}$.
Por el resistor de $5\,\Omega$ circulan sólo $(74.75 - 70.82)/5 = 0.79\,\text{A}$, de $n$ hacia $c$: los nodos $c$ y $n$ están casi al mismo potencial.

??? example "Código del ejemplo 2.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_15.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_15.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_15.m"
        ```

#### Problema de práctica 2.15: un puente alimentado por una fuente

En el circuito de puente de la figura 2.54 se piden $R_{ab}$ e $i$ (p. 58).
Respuesta del libro: $R_{ab} = 40\,\Omega$, $i = 2.5\,\text{A}$.

![Figura 2.54 del libro: una fuente de 100 V entre los terminales a y b; la corriente i entra por a y pasa por un resistor de 13 Ω hasta el nodo superior del puente; de ahí bajan 24 Ω a la izquierda y 10 Ω a la derecha; un resistor de 20 Ω une los dos nodos intermedios; de ellos bajan 30 Ω y 50 Ω hasta la línea de b.](img/cap02/fig-2-54.png)

*Planteo.*
Se nombran los nodos del puente: $p$ el superior, $m$ el intermedio de la izquierda y $q$ el de la derecha.
Ningún par de resistores del puente está en serie ni en paralelo; como en el ejemplo 2.15, se transforma la delta $p$-$m$-$q$, formada por los resistores de $24\,\Omega$ ($p$-$m$), $10\,\Omega$ ($p$-$q$) y $20\,\Omega$ ($m$-$q$), en una estrella.

*Ecuaciones.*
Ecuaciones (2.49) a (2.51): cada rama de la estrella es el producto de los dos lados de la delta que llegan a su vértice, dividido por $\Sigma = 24 + 10 + 20 = 54\,\Omega$.

*Solución.*

$$
R_p = \frac{24 \cdot 10}{54} = 4.4444\,\Omega,
\qquad
R_m = \frac{24 \cdot 20}{54} = 8.8889\,\Omega,
\qquad
R_q = \frac{10 \cdot 20}{54} = 3.7037\,\Omega
$$

La rama $R_m$ queda en serie con el resistor de $30\,\Omega$ y la $R_q$ con el de $50\,\Omega$, y esos dos caminos están en paralelo:

$$
(8.8889 + 30) \parallel (3.7037 + 50) = \frac{38.8889 \cdot 53.7037}{92.5926} = 22.5556\,\Omega
$$

$$
R_{ab} = 13 + 4.4444 + 22.5556 = 40\,\Omega,
\qquad
i = \frac{100}{40} = 2.5\,\text{A}
$$

*Verificación.*
Análisis nodal del circuito original, sin transformación: $v_p = 100 - 13 \cdot 2.5 = 67.5\,\text{V}$, y la LCK en $m$ y en $q$ da $v_m = 43.5\,\text{V}$ y $v_q = 52.5\,\text{V}$.
Las corrientes son $1\,\text{A}$ por el de $24\,\Omega$, $1.5\,\text{A}$ por el de $10\,\Omega$, $0.45\,\text{A}$ de $q$ a $m$ por el de $20\,\Omega$, $1.45\,\text{A}$ por el de $30\,\Omega$ y $1.05\,\text{A}$ por el de $50\,\Omega$.
En $p$ entran $2.5\,\text{A}$ y salen $1 + 1.5$; en la línea de $b$ llegan $1.45 + 1.05 = 2.5\,\text{A}$.

??? example "Código del problema de práctica 2.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_15.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_15.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_15.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_15.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_15.m"
        ```

*Libro: sección 2.7, ecuaciones (2.46)–(2.57), figuras 2.46–2.54, ejemplos 2.14–2.15, pp. 52–58.*

## 2.8 Aplicaciones

### Sistemas de iluminación

Una lámpara se modela como un resistor.
Con $N$ lámparas iguales y una tensión de línea $V_o$ hay dos conexiones posibles (figura 2.55):

![a) N lámparas conectadas en paralelo a una toma de corriente de tensión Vo; b) N lámparas conectadas en serie, formando un anillo alimentado por la misma toma.](img/cap02/fig-2-55.png)


- **en paralelo**, cada lámpara recibe $V_o$ y funciona independientemente de las demás; así se cablea una vivienda;
- **en serie**, cada lámpara recibe $V_o/N$; el cableado es más simple, pero un solo filamento cortado abre todo el circuito, y para localizarlo hay que probar lámpara por lámpara.

En los dos casos se supone que los cables de conexión son conductores ideales.

### Ejemplo 2.16 del libro: tres lámparas y una batería

Una batería de $9\,\text{V}$ alimenta una lámpara de $20\,\text{W}$ en paralelo con otras dos, de $15\,\text{W}$ y $10\,\text{W}$, conectadas en serie entre sí; se piden la corriente de la batería, la de cada lámpara y la resistencia de cada lámpara (pp. 59–60).

![Figura 2.56 del libro. a) Una batería de 9 V con una lámpara de 20 W en paralelo y, en otra rama, una de 15 W en serie con una de 10 W. b) El modelo resistivo: la corriente total I sale de la batería; I1 va hacia R1, la lámpara de 20 W, con la tensión V1; I2 baja por R2 y R3 en serie, con las tensiones V2 y V3 (+ arriba en cada uno).](img/cap02/fig-2-56.png)

*Planteo.*
Cada lámpara se modela como un resistor: $R_1$ la de $20\,\text{W}$, $R_2$ la de $15\,\text{W}$ y $R_3$ la de $10\,\text{W}$.
No se conoce ninguna resistencia, pero sí la potencia que absorbe cada lámpara en este circuito, y eso fija el orden del cálculo: primero las corrientes, con el balance de potencia y la LCK, y al final las resistencias.
$R_1$ está en paralelo con la batería, de modo que su tensión es $V_1 = 9\,\text{V}$; $R_2$ y $R_3$ están en serie, llevan la misma corriente $I_2$ y se reparten los $9\,\text{V}$: $V_2 + V_3 = 9\,\text{V}$.

*Ecuaciones.*
Balance de potencia en la batería, $9I = p_1 + p_2 + p_3$; potencia de la lámpara 1, $p_1 = V_1I_1$; LCK en el nodo superior, $I = I_1 + I_2$; y $p = I^2R$ en cada lámpara.

*Solución.*

$$
I = \frac{20 + 15 + 10}{9} = \frac{45}{9} = 5\,\text{A},
\qquad
I_1 = \frac{p_1}{V_1} = \frac{20}{9} = 2.222\,\text{A}
$$

$$
I_2 = I - I_1 = 5 - 2.222 = 2.778\,\text{A}
$$

$$
R_1 = \frac{p_1}{I_1^2} = \frac{20}{2.222^2} = 4.05\,\Omega,
\qquad
R_2 = \frac{p_2}{I_2^2} = \frac{15}{2.778^2} = 1.944\,\Omega,
\qquad
R_3 = \frac{p_3}{I_2^2} = \frac{10}{2.778^2} = 1.296\,\Omega
$$

*Verificación.*
Por otro camino, $R_1 = V_1^2/p_1 = 81/20 = 4.05\,\Omega$.
La rama serie debe presentar $9/I_2 = 9/2.778 = 3.24\,\Omega$, y $R_2 + R_3 = 1.944 + 1.296 = 3.24\,\Omega$.
Las dos lámparas en serie se reparten los $9\,\text{V}$ en $V_2 = p_2/I_2 = 5.4\,\text{V}$ y $V_3 = p_3/I_2 = 3.6\,\text{V}$, en la proporción $3:2$ de sus resistencias.
La batería ve $4.05 \parallel 3.24 = 1.8\,\Omega$, y $9/1.8 = 5\,\text{A}$, la corriente total.

??? example "Código del ejemplo 2.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/ejemplo_2_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_2_16.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_16.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_16.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 2.16, p. 60, dice $R_2 = 1.945\,\Omega$ y $R_3 = 1.297\,\Omega$, calculados con $2.777\,\text{A}$; debe decir $R_2 = 1.944\,\Omega$ y $R_3 = 1.296\,\Omega$, porque la corriente es $I_2 = 25/9 = 2.778\,\text{A}$, el valor que el libro obtuvo dos líneas antes, y con esos resistores $9\,\text{V}$ dan otra vez $2.778\,\text{A}$.

#### Problema de práctica 2.16: diez lámparas en paralelo y diez en serie

Con la figura 2.55, diez lámparas de $40\,\text{W}$ se conectan en paralelo a una toma de $110\,\text{V}$, y otras diez se conectan en serie a la misma tensión; se pide la corriente de cada lámpara en los dos casos (p. 60).
Respuesta del libro: $0.364\,\text{A}$ en paralelo y $3.64\,\text{A}$ en serie.

![Figura 2.55 del libro: a) N lámparas en paralelo con una toma de tensión Vo; b) N lámparas en serie, en un anillo alimentado por la misma toma.](img/cap02/fig-2-55.png)

*Planteo.*
La respuesta del libro corresponde a que cada lámpara disipe sus $40\,\text{W}$ en su conexión: en serie se trata de lámparas para ese uso, con una tensión nominal de $110/10 = 11\,\text{V}$.
En los dos casos las diez lámparas toman $400\,\text{W}$ de la toma.
En paralelo cada lámpara tiene los $110\,\text{V}$; en serie, una sola corriente recorre las diez, que se reparten la tensión por igual.

*Ecuaciones.*

$$
I_{\text{toma}} = \frac{10 \cdot 40}{110},
\qquad
i_{\text{paralelo}} = \frac{I_{\text{toma}}}{10},
\qquad
i_{\text{serie}} = I_{\text{toma}}
$$

*Solución.*

$$
I_{\text{toma}} = \frac{400}{110} = 3.636\,\text{A},
\qquad
i_{\text{paralelo}} = 0.364\,\text{A},
\qquad
i_{\text{serie}} = 3.64\,\text{A}
$$

Las resistencias son muy distintas: en paralelo, $R = 110^2/40 = 302.5\,\Omega$ por lámpara; en serie, $R = 40/3.6364^2 = 3.025\,\Omega$ por lámpara, con $11\,\text{V}$ cada una.
Una lámpara de $40\,\text{W}$ para $110\,\text{V}$ conectada en una serie de diez tendría sólo $11\,\text{V}$ y llevaría $110/3025 = 0.0364\,\text{A}$, la centésima parte de la potencia.

*Verificación.*
Cada lámpara disipa $40\,\text{W}$: $110 \cdot 0.36364 = 40\,\text{W}$ en paralelo y $11 \cdot 3.6364 = 40\,\text{W}$ en serie.
La simulación de las dos conexiones, con esas resistencias, da las mismas corrientes.

??? example "Código del problema de práctica 2.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_16.cir"
        ```

    === "Python"

        ```python title="problema_de_practica_2_16.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_16.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_16.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_16.m"
        ```

En una instalación real además hay que contar la resistencia de los cables, que en los ejemplos anteriores se supuso nula.

### Ejemplo propio 2.7: caída de tensión en un alimentador

Diez lámparas de $100\,\text{W}$ para $220\,\text{V}$ se conectan en paralelo al final de un alimentador cuya resistencia total (ida y vuelta) es $1\,\Omega$.
La fuente es de $220\,\text{V}$.
Se pide la tensión que reciben las lámparas, la potencia de cada una y la pérdida en el alimentador; y comparar con las mismas lámparas conectadas en serie.

![La fuente de 220 V, con el + arriba, alimenta por un resistor de 1 Ω, que representa el alimentador de ida y vuelta, a diez lámparas de 100 W y 220 V conectadas en paralelo; se dibujan tres resistores R_L y puntos suspensivos por las demás. La corriente I sale por el + de la fuente; la tensión V_L de las lámparas tiene el + arriba.](img/cap02/esquema-alimentador.png)

*Planteo.*
Cada lámpara, tomada como resistor lineal con su valor nominal: $R_L = 220^2/100 = 484\,\Omega$.
Las diez en paralelo: $484/10 = 48.4\,\Omega$, en serie con el alimentador.

*Ecuaciones.*
La corriente de la serie, $I = V/(R_{\text{par}} + R_{\text{alim}})$; la tensión de las lámparas, por el divisor de tensión, $V_L = \frac{R_{\text{par}}}{R_{\text{par}} + R_{\text{alim}}}\,V$; la potencia de cada lámpara, $V_L^2/R_L$.

*Solución.*

$$
I = \frac{220}{48.4 + 1} = 4.453\,\text{A},
\qquad
V_L = \frac{48.4}{49.4}\,220 = 215.55\,\text{V}
$$

La caída en el alimentador es $4.45\,\text{V}$, el $2.02\,\%$ de la tensión de la fuente.
Cada lámpara toma $0.4453\,\text{A}$ y disipa $V_L^2/R_L = 95.99\,\text{W}$, un 4 % menos que su valor nominal, porque la potencia depende del cuadrado de la tensión.

*Verificación.*
Lámparas: $10 \cdot 95.99 = 959.92\,\text{W}$; alimentador: $4.453^2 \cdot 1 = 19.83\,\text{W}$; suma $979.76\,\text{W}$, igual a $220 \cdot 4.453$.

*Comparación en serie.*
Con las diez lámparas en serie la resistencia total es $4841\,\Omega$, la corriente $45.45\,\text{mA}$ y cada lámpara recibe $22.0\,\text{V}$ y disipa $1.0\,\text{W}$: prácticamente no encienden.
Las lámparas de una guirnalda en serie se fabrican para $V_o/N$, no para $V_o$.

!!! note "Sobre el modelo"
    Un filamento incandescente es un resistor no lineal: su resistencia en frío es mucho menor que en caliente.
    Tomar $R_L$ del valor nominal es una aproximación razonable cerca de la tensión nominal, pero no en el caso en serie.

??? example "Código del ejemplo propio 2.7"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap02/propio_2_7.cir"
        ```

    === "Python"

        ```python title="propio_2_7.py"
        --8<-- "src/course/apuntes/cap02/propio_2_7.py"
        ```

    === "Octave"

        ```matlab title="propio_2_7.m"
        --8<-- "src/course/apuntes/cap02/propio_2_7.m"
        ```

### Potenciómetro

El potenciómetro es un divisor de tensión ajustable.
Con el contacto deslizante $b$ entre los extremos $a$ y $c$ y la tensión de entrada aplicada entre $a$ y $c$, la resistencia total $R_{ac} = R_{ab} + R_{bc}$ no cambia al mover el contacto, y la salida es la fracción que corresponde al tramo $b$-$c$ (ecuación 2.31):

$$
V_{\text{sal}} = V_{bc} = \frac{R_{bc}}{R_{ac}}\,V_{\text{ent}}
\tag{2.58}
$$

La salida crece cuando el contacto se acerca a $a$ y disminuye cuando se acerca a $c$: va de $V_{\text{ent}}$ a cero.
Por ejemplo, en un potenciómetro de $10\,\text{k}\Omega$ con $12\,\text{V}$ aplicados, el contacto a $2.5\,\text{k}\Omega$ del extremo $c$ da $12 \cdot \tfrac{2.5}{10} = 3\,\text{V}$.
Como en todo divisor, la ecuación (2.58) supone que lo que se conecta a la salida toma una corriente despreciable.
Es el clásico control de volumen.

### Medidores analógicos de corriente continua

El amperímetro, el voltímetro y el óhmetro analógicos se construyen alrededor del mismo mecanismo de d'Arsonval: una bobina que gira en el campo de un imán permanente, contra un resorte, y desvía una aguja en proporción a su corriente.
El mecanismo se describe con dos números: la corriente que produce la desviación de plena escala, $I_m$, y su resistencia interna $R_m$.
El libro llama $I_{fs}$ a la corriente de plena escala del instrumento completo: en el voltímetro y en el óhmetro coincide con la del mecanismo, porque toda la corriente pasa por él; en el amperímetro es mayor, porque una parte se desvía por el resistor en derivación.
Para los números de esta sección se usa un mecanismo de $50\,\mu\text{A}$ y $2\,\text{k}\Omega$; por sí solo llega a plena escala con apenas $50\,\mu\text{A} \cdot 2\,\text{k}\Omega = 0.1\,\text{V}$.

El voltímetro se conecta **en paralelo** con el elemento cuya tensión mide y debe tener una resistencia muy grande, para no desviar corriente.
El amperímetro se intercala **en serie** con la rama cuya corriente mide y debe tener una resistencia muy pequeña, para no agregar caída de tensión.
Los dos requisitos tienen el mismo origen: un instrumento ideal no modifica el circuito que mide, de modo que el voltímetro ideal es un circuito abierto y el amperímetro ideal un cortocircuito.

En los tres instrumentos el resistor que se agrega se calcula para la condición más exigente del rango: con la magnitud máxima que se quiere medir, por el mecanismo debe circular exactamente su corriente de plena escala.
Para valores menores la aguja se desvía en proporción.

### Voltímetro: resistor multiplicador

![Voltímetro de una escala: entre las sondas, un resistor multiplicador Rn en serie con el medidor de resistencia Rm, recorrido por la corriente Im.](img/cap02/fig-2-60.png)

En serie con el mecanismo se agrega $R_n$, elegido para que la tensión de plena escala del rango, $V_{fs}$, haga circular la corriente de plena escala.
Los dos resistores están en serie y la tensión entre las sondas es la suma de sus caídas:

$$
V_{fs} = I_{fs}\,(R_n + R_m)
\tag{2.59}
$$

Al despejar $R_n$:

$$
R_n = \frac{V_{fs}}{I_{fs}} - R_m
\tag{2.60}
$$

El primer término, $V_{fs}/I_{fs}$, es la resistencia total que debe tener el voltímetro en ese rango; el multiplicador aporta lo que le falta al mecanismo.
Para un rango de $0$ a $10\,\text{V}$: $R_n = 10/(50\times10^{-6}) - 2000 = 198\,\text{k}\Omega$.
El multiplicador y el mecanismo forman un divisor de tensión: de los $10\,\text{V}$ de plena escala, $9.9\,\text{V}$ quedan en $R_n$ y $0.1\,\text{V}$ en el mecanismo.
El cociente $(R_n + R_m)/V_{fs} = 1/I_{fs}$ se llama **sensibilidad** y se expresa en $\Omega/\text{V}$; aquí vale $20\,\text{k}\Omega/\text{V}$.
Cuanto mayor es, menos corriente toma el voltímetro del circuito que mide.
En un voltímetro de varios rangos, un interruptor elige un multiplicador distinto para cada rango, como en la figura 2.60 b).

### Ejemplo 2.17 del libro: un voltímetro de cuatro rangos

Se diseña un voltímetro con rangos de 0–1 V, 0–5 V, 0–50 V y 0–100 V, con el arreglo de la figura 2.60 b) y un mecanismo de $I_{fs} = 100\,\mu\text{A}$ y $R_m = 2\,\text{k}\Omega$ (p. 64).

![Figura 2.60 b) del libro: voltímetro de escala múltiple. Desde la sonda +, tres multiplicadores R1, R2 y R3 en paralelo llegan a los contactos de 1 V, 10 V y 100 V de un interruptor; el interruptor elige uno y lo conecta en serie con el medidor Rm, recorrido por Im, que vuelve a la sonda −.](img/cap02/fig-2-60b.png)

*Planteo.*
La figura dibuja tres multiplicadores con rangos de 1, 10 y 100 V; el ejemplo usa otros rangos y agrega un cuarto, pero el arreglo es el mismo.
El interruptor conecta un solo multiplicador por vez, en serie con el mecanismo, de modo que cada rango es un voltímetro de una escala y se calcula por separado.
Las incógnitas son $R_1$, $R_2$, $R_3$ y $R_4$, una por rango, de menor a mayor.

*Ecuaciones.*
La ecuación (2.60) en cada rango, con $V_{fs}/I_{fs} = V_{fs}/(100\times10^{-6}) = 10\,\text{k}\Omega$ por cada volt de plena escala.

*Solución.*

| Rango | $V_{fs}/I_{fs}$ | $R_n = V_{fs}/I_{fs} - R_m$ |
|:--|--:|--:|
| 0–1 V | $10\,\text{k}\Omega$ | $R_1 = 10 - 2 = 8\,\text{k}\Omega$ |
| 0–5 V | $50\,\text{k}\Omega$ | $R_2 = 50 - 2 = 48\,\text{k}\Omega$ |
| 0–50 V | $500\,\text{k}\Omega$ | $R_3 = 500 - 2 = 498\,\text{k}\Omega$ |
| 0–100 V | $1000\,\text{k}\Omega$ | $R_4 = 1000 - 2 = 998\,\text{k}\Omega$ |

En todos los rangos $(R_n + R_m)/V_{fs} = 1/I_{fs} = 10\,\text{k}\Omega/\text{V}$: la sensibilidad es del mecanismo, no del rango.

*Verificación.*
En cada rango, la tensión de plena escala sobre la resistencia total debe dar la corriente del mecanismo: $1/10\,\text{k}\Omega$, $5/50\,\text{k}\Omega$, $50/500\,\text{k}\Omega$ y $100/1000\,\text{k}\Omega$ valen $100\,\mu\text{A}$.
Con esa corriente el mecanismo tiene $100\,\mu\text{A} \cdot 2\,\text{k}\Omega = 0.2\,\text{V}$ en todos los rangos, y el multiplicador el resto: $0.8$, $4.8$, $49.8$ y $99.8\,\text{V}$, que son $100\,\mu\text{A}$ por $8$, $48$, $498$ y $998\,\text{k}\Omega$.
Este voltímetro, de $10\,\text{k}\Omega/\text{V}$, toma del circuito el doble de corriente que el de $20\,\text{k}\Omega/\text{V}$ construido con el mecanismo de $50\,\mu\text{A}$.

??? example "Código del ejemplo 2.17"

    === "Python"

        ```python title="ejemplo_2_17.py"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_2_17.m"
        --8<-- "src/course/apuntes/cap02/ejemplo_2_17.m"
        ```

### Amperímetro: resistor en derivación

![Amperímetro de una escala: la corriente I entra y se reparte entre el medidor Rm (corriente Im) y un resistor en derivación Rn (corriente In).](img/cap02/fig-2-61.png)

En paralelo con el mecanismo se agrega un resistor pequeño $R_n$ (en derivación, o *shunt*).
Cuando entra por las sondas la corriente de plena escala del rango, $I_{fs} = I_m + I_n$, el divisor de corriente (ecuación 2.43) debe dejar pasar por el mecanismo exactamente su $I_m$:

$$
I_m = \frac{R_n}{R_n + R_m}\,I_{fs}
\quad\Rightarrow\quad
R_n = \frac{I_m\,R_m}{I_{fs} - I_m}
\tag{2.61}
$$

El despeje tiene dos pasos: $I_m(R_n + R_m) = R_nI_{fs}$, y al reunir los términos con $R_n$, $I_mR_m = R_n(I_{fs} - I_m)$.
Esta última igualdad se lee directamente en el circuito: los dos resistores están en paralelo y tienen la misma tensión, $I_mR_m$ en el mecanismo y $I_nR_n$ en la derivación, con $I_n = I_{fs} - I_m$.

Para un rango de $0$ a $1\,\text{A}$: $R_n = (50\times10^{-6} \cdot 2000)/(1 - 50\times10^{-6}) = 0.1000\,\Omega$, y el amperímetro completo presenta $0.1\,\Omega$ al circuito.
Por la derivación circulan $0.99995\,\text{A}$ y por el mecanismo sus $50\,\mu\text{A}$; la caída de tensión a plena escala es la del mecanismo solo, $0.1\,\text{V}$.
En un amperímetro de varios rangos un interruptor elige la derivación, y cuanto mayor es el rango, menor es $R_n$: con el mismo mecanismo, $1.0005\,\Omega$ para $100\,\text{mA}$ y $10.05\,\Omega$ para $10\,\text{mA}$.

!!! warning "Errata del libro"
    P. 62, dice que el resistor en paralelo con el mecanismo tiene «resistencia $R_m$»; debe decir $R_n$, porque $R_m$ es la resistencia del mecanismo.

!!! warning "Errata del libro"
    P. 62, el divisor de corriente dice $I_m = \frac{R_n}{R_n - R_m}\,I_{fs}$; debe decir $I_m = \frac{R_n}{R_n + R_m}\,I_{fs}$, porque en un divisor de corriente el denominador es la suma de las dos resistencias.

!!! warning "Errata del libro"
    (2.61), p. 62, dice $R_m = \frac{I_m}{I_{fs} - I_m}\,I_m$; debe decir $R_n = \frac{I_m R_m}{I_{fs} - I_m}$, porque lo que se despeja es $R_n$, el resistor que se diseña, y $R_m$ es un dato del mecanismo.

#### Problema de práctica 2.17: un amperímetro de tres rangos

Con el arreglo de la figura 2.61 y un mecanismo de corriente de plena escala $I_m = 1\,\text{mA}$ y resistencia $R_m = 50\,\Omega$, se piden los resistores en derivación para los rangos a) $0$–$1\,\text{A}$, b) $0$–$100\,\text{mA}$ y c) $0$–$10\,\text{mA}$ (p. 64).
Respuesta del libro: $0.05\,\Omega$, $0.505\,\Omega$ y $5.556\,\Omega$.

![Figura 2.61 del libro: amperímetro de una escala; la corriente I entra y se reparte entre el medidor Rm (corriente Im) y un resistor en derivación Rn (corriente In).](img/cap02/fig-2-61.png)

*Planteo.*
En cada rango, a plena escala, entra por las sondas $I_{fs}$ y el mecanismo debe llevar exactamente $I_m$; el resto, $I_{fs} - I_m$, pasa por la derivación, que tiene la misma tensión que el mecanismo.

*Ecuaciones.*
La ecuación (2.61), en su forma corregida:

$$
R_n = \frac{I_m R_m}{I_{fs} - I_m},
\qquad
I_m R_m = 10^{-3} \cdot 50 = 0.05\,\text{V}
$$

*Solución.*

$$
R_{n,1\,\text{A}} = \frac{0.05}{0.999} = 0.05005\,\Omega,
\qquad
R_{n,100\,\text{mA}} = \frac{0.05}{0.099} = 0.50505\,\Omega,
\qquad
R_{n,10\,\text{mA}} = \frac{0.05}{0.009} = 5.5556\,\Omega
$$

El libro redondea el primer valor a $0.05\,\Omega$; con esa derivación el rango llega a $1.001\,\text{A}$, una diferencia de $0.1\,\%$.

*Verificación.*
En cada rango la derivación lleva $I_{fs} - I_m$ con la tensión del mecanismo: $0.999 \cdot 0.05005 = 0.05\,\text{V}$, $0.099 \cdot 0.50505 = 0.05\,\text{V}$ y $0.009 \cdot 5.5556 = 0.05\,\text{V}$.
La resistencia que el amperímetro presenta al circuito, $R_m \parallel R_n = 0.05\,\text{V}/I_{fs}$, es $0.05\,\Omega$, $0.5\,\Omega$ y $5\,\Omega$: cuanto mayor es el rango, menor es la resistencia.

??? example "Código del problema de práctica 2.17"

    === "Python"

        ```python title="problema_de_practica_2_17.py"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_17.py"
        ```

    === "Octave"

        ```matlab title="problema_de_practica_2_17.m"
        --8<-- "src/course/apuntes/cap02/problema_de_practica_2_17.m"
        ```

### Medición de resistencia: el óhmetro

La forma indirecta es medir $V$ con un voltímetro y $I$ con un amperímetro y calcular $R_x = V/I$ (ecuación 2.62).
La directa es el óhmetro: una batería $E$, el mecanismo y un resistor ajustable $R$, todos en serie con la resistencia incógnita $R_x$.

![a) Medición indirecta: un amperímetro en serie con Rx y un voltímetro en paralelo con Rx; b) óhmetro: batería E, medidor de resistencia Rm y resistor ajustable R en serie con la resistencia Rx que se mide.](img/cap02/fig-2-62.png)

El óhmetro es un circuito de un solo lazo, recorrido por la corriente $I_m$ del mecanismo, y la LTK da $E = (R + R_m + R_x)\,I_m$, es decir,

$$
R_x = \frac{E}{I_m} - (R + R_m)
\tag{2.63}
$$

Con las puntas en cortocircuito ($R_x = 0$) se ajusta $R$ hasta que la aguja marque la plena escala, $I_m = I_{fs}$, lo que fija

$$
E = (R + R_m)\,I_{fs}
\tag{2.64}
$$

Al reemplazar $E$ en la ecuación (2.63) y sacar $(R + R_m)$ como factor común se obtiene la resistencia en función de la lectura $I_m$:

$$
R_x = \left(\frac{I_{fs}}{I_m} - 1\right)(R + R_m)
\tag{2.65}
$$

Con $E = 1.5\,\text{V}$ y el mecanismo de $50\,\mu\text{A}$: $R + R_m = 1.5/(50\times10^{-6}) = 30\,\text{k}\Omega$ (es decir $R = 28\,\text{k}\Omega$).
La relación entre $R_x$ y la posición de la aguja no es proporcional:

| $R_x$ | 0 | $10\,\text{k}\Omega$ | $30\,\text{k}\Omega$ | $90\,\text{k}\Omega$ | $270\,\text{k}\Omega$ |
|:--|:--:|:--:|:--:|:--:|:--:|
| $I_m$ ($\mu\text{A}$) | 50 | 37.5 | 25 | 12.5 | 5 |
| Fracción de la escala | 1 | 0.75 | 0.5 | 0.25 | 0.1 |

La aguja queda a media escala cuando $R_x = R + R_m = 30\,\text{k}\Omega$ y a un cuarto cuando $R_x = 90\,\text{k}\Omega$: la escala del óhmetro está invertida (cero a la derecha) y es fuertemente no lineal.
Las resistencias mucho mayores que $R + R_m$ quedan apretadas cerca del extremo izquierdo, donde se leen con poca precisión.
El ajuste con las puntas en cortocircuito se repite antes de medir, porque compensa la disminución de $E$ a medida que la batería se descarga.

Los multímetros digitales actuales usan circuitos activos en lugar del mecanismo de d'Arsonval, pero las ideas de conexión (voltímetro en paralelo con resistencia alta, amperímetro en serie con resistencia baja) son las mismas.

*Libro: sección 2.8, ecuaciones (2.58)–(2.65), figuras 2.55–2.62, ejemplos 2.16–2.17, pp. 58–64.*

## Resumen

| Tema | Fórmula | Ecuación del libro |
|:--|:--|:--|
| Resistencia de un conductor | $R = \rho\,\ell/A$ | (2.1) |
| Ley de Ohm (convención pasiva) | $v = iR$, $\;i = Gv$, $\;G = 1/R$ | (2.3), (2.7), (2.9) |
| Potencia en un resistor | $p = i^2R = v^2/R = v^2G$ | (2.10), (2.11) |
| Topología | $b = l + n - 1$ | (2.12) |
| LCK | $\sum i_{\text{entran}} = \sum i_{\text{salen}}$ | (2.13) |
| LTK | $\sum v = 0$ en cada lazo | (2.19) |
| Serie | $R_{\text{eq}} = \sum R_n$ | (2.30) |
| Divisor de tensión | $v_n = \dfrac{R_n}{\sum R_k}\,v$ | (2.32) |
| Paralelo | $1/R_{\text{eq}} = \sum 1/R_n$; dos: $\dfrac{R_1R_2}{R_1+R_2}$ | (2.37), (2.38) |
| Divisor de corriente | $i_1 = \dfrac{R_2}{R_1+R_2}\,i$; $\;i_n = \dfrac{G_n}{\sum G_k}\,i$ | (2.43), (2.45) |
| Δ → Y | $R_1 = \dfrac{R_bR_c}{R_a+R_b+R_c}$ (producto de adyacentes / suma) | (2.49)–(2.51) |
| Y → Δ | $R_a = \dfrac{R_1R_2+R_2R_3+R_3R_1}{R_1}$ (suma de productos / opuesta) | (2.53)–(2.55) |
| Equilibrado | $R_\Delta = 3R_Y$ | (2.57) |
| Voltímetro | $R_n = V_{fs}/I_{fs} - R_m$ | (2.60) |
| Amperímetro | $R_n = I_m R_m/(I_{fs} - I_m)$ | (2.61), corregida |
| Óhmetro | $R_x = (I_{fs}/I_m - 1)(R + R_m)$ | (2.65) |

Ideas que conviene retener:

- La ley de Ohm describe elementos; las leyes de Kirchhoff, conexiones. Ninguna alcanza sola.
- Serie significa misma corriente; paralelo, misma tensión. Se decide por la topología, no por el dibujo.
- Un equivalente conserva lo que se ve desde los terminales; el interior se recupera volviendo con divisores o con tensiones de nodo.
- Todo resultado se comprueba con un balance de potencia.

## Para practicar

Problemas del libro (pp. 67–79), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 2.2 Ley de Ohm | [2.1](../respuestas/cap02-leyes-basicas.md#p2-1), [2.2](../respuestas/cap02-leyes-basicas.md#p2-2), [2.3](../respuestas/cap02-leyes-basicas.md#p2-3) | 2.1 a 2.4 |
| 2.3 Nodos, ramas y lazos | [2.5](../respuestas/cap02-leyes-basicas.md#p2-5), [2.7](../respuestas/cap02-leyes-basicas.md#p2-7) | 2.5 a 2.7 |
| 2.4 Leyes de Kirchhoff | [2.8](../respuestas/cap02-leyes-basicas.md#p2-8), [2.11](../respuestas/cap02-leyes-basicas.md#p2-11), [2.14](../respuestas/cap02-leyes-basicas.md#p2-14), [2.19](../respuestas/cap02-leyes-basicas.md#p2-19), [2.21](../respuestas/cap02-leyes-basicas.md#p2-21) | 2.8 a 2.25 |
| 2.5 y 2.6 Serie y paralelo | [2.30](../respuestas/cap02-leyes-basicas.md#p2-30), [2.34](../respuestas/cap02-leyes-basicas.md#p2-34), [2.40](../respuestas/cap02-leyes-basicas.md#p2-40), [2.44](../respuestas/cap02-leyes-basicas.md#p2-44) | 2.26 a 2.47 |
| 2.7 Estrella-delta | [2.48](../respuestas/cap02-leyes-basicas.md#p2-48), [2.49](../respuestas/cap02-leyes-basicas.md#p2-49), [2.51](../respuestas/cap02-leyes-basicas.md#p2-51), [2.55](../respuestas/cap02-leyes-basicas.md#p2-55) | 2.48 a 2.57 |
| 2.8 Aplicaciones | [2.59](../respuestas/cap02-leyes-basicas.md#p2-59), [2.63](../respuestas/cap02-leyes-basicas.md#p2-63), [2.65](../respuestas/cap02-leyes-basicas.md#p2-65), [2.69](../respuestas/cap02-leyes-basicas.md#p2-69) | 2.58 a 2.75 |
| Problemas de mayor extensión | [2.76](../respuestas/cap02-leyes-basicas.md#p2-76) | 2.76 a 2.83 |

Las preguntas de repaso de la p. 66 sirven como autoevaluación rápida.

Ejercicios resueltos del capítulo: [Sadiku, capítulo 2](../exercises/sadiku-cap02.md).
