# Capítulo 2: Leyes básicas

El capítulo 1 definió las magnitudes de un circuito: carga, corriente, tensión, potencia y energía.
Este capítulo da las reglas que permiten calcularlas en un circuito concreto.
Son tres: la ley de Ohm, que liga tensión y corriente dentro de un resistor, y las dos leyes de Kirchhoff, que imponen restricciones a cómo se reparten corrientes y tensiones según la forma en que los elementos están conectados.
Con ellas se justifican las herramientas de cálculo rápido que se usan todo el tiempo: resistores en serie y en paralelo, divisores de tensión y de corriente, y la transformación entre redes en estrella y en delta.
Todo se trabaja con circuitos resistivos alimentados por fuentes de valor constante o que varía en el tiempo, pero las leyes valen igual para capacitores, inductores y fasores, como se verá en los capítulos siguientes.

Para el análisis de redes de potencia este capítulo es la base de todo.
Una red eléctrica es un grafo: las barras (subestaciones) son los nodos, las líneas y transformadores son las ramas.
La ley de corrientes de Kirchhoff en cada barra es el balance que resuelve un flujo de carga, y la cuenta de nodos, ramas y lazos de la sección 2.3 dice cuántos caminos cerrados tiene la red y, por lo tanto, cuántos grados de libertad hay al reconfigurar su topología.

## Objetivos

Al terminar el capítulo se puede:

- calcular la resistencia de un conductor a partir de su material y su geometría, y aplicar la ley de Ohm con la convención pasiva de signos;
- calcular la potencia que disipa un resistor con la forma que mejor use los datos disponibles;
- contar ramas, nodos y lazos independientes de una red y decidir, para cada par de elementos, si forman una conexión serie, una paralelo o ninguna de las dos;
- escribir la LCK en un nodo o en una frontera cerrada y la LTK en un lazo, con signos coherentes;
- reducir una red de resistores a una resistencia equivalente y recorrer el camino inverso con divisores de tensión y de corriente;
- reemplazar una delta por una estrella (y al revés) cuando no hay resistores en serie ni en paralelo;
- comprobar cualquier resultado con un balance de potencia;
- dimensionar los resistores de un voltímetro, un amperímetro y un óhmetro analógicos.

## 2.1 Introducción

El capítulo se organiza en tres bloques.
Primero, las leyes (Ohm y Kirchhoff) y el vocabulario topológico que necesitan (nodo, rama, lazo).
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

La resistividad $\rho$ (en $\Omega\cdot\text{m}$) es propia del material.
La intuición es la de una cañería: un caño más largo opone más resistencia al paso del agua y uno más ancho, menos.
Los valores cubren más de veinte órdenes de magnitud:

| Material | $\rho$ ($\Omega\cdot\text{m}$) | Tipo |
|:--|--:|:--|
| Plata | $1.64\times10^{-8}$ | conductor |
| Cobre | $1.72\times10^{-8}$ | conductor |
| Aluminio | $2.8\times10^{-8}$ | conductor |
| Carbón | $4\times10^{-5}$ | semiconductor |
| Silicio | $6.4\times10^{2}$ | semiconductor |
| Papel | $10^{10}$ | aislante |
| Teflón | $3\times10^{12}$ | aislante |

El cobre y el aluminio son los metales de las líneas y los cables de potencia: el cobre conduce mejor, el aluminio pesa y cuesta menos, por eso domina en las líneas aéreas.

### La ley

En un resistor ideal la tensión entre sus terminales es proporcional a la corriente que lo atraviesa; la constante de proporcionalidad es la resistencia.

$$
v = iR
\tag{2.3}
$$

$$
R = \frac{v}{i}
\tag{2.4}
$$

Por lo tanto $1\,\Omega = 1\,\text{V/A}$.
La ecuación (2.3) supone la **convención pasiva**: la corriente entra por el terminal marcado $+$ de $v$.
Si la referencia de corriente se eligió entrando por el terminal $-$, la ley se escribe $v = -iR$.
No es que el resistor cambie: es que las flechas de referencia se dibujaron al revés.

!!! warning "Error típico"
    Escribir siempre $v = iR$ sin mirar el dibujo.
    Antes de usar la ley, verificar que la flecha de $i$ entra por el $+$ de $v$; si no, va el signo menos.

### Los dos extremos: cortocircuito y circuito abierto

Con $R = 0$ la ley da $v = 0$ para cualquier corriente: es un **cortocircuito**, el modelo de un cable ideal.
El libro lo resume así: «Un cortocircuito es un elemento de circuito con resistencia que se aproxima a cero» (p. 32).
Con $R \to \infty$ la corriente es nula para cualquier tensión: es un **circuito abierto**, el modelo de un interruptor abierto o de un cable cortado.

| | Cortocircuito | Circuito abierto |
|:--|:--|:--|
| Resistencia | $R = 0$ | $R \to \infty$ |
| Tensión | $v = 0$ | cualquiera |
| Corriente | cualquiera | $i = 0$ |

La corriente en un cortocircuito y la tensión en un circuito abierto no las fija el elemento: las fija el resto del circuito.

### Resistores reales

Hay resistores fijos y variables; el **potenciómetro** es un resistor variable con un tercer terminal, un cursor que se desliza sobre el material resistivo.
Un resistor es **lineal** si su $R$ no depende de la corriente: su característica $i$-$v$ es una recta por el origen.
Una lámpara incandescente o un diodo no lo son; en este curso, salvo que se diga otra cosa, todos los resistores son lineales.

