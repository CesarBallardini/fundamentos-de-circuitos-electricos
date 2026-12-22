*Planteo.*
Errata del enunciado: la escalera termina en R, pero los pesos 1/2, 1/4, 1/8, 1/16 requieren 2R; la palabra de b) tiene seis bits; se dan las dos escaleras y se toma la palabra de cuatro bits.
La figura 5.103 es un CDA en escalera: la columna de resistores $R$ une los nodos $a$ (la entrada inversora del amplificador, con $R_f$ a la salida), $b$, $c$ y $d$, y baja de $d$ a tierra por un último $R$; cada bit $V_k$ entra por $2R$ a su nodo ($V_1$ a $a$, …, $V_4$ a $d$).
Se pide a) la expresión de $-V_o$ y b) $\lvert V_o \rvert$ con $R_f = 12\,\text{k}\Omega$ y $R = 10\,\text{k}\Omega$ para las palabras 1011 y 0101, con el amplificador ideal.

*Ecuaciones.*
El nodo $a$ es una tierra virtual: $-V_o = R_f\,i_a$, donde $i_a$ es la corriente que llega a $a$ por el $2R$ de $V_1$ y por el $R$ que viene de $b$:

$$
-V_o = R_f\left(\frac{V_1}{2R} + \frac{v_b}{R}\right)
$$

Por superposición, $v_b$ es la suma de los aportes de $V_2$, $V_3$ y $V_4$, cada uno con los demás bits en 0 (sus $2R$ a tierra); cada aporte sale de reducir la escalera en serie y paralelo y de los divisores de tensión.

*Solución.*
a) En unidades de $R$: desde $b$, hacia $a$ hay $R$ y hacia abajo $1 + 2 \parallel (1 + 2 \parallel 1) = 21/11$; con el $2R$ de $V_2$, $v_b = V_2 \cdot \dfrac{1 \parallel 21/11}{2 + 1 \parallel 21/11} = V_2 \cdot \dfrac{21/32}{85/32} = \dfrac{21}{85}V_2$.
$V_3$ ve en $c$ dos ramas de $5/3$ (hacia arriba y hacia abajo), en paralelo $5/6$: $v_c = V_3 \cdot (5/6)/(17/6) = 5V_3/17$, y el divisor hacia $b$ da $v_b = v_c \cdot (2/3)/(5/3) = 10V_3/85$.
$V_4$ ve en $d$ el $R$ final en paralelo con $21/11$ hacia arriba, $21/32$: $v_d = 21V_4/85$, $v_c = v_d \cdot 10/21$ y $v_b = v_c \cdot 2/5 = 4V_4/85$.
Entonces

$$
-V_o = \frac{R_f}{R}\left(\frac{V_1}{2} + \frac{21V_2}{85} + \frac{10V_3}{85} + \frac{4V_4}{85}\right)
$$

Con un $2R$ al final en lugar de $R$, cada nodo ve $R$ hacia abajo ($2R \parallel 2R$), cada nodo divide por dos la tensión del de abajo y resulta la fórmula del enunciado, $-V_o = R_f\,(V_1/2R + V_2/4R + V_3/8R + V_4/16R)$.

b) Con $R_f/R = 1.2$, con la escalera de la figura:

$$
1011:\ 1.2\left(\frac{1}{2} + \frac{10}{85} + \frac{4}{85}\right) = 0.797647\,\text{V},
\qquad
0101:\ 1.2\,\frac{21 + 4}{85} = 0.352941\,\text{V}
$$

Con $2R$ al final: $1.2\,(1/2 + 1/8 + 1/16) = 0.825\,\text{V}$ para 1011 y $1.2\,(1/4 + 1/16) = 0.375\,\text{V}$ para 0101.

*Verificación.*
El análisis nodal de la escalera de la figura con la palabra 1011 da $v_b = 0.1647059\,\text{V} = 14/85\,\text{V}$, $v_c = 0.4117647\,\text{V}$ y $v_d = 0.3647059\,\text{V}$; a $a$ llegan $1/20 + 0.1647059/10 = 0.0664706\,\text{mA}$, que en 12 kΩ dan 0.797647 V.
La netlist de la caja simula las dos escaleras con las dos palabras y da los cuatro valores.
