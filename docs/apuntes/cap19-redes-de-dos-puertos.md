# Capítulo 19: Redes de dos puertos

Hasta ahora cada circuito se resolvía por dentro: se conocían todos sus elementos y se calculaba cada tensión y cada corriente.
Este capítulo cambia el punto de vista.
Una red con dos pares de terminales, uno de entrada y otro de salida, se trata como una **caja negra**: lo único que importa son las relaciones entre las dos tensiones y las dos corrientes de sus terminales, y esas relaciones se resumen en una matriz de 2 × 2.
Según qué variables se elijan como independientes hay seis matrices posibles (parámetros $z$, $y$, $h$, $g$, de transmisión y de transmisión inversa), todas equivalentes cuando existen, y cada una conviene para un tipo de problema.
El capítulo muestra cómo calcularlas o medirlas, cómo pasar de una a otra, cómo combinarlas al unir varias redes (en serie, en paralelo, en cascada), cómo obtenerlas con PSpice, y dos aplicaciones: los amplificadores con transistores y la síntesis de filtros en escalera.

Para el curso de optimización de topología de redes, éste es el capítulo del libro que se usa de manera más directa.
Los **parámetros de transmisión** (o *ABCD*) son la forma estándar de describir una línea de transmisión, con su modelo π, y un transformador; una línea seguida de un transformador es un producto de matrices.
Los **parámetros de admitancia** se generalizan sin cambios a una red de $n$ puertos, y la matriz que resulta, con un puerto entre cada barra y tierra, es la matriz de admitancias de barra $\mathbf{Y}_{\text{bus}}$ del [capítulo 10](cap10-analisis-senoidal-en-estado-estable.md), el objeto central del flujo de potencia y de la optimización de topología.
Abrir o cerrar una línea le resta o le suma a $\mathbf{Y}_{\text{bus}}$ una matriz de rango uno, y eliminar las barras internas de una red es la **reducción de Kron**, que es una conversión parcial entre parámetros.
Los ejemplos originales usan la red de tres barras del [capítulo 10](cap10-analisis-senoidal-en-estado-estable.md) y el transformador de 132/13.2 kV del [capítulo 13](cap13-circuitos-magneticamente-acoplados.md), con los mismos datos supuestos.

!!! note "Convenciones de estos apuntes"
    Los parámetros de una red son cocientes de tensiones y corrientes, y no cambian si los fasores son de pico o eficaces.
    Los ejemplos con la red de tres barras usan los valores de pico del capítulo 10, para que se puedan comparar cifra por cifra; los de la línea y del transformador usan valores eficaces, como el capítulo 13, y la potencia trifásica $\mathbf{S} = 3\mathbf{V}\mathbf{I}^*$ con tensiones y corrientes de fase.
    Todos los modelos son monofásicos (por fase), con la red trifásica equilibrada.
    Como en el libro, $\mathbf{I}_1$ e $\mathbf{I}_2$ **entran** a la red por el borne $+$ de cada puerto; sólo los parámetros de transmisión usan $-\mathbf{I}_2$, la corriente que sale.

## Objetivos

Al terminar el capítulo se puede:

- definir una red de dos puertos y reconocer cuándo un par de terminales cumple la condición de puerto;
- calcular o medir los parámetros $z$, $y$, $h$, $g$, $T$ y $t$ de una red, abriendo o cortocircuitando el puerto que corresponde, y saber cuándo alguno de ellos no existe;
- reconocer una red recíproca en cualquiera de los seis conjuntos y reemplazarla por su equivalente T o π;
- pasar de un conjunto de parámetros a otro con la tabla 19.1, o invirtiendo y despejando, y comprobar la conversión de ida y vuelta;
- combinar redes en serie (se suman los $z$), en paralelo (se suman los $y$) y en cascada (se multiplican las matrices de transmisión en orden);
- medir los parámetros con PSpice o ngspice, con una fuente de 1 V o 1 A y el otro puerto abierto o en cortocircuito;
- calcular las ganancias y las impedancias de entrada y de salida de un amplificador con parámetros $h$, y sintetizar un filtro en escalera a partir de $y_{21}$ e $y_{22}$;
- en una red de potencia, escribir la matriz de transmisión de una línea con el modelo π nominal y de un transformador, encadenarlas, formar $\mathbf{Y}_{\text{bus}}$ como parámetros $y$ de una red de $n$ puertos, reducirla por Kron y actualizarla con un término de rango uno cuando se abre una línea.

## 19.1 Introducción

### Puertos

Un **puerto** es un par de terminales por el que la corriente entra a la red por un borne y sale, con el mismo valor, por el otro.
Un resistor, un capacitor o cualquier circuito visto desde dos de sus nodos es una red de **un puerto**, y su descripción completa es una sola impedancia.
Una red de **dos puertos** tiene dos pares de terminales con esa propiedad: el puerto 1, o de entrada, y el puerto 2, o de salida.
Las variables en sus terminales son cuatro, $\mathbf{V}_1$, $\mathbf{I}_1$, $\mathbf{V}_2$ e $\mathbf{I}_2$, pero sólo dos son independientes: si se fijan dos de ellas (con fuentes, o con lo que se conecte afuera), la red determina las otras dos.

Una red de dos puertos no necesita cuatro terminales distintos.
Un transistor, un amplificador operacional con su salida referida a tierra o una línea de transmisión monofásica equivalente tienen un borne común a los dos puertos, y la condición de puerto se cumple automáticamente, porque lo que entra por un borne y no sale por el otro del mismo puerto vuelve por el común.

El libro hace dos supuestos que valen para todo el capítulo: la red es **lineal**, y **no contiene fuentes independientes**; puede contener fuentes dependientes.
Con esos supuestos, las relaciones entre las cuatro variables son lineales y homogéneas, y se escriben con una matriz de 2 × 2.

![Figura 19.1: a) una red lineal de un puerto, con la tensión V entre sus dos terminales y la corriente I que entra por el de arriba y sale por el de abajo. b) Una red lineal de dos puertos, con V1 e I1 en el puerto de la izquierda y V2 e I2 en el de la derecha; las dos corrientes entran a la red por el borne superior de cada puerto.](img/cap19/fig-19-01.png)

### Seis formas de escribir las mismas relaciones

Con dos variables independientes elegidas entre cuatro, hay seis combinaciones posibles, y el libro les da nombre a todas:

| Parámetros | Variables que se despejan | En función de | Unidades | Sección |
|:--|:--|:--|:--|:--|
| Impedancia, $z$ | $\mathbf{V}_1$, $\mathbf{V}_2$ | $\mathbf{I}_1$, $\mathbf{I}_2$ | Ω | 19.2 |
| Admitancia, $y$ | $\mathbf{I}_1$, $\mathbf{I}_2$ | $\mathbf{V}_1$, $\mathbf{V}_2$ | S | 19.3 |
| Híbridos, $h$ | $\mathbf{V}_1$, $\mathbf{I}_2$ | $\mathbf{I}_1$, $\mathbf{V}_2$ | mixtas | 19.4 |
| Híbridos inversos, $g$ | $\mathbf{I}_1$, $\mathbf{V}_2$ | $\mathbf{V}_1$, $\mathbf{I}_2$ | mixtas | 19.4 |
| Transmisión, $T$ o *ABCD* | $\mathbf{V}_1$, $\mathbf{I}_1$ | $\mathbf{V}_2$, $-\mathbf{I}_2$ | mixtas | 19.5 |
| Transmisión inversa, $t$ | $\mathbf{V}_2$, $\mathbf{I}_2$ | $\mathbf{V}_1$, $-\mathbf{I}_1$ | mixtas | 19.5 |

Las seis describen la misma red; la elección depende de qué se conoce, de cómo se conecta la red con otras y de qué conjunto existe (algunas redes no tienen alguno de ellos).

### Para qué sirve la caja negra

Hay dos razones para describir una red sólo por sus terminales.
La primera es práctica: muchas redes se fabrican o se miden como bloques (un amplificador, un filtro, una línea, un transformador), y lo que el fabricante o el ensayo entregan son sus parámetros, no su circuito interno.
La segunda es de organización: una red grande se forma conectando bloques, y con los parámetros de cada bloque se obtiene la red completa sin volver a resolverla elemento por elemento.

En una red de potencia las dos razones aparecen juntas.
Una línea, un transformador o una subestación entera se representan por sus parámetros entre las barras a las que se conectan; el programa de flujo de potencia no usa sus circuitos internos.
La idea se extiende además a más de dos puertos: una red de $n$ barras, con un puerto entre cada barra y tierra, es una red de $n$ puertos, y su matriz de parámetros $y$ es $\mathbf{Y}_{\text{bus}}$.

*Libro: sección 19.1, figura 19.1, p. 850.*

## 19.2 Parámetros de impedancia

### Definición

Si las corrientes de los dos puertos se toman como independientes (la red se alimenta con dos fuentes de corriente, por ejemplo), las tensiones son combinaciones lineales de ellas:

$$
\mathbf{V}_1 = \mathbf{z}_{11}\mathbf{I}_1 + \mathbf{z}_{12}\mathbf{I}_2,
\qquad
\mathbf{V}_2 = \mathbf{z}_{21}\mathbf{I}_1 + \mathbf{z}_{22}\mathbf{I}_2
\tag{19.1}
$$

o, en forma matricial,

$$
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \end{bmatrix}
=
\begin{bmatrix} \mathbf{z}_{11} & \mathbf{z}_{12} \\ \mathbf{z}_{21} & \mathbf{z}_{22} \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
= [\mathbf{z}]
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
\tag{19.2}
$$

Los cuatro coeficientes se llaman **parámetros de impedancia**, o parámetros $z$, y se miden en ohms.

### Cómo se calculan o se miden

Cada parámetro se aísla anulando una de las dos corrientes, es decir, dejando un puerto **en circuito abierto**:

$$
\mathbf{z}_{11} = \left.\frac{\mathbf{V}_1}{\mathbf{I}_1}\right|_{\mathbf{I}_2 = 0},
\qquad
\mathbf{z}_{12} = \left.\frac{\mathbf{V}_1}{\mathbf{I}_2}\right|_{\mathbf{I}_1 = 0},
\qquad
\mathbf{z}_{21} = \left.\frac{\mathbf{V}_2}{\mathbf{I}_1}\right|_{\mathbf{I}_2 = 0},
\qquad
\mathbf{z}_{22} = \left.\frac{\mathbf{V}_2}{\mathbf{I}_2}\right|_{\mathbf{I}_1 = 0}
\tag{19.3}
$$

En la práctica se hacen dos experimentos.
Con el puerto 2 abierto se excita el puerto 1 (con una fuente de tensión o de corriente) y se miden $\mathbf{I}_1$, $\mathbf{V}_1$ y $\mathbf{V}_2$: se obtienen $\mathbf{z}_{11}$ y $\mathbf{z}_{21}$ (19.5).
Con el puerto 1 abierto se excita el puerto 2: se obtienen $\mathbf{z}_{12}$ y $\mathbf{z}_{22}$ (19.6).
Por eso también se llaman **parámetros de impedancia en circuito abierto**: $\mathbf{z}_{11}$ y $\mathbf{z}_{22}$ son las impedancias de entrada y de salida con el otro puerto abierto (impedancias en el punto de alimentación), y $\mathbf{z}_{12}$ y $\mathbf{z}_{21}$ son **impedancias de transferencia**: la tensión que aparece en un puerto por cada ampere que entra por el otro (19.4).

### Reciprocidad y simetría

Si la red está formada sólo por resistores, capacitores, inductores y bobinas acopladas, las dos impedancias de transferencia son iguales, $\mathbf{z}_{12} = \mathbf{z}_{21}$, y la red se llama **recíproca**.
El libro lo ilustra con un experimento (figura 19.4): una fuente ideal de tensión colocada en uno de los puertos y un amperímetro ideal en cortocircuito en el otro dan la misma lectura si se intercambian.
Las fuentes dependientes, en cambio, rompen en general la reciprocidad.

El experimento se escribe con (19.1).
Con la fuente $\mathbf{V}$ en el puerto 1 y el amperímetro en el puerto 2, que es un cortocircuito ($\mathbf{V}_2 = 0$), la segunda ecuación da $\mathbf{I}_1 = -(\mathbf{z}_{22}/\mathbf{z}_{21})\,\mathbf{I}_2$, y al reemplazarla en la primera,

$$
\mathbf{V} = \left(\mathbf{z}_{12} - \frac{\mathbf{z}_{11}\mathbf{z}_{22}}{\mathbf{z}_{21}}\right)\mathbf{I}_2
\quad\Longrightarrow\quad
\mathbf{I}_2 = -\frac{\mathbf{z}_{21}}{\Delta_z}\,\mathbf{V},
\qquad
\Delta_z = \mathbf{z}_{11}\mathbf{z}_{22} - \mathbf{z}_{12}\mathbf{z}_{21}
$$

Con la fuente en el puerto 2 y el amperímetro en el puerto 1, el mismo despeje con los subíndices intercambiados da $\mathbf{I}_1 = -(\mathbf{z}_{12}/\Delta_z)\,\mathbf{V}$.
Las dos lecturas coinciden para cualquier $\mathbf{V}$ sólo si $\mathbf{z}_{12} = \mathbf{z}_{21}$.
El signo menos indica que la corriente del amperímetro sale de la red por el borne superior, en contra de la referencia de $\mathbf{I}_2$.
La versión dual del experimento, con una fuente de corriente $\mathbf{I}$ en un puerto y un voltímetro ideal en el otro, se lee directamente en (19.1): el voltímetro marca $\mathbf{z}_{21}\mathbf{I}$ en un caso y $\mathbf{z}_{12}\mathbf{I}$ en el otro.

Si además $\mathbf{z}_{11} = \mathbf{z}_{22}$, la red es **simétrica**: sus puertos se pueden intercambiar sin que cambie su comportamiento en los terminales.
Una línea de transmisión con el modelo π nominal, que tiene la misma admitancia en sus dos extremos, es recíproca y simétrica; un transformador con su impedancia de dispersión referida a un solo lado es recíproco pero no simétrico.

Una red recíproca tiene tres parámetros independientes y se puede reemplazar por tres impedancias en T, que es la figura 19.5a): $\mathbf{z}_{11} - \mathbf{z}_{12}$ y $\mathbf{z}_{22} - \mathbf{z}_{12}$ en las ramas serie, y $\mathbf{z}_{12}$ en la rama común.
La comprobación es una LTK por lazo: por la rama común circula $\mathbf{I}_1 + \mathbf{I}_2$, de modo que

$$
\mathbf{V}_1 = (\mathbf{z}_{11} - \mathbf{z}_{12})\,\mathbf{I}_1 + \mathbf{z}_{12}(\mathbf{I}_1 + \mathbf{I}_2) = \mathbf{z}_{11}\mathbf{I}_1 + \mathbf{z}_{12}\mathbf{I}_2
$$

y lo mismo en el lazo del puerto 2, con $\mathbf{z}_{22} - \mathbf{z}_{12}$.
La T es un circuito equivalente, no necesariamente realizable: una rama puede resultar con parte real negativa aunque la red original sea pasiva.
Para una red no recíproca, la ecuación (19.1) leída lazo por lazo da el equivalente de la figura 19.5b), con una fuente de tensión controlada en cada lado.

![Figura 19.5: a) el equivalente en T de una red recíproca: dos impedancias en serie, z11 − z12 del lado del puerto 1 y z22 − z12 del lado del puerto 2, y una impedancia z12 desde el punto medio hasta la línea inferior común. b) El equivalente general: en el puerto 1, la impedancia z11 en serie con una fuente de tensión controlada z12 I2; en el puerto 2, la impedancia z22 en serie con una fuente controlada z21 I1. Las corrientes I1 e I2 entran por los bornes superiores.](img/cap19/fig-19-05.png)

### Cuándo no existen

Los parámetros $z$ no existen si las tensiones no se pueden escribir en función de las corrientes.
El libro da el caso del **transformador ideal** de relación $1:n$ (figura 19.6), cuyas ecuaciones son

$$
\mathbf{V}_1 = \frac{1}{n}\mathbf{V}_2,
\qquad
\mathbf{I}_1 = -n\mathbf{I}_2
\tag{19.7}
$$

Fijan un cociente de tensiones y uno de corrientes, pero ninguna relación entre una tensión y una corriente: con el secundario abierto, $\mathbf{I}_1 = 0$ para cualquier $\mathbf{V}_1$, así que $\mathbf{z}_{11}$ sería infinita.

El mismo problema tiene cualquier red sin un camino entre sus bornes de arriba y la línea común: una **impedancia serie sola**, como el modelo de línea corta o el de un transformador sin rama de magnetización.
Con el puerto 2 abierto no puede circular corriente por ella, así que $\mathbf{I}_1 = 0$ y $\mathbf{z}_{11}$ tampoco existe.
Esas redes tienen parámetros $y$ y, sobre todo, parámetros de transmisión; por eso éstos son los que se usan en los sistemas de potencia.

### Ejemplo 19.1 del libro: los parámetros $z$ de una T resistiva

Se piden los parámetros $z$ de la red T de la figura 19.7 (p. 853): 20 Ω y 30 Ω en la rama superior y 40 Ω en la rama común.

![Figura 19.7: red T entre dos puertos: un resistor de 20 Ω en la rama superior desde el puerto 1 y otro de 30 Ω hasta el puerto 2; desde la unión de los dos, un resistor de 40 Ω baja a la línea inferior común.](img/cap19/fig-19-07.png)

*Planteo.*
Se hacen los dos ensayos en circuito abierto de (19.3).
En el primero se excita el puerto 1 y se deja abierto el puerto 2; en el segundo, al revés.
Con un puerto abierto, por el resistor serie de ese lado no circula corriente y no hay caída en él: la tensión de ese puerto es la del resistor de 40 Ω.

*Ecuaciones.*
Con $\mathbf{I}_2 = 0$, la corriente $\mathbf{I}_1$ recorre los 20 Ω y los 40 Ω en serie, y el puerto 2 mide la tensión de los 40 Ω:

$$
\mathbf{V}_1 = (20 + 40)\,\mathbf{I}_1,
\qquad
\mathbf{V}_2 = 40\,\mathbf{I}_1
$$

Con $\mathbf{I}_1 = 0$, la corriente $\mathbf{I}_2$ recorre los 30 Ω y los 40 Ω:

$$
\mathbf{V}_2 = (30 + 40)\,\mathbf{I}_2,
\qquad
\mathbf{V}_1 = 40\,\mathbf{I}_2
$$

*Solución.*
Los cuatro cocientes son

$$
[\mathbf{z}] =
\begin{bmatrix} 60 & 40 \\ 40 & 70 \end{bmatrix}\Omega
$$

$\mathbf{z}_{12} = \mathbf{z}_{21}$, como corresponde a una red de resistores, y $\mathbf{z}_{11} \ne \mathbf{z}_{22}$: la red es recíproca pero no simétrica.
El mismo resultado se obtiene leyendo la figura 19.5a) en sentido inverso: la rama común es $\mathbf{z}_{12} = 40\,\Omega$, y las ramas serie, $\mathbf{z}_{11} - \mathbf{z}_{12} = 20\,\Omega$ y $\mathbf{z}_{22} - \mathbf{z}_{12} = 30\,\Omega$.

*Verificación.*
Se invierte la matriz y se compara con un ensayo en cortocircuito hecho sobre el circuito.
Con $\Delta_z = 60 \cdot 70 - 40^2 = 2600\,\Omega^2$, (19.36) da $\mathbf{y}_{11} = 70/2600 = 26.92$ mS e $\mathbf{y}_{21} = -40/2600 = -15.38$ mS.
En el circuito, con el puerto 2 en cortocircuito, el puerto 1 ve $20 + 40 \parallel 30 = 20 + 17.143 = 37.143\,\Omega$, cuya inversa es 26.92 mS; el divisor de corriente envía por los 30 Ω la fracción $40/70$ de $\mathbf{I}_1$, que sale por el cortocircuito: $\mathbf{y}_{21} = -26.92 \cdot 40/70 = -15.38$ mS.

??? example "Código del ejemplo 19.1"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_1.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_1.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_1.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_1.m"
        ```

El problema de práctica 19.1 aplica el mismo procedimiento: la T con 8 Ω en serie del lado 1 y 6 Ω en la rama común da $\mathbf{z}_{11} = 14\,\Omega$ y los otros tres iguales a 6 Ω.

### Ejemplo 19.2 del libro: una red no recíproca entre una fuente y una carga

Se piden $\mathbf{I}_1$ e $\mathbf{I}_2$ en la figura 19.10 (p. 854): una red con $\mathbf{z}_{11} = 40\,\Omega$, $\mathbf{z}_{12} = j20\,\Omega$, $\mathbf{z}_{21} = j30\,\Omega$ y $\mathbf{z}_{22} = 50\,\Omega$, con una fuente de $100\angle 0^\circ$ V en el puerto 1 y un resistor de 10 Ω en el puerto 2.

![Figura 19.10: una red de dos puertos dibujada como una caja con z11 = 40 Ω, z12 = j20 Ω, z21 = j30 Ω y z22 = 50 Ω. En el puerto 1, una fuente de 100∠0° V con el + arriba, la tensión V1 y la corriente I1 que entra a la caja por el borne de arriba; en el puerto 2, un resistor de 10 Ω, la tensión V2 con el + arriba y la corriente I2 que entra a la caja por el borne de arriba.](img/cap19/fig-19-10.png)

*Planteo.*
Como $\mathbf{z}_{12} \ne \mathbf{z}_{21}$, la red no es recíproca y no tiene equivalente T; se usan directamente las dos ecuaciones (19.1).
Las cuatro variables de los puertos son incógnitas, y la red aporta dos ecuaciones; las otras dos las aporta lo que está conectado afuera.
En el puerto 1, la fuente fija $\mathbf{V}_1 = 100$ V.
En el puerto 2, $\mathbf{I}_2$ entra a la red por el borne superior, es decir, sube por el resistor de 10 Ω, en contra de la polaridad de $\mathbf{V}_2$: la ley de Ohm lleva un signo menos, $\mathbf{V}_2 = -10\,\mathbf{I}_2$.

*Ecuaciones.*
Con esas dos condiciones, (19.1) queda

$$
100 = 40\,\mathbf{I}_1 + j20\,\mathbf{I}_2,
\qquad
-10\,\mathbf{I}_2 = j30\,\mathbf{I}_1 + 50\,\mathbf{I}_2
$$

*Solución.*
La segunda ecuación relaciona las dos corrientes, $j30\,\mathbf{I}_1 = -60\,\mathbf{I}_2$, es decir, $\mathbf{I}_1 = j2\,\mathbf{I}_2$.
Al reemplazarla en la primera,

$$
100 = j80\,\mathbf{I}_2 + j20\,\mathbf{I}_2 = j100\,\mathbf{I}_2
\quad\Longrightarrow\quad
\mathbf{I}_2 = -j = 1\angle{-90^\circ}\,\text{A},
\qquad
\mathbf{I}_1 = j2(-j) = 2\angle 0^\circ\,\text{A}
$$

*Verificación.*
La tensión de la carga es $\mathbf{V}_2 = -10\,\mathbf{I}_2 = j10$ V, y la segunda ecuación de la red da el mismo valor: $j30 \cdot 2 + 50(-j) = j60 - j50 = j10$ V.
Otra comprobación usa la impedancia de entrada de una red $z$ cargada con $\mathbf{Z}_L$, que se obtiene eliminando $\mathbf{I}_2$ entre las dos ecuaciones:

$$
\mathbf{Z}_{\text{ent}} = \mathbf{z}_{11} - \frac{\mathbf{z}_{12}\mathbf{z}_{21}}{\mathbf{z}_{22} + \mathbf{Z}_L} = 40 - \frac{(j20)(j30)}{50 + 10} = 40 + 10 = 50\,\Omega
$$

y entonces $\mathbf{I}_1 = 100/50 = 2$ A.
La carga disipa $10\,|\mathbf{I}_2|^2 = 10$ W de los $100 \cdot 2 = 200$ W que entran por el puerto 1 (con los fasores tomados como valores eficaces): los 190 W restantes los absorbe la red.

??? example "Código del ejemplo 19.2"

    === "Python"

        ```python title="ejemplo_19_2.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_2.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_2.m"
        ```

En el problema de práctica 19.2, la fuente de $2\angle 30^\circ$ V tiene 2 Ω en serie y el puerto 2 está en cortocircuito; con $\mathbf{V}_2 = 0$ la segunda ecuación da $\mathbf{I}_2 = j0.5\,\mathbf{I}_1$, y la primera, $\mathbf{I}_1 = 200\angle 30^\circ$ mA e $\mathbf{I}_2 = 100\angle 120^\circ$ mA.

*Libro: sección 19.2, ecuaciones (19.1)–(19.7), figuras 19.2–19.11, ejemplos 19.1 y 19.2, pp. 850–854.*

## 19.3 Parámetros de admitancia

### Definición

Si las independientes son las tensiones de los puertos (la red se alimenta con dos fuentes de tensión), las corrientes son

$$
\mathbf{I}_1 = \mathbf{y}_{11}\mathbf{V}_1 + \mathbf{y}_{12}\mathbf{V}_2,
\qquad
\mathbf{I}_2 = \mathbf{y}_{21}\mathbf{V}_1 + \mathbf{y}_{22}\mathbf{V}_2
\tag{19.8}
$$

$$
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\begin{bmatrix} \mathbf{y}_{11} & \mathbf{y}_{12} \\ \mathbf{y}_{21} & \mathbf{y}_{22} \end{bmatrix}
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \end{bmatrix}
= [\mathbf{y}]
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{V}_2 \end{bmatrix}
\tag{19.9}
$$

y los coeficientes son los **parámetros de admitancia**, o parámetros $y$, en siemens.
Para aislarlos se anula una tensión, es decir, se pone un puerto **en cortocircuito**:

$$
\mathbf{y}_{11} = \left.\frac{\mathbf{I}_1}{\mathbf{V}_1}\right|_{\mathbf{V}_2 = 0},
\qquad
\mathbf{y}_{12} = \left.\frac{\mathbf{I}_1}{\mathbf{V}_2}\right|_{\mathbf{V}_1 = 0},
\qquad
\mathbf{y}_{21} = \left.\frac{\mathbf{I}_2}{\mathbf{V}_1}\right|_{\mathbf{V}_2 = 0},
\qquad
\mathbf{y}_{22} = \left.\frac{\mathbf{I}_2}{\mathbf{V}_2}\right|_{\mathbf{V}_1 = 0}
\tag{19.10}
$$

Por eso se llaman **parámetros de admitancia en cortocircuito**: $\mathbf{y}_{11}$ e $\mathbf{y}_{22}$ son las admitancias de entrada y de salida con el otro puerto en corto, y $\mathbf{y}_{12}$ e $\mathbf{y}_{21}$, las admitancias de transferencia (19.11).
A los parámetros $z$ y $y$ juntos el libro los llama **parámetros de inmitancia**.

Un detalle de signos que conviene tener presente: $\mathbf{y}_{21}$ es la corriente que **entra** por el puerto 2 en cortocircuito; en una red pasiva la corriente que llega por la red sale por el corto, así que $\mathbf{y}_{21}$ suele tener parte real negativa.
En una línea entre dos barras, $\mathbf{y}_{12} = -\mathbf{y}_{\text{serie}}$: es el signo menos de los elementos fuera de la diagonal de $\mathbf{Y}_{\text{bus}}$.

### El equivalente π

Una red recíproca ($\mathbf{y}_{12} = \mathbf{y}_{21}$) se reemplaza por tres admitancias en π (figura 19.13a): $-\mathbf{y}_{12}$ entre los dos bornes de arriba, $\mathbf{y}_{11} + \mathbf{y}_{12}$ del puerto 1 a la línea común, y $\mathbf{y}_{22} + \mathbf{y}_{12}$ del puerto 2 a la línea común.
La comprobación es una LCK en el borne superior del puerto 1, donde $\mathbf{I}_1$ se reparte entre la rama a la línea común y la rama serie:

$$
\mathbf{I}_1 = (\mathbf{y}_{11} + \mathbf{y}_{12})\,\mathbf{V}_1 + (-\mathbf{y}_{12})(\mathbf{V}_1 - \mathbf{V}_2) = \mathbf{y}_{11}\mathbf{V}_1 + \mathbf{y}_{12}\mathbf{V}_2
$$

y lo mismo en el puerto 2.
Es el dual del equivalente T: allí cada lazo reproduce una ecuación de (19.1), y aquí cada nodo reproduce una de (19.8).
Es exactamente la forma del modelo π de una línea de transmisión, y la regla de formación de $\mathbf{Y}_{\text{bus}}$ por inspección leída en sentido inverso: la admitancia serie entre dos barras es menos el elemento fuera de la diagonal, y el resto de la diagonal es la admitancia a tierra.
Si la red no es recíproca, (19.8) se dibuja como en la figura 19.13b), con una fuente de corriente controlada en cada puerto.

![Figura 19.13: a) el equivalente π de una red recíproca: una admitancia −y12 en la rama superior entre los dos puertos, una admitancia y11 + y12 del puerto 1 a la línea inferior y otra y22 + y12 del puerto 2 a la línea inferior. b) El equivalente general: en el puerto 1, la admitancia y11 en paralelo con una fuente de corriente controlada y12 V2; en el puerto 2, la admitancia y22 en paralelo con una fuente controlada y21 V1.](img/cap19/fig-19-13.png)

### Ejemplo 19.3 del libro: los parámetros $y$ de una red π

Se piden los parámetros $y$ de la red π de la figura 19.14 (p. 856): 4 Ω del puerto 1 a la línea común, 2 Ω entre los bornes superiores y 8 Ω del puerto 2 a la línea común.

![Figura 19.14: red π entre dos puertos: un resistor de 4 Ω del borne superior del puerto 1 a la línea inferior, un resistor de 2 Ω en la rama superior entre los dos puertos y un resistor de 8 Ω del borne superior del puerto 2 a la línea inferior.](img/cap19/fig-19-14.png)

*Planteo.*
Se hacen los dos ensayos en cortocircuito de (19.10).
Con el puerto 2 en cortocircuito, el resistor de 8 Ω queda con sus dos extremos unidos y no conduce; el de 2 Ω queda en paralelo con el de 4 Ω.
Con el puerto 1 en cortocircuito, el que no conduce es el de 4 Ω, y el de 2 Ω queda en paralelo con el de 8 Ω.

*Ecuaciones.*
Con $\mathbf{V}_2 = 0$ y una fuente $\mathbf{I}_1$ en el puerto 1,

$$
\mathbf{V}_1 = (4 \parallel 2)\,\mathbf{I}_1 = \tfrac{4}{3}\,\mathbf{I}_1,
\qquad
-\mathbf{I}_2 = \frac{4}{4 + 2}\,\mathbf{I}_1 = \tfrac{2}{3}\,\mathbf{I}_1
$$

La segunda es el divisor de corriente: la parte de $\mathbf{I}_1$ que toma el resistor de 2 Ω llega al cortocircuito y sale de la red, de modo que es $-\mathbf{I}_2$.
Con $\mathbf{V}_1 = 0$ y una fuente $\mathbf{I}_2$ en el puerto 2,

$$
\mathbf{V}_2 = (8 \parallel 2)\,\mathbf{I}_2 = \tfrac{8}{5}\,\mathbf{I}_2,
\qquad
-\mathbf{I}_1 = \frac{8}{8 + 2}\,\mathbf{I}_2 = \tfrac{4}{5}\,\mathbf{I}_2
$$

*Solución.*
Los cocientes de (19.10) son

$$
\mathbf{y}_{11} = \frac{1}{4/3} = 0.75\,\text{S},
\quad
\mathbf{y}_{21} = \frac{-2/3}{4/3} = -0.5\,\text{S},
\quad
\mathbf{y}_{22} = \frac{1}{8/5} = 0.625\,\text{S},
\quad
\mathbf{y}_{12} = \frac{-4/5}{8/5} = -0.5\,\text{S}
$$

El mismo resultado se lee en la figura 19.13a) sin hacer ensayos: la rama serie es $-\mathbf{y}_{12} = 1/2$ S, y las ramas a la línea común, $\mathbf{y}_{11} + \mathbf{y}_{12} = 1/4$ S e $\mathbf{y}_{22} + \mathbf{y}_{12} = 1/8$ S.
Es la regla de inspección de $\mathbf{Y}_{\text{bus}}$ con dos barras: en la diagonal, la suma de las conductancias conectadas a cada barra ($1/4 + 1/2$ y $1/8 + 1/2$); fuera de ella, menos la conductancia que las une.

*Verificación.*
Se invierte la matriz y se compara con ensayos en circuito abierto hechos sobre el circuito.
Con $\Delta_y = 0.75 \cdot 0.625 - 0.5^2 = 0.21875\,\text{S}^2$, la inversa da $\mathbf{z}_{11} = 0.625/0.21875 = 2.857\,\Omega$, $\mathbf{z}_{22} = 0.75/0.21875 = 3.429\,\Omega$ y $\mathbf{z}_{12} = \mathbf{z}_{21} = 0.5/0.21875 = 2.286\,\Omega$.
En el circuito, con el puerto 2 abierto, el puerto 1 ve $4 \parallel (2 + 8) = 40/14 = 2.857\,\Omega$, y el divisor de tensión deja en el puerto 2 la fracción $8/10$ de $\mathbf{V}_1$: $\mathbf{z}_{21} = 0.8 \cdot 2.857 = 2.286\,\Omega$.
Con el puerto 1 abierto, el puerto 2 ve $8 \parallel (2 + 4) = 48/14 = 3.429\,\Omega$.

??? example "Código del ejemplo 19.3"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_3.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_3.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_3.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_3.m"
        ```

