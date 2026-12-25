*Planteo.*
Una línea de 4800 V eficaces alimenta un transformador de distribución de 1200 vueltas en el primario y 28 en el secundario, con una carga de 10 Ω en el secundario (esquema propio).
Se piden a) la tensión del secundario, b) las corrientes del primario y del secundario y c) la potencia de la carga.

*Ecuaciones.*
Con $n = N_2/N_1 = 28/1200$, el ideal da

$$
V_2 = n V_1,
\qquad
I_2 = \frac{V_2}{10},
\qquad
I_1 = n I_2,
\qquad
P = V_2 I_2
$$

*Solución.*
$n = 0.0233333$.

a)

$$
V_2 = 0.0233333 \cdot 4800 = 112\,\text{V}
$$

b)

$$
I_2 = \frac{112}{10} = 11.2\,\text{A},
\qquad
I_1 = 0.0233333 \cdot 11.2 = 0.261333\,\text{A}
$$

c)

$$
P = 112 \cdot 11.2 = 1254.4\,\text{W}
$$

*Verificación.*
La carga reflejada al primario es $10/n^2 = 18\,367.3\,\Omega$, y $4800/18\,367.3 = 0.261333\,\text{A}$, la misma $I_1$.
Balance: $V_1 I_1 = 4800 \cdot 0.261333 = 1254.4\,\text{W}$, la potencia de la carga.
La netlist de la caja simula el transformador con la carga y da los mismos valores.
