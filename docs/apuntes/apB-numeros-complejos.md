# Apéndice B: Números complejos

Desde el [capítulo 9](cap09-senoides-y-fasores.md), cada tensión, corriente, impedancia y potencia del libro es un número complejo.
Este apéndice reúne en siete páginas la aritmética necesaria para operar con ellos a mano: las tres formas de escribirlos (rectangular, polar y exponencial), las operaciones entre ellos y la fórmula de Euler, que es la que une los complejos con las senoides.
Las páginas están foliadas A-9 a A-15; en la numeración continua del libro son las pp. 911–917, que en el PDF son las 939–945 (página del PDF menos 28).

En el análisis de redes de potencia los complejos no son una herramienta auxiliar sino el idioma de todos los días, y estos apuntes muestran dónde aparece cada operación:

- los **fasores** de tensión y de corriente del capítulo 9 son complejos, casi siempre escritos en forma polar, y la fórmula de Euler es su fundamento;
- la **potencia compleja** $\mathbf{S} = \mathbf{V}\mathbf{I}^*$ del [capítulo 11](cap11-analisis-de-potencia-de-ca.md) usa el conjugado, y de ese conjugado depende el signo de la potencia reactiva;
- la **admitancia** de una línea es el inverso de su impedancia, y racionalizar ese cociente explica por qué los elementos de $\mathbf{Y}_{\text{bus}}$ ([capítulo 10](cap10-analisis-senoidal-en-estado-estable.md)) son complejos, con parte imaginaria negativa en la diagonal;
- el **operador** $a = 1\angle 120^\circ$ genera las tres fases y las componentes simétricas ([capítulo 12](cap12-circuitos-trifasicos.md));
- el **redondeo** afecta de manera distinta a cada forma: la polar conviene para multiplicar, pero una diferencia entre dos fasores casi iguales (la caída de tensión entre dos barras) calculada con valores polares redondeados puede tener un error de varios por ciento.

La sección 9.3 de los apuntes del capítulo 9 ya resume las fórmulas en una tabla; aquí se las desarrolla, se corrigen las erratas del apéndice y se agregan los usos en redes.

## Objetivos

Al terminar el apéndice se puede:

- pasar un número complejo entre las formas rectangular, polar y exponencial, eligiendo bien el cuadrante del ángulo;
- sumar, restar, multiplicar, dividir y conjugar complejos, y elegir la forma más conveniente para cada operación;
- racionalizar un cociente con el conjugado y usarlo para obtener la admitancia de una línea;
- deducir la fórmula de Euler y usarla para escribir senos y cosenos como exponenciales complejas;
- calcular potencias, raíces y logaritmos de complejos, y reconocer las raíces cúbicas de la unidad en el operador $a$;
- calcular la potencia compleja de una barra con el conjugado de la corriente e interpretar el signo de $Q$;
- estimar cuánto error deja el redondeo en un producto y en una diferencia de fasores, y saber en qué forma conviene guardar los valores.

## B.1 Representaciones de números complejos

### Forma rectangular y plano complejo

Un número complejo se escribe en **forma rectangular** como

$$
z = x + jy
\tag{B.1}
$$

con $j = \sqrt{-1}$, la **parte real** $x = \operatorname{Re}(z)$ y la **parte imaginaria** $y = \operatorname{Im}(z)$ (B.2).
Las dos partes son números reales: la parte imaginaria es $y$, no $jy$.
En circuitos se usa $j$ en lugar de la $i$ de los matemáticos, porque la $i$ ya nombra a la corriente.

Un complejo es un punto (o una flecha desde el origen) del **plano complejo**, con la parte real en el eje horizontal y la imaginaria en el vertical:

![Figura B.1: plano complejo con el eje real Re horizontal y el eje imaginario Im vertical; el punto z tiene abscisa x y ordenada jy, unido al origen 0 por un segmento de longitud r que forma el ángulo θ con el eje real.](img/apB/fig-B-1.png)

Las potencias de $j$ se repiten cada cuatro:

$$
\frac{1}{j} = -j, \quad j^2 = -1, \quad j^3 = -j, \quad j^4 = 1, \quad j^{n+4} = j^n
\tag{B.3}
$$

Multiplicar por $j$ gira el punto 90° en sentido antihorario sin cambiar su distancia al origen: por eso cuatro multiplicaciones sucesivas lo devuelven a su lugar.

### Forma polar

El mismo punto queda determinado por su distancia al origen, la **magnitud** $r = |z|$ (también llamada módulo), y por el ángulo $\theta$ que forma con el semieje real positivo, medido en sentido antihorario.
Ésa es la **forma polar**:

$$
z = |z|\angle\theta = r\angle\theta
\tag{B.4}
$$

El triángulo rectángulo de la figura B.1 da las conversiones en los dos sentidos:

$$
r = \sqrt{x^2 + y^2}, \qquad \theta = \tan^{-1}\frac{y}{x}
\tag{B.5a}
$$

$$
x = r\cos\theta, \qquad y = r\operatorname{sen}\theta
\tag{B.5b}
$$

y juntando las dos formas,

$$
z = x + jy = r\angle\theta = r\cos\theta + jr\operatorname{sen}\theta
\tag{B.6}
$$

!!! warning "Errata del libro"
    p. A-9, dice que la forma polar usa la magnitud $r$ y «el ángulo $f$»; debe decir «el ángulo $\theta$», porque es el ángulo de la figura B.1 y de las ecuaciones (B.4)–(B.6).

### El cuadrante del ángulo

La fórmula $\theta = \tan^{-1}(y/x)$ de (B.5a) es ambigua: la tangente se repite cada 180°, así que $-6 + j8$ y $6 - j8$ dan el mismo cociente $y/x = -4/3$ y la calculadora devuelve para los dos $-53.13^\circ$.
El libro resuelve la ambigüedad con cuatro casos, uno por cuadrante, escritos con $x$ e $y$ **positivos** y el signo agregado en cada caso (B.7):

| Número | Cuadrante | Ángulo |
|:--|:--|:--|
| $x + jy$ | primero | $\tan^{-1}(y/x)$ |
| $-x + jy$ | segundo | $180^\circ - \tan^{-1}(y/x)$ |
| $-x - jy$ | tercero | $180^\circ + \tan^{-1}(y/x)$ |
| $x - jy$ | cuarto | $360^\circ - \tan^{-1}(y/x)$ |

La regla práctica es más corta: se calcula el ángulo de referencia con los valores absolutos y se mira en qué cuadrante cae el punto.
Los programas lo hacen solos con la función de dos argumentos `atan2(y, x)` (en Python, `cmath.phase(z)` o `numpy.angle(z)`), que devuelve el ángulo entre $-180^\circ$ y $180^\circ$.
Un ángulo y ese mismo ángulo más o menos 360° son el mismo complejo: el cuarto cuadrante se puede escribir con $360^\circ - \alpha$, como el libro, o con $-\alpha$, que es lo habitual para los fasores (una tensión «atrasada 12°» se escribe $\angle{-12^\circ}$, no $\angle 348^\circ$).

### Forma exponencial

La tercera forma usa la misma magnitud y el mismo ángulo, escritos como exponente:

$$
z = re^{j\theta}
\tag{B.8}
$$

