*Planteo.*
Los resistores de 2, 4, 8 y 16 Ω están conectados entre los mismos dos conductores, es decir, en paralelo; $i_x$ es la corriente total que entra por el conductor superior e $i_o = 2\,\text{A}$ la que baja por el de 16 Ω.
Se pide $i_x$ y la potencia total que disipan los cuatro resistores.

*Ecuaciones.*
La tensión $v$ es común a los cuatro resistores; con la ley de Ohm en el de 16 Ω y la LCK en el conductor superior:

$$
v = 16\,i_o,
\qquad
i_x = \frac{v}{2} + \frac{v}{4} + \frac{v}{8} + \frac{v}{16},
\qquad
p = v\,i_x
$$

*Solución.*
$v = 16 \cdot 2 = 32\,\text{V}$, y las corrientes de las ramas son 16, 8, 4 y 2 A:

$$
i_x = 16 + 8 + 4 + 2 = 30\,\text{A},
\qquad
p = 32 \cdot 30 = 960\,\text{W}
$$

*Verificación.*
Por la resistencia equivalente: $1/R_\text{eq} = 1/2 + 1/4 + 1/8 + 1/16 = 15/16\,\text{S}$, así que $R_\text{eq} = 16/15\,\Omega$ e $i_x = 32 \cdot 15/16 = 30\,\text{A}$.
Suma de las potencias de cada resistor, $v^2/R$: $512 + 256 + 128 + 64 = 960\,\text{W}$.