En el problema de práctica 19.3 conviene el camino inverso: la T de 2 Ω y 6 Ω en serie y 4 Ω común tiene $[\mathbf{z}] = [6,\ 4;\ 4,\ 10]\,\Omega$, y su inversa da $\mathbf{y}_{11} = 0.2273$ S, $\mathbf{y}_{12} = \mathbf{y}_{21} = -0.0909$ S e $\mathbf{y}_{22} = 0.1364$ S.

### Ejemplo 19.4 del libro: una red con una fuente dependiente

Se buscan los parámetros $y$ que describen la figura 19.17 (p. 857): desde el puerto 1, un resistor de 8 Ω llega a un nodo interno $o$, que tiene 2 Ω a tierra y 4 Ω hasta el puerto 2; en paralelo con el de 4 Ω, una fuente de corriente controlada lleva $2\mathbf{I}_1$ del nodo $o$ al puerto 2.

![Figura 19.17: a la izquierda el puerto 1, con la corriente i que entra; un resistor de 8 Ω hasta un nodo, de donde baja un resistor de 2 Ω a la línea inferior; del nodo sale un resistor de 4 Ω hasta el puerto 2, y en paralelo con él, por arriba, una fuente de corriente controlada 2i con la flecha hacia el puerto 2.](img/cap19/fig-19-17.png)

*Planteo.*
El libro hace los dos experimentos de cortocircuito por separado.
Otra manera, más corta, es dejar las dos tensiones de puerto como datos y escribir una sola ecuación nodal para la incógnita interna $\mathbf{V}_o$; los cuatro parámetros se obtienen a la vez.

*Ecuaciones.*
La corriente del puerto 1 es la del resistor de 8 Ω, $\mathbf{I}_1 = (\mathbf{V}_1 - \mathbf{V}_o)/8$.
La LCK en el nodo $o$, con la fuente controlada saliendo de él, es

$$
\frac{\mathbf{V}_o - \mathbf{V}_1}{8} + \frac{\mathbf{V}_o}{2} + \frac{\mathbf{V}_o - \mathbf{V}_2}{4} + 2\,\frac{\mathbf{V}_1 - \mathbf{V}_o}{8} = 0
\quad\Longrightarrow\quad
\mathbf{V}_o = \frac{2\mathbf{V}_2 - \mathbf{V}_1}{5}
$$

El despeje se sigue multiplicando por 8: $(\mathbf{V}_o - \mathbf{V}_1) + 4\mathbf{V}_o + 2(\mathbf{V}_o - \mathbf{V}_2) + 2(\mathbf{V}_1 - \mathbf{V}_o) = 0$, es decir, $5\mathbf{V}_o + \mathbf{V}_1 - 2\mathbf{V}_2 = 0$.
El primer término y el último contienen la misma corriente $\mathbf{I}_1$: entra al nodo por el resistor de 8 Ω, y la fuente controlada saca del nodo el doble de ese valor.

*Solución.*
Con ese valor,

$$
\mathbf{I}_1 = \frac{\mathbf{V}_1 - \mathbf{V}_o}{8} = 0.15\,\mathbf{V}_1 - 0.05\,\mathbf{V}_2
$$

En el puerto 2 entran $\mathbf{I}_2$, la corriente del resistor de 4 Ω y la de la fuente, y la suma es nula:

$$
\mathbf{I}_2 = \frac{\mathbf{V}_2 - \mathbf{V}_o}{4} - 2\mathbf{I}_1 = \frac{\mathbf{V}_1 + 3\mathbf{V}_2}{20} - (0.3\,\mathbf{V}_1 - 0.1\,\mathbf{V}_2) = -0.25\,\mathbf{V}_1 + 0.25\,\mathbf{V}_2
$$

$$
[\mathbf{y}] =
\begin{bmatrix} 0.15 & -0.05 \\ -0.25 & 0.25 \end{bmatrix}\text{S}
$$

*Verificación.*
Coincide con el libro, que llega a los mismos cuatro valores con los dos ensayos de la figura 19.18.
Los pasos intermedios del libro se reproducen con la expresión de $\mathbf{V}_o$: con $\mathbf{V}_2 = 0$ resulta $\mathbf{V}_1 = -5\mathbf{V}_o$, $\mathbf{I}_1 = -0.75\,\mathbf{V}_o$ e $\mathbf{I}_2 = 1.25\,\mathbf{V}_o$; con $\mathbf{V}_1 = 0$, $\mathbf{V}_2 = 2.5\,\mathbf{V}_o$, $\mathbf{I}_1 = -\mathbf{V}_o/8$ e $\mathbf{I}_2 = 0.625\,\mathbf{V}_o$.
Con 1 V en un puerto y 0 V en el otro, el nodo interno queda a $-0.2$ V en el primer ensayo y a $0.4$ V en el segundo.
En ngspice, con un análisis `.op`, la fuente controlada como `F` (que mide $\mathbf{I}_1$ con una fuente de 0 V en serie con el resistor de 8 Ω) y dos fuentes de tensión en los puertos, una de 1 V y la otra de 0 V, las corrientes medidas son $0.15$ y $-0.25$ A con $\mathbf{V}_1 = 1$ V, y $-0.05$ y $0.25$ A con $\mathbf{V}_2 = 1$ V.

*Interpretación.*
$\mathbf{y}_{12} \ne \mathbf{y}_{21}$: la fuente controlada rompe la reciprocidad.
Sin embargo, la red tiene parámetros $z$, porque $\Delta_y = 0.15 \cdot 0.25 - 0.05 \cdot 0.25 = 0.025\,\text{S}^2$ no es nulo, y vale $[\mathbf{z}] = [\mathbf{y}]^{-1} = [10,\ 2;\ 10,\ 6]\,\Omega$; también allí $\mathbf{z}_{12} \ne \mathbf{z}_{21}$.
La falta de reciprocidad no depende del conjunto elegido.
Lo mismo muestra el problema de práctica 19.4, con otra fuente controlada: $\mathbf{y}_{12} = -0.125$ S frente a $\mathbf{y}_{21} = 0.375$ S.

??? example "Código del ejemplo 19.4"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_4.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_4.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_4.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_4.m"
        ```

### Más allá del libro: de dos puertos a $n$ puertos

Todo lo anterior vale con cualquier número de puertos.
En una red de $n$ barras, se define un puerto entre cada barra y tierra; las corrientes de puerto son las inyecciones de corriente en las barras, y las tensiones de puerto, las tensiones de barra respecto de tierra.
La relación lineal entre ellas es

$$
\mathbf{I} = \mathbf{Y}_{\text{bus}}\,\mathbf{V},
\qquad
(\mathbf{Y}_{\text{bus}})_{ij} = \left.\frac{\mathbf{I}_i}{\mathbf{V}_j}\right|_{\text{todas las otras barras en cortocircuito}}
$$

que es la definición (19.10) con $n$ puertos en lugar de dos.
El elemento $(i, j)$ se mide aplicando 1 V en la barra $j$ y cortocircuitando todas las demás: la corriente que entra por la barra $i$ es $(\mathbf{Y}_{\text{bus}})_{ij}$.

La misma matriz se forma **elemento por elemento**.
Una rama de admitancia $\mathbf{y}$ entre las barras $k$ y $m$ es, vista desde los $n$ puertos, una red cuyos parámetros $y$ son $\mathbf{y}\,\mathbf{a}\mathbf{a}^T$, donde $\mathbf{a}$ tiene $+1$ en la posición $k$, $-1$ en la $m$ y ceros en el resto; una rama de la barra $k$ a tierra tiene $\mathbf{a} = \mathbf{e}_k$, con un solo 1.
Todas las ramas comparten las tensiones de barra y suman sus corrientes: están **en paralelo** en el sentido de la sección 19.7, y sus parámetros $y$ se suman:

$$
\mathbf{Y}_{\text{bus}} = \sum_{\text{ramas}} \mathbf{y}_b\,\mathbf{a}_b\mathbf{a}_b^T = \mathbf{A}\,\operatorname{diag}(\mathbf{y}_b)\,\mathbf{A}^T
$$

con $\mathbf{A}$ la matriz de incidencia (una columna $\mathbf{a}_b$ por rama).
Las reglas de inspección del capítulo 10 son esta suma escrita elemento por elemento.
Como cada término $\mathbf{a}\mathbf{a}^T$ es simétrico, una red de líneas, cargas y bancos es recíproca, $\mathbf{Y}_{\text{bus}} = \mathbf{Y}_{\text{bus}}^T$; un transformador desfasador es la excepción habitual.
La inversa, $\mathbf{Z}_{\text{bus}} = \mathbf{Y}_{\text{bus}}^{-1}$, son los parámetros $z$ de la red de $n$ puertos: cada columna es el conjunto de tensiones de barra cuando se inyecta 1 A en una barra con todas las demás abiertas (sin inyección).

### Ejemplo: la $\mathbf{Y}_{\text{bus}}$ de la red de tres barras como parámetros $y$

Ejemplo original, con la red del capítulo 10 y sus datos supuestos: líneas $\mathbf{Z}_{12} = 9.6 + j32\,\Omega$, $\mathbf{Z}_{13} = 14.4 + j48\,\Omega$ y $\mathbf{Z}_{23} = 6 + j20\,\Omega$; el generador ($j25\,\Omega$) en la barra 1 y la red externa ($j8\,\Omega$) en la barra 3, con sus fuerzas electromotrices apagadas; la carga de $200 + j60\,\Omega$ y el banco de $j1$ mS en la barra 2.
Valores de pico, 50 Hz.

![Gráfica propia del capítulo 10: diagrama unifilar de la red de tres barras. Arriba, la barra 1 a la izquierda y la barra 3 a la derecha, unidas por la línea 1-3 de 120 km y 14.4 + j48 Ω. Abajo, al centro, la barra 2, unida a la 1 por la línea de 80 km y 9.6 + j32 Ω y a la 3 por la de 50 km y 6 + j20 Ω. En la barra 1, un generador de E_G = 112∠6° kV detrás de j25 Ω; en la barra 3, una red externa de E_R = 108∠0° kV detrás de j8 Ω; en la barra 2, una carga de 200 + j60 Ω y un banco de capacitores de j1 mS.](img/cap10/grafica-red-tres-barras.png)

Con las fuerzas electromotrices apagadas, la red vista desde sus barras es una red de tres puertos, cada uno entre una barra y la tierra:

![Esquema propio: la red de tres barras por fase, dibujada como en el capítulo 10, con las fuerzas electromotrices en cortocircuito. La barra 1 tiene la reactancia del generador, j25 Ω, a la tierra (nodo 0); la barra 3, la de la red externa, j8 Ω; la barra 2, la carga de 200 Ω en serie con j60 Ω y el banco de j1 mS. Las líneas 1-2 (9.6 Ω y j32 Ω), 2-3 (6 Ω y j20 Ω) y 1-3 (14.4 Ω y j48 Ω, por arriba) unen las barras. Cada barra tiene un par de bornes abiertos respecto del nodo 0, que forman los puertos 1, 2 y 3: la tensión V1, V2 o V3, con el + en el borne de la barra, y la corriente I1, I2 o I3 que entra a la red por ese borne.](img/cap19/esquema-red-tres-puertos.png)

- a) Obtener la primera columna de los parámetros $y$ de la red de tres puertos con la definición: 1 V en la barra 1 y las barras 2 y 3 en cortocircuito.
- b) Formar la matriz completa sumando las siete ramas, y comprobar que es la $\mathbf{Y}_{\text{bus}}$ del capítulo 10.
- c) Con las inyecciones de las dos fuentes, recuperar las tensiones de barra, y relacionar $\mathbf{Z}_{\text{bus}}$ con los parámetros $z$.

*a) La primera columna, por definición.*
Con $\mathbf{V}_1 = 1$ V y las otras dos barras a tierra, por la línea 1-2 circula $\mathbf{y}_{12} = 1/\mathbf{Z}_{12} = 8.601 - j28.670$ mS hacia la barra 2, por la 1-3 circula $\mathbf{y}_{13} = 5.734 - j19.113$ mS hacia la barra 3, y por la reactancia del generador, $1/(j25) = -j40$ mS a tierra.
La línea 2-3, la carga y el banco tienen sus dos extremos a tierra y no conducen.
La corriente que entra por la barra 1 es la suma de las tres, y las que entran por las barras 2 y 3 son las de las líneas cambiadas de signo, porque esas corrientes salen de la red por los cortocircuitos:

$$
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}_{\mathbf{V} = (1, 0, 0)}
=
\begin{bmatrix} 14.335 - j87.783 \\ -8.601 + j28.670 \\ -5.734 + j19.113 \end{bmatrix}\text{mS}
$$

*b) Elemento por elemento.*
Con $\mathbf{y}_{23} = 13.761 - j45.872$ mS y las ramas a tierra $-j40$ mS (barra 1), $-j125$ mS (barra 3), $1/\mathbf{Z}_C = 4.587 - j1.376$ mS y $+j1$ mS (barra 2),

$$
\mathbf{Y}_{\text{bus}} = \mathbf{y}_{12}\,\mathbf{a}_{12}\mathbf{a}_{12}^T + \mathbf{y}_{13}\,\mathbf{a}_{13}\mathbf{a}_{13}^T + \mathbf{y}_{23}\,\mathbf{a}_{23}\mathbf{a}_{23}^T + \operatorname{diag}(-j40,\ 4.587 - j0.376,\ -j125)
$$

$$
=
\begin{bmatrix}
14.3349 - j87.7829 & -8.6009 + j28.6697 & -5.7339 + j19.1131 \\
-8.6009 + j28.6697 & 26.9495 - j74.9174 & -13.7615 + j45.8716 \\
-5.7339 + j19.1131 & -13.7615 + j45.8716 & 19.4954 - j189.9847
\end{bmatrix}\text{mS}
$$

con $\mathbf{a}_{12} = (1, -1, 0)$, $\mathbf{a}_{13} = (1, 0, -1)$ y $\mathbf{a}_{23} = (0, 1, -1)$.
La primera columna es la de a), y la matriz es la del capítulo 10, con los cuatro decimales que usan ese capítulo y el [apéndice A](apA-ecuaciones-simultaneas-e-inversion-de-matrices.md).
El cuarto decimal hace falta: con tres, la solución de c) da $-2.85^\circ$ en la barra 2 y 219.73 A en la línea 2-3, en lugar de $-2.84^\circ$ y 219.67 A.
La matriz se sumó con las admitancias de rama sin redondear; sumando las de arriba, redondeadas a tres decimales, puede cambiar la última cifra (26.949 en lugar de 26.9495 en el elemento $(2, 2)$).
Es simétrica: la red de tres puertos es recíproca.

*c) Tensiones y parámetros $z$.*
Con las fuentes convertidas en inyecciones de Norton, $\mathbf{I} = (4480\angle{-84^\circ},\ 0,\ 13\,500\angle{-90^\circ})$ A, la solución de $\mathbf{Y}_{\text{bus}}\mathbf{V} = \mathbf{I}$ es $\mathbf{V}_1 = 110.02\angle 1.50^\circ$ kV, $\mathbf{V}_2 = 106.27\angle{-2.84^\circ}$ kV y $\mathbf{V}_3 = 107.94\angle{-0.56^\circ}$ kV, las del capítulo 10.
En forma rectangular, $\mathbf{V} = (109.9778 + j2.8740,\ 106.1429 - j5.2738,\ 107.9378 - j1.0527)$ kV, también como en el capítulo 10: se obtienen de la matriz sin redondear, y con la impresa sólo cambia en una unidad la cuarta cifra decimal de $\mathbf{V}_1$.
Las corrientes de línea de la sección 19.7 son diferencias de estas tensiones casi iguales, y para reproducirlas hace falta esta forma; con las polares de dos decimales, la de la línea 1-3 resultaría 88.5 A en lugar de 88.3 A.
La inversa es la matriz de parámetros $z$ de la red de tres puertos; su elemento $(2, 2)$, $5.1157 + j17.8007\,\Omega$ (con la matriz impresa, $j17.8008$), es la impedancia de entrada en circuito abierto de la barra 2, es decir, la impedancia de Thevenin que el capítulo 10 usó para el cortocircuito.

*Verificación.*
En ngspice, a 50 Hz, con las reactancias como inductores ($L = X/\omega$), el banco como capacitor de $3.183\,\mu$F y una fuente de tensión en cada barra (1 V en una, 0 V en las otras dos), las corrientes de las tres fuentes reproducen cada columna de la matriz en los cuatro decimales impresos, por ejemplo $14.3349 - j87.7829$ mS para el elemento $(1, 1)$.
Con las fuerzas electromotrices encendidas, las tensiones de barra son 110.015 kV con $1.497^\circ$, 106.274 kV con $-2.844^\circ$ y 107.943 kV con $-0.559^\circ$.

*Interpretación.*
$\mathbf{Y}_{\text{bus}}$ no es un objeto nuevo: es la matriz de parámetros de admitancia en cortocircuito de la red vista desde sus barras.
Que se pueda formar sumando las ramas, cada una como un término de rango uno, es lo que permite cambiar la topología sin volver a formarla: abrir la línea $k$-$m$ es restar un solo término (sección 19.7).

*Libro: sección 19.3, ecuaciones (19.8)–(19.13), figuras 19.12–19.19, ejemplos 19.3 y 19.4, pp. 855–858; la generalización a $n$ puertos no está en el libro.*

## 19.4 Parámetros híbridos

### Definición

Cuando ni los parámetros $z$ ni los $y$ existen, o cuando lo natural es medir con un puerto en corto y el otro abierto, se mezclan las variables: se despejan $\mathbf{V}_1$ e $\mathbf{I}_2$ en función de $\mathbf{I}_1$ y $\mathbf{V}_2$,

$$
\mathbf{V}_1 = \mathbf{h}_{11}\mathbf{I}_1 + \mathbf{h}_{12}\mathbf{V}_2,
\qquad
\mathbf{I}_2 = \mathbf{h}_{21}\mathbf{I}_1 + \mathbf{h}_{22}\mathbf{V}_2
\tag{19.14}
$$

$$
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{I}_2 \end{bmatrix}
= [\mathbf{h}]
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{V}_2 \end{bmatrix}
\tag{19.15}
$$

Son los **parámetros híbridos**, o parámetros $h$: cada uno es un cociente de distinta naturaleza.

$$
\mathbf{h}_{11} = \left.\frac{\mathbf{V}_1}{\mathbf{I}_1}\right|_{\mathbf{V}_2 = 0},
\qquad
\mathbf{h}_{12} = \left.\frac{\mathbf{V}_1}{\mathbf{V}_2}\right|_{\mathbf{I}_1 = 0},
\qquad
\mathbf{h}_{21} = \left.\frac{\mathbf{I}_2}{\mathbf{I}_1}\right|_{\mathbf{V}_2 = 0},
\qquad
\mathbf{h}_{22} = \left.\frac{\mathbf{I}_2}{\mathbf{V}_2}\right|_{\mathbf{I}_1 = 0}
\tag{19.16}
$$

$\mathbf{h}_{11}$ es una impedancia de entrada con la salida en corto; $\mathbf{h}_{12}$, una ganancia de tensión inversa con la entrada abierta; $\mathbf{h}_{21}$, una ganancia de corriente directa con la salida en corto; $\mathbf{h}_{22}$, una admitancia de salida con la entrada abierta (19.17).
El modelo circuital (figura 19.20) tiene, en la entrada, $\mathbf{h}_{11}$ en serie con una fuente de tensión controlada $\mathbf{h}_{12}\mathbf{V}_2$, y en la salida, $\mathbf{h}_{22}$ en paralelo con una fuente de corriente controlada $\mathbf{h}_{21}\mathbf{I}_1$: un equivalente de Thevenin de un lado y uno de Norton del otro.

Son los parámetros de los transistores: la base se excita con poca corriente y el colector se cortocircuita en ca sin dificultad, así que son los de medición más directa (sección 19.9).
En una red recíproca, la condición $\mathbf{z}_{12} = \mathbf{z}_{21}$ se traduce en $\mathbf{h}_{12} = -\mathbf{h}_{21}$: el signo menos viene de que $\mathbf{h}_{21}$ compara la corriente que **entra** por el puerto 2 con la que entra por el 1.
La relación se deduce de (19.1) con los dos ensayos de (19.16).
Con la entrada abierta ($\mathbf{I}_1 = 0$), $\mathbf{V}_1 = \mathbf{z}_{12}\mathbf{I}_2$ y $\mathbf{V}_2 = \mathbf{z}_{22}\mathbf{I}_2$, de modo que $\mathbf{h}_{12} = \mathbf{z}_{12}/\mathbf{z}_{22}$.
Con la salida en cortocircuito ($\mathbf{V}_2 = 0$), la segunda ecuación da $\mathbf{I}_2 = -(\mathbf{z}_{21}/\mathbf{z}_{22})\,\mathbf{I}_1$, es decir, $\mathbf{h}_{21} = -\mathbf{z}_{21}/\mathbf{z}_{22}$.
Los dos cocientes tienen el mismo denominador, y son opuestos cuando $\mathbf{z}_{12} = \mathbf{z}_{21}$.

El procedimiento de cálculo es el de los conjuntos anteriores, con una diferencia: los dos ensayos no son del mismo tipo.
El primero pone la salida en cortocircuito y excita la entrada (da $\mathbf{h}_{11}$ y $\mathbf{h}_{21}$); el segundo deja la entrada abierta y excita la salida (da $\mathbf{h}_{12}$ y $\mathbf{h}_{22}$).

### El transformador ideal sí tiene parámetros $h$

Las ecuaciones (19.7) ya tienen la forma (19.14): $\mathbf{V}_1 = \mathbf{V}_2/n$ e $\mathbf{I}_2 = -\mathbf{I}_1/n$, así que

$$
[\mathbf{h}]_{\text{ideal}} =
\begin{bmatrix} 0 & 1/n \\ -1/n & 0 \end{bmatrix}
$$

$\mathbf{h}_{11} = 0$ porque con el secundario en corto el primario también lo está, y $\mathbf{h}_{22} = 0$ porque con el primario abierto el secundario no toma corriente.
Se cumple $\mathbf{h}_{12} = -\mathbf{h}_{21}$: el transformador ideal es recíproco.

### Parámetros $g$

Los **parámetros híbridos inversos**, o parámetros $g$, despejan las otras dos variables:

$$
\mathbf{I}_1 = \mathbf{g}_{11}\mathbf{V}_1 + \mathbf{g}_{12}\mathbf{I}_2,
\qquad
\mathbf{V}_2 = \mathbf{g}_{21}\mathbf{V}_1 + \mathbf{g}_{22}\mathbf{I}_2
\tag{19.18}
$$

y se miden con la salida abierta ($\mathbf{g}_{11}$, admitancia de entrada; $\mathbf{g}_{21}$, ganancia de tensión) o con la entrada en corto ($\mathbf{g}_{12}$, ganancia de corriente inversa; $\mathbf{g}_{22}$, impedancia de salida), según (19.21):

$$
\mathbf{g}_{11} = \left.\frac{\mathbf{I}_1}{\mathbf{V}_1}\right|_{\mathbf{I}_2 = 0},
\qquad
\mathbf{g}_{12} = \left.\frac{\mathbf{I}_1}{\mathbf{I}_2}\right|_{\mathbf{V}_1 = 0},
\qquad
\mathbf{g}_{21} = \left.\frac{\mathbf{V}_2}{\mathbf{V}_1}\right|_{\mathbf{I}_2 = 0},
\qquad
\mathbf{g}_{22} = \left.\frac{\mathbf{V}_2}{\mathbf{I}_2}\right|_{\mathbf{V}_1 = 0}
\tag{19.20}
$$

Los ensayos son los opuestos de los de los parámetros $h$: donde aquéllos ponen un cortocircuito, éstos dejan un circuito abierto, y la excitación de la entrada es una tensión en lugar de una corriente.
Como describen la misma red con las variables dependientes e independientes intercambiadas, $[\mathbf{g}] = [\mathbf{h}]^{-1}$.
Un parámetro $g$ no es, en general, el inverso del parámetro $h$ de igual subíndice: $\mathbf{g}_{11}$ se mide con la salida abierta y $\mathbf{h}_{11}$ con la salida en cortocircuito, y sólo son inversos uno del otro si alguna de las dos transferencias entre puertos es nula ($\mathbf{z}_{12}\mathbf{z}_{21} = 0$).
En una red recíproca, $\mathbf{g}_{12} = -\mathbf{g}_{21}$, por el mismo argumento que para los parámetros $h$.
El modelo de la figura 19.21 tiene un equivalente de Norton en la entrada y uno de Thevenin en la salida; el libro lo menciona para los transistores de efecto de campo.

### Ejemplo 19.5 del libro: los parámetros $h$ de una T resistiva

Se piden los parámetros híbridos de la red T de la figura 19.22 (p. 860): 2 Ω y 3 Ω en la rama superior y 6 Ω en la rama común.

![Figura 19.22: red T entre dos puertos: un resistor de 2 Ω en la rama superior desde el puerto 1 y otro de 3 Ω hasta el puerto 2; desde la unión, un resistor de 6 Ω baja a la línea inferior común.](img/cap19/fig-19-22.png)

*Planteo.*
Se hacen los dos ensayos de (19.16).
Con la salida en cortocircuito y una fuente $\mathbf{I}_1$ en la entrada, el resistor de 3 Ω queda en paralelo con el de 6 Ω, y ese paralelo, en serie con el de 2 Ω.
Con la entrada abierta y una fuente $\mathbf{V}_2$ en la salida, por el resistor de 2 Ω no circula corriente, y los de 3 Ω y 6 Ω forman un divisor de tensión.

*Ecuaciones.*
Con $\mathbf{V}_2 = 0$,

$$
\mathbf{V}_1 = (2 + 3 \parallel 6)\,\mathbf{I}_1 = (2 + 2)\,\mathbf{I}_1,
\qquad
-\mathbf{I}_2 = \frac{6}{6 + 3}\,\mathbf{I}_1
$$

La segunda es el divisor de corriente entre los 3 Ω y los 6 Ω: la parte que toma el resistor de 3 Ω sale de la red por el cortocircuito.
Con $\mathbf{I}_1 = 0$,

$$
\mathbf{V}_1 = \frac{6}{6 + 3}\,\mathbf{V}_2,
\qquad
\mathbf{V}_2 = (3 + 6)\,\mathbf{I}_2
$$

*Solución.*

$$
\mathbf{h}_{11} = 4\,\Omega,
\qquad
\mathbf{h}_{21} = -\tfrac{2}{3},
\qquad
\mathbf{h}_{12} = \tfrac{2}{3},
\qquad
\mathbf{h}_{22} = \tfrac{1}{9}\,\text{S}
$$

Se cumple $\mathbf{h}_{12} = -\mathbf{h}_{21}$, la condición de reciprocidad.
Los dos parámetros adimensionales son el mismo divisor, $6/9$, visto una vez como divisor de corriente y otra como divisor de tensión.

*Verificación.*
Por otro camino, a partir de los parámetros $z$ de la T, que se leen como en el ejemplo 19.1: $\mathbf{z}_{11} = 2 + 6 = 8\,\Omega$, $\mathbf{z}_{22} = 3 + 6 = 9\,\Omega$ y $\mathbf{z}_{12} = \mathbf{z}_{21} = 6\,\Omega$, con $\Delta_z = 72 - 36 = 36\,\Omega^2$.
Las fórmulas (19.41) de la sección 19.6 dan $\mathbf{h}_{11} = \Delta_z/\mathbf{z}_{22} = 36/9 = 4\,\Omega$, $\mathbf{h}_{12} = \mathbf{z}_{12}/\mathbf{z}_{22} = 6/9$, $\mathbf{h}_{21} = -6/9$ y $\mathbf{h}_{22} = 1/9$ S.

??? example "Código del ejemplo 19.5"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_5.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_5.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_5.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_5.m"
        ```