Que $re^{j\theta}$ sea el mismo número que $r\angle\theta$ no es una convención sino un resultado, la fórmula de Euler de la sección B.3; mientras tanto, $\angle\theta$ se puede leer como una abreviatura de $e^{j\theta}$.
El recuadro (B.9) del libro junta las tres formas con sus conversiones:

| Forma | Escritura | Conversión |
|:--|:--|:--|
| Rectangular | $z = x + jy$ | $x = r\cos\theta$, $y = r\operatorname{sen}\theta$ |
| Polar | $z = r\angle\theta$ | $r = \sqrt{x^2 + y^2}$, $\theta = \tan^{-1}(y/x)$, con el cuadrante corregido |
| Exponencial | $z = re^{j\theta}$ | las mismas que la polar |

Una nota al margen de la p. A-10 adelanta una propiedad que el capítulo 9 usa para derivar fasores: si $z = re^{j\theta}$, entonces $dz/d\theta = jz$.
Variar el ángulo mueve el punto en dirección perpendicular a la flecha, y eso es multiplicar por $j$.

### Ejemplo B.1 del libro: un número en cada cuadrante

Se pasan a forma polar y exponencial los cuatro números $\pm 6 \pm j8$, uno por cuadrante.

*Planteo.*
Los cuatro tienen la misma magnitud, $r = \sqrt{6^2 + 8^2} = 10$, y el mismo ángulo de referencia, $\alpha = \tan^{-1}(8/6) = 53.13^\circ$; sólo cambia el cuadrante.

*Solución.*

| Número | Cuadrante | Polar | Exponencial |
|:--|:--|:--|:--|
| $z_1 = 6 + j8$ | primero | $10\angle 53.13^\circ$ | $10e^{j53.13^\circ}$ |
| $z_2 = 6 - j8$ | cuarto | $10\angle 306.87^\circ = 10\angle{-53.13^\circ}$ | $10e^{-j53.13^\circ}$ |
| $z_3 = -6 + j8$ | segundo | $10\angle 126.87^\circ$ | $10e^{j126.87^\circ}$ |
| $z_4 = -6 - j8$ | tercero | $10\angle 233.13^\circ = 10\angle{-126.87^\circ}$ | $10e^{j233.13^\circ}$ |

![Figura B.2: plano complejo con ejes graduados de −8 a 8; cuatro segmentos desde el origen llegan a z1 = 6 + j8 (primer cuadrante), z2 = 6 − j8 (cuarto), z3 = −6 + j8 (segundo) y z4 = −6 − j8 (tercero), con sus magnitudes r1 a r4 y sus ángulos θ1 a θ4 medidos desde el semieje real positivo; θ2 está marcado en sentido horario.](img/apB/fig-B-2.png)

*Verificación.*
El camino inverso, (B.5b), devuelve cada número: por ejemplo, $10\cos 126.87^\circ = -6.000$ y $10\operatorname{sen}126.87^\circ = 8.000$.
En Python, `cmath.polar(-6 + 8j)` da $(10, 2.2143\,\text{rad})$, es decir $126.87^\circ$; para $z_4$ da $-126.87^\circ$, la forma equivalente del tercer cuadrante.
El error que el ejemplo quiere evitar: con la calculadora, $\tan^{-1}(8/(-6)) = -53.13^\circ$ pondría a $z_3$ en el cuarto cuadrante, que es el lugar de $z_2$.

??? example "Código del ejemplo B.1"

    === "Python"

        ```python title="ejemplo_B_1.py"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_1.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_B_1.m"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_1.m"
        ```

El ejemplo B.2 del libro (p. A-11) hace el camino inverso, de polar o exponencial a rectangular, con (B.6): $12\angle{-60^\circ} = 6 - j10.39$, $8e^{j10^\circ} = 7.878 + j1.389$ y $20e^{-j\pi/3} = 10 - j17.32$ (el ángulo puede estar en radianes).
Su inciso con magnitud negativa, $-50\angle 285^\circ = -12.94 + j48.30$, muestra que un signo menos delante equivale a sumar 180° al ángulo: es el mismo número que $50\angle 105^\circ$.

??? example "Código del ejemplo B.2"

    === "Python"

        ```python title="ejemplo_B_2.py"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_2.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_B_2.m"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_2.m"
        ```

*Libro: sección B.1, ecuaciones (B.1)–(B.9), ejemplos B.1–B.2, figuras B.1–B.2, pp. A-9–A-11.*

## B.2 Operaciones matemáticas

### Igualdad y conjugado

Dos complejos son iguales sólo si coinciden a la vez sus partes reales y sus partes imaginarias:

$$
x_1 = x_2, \qquad y_1 = y_2
\tag{B.10}
$$

Una igualdad entre complejos son, entonces, dos ecuaciones reales: es lo que permite separar una ecuación fasorial en su parte real y su parte imaginaria.
En forma polar, dos complejos son iguales si tienen la misma magnitud y ángulos que difieren en un múltiplo de 360°.

El **conjugado complejo** cambia el signo de la parte imaginaria, y con ella el del ángulo:

$$
z^* = x - jy = r\angle{-\theta} = re^{-j\theta}
\tag{B.11}
$$

En el plano complejo es la imagen de $z$ reflejada en el eje real.
Para conjugar una expresión armada con coeficientes reales basta con cambiar cada $j$ por $-j$; de ahí se deducen tres propiedades de uso frecuente:

$$
(z_1 \pm z_2)^* = z_1^* \pm z_2^*,
\qquad
(z_1 z_2)^* = z_1^* z_2^*,
\qquad
z z^* = x^2 + y^2 = r^2
$$

La última dice que un complejo por su conjugado es un número real, el cuadrado de la magnitud; además, $\operatorname{Re}(z) = (z + z^*)/2$.

Una nota al margen de la p. A-12 aclara la notación: los complejos del apéndice van en letra normal porque no representan señales del tiempo ni de la frecuencia, y la negrita queda para los fasores ($\mathbf{V}$, $\mathbf{I}$), como en el resto del libro.

### Suma y resta

Se suman y se restan por separado las partes reales y las imaginarias:

$$
z_1 + z_2 = (x_1 + x_2) + j(y_1 + y_2)
\tag{B.12}
$$

$$
z_1 - z_2 = (x_1 - x_2) + j(y_1 - y_2)
\tag{B.13}
$$

Gráficamente es la suma de flechas punta con cola, o la regla del paralelogramo.
La forma polar no admite la suma directa: para sumar $r_1\angle\theta_1 + r_2\angle\theta_2$ se pasan los dos a rectangular, se suman y, si es necesario, se vuelve a la forma polar.
Por eso la LCK y la LTK, que son sumas de fasores, se trabajan en rectangular.

!!! warning "Errata del libro"
    (B.12), p. A-12, dice $z_1 = z_2 = (x_1 + x_2) + jy_1 + y_2$; debe decir $z_1 + z_2 = (x_1 + x_2) + j(y_1 + y_2)$, porque es la suma y la parte imaginaria completa va multiplicada por $j$.

!!! warning "Errata del libro"
    (B.13), p. A-12, dice $z_1 = z_2 = (x_1 + x_2) + j(y_1 + y_2)$; debe decir $z_1 - z_2 = (x_1 - x_2) + j(y_1 - y_2)$, porque es la diferencia: las partes reales y las imaginarias se restan.

### Producto y cociente

En forma polar, el producto multiplica las magnitudes y suma los ángulos, y el cociente divide las magnitudes y resta los ángulos:

$$
z_1 z_2 = r_1 r_2\angle(\theta_1 + \theta_2)
\tag{B.14}
$$

$$
\frac{z_1}{z_2} = \frac{r_1}{r_2}\angle(\theta_1 - \theta_2)
\tag{B.16}
$$

En forma exponencial es la regla de los exponentes, $e^{j\theta_1}e^{j\theta_2} = e^{j(\theta_1 + \theta_2)}$.
En rectangular, el producto se desarrolla como el de dos binomios, con $j^2 = -1$:

$$
z_1 z_2 = (x_1 + jy_1)(x_2 + jy_2) = (x_1x_2 - y_1y_2) + j(x_1y_2 + x_2y_1)
\tag{B.15}
$$

y el cociente se **racionaliza**: se multiplican numerador y denominador por el conjugado del denominador, que lo vuelve real, $z_2 z_2^* = x_2^2 + y_2^2$:

$$
\frac{z_1}{z_2} = \frac{(x_1 + jy_1)(x_2 - jy_2)}{(x_2 + jy_2)(x_2 - jy_2)} = \frac{x_1x_2 + y_1y_2}{x_2^2 + y_2^2} + j\,\frac{x_2y_1 - x_1y_2}{x_2^2 + y_2^2}
\tag{B.18}
$$

El libro lo resume en una frase: «Si bien resulta más conveniente efectuar la suma y la resta de números complejos en forma rectangular, su producto y su cociente se llevan a cabo de mejor modo en la forma polar o exponencial» (p. A-12).
La razón es el número de operaciones: en polar, un producto es una multiplicación y una suma de ángulos; en rectangular son cuatro multiplicaciones y dos sumas, y un cociente, seis multiplicaciones, dos divisiones y tres sumas.
Cuando los datos vienen en formas mezcladas, pasar de una forma a la otra también requiere operaciones (una raíz y un arco tangente, o un seno y un coseno), y conviene elegir la forma según la operación que domina; el complemento del final muestra que esa elección también importa para el redondeo.

!!! warning "Errata del libro"
    (B.14), p. A-12, dice $z_1z_2 = r_1r_2\,/\theta_1 + \theta_2$, con una barra suelta; debe decir $z_1z_2 = r_1r_2\angle(\theta_1 + \theta_2)$, porque el ángulo del producto es la suma de los dos ángulos y no una división.

### Aplicación: la admitancia de una línea y la matriz $\mathbf{Y}_{\text{bus}}$

La línea 1-2 de la red de tres barras del capítulo 10 (datos supuestos allí) tiene impedancia serie $\mathbf{Z}_{12} = 9.6 + j32\,\Omega$.
Su admitancia, racionalizando con (B.18),

$$
\mathbf{y}_{12} = \frac{1}{9.6 + j32} = \frac{9.6 - j32}{9.6^2 + 32^2} = \frac{9.6 - j32}{1116.16}\,\text{S} = 8.6009 - j28.6697\,\text{mS}
$$

y en polar es todavía más directo: $1/(33.409\angle 73.30^\circ) = 29.932\angle{-73.30^\circ}$ mS.
Dos lecturas para las redes.
Primero, la conductancia de la línea no es $1/R$: $1/9.6\,\Omega$ serían 104 mS, y la conductancia real es $R/(R^2 + X^2) = 8.6$ mS, porque la reactancia también limita la corriente.
Segundo, el conjugado del denominador deja la parte imaginaria con el signo opuesto al de la reactancia, $-X/(R^2 + X^2)$: una línea inductiva tiene susceptancia negativa.

La matriz $\mathbf{Y}_{\text{bus}}$ se forma sumando y restando estas admitancias (capítulo 10), y por eso sus elementos son complejos: los de la diagonal, sumas de admitancias, tienen parte real positiva y parte imaginaria negativa y dominante; los de fuera de la diagonal, admitancias cambiadas de signo, tienen los signos opuestos ($-\mathbf{y}_{12} = -8.6009 + j28.6697$ mS).
Si se desprecia la resistencia, cada admitancia queda imaginaria pura, $-j/X$; es la aproximación que usa el flujo de potencia de cd de las formulaciones de optimización de topología.
Cómo se resuelve el sistema $\mathbf{Y}_{\text{bus}}\mathbf{V} = \mathbf{I}$ con estos coeficientes complejos es el tema del [apéndice A](apA-ecuaciones-simultaneas-e-inversion-de-matrices.md).

### Ejemplo B.4 del libro: formas mezcladas

Se evalúan dos expresiones (pp. A-13–A-14):

- a) $\dfrac{(2 + j5)(8e^{j10^\circ})}{2 + j4 + 2\angle{-40^\circ}}$;
- b) $\dfrac{j(3 - j4)^*}{(-1 + j6)(2 + j)^2}$.

*Planteo.*
El libro resuelve a) en polar y b) en rectangular; aquí se sigue el mismo camino y se verifica cada uno por el otro.

*a) Solución en polar.*
El numerador es un producto: $2 + j5 = 5.3852\angle 68.20^\circ$, y por $8\angle 10^\circ$ da $43.082\angle 78.20^\circ$.
El denominador es una suma, así que pasa por rectangular: $2\angle{-40^\circ} = 1.5321 - j1.2856$, y $2 + j4 + 1.5321 - j1.2856 = 3.5321 + j2.7144 = 4.4546\angle 37.54^\circ$.
El cociente:

$$
\frac{43.082\angle 78.20^\circ}{4.4546\angle 37.54^\circ} = 9.671\angle 40.66^\circ
$$

El libro da $4.454\angle 37.54^\circ$ y $9.672\angle 40.66^\circ$ porque arrastra el denominador redondeado a $3.532 + j2.714$; con una cifra más en cada paso el cociente es $9.671$, y no hay errata.

*a) Verificación en rectangular.*
El numerador es $(2 + j5)(7.8785 + j1.3892) = 8.8110 + j42.1709$; multiplicado por el conjugado del denominador, $3.5321 - j2.7144$, da $145.590 + j125.035$, y dividido por $|3.5321 + j2.7144|^2 = 19.844$ queda $7.337 + j6.301$, que es $9.671\angle 40.66^\circ$.

*b) Solución en rectangular.*
$(3 - j4)^* = 3 + j4$, y por $j$ da $-4 + j3$.
En el denominador, $(2 + j)^2 = 4 + j4 - 1 = 3 + j4$, y $(-1 + j6)(3 + j4) = -3 - j4 + j18 - 24 = -27 + j14$.
Racionalizando con el conjugado $-27 - j14$:

$$
\frac{-4 + j3}{-27 + j14} = \frac{(-4 + j3)(-27 - j14)}{27^2 + 14^2} = \frac{150 - j25}{925} = 0.1622 - j0.0270
$$

*b) Verificación en polar.*
$-4 + j3 = 5\angle 143.13^\circ$ y $-27 + j14 = 30.414\angle 152.59^\circ$; el cociente es $0.1644\angle{-9.46^\circ}$, que en rectangular es $0.1622 - j0.0270$.
`cmath` da los mismos dos resultados.

*Interpretación.*
En a) la mitad del trabajo se fue en convertir: el producto fue trivial en polar, pero la suma del denominador obligó a pasar por rectangular.
En b) todos los datos estaban en rectangular y los productos fueron breves; las conversiones habrían requerido más operaciones que el cálculo directo.

