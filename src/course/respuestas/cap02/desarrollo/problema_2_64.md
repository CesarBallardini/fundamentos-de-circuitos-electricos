*Planteo.*
La fuente de 110 V alimenta en serie el resistor fijo $R$ y el potenciómetro $R_x$, cuyo cursor elige la parte de $R_x$ que queda en el circuito, desde 0 hasta su valor total.
La corriente $i_x$ de la malla tiene que poder ajustarse desde 1 A hasta 10 A; se piden $R$ y el valor total de $R_x$.

*Ecuaciones.*
La ley de Ohm en la malla da $i_x = 110/(R + R_\text{cursor})$.
La corriente máxima corresponde al cursor en el extremo que deja $R_x$ fuera ($R_\text{cursor} = 0$), y la mínima al cursor que deja $R_x$ entero:

$$
10 = \frac{110}{R},
\qquad
1 = \frac{110}{R + R_x}
$$

*Solución.*

$$
R = \frac{110}{10} = 11\,\Omega,
\qquad
R_x = \frac{110}{1} - 11 = 99\,\Omega
$$

*Verificación.*
Con el cursor en un extremo, $i_x = 110/11 = 10\,\text{A}$; en el otro, $i_x = 110/(11 + 99) = 110/110 = 1\,\text{A}$.
Las posiciones intermedias dan corrientes intermedias, porque $i_x$ decrece en forma monótona con la resistencia del cursor.
El resistor fijo limita la corriente a 10 A aun con $R_x$ en cero, y disipa entonces $11 \cdot 10^2 = 1100\,\text{W}$, toda la potencia que entrega la fuente, $110 \cdot 10 = 1100\,\text{W}$.