El problema de práctica 19.5 pide lo mismo para la red de la figura 19.24, con los mismos dos ensayos.

### Ejemplo 19.6 del libro: el equivalente de Thevenin de una red $h$

Se pide el equivalente de Thevenin en el puerto de salida de la figura 19.25 (p. 861): una red con $\mathbf{h}_{11} = 1\,\text{k}\Omega$, $\mathbf{h}_{12} = -2$, $\mathbf{h}_{21} = 10$ y $\mathbf{h}_{22} = 200\,\mu$S, alimentada en la entrada por una fuente de 60 V en serie con 40 Ω.

![Figura 19.25: una fuente de 60 V, con el + arriba, en serie con un resistor de 40 Ω alimenta el puerto 1 de una red de dos puertos dibujada como una caja con h11 = 1 kΩ, h12 = −2, h21 = 10 y h22 = 200 µS; el puerto 2 queda abierto, con sus dos bornes a la derecha.](img/cap19/fig-19-25.png)

*Planteo.*
El procedimiento es el habitual del teorema de Thevenin, con las dos ecuaciones (19.14) en el lugar del circuito interno.
Para $\mathbf{Z}_{\text{Th}}$ se anula la fuente de 60 V, con lo que el puerto 1 queda cerrado por los 40 Ω, y se aplica 1 V en la salida: $\mathbf{Z}_{\text{Th}} = 1/\mathbf{I}_2$.
Para $\mathbf{V}_{\text{Th}}$ se repone la fuente y se deja la salida abierta ($\mathbf{I}_2 = 0$): $\mathbf{V}_{\text{Th}} = \mathbf{V}_2$.
En los dos casos, la condición del puerto 1 se escribe con $\mathbf{I}_1$ entrando a la red.

*Ecuaciones.*
Con la fuente anulada, $\mathbf{V}_1 = -40\,\mathbf{I}_1$, y con $\mathbf{V}_2 = 1$ V las ecuaciones (19.14) quedan

$$
-40\,\mathbf{I}_1 = \mathbf{h}_{11}\mathbf{I}_1 + \mathbf{h}_{12}
\quad\Longrightarrow\quad
\mathbf{I}_1 = -\frac{\mathbf{h}_{12}}{\mathbf{h}_{11} + 40},
\qquad
\mathbf{I}_2 = \mathbf{h}_{21}\mathbf{I}_1 + \mathbf{h}_{22}
$$

Al reemplazar la primera en la segunda y poner denominador común,

$$
\mathbf{Z}_{\text{Th}} = \frac{1}{\mathbf{I}_2} = \frac{\mathbf{h}_{11} + 40}{\mathbf{h}_{11}\mathbf{h}_{22} - \mathbf{h}_{12}\mathbf{h}_{21} + 40\,\mathbf{h}_{22}}
$$

Con la fuente conectada y la salida abierta, $\mathbf{V}_1 = 60 - 40\,\mathbf{I}_1$ e $\mathbf{I}_2 = 0$:

$$
60 = (\mathbf{h}_{11} + 40)\,\mathbf{I}_1 + \mathbf{h}_{12}\mathbf{V}_2,
\qquad
0 = \mathbf{h}_{21}\mathbf{I}_1 + \mathbf{h}_{22}\mathbf{V}_2
\quad\Longrightarrow\quad
\mathbf{I}_1 = -\frac{\mathbf{h}_{22}}{\mathbf{h}_{21}}\,\mathbf{V}_2
$$

$$
\mathbf{V}_{\text{Th}} = \mathbf{V}_2 = \frac{60\,\mathbf{h}_{21}}{\mathbf{h}_{12}\mathbf{h}_{21} - \mathbf{h}_{11}\mathbf{h}_{22} - 40\,\mathbf{h}_{22}}
$$

Los dos denominadores son opuestos: es la misma combinación $\Delta_h + 40\,\mathbf{h}_{22}$, con $\Delta_h = \mathbf{h}_{11}\mathbf{h}_{22} - \mathbf{h}_{12}\mathbf{h}_{21}$.

*Solución.*
Con los datos, $\Delta_h = 1000 \cdot 200 \times 10^{-6} - (-2)(10) = 0.2 + 20 = 20.2$ y $40\,\mathbf{h}_{22} = 0.008$, de modo que el denominador vale 20.208 (el libro lo escribe 20.21):

$$
\mathbf{Z}_{\text{Th}} = \frac{1040}{20.208} = 51.46\,\Omega,
\qquad
\mathbf{V}_{\text{Th}} = \frac{60 \cdot 10}{-20.208} = -29.69\,\text{V}
$$

En el ensayo con 1 V resultan $\mathbf{I}_1 = 2/1040 = 1.923$ mA e $\mathbf{I}_2 = 10 \cdot 1.923 + 0.2 = 19.43$ mA.
La tensión de Thevenin es negativa: con $\mathbf{h}_{12} = -2$ y $\mathbf{h}_{21} = 10$, la salida abierta queda con la polaridad opuesta a la de la fuente.
Con la salida abierta, $\mathbf{I}_1 = -(200 \times 10^{-6}/10)(-29.69) = 0.594$ mA.

*Verificación.*
Por otro camino, con la corriente de cortocircuito de la salida.
Con $\mathbf{V}_2 = 0$, la primera ecuación de (19.14) y la malla de entrada dan $\mathbf{I}_1 = 60/(1000 + 40) = 57.69$ mA, y la segunda, $\mathbf{I}_2 = 10 \cdot 57.69 = 576.9$ mA, que entra a la red por el borne superior del puerto 2.
La corriente de Norton, que sale de ese borne hacia el cortocircuito, es $-576.9$ mA, y coincide con $\mathbf{V}_{\text{Th}}/\mathbf{Z}_{\text{Th}} = -29.691/51.465 = -0.5769$ A.

??? example "Código del ejemplo 19.6"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_6.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_6.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_6.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_6.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_6.m"
        ```

El problema de práctica 19.6 es el caso complementario: la impedancia de entrada con una carga $Z_L$ es $\mathbf{h}_{11} - \mathbf{h}_{12}\mathbf{h}_{21}Z_L/(1 + \mathbf{h}_{22}Z_L)$; con 50 kΩ da $2000 - 333.3 = 1666.7\,\Omega$.

### Ejemplo 19.7 del libro: los parámetros $g$ en el dominio $s$

Se piden los parámetros $g$, como funciones de $s$, de la red T de la figura 19.28 (p. 862): una inductancia de 1 H y un capacitor de 1 F en la rama superior, y un resistor de 1 Ω en la rama común.

![Figura 19.28: red T entre dos puertos: una inductancia de 1 H en la rama superior desde el puerto 1 y un capacitor de 1 F hasta el puerto 2; desde la unión, un resistor de 1 Ω baja a la línea inferior común.](img/cap19/fig-19-28.png)

*Planteo.*
En el dominio $s$, la inductancia es una impedancia $sL = s$ y el capacitor $1/(sC) = 1/s$, y el circuito se trata como uno resistivo.
Los ensayos son los de (19.20): la salida abierta con una fuente $\mathbf{V}_1$ en la entrada, y la entrada en cortocircuito con una fuente $\mathbf{I}_2$ en la salida.

*Ecuaciones.*
Con $\mathbf{I}_2 = 0$, por el capacitor no circula corriente; $\mathbf{I}_1$ recorre la inductancia y el resistor en serie, y la tensión de la salida es la del resistor:

$$
\mathbf{I}_1 = \frac{\mathbf{V}_1}{s + 1},
\qquad
\mathbf{V}_2 = 1 \cdot \mathbf{I}_1 = \frac{\mathbf{V}_1}{s + 1}
$$

Con $\mathbf{V}_1 = 0$, la inductancia queda en paralelo con el resistor, y ese paralelo, en serie con el capacitor.
El divisor de corriente da la parte de $\mathbf{I}_2$ que toma la inductancia, que sale de la red por el cortocircuito de la entrada:

$$
\mathbf{I}_1 = -\frac{1}{s + 1}\,\mathbf{I}_2,
\qquad
\mathbf{V}_2 = \left(\frac{1}{s} + s \parallel 1\right)\mathbf{I}_2 = \left(\frac{1}{s} + \frac{s}{s + 1}\right)\mathbf{I}_2
$$

*Solución.*

$$
[\mathbf{g}] =
\begin{bmatrix}
\dfrac{1}{s + 1} & -\dfrac{1}{s + 1} \\[2ex]
\dfrac{1}{s + 1} & \dfrac{s^2 + s + 1}{s(s + 1)}
\end{bmatrix}
$$

El último elemento se obtiene con denominador común: $(s + 1) + s^2$ sobre $s(s + 1)$.
$\mathbf{g}_{11}$ es una admitancia (en siemens), $\mathbf{g}_{22}$ una impedancia (en ohms) y los otros dos son adimensionales.
La red es recíproca, y lo muestra $\mathbf{g}_{12} = -\mathbf{g}_{21}$.

*Verificación.*
Por otro camino, a partir de los parámetros $z$ de la T: $\mathbf{z}_{11} = s + 1$, $\mathbf{z}_{22} = 1/s + 1$ y $\mathbf{z}_{12} = \mathbf{z}_{21} = 1$.
La fila $g$ de la tabla 19.1 da $\mathbf{g}_{11} = 1/\mathbf{z}_{11}$, $\mathbf{g}_{12} = -\mathbf{z}_{12}/\mathbf{z}_{11}$, $\mathbf{g}_{21} = \mathbf{z}_{21}/\mathbf{z}_{11}$ y $\mathbf{g}_{22} = \Delta_z/\mathbf{z}_{11}$, con

$$
\Delta_z = (s + 1)\left(\frac{1}{s} + 1\right) - 1 = \frac{s^2 + s + 1}{s}
$$

que reproduce los cuatro elementos.
Los límites también concuerdan con el circuito: en cd ($s \to 0$) la inductancia es un cortocircuito y el capacitor un circuito abierto, de modo que $\mathbf{g}_{11} \to 1$ S (sólo el resistor) y $\mathbf{g}_{22} \to \infty$; a frecuencia alta ($s \to \infty$) la inductancia bloquea la entrada, $\mathbf{g}_{11}$ y $\mathbf{g}_{21}$ tienden a cero y $\mathbf{g}_{22} \to 1\,\Omega$.
En $s = j1$, las dos expresiones de $\mathbf{g}_{22}$ valen $0.5 - j0.5\,\Omega$.

??? example "Código del ejemplo 19.7"

    === "Python"

        ```python title="ejemplo_19_7.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_7.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_7.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_7.m"
        ```

*Libro: sección 19.4, ecuaciones (19.14)–(19.21), figuras 19.20–19.30, ejemplos 19.5–19.7, pp. 858–863.*

## 19.5 Parámetros de transmisión

### Definición

Los cuatro conjuntos anteriores mezclan las variables de los dos puertos de los dos lados de la ecuación.
Los **parámetros de transmisión** separan los extremos: escriben la entrada en función de la salida,

$$
\mathbf{V}_1 = \mathbf{A}\mathbf{V}_2 - \mathbf{B}\mathbf{I}_2,
\qquad
\mathbf{I}_1 = \mathbf{C}\mathbf{V}_2 - \mathbf{D}\mathbf{I}_2
\tag{19.22}
$$

$$
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{I}_1 \end{bmatrix}
=
\begin{bmatrix} \mathbf{A} & \mathbf{B} \\ \mathbf{C} & \mathbf{D} \end{bmatrix}
\begin{bmatrix} \mathbf{V}_2 \\ -\mathbf{I}_2 \end{bmatrix}
= [\mathbf{T}]
\begin{bmatrix} \mathbf{V}_2 \\ -\mathbf{I}_2 \end{bmatrix}
\tag{19.23}
$$

La variable de salida es $-\mathbf{I}_2$, la corriente que **sale** de la red por el puerto 2 hacia la carga (figura 19.31), porque así la salida de un bloque es, sin cambiar de signo, la entrada del siguiente.
Es también la convención de los sistemas de potencia, que tratan una línea como un elemento que recibe en el extremo **emisor** y entrega en el **receptor**; por eso los cuatro números se llaman también constantes generalizadas de la línea, o parámetros *ABCD*.

![Figura 19.31: una red lineal de dos puertos con la tensión V1 y la corriente I1 que entra por el puerto 1, y en el puerto 2 la tensión V2 y una flecha −I2 que sale de la red hacia la derecha.](img/cap19/fig-19-31.png)

!!! warning "Errata del libro"
    Pie de la figura 19.31, p. 864, dice «parámetros ADCB»; debe decir «parámetros ABCD», porque así los nombra el texto de la misma página y en ese orden se leen, por filas, en la matriz de (19.23).

Cada parámetro se mide con la salida abierta o en cortocircuito:

$$
\mathbf{A} = \left.\frac{\mathbf{V}_1}{\mathbf{V}_2}\right|_{\mathbf{I}_2 = 0},
\qquad
\mathbf{B} = \left.-\frac{\mathbf{V}_1}{\mathbf{I}_2}\right|_{\mathbf{V}_2 = 0},
\qquad
\mathbf{C} = \left.\frac{\mathbf{I}_1}{\mathbf{V}_2}\right|_{\mathbf{I}_2 = 0},
\qquad
\mathbf{D} = \left.-\frac{\mathbf{I}_1}{\mathbf{I}_2}\right|_{\mathbf{V}_2 = 0}
\tag{19.24}
$$

$\mathbf{A}$ es el cociente de tensiones en vacío y $\mathbf{D}$ el de corrientes en cortocircuito, ambos adimensionales; $\mathbf{B}$ es una impedancia de transferencia en cortocircuito (en ohms) y $\mathbf{C}$ una admitancia de transferencia en vacío (en siemens), según (19.25).
Los dos ensayos clásicos de una línea o de un transformador, en vacío y en cortocircuito, son exactamente estos.

Los **parámetros de transmisión inversa** $a$, $b$, $c$, $d$ hacen lo contrario, la salida en función de la entrada:

$$
\mathbf{V}_2 = \mathbf{a}\mathbf{V}_1 - \mathbf{b}\mathbf{I}_1,
\qquad
\mathbf{I}_2 = \mathbf{c}\mathbf{V}_1 - \mathbf{d}\mathbf{I}_1
\tag{19.26}
$$

con los nombres de (19.29) y las definiciones

$$
\mathbf{a} = \left.\frac{\mathbf{V}_2}{\mathbf{V}_1}\right|_{\mathbf{I}_1 = 0},
\qquad
\mathbf{b} = \left.-\frac{\mathbf{V}_2}{\mathbf{I}_1}\right|_{\mathbf{V}_1 = 0},
\qquad
\mathbf{c} = \left.\frac{\mathbf{I}_2}{\mathbf{V}_1}\right|_{\mathbf{I}_1 = 0},
\qquad
\mathbf{d} = \left.-\frac{\mathbf{I}_2}{\mathbf{I}_1}\right|_{\mathbf{V}_1 = 0}
\tag{19.28}
$$

Son los mismos dos ensayos, hechos desde el otro extremo: se excita el puerto 2 y se abre o se cortocircuita el puerto 1.
Conviene evitar un error frecuente: $[\mathbf{t}]$ **no** es $[\mathbf{T}]^{-1}$.
Invertir (19.23) da $\mathbf{V}_2$ y $-\mathbf{I}_2$ en función de $\mathbf{V}_1$ e $\mathbf{I}_1$, mientras que (19.26) usa $\mathbf{I}_2$ y $-\mathbf{I}_1$; la inversa y $[\mathbf{t}]$ difieren en el signo de los elementos fuera de la diagonal:

$$
[\mathbf{T}]^{-1} = \frac{1}{\Delta_T}\begin{bmatrix} \mathbf{D} & -\mathbf{B} \\ -\mathbf{C} & \mathbf{A} \end{bmatrix},
\qquad
[\mathbf{t}] = \frac{1}{\Delta_T}\begin{bmatrix} \mathbf{D} & \mathbf{B} \\ \mathbf{C} & \mathbf{A} \end{bmatrix},
\qquad
\Delta_T = \mathbf{A}\mathbf{D} - \mathbf{B}\mathbf{C}
$$

La segunda se obtiene de la primera cambiando el signo de las dos corrientes: el de $\mathbf{I}_2$ cambia el signo de la segunda fila, y el de $\mathbf{I}_1$, el de la segunda columna, de modo que el elemento $(2, 2)$ no cambia.
En una red recíproca y simétrica ($\Delta_T = 1$ y $\mathbf{A} = \mathbf{D}$), $[\mathbf{t}] = [\mathbf{T}]$: la red se ve igual desde los dos extremos.

### Reciprocidad

En los parámetros de transmisión, una red recíproca cumple

$$
\mathbf{A}\mathbf{D} - \mathbf{B}\mathbf{C} = 1,
\qquad
\mathbf{a}\mathbf{d} - \mathbf{b}\mathbf{c} = 1
\tag{19.30}
$$

que se obtiene de $\mathbf{z}_{12} = \mathbf{z}_{21}$ con la tabla 19.1 ($\mathbf{z}_{12} = \Delta_T/\mathbf{C}$ y $\mathbf{z}_{21} = 1/\mathbf{C}$).
Esas dos fórmulas se deducen de (19.22) con los ensayos en circuito abierto.
Con $\mathbf{I}_2 = 0$, la segunda ecuación es $\mathbf{I}_1 = \mathbf{C}\mathbf{V}_2$, y $\mathbf{z}_{21} = \mathbf{V}_2/\mathbf{I}_1 = 1/\mathbf{C}$.
Con $\mathbf{I}_1 = 0$, la segunda ecuación da $\mathbf{V}_2 = (\mathbf{D}/\mathbf{C})\,\mathbf{I}_2$, y la primera,

$$
\mathbf{V}_1 = \mathbf{A}\,\frac{\mathbf{D}}{\mathbf{C}}\,\mathbf{I}_2 - \mathbf{B}\mathbf{I}_2 = \frac{\mathbf{A}\mathbf{D} - \mathbf{B}\mathbf{C}}{\mathbf{C}}\,\mathbf{I}_2
\quad\Longrightarrow\quad
\mathbf{z}_{12} = \frac{\Delta_T}{\mathbf{C}}
$$

El cociente de las dos impedancias de transferencia es $\mathbf{z}_{12}/\mathbf{z}_{21} = \Delta_T$, y vale 1 en una red recíproca.
Si además $\mathbf{A} = \mathbf{D}$, la red es simétrica.
El determinante unitario es la comprobación rápida de cualquier cálculo con líneas y transformadores: si da distinto de 1, hay un error.

### Cuatro bloques básicos

Casi todos los modelos de una red de potencia se forman con cuatro bloques, cuyas matrices se obtienen de (19.22) en una línea cada una:

| Bloque | $[\mathbf{T}]$ | Por qué |
|:--|:--|:--|
| Impedancia serie $\mathbf{Z}$ | $\begin{bmatrix} 1 & \mathbf{Z} \\ 0 & 1 \end{bmatrix}$ | la corriente pasa sin cambio y la tensión cae $\mathbf{Z}(-\mathbf{I}_2)$ |
| Admitancia en derivación $\mathbf{Y}$ | $\begin{bmatrix} 1 & 0 \\ \mathbf{Y} & 1 \end{bmatrix}$ | la tensión es la misma y la derivación toma $\mathbf{Y}\mathbf{V}_2$ |
| Transformador ideal $1:n$ | $\begin{bmatrix} 1/n & 0 \\ 0 & n \end{bmatrix}$ | es (19.7) escrita como (19.22) |
| Línea, modelo π nominal | $\begin{bmatrix} 1 + \mathbf{Z}\mathbf{Y}/2 & \mathbf{Z} \\ \mathbf{Y}(1 + \mathbf{Z}\mathbf{Y}/4) & 1 + \mathbf{Z}\mathbf{Y}/2 \end{bmatrix}$ | derivación $\mathbf{Y}/2$, serie $\mathbf{Z}$, derivación $\mathbf{Y}/2$ en cascada |

La última fila es el producto de las tres anteriores en el orden en que aparecen en el circuito, por la regla de la cascada que el libro demuestra en la sección 19.7.
Los cuatro bloques tienen determinante 1.
La impedancia serie no tiene parámetros $z$ ($\mathbf{C} = 0$ y $\mathbf{z}_{11} = \mathbf{A}/\mathbf{C}$), la derivación no tiene parámetros $y$ ($\mathbf{B} = 0$ y $\mathbf{y}_{11} = \mathbf{D}/\mathbf{B}$), y el transformador ideal no tiene ninguno de los dos; los parámetros de transmisión existen para los cuatro.

Dos fórmulas de uso frecuente se obtienen directamente de (19.22).
Con una carga $\mathbf{Z}_L$ en el puerto 2 ($\mathbf{V}_2 = -\mathbf{Z}_L\mathbf{I}_2$), la impedancia de entrada es

$$
\mathbf{Z}_{\text{ent}} = \frac{\mathbf{V}_1}{\mathbf{I}_1} = \frac{\mathbf{A}\mathbf{Z}_L + \mathbf{B}}{\mathbf{C}\mathbf{Z}_L + \mathbf{D}}
$$

y, con una fuente $\mathbf{V}_s$ de impedancia $\mathbf{Z}_s$ en el puerto 1, el equivalente de Thevenin visto desde el puerto 2 es

$$
\mathbf{V}_{\text{Th}} = \frac{\mathbf{V}_s}{\mathbf{A} + \mathbf{C}\mathbf{Z}_s},
\qquad
\mathbf{Z}_{\text{Th}} = \frac{\mathbf{D}\mathbf{Z}_s + \mathbf{B}}{\mathbf{C}\mathbf{Z}_s + \mathbf{A}}
$$

La primera es el cociente de las dos ecuaciones de (19.22) después de reemplazar $\mathbf{V}_2 = \mathbf{Z}_L(-\mathbf{I}_2)$: $\mathbf{V}_1 = (\mathbf{A}\mathbf{Z}_L + \mathbf{B})(-\mathbf{I}_2)$ e $\mathbf{I}_1 = (\mathbf{C}\mathbf{Z}_L + \mathbf{D})(-\mathbf{I}_2)$.
Para la tensión de Thevenin se deja la salida abierta: con $\mathbf{I}_2 = 0$, $\mathbf{V}_1 = \mathbf{A}\mathbf{V}_2$ e $\mathbf{I}_1 = \mathbf{C}\mathbf{V}_2$, y la malla de entrada, $\mathbf{V}_s = \mathbf{V}_1 + \mathbf{Z}_s\mathbf{I}_1 = (\mathbf{A} + \mathbf{C}\mathbf{Z}_s)\,\mathbf{V}_2$.
Para la impedancia de Thevenin se anula la fuente, de modo que $\mathbf{V}_1 = -\mathbf{Z}_s\mathbf{I}_1$; al reemplazar las dos ecuaciones de (19.22) en esa condición,

$$
\mathbf{A}\mathbf{V}_2 - \mathbf{B}\mathbf{I}_2 = -\mathbf{Z}_s(\mathbf{C}\mathbf{V}_2 - \mathbf{D}\mathbf{I}_2)
\quad\Longrightarrow\quad
(\mathbf{A} + \mathbf{C}\mathbf{Z}_s)\,\mathbf{V}_2 = (\mathbf{B} + \mathbf{D}\mathbf{Z}_s)\,\mathbf{I}_2
$$

y $\mathbf{Z}_{\text{Th}} = \mathbf{V}_2/\mathbf{I}_2$.
Las dos impedancias tienen la misma forma con $\mathbf{A}$ y $\mathbf{D}$ intercambiados, que es lo que hace el paso de $[\mathbf{T}]$ a $[\mathbf{t}]$ en una red recíproca.
Los casos límite son los dos ensayos: con la salida en cortocircuito ($\mathbf{Z}_L = 0$), $\mathbf{Z}_{\text{ent}} = \mathbf{B}/\mathbf{D}$, y con la salida abierta ($\mathbf{Z}_L \to \infty$), $\mathbf{Z}_{\text{ent}} = \mathbf{A}/\mathbf{C}$.

### Ejemplo 19.8 del libro: los parámetros de transmisión de una red con una fuente controlada

Se piden los parámetros de transmisión de la figura 19.32 (p. 865): 10 Ω en la rama superior, 20 Ω a la línea común y, a continuación en la rama superior, una fuente de tensión controlada $3\mathbf{I}_1$ con el $+$ del lado de los resistores.

![Figura 19.32: red de dos puertos con un resistor de 10 Ω en la rama superior desde el puerto 1, por el que entra I1; desde el extremo derecho del resistor, uno de 20 Ω baja a la línea inferior, y en la rama superior sigue una fuente de tensión controlada 3I1, con el + a la izquierda, hasta el puerto 2, por el que entra I2.](img/cap19/fig-19-32.png)

*Planteo.*
Se llama $a$ al nodo que une los dos resistores con la fuente controlada.
La fuente fija la diferencia entre ese nodo y el borne del puerto 2: $\mathbf{V}_a - \mathbf{V}_2 = 3\mathbf{I}_1$.
Se hacen los dos ensayos de (19.24), los dos con una fuente $\mathbf{V}_1$ en la entrada: con la salida abierta se obtienen $\mathbf{A}$ y $\mathbf{C}$, y con la salida en cortocircuito, $\mathbf{B}$ y $\mathbf{D}$.

*Ecuaciones.*
Con $\mathbf{I}_2 = 0$, por la fuente controlada no circula corriente, e $\mathbf{I}_1$ recorre los dos resistores en serie:

$$
\mathbf{V}_1 = (10 + 20)\,\mathbf{I}_1 = 30\,\mathbf{I}_1,
\qquad
\mathbf{V}_2 = \mathbf{V}_a - 3\mathbf{I}_1 = 20\,\mathbf{I}_1 - 3\mathbf{I}_1 = 17\,\mathbf{I}_1
$$

Con $\mathbf{V}_2 = 0$, la fuente controlada fija la tensión del nodo, $\mathbf{V}_a = 3\mathbf{I}_1$, y entonces $\mathbf{V}_1 = 10\,\mathbf{I}_1 + \mathbf{V}_a = 13\,\mathbf{I}_1$.
La LCK en el nodo $a$, con $\mathbf{I}_1$ que llega por los 10 Ω, $\mathbf{V}_a/20$ que baja por los 20 Ω e $\mathbf{I}_2$ que llega por la fuente controlada, es

$$
\mathbf{I}_1 - \frac{3\mathbf{I}_1}{20} + \mathbf{I}_2 = 0
\quad\Longrightarrow\quad
-\mathbf{I}_2 = \tfrac{17}{20}\,\mathbf{I}_1
$$

*Solución.*

$$
\mathbf{A} = \frac{30}{17} = 1.765,
\qquad
\mathbf{C} = \frac{1}{17} = 0.0588\,\text{S},
\qquad
\mathbf{B} = \frac{13}{17/20} = 15.29\,\Omega,
\qquad
\mathbf{D} = \frac{20}{17} = 1.176
$$

El determinante es $\Delta_T = (30 \cdot 20 - 13 \cdot 20)/17^2 = 340/289 = 1.176$, distinto de 1: la fuente controlada hace a la red no recíproca.

*Verificación.*
Por otro camino, con los parámetros $z$, que se obtienen de una LTK en cada puerto sin hacer ensayos.
Por el resistor de 20 Ω circula $\mathbf{I}_1 + \mathbf{I}_2$, de modo que

$$
\mathbf{V}_1 = 10\,\mathbf{I}_1 + 20(\mathbf{I}_1 + \mathbf{I}_2) = 30\,\mathbf{I}_1 + 20\,\mathbf{I}_2,
\qquad
\mathbf{V}_2 = 20(\mathbf{I}_1 + \mathbf{I}_2) - 3\mathbf{I}_1 = 17\,\mathbf{I}_1 + 20\,\mathbf{I}_2
$$

Con $\Delta_z = 30 \cdot 20 - 20 \cdot 17 = 260\,\Omega^2$, la fila $T$ de la tabla 19.1 da $\mathbf{A} = \mathbf{z}_{11}/\mathbf{z}_{21} = 30/17$, $\mathbf{B} = \Delta_z/\mathbf{z}_{21} = 260/17 = 15.29\,\Omega$, $\mathbf{C} = 1/\mathbf{z}_{21} = 1/17$ S y $\mathbf{D} = \mathbf{z}_{22}/\mathbf{z}_{21} = 20/17$.
El cociente $\mathbf{z}_{12}/\mathbf{z}_{21} = 20/17$ es el determinante $\Delta_T$, como indica la sección «Reciprocidad».

??? example "Código del ejemplo 19.8"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_8.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_8.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_8.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_8.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_8.m"
        ```

