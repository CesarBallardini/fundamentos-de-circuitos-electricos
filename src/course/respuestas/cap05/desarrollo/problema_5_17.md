*Planteo.*
La figura 5.56 es un inversor: $v_i$ llega por 5 kΩ a la entrada inversora, la no inversora está a tierra y un conmutador elige el resistor de realimentación entre la entrada inversora y la salida: 12 kΩ en la posición 1, 80 kΩ en la 2 y 2 MΩ en la 3.
La salida tiene una carga de 10 kΩ.
Se pide $v_o/v_i$ en cada posición, con el amplificador ideal.

*Ecuaciones.*
Con $v_n = 0$, la corriente $v_i/5\,\text{k}\Omega$ sigue entera por el resistor elegido $R_f$:

$$
\frac{v_o}{v_i} = -\frac{R_f}{5\,\text{k}\Omega}
$$

La carga de 10 kΩ toma corriente de la salida, que es una fuente ideal, y no cambia la tensión.

*Solución.*
a) Posición 1: $v_o/v_i = -12/5 = -2.4$.

b) Posición 2: $v_o/v_i = -80/5 = -16$.

c) Posición 3: $v_o/v_i = -2000/5 = -400$.

*Verificación.*
Con la ganancia de lazo abierto del 741, $A = 2 \times 10^5$, la ganancia del inversor es $-(R_f/R_1)/[1 + (1 + R_f/R_1)/A]$: −2.39996, −15.9986 y −399.200.
La diferencia con el ideal crece con la ganancia y en la posición 3 llega a 0.2 %; las netlists de la caja, con ganancia $10^6$, se apartan del ideal en $4 \times 10^{-4}$ en ese caso.
