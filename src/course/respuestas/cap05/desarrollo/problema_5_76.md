*Planteo.*
Se repite el problema 5.19 (figura 5.58) con el modelo del 741 del ejemplo 5.1: $A = 2 \times 10^5$, $R_i = 2\,\text{M}\Omega$ entre las entradas y $R_o = 50\,\Omega$ en serie con la fuente controlada.
La fuente de 1 V llega por 2 kΩ al nodo $A$, que tiene 4 kΩ a tierra y otros 4 kΩ hasta la entrada inversora $n$; 10 kΩ unen $n$ con la salida, la entrada no inversora va a tierra y la carga de 5 kΩ va de la salida a tierra.
Se pide $i_o$, la corriente que el amplificador entrega por $R_o$ a la salida; con el amplificador ideal valía −0.375 mA.

*Ecuaciones.*
Con la entrada no inversora a tierra, la fuente controlada vale $-A\,v_n$; LCK en $A$, en $n$ y en la salida $o$:

$$
\frac{1 - v_A}{2} = \frac{v_A}{4} + \frac{v_A - v_n}{4},
\qquad
\frac{v_A - v_n}{4} = \frac{v_n}{2000} + \frac{v_n - v_o}{10},
\qquad
\frac{-A\,v_n - v_o}{0.05} = \frac{v_o}{5} + \frac{v_o - v_n}{10}
$$

(corrientes en mA, resistencias en kΩ); $i_o$ es el primer miembro de la última ecuación.

*Solución.*
El sistema da

$$
v_A = 0.500002\,\text{V},
\qquad
v_n = 6.34366\,\mu\text{V},
\qquad
v_o = -1.249982\,\text{V}
$$

La fuente controlada vale $-2 \times 10^5 \cdot 6.34366\,\mu\text{V} = -1.268731\,\text{V}$, y

$$
i_o = \frac{-1.268731 + 1.249982}{0.05} = -0.374995\,\text{mA}
$$

a −12.92 partes por millón de la corriente con el amplificador ideal.

*Verificación.*
La LCK en la salida, sin pasar por $R_o$, da lo mismo: $i_o = -1.249982/5 + (-1.249982 - 0.000006)/10 = -0.249996 - 0.124999 = -0.374995\,\text{mA}$.
Con la fórmula aproximada de ganancia finita: la fuente, el de 2 kΩ y el de 4 kΩ a tierra equivalen a $2/3\,\text{V}$ detrás de $1.333333\,\text{k}\Omega$, que con los otros 4 kΩ forman un inversor de $5.333333\,\text{k}\Omega$ de entrada; su ganancia ideal, $-10/5.333333 = -1.875$, da −1.25 V, y con $A$ finita $v_o \approx -1.25/(1 + 2.875/A) = -1.249982\,\text{V}$, que coincide.
La netlist de la caja simula el modelo en ngspice y da la misma corriente.