En el problema de práctica 19.8, la T de 2 Ω y 6 Ω en serie y 4 Ω común es serie·derivación·serie, y el producto da $\mathbf{A} = 1.5$, $\mathbf{B} = 11\,\Omega$, $\mathbf{C} = 0.25$ S y $\mathbf{D} = 2.5$, con $\Delta_T = 3.75 - 2.75 = 1$.

### Ejemplo 19.9 del libro: máxima transferencia de potencia con $[\mathbf{T}]$

Una red con $\mathbf{A} = 4$, $\mathbf{B} = 20\,\Omega$, $\mathbf{C} = 0.1$ S y $\mathbf{D} = 2$ está alimentada por una fuente de 50 V en serie con 10 Ω (figura 19.34, p. 866); se pide la carga $R_L$ que recibe la potencia máxima y el valor de esa potencia.

![Figura 19.34: una fuente de 50 V, con el + arriba, en serie con un resistor de 10 Ω alimenta el puerto 1 de una red de dos puertos dibujada como una caja rotulada [T]; en el puerto 2, un resistor variable RL.](img/cap19/fig-19-34.png)

*Planteo.*
La carga que recibe la potencia máxima es la resistencia de Thevenin vista desde sus bornes (capítulo 4), de modo que el problema se reduce a obtener el equivalente de Thevenin del puerto 2.
Como en el ejemplo 19.6, las dos ecuaciones de la red, ahora (19.22), se combinan con la condición del puerto 1 en cada caso: la fuente anulada para $\mathbf{Z}_{\text{Th}}$, y la fuente conectada con la salida abierta para $\mathbf{V}_{\text{Th}}$.

*Ecuaciones.*
La red aporta

$$
\mathbf{V}_1 = 4\mathbf{V}_2 - 20\,\mathbf{I}_2,
\qquad
\mathbf{I}_1 = 0.1\,\mathbf{V}_2 - 2\,\mathbf{I}_2
$$

Con la fuente anulada, $\mathbf{V}_1 = -10\,\mathbf{I}_1$; reemplazando en la primera, $\mathbf{I}_1 = -0.4\,\mathbf{V}_2 + 2\,\mathbf{I}_2$, y al igualar con la segunda,

$$
0.1\,\mathbf{V}_2 - 2\,\mathbf{I}_2 = -0.4\,\mathbf{V}_2 + 2\,\mathbf{I}_2
\quad\Longrightarrow\quad
0.5\,\mathbf{V}_2 = 4\,\mathbf{I}_2
$$

Con la fuente conectada y la salida abierta, $\mathbf{I}_2 = 0$ y $\mathbf{V}_1 = 50 - 10\,\mathbf{I}_1$:

$$
50 - 10\,\mathbf{I}_1 = 4\mathbf{V}_2,
\qquad
\mathbf{I}_1 = 0.1\,\mathbf{V}_2
\quad\Longrightarrow\quad
50 = 5\mathbf{V}_2
$$

*Solución.*

$$
\mathbf{Z}_{\text{Th}} = \frac{\mathbf{V}_2}{\mathbf{I}_2} = \frac{4}{0.5} = 8\,\Omega,
\qquad
\mathbf{V}_{\text{Th}} = 10\,\text{V},
\qquad
R_L = 8\,\Omega,
\qquad
P_{\text{máx}} = \frac{\mathbf{V}_{\text{Th}}^2}{4R_L} = \frac{100}{32} = 3.125\,\text{W}
$$

Las fórmulas de la sección anterior dan el mismo resultado en una línea: $\mathbf{Z}_{\text{Th}} = (2 \cdot 10 + 20)/(0.1 \cdot 10 + 4) = 40/5 = 8\,\Omega$ y $\mathbf{V}_{\text{Th}} = 50/(4 + 0.1 \cdot 10) = 10$ V.

*Verificación.*
Por otro camino, sin el equivalente de Thevenin: se resuelve el circuito completo con la carga conectada.
Con $\mathbf{V}_2 = -R_L\mathbf{I}_2$, las ecuaciones de la red quedan $\mathbf{V}_1 = (4 + 20/R_L)\,\mathbf{V}_2$ e $\mathbf{I}_1 = (0.1 + 2/R_L)\,\mathbf{V}_2$, y la malla de entrada, $50 = \mathbf{V}_1 + 10\,\mathbf{I}_1$.
Con $R_L = 8\,\Omega$: $\mathbf{V}_1 = 6.5\,\mathbf{V}_2$, $\mathbf{I}_1 = 0.35\,\mathbf{V}_2$ y $50 = 10\,\mathbf{V}_2$, es decir, $\mathbf{V}_2 = 5$ V, la mitad de $\mathbf{V}_{\text{Th}}$, y $P = 5^2/8 = 3.125$ W.
Con cargas vecinas la potencia es menor: 3.111 W con 7 Ω ($\mathbf{V}_2 = 4.667$ V) y 3.114 W con 9 Ω ($\mathbf{V}_2 = 5.294$ V).

Máxima potencia en la carga no equivale a buen rendimiento.
Con $R_L = 8\,\Omega$ entran a la red $\mathbf{V}_1\mathbf{I}_1 = 32.5 \cdot 1.75 = 56.875$ W, de los que sólo 3.125 W llegan a la carga, y la fuente entrega $50 \cdot 1.75 = 87.5$ W.
Además, $\Delta_T = 4 \cdot 2 - 20 \cdot 0.1 = 6 \ne 1$: la red no es recíproca, así que contiene fuentes controladas.

??? example "Código del ejemplo 19.9"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_9.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_9.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_9.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_9.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_9.m"
        ```

### Ejemplo: la línea 1-3 con el modelo π nominal

Ejemplo original.
La línea 1-3 de la red del capítulo 10 tiene 120 km de un conductor de $0.12 + j0.40\,\Omega/\text{km}$; el capítulo 10 la trató como línea corta, sólo con su impedancia serie.
Aquí se le agrega la capacitancia entre conductores y tierra con una susceptancia de $2.8\,\mu\text{S/km}$ (dato supuesto, del orden de la de una línea aérea de 132 kV a 50 Hz), repartida mitad en cada extremo.
Valores eficaces, por fase.

![Esquema propio: la línea 1-3 con el modelo π nominal, encerrada en un rectángulo de trazos. A la izquierda, los bornes del emisor, con la tensión VS (+ arriba) y la corriente IS que entra; adentro, un capacitor de j168 µS a la línea inferior, un resistor de 14.4 Ω y una inductancia de j48 Ω en serie por arriba, y otro capacitor de j168 µS a la línea inferior; a la derecha, los bornes del receptor, con la tensión VR (+ arriba) y la corriente IR = −I2 que sale hacia la carga. Al pie: línea 1-3, 120 km, por fase, datos supuestos.](img/cap19/esquema-linea-pi.png)

- a) Calcular los parámetros *ABCD* y comprobar la reciprocidad y la simetría.
- b) Con 132 kV entre fases en el receptor y una carga de 40 MW con factor de potencia 0.95 inductivo (datos supuestos), calcular la tensión y la corriente del emisor, las pérdidas y el rendimiento.
- c) Con el emisor a 132 kV y el receptor en vacío, calcular la tensión del receptor (efecto Ferranti) y la potencia reactiva que genera la línea.
- d) Determinar cómo crece el efecto con el largo de la línea.

*a) Parámetros.*
La impedancia serie y la admitancia total en derivación son

$$
\mathbf{Z} = 120\,(0.12 + j0.40) = 14.4 + j48\,\Omega,
\qquad
\mathbf{Y} = j\,120 \cdot 2.8\,\mu\text{S} = j336\,\mu\text{S}
$$

y con la fila π nominal de la tabla de bloques, con $\mathbf{Z}\mathbf{Y}/2 = (14.4 + j48)(j168 \times 10^{-6}) = -0.008064 + j0.002419$,

$$
[\mathbf{T}] =
\begin{bmatrix}
0.991936 + j0.002419 & 14.4 + j48\,\Omega \\
-0.000406 + j0.334645\,\text{mS} & 0.991936 + j0.002419
\end{bmatrix}
$$

con $\mathbf{A} = \mathbf{D} = 0.99194\angle 0.140^\circ$ y $\mathbf{C} = 334.65\angle 90.07^\circ\,\mu$S.
$\mathbf{A} = \mathbf{D}$ (simétrica) y $\mathbf{A}\mathbf{D} - \mathbf{B}\mathbf{C} = 1$ (recíproca), como corresponde a una red de resistores, inductores y capacitores dispuesta en espejo.
$\mathbf{A}$ es apenas menor que 1: ése es todo el efecto de la capacitancia en una línea de este largo.

*b) Del receptor al emisor.*
La tensión de fase del receptor es $\mathbf{V}_R = 132/\sqrt3 = 76.21\angle 0^\circ$ kV.
La carga toma $Q = 40\tan(\cos^{-1}0.95) = 13.147$ Mvar, y la corriente que sale de la línea hacia ella es

$$
\mathbf{I}_R = -\mathbf{I}_2 = \left(\frac{\mathbf{S}_R}{3\mathbf{V}_R}\right)^* = \frac{(40 - j13.147) \times 10^6}{3 \cdot 76\,210} = 184.163\angle{-18.195^\circ}\,\text{A}
$$

Una sola multiplicación por $[\mathbf{T}]$ da el emisor:

$$
\begin{bmatrix} \mathbf{V}_S \\ \mathbf{I}_S \end{bmatrix}
=
[\mathbf{T}]
\begin{bmatrix} \mathbf{V}_R \\ \mathbf{I}_R \end{bmatrix}
=
\begin{bmatrix} 81.246\angle 5.477^\circ\,\text{kV} \\ 176.42\angle{-10.158^\circ}\,\text{A} \end{bmatrix}
$$

El emisor debe estar a $\sqrt3 \cdot 81.246 = 140.72$ kV entre fases, 6.6 % por encima del receptor, y adelantado 5.48°.
La potencia que entra a la línea es $3\mathbf{V}_S\mathbf{I}_S^* = 41.409 + j11.589$ MVA: las pérdidas son 1.409 MW (rendimiento del 96.6 %), y la potencia reactiva que entra es 1.56 Mvar **menor** que la que sale.
A esta carga, la línea genera en sus capacitancias más potencia reactiva que la que consume en su reactancia serie; por eso también $|\mathbf{I}_S| < |\mathbf{I}_R|$.
Los ángulos llevan tres decimales porque la potencia los resta: con $5.48^\circ$ y $-10.16^\circ$, la potencia reactiva resultaría 11.593 Mvar.

Si con el emisor fijo en esos 140.72 kV se desconecta la carga, el receptor sube a $\sqrt3 \cdot 81.246/0.991939 = 141.866$ kV: la regulación de la línea es $(141.866 - 132)/132 = 7.47\,\%$.

*c) Efecto Ferranti.*
En vacío, $\mathbf{I}_2 = 0$, y (19.22) se reduce a $\mathbf{V}_S = \mathbf{A}\mathbf{V}_R$.
Como $|\mathbf{A}| < 1$, el receptor queda a **más** tensión que el emisor:

$$
|\mathbf{V}_R| = \frac{132\,\text{kV}}{0.991939} = 133.07\,\text{kV}
\qquad (+0.81\,\%)
$$

La corriente del emisor es $\mathbf{I}_S = \mathbf{C}\mathbf{V}_R = 25.71\angle 89.93^\circ$ A, casi en cuadratura y adelantada respecto de la tensión: es la corriente de carga de la línea, que en vacío entrega 5.88 Mvar a la red que la alimenta.
La explicación física es la del divisor de tensión del capítulo 9: la corriente capacitiva atraviesa la inductancia serie y produce una caída que, por estar en contrafase, **suma** tensión.
Con $R$ despreciable, $1/|\mathbf{A}| \approx 1 + XB/2 = 1 + 48 \cdot 336 \times 10^{-6}/2 = 1.0081$: la subida es proporcional al producto $XB$, y como $X$ y $B$ crecen con el largo, al **cuadrado del largo**.

*d) Largo de la línea.*
Con los mismos datos por kilómetro, la subida en vacío es de 0.81 % a 120 km, 5.29 % a 300 km y 9.79 % a 400 km.
El modelo π nominal concentra la capacitancia en los extremos; el modelo exacto de parámetros distribuidos, que el libro no trata, tiene $\mathbf{A} = \cosh(\gamma\ell)$ con $\gamma = \sqrt{zy}$ por unidad de largo, y da 0.81 %, 5.25 % y 9.65 %: la diferencia sólo es apreciable en las líneas largas.

![Gráfica propia, en dos paneles. A la izquierda, la tensión del receptor de la línea de 120 km, en kV entre fases, en función de la potencia de la carga entre 0 y 80 MW, con el emisor fijo en 132 kV, para tres factores de potencia. Las tres curvas parten de 133.07 kV en vacío (marcado como efecto Ferranti), por encima de la línea de trazos del emisor en 132 kV; con fp 0.95 capacitivo la tensión casi no baja y cruza los 132 kV cerca de 50 MW; con fp 1 baja hasta unos 119 kV a 80 MW; con fp 0.95 inductivo cae más rápido, pasa por 122.3 kV a 40 MW y llega a unos 106 kV a 80 MW. A la derecha, la subida de tensión en vacío en por ciento en función del largo de la línea, de 0 a 400 km: crece como una parábola, con 0.81 % a 120 km y 5.29 % a 300 km; la curva del modelo π nominal y la de parámetros distribuidos casi coinciden y se separan apenas cerca de 400 km. Al pie, los datos supuestos: 0.12 + j0.40 Ω/km, 2.8 µS/km, 50 Hz.](img/cap19/grafica-linea-pi.png)

*Verificación.*
Con NumPy, en doble precisión: el producto de las tres matrices de bloque coincide con la fórmula cerrada, y la conversión de $[\mathbf{T}]$ a los otros cinco conjuntos y vuelta a $[\mathbf{T}]$ difiere en menos de $10^{-12}$ en todos los casos; en los conjuntos convertidos, $\mathbf{z}_{12} = \mathbf{z}_{21}$, $\mathbf{y}_{12} = \mathbf{y}_{21}$ y $\mathbf{h}_{12} = -\mathbf{h}_{21} = 1.00812 - j0.00246$.
En ngspice, con un análisis `.ac` de un solo punto a 50 Hz (el π como resistor, inductor de 0.15279 H y dos capacitores de $0.53476\,\mu$F), una fuente de 1 V en el puerto 1 y el puerto 2 abierto da $\mathbf{A} = 1/\mathbf{V}_2 = 0.991936 + j0.002419$ y $\mathbf{C} = \mathbf{I}_1/\mathbf{V}_2 = -0.000406 + j0.334645$ mS; con el puerto 2 en cortocircuito (una fuente de 0 V) da $\mathbf{B} = 14.4001 + j48.0001\,\Omega$ y $\mathbf{D} = \mathbf{A}$.
La diferencia relativa máxima con la fórmula es $2.5 \times 10^{-6}$, la precisión de seis cifras con que imprime ngspice.

*Interpretación.*
Los parámetros *ABCD* hacen en una línea lo que la ley de Ohm hace en un resistor: con el estado de un extremo dan el del otro, sin plantear ningún nodo.
El efecto Ferranti es una consecuencia de topología: una línea larga que queda abierta en un extremo, por una maniobra o por un disparo, eleva la tensión de ese extremo, y por eso las líneas largas se compensan con reactores en derivación, que absorben ese exceso de reactivo (capítulo 9).
En la optimización de topología, abrir una línea poco cargada para controlar tensiones altas es una maniobra habitual por esta razón: una línea con poca carga genera más reactivo del que consume.

*Libro: sección 19.5, ecuaciones (19.22)–(19.30), figuras 19.31–19.36, ejemplos 19.8 y 19.9, pp. 863–867; el modelo π de la línea y su efecto Ferranti no están en el libro.*

## 19.6 Relaciones entre parámetros

### Dos maneras de convertir

Los seis conjuntos relacionan las mismas cuatro variables, así que de uno se pasa a cualquier otro con álgebra.
Hay dos mecanismos, y el libro muestra uno de cada uno.

**Invertir.** Si dos conjuntos tienen las variables dependientes e independientes intercambiadas, uno es la inversa del otro: $[\mathbf{y}] = [\mathbf{z}]^{-1}$ (19.34) y $[\mathbf{g}] = [\mathbf{h}]^{-1}$ (19.42).
Con $\Delta_z = \mathbf{z}_{11}\mathbf{z}_{22} - \mathbf{z}_{12}\mathbf{z}_{21}$, la inversa de 2 × 2 da

$$
\mathbf{y}_{11} = \frac{\mathbf{z}_{22}}{\Delta_z},
\qquad
\mathbf{y}_{12} = -\frac{\mathbf{z}_{12}}{\Delta_z},
\qquad
\mathbf{y}_{21} = -\frac{\mathbf{z}_{21}}{\Delta_z},
\qquad
\mathbf{y}_{22} = \frac{\mathbf{z}_{11}}{\Delta_z}
\tag{19.36}
$$

**Despejar y sustituir.** Si las variables están mezcladas de otra manera, se despeja de una ecuación la variable que cambia de lado y se la reemplaza en la otra.
Para pasar de $z$ a $h$, hay que llevar $\mathbf{I}_2$ al lado de las variables dependientes y $\mathbf{V}_2$ al de las independientes.
La segunda ecuación de (19.1) da

$$
\mathbf{I}_2 = -\frac{\mathbf{z}_{21}}{\mathbf{z}_{22}}\,\mathbf{I}_1 + \frac{1}{\mathbf{z}_{22}}\,\mathbf{V}_2
\tag{19.38}
$$

que ya es la segunda ecuación de (19.14), y al sustituirla en la primera,

$$
\mathbf{V}_1 = \mathbf{z}_{11}\mathbf{I}_1 + \mathbf{z}_{12}\left(-\frac{\mathbf{z}_{21}}{\mathbf{z}_{22}}\,\mathbf{I}_1 + \frac{1}{\mathbf{z}_{22}}\,\mathbf{V}_2\right)
= \frac{\mathbf{z}_{11}\mathbf{z}_{22} - \mathbf{z}_{12}\mathbf{z}_{21}}{\mathbf{z}_{22}}\,\mathbf{I}_1 + \frac{\mathbf{z}_{12}}{\mathbf{z}_{22}}\,\mathbf{V}_2
\tag{19.39}
$$

Comparando los coeficientes con (19.14),

$$
\mathbf{h}_{11} = \frac{\Delta_z}{\mathbf{z}_{22}},
\qquad
\mathbf{h}_{12} = \frac{\mathbf{z}_{12}}{\mathbf{z}_{22}},
\qquad
\mathbf{h}_{21} = -\frac{\mathbf{z}_{21}}{\mathbf{z}_{22}},
\qquad
\mathbf{h}_{22} = \frac{1}{\mathbf{z}_{22}}
\tag{19.41}
$$

El divisor común es $\mathbf{z}_{22}$, el coeficiente de la variable que se despejó: si $\mathbf{z}_{22} = 0$, la segunda ecuación no contiene $\mathbf{I}_2$ y los parámetros $h$ no existen.
El mismo mecanismo da cualquier otra conversión.
Para los parámetros de transmisión se despeja $\mathbf{I}_1$ de la segunda ecuación de (19.1), $\mathbf{I}_1 = (1/\mathbf{z}_{21})\,\mathbf{V}_2 - (\mathbf{z}_{22}/\mathbf{z}_{21})\,\mathbf{I}_2$, que es la segunda de (19.22) con $\mathbf{C} = 1/\mathbf{z}_{21}$ y $\mathbf{D} = \mathbf{z}_{22}/\mathbf{z}_{21}$; al sustituirla en la primera resultan $\mathbf{A} = \mathbf{z}_{11}/\mathbf{z}_{21}$ y $\mathbf{B} = \Delta_z/\mathbf{z}_{21}$.

La tabla 19.1 del libro (p. 869) reúne las treinta conversiones; se lee buscando la fila del conjunto que se quiere y la columna del que se conoce.
Las que más se usan en redes de potencia son las que entran y salen de los parámetros de transmisión:

| Se quiere | Desde $[\mathbf{T}]$ | Hacia $[\mathbf{T}]$ |
|:--|:--|:--|
| $z$ | $\mathbf{z}_{11} = \mathbf{A}/\mathbf{C}$, $\mathbf{z}_{12} = \Delta_T/\mathbf{C}$, $\mathbf{z}_{21} = 1/\mathbf{C}$, $\mathbf{z}_{22} = \mathbf{D}/\mathbf{C}$ | $\mathbf{A} = \mathbf{z}_{11}/\mathbf{z}_{21}$, $\mathbf{B} = \Delta_z/\mathbf{z}_{21}$, $\mathbf{C} = 1/\mathbf{z}_{21}$, $\mathbf{D} = \mathbf{z}_{22}/\mathbf{z}_{21}$ |
| $y$ | $\mathbf{y}_{11} = \mathbf{D}/\mathbf{B}$, $\mathbf{y}_{12} = -\Delta_T/\mathbf{B}$, $\mathbf{y}_{21} = -1/\mathbf{B}$, $\mathbf{y}_{22} = \mathbf{A}/\mathbf{B}$ | $\mathbf{A} = -\mathbf{y}_{22}/\mathbf{y}_{21}$, $\mathbf{B} = -1/\mathbf{y}_{21}$, $\mathbf{C} = -\Delta_y/\mathbf{y}_{21}$, $\mathbf{D} = -\mathbf{y}_{11}/\mathbf{y}_{21}$ |
| $h$ | $\mathbf{h}_{11} = \mathbf{B}/\mathbf{D}$, $\mathbf{h}_{12} = \Delta_T/\mathbf{D}$, $\mathbf{h}_{21} = -1/\mathbf{D}$, $\mathbf{h}_{22} = \mathbf{C}/\mathbf{D}$ | $\mathbf{A} = -\Delta_h/\mathbf{h}_{21}$, $\mathbf{B} = -\mathbf{h}_{11}/\mathbf{h}_{21}$, $\mathbf{C} = -\mathbf{h}_{22}/\mathbf{h}_{21}$, $\mathbf{D} = -1/\mathbf{h}_{21}$ |

con $\Delta_T = \mathbf{A}\mathbf{D} - \mathbf{B}\mathbf{C}$, $\Delta_y = \mathbf{y}_{11}\mathbf{y}_{22} - \mathbf{y}_{12}\mathbf{y}_{21}$ y $\Delta_h = \mathbf{h}_{11}\mathbf{h}_{22} - \mathbf{h}_{12}\mathbf{h}_{21}$.

Las treinta fórmulas de la tabla 19.1 se comprobaron con un script de NumPy: partiendo de matrices $[\mathbf{z}]$ complejas al azar y no recíprocas, cada conjunto se obtuvo despejando las variables de la red, y cada fórmula de la tabla, leída en un recorte de la página a 400 ppp, se comparó con ese resultado.
Veintinueve coinciden con una diferencia relativa del orden de $10^{-15}$, el redondeo de la doble precisión; la que da $\mathbf{g}_{22}$ a partir de los parámetros $t$ tiene el signo cambiado.

!!! warning "Errata del libro"
    Tabla 19.1, p. 869, fila de $\mathbf{g}_{22}$ y columna de los parámetros $t$, dice $-\mathbf{b}/\mathbf{d}$; debe decir $\mathbf{b}/\mathbf{d}$, porque al despejar $\mathbf{I}_1$ de la segunda ecuación de (19.26) y reemplazarla en la primera queda $\mathbf{V}_2 = (\Delta_t/\mathbf{d})\mathbf{V}_1 + (\mathbf{b}/\mathbf{d})\mathbf{I}_2$.

En una red de resistores, $\mathbf{b}$ y $\mathbf{d}$ son positivos y $\mathbf{g}_{22}$ es una impedancia de salida, así que el signo menos de la tabla daría una resistencia negativa.

### Cuándo existe cada conjunto

Cada fórmula tiene un divisor, y el conjunto existe sólo si ese divisor no es cero.
Leído desde $[\mathbf{T}]$: los parámetros $z$ necesitan $\mathbf{C} \ne 0$, los $y$ necesitan $\mathbf{B} \ne 0$, los $h$ necesitan $\mathbf{D} \ne 0$ y los $g$, $\mathbf{A} \ne 0$.
De ahí se deducen los casos de la sección 19.5: la impedancia serie ($\mathbf{C} = 0$) no tiene $z$, la derivación ($\mathbf{B} = 0$) no tiene $y$.
Los parámetros de transmisión, por su parte, existen siempre que haya transferencia de un puerto al otro ($\mathbf{z}_{21} \ne 0$ o $\mathbf{y}_{21} \ne 0$).

La reciprocidad se escribe distinto en cada conjunto, pero es la misma propiedad:

| | $z$ | $y$ | $h$ | $g$ | $T$ | $t$ |
|:--|:--|:--|:--|:--|:--|:--|
| Recíproca | $\mathbf{z}_{12} = \mathbf{z}_{21}$ | $\mathbf{y}_{12} = \mathbf{y}_{21}$ | $\mathbf{h}_{12} = -\mathbf{h}_{21}$ | $\mathbf{g}_{12} = -\mathbf{g}_{21}$ | $\Delta_T = 1$ | $\Delta_t = 1$ |

### Ejemplo 19.10 del libro: de $[\mathbf{T}]$ a $[\mathbf{z}]$ y $[\mathbf{g}]$

Se conocen los parámetros de transmisión de una red, $\mathbf{A} = 10$, $\mathbf{B} = 1.5\,\Omega$, $\mathbf{C} = 2$ S y $\mathbf{D} = 4$, y se piden sus parámetros $z$ y $g$ (p. 870).
El ejemplo no tiene circuito: la red se conoce sólo por su matriz.

*Planteo.*
Se usa la columna $T$ de la tabla 19.1, en las filas $z$ y $g$.
Todas las fórmulas de esa columna usan el determinante $\Delta_T$, que se calcula primero.
Los divisores son $\mathbf{C}$ para los parámetros $z$ y $\mathbf{A}$ para los $g$; ninguno de los dos es nulo, de modo que los dos conjuntos existen.

*Ecuaciones.*

$$
\Delta_T = \mathbf{A}\mathbf{D} - \mathbf{B}\mathbf{C} = 10 \cdot 4 - 1.5 \cdot 2 = 37
$$

$$
[\mathbf{z}] = \begin{bmatrix} \mathbf{A}/\mathbf{C} & \Delta_T/\mathbf{C} \\ 1/\mathbf{C} & \mathbf{D}/\mathbf{C} \end{bmatrix},
\qquad
[\mathbf{g}] = \begin{bmatrix} \mathbf{C}/\mathbf{A} & -\Delta_T/\mathbf{A} \\ 1/\mathbf{A} & \mathbf{B}/\mathbf{A} \end{bmatrix}
$$

*Solución.*

$$
[\mathbf{z}] = \begin{bmatrix} 10/2 & 37/2 \\ 1/2 & 4/2 \end{bmatrix} = \begin{bmatrix} 5 & 18.5 \\ 0.5 & 2 \end{bmatrix}\Omega,
\qquad
[\mathbf{g}] = \begin{bmatrix} 2/10 & -37/10 \\ 1/10 & 1.5/10 \end{bmatrix} = \begin{bmatrix} 0.2\,\text{S} & -3.7 \\ 0.1 & 0.15\,\Omega \end{bmatrix}
$$

Como $\Delta_T \ne 1$, la red no es recíproca, y se ve en $\mathbf{z}_{12} = 18.5 \ne \mathbf{z}_{21} = 0.5$ y en $\mathbf{g}_{12} = -3.7 \ne -\mathbf{g}_{21} = -0.1$.
En los dos casos, el cociente de los elementos fuera de la diagonal vale $\Delta_T = 37$ en valor absoluto.

*Verificación.*
Por otro camino, sin la tabla.
Los parámetros $z$ se obtienen de (19.22) con los dos ensayos en circuito abierto, como en la sección 19.5: con $\mathbf{I}_2 = 0$, $\mathbf{V}_1 = 10\,\mathbf{V}_2$ e $\mathbf{I}_1 = 2\,\mathbf{V}_2$, de donde $\mathbf{z}_{11} = 10/2 = 5\,\Omega$ y $\mathbf{z}_{21} = 1/2 = 0.5\,\Omega$; con $\mathbf{I}_1 = 0$, $2\mathbf{V}_2 = 4\mathbf{I}_2$ da $\mathbf{z}_{22} = 2\,\Omega$, y $\mathbf{V}_1 = 10 \cdot 2\,\mathbf{I}_2 - 1.5\,\mathbf{I}_2$ da $\mathbf{z}_{12} = 18.5\,\Omega$.
Los parámetros $g$ se recalculan desde esos $z$ con la fila $g$ y la columna $z$ de la tabla: $\Delta_z = 5 \cdot 2 - 18.5 \cdot 0.5 = 0.75\,\Omega^2$, y $\mathbf{g}_{11} = 1/5 = 0.2$ S, $\mathbf{g}_{12} = -18.5/5 = -3.7$, $\mathbf{g}_{21} = 0.5/5 = 0.1$ y $\mathbf{g}_{22} = 0.75/5 = 0.15\,\Omega$.
Pasando de $[\mathbf{T}]$ a cada uno de los otros cinco conjuntos y de vuelta a $[\mathbf{T}]$, la diferencia es menor que $10^{-15}$.

??? example "Código del ejemplo 19.10"

    === "Python"

        ```python title="ejemplo_19_10.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_10.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_10.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_10.m"
        ```

En el problema de práctica 19.10, $[\mathbf{z}] = [6,\ 4;\ 4,\ 6]\,\Omega$ tiene $\Delta_z = 20$, y da $[\mathbf{y}] = [0.3,\ -0.2;\ -0.2,\ 0.3]$ S y $[\mathbf{T}] = [1.5,\ 5\,\Omega;\ 0.25\,\text{S},\ 1.5]$, con $\Delta_T = 2.25 - 1.25 = 1$.

### Ejemplo 19.11 del libro: un amplificador con parámetros $y$ y sin parámetros $z$

Se piden los parámetros $y$ del amplificador no inversor de la figura 19.37, y mostrar que no tiene parámetros $z$ (pp. 870–871).

![Figura 19.37: amplificador operacional no inversor visto como red de dos puertos. El puerto 1 (V1, con la corriente I1 que entra) va a la entrada +; la salida del amplificador pasa por un resistor R3 hasta el puerto 2 (V2, con I2 que entra); la entrada − se une a la salida por R2 y a tierra por R1, y por ambos circula la corriente Io hacia abajo. La línea inferior común está a tierra.](img/cap19/fig-19-37.png)

*Planteo.*
No hacen falta los ensayos en cortocircuito: basta escribir cada corriente de puerto en función de las dos tensiones y comparar con (19.8).
Se usan las dos propiedades del amplificador operacional ideal (capítulo 5): no entra corriente por sus entradas, y la entrada inversora está a la misma tensión que la no inversora, es decir, a $\mathbf{V}_1$.

*Ecuaciones.*
El puerto 1 llega sólo a la entrada no inversora, así que

$$
\mathbf{I}_1 = 0 = 0\,\mathbf{V}_1 + 0\,\mathbf{V}_2
$$

En $R_1$ hay una tensión $\mathbf{V}_1$, de modo que por $R_1$, y por $R_2$, que está en serie con él porque la entrada inversora no toma corriente, circula $\mathbf{I}_o = \mathbf{V}_1/R_1$.
La salida del amplificador está entonces a $\mathbf{I}_o(R_1 + R_2)$, y el puerto 2, separado de ella por $R_3$, a

$$
\mathbf{V}_2 = R_3\,\mathbf{I}_2 + \frac{R_1 + R_2}{R_1}\,\mathbf{V}_1
\quad\Longrightarrow\quad
\mathbf{I}_2 = -\frac{R_1 + R_2}{R_1R_3}\,\mathbf{V}_1 + \frac{1}{R_3}\,\mathbf{V}_2
$$

*Solución.*

$$
[\mathbf{y}] =
\begin{bmatrix} 0 & 0 \\ -\dfrac{R_1 + R_2}{R_1R_3} & \dfrac{1}{R_3} \end{bmatrix},
\qquad
\Delta_y = 0 \cdot \frac{1}{R_3} - 0 \cdot \mathbf{y}_{21} = 0
$$

Como $\Delta_y = 0$, $[\mathbf{y}]$ no se puede invertir y, por (19.34), la red no tiene parámetros $z$.
La razón física es la primera fila: la corriente $\mathbf{I}_1$ es nula para cualquier par de tensiones, de modo que no puede ser una variable independiente, y con una fuente de corriente en el puerto 1 el circuito no tiene solución.
Tampoco es recíproca ($\mathbf{y}_{12} = 0 \ne \mathbf{y}_{21}$): el amplificador transfiere de la entrada a la salida y no al revés.

*Verificación.*
Con la salida abierta ($\mathbf{I}_2 = 0$), la segunda ecuación de (19.8) da $\mathbf{V}_2/\mathbf{V}_1 = -\mathbf{y}_{21}/\mathbf{y}_{22} = (R_1 + R_2)/R_1 = 1 + R_2/R_1$, la ganancia del amplificador no inversor del capítulo 5; $R_3$ no interviene porque no conduce.
Con $\mathbf{V}_1 = 0$, la salida del amplificador queda a 0 V y el puerto 2 ve sólo $R_3$: $\mathbf{y}_{22} = 1/R_3$.
Con $R_1 = 1\,\text{k}\Omega$, $R_2 = 2\,\text{k}\Omega$ y $R_3 = 3\,\text{k}\Omega$ (datos supuestos, los de la caja de código, porque el libro resuelve el ejemplo sólo con símbolos), $\mathbf{y}_{21} = -1$ mS, $\mathbf{y}_{22} = 0.333$ mS y la ganancia en vacío es 3.

El problema de práctica 19.11 es el caso dual: tiene $z$ pero no $y$.

??? example "Código del ejemplo 19.11"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_11.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_11.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_11.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_11.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_11.m"
        ```

