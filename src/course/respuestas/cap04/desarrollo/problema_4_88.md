*Planteo.*
En la figura 4.144, el resistor de 30 kΩ y la fuente de 4 mA (que sube hacia $a$) unen el nodo $a$ con el nodo inferior izquierdo $l$, y el resistor de 10 kΩ une $l$ con el nodo inferior derecho, que se toma como referencia.
El resistor de 2 kΩ, con $I_o$, va de $a$ a $b$; de $b$ bajan el resistor de 20 kΩ y salen el de 5 kΩ con la fuente de 60 V (con el $+$ arriba).
Se toma el amperímetro en serie con el 2 kΩ, que es la rama de $I_o$: con el equivalente de Thevenin de lo que ve esa rama, $I_o = V_{Th}/(R_{Th} + 2 + R_i)$, en kΩ y mA.

*Ecuaciones.*
Sin la rama de $a$ a $b$, los 4 mA circulan por el resistor de 30 kΩ y no salen por el de 10 kΩ, así que $v_l = 0$; el lado de $b$ es un divisor de la fuente de 60 V:

$$
v_a = 4 \cdot 30,
\qquad
v_b = 60\,\frac{20}{5 + 20},
\qquad
V_{Th} = v_a - v_b
$$

Con las fuentes apagadas, entre $a$ y $b$ quedan en serie el de 30 kΩ, el de 10 kΩ y el paralelo de 20 kΩ y 5 kΩ:

$$
R_{Th} = 30 + 10 + 20 \parallel 5
$$

*Solución.*
$V_{Th} = 120 - 48 = 72\,\text{V}$ y $R_{Th} = 44\,\text{k}\Omega$.
a) $I_o = 72/(44 + 2 + 0.5) = 1.54839\,\text{mA}$.
b) $I_o = 72/(44 + 2) = 1.56522\,\text{mA}$.

*Verificación.*
Análisis nodal del circuito completo con 2.5 kΩ entre $a$ y $b$, en $a$, $l$ y $b$:

$$
4 = \frac{v_a - v_l}{30} + \frac{v_a - v_b}{2.5},
\qquad
\frac{v_a - v_l}{30} = 4 + \frac{v_l}{10},
\qquad
\frac{v_a - v_b}{2.5} + \frac{60 - v_b}{5} = \frac{v_b}{20}
$$

da $v_a = 58.0645\,\text{V}$, $v_l = -15.4839\,\text{V}$ y $v_b = 54.1935\,\text{V}$: $I_o = 3.8710/2.5 = 1.54839\,\text{mA}$, como en a).
