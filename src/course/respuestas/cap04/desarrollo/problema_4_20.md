*Planteo.*
Entre el conductor superior $T$ y la línea inferior hay cuatro ramas en paralelo: la fuente de 3 A, que sube hacia $T$; el resistor de 10 Ω; el de 20 Ω en serie con la fuente de 12 V; y el de 40 Ω en serie con la fuente de 16 V, las dos con el $+$ hacia el resistor.
Se pide reducir todo a una fuente de tensión en serie con un resistor, vistos desde $T$ y la línea inferior.

*Ecuaciones.*
Cada fuente de tensión con su resistor en serie pasa a una fuente de corriente hacia $T$ con el mismo resistor en paralelo:

$$
\frac{12\,\text{V}}{20\,\Omega} = 0.6\,\text{A},
\qquad
\frac{16\,\text{V}}{40\,\Omega} = 0.4\,\text{A}
$$

Las tres fuentes de corriente en paralelo se suman y los tres resistores quedan en paralelo:

$$
I = 3 + 0.6 + 0.4 = 4\,\text{A},
\qquad
R = 10 \parallel 20 \parallel 40 = \frac{1}{0.1 + 0.05 + 0.025} = \frac{40}{7}\,\Omega
$$

*Solución.*
La fuente de 4 A con 40/7 Ω en paralelo vuelve a una fuente de tensión en serie con el mismo resistor:

$$
V_s = 4 \cdot \frac{40}{7} = \frac{160}{7} = 22.857\,\text{V},
\qquad
R = 5.7143\,\Omega
$$

*Verificación.*
Sin transformar, la tensión de circuito abierto entre $T$ y la línea inferior sale de la LCK en $T$: $3 = v_T/10 + (v_T - 12)/20 + (v_T - 16)/40$, es decir $0.175\, v_T = 4$ y $v_T = 22.857\,\text{V}$.
Con $T$ en cortocircuito a la línea inferior, la corriente por el corto es $3 + 12/20 + 16/40 = 4\,\text{A}$, y su cociente $22.857/4 = 5.7143\,\Omega$ es la resistencia del equivalente.