### Más allá del libro: la reducción de Kron

El mecanismo de «despejar y sustituir» se extiende a una red de $n$ puertos cuando en algunos de ellos la corriente es nula.
En una red de potencia, son las barras **sin inyección**: barras de paso, o barras cuya carga se modela como una admitancia constante y ya está incluida en $\mathbf{Y}_{\text{bus}}$.
Si las barras se separan en las que se conservan ($A$) y las que se eliminan ($B$), con $\mathbf{I}_B = \mathbf{0}$,

$$
\begin{bmatrix} \mathbf{I}_A \\ \mathbf{0} \end{bmatrix}
=
\begin{bmatrix} \mathbf{Y}_{AA} & \mathbf{Y}_{AB} \\ \mathbf{Y}_{BA} & \mathbf{Y}_{BB} \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
$$

La segunda fila da $\mathbf{V}_B = -\mathbf{Y}_{BB}^{-1}\mathbf{Y}_{BA}\mathbf{V}_A$, y al sustituirla en la primera,

$$
\mathbf{I}_A = \mathbf{Y}_{\text{red}}\,\mathbf{V}_A,
\qquad
\mathbf{Y}_{\text{red}} = \mathbf{Y}_{AA} - \mathbf{Y}_{AB}\,\mathbf{Y}_{BB}^{-1}\,\mathbf{Y}_{BA}
$$

$\mathbf{Y}_{\text{red}}$ son los parámetros $y$ de la red vista sólo desde las barras de $A$, con las de $B$ dentro de la caja negra.
Es la eliminación de Gauss de las variables de $B$, y en álgebra lineal se llama complemento de Schur.
Dos propiedades son útiles.
Si $\mathbf{Y}_{\text{bus}}$ es simétrica, $\mathbf{Y}_{\text{red}}$ también lo es: la red reducida sigue siendo recíproca.
Además, $\mathbf{Y}_{\text{red}}^{-1}$ es el bloque $AA$ de $\mathbf{Z}_{\text{bus}}$: en parámetros $z$, eliminar barras sin inyección equivale a borrar sus filas y columnas, porque con corriente nula en esas barras sus columnas no aportan.

### Ejemplo: reducción de Kron de la barra de carga

Ejemplo original, con la red de tres barras del capítulo 10 y su $\mathbf{Y}_{\text{bus}}$ de la sección 19.3 (datos supuestos, valores de pico).
En la barra 2 sólo hay la carga y el banco, que ya están en la matriz como admitancias, así que su inyección es nula.

- a) Eliminar la barra 2 y obtener los parámetros $y$ de la red de dos puertos vista desde las barras 1 y 3.
- b) Comprobar que, con las inyecciones de las fuentes, la red reducida da las mismas tensiones en las barras 1 y 3, y recuperar la de la barra 2.
- c) Dibujar el equivalente π e interpretar sus ramas.

*a) La reducción.*
Con $A = \{1, 3\}$ y $B = \{2\}$, $\mathbf{Y}_{BB}$ es el número $\mathbf{Y}_{22} = 26.9495 - j74.9174$ mS, y la fórmula queda elemento por elemento:

$$
(\mathbf{Y}_{\text{red}})_{ij} = \mathbf{Y}_{ij} - \frac{\mathbf{Y}_{i2}\,\mathbf{Y}_{2j}}{\mathbf{Y}_{22}},
\qquad i, j \in \{1, 3\}
$$

$$
\mathbf{Y}_{\text{red}} =
\begin{bmatrix}
11.686 - j76.846 & -9.972 + j36.612 \\
-9.972 + j36.612 & 12.715 - j161.986
\end{bmatrix}\text{mS}
$$

Calculada con los cuatro decimales de la matriz de la sección 19.3, se publica con tres, que son los que se reproducen desde esos datos.
La matriz sigue siendo simétrica.
El elemento fuera de la diagonal pasó de $-5.7339 + j19.1131$ mS (sólo la línea 1-3) a $-9.972 + j36.612$ mS: las barras 1 y 3 ahora están unidas también por el camino que pasaba por la barra 2.

*b) Tensiones.*
Resolviendo $\mathbf{Y}_{\text{red}}\,(\mathbf{V}_1, \mathbf{V}_3) = (4480\angle{-84^\circ},\ 13\,500\angle{-90^\circ})$ A se obtienen $\mathbf{V}_1 = 110.02\angle 1.50^\circ$ kV y $\mathbf{V}_3 = 107.94\angle{-0.56^\circ}$ kV, las mismas que con la red completa.
La barra eliminada se recupera con la fila que se usó para eliminarla, $\mathbf{V}_2 = -(\mathbf{Y}_{21}\mathbf{V}_1 + \mathbf{Y}_{23}\mathbf{V}_3)/\mathbf{Y}_{22} = 106.27\angle{-2.84^\circ}$ kV.

*c) Equivalente π.*
Con la figura 19.13a), la admitancia de la rama serie es $-(\mathbf{Y}_{\text{red}})_{13}$ y las de las ramas a tierra son las sumas de cada fila:

| Rama | Admitancia | Lo que representa |
|:--|:--|:--|
| Serie, entre 1 y 3 | $9.972 - j36.612$ mS, o $6.93 + j25.43\,\Omega$ | una «línea equivalente» 1-3 |
| De 1 a tierra | $1.714 - j40.234$ mS | el generador ($-j40$ mS) más $1.714 - j0.234$ mS |
| De 3 a tierra | $2.743 - j125.374$ mS | la red externa ($-j125$ mS) más $2.743 - j0.374$ mS |

![Esquema propio: el equivalente π de la red reducida. Entre la barra 1 y la barra 3, una rama serie de 6.93 Ω y j25.43 Ω (la línea equivalente 1-3); de la barra 1 a tierra, una admitancia de 1.714 − j40.234 mS, y de la barra 3 a tierra, una de 2.743 − j125.374 mS. En los bornes, el puerto 1 (V1, I1 que entra) y el puerto de la barra 3 (V3, I3 que entra). Al pie: barra 2 eliminada, valores de pico, datos supuestos.](img/cap19/esquema-kron-pi.png)

La línea equivalente se parece al paralelo de los dos caminos entre 1 y 3, la línea directa y la serie 1-2-3, que valdría $7.49 + j24.96\,\Omega$; la diferencia, y las dos pequeñas admitancias que aparecen en los extremos, son la carga y el banco de la barra 2, que la reducción reparte entre las barras que quedan.

*Verificación.*
Con NumPy, en doble precisión, $\mathbf{Y}_{\text{red}}^{-1}$ coincide con el bloque de las barras 1 y 3 de $\mathbf{Z}_{\text{bus}}$ con una diferencia de $2 \times 10^{-15}\,\Omega$.
Pasada a parámetros de transmisión, la red reducida tiene $\Delta_T = 1$: sigue siendo recíproca.
En ngspice se midieron los parámetros $y$ de la red de dos puertos directamente, con la barra 2 libre y con la definición (19.10): 1 V en la barra 1 y la barra 3 (el puerto 2) en cortocircuito da $\mathbf{y}_{11} = 11.6862 - j76.8461$ mS e $\mathbf{y}_{21} = -9.9718 + j36.6120$ mS; al revés, $\mathbf{y}_{22} = 12.7149 - j161.9865$ mS, que es el $(3, 3)$ de la reducida.

*Interpretación.*
La reducción de Kron es la forma de construir un **equivalente** de una parte de la red: los estudios de una zona reemplazan el resto del sistema por una red pequeña vista desde las barras de frontera, y esa red es el $\mathbf{Y}_{\text{red}}$ de las barras que se conservan.
Tiene dos costos.
La matriz reducida es más densa que la original (aquí, la rama equivalente 1-3 mezcla dos caminos), y en una red grande eliminar barras llena la matriz de elementos no nulos.
Además, el equivalente vale para el estado de las barras eliminadas: si la carga de la barra 2 cambia, o si se abre una línea interna, hay que volver a reducir.
Por eso un optimizador de topología trabaja con la red completa y dispersa, y reserva la reducción para las zonas que no se modifican.

*Libro: sección 19.6, ecuaciones (19.31)–(19.43), tabla 19.1, figuras 19.37 y 19.38, ejemplos 19.10 y 19.11, pp. 868–871; la reducción de Kron no está en el libro.*

## 19.7 Interconexión de redes

Una red grande se puede considerar como bloques de dos puertos conectados entre sí, y hay tres maneras de conectarlos en las que el resultado se calcula con una sola operación entre matrices.
Cada una tiene su conjunto de parámetros preferido.

### En serie: se suman los parámetros $z$

Dos redes están **en serie** cuando las atraviesa la misma corriente en cada puerto y sus tensiones se suman (figura 19.39): $\mathbf{I}_1 = \mathbf{I}_{1a} = \mathbf{I}_{1b}$, $\mathbf{I}_2 = \mathbf{I}_{2a} = \mathbf{I}_{2b}$, $\mathbf{V}_1 = \mathbf{V}_{1a} + \mathbf{V}_{1b}$ y lo mismo en el puerto 2.
Sumando las ecuaciones (19.1) de las dos redes, (19.44) y (19.45), con las corrientes comunes como factor,

$$
\mathbf{V}_1 = \mathbf{V}_{1a} + \mathbf{V}_{1b} = (\mathbf{z}_{11a} + \mathbf{z}_{11b})\,\mathbf{I}_1 + (\mathbf{z}_{12a} + \mathbf{z}_{12b})\,\mathbf{I}_2
\tag{19.47}
$$

y lo mismo para $\mathbf{V}_2$, con los elementos de la segunda fila.
Cada coeficiente es la suma de los dos parámetros correspondientes:

$$
[\mathbf{z}] = [\mathbf{z}_a] + [\mathbf{z}_b]
\tag{19.49}
$$

La regla es la de las impedancias en serie, aplicada a matrices, y vale para cualquier número de redes.
Un elemento único conectado entre los bornes inferiores de una red y la línea común es el caso más simple: lo recorre $\mathbf{I}_1 + \mathbf{I}_2$, y su matriz tiene los cuatro elementos iguales a su impedancia (ejemplo 19.12).
Si las redes vienen dadas con otros parámetros, por ejemplo $h$, se convierten a $z$ con la tabla 19.1, se suman y se vuelve a convertir.

![Figura 19.39: dos redes Na y Nb, una encima de la otra. La corriente I1 entra por el borne superior de Na en el puerto 1, recorre Na, pasa del borne inferior de Na al superior de Nb y vuelve por el borne inferior de Nb; lo mismo en el puerto 2 con I2. La tensión V1 del conjunto es V1a + V1b, y V2 es V2a + V2b.](img/cap19/fig-19-39.png)

### En paralelo: se suman los parámetros $y$

Dos redes están **en paralelo** cuando tienen las mismas tensiones en cada puerto y sus corrientes se suman (figura 19.40): $\mathbf{V}_1 = \mathbf{V}_{1a} = \mathbf{V}_{1b}$, $\mathbf{V}_2 = \mathbf{V}_{2a} = \mathbf{V}_{2b}$, $\mathbf{I}_1 = \mathbf{I}_{1a} + \mathbf{I}_{1b}$ e $\mathbf{I}_2 = \mathbf{I}_{2a} + \mathbf{I}_{2b}$.
Sumando las ecuaciones (19.8) de las dos redes, (19.50) y (19.51), con las tensiones comunes como factor,

$$
\mathbf{I}_1 = \mathbf{I}_{1a} + \mathbf{I}_{1b} = (\mathbf{y}_{11a} + \mathbf{y}_{11b})\,\mathbf{V}_1 + (\mathbf{y}_{12a} + \mathbf{y}_{12b})\,\mathbf{V}_2
\tag{19.53}
$$

y lo mismo para $\mathbf{I}_2$:

$$
[\mathbf{y}] = [\mathbf{y}_a] + [\mathbf{y}_b]
\tag{19.55}
$$

Es la regla de las admitancias en paralelo, aplicada a matrices, y es el dual exacto de la conexión en serie: se intercambian los papeles de las tensiones y las corrientes.

![Figura 19.40: dos redes Na y Nb con sus puertos 1 unidos borne a borne y sus puertos 2 también; la corriente I1 del conjunto se reparte en I1a e I1b, I2 en I2a e I2b, y las tensiones V1 y V2 son las mismas para las dos redes.](img/cap19/fig-19-40.png)

!!! warning "Errata del libro"
    (19.51), p. 872, dice $\mathbf{I}_{2a} = \mathbf{y}_{21b}\mathbf{V}_{1b} + \mathbf{y}_{22b}\mathbf{V}_{2b}$; debe decir $\mathbf{I}_{2b}$, porque es la segunda ecuación de la red $N_b$, cuyos parámetros y tensiones lleva el lado derecho, y la red $N_a$ ya tiene su $\mathbf{I}_{2a}$ en (19.50).

### En cascada: se multiplican las matrices de transmisión

En la conexión **en cascada**, lo que sale de la primera red entra directamente en la segunda (figura 19.41): $\mathbf{V}_{2a} = \mathbf{V}_{1b}$ y $-\mathbf{I}_{2a} = \mathbf{I}_{1b}$.
Por el signo de $-\mathbf{I}_2$ en la definición de los parámetros de transmisión, el vector de salida de $N_a$ es el de entrada de $N_b$, y las ecuaciones (19.23) de las dos redes se encadenan:

$$
\begin{bmatrix} \mathbf{V}_1 \\ \mathbf{I}_1 \end{bmatrix}
= [\mathbf{T}_a]\begin{bmatrix} \mathbf{V}_{2a} \\ -\mathbf{I}_{2a} \end{bmatrix}
= [\mathbf{T}_a]\begin{bmatrix} \mathbf{V}_{1b} \\ \mathbf{I}_{1b} \end{bmatrix}
= [\mathbf{T}_a]\,[\mathbf{T}_b]\begin{bmatrix} \mathbf{V}_2 \\ -\mathbf{I}_2 \end{bmatrix}
\tag{19.59}
$$

$$
[\mathbf{T}] = [\mathbf{T}_a]\,[\mathbf{T}_b]
\tag{19.61}
$$

Con la corriente $\mathbf{I}_2$ entrante en la definición, el paso del medio necesitaría un cambio de signo en cada unión; ésa es la razón de la convención de la sección 19.5.
Como el determinante de un producto es el producto de los determinantes, la cascada de redes recíprocas ($\Delta_T = 1$ en cada una) es recíproca.

El producto de matrices no conmuta: el orden es el del circuito, de la fuente a la carga.

![Figura 19.41: dos redes en fila, Na a la izquierda y Nb a la derecha. El puerto 1 del conjunto es el de Na (V1, I1); el puerto 2 de Na (V2a, I2a) está unido al puerto 1 de Nb (V1b, I1b), con I2a entrando a Na e I1b entrando a Nb; el puerto 2 del conjunto es el de Nb (V2, I2).](img/cap19/fig-19-41.png)

### Una condición que conviene verificar

Las tres reglas suponen que cada subred se sigue comportando como red de dos puertos después de conectarla: la corriente que entra por un borne de cada puerto sale por el otro borne del mismo puerto.
En la cascada eso se cumple siempre.
En serie y en paralelo, depende de cómo se unan los bornes inferiores: en las figuras del libro, las redes tienen un borne común a sus dos puertos y esos bornes comunes quedan unidos entre sí, y así la condición se cumple; si se conectan redes de cuatro terminales de otra manera, puede aparecer una corriente que entra por un puerto y sale por otro, y la suma de matrices deja de valer.
La solución habitual, en ese caso, es intercalar un transformador ideal 1:1 en un puerto, que impone la condición de puerto sin otro cambio.

### Ejemplo 19.12 del libro: una red $z$ en serie con un resistor común