![Dos gráficas de tensión v en función de la corriente i: a) una recta que pasa por el origen, de pendiente R; b) una curva que pasa por el origen y cuya pendiente cambia con la corriente.](img/cap02/fig-2-07.png)

### Conductancia

La inversa de la resistencia es la **conductancia**:

$$
G = \frac{1}{R} = \frac{i}{v}
\tag{2.7}
$$

Se mide en siemens, $1\,\text{S} = 1\,\text{A/V}$ (en textos antiguos, mho).
Con ella la ley de Ohm se lee al revés, corriente en función de tensión:

$$
i = Gv
\tag{2.9}
$$

Es la forma natural cuando muchos elementos comparten la misma tensión, como en el análisis nodal del capítulo 3 o en la matriz de admitancias de una red de potencia.

### Potencia en un resistor

Combinando $p = vi$ con la ley de Ohm aparecen las formas equivalentes:

$$
p = vi = i^2 R = \frac{v^2}{R}
\tag{2.10}
$$

$$
p = vi = v^2 G = \frac{i^2}{G}
\tag{2.11}
$$

Dos consecuencias.
La potencia es cuadrática: duplicar la corriente cuadruplica el calor, por eso las redes transmiten a alta tensión y baja corriente.
Y como $R > 0$, $p \ge 0$ siempre: un resistor nunca entrega energía al circuito, sólo la convierte en calor.

### Ejemplo: un calentador y su cable

Ejemplo original.
Un calentador de $1500\,\text{W}$ para $220\,\text{V}$ se conecta con un alargue de cobre de $25\,\text{m}$ de dos conductores de $1.5\,\text{mm}^2$ de sección.
Se pide la resistencia, la corriente y la conductancia del calentador, y la caída de tensión y la pérdida en el alargue.

*Planteo.*
El calentador se modela como un resistor.
Conocidas $p$ y $v$, conviene $p = v^2/R$.
El alargue tiene dos conductores, ida y vuelta, así que el largo recorrido por la corriente es $\ell = 50\,\text{m}$.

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
Con esa corriente el calentador recibe $216.2\,\text{V}$ y entrega $1448\,\text{W}$, un poco menos que su valor nominal.

*Libro: sección 2.2, ecuaciones (2.1)–(2.11), figuras 2.1–2.7, tabla 2.1, ejemplos 2.1–2.3, pp. 30–35.*

## 2.3 Nodos, ramas y lazos

### Definiciones

Para aplicar las leyes de Kirchhoff hace falta describir cómo están conectados los elementos, sin importar qué son.
Esa descripción es la **topología** de la red, y usa tres conceptos:

- **Rama**: un elemento de dos terminales (fuente, resistor).
- **Nodo**: un punto donde se unen dos o más ramas. Todos los puntos unidos por cables ideales forman un único nodo, aunque en el dibujo aparezcan como varios puntos.
- **Lazo**: un camino cerrado que sale de un nodo, recorre otros sin repetir ninguno y vuelve al de partida.

Un conjunto de lazos es **independiente** cuando cada uno agrega al menos una rama que los anteriores no usaban; cada lazo independiente aporta una ecuación de LTK nueva.

![Circuito con fuente de 10 V en serie con un resistor de 5 Ω entre los nodos a y b, y entre los nodos b y c un resistor de 2 Ω, uno de 3 Ω y una fuente de corriente de 2 A en paralelo; los óvalos marcan los nodos b y c.](img/cap02/fig-2-10.png)

En la figura 2.10 hay cinco ramas (dos fuentes y tres resistores) y sólo tres nodos: los óvalos muestran que los tres puntos de arriba a la derecha son el nodo $b$ y los cuatro puntos de abajo son el nodo $c$.
La figura 2.11 dibuja el mismo circuito con cada nodo reducido a un solo punto, lo que hace evidente la cuenta.

![El circuito de la figura 2.10 redibujado con sólo tres puntos de conexión: a, b y c; entre b y c quedan el resistor de 2 Ω, el de 3 Ω y la fuente de 2 A, y entre a y c la fuente de 10 V.](img/cap02/fig-2-11.png)

### El teorema de la topología de redes

Si una red conexa tiene $b$ ramas, $n$ nodos y $l$ lazos independientes,

$$
b = l + n - 1
\tag{2.12}
$$

La forma de recordarlo es pensar en un **árbol**: un conjunto de ramas que une los $n$ nodos sin formar ningún lazo necesita exactamente $n - 1$ ramas.
Cada rama que se agrega a ese árbol cierra un lazo nuevo, así que hay $b - (n - 1)$ lazos independientes.
En la figura 2.10: $l = 5 - 3 + 1 = 3$.

### Serie y paralelo

- Un grupo de elementos está **en serie** si forma una cadena en la que cada nodo intermedio no tiene ninguna otra conexión: por todos pasa la misma corriente.
- Un grupo de elementos está **en paralelo** si todos tienen sus dos extremos en el mismo par de nodos: por eso comparten la tensión.

En la figura 2.10, la fuente de 10 V y el resistor de 5 Ω están en serie; los resistores de 2 Ω y 3 Ω y la fuente de 2 A están en paralelo (todos van de $b$ a $c$).
El resistor de 5 Ω y el de 2 Ω no están ni en serie ni en paralelo: el nodo $b$ que comparten tiene otras ramas conectadas.

