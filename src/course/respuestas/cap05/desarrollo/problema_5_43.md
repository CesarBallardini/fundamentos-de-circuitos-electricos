*Planteo.*
Un sumador inversor de cuatro entradas tiene $R_1 = R_2 = R_3 = R_4 = 12\,\text{k}\Omega$; se busca el resistor de realimentación $R_f$ que lo convierte en promediador, $-v_o = \tfrac{1}{4}(v_1 + v_2 + v_3 + v_4)$.
El esquema muestra el sumador con $R_f$ como incógnita.

*Ecuaciones.*
Con la entrada inversora como tierra virtual y las cuatro entradas por resistores iguales $R$:

$$
v_o = -\frac{R_f}{R}\,(v_1 + v_2 + v_3 + v_4),
\qquad
\frac{R_f}{R} = \frac{1}{4}
$$

*Solución.*

$$
R_f = \frac{12\,\text{k}\Omega}{4} = 3\,\text{k}\Omega
$$

*Verificación.*
La netlist de la caja lo calcula de otro modo: con las cuatro entradas a 1 V y la entrada inversora a 0 V llegan $4 \cdot 1/12 = 0.333333\,\text{mA}$, y para que la salida valga −1 V esa corriente debe producir 1 V en $R_f$: $R_f = 1\,\text{V}/0.333333\,\text{mA} = 3\,\text{k}\Omega$.
Una segunda copia, el sumador con $R_f = 3\,\text{k}\Omega$ y entradas de 1, 2, 3 y 4 V, da $v_o = -2.5\,\text{V}$, el promedio cambiado de signo.
