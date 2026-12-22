*Planteo.*
En la figura 5.65 la fuente de 5 V alimenta, por 16 Ω, un resistor de 24 Ω; la tensión $v_1$ de ese resistor va a la entrada no inversora de un seguidor de tensión.
La salida del seguidor, $v_2$, alimenta 8 Ω en serie con 12 Ω a tierra, y $v_o$ es la tensión del resistor de 12 Ω.
Se pide $v_o$ con el amplificador ideal.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que el primer par de resistores es un divisor sin carga; el seguidor copia su tensión y el segundo par es otro divisor:

$$
v_1 = 5 \cdot \frac{24}{16 + 24},
\qquad
v_2 = v_1,
\qquad
v_o = v_2 \cdot \frac{12}{8 + 12}
$$

*Solución.*

$$
v_1 = 3\,\text{V},
\qquad
v_o = 3 \cdot 0.6 = 1.8\,\text{V}
$$

*Verificación.*
Por los resistores de 8 Ω y 12 Ω circulan $3/20 = 0.15\,\text{A}$, que el amplificador entrega; el de 8 Ω cae 1.2 V y $3 - 1.2 = 1.8\,\text{V}$.
Sin el seguidor, los 20 Ω quedarían en paralelo con los 24 Ω ($24 \parallel 20 = 10.909\,\Omega$), $v_1$ bajaría a $5 \cdot 10.909/26.909 = 2.027\,\text{V}$ y $v_o$ a 1.216 V: el seguidor evita que la carga altere el divisor de entrada.