!!! warning "Error típico"
    Decidir «serie» o «paralelo» por la posición en el dibujo.
    La única prueba válida es topológica: en serie, el nodo compartido no tiene otras ramas; en paralelo, los dos extremos coinciden.

### Ejemplo: topología de una red de tres barras

Ejemplo original.
Una red de potencia muy simple tiene un nodo de referencia 0 (tierra) y tres barras, 1, 2 y 3.
Sus elementos son:

| Rama | Entre nodos | Representa |
|:--|:--|:--|
| Fuente de tensión $V_s$ | 1 y 0 | generador |
| $R_{12}$ | 1 y 2 | línea |
| $R_{23}$ | 2 y 3 | línea |
| $R_{13}$ | 1 y 3 | línea |
| $R_{2}$ | 2 y 0 | carga |
| $R_{3}$ | 3 y 0 | carga |

Se pide contar ramas, nodos y lazos independientes, e identificar elementos en serie o en paralelo.

*Solución.*
Hay $b = 6$ ramas y $n = 4$ nodos, así que $l = 6 - 4 + 1 = 3$.
Un conjunto independiente es: el lazo 0-1-2-0 (fuente, $R_{12}$, $R_2$), el triángulo de líneas 1-2-3-1 ($R_{12}$, $R_{23}$, $R_{13}$) y el lazo 0-2-3-0 ($R_2$, $R_{23}$, $R_3$); cada uno agrega una rama nueva ($V_s$, luego $R_{13}$, luego $R_3$).
Ningún par está en serie: cada barra tiene tres ramas conectadas.
Ningún par está en paralelo: no hay dos ramas entre los mismos dos nodos.
Esta red no se puede resolver con reducciones serie-paralelo; hace falta la transformación estrella-delta (sección 2.7) o los métodos sistemáticos del capítulo 3.

*Verificación.*
Si se abre la línea $R_{13}$ (por mantenimiento, por ejemplo), quedan $b = 5$ ramas y $l = 5 - 4 + 1 = 2$ lazos: desapareció el triángulo de líneas.
Abrir o cerrar líneas cambia $l$ sin cambiar $n$; es exactamente lo que hace la optimización de topología de una red.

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

La suma es algebraica: se elige un signo para las corrientes que entran (por ejemplo $+$) y el opuesto para las que salen, y se respeta en todo el nodo.
La forma equivalente, más cómoda para escribir sin errores, es:

$$
\sum i_{\text{entran}} = \sum i_{\text{salen}}
$$

![Nodo al que llegan cinco corrientes: i1, i3 e i4 apuntan hacia el nodo; i2 e i5 apuntan hacia afuera.](img/cap02/fig-2-16.png)

Para el nodo de la figura 2.16, con $i_1$, $i_3$, $i_4$ entrando e $i_2$, $i_5$ saliendo, queda $i_1 - i_2 + i_3 + i_4 - i_5 = 0$, es decir $i_1 + i_3 + i_4 = i_2 + i_5$.

!!! warning "Errata del libro"
    La ecuación (2.17) (p. 38) está impresa como $i_1 + i_3 + i_4 = i_2 + i_3$.
    Debe decir $i_1 + i_3 + i_4 = i_2 + i_5$: las corrientes que salen del nodo son $i_2$ e $i_5$, e $i_3$ ya figura en el lado de las que entran.

**Frontera cerrada.**
La LCK vale para cualquier superficie cerrada que corte al circuito, no sólo para un punto: la corriente neta que atraviesa la frontera es cero.
Es útil para obtener una corriente sin calcular lo que pasa adentro.

**Fuentes de corriente en paralelo.**
Se suman algebraicamente: la equivalente es la suma de las que empujan en un sentido menos las que empujan en el otro; por ejemplo, $I_T = I_1 - I_2 + I_3$ en la ecuación (2.18).
Por el mismo motivo, dos fuentes de corriente distintas no pueden estar en serie: violarían la LCK en el nodo que comparten.

### Ley de tensiones (LTK)

La LTK expresa la conservación de la energía: si una carga recorre un camino cerrado y vuelve al punto de partida, vuelve al mismo potencial.
Por lo tanto, si se suman con su signo las tensiones de todos los elementos de un lazo, el resultado es cero.

$$
\sum_{m=1}^{M} v_m = 0
\tag{2.19}
$$

![Lazo con cinco elementos: fuente v1, resistores con tensiones v2 y v3, fuente v4 y un elemento genérico con tensión v5; una flecha indica el recorrido en sentido horario.](img/cap02/fig-2-19.png)

**Regla de signos.**
Se elige un sentido de recorrido.
Cada tensión entra en la suma con el signo del primer terminal que se encuentra al llegar al elemento.
En la figura 2.19, recorriendo en sentido horario desde la fuente $v_1$:

$$
-v_1 + v_2 + v_3 - v_4 + v_5 = 0
\tag{2.20}
$$

Reordenando, las caídas (se entra por $+$) igualan a las subidas (se entra por $-$): $v_2 + v_3 + v_5 = v_1 + v_4$.
Recorrer el lazo al revés cambia todos los signos a la vez y da la misma ecuación.

