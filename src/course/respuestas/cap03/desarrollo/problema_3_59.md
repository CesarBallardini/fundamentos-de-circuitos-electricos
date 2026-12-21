*Planteo.*
Es el circuito del problema 3.30, resuelto ahora por corrientes de lazo.
Como allí, los dos conductores verticales se toman sin conexión en los cruces: el de la izquierda une la línea inferior con el resistor de 40 Ω, y el de la derecha une el terminal $+$ de la fuente de 120 V con la línea inferior.
Con esa lectura el circuito tiene tres lazos que sólo comparten la línea inferior, todos en sentido horario:

- lazo A: la fuente de 100 V, los resistores de 10 Ω y de 20 Ω y la fuente dependiente $4v_o$ ($+$ arriba), con corriente $i_A$;
- lazo B: el conductor izquierdo, el resistor de 40 Ω, la fuente de 120 V (terminal $+$ a la derecha) y el conductor derecho; su corriente sube por el conductor izquierdo y es $I_o$;
- lazo C: la fuente dependiente $2I_o$, que empuja la corriente hacia arriba, y el resistor de 80 Ω, sobre el que se mide $v_o$, con corriente $i_C$.

*Ecuaciones.*
La LTK en el lazo B, recorrido en el sentido de $I_o$, atraviesa la fuente de 120 V de $-$ a $+$:

$$
40 I_o - 120 = 0
$$

En el lazo C la fuente de corriente fija la corriente del lazo, y en el lazo A la LTK suma la subida de la fuente de 100 V y la caída de la fuente $4v_o$:

$$
i_C = 2 I_o,
\qquad
v_o = 80\, i_C,
\qquad
-100 + 10 i_A + 20 i_A + 4 v_o = 0
$$

*Solución.*
$I_o = 120/40 = 3\,\text{A}$, $i_C = 6\,\text{A}$ y

$$
v_o = 80 \cdot 6 = 480\,\text{V},
\qquad
I_o = 3\,\text{A}
$$

El lazo A no interviene en lo pedido; para completar, $30 i_A = 100 - 4 \cdot 480 = -1820$, es decir $i_A = -60.67\,\text{A}$.

*Verificación.*
El análisis nodal del problema 3.30 da los mismos $I_o$ y $v_o$, y además $v_{n1} = 706.7\,\text{V}$ en el nodo entre los resistores de 10 Ω y de 20 Ω; desde el lazo A, $v_{n1} = 100 - 10 i_A = 100 + 606.7 = 706.7\,\text{V}$.
Balance de potencia en el lazo B: la fuente de 120 V entrega $120 \cdot 3 = 360\,\text{W}$ y el resistor de 40 Ω absorbe $40 \cdot 3^2 = 360\,\text{W}$.
En el lazo C, la fuente dependiente entrega $480 \cdot 6 = 2880\,\text{W}$ y el resistor de 80 Ω absorbe $480^2/80 = 2880\,\text{W}$.
