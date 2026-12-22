*Planteo.*
En la figura 6.69, la fuente de 3 A (flecha hacia arriba) alimenta el nodo superior izquierdo, que tiene el resistor de 4 Ω hacia la línea inferior y el de 2 Ω hacia el nodo superior derecho.
De ese nodo bajan dos ramas: el capacitor de 2 F (con $v_C$, $+$ arriba) en serie con el resistor de 5 Ω, y el reactor de 0.5 H (con $i_L$ hacia abajo).
Se piden $v_C$, $i_L$ y las energías almacenadas en condiciones de cd.

*Ecuaciones.*
En cd la tensión del reactor es $L\,di/dt = 0$ (un cortocircuito) y la corriente del capacitor es $C\,dv/dt = 0$ (un circuito abierto).
El reactor pone el nodo superior derecho en 0 V; por la rama del capacitor no circula corriente, así que el resistor de 5 Ω no tiene caída.
La corriente de la fuente se reparte entre el 4 Ω y el 2 Ω (que llega al corto):

$$
i_L = 3 \cdot \frac{4}{4 + 2},
\qquad
w_C = \tfrac{1}{2}Cv_C^2,
\qquad
w_L = \tfrac{1}{2}Li_L^2
$$

*Solución.*

$$
i_L = 2\,\text{A},
\qquad
v_C = 0\,\text{V}
$$

$$
w_C = \tfrac{1}{2} \cdot 2 \cdot 0^2 = 0\,\text{J},
\qquad
w_L = \tfrac{1}{2} \cdot 0.5 \cdot 2^2 = 1\,\text{J}
$$

*Verificación.*
El resistor de 4 Ω lleva $3 - 2 = 1\,\text{A}$, así que el nodo izquierdo está en 4 V, que es justamente la caída del 2 Ω con 2 A: la LTK de la malla 4 Ω–2 Ω–reactor se cumple.
La netlist de la caja (con `.op`, que abre el capacitor y pone en corto el reactor) da los mismos valores.