??? example "Código del ejemplo B.4"

    === "Python"

        ```python title="ejemplo_B_4.py"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_4.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_B_4.m"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_4.m"
        ```

El ejemplo B.3 del libro (pp. A-12–A-13) practica lo mismo con $A = 2 + j5$ y $B = 4 - j6$: $A^*(A + B) = (2 - j5)(6 - j) = 7 - j32$ y $(A + B)/(A - B) = (6 - j)/(-2 + j11) = -0.184 - j0.512$.

??? example "Código del ejemplo B.3"

    === "Python"

        ```python title="ejemplo_B_3.py"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_3.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_B_3.m"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_3.m"
        ```

!!! warning "Errata del libro"
    ejemplo B.3, p. A-13, dice $A - B = (2 - 4) + j5 - -6) = -2 + j11$; debe decir $A - B = (2 - 4) + j(5 - (-6)) = -2 + j11$, porque falta el paréntesis que abre la parte imaginaria.

!!! warning "Errata del libro"
    problema de práctica B.3, p. A-13, dice que el inciso b) es $D2/C^*$; debe decir $D^2/C^*$, porque la respuesta impresa, $-5.19 + j6.776$, es la del cuadrado.

!!! warning "Errata del libro"
    problema de práctica B.3, p. A-13, da para el inciso c) la respuesta $6.054 + j11.53$; debe decir $6.045 + j11.53$, porque $2CD/(C + D) = (538 + j1026)/89$.

En el último, $2CD = -62 + j106$ y $C + D = 5 + j8$, y $538/89 = 6.0449$: en la respuesta impresa están intercambiadas las dos últimas cifras de la parte real.

### Ejemplo: la potencia compleja de una barra y el signo de $Q$

Ejemplo original, sobre la red de tres barras del capítulo 10, con sus datos supuestos: fasores de pico por fase, 50 Hz.
La barra 2 quedó en $\mathbf{V}_2 = 106.274\angle{-2.844^\circ}$ kV (el $106.27\angle{-2.84^\circ}$ kV del capítulo 10 con una cifra más, la que da allí ngspice, para que los resultados de abajo se reproduzcan), y de ella cuelgan la carga $\mathbf{Z}_C = 200 + j60\,\Omega$ y el banco de capacitores $\mathbf{Y}_B = j1$ mS.

- a) Calcular la potencia compleja que absorbe la carga.
- b) Mostrar qué se obtiene si el conjugado se pone en la tensión, o si se omite.
- c) Calcular la potencia del banco y la potencia neta que la barra toma de la red.

![Esquema propio: la barra 2 de la red de tres barras del capítulo 10. Por la izquierda llegan desde el resto de la red el conductor superior, con la corriente I_C + I_B hacia la derecha, y el conductor inferior, que es la tierra; entre esos dos bornes abiertos está la tensión V2, con el + arriba. Del nodo 2 bajan en paralelo la carga, 200 Ω y j60 Ω en serie, con la corriente I_C hacia abajo, y el banco de capacitores de j1 mS, con la corriente I_B hacia abajo.](img/apB/esquema-potencia-barra-2.png)

*a) La carga.*
La corriente es un cociente, que conviene calcular en polar: $\mathbf{I}_C = \mathbf{V}_2/\mathbf{Z}_C = 106.274\angle{-2.844^\circ}\,\text{kV}/208.806\angle 16.699^\circ\,\Omega = 508.96\angle{-19.543^\circ}$ A.
Con fasores de pico la potencia compleja lleva el factor $\tfrac12$ (con fasores eficaces sería $\mathbf{S} = \mathbf{V}\mathbf{I}^*$, sin él), y el conjugado de la corriente cambia el signo de su ángulo:

$$
\mathbf{S}_C = \tfrac12\mathbf{V}_2\mathbf{I}_C^* = \tfrac12(106.274\angle{-2.844^\circ})(508.96\angle 19.543^\circ) = 27.045\angle 16.699^\circ\,\text{MVA}
$$

es decir, $\mathbf{S}_C = 25.904 + j7.771$ MVA por fase, $77.71 + j23.31$ MVA en las tres fases.
El ángulo de $\mathbf{S}$ es $\theta_v - \theta_i = 16.699^\circ$, el mismo de la impedancia ($\tan^{-1}(60/200)$): $Q > 0$ porque la carga es inductiva.
El ángulo lleva tres decimales porque $Q$ es sensible a él: con $27.045\angle 16.70^\circ$ la parte imaginaria saldría $7.772$.

*b) Dónde va el conjugado.*
Con el conjugado en la tensión, $\tfrac12\mathbf{V}_2^*\mathbf{I}_C = 25.904 - j7.771$ MVA: la misma $P$ y la $Q$ con el signo cambiado, que describiría a una carga capacitiva.
El libro, y estos apuntes, usan $\mathbf{V}\mathbf{I}^*$.
Algunos textos de sistemas de potencia escriben la ecuación de una barra como $P - jQ = \mathbf{V}^*\mathbf{I}$, que es la conjugada de $\mathbf{S} = \mathbf{V}\mathbf{I}^*$ y da el mismo $Q$; el error está en mezclar las dos escrituras.
Sin conjugado, $\tfrac12\mathbf{V}_2\mathbf{I}_C = 25.01 - j10.30$ MVA no tiene significado físico: su ángulo es $\theta_v + \theta_i$, que cambia si se cambia la referencia de ángulos.
En cambio, girar los dos fasores un mismo ángulo $\phi$ no altera $\mathbf{V}\mathbf{I}^*$, porque $e^{j\phi}$ y $e^{-j\phi}$ se cancelan: ésa es la razón de fondo del conjugado.

*c) El banco y la barra.*
Para un elemento de admitancia $\mathbf{Y}$, $\mathbf{I} = \mathbf{Y}\mathbf{V}$ y $\mathbf{S} = \tfrac12\mathbf{V}(\mathbf{Y}\mathbf{V})^* = \tfrac12|\mathbf{V}|^2\mathbf{Y}^*$, una forma que no necesita la corriente.
Para el banco, $\mathbf{Y}_B^* = -j1$ mS, y con $\tfrac12|\mathbf{V}_2|^2 = 5647$ kV²,

$$
\mathbf{S}_B = \tfrac12|\mathbf{V}_2|^2\mathbf{Y}_B^* = -j5.647\,\text{Mvar}
$$

por fase ($-j16.94$ Mvar en las tres): el signo negativo dice que el banco **entrega** potencia reactiva.
La barra toma de la red $\mathbf{S}_C + \mathbf{S}_B = 25.904 + j2.124$ MVA por fase, $77.71 + j6.37$ MVA en total: el banco compensa el 73 % de la reactiva de la carga.

*Verificación.*
La misma fórmula aplicada a la carga, con $\mathbf{Y}_C^* = (1/\mathbf{Z}_C)^* = 4.5872 + j1.3761$ mS, da otra vez $5647 \times (4.5872 + j1.3761) \times 10^{-3} = 25.904 + j7.771$ MVA, y también $\tfrac12|\mathbf{I}_C|^2\mathbf{Z}_C = \tfrac12(508.96)^2(200 + j60)$ VA; NumPy confirma los tres valores con las tensiones del capítulo 10 recalculadas.

