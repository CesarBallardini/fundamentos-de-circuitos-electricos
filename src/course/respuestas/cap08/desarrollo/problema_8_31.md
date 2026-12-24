*Planteo.*
En la figura 8.79, el nodo superior izquierdo $a$ reúne la fuente $2u(t)$ A (flecha hacia $a$) y el inductor de 0.5 H (tensión $v_L$, $+$ arriba), ambos hacia la línea inferior; el resistor de 40 Ω va de $a$ al nodo $b$, del que bajan el capacitor de 1 F ($v_C$, $+$ arriba) y, por el resistor de 10 Ω, la fuente de 50 V ($+$ arriba).
Se piden $v_L(0^+)$ y $v_C(0^+)$.

*Ecuaciones.*
Para $t < 0$ la fuente de corriente vale cero; en cd el inductor pone $a$ en la referencia y el capacitor no conduce, así que la corriente de la fuente de 50 V recorre 10 Ω, 40 Ω y el inductor:

$$
i_L(0^-) = \frac{50}{10 + 40} = 1\,\text{A},
\qquad
v_C(0^-) = 50 - 10 \cdot 1 = 40\,\text{V}
$$

En $0^+$, $i_L$ y $v_C$ conservan esos valores, y la LCK en $a$ (corriente que llega por la fuente y por el de 40 Ω igual a la que baja por el inductor) es

$$
2 + \frac{v_C - v_a}{40} = i_L
$$

*Solución.*

$$
v_a(0^+) = v_C + 40(2 - i_L) = 40 + 40 \cdot 1 = 80\,\text{V}
$$

$$
v_L(0^+) = v_a(0^+) = 80\,\text{V},
\qquad
v_C(0^+) = 40\,\text{V}
$$

*Verificación.*
Otro camino: antes de $t = 0$, $v_a = 0$ y por el de 40 Ω pasa $i_L = 1\,\text{A}$ de $b$ hacia $a$.
En $0^+$ el inductor y el capacitor mantienen su corriente y su tensión, así que los 2 A nuevos sólo pueden salir de $a$ por el de 40 Ω: su tensión cambia en $2 \cdot 40 = 80\,\text{V}$, y $v_a$ pasa de 0 a 80 V.
La simulación de la netlist de la caja da $v_L(0^+) = 79.9994\,\text{V}$ y $v_C(0^+) = 40\,\text{V}$.
