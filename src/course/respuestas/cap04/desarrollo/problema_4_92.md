*Planteo.*
La fuente de 220 V (con el $+$ arriba) alimenta, por el resistor de 2 kΩ, el vértice superior $T$ del puente; de $T$ salen 3 kΩ hasta el terminal $a$ y 6 kΩ hasta el terminal $b$, y de $a$ y $b$ bajan 5 kΩ y 10 kΩ hasta el vértice inferior, unido al $-$ de la fuente, que se toma como referencia.
El puente está equilibrado si $v_a = v_b$.
Después, con 18 kΩ en lugar de 10 kΩ, la carga que absorbe la máxima potencia entre $a$ y $b$ es $R_{Th}$, con el resistor de 2 kΩ dentro del equivalente; las resistencias van en kΩ y las corrientes en mA.

*Ecuaciones.*
Equilibrio: los dos lados son divisores de $v_T$, así que basta comparar los productos cruzados, $3 \cdot 10$ y $6 \cdot 5$.
Con 18 kΩ, la fuente ve $2 + (3 + 5) \parallel (6 + 18)$, y cada lado es un divisor de $v_T$:

$$
v_T = 220\,\frac{8 \parallel 24}{2 + 8 \parallel 24},
\qquad
V_{Th} = v_T\left(\frac{5}{8} - \frac{18}{24}\right)
$$

Para $R_{Th}$, con la fuente en cortocircuito $T$ queda unido a tierra por 2 kΩ y la red no es serie-paralelo; se inyecta 1 mA en $a$ que sale por $b$, y la LCK en $a$, $b$ y $T$ es

$$
1 = \frac{v_a}{5} + \frac{v_a - v_T}{3},
\qquad
-1 = \frac{v_b}{18} + \frac{v_b - v_T}{6},
\qquad
\frac{v_a - v_T}{3} + \frac{v_b - v_T}{6} = \frac{v_T}{2}
$$

*Solución.*
$3 \cdot 10 = 6 \cdot 5 = 30$: el puente está equilibrado.
Con 18 kΩ, $8 \parallel 24 = 6\,\text{k}\Omega$, $v_T = 165\,\text{V}$, $v_a = 103.125\,\text{V}$, $v_b = 123.75\,\text{V}$ y $V_{Th} = -20.625\,\text{V}$.
Con la fuente de prueba, $v_a = 1.7578125\,\text{V}$, $v_b = -4.640625\,\text{V}$ y $v_T = -0.1875\,\text{V}$:

$$
R = R_{Th} = v_a - v_b = 6.3984375\,\text{k}\Omega,
\qquad
p_{\text{máx}} = \frac{20.625^2}{4 \cdot 6.3984375} = 16.6209\,\text{mW}
$$

*Verificación.*
Con $a$ unido a $b$ en un nodo $x$, la LCK en $x$ y en $T$ da $v_x = 108.791\,\text{V}$ y $v_T = 164.396\,\text{V}$.
Por el cortocircuito pasan, de $a$ a $b$, $(164.396 - 108.791)/3 - 108.791/5 = -3.22344\,\text{mA}$, igual a $V_{Th}/R_{Th} = -20.625/6.3984375$.