Se pide la ganancia $\mathbf{V}_2/\mathbf{V}_s$ de la figura 19.42 (p. 874): una red con $\mathbf{z}_{11} = 12\,\Omega$, $\mathbf{z}_{12} = \mathbf{z}_{21} = 8\,\Omega$ y $\mathbf{z}_{22} = 20\,\Omega$, cuyos bornes inferiores llegan a la línea común a través de un resistor de 10 Ω, con una fuente $\mathbf{V}_s$ de 5 Ω en la entrada y una carga de 20 Ω en la salida.

![Figura 19.42: una fuente Vs, con el + arriba, y un resistor de 5 Ω alimentan el puerto 1 de una caja con z11 = 12 Ω, z12 = 8 Ω, z21 = 8 Ω y z22 = 20 Ω; el puerto 2 está cargado con 20 Ω. Los bornes inferiores de los dos puertos de la caja están unidos entre sí y llegan a la línea inferior a través de un resistor de 10 Ω común. I1 entra por el borne superior del puerto 1 e I2 por el del puerto 2; V1 y V2, con el + arriba, se miden entre los bornes superiores y la línea inferior.](img/cap19/fig-19-42.png)

*Planteo.*
La caja ($N_a$) y el resistor de 10 Ω ($N_b$) forman dos redes en serie: en cada puerto las recorre la misma corriente, y $\mathbf{V}_1$ y $\mathbf{V}_2$, medidas hasta la línea inferior, son la suma de la tensión de la caja y la del resistor.
Por el resistor circula $\mathbf{I}_1 + \mathbf{I}_2$, así que aporta $10(\mathbf{I}_1 + \mathbf{I}_2)$ a las dos tensiones: los cuatro elementos de $[\mathbf{z}_b]$ valen 10 Ω.
Con la matriz del conjunto, el problema es el del ejemplo 19.2: dos ecuaciones de la red y una condición en cada puerto.

*Ecuaciones.*

$$
[\mathbf{z}] = [\mathbf{z}_a] + [\mathbf{z}_b]
= \begin{bmatrix} 12 & 8 \\ 8 & 20 \end{bmatrix} + \begin{bmatrix} 10 & 10 \\ 10 & 10 \end{bmatrix}
= \begin{bmatrix} 22 & 18 \\ 18 & 30 \end{bmatrix}\Omega
$$

En la entrada, $\mathbf{V}_1 = \mathbf{V}_s - 5\,\mathbf{I}_1$; en la salida, $\mathbf{V}_2 = -20\,\mathbf{I}_2$, es decir, $\mathbf{I}_2 = -\mathbf{V}_2/20$.
Al reemplazarlas en las dos ecuaciones (19.1),

$$
\mathbf{V}_s = 27\,\mathbf{I}_1 - 0.9\,\mathbf{V}_2,
\qquad
\mathbf{V}_2 = 18\,\mathbf{I}_1 - 1.5\,\mathbf{V}_2
$$

*Solución.*
La segunda da $\mathbf{I}_1 = (2.5/18)\,\mathbf{V}_2$, y con ella la primera queda

$$
\mathbf{V}_s = 27 \cdot \frac{2.5}{18}\,\mathbf{V}_2 - 0.9\,\mathbf{V}_2 = (3.75 - 0.9)\,\mathbf{V}_2 = 2.85\,\mathbf{V}_2
\quad\Longrightarrow\quad
\frac{\mathbf{V}_2}{\mathbf{V}_s} = \frac{1}{2.85} = 0.3509
$$

*Verificación.*
Por otro camino, con la fórmula general de la ganancia de una red $z$ entre una fuente de impedancia $\mathbf{Z}_s$ y una carga $\mathbf{Z}_L$, que se obtiene eliminando las dos corrientes de las mismas cuatro ecuaciones:

$$
\frac{\mathbf{V}_2}{\mathbf{V}_s} = \frac{\mathbf{z}_{21}\mathbf{Z}_L}{(\mathbf{z}_{11} + \mathbf{Z}_s)(\mathbf{z}_{22} + \mathbf{Z}_L) - \mathbf{z}_{12}\mathbf{z}_{21}}
= \frac{18 \cdot 20}{27 \cdot 50 - 18^2} = \frac{360}{1026} = 0.3509
$$

Con $\mathbf{V}_s = 1$ V, las variables son $\mathbf{V}_2 = 0.35088$ V, $\mathbf{I}_2 = -17.544$ mA, $\mathbf{I}_1 = 48.733$ mA y $\mathbf{V}_1 = 1 - 5 \cdot 0.048733 = 0.75634$ V, y la primera ecuación de la red se cumple: $22 \cdot 0.048733 - 18 \cdot 0.017544 = 0.7563$ V.
Sin el resistor común, la misma fórmula con $[\mathbf{z}_a]$ daría $160/616 = 0.2597$: el resistor común aumenta el acoplamiento entre los dos puertos, porque suma 10 Ω a la impedancia de transferencia.

??? example "Código del ejemplo 19.12"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_12.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_12.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_12.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_12.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_12.m"
        ```

En el problema de práctica 19.12, las dos T en serie suman $[\mathbf{z}] = [70 + j25,\ 70;\ 70,\ 70 - j10]\,\Omega$, y con 5 Ω y 40 Ω en los extremos, $\mathbf{V}_2/\mathbf{V}_s = 0.6799\angle{-29.05^\circ}$.

### Ejemplo 19.13 del libro: dos redes π en paralelo

Se piden los parámetros $y$ de la figura 19.44 (p. 875): dos redes π conectadas entre los mismos dos puertos, la de arriba con $j4$ S en la rama serie y 2 S y 3 S a la línea común, y la de abajo con 4 S en la rama serie y $-j2$ S y $-j6$ S a la línea común.

![Figura 19.44: dos redes π conectadas en paralelo entre los mismos dos puertos. La de arriba tiene j4 S en la rama serie y 2 S y 3 S en las ramas a la línea inferior; la de abajo tiene 4 S en la rama serie e inductancias de −j2 S y −j6 S en las ramas a la línea inferior.](img/cap19/fig-19-44.png)

*Planteo.*
Las dos redes comparten las tensiones de los dos puertos y suman sus corrientes: están en paralelo, y se aplica (19.55).
Los elementos ya vienen dados como admitancias, y cada red es una π, de modo que sus parámetros se leen en la figura 19.13a) sin hacer ensayos: $\mathbf{y}_{12} = \mathbf{y}_{21}$ es menos la admitancia serie, y cada elemento de la diagonal es la admitancia a la línea común más la admitancia serie.

*Ecuaciones.*
Para la red de arriba, $N_a$, y la de abajo, $N_b$:

$$
[\mathbf{y}_a] = \begin{bmatrix} 2 + j4 & -j4 \\ -j4 & 3 + j4 \end{bmatrix}\text{S},
\qquad
[\mathbf{y}_b] = \begin{bmatrix} 4 - j2 & -4 \\ -4 & 4 - j6 \end{bmatrix}\text{S}
$$

*Solución.*

$$
[\mathbf{y}] = [\mathbf{y}_a] + [\mathbf{y}_b] = \begin{bmatrix} 6 + j2 & -4 - j4 \\ -4 - j4 & 7 - j2 \end{bmatrix}\text{S}
$$

*Verificación.*
Por otro camino, sin separar las redes.
En el circuito completo, las dos ramas serie quedan en paralelo entre los bornes superiores y equivalen a una sola de $4 + j4$ S; en el puerto 1, las ramas a la línea común suman $2 - j2$ S, y en el puerto 2, $3 - j6$ S.
El conjunto es una sola red π, y la figura 19.13a) da $\mathbf{y}_{12} = -(4 + j4)$ S, $\mathbf{y}_{11} = (2 - j2) + (4 + j4) = 6 + j2$ S e $\mathbf{y}_{22} = (3 - j6) + (4 + j4) = 7 - j2$ S.
Es la formación de $\mathbf{Y}_{\text{bus}}$ por inspección para dos barras unidas por dos líneas en paralelo.

??? example "Código del ejemplo 19.13"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_13.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_13.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_13.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_13.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_13.m"
        ```

En el problema de práctica 19.13, la T de admitancias $-j5$, $1$ y $j5$ S en paralelo con la π de $2$, $-j10$ y $2$ S suma $[27 - j15,\ -25 + j10;\ -25 + j10,\ 27 - j5]$ S.

### Ejemplo 19.14 del libro: dos redes T en cascada

Se piden los parámetros de transmisión de la escalera de la figura 19.46 (p. 876): 4 Ω en serie, 1 Ω en derivación, 8 Ω en serie, 2 Ω en derivación y 6 Ω en serie.

![Figura 19.46: red en escalera entre dos puertos: un resistor de 4 Ω en la rama superior, uno de 1 Ω a la línea inferior, otro de 8 Ω en la rama superior, uno de 2 Ω a la línea inferior y uno de 6 Ω en la rama superior hasta el puerto 2.](img/cap19/fig-19-46.png)

*Planteo.*
El libro divide la escalera en dos redes T (figura 19.47a): $N_a$, con 4 Ω, 1 Ω y 8 Ω, y $N_b$, con 0 Ω, 2 Ω y 6 Ω.
Una T con $R_1$ y $R_3$ en serie y $R_2$ en la rama común (figura 19.47b) tiene

$$
\mathbf{A} = 1 + \frac{R_1}{R_2},
\qquad
\mathbf{B} = R_3 + \frac{R_1(R_2 + R_3)}{R_2},
\qquad
\mathbf{C} = \frac{1}{R_2},
\qquad
\mathbf{D} = 1 + \frac{R_3}{R_2}
$$

que es el producto serie·derivación·serie de la tabla de bloques de la sección 19.5:

$$
\begin{bmatrix} 1 & R_1 \\ 0 & 1 \end{bmatrix}
\begin{bmatrix} 1 & 0 \\ 1/R_2 & 1 \end{bmatrix}
\begin{bmatrix} 1 & R_3 \\ 0 & 1 \end{bmatrix}
=
\begin{bmatrix} 1 + R_1/R_2 & R_1 \\ 1/R_2 & 1 \end{bmatrix}
\begin{bmatrix} 1 & R_3 \\ 0 & 1 \end{bmatrix}
$$

El corte de la escalera no es único: cualquier división en bloques consecutivos da el mismo producto, y la del libro deja a $N_b$ sin resistor serie del lado izquierdo ($R_1 = 0$).

![Figura 19.47: a) la misma escalera cortada por una línea de trazos vertical después del resistor de 8 Ω: a la izquierda la red Na (4 Ω, 1 Ω, 8 Ω), a la derecha la red Nb (2 Ω, 6 Ω). b) Una red T general, con R1 y R3 en la rama superior y R2 de la unión a la línea inferior.](img/cap19/fig-19-47.png)

*Ecuaciones.*
Para $N_a$, con $R_1 = 4\,\Omega$, $R_2 = 1\,\Omega$ y $R_3 = 8\,\Omega$: $\mathbf{A}_a = 1 + 4/1 = 5$, $\mathbf{B}_a = 8 + 4(1 + 8)/1 = 44\,\Omega$, $\mathbf{C}_a = 1/1 = 1$ S y $\mathbf{D}_a = 1 + 8/1 = 9$.
Para $N_b$, con $R_1 = 0$, $R_2 = 2\,\Omega$ y $R_3 = 6\,\Omega$: $\mathbf{A}_b = 1$, $\mathbf{B}_b = 6\,\Omega$, $\mathbf{C}_b = 1/2 = 0.5$ S y $\mathbf{D}_b = 1 + 6/2 = 4$.
El producto se hace fila por columna: $\mathbf{A} = 5 \cdot 1 + 44 \cdot 0.5 = 27$, $\mathbf{B} = 5 \cdot 6 + 44 \cdot 4 = 206\,\Omega$, $\mathbf{C} = 1 \cdot 1 + 9 \cdot 0.5 = 5.5$ S y $\mathbf{D} = 1 \cdot 6 + 9 \cdot 4 = 42$.

*Solución.*

$$
[\mathbf{T}_a] = \begin{bmatrix} 5 & 44\,\Omega \\ 1\,\text{S} & 9 \end{bmatrix},
\qquad
[\mathbf{T}_b] = \begin{bmatrix} 1 & 6\,\Omega \\ 0.5\,\text{S} & 4 \end{bmatrix},
\qquad
[\mathbf{T}] = [\mathbf{T}_a][\mathbf{T}_b] = \begin{bmatrix} 27 & 206\,\Omega \\ 5.5\,\text{S} & 42 \end{bmatrix}
$$

Los tres determinantes valen 1 ($45 - 44$, $4 - 3$ y $1134 - 1133$): las tres redes son recíprocas, como corresponde a una red de resistores.

*Verificación.*
Dos impedancias de entrada se pueden calcular a mano sin matrices.
Con la salida abierta, $\mathbf{A}/\mathbf{C} = 27/5.5 = 4.909\,\Omega$, y la escalera da $4 + 1 \parallel (8 + 2) = 4 + 10/11 = 4.909\,\Omega$.
Con la salida en corto, $\mathbf{B}/\mathbf{D} = 206/42 = 4.905\,\Omega$, y la escalera da $4 + 1 \parallel (8 + 2 \parallel 6) = 4 + 9.5/10.5 = 4.905\,\Omega$.
En ngspice, con un análisis `.op` y 1 V en la entrada, la salida abierta (un resistor de $10^{12}\,\Omega$) da $\mathbf{A} = 27.0000$ y $\mathbf{C} = 5.50001$ S, y la salida en corto, $\mathbf{B} = 206.000\,\Omega$ y $\mathbf{D} = 41.9999$.

*Interpretación.*
Multiplicando en el otro orden, $[\mathbf{T}_b][\mathbf{T}_a] = [11,\ 98;\ 6.5,\ 58]$: también tiene determinante 1, pero describe otra escalera, con los 2 Ω y 6 Ω de $N_b$ primero y $N_a$ después.
No es la misma escalera invertida: en una red recíproca, intercambiar los puertos sólo intercambia $\mathbf{A}$ y $\mathbf{D}$, y la escalera recorrida desde la salida tiene $[42,\ 206;\ 5.5,\ 27]$, como se comprueba multiplicando sus cinco bloques en ese orden.

??? example "Código del ejemplo 19.14"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_14.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_14.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_14.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_14.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_14.m"
        ```

El problema de práctica 19.14 pide lo mismo para la escalera de la figura 19.48, que empieza con una derivación: 20 Ω en derivación, 30 Ω en serie, 50 Ω en derivación, 40 Ω en serie, 20 Ω en derivación y 60 Ω en serie.
El producto de los seis bloques da $[\mathbf{T}] = [6.3,\ 472\,\Omega;\ 0.425\,\text{S},\ 32]$, con determinante $201.6 - 200.6 = 1$, y ngspice da los mismos cuatro números con los dos ensayos.
La respuesta del libro coincide en $\mathbf{C}$ y $\mathbf{D}$ pero no en $\mathbf{A}$ y $\mathbf{B}$, y no se reproduce cambiando un solo resistor de la figura (por cualquier valor entre 0.5 Ω y 5 kΩ) ni permutando los seis valores.

!!! warning "Errata del libro"
    Respuesta del problema de práctica 19.14, p. 877, dice $\mathbf{A} = 29.25$ y $\mathbf{B} = 2200\,\Omega$; debe decir $\mathbf{A} = 6.3$ y $\mathbf{B} = 472\,\Omega$, porque es el producto de los bloques de la figura 19.48, y con los valores impresos la impedancia de entrada en vacío, $\mathbf{A}/\mathbf{C} = 68.8\,\Omega$, superaría a la del resistor de 20 Ω conectado en paralelo con el puerto 1.

### Ejemplo: un transformador y un alimentador en cascada

Ejemplo original, con los datos supuestos del capítulo 13: una subestación reduce de 132 a 13.2 kV con un transformador de 40 MVA y $u_k = 10\,\%$, cuya impedancia serie referida a 132 kV es $\mathbf{Z}_T = 1.960 + j43.52\,\Omega$; de la barra de 13.2 kV sale un alimentador de $\mathbf{Z}_a = 0.4 + j0.8\,\Omega$ que termina en una carga de $\mathbf{Z}_c = 10.4544 + j5.0633\,\Omega$; la barra de 132 kV está a su tensión nominal.
La carga es la del capítulo 13, $11.616\angle 25.84^\circ\,\Omega$, con un decimal más que allí: con $10.454 + j5.063\,\Omega$ la corriente de la carga resultaría 606.48 A y la potencia 11.999 MW, y ya no coincidirían con las de ese capítulo.
Valores eficaces, por fase.

![Esquema propio, por fase: a la izquierda, los bornes de la barra de 132 kV, con la tensión V1 (+ arriba) y la corriente I1 que entra. Un rectángulo de trazos rotulado «transformador, [T_tr]» encierra la impedancia Z_T = 1.960 + j43.52 Ω en serie y un transformador ideal 1 : n con n = 0.1 y los puntos de polaridad arriba. Otro rectángulo, «alimentador, [T_a]», encierra la impedancia Z_a = 0.4 + j0.8 Ω. A la salida, los bornes del puerto 2, con la tensión V2 (+ arriba) y la corriente −I2 que sale hacia la carga Z_c = 10.4544 + j5.0633 Ω. Al pie: datos supuestos del capítulo 13.](img/cap19/esquema-transformador-alimentador.png)

- a) Escribir la matriz de transmisión del transformador y la del conjunto transformador y alimentador.
- b) Calcular la tensión de la carga y las corrientes de los dos niveles, y compararlas con el capítulo 13.
- c) Determinar el efecto de multiplicar las matrices en el orden equivocado.

*a) Las matrices.*
El transformador es su impedancia serie del lado de 132 kV seguida de un transformador ideal con $n = 13.2/132 = 0.1$:

$$
[\mathbf{T}_{\text{tr}}] =
\begin{bmatrix} 1 & \mathbf{Z}_T \\ 0 & 1 \end{bmatrix}
\begin{bmatrix} 10 & 0 \\ 0 & 0.1 \end{bmatrix}
=
\begin{bmatrix} 10 & 0.196 + j4.352\,\Omega \\ 0 & 0.1 \end{bmatrix}
$$

y el conjunto, con el alimentador a continuación,

$$
[\mathbf{T}] = [\mathbf{T}_{\text{tr}}]
\begin{bmatrix} 1 & \mathbf{Z}_a \\ 0 & 1 \end{bmatrix}
=
\begin{bmatrix} 10 & 4.196 + j12.352\,\Omega \\ 0 & 0.1 \end{bmatrix}
$$

$\Delta_T = 10 \cdot 0.1 = 1$.
El cociente $\mathbf{B}/\mathbf{A} = 0.4196 + j1.2352\,\Omega$ es la impedancia serie total referida a 13.2 kV: el alimentador más $\mathbf{Z}_T/100$.
Como $\mathbf{C} = 0$ (no hay ninguna rama en derivación), este conjunto no tiene parámetros $z$; una rama de magnetización en el modelo del transformador le daría un $\mathbf{C}$ pequeño pero no nulo.

*b) La carga.*
Con $\mathbf{V}_1 = 132/\sqrt3 = 76.21\angle 0^\circ$ kV y $\mathbf{V}_2 = -\mathbf{Z}_c\mathbf{I}_2$, la primera fila de (19.22) da

$$
\mathbf{V}_2 = \frac{\mathbf{V}_1}{\mathbf{A} + \mathbf{B}/\mathbf{Z}_c} = 7044.6\angle{-4.24^\circ}\,\text{V}
\quad (12.20\,\text{kV entre fases})
$$

La corriente de la carga es $\mathbf{V}_2/\mathbf{Z}_c = 606.46\angle{-30.08^\circ}$ A, y la segunda fila da la de 132 kV, $\mathbf{I}_1 = \mathbf{D}(-\mathbf{I}_2) = 60.65\angle{-30.08^\circ}$ A: diez veces menor, como impone el transformador ideal.
La potencia que entrega la barra de 132 kV es $3\mathbf{V}_1\mathbf{I}_1^* = 11.998 + j6.950$ MVA, y en bornes de 13.2 kV del transformador, que se obtienen aplicando sólo la matriz del alimentador a la carga, hay 7481.8 V por fase (12.96 kV entre fases).
Son los números del capítulo 13, resueltos allí en por unidad, ahora con dos productos de matrices.

*c) El orden importa.*
Con el producto al revés, $[\mathbf{T}_a][\mathbf{T}_{\text{tr}}]$, la carga quedaría a 12.95 kV: ese cálculo ubica el alimentador del lado de 132 kV, donde su impedancia pesa cien veces menos.

*Verificación.*
En ngspice, a 50 Hz, el transformador ideal se modeló con una fuente de tensión controlada por tensión en el secundario (`E`, ganancia 0.1) y una fuente de corriente controlada por corriente en el primario (`F`, ganancia 0.1, que mide la corriente del secundario con una fuente de 0 V).
Los ensayos en vacío y en cortocircuito, con 1 V en la entrada, dan $\mathbf{A} = 10.0000$, $\mathbf{B} = 4.19600 + j12.3520\,\Omega$, $\mathbf{C} = 10^{-13}$ S (cero numérico) y $\mathbf{D} = 0.100000$.
Con la carga y una fuente de $132\,000/\sqrt3 = 76\,210.24$ V, la tensión de la carga es 7044.63 V con $-4.239^\circ$, la de bornes de 13.2 kV 7481.76 V, y la potencia entregada $11.998 + j6.950$ MVA.

*Interpretación.*
En un modelo de red, cada línea, cada transformador y cada tramo de alimentador es una matriz de 2 × 2 con determinante 1, y un camino radial es su producto.
El transformador con cambiador de tomas se trata igual, con un $n$ que es una variable de control; y un transformador desfasador, con $n$ complejo, es el ejemplo de un bloque no recíproco en una red de potencia.

### Más allá del libro: $\mathbf{Y}_{\text{bus}}$ como conexión en paralelo y la apertura de una línea

En la sección 19.3, $\mathbf{Y}_{\text{bus}}$ se formó sumando los parámetros $y$ de cada rama, $\mathbf{y}_b\mathbf{a}_b\mathbf{a}_b^T$: es la regla (19.55) aplicada a redes de $n$ puertos, porque todas las ramas comparten las tensiones de barra y suman sus corrientes.
La consecuencia para la topología es inmediata.
Abrir la línea entre las barras $k$ y $m$, de admitancia serie $\mathbf{y}$, es restar su término:

$$
\mathbf{Y}' = \mathbf{Y}_{\text{bus}} - \mathbf{y}\,\mathbf{a}\mathbf{a}^T,
\qquad
\mathbf{a} = \mathbf{e}_k - \mathbf{e}_m
$$

La diferencia es una matriz de **rango uno**, y sólo cambia cuatro elementos.
Cerrar una línea es sumar el mismo término.
Si la línea se modela con su π, también se restan sus dos admitancias a tierra, y el cambio, siempre limitado a esos cuatro elementos, pasa a tener rango 2; la idea que sigue se extiende a ese caso (fórmula de Woodbury), pero aquí se usa el modelo de línea corta del capítulo 10.

La inversa de una matriz que cambió en un término de rango uno se obtiene de la anterior sin invertir de nuevo (fórmula de Sherman y Morrison):

$$
\mathbf{Z}' = \mathbf{Z} + \frac{\mathbf{y}\,(\mathbf{Z}\mathbf{a})(\mathbf{a}^T\mathbf{Z})}{1 - \mathbf{y}\,\mathbf{a}^T\mathbf{Z}\mathbf{a}},
\qquad
\mathbf{Z} = \mathbf{Y}_{\text{bus}}^{-1}
$$

Multiplicada por las inyecciones, tiene una lectura de circuito:

$$
\mathbf{V}' = \mathbf{V} + (\mathbf{Z}\mathbf{a})\,\Delta\mathbf{I},
\qquad
\Delta\mathbf{I} = \frac{\mathbf{I}_{km}}{1 - \mathbf{y}\,\mathbf{a}^T\mathbf{Z}\mathbf{a}}
$$

donde $\mathbf{I}_{km} = \mathbf{y}\,\mathbf{a}^T\mathbf{V}$ es la corriente que llevaba la línea antes de abrirla.
Abrir la línea equivale a dejarla en su lugar e inyectar una corriente $\Delta\mathbf{I}$ en la barra $k$ y $-\Delta\mathbf{I}$ en la $m$, del valor necesario para que por ella no circule corriente; el efecto de ese par de inyecciones en todas las barras es la combinación de columnas $\mathbf{Z}\mathbf{a}$.
$\mathbf{a}^T\mathbf{Z}\mathbf{a}$ es la impedancia de Thevenin entre las barras $k$ y $m$ con la línea incluida.
Si el denominador se anula, $\mathbf{Y}'$ es singular ($\det\mathbf{Y}' = \det\mathbf{Y}_{\text{bus}}\,(1 - \mathbf{y}\,\mathbf{a}^T\mathbf{Z}\mathbf{a})$) y la red abierta no tiene solución única; ocurre, por ejemplo, cuando la apertura deja una parte de la red sin ningún camino a tierra.

En un problema de optimización de topología se evalúan muchas aperturas candidatas sobre la misma red, y cada una requiere una actualización de rango uno sobre una factorización que ya existe, no una factorización nueva.

### Ejemplo: abrir la línea 2-3 de la red de tres barras

Ejemplo original, con la red del capítulo 10 (datos supuestos, valores de pico) y la $\mathbf{Y}_{\text{bus}}$ de la sección 19.3.

- a) Escribir el cambio de $\mathbf{Y}_{\text{bus}}$ que produce abrir la línea 2-3, y su rango.
- b) Recalcular las tensiones de barra resolviendo de nuevo.
- c) Obtener las mismas tensiones con la actualización de rango uno, sin resolver otra vez.
- d) Comparar las corrientes de las líneas antes y después.

*a) El cambio.*
Con $\mathbf{y}_{23} = 13.7615 - j45.8716$ mS (el elemento $(2, 3)$ de $\mathbf{Y}_{\text{bus}}$ cambiado de signo) y $\mathbf{a} = (0, 1, -1)$,

$$
\Delta\mathbf{Y} = -\mathbf{y}_{23}\,\mathbf{a}\mathbf{a}^T =
\begin{bmatrix}
0 & 0 & 0 \\
0 & -13.7615 + j45.8716 & 13.7615 - j45.8716 \\
0 & 13.7615 - j45.8716 & -13.7615 + j45.8716
\end{bmatrix}\text{mS}
$$

Las filas 2 y 3 son una la opuesta de la otra, y la primera es nula: el rango es 1.

*b) Resolviendo de nuevo.*
Con las mismas inyecciones, $(\mathbf{Y}_{\text{bus}} + \Delta\mathbf{Y})\,\mathbf{V}' = \mathbf{I}$ da

$$
\mathbf{V}_1' = 108.63\angle 0.07^\circ\,\text{kV},
\qquad
\mathbf{V}_2' = 101.93\angle{-7.65^\circ}\,\text{kV},
\qquad
\mathbf{V}_3' = 108.08\angle 0.02^\circ\,\text{kV}
$$

es decir, 100.8 %, 94.6 % y 100.3 % de la amplitud nominal de fase (107.78 kV).
La tensión de la barra 2 es la misma que el capítulo 10 encontró como tensión de Thevenin con esa línea abierta.

*c) Con la actualización de rango uno.*
Antes de abrir, la línea llevaba $\mathbf{I}_{23} = \mathbf{y}_{23}(\mathbf{V}_2 - \mathbf{V}_3) = 219.67\angle 173.66^\circ$ A, calculada con las tensiones rectangulares de la sección 19.3 (con las polares de dos decimales resultaría 219.21 A).
El vector $\mathbf{Z}\mathbf{a}$, la segunda columna de $\mathbf{Z}_{\text{bus}}$ menos la tercera, vale

$$
\mathbf{Z}\mathbf{a} = (1.1090 + j4.0147,\ 4.7522 + j12.4018,\ 0.0859 - j1.4964)\,\Omega
$$

y su segundo elemento menos el tercero es la impedancia de Thevenin entre las barras 2 y 3, $\mathbf{a}^T\mathbf{Z}\mathbf{a} = Z_{22} + Z_{33} - 2Z_{23} = 4.6663 + j13.8982 = 14.66\angle 71.44^\circ\,\Omega$.
Entonces $\mathbf{y}_{23}\,\mathbf{a}^T\mathbf{Z}\mathbf{a} = 0.70175 - j0.0228$, y

$$
1 - \mathbf{y}_{23}\,\mathbf{a}^T\mathbf{Z}\mathbf{a} = 0.29825 + j0.0228 = 0.29912\angle 4.37^\circ,
\qquad
\Delta\mathbf{I} = \frac{219.67\angle 173.66^\circ}{0.29912\angle 4.37^\circ} = 734.39\angle 169.29^\circ\,\text{A}
$$

El módulo del denominador lleva cinco cifras porque divide: con 0.2991, $\Delta\mathbf{I}$ resultaría 734.44 A.
Los cambios de tensión, calculados sin redondear $\Delta\mathbf{I}$, son

$$
\Delta\mathbf{V} = (\mathbf{Z}\mathbf{a})\,\Delta\mathbf{I} = (3.059\angle{-116.15^\circ},\ 9.754\angle{-121.67^\circ},\ 1.101\angle 82.58^\circ)\,\text{kV}
$$

Sumados a las tensiones de la red completa, dan las de b).
El producto $\mathbf{y}_{23}\,\mathbf{a}^T\mathbf{Z}\mathbf{a} = 0.70\angle{-1.86^\circ}$ compara la impedancia de Thevenin entre las barras 2 y 3 con la de la propia línea: el resto de la red, en paralelo con ella, ofrece entre esas barras un camino de $49.0\angle 67.07^\circ\,\Omega$, 2.35 veces la impedancia de la línea.
La línea es el camino principal, y la corriente que hay que «inyectar» para anularla es 3.34 veces la que llevaba.

*d) Corrientes.*
Las de la red completa se obtienen de las tensiones rectangulares de la sección 19.3 y de las admitancias de $\mathbf{Y}_{\text{bus}}$; las de la red abierta, de las tensiones polares de b).

| Línea | Red completa | Línea 2-3 abierta |
|:--|--:|--:|
| 1-2 | 269.5 A | 469.1 A |
| 1-3 | 88.3 A | 11.1 A |
| 2-3 | 219.7 A | — |
| Carga de la barra 2 | 509.0 A | 488.2 A |

![Gráfica propia, en dos paneles: la red de tres barras como un triángulo, con la barra 1 arriba a la izquierda, la 3 arriba a la derecha y la 2 abajo al centro. A la izquierda, la red completa: barra 1 a 110.02∠1.50° kV (102.1 %), barra 2 a 106.27∠−2.84° kV (98.6 %), barra 3 a 107.94∠−0.56° kV (100.2 %), con 270 A en la línea 1-2, 88 A en la 1-3 y 220 A en la 2-3. A la derecha, con la línea 2-3 abierta y dibujada a trazos: barra 1 a 108.63∠0.07° kV (100.8 %), barra 2 a 101.93∠−7.65° kV (94.6 %), barra 3 a 108.08∠0.02° kV (100.3 %), con 469 A en la línea 1-2 y 11 A en la 1-3. Al pie: datos supuestos del capítulo 10, 132 kV, 50 Hz, por fase, valores de pico, porcentajes de 107.78 kV.](img/cap19/grafica-apertura-linea.png)

*Verificación.*
Con NumPy, en doble precisión y con los datos sin redondear, la fórmula de Sherman y Morrison y la inversa directa de $\mathbf{Y}'$ (`numpy.linalg.inv`) difieren en $1.1 \times 10^{-14}\,\Omega$, y $\mathbf{V} + \Delta\mathbf{V}$ coincide con la solución de b) (`numpy.linalg.solve`) en $5 \times 10^{-11}$ V.
En ngspice, quitando la línea 2-3 de la netlist de la red con las dos fuentes, las tensiones de barra son 108 630 V con $0.068^\circ$, 101 930 V con $-7.653^\circ$ y 108 080 V con $0.021^\circ$.

*Interpretación.*
Toda la carga de la barra 2 pasa a llegar desde el generador por la línea 1-2, que casi duplica su corriente, mientras la línea 1-3 queda casi sin corriente: la red se volvió radial para la barra de carga.
La barra 2 cae al 94.6 %, y su ángulo se separa del resto.
Es el compromiso del capítulo 10 visto desde la matriz: abrir una línea puede servir para bajar una corriente de cortocircuito o un flujo, pero redistribuye todo, y un optimizador tiene que evaluar cada apertura candidata contra los límites de las otras líneas y de las tensiones.
La actualización de rango uno es la que reduce el costo de cálculo de ese recorrido.

*Libro: sección 19.7, ecuaciones (19.44)–(19.61), figuras 19.39–19.48, ejemplos 19.12–19.14, pp. 871–877; la actualización de rango uno no está en el libro.*

## 19.8 Cálculo de los parámetros de dos puertos utilizando PSpice

### El método

Un simulador no entrega directamente los parámetros de dos puertos, pero sí resuelve el circuito con lo que se le conecte en los puertos.
El método del libro es reproducir la definición de cada parámetro: poner una fuente de 1 A o de 1 V en un puerto, para que el parámetro sea directamente la tensión o la corriente que se lee, y abrir o cortocircuitar el otro puerto según lo que pida la definición.
Si la red sólo tiene resistores y fuentes controladas, basta un análisis de cd; si tiene inductores o capacitores, se requiere un análisis de ca de un solo punto, a la frecuencia pedida.

| Conjunto | Primer ensayo | Lo que se lee | Segundo ensayo | Lo que se lee |
|:--|:--|:--|:--|:--|
| $z$ | 1 A en el puerto 1, puerto 2 abierto | $\mathbf{z}_{11} = \mathbf{V}_1$, $\mathbf{z}_{21} = \mathbf{V}_2$ | 1 A en el puerto 2, puerto 1 abierto | $\mathbf{z}_{12} = \mathbf{V}_1$, $\mathbf{z}_{22} = \mathbf{V}_2$ |
| $y$ | 1 V en el puerto 1, puerto 2 en corto | $\mathbf{y}_{11} = \mathbf{I}_1$, $\mathbf{y}_{21} = \mathbf{I}_2$ | 1 V en el puerto 2, puerto 1 en corto | $\mathbf{y}_{12} = \mathbf{I}_1$, $\mathbf{y}_{22} = \mathbf{I}_2$ |
| $h$ | 1 A en el puerto 1, puerto 2 en corto | $\mathbf{h}_{11} = \mathbf{V}_1$, $\mathbf{h}_{21} = \mathbf{I}_2$ | 1 V en el puerto 2, puerto 1 abierto | $\mathbf{h}_{12} = \mathbf{V}_1$, $\mathbf{h}_{22} = \mathbf{I}_2$ |
| $T$ | 1 V en el puerto 1, puerto 2 abierto | $\mathbf{A} = 1/\mathbf{V}_2$, $\mathbf{C} = \mathbf{I}_1/\mathbf{V}_2$ | 1 V en el puerto 1, puerto 2 en corto | $\mathbf{B} = -1/\mathbf{I}_2$, $\mathbf{D} = -\mathbf{I}_1/\mathbf{I}_2$ |

Hay tres detalles prácticos.
Un cortocircuito se hace con una fuente de tensión de 0 V, que además sirve de amperímetro.
Un puerto abierto puede dejar un nodo sin camino de cd a tierra, que el simulador rechaza; se resuelve con un resistor de valor elevado, de $10^{12}\,\Omega$ por ejemplo.
Por último, el signo de la corriente que informa el simulador se debe comprobar siempre: en ngspice, `i(V2)` es la corriente que entra a la fuente `V2` por su borne positivo, es decir, la que **sale** de la red si la fuente está conectada al puerto; y una fuente de corriente `I n+ n-` hace circular su corriente por dentro de ella de `n+` a `n-`, así que para inyectar 1 A en el nodo 1 se escribe `I1 0 1`.
Todos los ensayos de estos apuntes se hicieron con ngspice; el libro usa los pseudocomponentes de la versión gráfica de PSpice, pero el razonamiento es el mismo.

### Ejemplo 19.15 del libro: parámetros $h$ con un análisis de cd

Se piden, con el simulador, los parámetros $h$ de la red resistiva de la figura 19.49 (p. 877), que tiene una fuente de tensión controlada $4\mathbf{i}_x$.

![Figura 19.49: desde el puerto 1, un resistor de 5 Ω hasta un nodo del que baja un resistor de 10 Ω a la línea inferior, con la corriente ix hacia abajo; del nodo sigue un resistor de 6 Ω y una fuente de tensión controlada 4ix, con el + a la izquierda, hasta el puerto 2, que tiene otro resistor de 10 Ω a la línea inferior.](img/cap19/fig-19-49.png)

*Planteo.*
La red sólo tiene resistores y una fuente controlada, así que basta un análisis de cd.
Según la fila $h$ de la tabla de ensayos, el primero inyecta 1 A en el puerto 1 con el puerto 2 en cortocircuito, y entonces $\mathbf{h}_{11}$ es la tensión $\mathbf{V}_1$ y $\mathbf{h}_{21}$ la corriente $\mathbf{I}_2$ que se leen; el segundo aplica 1 V en el puerto 2 con el puerto 1 abierto, y $\mathbf{h}_{12}$ es $\mathbf{V}_1$ y $\mathbf{h}_{22}$ es $\mathbf{I}_2$.
En el segundo ensayo el libro quita el resistor de 5 Ω, que con la entrada abierta no conduce, porque PSpice no admite un elemento con un borne sin conectar; la alternativa es cerrar el puerto con un resistor de valor elevado, como los 10 MΩ que propone el libro.

*Ecuaciones.*
Las dos lecturas de cada ensayo se pueden anticipar a mano.
Se llama $a$ al nodo del que baja el resistor de 10 Ω que lleva $\mathbf{i}_x = \mathbf{V}_a/10$, y $b$ al nodo entre el resistor de 6 Ω y la fuente controlada, que fija $\mathbf{V}_b - \mathbf{V}_2 = 4\mathbf{i}_x = 0.4\,\mathbf{V}_a$.

Primer ensayo, con $\mathbf{I}_1 = 1$ A y $\mathbf{V}_2 = 0$: $\mathbf{V}_b = 0.4\,\mathbf{V}_a$, y la LCK en el nodo $a$ es

$$
1 = \frac{\mathbf{V}_a}{10} + \frac{\mathbf{V}_a - 0.4\,\mathbf{V}_a}{6} = 0.2\,\mathbf{V}_a
\quad\Longrightarrow\quad
\mathbf{V}_a = 5\,\text{V}
$$

Segundo ensayo, con $\mathbf{V}_2 = 1$ V e $\mathbf{I}_1 = 0$: $\mathbf{V}_b = 1 + 0.4\,\mathbf{V}_a$, y al nodo $a$ no llega corriente por los 5 Ω:

$$
\frac{\mathbf{V}_a}{10} + \frac{\mathbf{V}_a - (1 + 0.4\,\mathbf{V}_a)}{6} = 0
\quad\Longrightarrow\quad
0.2\,\mathbf{V}_a = \tfrac{1}{6},
\qquad
\mathbf{V}_a = 0.8333\,\text{V}
$$

*Solución.*
En el primer ensayo, $\mathbf{V}_1 = 5 \cdot 1 + 5 = 10$ V, y por el resistor de 6 Ω circulan $(5 - 2)/6 = 0.5$ A hacia el puerto 2, que salen por el cortocircuito; el resistor de 10 Ω del puerto 2 tiene 0 V y no conduce.
En el segundo, $\mathbf{V}_1 = \mathbf{V}_a$, porque en los 5 Ω no hay caída; $\mathbf{V}_b = 1.3333$ V, y la corriente que entra por el puerto 2 es la del resistor de 10 Ω más la que va hacia el nodo $a$: $1/10 + (1.3333 - 0.8333)/6 = 0.1 + 0.0833$ A.

$$
\mathbf{h}_{11} = 10\,\Omega,
\qquad
\mathbf{h}_{21} = -0.5,
\qquad
\mathbf{h}_{12} = 0.8333,
\qquad
\mathbf{h}_{22} = 0.1833\,\text{S}
$$

La fuente controlada rompe la reciprocidad: $\mathbf{h}_{12} \ne -\mathbf{h}_{21}$.

*Verificación.*
Los dos ensayos, repetidos en ngspice con un análisis `.op`, dan esos cuatro números, que son también los que el libro lee en PSpice; el cálculo a mano de arriba es la comprobación independiente del simulador.
Las fracciones exactas son $\mathbf{h}_{12} = 5/6$ y $\mathbf{h}_{22} = 11/60$ S.

??? example "Código del ejemplo 19.15"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_15.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_15.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_15.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_15.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_15.m"
        ```