**Fuentes de tensión en serie.**
Se suman algebraicamente, con el signo que corresponda a su polaridad; por ejemplo, $V_{ab} = V_1 + V_2 - V_3$ en la ecuación (2.23).
Dos fuentes de tensión distintas no pueden estar en paralelo: violarían la LTK en el lazo que forman.

!!! tip "Receta para plantear un circuito"
    1. Asignar una tensión y una corriente a cada elemento, respetando la convención pasiva en los resistores.
    2. Escribir la ley de Ohm en cada resistor.
    3. Escribir la LCK en $n - 1$ nodos (el restante da una ecuación repetida).
    4. Escribir la LTK en $l$ lazos independientes.
    5. Resolver y comprobar con un balance de potencia: la suma de las potencias absorbidas por todos los elementos debe ser cero.

El conteo cierra: con $b$ ramas hay $2b$ incógnitas ($v$ e $i$ de cada una), y la ley de Ohm (o la definición de cada fuente) da $b$ ecuaciones, la LCK $n - 1$ y la LTK $l = b - n + 1$; en total $2b$.

### Ejemplo: lazo con una fuente dependiente

Ejemplo original.
Un único lazo, recorrido en sentido horario, contiene en este orden:

| Elemento | Valor | Orientación respecto de $i$ |
|:--|:--|:--|
| Fuente independiente | $18\,\text{V}$ | $i$ sale por su terminal $+$ |
| Resistor $R_1$ | $2\,\Omega$ | convención pasiva |
| Fuente de tensión controlada por corriente | $4i$ (V) | $i$ entra por su terminal $+$ |
| Resistor $R_2$ | $3\,\Omega$ | convención pasiva |

Se pide $i$, la tensión de cada elemento y el balance de potencia.

*Planteo.*
Al recorrer el lazo en el sentido de $i$, en la fuente de 18 V se entra por el terminal $-$ y en los otros tres elementos por el $+$.
La tensión de la fuente dependiente se escribe directamente en función de la incógnita $i$.

*Solución.*

$$
-18 + 2i + 4i + 3i = 0
\quad\Rightarrow\quad
i = \frac{18}{9} = 2\,\text{A}
$$

Tensiones: $v_{R_1} = 4\,\text{V}$, $v_{\text{dep}} = 4 \cdot 2 = 8\,\text{V}$, $v_{R_2} = 6\,\text{V}$; suman $18\,\text{V}$, como exige la LTK.

*Verificación (balance de potencia).*
La fuente de 18 V entrega $18 \cdot 2 = 36\,\text{W}$.
Absorben: $R_1$, $2^2 \cdot 2 = 8\,\text{W}$; la fuente dependiente, $8 \cdot 2 = 16\,\text{W}$; $R_2$, $2^2 \cdot 3 = 12\,\text{W}$.
Total absorbido: $36\,\text{W}$.
Una fuente controlada por su propia corriente y orientada así se comporta como un resistor de $4\,\Omega$.

### Ejemplo 2.8 del libro: dos lazos con un nodo común

Una fuente de $30\,\text{V}$ alimenta, a través de un resistor de $8\,\Omega$, un nodo $a$ del que cuelgan hacia abajo un resistor de $3\,\Omega$ y otro de $6\,\Omega$; hay que hallar todas las corrientes y tensiones.

![Fuente de 30 V en serie con un resistor de 8 Ω hasta el nodo a; desde a bajan un resistor de 3 Ω y otro de 6 Ω; se marcan las corrientes i1, i2, i3, las tensiones v1, v2, v3 y los lazos 1 y 2.](img/cap02/fig-2-27.png)

*Planteo.*
El libro escribe tres ecuaciones con las corrientes como incógnitas.
Otra forma, más corta, es tomar como única incógnita la tensión $v_a$ del nodo $a$ respecto del nodo inferior.
Por la LTK en el lazo 2, $v_2 = v_3 = v_a$, y por la LTK en el lazo 1, $v_1 = 30 - v_a$.
Con la ley de Ohm cada corriente queda en función de $v_a$, y la LCK en $a$ cierra el sistema.

*Solución.*

$$
\frac{30 - v_a}{8} = \frac{v_a}{3} + \frac{v_a}{6}
\quad\Rightarrow\quad
30 - v_a = 4 v_a
\quad\Rightarrow\quad
v_a = 6\,\text{V}
$$

(se multiplicaron ambos lados por 8).
Entonces $i_1 = 24/8 = 3\,\text{A}$, $i_2 = 6/3 = 2\,\text{A}$, $i_3 = 6/6 = 1\,\text{A}$, $v_1 = 24\,\text{V}$ y $v_2 = v_3 = 6\,\text{V}$.

*Verificación.*
LCK en $a$: $3 = 2 + 1$.
La fuente entrega $30 \cdot 3 = 90\,\text{W}$ y los resistores absorben $72 + 12 + 6 = 90\,\text{W}$.
Esta idea, tomar tensiones de nodo como incógnitas, es el análisis nodal del capítulo 3.

!!! warning "Errata del libro"
    En el ejemplo 2.5 (p. 40), después de $-20 + 2i + 3i = 0$, el libro escribe $5i = 0$ y concluye $i = 4\,\text{A}$.
    Debe decir $5i = 20$: el término de la fuente pasa al otro lado con signo positivo, y sólo así resulta $i = 4\,\text{A}$.

