*Planteo.*
En las dos redes de la figura 6.61 todos los capacitores valen $C$; se pide $C_{eq}$ en los terminales de la izquierda.
En a), $T$ es el terminal superior y $B$ el inferior; se llama $X$ al vértice superior derecho del capacitor horizontal de arriba e $Y$ al vértice inferior derecho.
Los capacitores son: $T$-$X$ (arriba), $T$-$B$ (oblicuo izquierdo), $B$-$X$ (oblicuo central), $X$-$Y$ (oblicuo derecho) e $Y$-$B$ (horizontal de abajo).
En b), los vértices laterales del rombo están unidos por un cable, así que forman un solo nodo $M$; arriba quedan dos capacitores entre el terminal superior y $M$, y abajo otros dos entre $M$ y el terminal inferior.

*Ecuaciones.*
Se reduce con las reglas de serie (inversa de la suma de inversas) y paralelo (suma).

*Solución.*
a) $X$-$Y$ y $Y$-$B$ en serie dan $C/2$; en paralelo con $B$-$X$, $1.5C$; en serie con $T$-$X$:

$$
\frac{C \cdot 1.5C}{2.5C} = 0.6C,
\qquad
C_{eq} = 0.6C + C = 1.6C
$$

b) Cada mitad son dos capacitores en paralelo, $2C$, y las dos mitades están en serie:

$$
C_{eq} = \frac{2C \cdot 2C}{4C} = C
$$

*Verificación.*
En a), con 1 V en $T$ y $B$ como referencia, la carga neta nula en $X$ e $Y$ da $3v_X - v_Y = 1$ y $2v_Y = v_X$, de donde $v_X = 0.4\,\text{V}$; la carga que entra por $T$ es $C(1 - 0.4) + C \cdot 1 = 1.6C$.
En b), por simetría cada capacitor tiene media tensión, y el cable horizontal no lleva carga: el resultado es el mismo que sin el cable.
