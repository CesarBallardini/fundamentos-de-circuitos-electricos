*Planteo.*
Un transformador ideal elevador de 480/2400 V eficaces entrega 50 kW a una carga resistiva $R$ (esquema propio).
Se piden la razón de vueltas, la corriente del primario y la del secundario.

*Ecuaciones.*
En un transformador ideal la razón de tensiones es la de vueltas, $n = V_2/V_1$, y no hay pérdidas: la potencia que entra al primario es la que recibe la carga.
Con carga resistiva, tensión y corriente están en fase en los dos lados:

$$
n = \frac{V_2}{V_1},
\qquad
I_1 = \frac{P}{V_1},
\qquad
I_2 = \frac{P}{V_2}
$$

*Solución.*

$$
n = \frac{2400}{480} = 5,
\qquad
I_1 = \frac{50\,000}{480} = 104.167\,\text{A},
\qquad
I_2 = \frac{50\,000}{2400} = 20.8333\,\text{A}
$$

Las corrientes son eficaces.

*Verificación.*
La carga es $R = 2400^2/50\,000 = 115.2\,\Omega$, y reflejada al primario vale $R/n^2 = 4.608\,\Omega$: $480/4.608 = 104.167\,\text{A}$, la misma $I_1$.
Además $I_1/I_2 = 5 = n$, como exige el transformador ideal.
La netlist de la caja simula el transformador con esa carga y da $n$, $I_1$ e $I_2$.