!!! warning "Errata del libro"
    En el ejemplo 2.8 (p. 43) los resultados aparecen como $v_2 = 6\,\text{A}$ y $v_3 = 6\,\text{A}$.
    Deben ser $v_2 = 6\,\text{V}$ y $v_3 = 6\,\text{V}$: son tensiones, $3 \cdot 2$ y $6 \cdot 1$ en ohms por amperes.

*Libro: sección 2.4, ecuaciones (2.13)–(2.23), figuras 2.16–2.28, ejemplos 2.5–2.8, pp. 37–43.*

## 2.5 Resistores en serie y división de tensión

### Resistencia equivalente en serie

![Fuente v entre los terminales a y b alimentando dos resistores R1 y R2 en serie, con tensiones v1 y v2 y corriente i.](img/cap02/fig-2-29.png)

Por los dos resistores de la figura 2.29 circula la misma corriente $i$.
La LTK da $v = v_1 + v_2$ y la ley de Ohm, $v_1 = iR_1$ y $v_2 = iR_2$; así que $v = i(R_1 + R_2)$.
Desde los terminales $a$-$b$, el par se comporta como un único resistor:

$$
R_{\text{eq}} = R_1 + R_2
\tag{2.29}
$$

y en general, para $N$ resistores en serie,

$$
R_{\text{eq}} = R_1 + R_2 + \cdots + R_N = \sum_{n=1}^{N} R_n
\tag{2.30}
$$

«Equivalente» significa que la relación entre $v$ e $i$ en los terminales es la misma; lo que pasa dentro (cuánta tensión tiene cada resistor) se pierde al reemplazar y se recupera después.
La resistencia en serie siempre es mayor que la mayor de las resistencias sumadas.

### Divisor de tensión

Como $i = v/(R_1 + R_2)$, cada resistor recibe una parte de $v$ proporcional a su resistencia:

$$
v_1 = \frac{R_1}{R_1 + R_2}\,v,
\qquad
v_2 = \frac{R_2}{R_1 + R_2}\,v
\tag{2.31}
$$

$$
v_n = \frac{R_n}{R_1 + R_2 + \cdots + R_N}\,v
\tag{2.32}
$$

El resistor mayor se lleva la mayor tensión.
Por ejemplo, con $10\,\Omega$ y $30\,\Omega$ en serie sobre $20\,\text{V}$, el de $30\,\Omega$ recibe tres cuartos: $15\,\text{V}$.

!!! warning "Error típico"
    Usar el divisor de tensión cuando algo más está conectado al nodo intermedio.
    La fórmula sólo vale si por los resistores pasa la misma corriente; si al punto medio se le conecta una carga, primero hay que combinarla con el resistor correspondiente.

*Libro: sección 2.5, ecuaciones (2.24)–(2.32), figuras 2.29–2.30, pp. 43–44.*

## 2.6 Resistores en paralelo y división de corriente

### Resistencia equivalente en paralelo

![Fuente v conectada entre el nodo a y el nodo b, con dos resistores R1 y R2 en paralelo entre esos nodos y corrientes i1 e i2.](img/cap02/fig-2-31.png)

En la figura 2.31 los dos resistores comparten la tensión $v$.
La LCK en el nodo $a$ dice que $i = i_1 + i_2 = v/R_1 + v/R_2$.

!!! warning "Errata del libro"
    La ecuación (2.34) (p. 45) está impresa como $i_1 = i_1 + i_2$.
    Debe decir $i = i_1 + i_2$: es la LCK en el nodo $a$, donde entra la corriente total $i$ y salen $i_1$ e $i_2$.

Igualando con $i = v/R_{\text{eq}}$:

$$
\frac{1}{R_{\text{eq}}} = \frac{1}{R_1} + \frac{1}{R_2}
\tag{2.36}
$$

$$
R_{\text{eq}} = \frac{R_1 R_2}{R_1 + R_2}
\tag{2.37}
$$

La fórmula «producto sobre suma» vale **sólo para dos** resistores.
Para $N$ resistores se suman las inversas:

$$
\frac{1}{R_{\text{eq}}} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots + \frac{1}{R_N}
\tag{2.38}
$$

Si los $N$ son iguales a $R$, $R_{\text{eq}} = R/N$ (ecuación 2.39): cuatro resistores de $100\,\Omega$ en paralelo dan $25\,\Omega$.
La resistencia en paralelo siempre es menor que la menor de las resistencias combinadas: agregar un camino más nunca dificulta el paso de la corriente.
Se usa el símbolo $\parallel$ para la combinación en paralelo: $6\,\Omega \parallel 3\,\Omega = 2\,\Omega$.

### Con conductancias, al revés

Las conductancias en paralelo se suman, igual que las resistencias en serie:

$$
G_{\text{eq}} = G_1 + G_2 + \cdots + G_N
\tag{2.40}
$$

y las conductancias en serie se combinan con la regla de las inversas, igual que las resistencias en paralelo (ecuación 2.41).

| | Serie | Paralelo |
|:--|:--|:--|
| Comparten | la corriente | la tensión |
| Resistencias | se suman | se suman las inversas |
| Conductancias | se suman las inversas | se suman |
| Equivalente | mayor que la mayor | menor que la menor |
| Divisor | de tensión, proporcional a $R_n$ | de corriente, proporcional a $G_n$ |

### Divisor de corriente

Con la tensión común $v = i R_1 R_2/(R_1 + R_2)$ y la ley de Ohm en cada rama:

