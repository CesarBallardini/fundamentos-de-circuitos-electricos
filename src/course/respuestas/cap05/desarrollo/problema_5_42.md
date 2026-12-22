*Planteo.*
Un sumador inversor de tres entradas tiene $R_1 = R_2 = R_3 = 30\,\text{k}\Omega$; se busca el resistor de realimentación $R_f$ que lo convierte en promediador, $-v_o = \tfrac{1}{3}(v_1 + v_2 + v_3)$.
El esquema muestra el sumador con $R_f$ como incógnita.

*Ecuaciones.*
Con la entrada inversora como tierra virtual y las tres entradas por resistores iguales $R$:

$$
v_o = -\frac{R_f}{R}\,(v_1 + v_2 + v_3),
\qquad
\frac{R_f}{R} = \frac{1}{3}
$$

*Solución.*

$$
R_f = \frac{30\,\text{k}\Omega}{3} = 10\,\text{k}\Omega
$$

*Verificación.*
La netlist de la caja lo calcula de otro modo: con las tres entradas a 1 V y la entrada inversora a 0 V llegan $3 \cdot 1/30 = 0.1\,\text{mA}$, y para que la salida valga −1 V (el promedio cambiado de signo) esa corriente debe producir 1 V en $R_f$: $R_f = 1\,\text{V}/0.1\,\text{mA} = 10\,\text{k}\Omega$.
Una segunda copia, el sumador con $R_f = 10\,\text{k}\Omega$ y entradas de 1, 2 y 3 V, da $v_o = -2\,\text{V}$, el promedio cambiado de signo.