*Interpretación.*
En un flujo de potencia los datos de cada barra son $P$ y $Q$, y la ecuación de la barra $k$ es $\mathbf{S}_k = \mathbf{V}_k\mathbf{I}_k^*$ con $\mathbf{I}_k = \sum_m Y_{km}\mathbf{V}_m$ (valores eficaces): el conjugado de la fila $k$ de $\mathbf{Y}_{\text{bus}}$ aparece en cada una de esas ecuaciones.
El conjugado hace que la ecuación no sea analítica en $\mathbf{V}$ (no se puede derivar como una función de una variable compleja), y por eso los programas la separan en partes real e imaginaria, con (B.10), antes de aplicar el método de Newton.

*Libro: sección B.2, ecuaciones (B.10)–(B.18), ejemplos B.3–B.4, problemas de práctica B.3–B.4, pp. A-12–A-14.*

## B.3 Fórmula de Euler

### La deducción por series

El libro obtiene la fórmula comparando tres series de potencias.
La de la exponencial,

$$
e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!} + \cdots
\tag{B.19}
$$

vale también para un exponente imaginario; con $x = j\theta$ y las potencias de $j$ de (B.3), los signos siguen el ciclo $1, j, -1, -j$:

$$
e^{j\theta} = 1 + j\theta - \frac{\theta^2}{2!} - j\frac{\theta^3}{3!} + \frac{\theta^4}{4!} + j\frac{\theta^5}{5!} - \cdots
\tag{B.20}
$$

Los términos reales de (B.20) son los de la serie del coseno, y los imaginarios, sin la $j$, los de la del seno (B.21):

$$
\cos\theta = 1 - \frac{\theta^2}{2!} + \frac{\theta^4}{4!} - \frac{\theta^6}{6!} + \cdots,
\qquad
\operatorname{sen}\theta = \theta - \frac{\theta^3}{3!} + \frac{\theta^5}{5!} - \frac{\theta^7}{7!} + \cdots
$$

Al formar $\cos\theta + j\operatorname{sen}\theta$ con esas dos series (B.22) se obtiene término a término (B.20), y queda la **fórmula de Euler**:

$$
e^{j\theta} = \cos\theta + j\operatorname{sen}\theta
\tag{B.23}
$$

con $\theta$ en radianes, como en toda serie de potencias.
Un control numérico: para $\theta = \pi/3$, la serie (B.20) cortada en 4 términos da $0.452 + j0.856$, en 8 términos $0.49996 + j0.86602$, y en 10 coincide con $\cos 60^\circ + j\operatorname{sen}60^\circ = 0.5 + j0.866$ en seis cifras.

La fórmula de Euler es la que justifica la forma exponencial (B.8): $re^{j\theta} = r\cos\theta + jr\operatorname{sen}\theta$, que es (B.6).
También explica la regla del producto (B.14), porque los ángulos de un producto de exponenciales se suman.

### Consecuencias

Leyendo las partes real e imaginaria de (B.23):

$$
\cos\theta = \operatorname{Re}(e^{j\theta}), \qquad \operatorname{sen}\theta = \operatorname{Im}(e^{j\theta})
\tag{B.24}
$$

y como $\cos^2\theta + \operatorname{sen}^2\theta = 1$, $|e^{j\theta}| = 1$ para todo $\theta$: la exponencial imaginaria es un punto del círculo unitario, y multiplicar por ella gira sin cambiar la magnitud.
Cambiando $\theta$ por $-\theta$ (el coseno es par y el seno impar),

$$
e^{-j\theta} = \cos\theta - j\operatorname{sen}\theta
\tag{B.25}
$$

que es el conjugado de $e^{j\theta}$.
Sumando y restando (B.23) y (B.25) se despejan el coseno y el seno:

$$
\cos\theta = \frac{1}{2}\left(e^{j\theta} + e^{-j\theta}\right)
\tag{B.26}
$$

$$
\operatorname{sen}\theta = \frac{1}{2j}\left(e^{j\theta} - e^{-j\theta}\right)
\tag{B.27}
$$

Un coseno es la suma de dos flechas que giran en sentidos opuestos, conjugadas entre sí, cuya suma queda siempre sobre el eje real.

!!! warning "Errata del libro"
    p. A-15, dice que (B.27) se obtiene al restar la ecuación (B.24) de la (B.23); debe decir la ecuación (B.25), porque es la que contiene $e^{-j\theta}$.

### Identidades útiles

El libro cierra el apéndice con una lista de identidades para $z = x + jy = r\angle\theta$; agrupadas por tema:

| Tema | Identidad | Comentario |
|:--|:--|:--|
| Magnitud | $zz^* = x^2 + y^2 = r^2$ | el producto por el conjugado es real |
| Potencia | $z^n = r^n\angle n\theta = r^ne^{jn\theta} = r^n(\cos n\theta + j\operatorname{sen}n\theta)$ | fórmula de De Moivre |
| Raíz cuadrada | $\sqrt{z} = \sqrt{r}\,e^{j\theta/2} = \sqrt{r}\angle\theta/2$ | la otra raíz es su opuesta, $\sqrt{r}\angle(\theta/2 + 180^\circ)$ |
| Raíces $n$-ésimas | $z^{1/n} = r^{1/n}\angle\left(\dfrac{\theta}{n} + \dfrac{2\pi k}{n}\right)$, $k = 0, 1, \dots, n-1$ | $n$ raíces repartidas cada $360^\circ/n$ |
| Logaritmo | $\ln(re^{j\theta}) = \ln r + j\theta + j2k\pi$, $k$ entero | tiene infinitos valores |
| Valores especiales | $1/j = -j$, $e^{\pm j\pi} = -1$, $e^{\pm j2\pi} = 1$, $e^{\pm j\pi/2} = \pm j$ | |
| Exponencial compleja | $\operatorname{Re}(e^{(\alpha + j\omega)t}) = e^{\alpha t}\cos\omega t$, $\operatorname{Im}(e^{(\alpha + j\omega)t}) = e^{\alpha t}\operatorname{sen}\omega t$ | senoide amortiguada |

En la fórmula de las raíces el término $2\pi k/n$ está en radianes; si $\theta$ se da en grados, se suma $360^\circ k/n$, como hace la respuesta del problema de práctica B.5.

!!! warning "Errata del libro"
    identidades útiles, p. A-15, dice $(\;e^{(\alpha + j\omega)t}) = \operatorname{Im}(e^{\alpha t}e^{j\omega t})$, sin el operador del primer miembro; debe decir $\operatorname{Im}(e^{(\alpha + j\omega)t}) = \operatorname{Im}(e^{\alpha t}e^{j\omega t})$, porque es la parte imaginaria la que da $e^{\alpha t}\operatorname{sen}\omega t$.

El ejemplo B.5 del libro (p. A-15) aplica la potencia y la raíz a $A = 6 + j8 = 10\angle 53.13^\circ$: $\sqrt{A} = 3.162\angle 26.57^\circ$ y $A^4 = 10^4\angle 212.52^\circ$.
El libro escribe $26.56^\circ$: la mitad del $53.13^\circ$ impreso es $26.565^\circ$, que admite los dos redondeos, y el ángulo exacto, $26.5651^\circ$, redondea a $26.57^\circ$; no es una errata.
Como control en rectangular, $A^2 = -28 + j96$ y $A^4 = (A^2)^2 = -8432 - j5376$, que es $10\,000\angle{-147.48^\circ}$, el mismo ángulo que $212.52^\circ$.