$$
i_1 = \frac{R_2}{R_1 + R_2}\,i,
\qquad
i_2 = \frac{R_1}{R_1 + R_2}\,i
\tag{2.43}
$$

Atención a los índices cruzados: la corriente de $R_1$ lleva $R_2$ en el numerador.
La rama de menor resistencia se lleva más corriente.
Escrito con conductancias desaparece el cruce y la fórmula se generaliza a $N$ ramas:

$$
i_n = \frac{G_n}{G_1 + G_2 + \cdots + G_N}\,i
\tag{2.45}
$$

**Casos extremos.**
Si $R_2 = 0$ (cortocircuito), toda la corriente va por $R_2$, $i_1 = 0$ y $R_{\text{eq}} = 0$: el cortocircuito «anula» lo que tiene en paralelo.
Si $R_2 \to \infty$ (circuito abierto), toda la corriente va por $R_1$ y $R_{\text{eq}} = R_1$.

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

Se busca la resistencia vista desde los dos terminales de la izquierda en una red de siete resistores.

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
Control de razonabilidad: el resultado debe superar los $12\,\Omega$ de los dos resistores que siempre están en el camino, y lo hace.

### Ejemplo: una red en escalera

Ejemplo original.
Una fuente de $30\,\text{V}$ está conectada entre el nodo 1 ($+$) y tierra.

| Resistor | Valor | Entre |
|:--|:--|:--|
| $R_1$ | $4\,\Omega$ | nodo 1 y nodo $a$ |
| $R_2$ | $12\,\Omega$ | nodo $a$ y tierra |
| $R_3$ | $2\,\Omega$ | nodo $a$ y nodo $b$ |
| $R_4$ | $4\,\Omega$ | nodo $b$ y tierra |

Se pide la corriente $i$ de la fuente, las tensiones $v_a$ y $v_b$ y las corrientes de $R_2$ y $R_3$.

*Planteo.*
Es una escalera: tramos en serie ($R_1$, $R_3$) y peldaños a tierra ($R_2$, $R_4$).
Se reduce desde el extremo lejano y se vuelve con divisores.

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

*Libro: sección 2.6, ecuaciones (2.33)–(2.45), figuras 2.31–2.45, ejemplos 2.9–2.13, pp. 45–52.*

## 2.7 Transformaciones estrella-delta

### Cuando no hay serie ni paralelo

![Red puente: fuente vs en serie con R1 alimenta un rombo formado por R2, R3, R5 y R6, con R4 cruzando entre los vértices laterales.](img/cap02/fig-2-46.png)

En el puente de la figura 2.46 ningún par de resistores del rombo está en serie ni en paralelo: cada vértice tiene tres ramas.
La red de tres barras de la sección 2.3 tiene el mismo problema.
La salida es reemplazar un grupo de tres resistores por otro grupo de tres que sea equivalente visto desde sus tres terminales, elegido de modo que después sí aparezcan combinaciones serie y paralelo.

Los dos grupos de tres terminales son:

- **Estrella (Y) o T**: tres resistores $R_1$, $R_2$, $R_3$ que salen de un nodo central $n$ hacia los terminales $a$, $b$, $c$.
- **Delta (Δ) o π**: tres resistores que forman un triángulo entre $a$, $b$, $c$; se nombra $R_a$ al lado **opuesto** al vértice $a$ (el que une $b$ con $c$), y lo mismo con $R_b$ y $R_c$.

![a) Estrella: R1, R2 y R3 unidos en un nodo central, hacia los terminales 1, 3 y la línea inferior que une 2 con 4; b) la misma red dibujada como T.](img/cap02/fig-2-47.png)

![a) Delta: Rc arriba entre los terminales 1 y 3, Rb y Ra bajando hacia la línea inferior que une 2 con 4; b) la misma red dibujada como π.](img/cap02/fig-2-48.png)

En las figuras 2.47 y 2.48 los terminales 2 y 4 están unidos por un cable, así que cada red tiene tres terminales efectivos.

![Delta con lados Ra (entre b y c), Rb (entre a y c) y Rc (entre a y b), superpuesta con una estrella de nodo central n y ramas R1 hacia a, R2 hacia b y R3 hacia c.](img/cap02/fig-2-49.png)

### De dónde salen las fórmulas

Para que las dos redes sean equivalentes, la resistencia vista entre cada par de terminales, con el tercero libre, debe ser la misma.
Entre $a$ y $b$, por ejemplo, la estrella ofrece $R_1 + R_2$ y la delta ofrece $R_c$ en paralelo con el camino $R_a + R_b$.
Igualando para los tres pares se obtienen tres ecuaciones; sumándolas y restándolas de a dos se despeja cada resistor.
No hace falta memorizar la deducción, pero conviene saber que se apoya sólo en esa condición.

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

### De estrella a delta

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

El numerador es el mismo en las tres; el denominador es la rama de la estrella **opuesta** al lado de la delta que se calcula.

### Caso equilibrado

Si los tres resistores de cada red son iguales, $R_Y = R_\Delta/3$, es decir $R_\Delta = 3R_Y$ (ecuación 2.57).
Que la estrella tenga resistores más chicos tiene sentido: entre dos terminales, la estrella pone dos resistores en serie, mientras que la delta ofrece dos caminos en paralelo.
Este caso es el habitual en sistemas trifásicos equilibrados, donde cargas y bobinados se conectan en estrella o en delta y se pasa de una forma a la otra con este factor 3.