!!! warning "Errata del libro"
    Pie de la figura 19.49, p. 877, dice «Para el problema de práctica 19.15»; debe decir ejemplo 19.15, porque es el circuito que resuelve ese ejemplo y el problema de práctica 19.15 tiene su propia figura, la 19.51.

!!! warning "Errata del libro"
    Pie de la figura 19.50, p. 877, dice «Para el problema de práctica 19.15»; debe decir ejemplo 19.15, porque los dos esquemas son los que usa ese ejemplo para calcular $\mathbf{h}_{11}$, $\mathbf{h}_{21}$, $\mathbf{h}_{12}$ y $\mathbf{h}_{22}$.

### Ejemplo 19.16 del libro: parámetros $z$ con un análisis de ca

Hay que obtener, a $\omega = 10^6$ rad/s, los parámetros $z$ que describen la figura 19.52 (p. 878).

![Figura 19.52: en el puerto 1, un resistor de 8 kΩ con la tensión vx y un capacitor de 4 nF, ambos a la línea inferior; una inductancia de 2 µH en la rama superior; en el puerto 2, una fuente de corriente controlada vx/20 dirigida hacia abajo y un resistor de 2 kΩ, ambos a la línea inferior.](img/cap19/fig-19-52.png)

*Planteo.*
Hay una inductancia y un capacitor, así que el análisis es de ca a $f = \omega/2\pi = 159\,154.9$ Hz.
Según la tabla de ensayos, se inyecta 1 A en el puerto 1 con el puerto 2 abierto y se leen $\mathbf{V}_1$ y $\mathbf{V}_2$; después, lo mismo desde el puerto 2.
El primer ensayo, en ngspice:

```spice
* Ejemplo 19.16: z11 y z21 a 1e6 rad/s
I1 0 1 dc 0 ac 1
R1 1 0 8k
C1 1 0 4n
L1 1 2 2u
G1 2 0 1 0 0.05
R2 2 0 2k
.ac lin 1 159154.943 159154.943
.control
run
print real(v(1)) imag(v(1))
print real(v(2)) imag(v(2))
.endc
.end
```

La fuente controlada `G1` toma $0.05\,\mathbf{v}_x$ del nodo 2 hacia tierra, que es la $\mathbf{v}_x/20$ de la figura.
El segundo ensayo cambia la primera línea por `I2 0 2 dc 0 ac 1`.

*Solución.*

$$
\mathbf{z}_{11} = 19.69\angle{-4.46^\circ}\,\Omega,
\qquad
\mathbf{z}_{21} = 19.79\angle{-10.23^\circ}\,\Omega,
\qquad
\mathbf{z}_{12} = 19.69\angle{-4.52^\circ}\,\Omega,
\qquad
\mathbf{z}_{22} = 19.54\angle{-4.50^\circ}\,\Omega
$$

$\mathbf{z}_{12} \ne \mathbf{z}_{21}$: la fuente controlada hace a la red no recíproca.

*Verificación.*
A mano, con el método de nodos: a $\omega = 10^6$ rad/s, la inductancia vale $j2\,\Omega$ y el capacitor $-j250\,\Omega$, y la matriz de admitancias de los dos nodos, con la fuente controlada en la fila del nodo 2, es

$$
\begin{bmatrix}
1/8000 + j0.004 - j0.5 & j0.5 \\
j0.5 + 0.05 & -j0.5 + 1/2000
\end{bmatrix}\text{S}
$$

Su inversa es $[\mathbf{z}]$, y sus elementos coinciden con ngspice en las seis cifras que imprime: $19.6933\angle{-4.461^\circ}$, $19.7915\angle{-10.229^\circ}$, $19.6933\angle{-4.518^\circ}$ y $19.5357\angle{-4.504^\circ}\,\Omega$.

Los valores que imprime el libro son otros: los cuatro tienen el ángulo desplazado unos 180°, y los módulos difieren en la tercera cifra.
Las dos diferencias se reproducen exactamente con ngspice: la de ángulo, invirtiendo la fuente de 1 A (que entonces **saca** corriente del puerto); la de módulo, simulando a 151.9 kHz, la frecuencia que el libro escribió en el cuadro del análisis.
Con los dos cambios, ngspice da $19.6986\angle 175.742^\circ$, $19.7881\angle 170.235^\circ$, $19.6986\angle 175.687^\circ$ y $19.5550\angle 175.701^\circ\,\Omega$, que redondeados son los del libro.

??? example "Código del ejemplo 19.16"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_16.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_16.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_16.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_16.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_16.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 19.16, p. 879, dice que se teclea «0.1519MEG» como frecuencia inicial y final del barrido; debe decir 0.15915MEG, porque $10^6/2\pi = 159\,155$ Hz, como el mismo ejemplo escribe en la p. 878.

!!! warning "Errata del libro"
    Ejemplo 19.16, p. 879, dice $\mathbf{z}_{11} = 19.70\angle 175.7^\circ\,\Omega$ y $\mathbf{z}_{21} = 19.79\angle 170.2^\circ\,\Omega$; debe decir $\mathbf{z}_{11} = 19.69\angle{-4.46^\circ}\,\Omega$ y $\mathbf{z}_{21} = 19.79\angle{-10.23^\circ}\,\Omega$, porque los valores impresos corresponden a la fuente de 1 A conectada con el sentido invertido y a la frecuencia equivocada de 151.9 kHz.

!!! warning "Errata del libro"
    Ejemplo 19.16, p. 880, dice $\mathbf{z}_{12} = 19.70\angle 175.7^\circ\,\Omega$ y $\mathbf{z}_{22} = 19.56\angle 175.7^\circ\,\Omega$; debe decir $\mathbf{z}_{12} = 19.69\angle{-4.52^\circ}\,\Omega$ y $\mathbf{z}_{22} = 19.54\angle{-4.50^\circ}\,\Omega$, porque tienen las mismas dos causas que los de la p. 879.

*Interpretación.*
Un $\mathbf{z}_{11}$ de $19.7\angle 175.7^\circ\,\Omega$ tendría parte real negativa: la red entregaría potencia por el puerto 1 aun sin fuentes externas.
No es imposible en una red con una fuente controlada, pero aquí la inspección del circuito basta para ponerlo en duda: la fuente $\mathbf{v}_x/20$ toma, a través de una inductancia de sólo $j2\,\Omega$, una corriente proporcional a la tensión del puerto 1, y desde ese puerto se ve casi como un resistor de 20 Ω en paralelo con el capacitor de $-j250\,\Omega$ y los 8 kΩ: un módulo cercano a 20 Ω con un ángulo levemente negativo, que es lo que da el cálculo correcto.
La conclusión práctica es la de la tabla de ensayos: antes de leer un número del simulador, comprobar la orientación de la fuente y en qué sentido se mide la corriente.

El problema de práctica 19.16 (figura 19.54, a 60 Hz) tiene el mismo giro de 180° en su respuesta.
Su $\mathbf{z}_{22}$ se calcula a mano: con el puerto 1 abierto la corriente $\mathbf{i}_x$ es nula, la fuente controlada queda en 0 V, y desde el puerto 2 se ven el resistor de 8 Ω y el capacitor de 10 mF en paralelo, $0.2651\angle{-88.10^\circ}\,\Omega$.
Los dos ensayos en ngspice, con la fuente de 1 A inyectando en el puerto, dan además $\mathbf{z}_{11} = 3.987\angle{-4.55^\circ}\,\Omega$, $\mathbf{z}_{21} = 0.0175\angle 177.35^\circ\,\Omega$ y $\mathbf{z}_{12} = 0$.

!!! warning "Errata del libro"
    Respuesta del problema de práctica 19.16, p. 880, dice $\mathbf{z}_{11} = 3.987\angle 175.5^\circ\,\Omega$, $\mathbf{z}_{21} = 0.0175\angle{-2.65^\circ}\,\Omega$ y $\mathbf{z}_{22} = 0.2651\angle 91.9^\circ\,\Omega$; debe decir $3.987\angle{-4.55^\circ}$, $0.0175\angle 177.35^\circ$ y $0.2651\angle{-88.10^\circ}\,\Omega$, porque $\mathbf{z}_{22}$ es la impedancia de 8 Ω en paralelo con 10 mF, que no puede tener parte real negativa, y los otros dos tienen el mismo giro de 180°.

*Libro: sección 19.8, figuras 19.49–19.54, ejemplos 19.15 y 19.16, pp. 877–880.*

## 19.9 Aplicaciones

### 19.9.1 Circuitos transistorizados

Una red de dos puertos colocada entre una fuente $\mathbf{V}_s$ con impedancia $\mathbf{Z}_s$ y una carga $\mathbf{Z}_L$ (figura 19.55) se describe con cuatro números de uso práctico: dos ganancias, $A_v = \mathbf{V}_2/\mathbf{V}_1$ de tensión y $A_i = \mathbf{I}_2/\mathbf{I}_1$ de corriente, y dos impedancias, $\mathbf{Z}_{\text{ent}} = \mathbf{V}_1/\mathbf{I}_1$ a la entrada y $\mathbf{Z}_{\text{sal}}$ a la salida, que es la de Thevenin vista desde la carga con $\mathbf{V}_s$ anulada (19.62)–(19.65).
Para un transistor se usan los parámetros $h$, porque son los de medición más directa y los que dan los fabricantes.
En la conexión de emisor común se escriben $h_{ie}$, $h_{re}$, $h_{fe}$ y $h_{oe}$: el primer subíndice indica la función (entrada, inverso, directo, salida) y el segundo, qué terminal es común a los dos puertos (19.66)–(19.67).

![Figura 19.57: una fuente Vs con un resistor Rs alimenta, con la corriente Ib, el puerto de entrada de una red de dos puertos encerrada en un rectángulo de trazos: hie en serie con una fuente de tensión controlada hre·Vc; en el puerto de salida, una fuente de corriente controlada hfe·Ib en paralelo con hoe, con la tensión Vc y la corriente Ic que entra desde la carga RL. Dos flechas marcan Zent hacia la red desde la fuente y Zsal hacia la red desde la carga.](img/cap19/fig-19-57.png)

El libro da como valores comunes $h_{ie} = 6\,\text{k}\Omega$, $h_{re} = 1.5 \times 10^{-4}$, $h_{fe} = 200$ y $h_{oe} = 8\,\mu$S (p. 881), y advierte que son características de ca, medidas en condiciones determinadas.
El modelo híbrido del transistor (figura 19.56) son las ecuaciones (19.14) con la base como puerto 1 y el colector como puerto 2:

$$
\mathbf{V}_b = h_{ie}\mathbf{I}_b + h_{re}\mathbf{V}_c,
\qquad
\mathbf{I}_c = h_{fe}\mathbf{I}_b + h_{oe}\mathbf{V}_c
\tag{19.68}
$$

Con la carga $R_L$ en la salida ($\mathbf{V}_c = -R_L\mathbf{I}_c$, con el signo menos del ejemplo 19.2) y esas dos ecuaciones, las cuatro magnitudes se despejan una por una.

**Ganancia de corriente.** La carga convierte la segunda ecuación en una relación entre corrientes, $\mathbf{I}_c = h_{fe}\mathbf{I}_b - h_{oe}R_L\mathbf{I}_c$, es decir, $(1 + h_{oe}R_L)\,\mathbf{I}_c = h_{fe}\mathbf{I}_b$ (19.69).
La ganancia es $h_{fe}$ reducida por el divisor de corriente entre $1/h_{oe}$ y la carga.

**Impedancia de entrada.** La primera ecuación con $\mathbf{V}_c = -R_L\mathbf{I}_c$ es $\mathbf{V}_b = h_{ie}\mathbf{I}_b - h_{re}R_L\mathbf{I}_c$; dividida por $\mathbf{I}_b$ y con $\mathbf{I}_c/\mathbf{I}_b = A_i$, queda $\mathbf{Z}_{\text{ent}} = h_{ie} - h_{re}R_LA_i$ (19.74).

**Ganancia de tensión.** Se multiplica y se divide por las magnitudes ya conocidas:

$$
A_v = \frac{\mathbf{V}_c}{\mathbf{V}_b} = \frac{-R_L\mathbf{I}_c}{\mathbf{Z}_{\text{ent}}\mathbf{I}_b} = -\frac{R_LA_i}{\mathbf{Z}_{\text{ent}}}
= \frac{-h_{fe}R_L}{h_{ie}(1 + h_{oe}R_L) - h_{re}h_{fe}R_L}
$$

El libro llega al mismo resultado por otro orden, despejando $\mathbf{I}_b$ en función de $\mathbf{V}_c$ (19.71) y reemplazándola en la primera ecuación (19.72).
El signo menos indica que la tensión del colector está en contrafase con la de la base.

**Impedancia de salida.** Se anula $\mathbf{V}_s$ y se aplica 1 V en la salida (figura 19.58), como en el ejemplo 19.6.
La malla de entrada, cerrada por $R_s$, da $h_{re} \cdot 1 = -(R_s + h_{ie})\,\mathbf{I}_b$ (19.76), y la salida, $\mathbf{I}_c = h_{oe} \cdot 1 + h_{fe}\mathbf{I}_b$ (19.77); entonces $\mathbf{I}_c = h_{oe} - h_{re}h_{fe}/(R_s + h_{ie})$ y $\mathbf{Z}_{\text{sal}} = 1/\mathbf{I}_c$.

Reunidas:

$$
A_i = \frac{\mathbf{I}_c}{\mathbf{I}_b} = \frac{h_{fe}}{1 + h_{oe}R_L},
\qquad
A_v = \frac{\mathbf{V}_c}{\mathbf{V}_b} = \frac{-h_{fe}R_L}{h_{ie} + (h_{ie}h_{oe} - h_{re}h_{fe})R_L}
\tag{19.70, 19.73}
$$

$$
\mathbf{Z}_{\text{ent}} = h_{ie} - \frac{h_{re}h_{fe}R_L}{1 + h_{oe}R_L},
\qquad
\mathbf{Z}_{\text{sal}} = \frac{R_s + h_{ie}}{(R_s + h_{ie})h_{oe} - h_{re}h_{fe}}
\tag{19.75, 19.79}
$$

La impedancia de entrada depende de la carga y la de salida depende de la fuente, a través de $h_{re}$: el transistor no aísla perfectamente un lado del otro.
Si $h_{re} = 0$, $\mathbf{Z}_{\text{ent}} = h_{ie}$ y $\mathbf{Z}_{\text{sal}} = 1/h_{oe}$, y cada lado queda independiente.
Las cuatro fórmulas son las del ejemplo 19.6 y del problema de práctica 19.6 con otros nombres: $\mathbf{Z}_{\text{sal}}$ es la $\mathbf{Z}_{\text{Th}}$ de aquel ejemplo con $R_s$ en lugar de 40 Ω.
$A_v$ y $\mathbf{Z}_{\text{ent}}$ son del transistor, medidas desde la base; la ganancia del circuito completo, desde la fuente, incluye además el divisor de tensión entre $R_s$ y $\mathbf{Z}_{\text{ent}}$:

$$
\frac{\mathbf{V}_c}{\mathbf{V}_s} = A_v\,\frac{\mathbf{Z}_{\text{ent}}}{R_s + \mathbf{Z}_{\text{ent}}}
$$