??? example "Código del ejemplo B.5"

    === "Python"

        ```python title="ejemplo_B_5.py"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_5.py"
        ```

    === "Octave"

        ```matlab title="ejemplo_B_5.m"
        --8<-- "docs/apuntes/src/apB/ejemplo_B_5.m"
        ```

### De la fórmula de Euler a los fasores

Con (B.24), una senoide es la parte real de una exponencial compleja:

$$
V_m\cos(\omega t + \phi) = \operatorname{Re}\left(V_me^{j\phi}e^{j\omega t}\right) = \operatorname{Re}\left(\mathbf{V}e^{j\omega t}\right),
\qquad
\mathbf{V} = V_m\angle\phi
$$

Ésa es la definición de fasor del capítulo 9: $\mathbf{V}$ guarda la amplitud y la fase, y $e^{j\omega t}$, común a todas las tensiones y corrientes de un circuito de una sola frecuencia, se sobreentiende.
Derivar respecto del tiempo multiplica la exponencial por $j\omega$ (la nota de la p. A-10, $dz/d\theta = jz$, con $\theta = \omega t$), y por eso en el dominio fasorial un inductor es $j\omega L$ y un capacitor $1/(j\omega C)$.
Por ejemplo, la tensión de la barra B del capítulo 9, $\mathbf{V}_B = 105.2\angle{-12^\circ}$ kV a 50 Hz, tiene derivada de fasor $j\omega\mathbf{V}_B = 33.05\angle 78^\circ$ MV/s: la misma amplitud multiplicada por $\omega = 314.16$ rad/s y adelantada 90°.
La exponencial con $\alpha \neq 0$ de la tabla anterior es la senoide amortiguada, y $s = \alpha + j\omega$ es la frecuencia compleja que el libro usa más adelante con la transformada de Laplace.

### Ejemplo: el operador $a$ y la tensión de línea

Ejemplo original, con los datos supuestos de los capítulos 9 y 11: una red trifásica de 132 kV entre fases, secuencia positiva (abc), con $\mathbf{V}_{an} = 76.21\angle 0^\circ$ kV eficaces como referencia.

- a) Mostrar que $1$, $a = 1\angle 120^\circ$ y $a^2$ son las tres raíces cúbicas de 1, y deducir $1 + a + a^2 = 0$.
- b) Escribir las tres tensiones de fase con el operador y la tensión de línea $\mathbf{V}_{ab}$.
- c) Si la fase $b$ baja un 3 % de magnitud, calcular sus componentes simétricas.

*a) Las raíces cúbicas de 1.*
Con la fórmula de las raíces para $z = 1 = 1\angle 0^\circ$ y $n = 3$, las raíces son $1\angle 0^\circ$, $1\angle 120^\circ$ y $1\angle 240^\circ$, es decir $1$, $a$ y $a^2$.
En rectangular, $a = -\tfrac12 + j\tfrac{\sqrt3}{2}$ y $a^2 = -\tfrac12 - j\tfrac{\sqrt3}{2}$.
Sumando, las partes reales dan $1 - \tfrac12 - \tfrac12 = 0$ y las imaginarias se cancelan:

$$
1 + a + a^2 = 0
$$

Otra forma de verlo: $(1 - a)(1 + a + a^2) = 1 - a^3 = 0$, y como $a \neq 1$, el segundo factor es nulo.
Del mismo cálculo se obtienen otras identidades útiles: $a^3 = 1$, $a^2 = a^* = 1/a$ (el conjugado de un número de magnitud 1 es su inverso), $a - a^2 = j\sqrt3$ y $1 - a^2 = \tfrac32 + j\tfrac{\sqrt3}{2} = \sqrt3\angle 30^\circ$.

![Gráfica propia en dos paneles. A la izquierda, el círculo unitario con tres flechas desde el origen: 1 sobre el eje real, a = 1∠120° y a² = 1∠240°. A la derecha, las mismas tres flechas puestas punta con cola, 1, luego +a y luego +a², que forman un triángulo equilátero y vuelven al origen: 1 + a + a² = 0.](img/apB/grafica-operador-a.png)

*b) Tensiones de fase y de línea.*
Multiplicar por $a^2$ atrasa 120°, y por $a$ adelanta 120°, así que la secuencia positiva es

$$
\mathbf{V}_{an} = 76.21\angle 0^\circ,
\qquad
\mathbf{V}_{bn} = a^2\mathbf{V}_{an} = 76.21\angle{-120^\circ},
\qquad
\mathbf{V}_{cn} = a\mathbf{V}_{an} = 76.21\angle 120^\circ\,\text{kV}
$$

y su suma es $(1 + a^2 + a)\mathbf{V}_{an} = 0$, la propiedad de un conjunto balanceado del capítulo 12.
La tensión de línea es una resta, pero con el operador se vuelve un producto:

$$
\mathbf{V}_{ab} = \mathbf{V}_{an} - \mathbf{V}_{bn} = (1 - a^2)\mathbf{V}_{an} = \sqrt3\angle 30^\circ \cdot 76.21\angle 0^\circ = 132.0\angle 30^\circ\,\text{kV}
$$

Es la relación del capítulo 12: la tensión de línea es $\sqrt3$ veces la de fase y la adelanta 30°.
Del mismo modo, $\mathbf{V}_{bc} = a^2\mathbf{V}_{ab} = 132.0\angle{-90^\circ}$ y $\mathbf{V}_{ca} = a\mathbf{V}_{ab} = 132.0\angle 150^\circ$ kV.

*c) Componentes simétricas de un desbalance pequeño.*
Con $\mathbf{V}_{bn} = 0.97\,a^2\mathbf{V}_{an}$, las fórmulas de Fortescue del capítulo 12 dan, usando $a^3 = 1$ y $1 + a + a^2 = 0$ para simplificar:

$$
\mathbf{V}_0 = \tfrac13(\mathbf{V}_{an} + \mathbf{V}_{bn} + \mathbf{V}_{cn}) = -0.01\,a^2\mathbf{V}_{an} = 0.762\angle 60^\circ\,\text{kV}
$$

$$
\mathbf{V}_1 = \tfrac13(\mathbf{V}_{an} + a\mathbf{V}_{bn} + a^2\mathbf{V}_{cn}) = 0.99\,\mathbf{V}_{an} = 75.45\angle 0^\circ\,\text{kV}
$$

$$
\mathbf{V}_2 = \tfrac13(\mathbf{V}_{an} + a^2\mathbf{V}_{bn} + a\mathbf{V}_{cn}) = -0.01\,a\mathbf{V}_{an} = 0.762\angle{-60^\circ}\,\text{kV}
$$

Por ejemplo, en $\mathbf{V}_1$: $a\mathbf{V}_{bn} = 0.97\,a^3\mathbf{V}_{an} = 0.97\,\mathbf{V}_{an}$ y $a^2\mathbf{V}_{cn} = a^3\mathbf{V}_{an} = \mathbf{V}_{an}$, así que la suma es $2.97\,\mathbf{V}_{an}$.
El desbalance, $|\mathbf{V}_2|/|\mathbf{V}_1|$, es del 1.0 %.