!!! tip "Cómo elegir qué transformar"
    Se busca un triángulo (o una estrella) cuya transformación deje resistores en serie o en paralelo.
    La transformación conserva las tensiones de los tres terminales, pero no las corrientes internas: una vez reducido el circuito, las corrientes de los resistores originales se calculan volviendo al circuito original con las tensiones de nodo.

### Ejemplo: un puente con una delta

Ejemplo original.
Una fuente de $100\,\text{V}$ está entre los nodos $a$ ($+$) y $b$.
Del nodo $a$ salen dos resistores hacia los nodos $c$ y $d$; entre $c$ y $d$ hay un resistor que cruza, y desde $c$ y $d$ otros dos bajan a $b$ (la forma de la figura 2.46 sin $R_1$).
La notación de dos subíndices indica los nodos de cada resistor:

| Resistor | $R_{ac}$ | $R_{ad}$ | $R_{cd}$ | $R_{cb}$ | $R_{db}$ |
|:--|:--:|:--:|:--:|:--:|:--:|
| Valor ($\Omega$) | 20 | 50 | 30 | 14 | 5 |

Se pide $R_{ab}$, la corriente $i$ de la fuente y la corriente en $R_{cd}$.

*Planteo.*
Los resistores de 20, 50 y 30 Ω forman la delta $a$-$c$-$d$.
Se la reemplaza por una estrella con nodo central $n$; los resistores de 14 y 5 Ω quedan en serie con ramas de la estrella.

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

!!! warning "Error típico"
    Buscar la corriente de $R_{cd}$ en una rama de la estrella.
    La estrella es un reemplazo visto desde afuera; el resistor de 30 Ω ya no existe en el circuito transformado.

*Libro: sección 2.7, ecuaciones (2.46)–(2.57), figuras 2.46–2.54, ejemplos 2.14–2.15, pp. 52–58.*

## 2.8 Aplicaciones

### Sistemas de iluminación

Una lámpara se modela como un resistor.
Con $N$ lámparas iguales y una tensión de línea $V_o$ hay dos conexiones posibles (figura 2.55):

![a) N lámparas conectadas en paralelo a una toma de corriente de tensión Vo; b) N lámparas conectadas en serie, formando un anillo alimentado por la misma toma.](img/cap02/fig-2-55.png)


- **en paralelo**, cada lámpara recibe $V_o$ y funciona independientemente de las demás; así se cablea una vivienda;
- **en serie**, cada lámpara recibe $V_o/N$; el cableado es más simple, pero un solo filamento cortado abre todo el circuito, y para localizarlo hay que probar lámpara por lámpara.

En una instalación real además hay que contar la resistencia de los cables, que en los ejemplos anteriores se supuso nula.

### Ejemplo: caída de tensión en un alimentador

Ejemplo original.
Diez lámparas de $100\,\text{W}$ para $220\,\text{V}$ se conectan en paralelo al final de un alimentador cuya resistencia total (ida y vuelta) es $1\,\Omega$.
La fuente es de $220\,\text{V}$.
Se pide la tensión que reciben las lámparas, la potencia de cada una y la pérdida en el alimentador; y comparar con las mismas lámparas conectadas en serie.

*Planteo.*
Cada lámpara, tomada como resistor lineal con su valor nominal: $R_L = 220^2/100 = 484\,\Omega$.
Las diez en paralelo: $484/10 = 48.4\,\Omega$, en serie con el alimentador.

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

### Potenciómetro

El potenciómetro es un divisor de tensión ajustable.
Con el contacto deslizante $b$ entre los extremos $a$ y $c$ y la tensión de entrada aplicada entre $a$ y $c$:

$$
V_{\text{sal}} = V_{bc} = \frac{R_{bc}}{R_{ac}}\,V_{\text{ent}}
\tag{2.58}
$$

Es el clásico control de volumen.

### Medidores analógicos de corriente continua

El amperímetro, el voltímetro y el óhmetro analógicos se construyen alrededor del mismo mecanismo de d'Arsonval: una bobina que gira en el campo de un imán y desvía una aguja en proporción a su corriente.
El mecanismo se describe con dos números: la corriente que produce la desviación de plena escala, $I_m$, y su resistencia interna $R_m$.
El libro llama $I_{fs}$ a la corriente de plena escala del instrumento completo: en el voltímetro y en el óhmetro coincide con la del mecanismo, porque toda la corriente pasa por él; en el amperímetro es mayor, porque una parte se desvía por el resistor en derivación.
Para los números de esta sección se usa un mecanismo de $50\,\mu\text{A}$ y $2\,\text{k}\Omega$; por sí solo llega a plena escala con apenas $50\,\mu\text{A} \cdot 2\,\text{k}\Omega = 0.1\,\text{V}$.

El voltímetro se conecta **en paralelo** con el elemento cuya tensión mide y debe tener una resistencia muy grande, para no desviar corriente.
El amperímetro se intercala **en serie** con la rama cuya corriente mide y debe tener una resistencia muy chica, para no agregar caída de tensión.

**Voltímetro: resistor multiplicador.**

![Voltímetro de una escala: entre las sondas, un resistor multiplicador Rn en serie con el medidor de resistencia Rm, recorrido por la corriente Im.](img/cap02/fig-2-60.png)