Las mismas cuatro magnitudes se escriben para cualquier red con sus parámetros de transmisión, y son las que se usan para una línea o un transformador con su carga.
Con la corriente de salida $-\mathbf{I}_2$ que va hacia la carga,

$$
\frac{\mathbf{V}_2}{\mathbf{V}_1} = \frac{\mathbf{Z}_L}{\mathbf{A}\mathbf{Z}_L + \mathbf{B}},
\qquad
\frac{-\mathbf{I}_2}{\mathbf{I}_1} = \frac{1}{\mathbf{C}\mathbf{Z}_L + \mathbf{D}}
$$

y las impedancias de entrada y de salida son las de la sección 19.5.
En vacío ($\mathbf{Z}_L \to \infty$), la primera da $1/\mathbf{A}$: el efecto Ferranti de la sección 19.5 es la «ganancia de tensión» de una línea abierta.

### Ejemplo 19.17 del libro: un amplificador de emisor común

Para el amplificador de la figura 19.59 (p. 883), con $h_{ie} = 1\,\text{k}\Omega$, $h_{re} = 2.5 \times 10^{-4}$, $h_{fe} = 50$ y $h_{oe} = 20\,\mu$S, una fuente de 3.2 mV con $R_s = 0.8\,\text{k}\Omega$ y una carga $R_L = 1.2\,\text{k}\Omega$, se piden las dos ganancias, las dos impedancias y la tensión de salida $\mathbf{V}_o$.

![Figura 19.59: amplificador de emisor común: una fuente de 3.2∠0° mV, con el + arriba, en serie con un resistor de 0.8 kΩ llega a la base del transistor; el colector va a una carga de 1.2 kΩ sobre la que se mide Vo, con el + arriba; el emisor y la línea inferior están a tierra.](img/cap19/fig-19-59.png)

*Planteo.*
El transistor se reemplaza por su modelo híbrido y el circuito queda como el de la figura 19.57, con $\mathbf{V}_o = \mathbf{V}_c$.
El enunciado no dice si la ganancia de tensión y la impedancia de entrada son las del transistor o las del circuito con su fuente, y el libro calcula las dos: $A_v$ y $\mathbf{Z}_{\text{ent}}$ desde la base, y la ganancia $\mathbf{V}_o/\mathbf{V}_s$ y la impedancia $R_s + \mathbf{Z}_{\text{ent}}$ desde la fuente.
La ganancia de corriente y la impedancia de salida son las mismas en los dos casos.

*Ecuaciones.*
Las cuatro fórmulas (19.70), (19.73), (19.75) y (19.79), y el divisor de tensión de la entrada.
Tres combinaciones se repiten:

$$
1 + h_{oe}R_L = 1 + 20 \times 10^{-6} \cdot 1200 = 1.024,
\qquad
h_{re}h_{fe} = 2.5 \times 10^{-4} \cdot 50 = 0.0125
$$

$$
h_{ie}h_{oe} - h_{re}h_{fe} = 0.02 - 0.0125 = 7.5 \times 10^{-3}
$$

*Solución.*

$$
A_i = \frac{50}{1.024} = 48.83,
\qquad
\mathbf{Z}_{\text{ent}} = 1000 - \frac{0.0125 \cdot 1200}{1.024} = 1000 - 14.65 = 985.4\,\Omega
$$

$$
A_v = \frac{-50 \cdot 1200}{1000 + 7.5 \times 10^{-3} \cdot 1200} = \frac{-60\,000}{1009} = -59.46,
\qquad
\mathbf{Z}_{\text{sal}} = \frac{800 + 1000}{1800 \cdot 20 \times 10^{-6} - 0.0125} = \frac{1800}{0.0235} = 76.6\,\text{k}\Omega
$$

Desde la fuente, la impedancia de entrada del circuito es $800 + 985.4 = 1785.4\,\Omega$, y la ganancia,

$$
\frac{\mathbf{V}_o}{\mathbf{V}_s} = A_v\,\frac{\mathbf{Z}_{\text{ent}}}{R_s + \mathbf{Z}_{\text{ent}}} = -59.465 \cdot \frac{985.35}{1785.35} = -59.465 \cdot 0.55191 = -32.82
$$

Con 3.2 mV en la fuente, $\mathbf{V}_o = -32.82 \cdot 3.2 = -105.02$ mV: la salida está en contrafase con la fuente.
La retroalimentación interna de tensión, $h_{re}$, baja la impedancia de entrada sólo 14.65 Ω respecto de $h_{ie}$, y casi la mitad de la tensión de la fuente se pierde en $R_s$.

*Verificación.*
Por otro camino, se recorre el circuito equivalente con las corrientes y se comprueba cada ecuación del modelo.
La corriente de base es $\mathbf{I}_b = \mathbf{V}_s/(R_s + \mathbf{Z}_{\text{ent}}) = 3.2\,\text{mV}/1785.35\,\Omega = 1.7924\,\mu$A; la de colector, $\mathbf{I}_c = 48.828 \cdot 1.7924 = 87.52\,\mu$A; y la tensión de la carga, $\mathbf{V}_c = -1200 \cdot 87.52\,\mu\text{A} = -105.02$ mV.
La tensión de la base se obtiene de dos maneras: por la fuente, $3.2 - 0.8 \cdot 1.7924 = 1.7661$ mV, y por la primera ecuación del modelo, $h_{ie}\mathbf{I}_b + h_{re}\mathbf{V}_c = 1.7924 - 0.0263 = 1.7661$ mV.
La segunda ecuación del modelo también se cumple: $h_{fe}\mathbf{I}_b + h_{oe}\mathbf{V}_c = 89.62 - 2.10 = 87.52\,\mu$A.
Resolviendo de una vez las tres ecuaciones del circuito equivalente completo (la malla de entrada, (19.68b) y la carga) se obtiene la misma tensión de salida.

El libro comprueba con una aproximación: como $1/h_{oe} = 50\,\text{k}\Omega$ es mucho mayor que la carga, desprecia $h_{oe}$, y entonces $\mathbf{I}_c = 50\,\mathbf{I}_b$ y la malla de entrada da $\mathbf{I}_b = 3.2\,\text{mV}/(1800 - 15) = 1.7927\,\mu$A, $\mathbf{I}_c = 89.64\,\mu$A y $\mathbf{V}_c = -107.57$ mV, un 2.4 % por encima del valor exacto en módulo.

??? example "Código del ejemplo 19.17"

    === "SPICE (Interactivo)"

        ```spice
        --8<-- "src/course/apuntes/cap19/ejemplo_19_17.cir"
        ```

    === "Python"

        ```python title="ejemplo_19_17.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_17.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_17.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_17.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 19.17, p. 884, dice $\mathbf{V}_o = -105.09\angle 0^\circ$ mV (y lo repite en la p. 885); debe decir $-105.02$ mV, porque es la ganancia del circuito, $-32.82$, por los 3.2 mV de la fuente.

!!! warning "Errata del libro"
    Ejemplo 19.17, p. 885, dice «Impedancia de entrada del circuito = 0.032/1.7927 × 10⁻⁶»; debe decir 0.0032/1.7927 × 10⁻⁶, porque la fuente es de 3.2 mV y con 0.032 V el cociente daría 17 850 Ω, no los 1785 Ω que se escriben a continuación.

!!! warning "Errata del libro"
    Ejemplo 19.17, p. 885, dice «Los cálculos producen 72.6 kΩ» y usa ese valor en el paralelo con la carga; debe decir 76.6 kΩ, porque es la impedancia de salida calculada en la misma página, y el paralelo con 1.2 kΩ es entonces 1181.5 Ω.

### 19.9.2 Síntesis de redes en escalera

Un filtro pasabajas pasivo se construye con una escalera *LC*: inductancias en la rama serie y capacitores en derivación (figura 19.61), con tantos elementos reactivos como el orden del filtro.
Si la fuente es ideal ($\mathbf{Z}_s = 0$) y la carga tiene admitancia $\mathbf{Y}_L$, la segunda ecuación de los parámetros $y$ con $\mathbf{I}_2 = -\mathbf{Y}_L\mathbf{V}_2$ da

$$
\mathbf{H}(s) = \frac{\mathbf{V}_2}{\mathbf{V}_s} = \frac{-\mathbf{y}_{21}}{\mathbf{Y}_L + \mathbf{y}_{22}}
\tag{19.81}
$$

La deducción tiene dos pasos: con $\mathbf{Z}_s = 0$, $\mathbf{V}_1 = \mathbf{V}_s$, y la segunda ecuación de (19.8) queda $-\mathbf{Y}_L\mathbf{V}_2 = \mathbf{y}_{21}\mathbf{V}_s + \mathbf{y}_{22}\mathbf{V}_2$, de donde se despeja el cociente.
Dividida por $\mathbf{Y}_L$ arriba y abajo, toma la forma que usa el método:

$$
\mathbf{H}(s) = -\frac{\mathbf{y}_{21}/\mathbf{Y}_L}{1 + \mathbf{y}_{22}/\mathbf{Y}_L}
\tag{19.82}
$$

El signo menos se puede ignorar, porque las especificaciones de un filtro se dan sobre el módulo de $\mathbf{H}$.

El método aprovecha una propiedad de las escaleras sin pérdidas: sus parámetros $y$ son cocientes de un polinomio par y uno impar en $s$.
La razón es que cada elemento es una impedancia $sL$ o una admitancia $sC$, impares en $s$, y las combinaciones en serie y en paralelo de funciones impares dan cocientes de un polinomio par y uno impar.
Se separan el numerador y el denominador de la función deseada, $\mathbf{H} = \mathbf{N}/\mathbf{D}$, en sus partes par e impar, $\mathbf{N}_e + \mathbf{N}_o$ y $\mathbf{D}_e + \mathbf{D}_o$ (19.83); el numerador debe ser sólo par o sólo impar.
Se dividen numerador y denominador por la parte de $\mathbf{D}$ de paridad opuesta a la de $\mathbf{N}$, para que los dos cocientes sean par sobre impar o impar sobre par, y el resultado se compara con (19.82):

| Numerador | $\mathbf{y}_{21}/\mathbf{Y}_L$ | $\mathbf{y}_{22}/\mathbf{Y}_L$ |
|:--|:--|:--|
| Impar ($\mathbf{N}_e = 0$) | $\mathbf{N}_o/\mathbf{D}_e$ | $\mathbf{D}_o/\mathbf{D}_e$ |
| Par ($\mathbf{N}_o = 0$) | $\mathbf{N}_e/\mathbf{D}_o$ | $\mathbf{D}_e/\mathbf{D}_o$ |

que son las ecuaciones (19.86) y (19.87), con el signo de $\mathbf{y}_{21}$ ya ignorado.
Después se sintetiza $\mathbf{y}_{22}$, la admitancia que se ve desde la salida con la entrada en cortocircuito, extrayendo un elemento por vez con divisiones de polinomios.
No hace falta sintetizar $\mathbf{y}_{21}$ por separado: en una escalera con todas las inductancias en serie y todos los capacitores en derivación, los ceros de transmisión están en el infinito, y la red que realiza $\mathbf{y}_{22}$ da también el $\mathbf{y}_{21}$ buscado, salvo una constante.

### Ejemplo 19.18 del libro: un filtro Butterworth de tercer orden

Se pide una escalera *LC*, terminada en una carga de 1 Ω, con la función de transferencia normalizada $\mathbf{H}(s) = 1/(s^3 + 2s^2 + 2s + 1)$, que es la de un filtro pasabajas Butterworth de tercer orden (p. 887).

![Figura 19.63a): red en escalera con una inductancia L1 en la rama superior desde el puerto 1, un capacitor C2 a la línea inferior y otra inductancia L3 en la rama superior hasta el puerto 2, cargado con un resistor de 1 Ω; V1 a la entrada y V2 sobre la carga.](img/cap19/fig-19-63.png)

*Planteo.*
El denominador es de tercer grado, así que la escalera tiene tres elementos reactivos: dos inductancias en serie, $L_1$ y $L_3$, y un capacitor en derivación, $C_2$ (figura 19.63a).
El numerador, 1, es par, de modo que se divide por la parte impar del denominador (segunda fila de la tabla anterior), con $\mathbf{Y}_L = 1$ S.
Después se desarma $\mathbf{y}_{22}$ desde la salida hacia la entrada: con el puerto 1 en cortocircuito, desde el puerto 2 se ve $L_3$ en serie con el paralelo de $C_2$ y $L_1$.

*Ecuaciones.*
El denominador se separa en $\mathbf{D}_o = s^3 + 2s$ y $\mathbf{D}_e = 2s^2 + 1$:

$$
\mathbf{H}(s) = \frac{\dfrac{1}{s^3 + 2s}}{1 + \dfrac{2s^2 + 1}{s^3 + 2s}}
\quad\Longrightarrow\quad
\mathbf{y}_{21} = -\frac{1}{s^3 + 2s},
\qquad
\mathbf{y}_{22} = \frac{2s^2 + 1}{s^3 + 2s}
$$

La impedancia vista desde la salida es la inversa de $\mathbf{y}_{22}$, y debe tener la forma de una inductancia en serie con el resto:

$$
\mathbf{Z}_A = \frac{1}{\mathbf{y}_{22}} = \frac{s^3 + 2s}{2s^2 + 1} = sL_3 + \mathbf{Z}_B
$$

*Solución.*
La división de $s^3 + 2s$ por $2s^2 + 1$ da el cociente $0.5s$ y el resto $2s - 0.5s = 1.5s$:

$$
\mathbf{Z}_A = 0.5s + \frac{1.5s}{2s^2 + 1}
\quad\Longrightarrow\quad
L_3 = 0.5\,\text{H},
\qquad
\mathbf{Z}_B = \frac{1.5s}{2s^2 + 1}
$$

El resto $\mathbf{Z}_B$ es un paralelo, así que se invierte y se separa en dos admitancias:

$$
\mathbf{Y}_B = \frac{2s^2 + 1}{1.5s} = 1.333s + \frac{1}{1.5s} = sC_2 + \frac{1}{sL_1}
\quad\Longrightarrow\quad
C_2 = 1.333\,\text{F},
\qquad
L_1 = 1.5\,\text{H}
$$

Los valores son normalizados (carga de 1 Ω y frecuencia de corte de 1 rad/s); el escalamiento de magnitud y de frecuencia del capítulo 14 los lleva a valores realizables.

*Verificación.*
La comprobación más corta es con parámetros de transmisión, porque la escalera es una cascada de bloques serie y derivación:

$$
\begin{bmatrix} 1 & 1.5s \\ 0 & 1 \end{bmatrix}
\begin{bmatrix} 1 & 0 \\ \tfrac43 s & 1 \end{bmatrix}
\begin{bmatrix} 1 & 0.5s \\ 0 & 1 \end{bmatrix}
=
\begin{bmatrix} 1 + 2s^2 & s^3 + 2s \\ \tfrac43 s & 1 + \tfrac23 s^2 \end{bmatrix}
$$

y con la carga de 1 Ω, la fórmula de ganancia de tensión de arriba da $\mathbf{V}_2/\mathbf{V}_1 = 1/(\mathbf{A} + \mathbf{B}) = 1/(s^3 + 2s^2 + 2s + 1)$, la función pedida.
El determinante de la matriz es $1 + \tfrac83 s^2 + \tfrac43 s^4 - \tfrac43 s^4 - \tfrac83 s^2 = 1$.
La misma matriz confirma los dos parámetros que se identificaron: con la fila $y$ de la tabla de la sección 19.6, $\mathbf{y}_{22} = \mathbf{A}/\mathbf{B} = (2s^2 + 1)/(s^3 + 2s)$ e $\mathbf{y}_{21} = -1/\mathbf{B} = -1/(s^3 + 2s)$.
En $s = j1$, el denominador de $\mathbf{H}$ vale $-j - 2 + j2 + 1 = -1 + j$, de módulo $\sqrt2$: la ganancia es $0.7071$, la caída de 3 dB que define la frecuencia de corte de un Butterworth; en $s = j2$ el módulo baja a 0.124.
Es la misma estructura que la de una línea larga representada por varias secciones π en cascada: inductancias serie y capacitores en derivación, en una escalera.

??? example "Código del ejemplo 19.18"

    === "Python"

        ```python title="ejemplo_19_18.py"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_18.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_19_18.m"
        --8<-- "src/course/apuntes/cap19/ejemplo_19_18.m"
        ```

!!! warning "Errata del libro"
    Ejemplo 19.18, p. 888, dice «Comparando las ecuaciones (19.19.1) y (19.19.2)»; debe decir (19.18.1) y (19.18.2), porque son las dos expresiones de $\mathbf{H}(s)$ que el ejemplo acaba de numerar y no existen ecuaciones 19.19.x.

*Libro: sección 19.9, ecuaciones (19.62)–(19.87), figuras 19.55–19.63, ejemplos 19.17 y 19.18, pp. 880–889.*

## 19.10 Resumen

| Idea | Fórmula | Libro |
|:--|:--|:--|
| Parámetros $z$ | $\mathbf{V} = [\mathbf{z}]\,\mathbf{I}$; $\mathbf{z}_{ij} = \mathbf{V}_i/\mathbf{I}_j$ con el otro puerto abierto | (19.1)–(19.3) |
| Parámetros $y$ | $\mathbf{I} = [\mathbf{y}]\,\mathbf{V}$; $\mathbf{y}_{ij} = \mathbf{I}_i/\mathbf{V}_j$ con el otro puerto en corto; $[\mathbf{y}] = [\mathbf{z}]^{-1}$ | (19.8)–(19.10), (19.34) |
| Parámetros $h$ y $g$ | $(\mathbf{V}_1, \mathbf{I}_2) = [\mathbf{h}](\mathbf{I}_1, \mathbf{V}_2)$; $[\mathbf{g}] = [\mathbf{h}]^{-1}$ | (19.15), (19.18), (19.42) |
| Parámetros de transmisión | $(\mathbf{V}_1, \mathbf{I}_1) = [\mathbf{T}](\mathbf{V}_2, -\mathbf{I}_2)$; $[\mathbf{t}] \ne [\mathbf{T}]^{-1}$ | (19.22)–(19.29) |
| Reciprocidad | $\mathbf{z}_{12} = \mathbf{z}_{21}$, $\mathbf{y}_{12} = \mathbf{y}_{21}$, $\mathbf{h}_{12} = -\mathbf{h}_{21}$, $\mathbf{A}\mathbf{D} - \mathbf{B}\mathbf{C} = 1$ | (19.30) |
| Existencia, desde $[\mathbf{T}]$ | $z$ si $\mathbf{C} \ne 0$; $y$ si $\mathbf{B} \ne 0$; $h$ si $\mathbf{D} \ne 0$; $g$ si $\mathbf{A} \ne 0$ | tabla 19.1 |
| Bloques | serie $[1,\ \mathbf{Z};\ 0,\ 1]$; derivación $[1,\ 0;\ \mathbf{Y},\ 1]$; transformador ideal $[1/n,\ 0;\ 0,\ n]$ | — |
| Línea π nominal | $\mathbf{A} = \mathbf{D} = 1 + \mathbf{Z}\mathbf{Y}/2$, $\mathbf{B} = \mathbf{Z}$, $\mathbf{C} = \mathbf{Y}(1 + \mathbf{Z}\mathbf{Y}/4)$ | — |
| Carga y fuente | $\mathbf{Z}_{\text{ent}} = (\mathbf{A}\mathbf{Z}_L + \mathbf{B})/(\mathbf{C}\mathbf{Z}_L + \mathbf{D})$; $\mathbf{Z}_{\text{Th}} = (\mathbf{D}\mathbf{Z}_s + \mathbf{B})/(\mathbf{C}\mathbf{Z}_s + \mathbf{A})$ | — |
| Interconexión | serie: $[\mathbf{z}_a] + [\mathbf{z}_b]$; paralelo: $[\mathbf{y}_a] + [\mathbf{y}_b]$; cascada: $[\mathbf{T}_a][\mathbf{T}_b]$ | (19.49), (19.55), (19.61) |
| $\mathbf{Y}_{\text{bus}}$ | $\sum_b \mathbf{y}_b\,\mathbf{a}_b\mathbf{a}_b^T$: parámetros $y$ de la red de $n$ puertos | — |
| Reducción de Kron | $\mathbf{Y}_{\text{red}} = \mathbf{Y}_{AA} - \mathbf{Y}_{AB}\mathbf{Y}_{BB}^{-1}\mathbf{Y}_{BA}$ | — |
| Apertura de una línea | $\mathbf{Y}' = \mathbf{Y}_{\text{bus}} - \mathbf{y}\,\mathbf{a}\mathbf{a}^T$; $\mathbf{V}' = \mathbf{V} + (\mathbf{Z}\mathbf{a})\,\mathbf{I}_{km}/(1 - \mathbf{y}\,\mathbf{a}^T\mathbf{Z}\mathbf{a})$ | — |
| Transistor (emisor común) | $A_i = h_{fe}/(1 + h_{oe}R_L)$; $\mathbf{Z}_{\text{ent}} = h_{ie} - h_{re}h_{fe}R_L/(1 + h_{oe}R_L)$ | (19.70), (19.75) |
| Escalera *LC* | $\mathbf{H}(s) = -\mathbf{y}_{21}/(\mathbf{Y}_L + \mathbf{y}_{22})$ | (19.81) |

Ideas que conviene retener:

- Cuatro números describen una red de dos puertos: relacionan dos tensiones y dos corrientes; hay seis maneras de elegir cuáles son las variables independientes, y todas describen la misma red.
- Cada parámetro se mide, o se simula, con un puerto abierto o en cortocircuito; elegir el conjunto adecuado es elegir el ensayo más directo.
- Un conjunto puede no existir: la impedancia serie no tiene $z$, la derivación no tiene $y$, el transformador ideal no tiene ninguno de los dos. Los parámetros de transmisión existen para todos.
- La reciprocidad deja tres parámetros independientes, y en parámetros de transmisión se reconoce porque el determinante vale 1; es la prueba rápida de cualquier cálculo con líneas y transformadores.
- Las redes en serie suman $z$, en paralelo suman $y$ y en cascada multiplican $T$, en el orden del circuito; las dos primeras reglas exigen que cada subred conserve la condición de puerto.
- Una línea, un transformador o un alimentador son matrices de 2 × 2 con determinante 1, y un camino radial es su producto; el efecto Ferranti es $|\mathbf{A}| < 1$.
- $\mathbf{Y}_{\text{bus}}$ son los parámetros $y$ de la red vista desde todas sus barras, formados como suma de ramas; $\mathbf{Z}_{\text{bus}}$ son los parámetros $z$.
- Eliminar barras sin inyección es la reducción de Kron: da los parámetros $y$ vistos desde las barras que quedan, y es la base de los equivalentes de red.
- Abrir o cerrar una línea cambia $\mathbf{Y}_{\text{bus}}$ en un término de rango uno, y el nuevo estado se obtiene del anterior sin resolver de nuevo; es lo que reduce el costo de evaluar muchas maniobras candidatas.
- Un simulador da los parámetros reproduciendo los ensayos; el signo de la fuente de prueba y de la corriente medida se comprueba siempre.

## Para practicar

Problemas del libro (pp. 890–901), con un recorrido corto sugerido y el rango completo de cada sección:

| Sección | Para empezar | Todos |
|:--|:--|:--|
| 19.2 Parámetros de impedancia | [19.1](../respuestas/cap19-redes-de-dos-puertos.md#p19-1), [19.3](../respuestas/cap19-redes-de-dos-puertos.md#p19-3), [19.4](../respuestas/cap19-redes-de-dos-puertos.md#p19-4), [19.6](../respuestas/cap19-redes-de-dos-puertos.md#p19-6), [19.13](../respuestas/cap19-redes-de-dos-puertos.md#p19-13) | 19.1 a 19.16 |
| 19.3 Parámetros de admitancia | [19.18](../respuestas/cap19-redes-de-dos-puertos.md#p19-18), [19.20](../respuestas/cap19-redes-de-dos-puertos.md#p19-20), [19.22](../respuestas/cap19-redes-de-dos-puertos.md#p19-22), [19.24](../respuestas/cap19-redes-de-dos-puertos.md#p19-24), [19.28](../respuestas/cap19-redes-de-dos-puertos.md#p19-28) | 19.17 a 19.29 |
| 19.4 Parámetros híbridos | [19.30](../respuestas/cap19-redes-de-dos-puertos.md#p19-30), [19.31](../respuestas/cap19-redes-de-dos-puertos.md#p19-31), [19.34](../respuestas/cap19-redes-de-dos-puertos.md#p19-34), [19.38](../respuestas/cap19-redes-de-dos-puertos.md#p19-38), [19.42](../respuestas/cap19-redes-de-dos-puertos.md#p19-42) | 19.30 a 19.42 |
| 19.5 Parámetros de transmisión | [19.43](../respuestas/cap19-redes-de-dos-puertos.md#p19-43), [19.44](../respuestas/cap19-redes-de-dos-puertos.md#p19-44), [19.45](../respuestas/cap19-redes-de-dos-puertos.md#p19-45), [19.48](../respuestas/cap19-redes-de-dos-puertos.md#p19-48) | 19.43 a 19.51 |
| 19.6 Relaciones entre parámetros | [19.53](../respuestas/cap19-redes-de-dos-puertos.md#p19-53), [19.54](../respuestas/cap19-redes-de-dos-puertos.md#p19-54), [19.58](../respuestas/cap19-redes-de-dos-puertos.md#p19-58), [19.60](../respuestas/cap19-redes-de-dos-puertos.md#p19-60) | 19.52 a 19.64 |
| 19.7 Interconexión de redes | [19.65](../respuestas/cap19-redes-de-dos-puertos.md#p19-65), [19.67](../respuestas/cap19-redes-de-dos-puertos.md#p19-67), [19.73](../respuestas/cap19-redes-de-dos-puertos.md#p19-73) | 19.65 a 19.75 |
| 19.8 Cálculo de los parámetros de dos puertos utilizando PSpice | [19.76](../respuestas/cap19-redes-de-dos-puertos.md#p19-76), [19.80](../respuestas/cap19-redes-de-dos-puertos.md#p19-80), [19.84](../respuestas/cap19-redes-de-dos-puertos.md#p19-84) | 19.76 a 19.87 |
| 19.9 Aplicaciones | [19.89](../respuestas/cap19-redes-de-dos-puertos.md#p19-89), [19.91](../respuestas/cap19-redes-de-dos-puertos.md#p19-91), [19.95](../respuestas/cap19-redes-de-dos-puertos.md#p19-95), [19.96](../respuestas/cap19-redes-de-dos-puertos.md#p19-96) | 19.88 a 19.98 |
| Problemas de mayor extensión | [19.99](../respuestas/cap19-redes-de-dos-puertos.md#p19-99) | 19.99 |

Los problemas marcados con asterisco, como de mayor complejidad, son el 19.2, el 19.17, el 19.69, el 19.70, el 19.71, el 19.72, el 19.74, el 19.75, el 19.92 y el 19.93.

Los más cercanos a los temas de estos apuntes: el 19.43 (los parámetros de transmisión de redes de un solo elemento, que son los bloques de la sección 19.5); el 19.48 (la impedancia de entrada a partir de $\mathbf{A}$, $\mathbf{B}$, $\mathbf{C}$ y $\mathbf{D}$, con la salida en corto y abierta, los dos ensayos clásicos de una línea); el 19.54 (los parámetros de transmisión a partir de los $y$, una fila de la tabla de la sección 19.6); el 19.67 (tres redes iguales en paralelo, que se resuelve sumando parámetros $y$ y pasando a transmisión); el 19.73 (tres copias de una misma red en cascada, la potencia de una matriz, como varias secciones π de una línea); y el 19.98 (un amplificador de dos etapas iguales en cascada).

Las preguntas de repaso de la p. 890 sirven como autoevaluación rápida; la 19.10 pide un parámetro de transmisión de la cascada de las dos redes elementales de la figura 19.64, un resistor serie y uno en derivación.