*Verificación.*
Con `cmath`, $1 + a + a^2$ da $10^{-16}$ (cero de máquina), $|1 - a^2| = 1.7321$ con ángulo $30.000^\circ$, y las tensiones de línea y las tres componentes coinciden con las de arriba; la suma $\mathbf{V}_0 + \mathbf{V}_1 + \mathbf{V}_2$ devuelve $\mathbf{V}_{an}$.

*Interpretación.*
El operador $a$ convierte cada giro de 120° en una multiplicación, y sus identidades reemplazan restas de fasores por productos exactos.
Por eso la matriz de componentes simétricas es tan simple, y por eso las redes de secuencia de un estudio de cortocircuito se forman con la misma aritmética de esta sección.

*Libro: sección B.3, ecuaciones (B.19)–(B.27), identidades útiles, ejemplo B.5, problema de práctica B.5, pp. A-14–A-15.*

## Complemento: redondeo, forma polar y caídas de tensión

### Cómo se propaga el error en cada operación

En un **producto** o un cociente en polar, las magnitudes se multiplican y los ángulos se suman: los errores relativos de las magnitudes se suman, y los errores de los ángulos también.
Si cada dato tiene un error de una parte en mil, el resultado tiene un error de unas pocas partes en mil: el producto no amplifica el redondeo.

En una **resta**, en cambio, se suman los errores **absolutos**, y el error relativo del resultado es ese error absoluto dividido por la diferencia.
Si los dos fasores son casi iguales, la diferencia es pequeña y el error relativo crece en la proporción $|\mathbf{V}|/|\Delta\mathbf{V}|$.
Es el caso de las tensiones de dos barras vecinas de una red: magnitudes cercanas al nominal y ángulos que difieren en pocos grados, cuya diferencia es la que determina la corriente de la línea que las une.

La forma polar agrega un problema propio.
Redondear un ángulo en $\delta\theta$ mueve la punta del fasor $r\,\delta\theta$ (en radianes) en dirección perpendicular a él: en una barra de 106 kV, redondear el ángulo a la décima de grado (un error de hasta 0.05°) la mueve hasta 0.093 kV, más que redondear la magnitud a la décima de kV.
En dos barras con ángulos distintos, la caída de tensión es casi perpendicular a los fasores, que es la dirección en que actúa el error del ángulo redondeado.

### Ejemplo: la caída de tensión entre dos barras

Ejemplo original, sobre la red de tres barras del capítulo 10 (datos supuestos allí; fasores de pico por fase).
Las tensiones de las barras 2 y 3 son $\mathbf{V}_2 = 106.27\angle{-2.84^\circ}$ y $\mathbf{V}_3 = 107.94\angle{-0.56^\circ}$ kV, y la línea que las une tiene $\mathbf{y}_{23} = 13.7615 - j45.8716$ mS.
Se pide la caída $\mathbf{V}_2 - \mathbf{V}_3$ y la corriente $\mathbf{I}_{23} = \mathbf{y}_{23}(\mathbf{V}_2 - \mathbf{V}_3)$, calculadas a partir de valores redondeados en polar y en rectangular, y compararlas con el valor sin redondear.

![Esquema propio: la línea 2-3 de la red de tres barras del capítulo 10, de 50 km, con 6 Ω y j20 Ω en serie entre los nodos 2 y 3, e y23 = 13.7615 − j45.8716 mS. La corriente I23 va del nodo 2 al nodo 3, y la caída V2 − V3 sobre la línea tiene el + del lado del nodo 2. Debajo de cada nodo, un borne de tierra y la tensión de la barra con el + arriba: V2 = 106.27∠−2.84° kV y V3 = 107.94∠−0.56° kV.](img/apB/esquema-linea-2-3.png)

*Planteo.*
La resta exige pasar a rectangular, con (B.6); lo que cambia de un caso a otro es con cuántas cifras se escribieron los datos.
El valor de referencia se obtiene al resolver la red con NumPy, sin redondeo.

*Solución.*

| Datos | $\mathbf{V}_2 - \mathbf{V}_3$ (kV) | Error relativo | $\mathbf{I}_{23}$ (A) |
|:--|:--|:--|:--|
| Sin redondear | $-1.7949 - j4.2211 = 4.5869\angle{-113.04^\circ}$ | — | $219.67\angle 173.66^\circ$ |
| Polar, ángulo con 0.01°: $106.27\angle{-2.84^\circ}$, $107.94\angle{-0.56^\circ}$ | $4.5772\angle{-113.09^\circ}$ | 0.23 % | $219.21\angle 173.61^\circ$ |
| Polar, ángulo con 0.1°: $106.3\angle{-2.8^\circ}$, $107.9\angle{-0.6^\circ}$ | $4.4123\angle{-112.96^\circ}$ | 3.81 % | $211.31\angle 173.74^\circ$ |
| Rectangular con 0.1 kV: $106.1 - j5.3$, $107.9 - j1.1$ | $4.5695\angle{-113.20^\circ}$ | 0.47 % | $218.84\angle 173.50^\circ$ |
| Rectangular con 0.001 kV: $106.143 - j5.274$, $107.938 - j1.053$ | $4.5868\angle{-113.04^\circ}$ | menos de 0.01 % | $219.67\angle 173.66^\circ$ |

El error relativo es el del complejo, $|\Delta\mathbf{V}_{\text{aprox}} - \Delta\mathbf{V}|/|\Delta\mathbf{V}|$.
La primera fila es la diferencia de las tensiones en rectangular con cuatro decimales del capítulo 10 ($106.1429 - j5.2738$ y $107.9378 - j1.0527$ kV), que se apartan de la solución exacta menos de 0.0001 kV.
Las caídas llevan cuatro decimales para que la corriente se reproduzca a partir de ellas: con $|\mathbf{y}_{23}| = 47.891$ mS, $4.577 \times 47.891 = 219.20$ y no $219.21$.
Con datos de cuatro cifras, la forma polar da la caída y la corriente de la línea con un error de casi el 4 %; la rectangular, con la misma cantidad de cifras, menos del 0.5 %.

Separando las dos fuentes de error del caso polar con una décima: con las magnitudes exactas y sólo los ángulos redondeados, el error es del 3.5 %; con los ángulos exactos y sólo las magnitudes redondeadas, del 1.5 %.
La causa principal es el ángulo.
Si además se redondean a tres decimales el seno y el coseno de la conversión (B.6), el caso polar con 0.01°, que daba 0.23 %, pasa a 0.50 %.

Como contraste, el producto con los mismos datos de cuatro cifras conserva la precisión: la potencia de la carga del ejemplo de la sección B.2, calculada con $106.3\angle{-2.8^\circ}$ kV y $509.0\angle{-19.5^\circ}$ A, da $25.912 + j7.774$ MVA, un 0.03 % del valor exacto.

![Gráfica propia en dos paneles. A la izquierda, los fasores V2 = 106.27∠−2.84° kV y V3 = 107.94∠−0.56° kV desde el origen, casi superpuestos, y entre sus puntas la flecha corta de la caída V2 − V3, de 4.587 kV. A la derecha, barras horizontales con el error relativo del resultado: resta en polar con ángulos a 0.01°, 0.23 %; resta en polar con ángulos a 0.1°, 3.81 %; resta en rectangular con 0.1 kV, 0.47 %; producto V I* en polar con ángulos a 0.1°, 0.03 %.](img/apB/grafica-redondeo-caida.png)