En serie con el mecanismo se agrega $R_n$, elegido para que la tensión de plena escala del rango, $V_{fs}$, haga circular justo la corriente de plena escala:

$$
V_{fs} = I_{fs}\,(R_n + R_m)
\tag{2.59}
$$

$$
R_n = \frac{V_{fs}}{I_{fs}} - R_m
\tag{2.60}
$$

Para un rango de $0$ a $10\,\text{V}$: $R_n = 10/(50\times10^{-6}) - 2000 = 198\,\text{k}\Omega$.
El cociente $(R_n + R_m)/V_{fs} = 1/I_{fs}$ se llama **sensibilidad** y se expresa en $\Omega/\text{V}$; aquí vale $20\,\text{k}\Omega/\text{V}$.
Cuanto mayor es, menos corriente toma el voltímetro del circuito que mide.

**Amperímetro: resistor en derivación.**

![Amperímetro de una escala: la corriente I entra y se reparte entre el medidor Rm (corriente Im) y un resistor en derivación Rn (corriente In).](img/cap02/fig-2-61.png)

En paralelo con el mecanismo se agrega un resistor chico $R_n$ (en derivación, o *shunt*).
Cuando entra por las sondas la corriente de plena escala del rango, $I_{fs} = I_m + I_n$, el divisor de corriente debe dejar pasar por el mecanismo exactamente su $I_m$:

$$
I_m = \frac{R_n}{R_n + R_m}\,I_{fs}
\quad\Rightarrow\quad
R_n = \frac{I_m\,R_m}{I_{fs} - I_m}
\tag{2.61}
$$

Para un rango de $0$ a $1\,\text{A}$: $R_n = (50\times10^{-6} \cdot 2000)/(1 - 50\times10^{-6}) = 0.1000\,\Omega$, y el amperímetro completo presenta $0.1\,\Omega$ al circuito.

!!! warning "Errata del libro"
    En la p. 62 el divisor aparece como $I_m = \frac{R_n}{R_n - R_m}\,I_{fs}$ y la (2.61) como $R_m = \frac{I_m}{I_{fs} - I_m}\,I_m$.
    Deben decir $I_m = \frac{R_n}{R_n + R_m}\,I_{fs}$ y $R_n = \frac{I_m R_m}{I_{fs} - I_m}$: en un divisor de corriente el denominador es la suma de las dos resistencias, y lo que se despeja es $R_n$, el resistor que se diseña, porque $R_m$ es un dato del mecanismo.
    El mismo párrafo llama $R_m$ al resistor en derivación; es $R_n$.

**Medición de resistencia.**
La forma indirecta es medir $V$ con un voltímetro y $I$ con un amperímetro y calcular $R_x = V/I$ (ecuación 2.62).
La directa es el óhmetro: una batería $E$, el mecanismo y un resistor ajustable $R$, todos en serie con la resistencia incógnita $R_x$.

![a) Medición indirecta: un amperímetro en serie con Rx y un voltímetro en paralelo con Rx; b) óhmetro: batería E, medidor de resistencia Rm y resistor ajustable R en serie con la resistencia Rx que se mide.](img/cap02/fig-2-62.png)

Con las puntas en cortocircuito ($R_x = 0$) se ajusta $R$ hasta la plena escala, lo que fija $E = (R + R_m)\,I_{fs}$ (ecuación 2.64).
Con $R_x$ conectada, la LTK en el lazo da:

$$
R_x = \left(\frac{I_{fs}}{I_m} - 1\right)(R + R_m)
\tag{2.65}
$$

donde ahora $I_m$ es la lectura.
Con $E = 1.5\,\text{V}$ y el mecanismo de $50\,\mu\text{A}$: $R + R_m = 30\,\text{k}\Omega$ (o sea $R = 28\,\text{k}\Omega$).
La aguja queda a media escala cuando $R_x = 30\,\text{k}\Omega$ y a un cuarto cuando $R_x = 90\,\text{k}\Omega$: la escala del óhmetro está invertida (cero a la derecha) y es fuertemente no lineal.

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
- Un equivalente conserva lo que se ve desde los terminales; lo de adentro se recupera volviendo con divisores o con tensiones de nodo.
- Todo resultado se cierra con un balance de potencia.

## Para practicar

Problemas del libro (pp. 67–79), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 2.2 Ley de Ohm | 2.1, 2.2, 2.3 | 2.1 a 2.4 |
| 2.3 Nodos, ramas y lazos | 2.5, 2.7 | 2.5 a 2.7 |
| 2.4 Leyes de Kirchhoff | 2.8, 2.11, 2.14, 2.19, 2.21 | 2.8 a 2.25 |
| 2.5 y 2.6 Serie y paralelo | 2.30, 2.34, 2.40, 2.44 | 2.26 a 2.47 |
| 2.7 Estrella-delta | 2.48, 2.49, 2.51, 2.55 | 2.48 a 2.57 |
| 2.8 Aplicaciones | 2.59, 2.63, 2.65, 2.69 | 2.58 a 2.75 |
| Problemas de mayor extensión | 2.76 | 2.76 a 2.83 |

Las preguntas de repaso de la p. 66 sirven como autoevaluación rápida.

Ejercicios resueltos del capítulo: [Sadiku, capítulo 2](../exercises/sadiku-cap02.md).