*Verificación.*
Todas las filas se recalcularon con `cmath.rect` a partir de los valores redondeados y se compararon con la solución de NumPy de la red completa; la fila sin redondear reproduce la corriente $\mathbf{I}_{23} = 219.67\angle 173.66^\circ$ A del capítulo 10.
Es lo mismo que señala el [apéndice A](apA-ecuaciones-simultaneas-e-inversion-de-matrices.md): para reproducir esa corriente hacen falta las tensiones en rectangular con tres decimales (la última fila), y las polares con dos decimales dan 219.21 A (la segunda).
El factor de amplificación es $|\mathbf{V}_2|/|\mathbf{V}_2 - \mathbf{V}_3| = 106.27/4.587 = 23.2$: un redondeo que en la tensión es del orden de 0.1 % aparece multiplicado por unas 20 veces en la caída.

*Interpretación.*
El flujo por una línea depende de la diferencia de tensiones, y esa diferencia es la parte más frágil de cualquier cálculo hecho con datos redondeados.
En los programas el problema no aparece, porque guardan cada tensión como un complejo en rectangular con unas 16 cifras y la amplificación de 23 deja más de 14; aparece al trabajar a mano o con valores copiados de un informe.
Los apuntes del capítulo 11 encuentran el mismo efecto en la potencia reactiva de una línea, que también es una diferencia de dos números grandes.
Reglas prácticas: guardar los valores intermedios con todas sus cifras, hacer las restas en rectangular, dar los ángulos con al menos dos decimales cuando se los vaya a restar, y redondear sólo el resultado final.

## Resumen

| Tema | Idea o fórmula | Libro |
|:--|:--|:--|
| Tres formas | $z = x + jy = r\angle\theta = re^{j\theta}$ | (B.1), (B.4), (B.8), (B.9) |
| Conversiones | $r = \sqrt{x^2 + y^2}$, $\theta = \tan^{-1}(y/x)$ con el cuadrante corregido; $x = r\cos\theta$, $y = r\operatorname{sen}\theta$ | (B.5)–(B.7) |
| Potencias de $j$ | $j^2 = -1$, $1/j = -j$, se repiten cada cuatro; multiplicar por $j$ gira 90° | (B.3) |
| Conjugado | $z^* = x - jy = r\angle{-\theta}$; $zz^* = r^2$ | (B.11) |
| Suma y resta | en rectangular, parte por parte | (B.12), (B.13) |
| Producto y cociente | en polar: magnitudes multiplicadas o divididas, ángulos sumados o restados; en rectangular, racionalizar con $z_2^*$ | (B.14)–(B.18) |
| Fórmula de Euler | $e^{j\theta} = \cos\theta + j\operatorname{sen}\theta$; $\cos\theta = \tfrac12(e^{j\theta} + e^{-j\theta})$, $\operatorname{sen}\theta = \tfrac{1}{2j}(e^{j\theta} - e^{-j\theta})$ | (B.23)–(B.27) |
| Potencias y raíces | $z^n = r^n\angle n\theta$; $n$ raíces $r^{1/n}\angle(\theta + 360^\circ k)/n$ | identidades útiles |
| Fasor | $v(t) = \operatorname{Re}(\mathbf{V}e^{j\omega t})$; derivar es multiplicar por $j\omega$ | capítulo 9 |
| Admitancia | $1/(R + jX) = (R - jX)/(R^2 + X^2)$: elementos complejos de $\mathbf{Y}_{\text{bus}}$ | capítulo 10 |
| Potencia compleja | $\mathbf{S} = \mathbf{V}\mathbf{I}^* = \lvert\mathbf{V}\rvert^2\mathbf{Y}^*$ (eficaces); el conjugado fija el signo de $Q$ | capítulo 11 |
| Operador $a$ | $a = 1\angle 120^\circ$, $a^3 = 1$, $1 + a + a^2 = 0$, $1 - a^2 = \sqrt3\angle 30^\circ$ | capítulo 12 |
| Redondeo | el producto conserva el error relativo; la resta lo multiplica por $\lvert\mathbf{V}\rvert/\lvert\Delta\mathbf{V}\rvert$ | complemento |

Ideas que conviene retener:

- Sumar y restar en rectangular, multiplicar y dividir en polar; las conversiones también cuestan, y se elige la forma por la operación que domina.
- El ángulo que devuelve $\tan^{-1}(y/x)$ se debe ubicar en su cuadrante; `atan2` lo hace directamente.
- La fórmula de Euler une las tres formas y es la base de los fasores.
- El conjugado de la corriente en $\mathbf{S} = \mathbf{V}\mathbf{I}^*$ hace que la potencia no dependa de la referencia de ángulos y que una carga inductiva tenga $Q > 0$.
- Una caída de tensión entre barras es la resta de dos fasores casi iguales: se calcula en rectangular y con todas las cifras.

## Para practicar

El apéndice no tiene problemas al final; sus ejercicios son los cinco problemas de práctica, con su respuesta impresa:

| Problema | Qué pide | Comentario |
|:--|:--|:--|
| Práctica B.1, p. A-11 | cuatro números a polar y exponencial | uno por cuadrante, como el ejemplo B.1; respuestas $5\angle 306.9^\circ$, $13\angle 67.38^\circ$, $9.487\angle 251.6^\circ$, $7.071\angle 171.9^\circ$ |
| Práctica B.2, p. A-11 | cuatro números a rectangular | incluye una magnitud negativa, $-8\angle 210^\circ = 6.928 + j4$ |
| Práctica B.3, p. A-13 | operaciones con conjugados | el inciso b) es $D^2/C^*$ y la respuesta de c) es $6.045 + j11.53$ (ver las erratas de la sección B.2) |
| Práctica B.4, p. A-14 | dos fracciones en formas mezcladas | la respuesta de b), $2.759\angle{-287.6^\circ}$, es el mismo número que $2.759\angle 72.4^\circ$ |
| Práctica B.5, p. A-15 | tres raíces cúbicas y el logaritmo | el logaritmo usa el ángulo $306.87^\circ = 5.356$ rad; con $-53.13^\circ$ queda $1.609 - j0.927 + j2n\pi$, que es lo mismo |

Conviene resolver cada uno a mano en la forma que convenga y comprobarlo con `cmath` o NumPy, con atención al cuadrante de cada ángulo.

En el capítulo 9, los problemas de la sección 9.3 (pp. 404–405) ejercitan esta aritmética:

- 9.7, que pide demostrar la fórmula de Euler (un camino distinto del de las series: derivar $f(\phi) = \cos\phi + j\operatorname{sen}\phi$ y ver que $f' = jf$ con $f(0) = 1$);
- 9.8, 9.9, 9.10 y 9.13, con expresiones en formas mezcladas, como el ejemplo B.4;
- 9.12, con conjugados de sumas y diferencias;
- 9.14, que incluye una raíz cuadrada de un complejo, y 9.15, con determinantes de coeficientes complejos (el método del apéndice A);
- 9.17, 9.19 y 9.21, que suman senoides de la misma frecuencia: una suma de fasores, en rectangular.

El problema 9.92, sobre la impedancia característica y la constante de propagación de una línea de transmisión, necesita raíces cuadradas de complejos y es el más cercano al uso en redes.

El apéndice no tiene página de ejercicios resueltos; las respuestas de estos problemas del capítulo 9, con el método de cada una, están en las [respuestas del capítulo 9](../respuestas/cap09-senoides-y-fasores.md).
