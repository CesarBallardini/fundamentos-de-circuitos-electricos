*Planteo.*
Un transformador ideal reductor con $n = 0.1$ entrega 12.6 V eficaces a una carga resistiva $R$, y la corriente del primario es de 2.5 A eficaces (esquema propio).
Se pide la potencia que recibe la carga.

*Ecuaciones.*
En el ideal, la corriente del secundario es la del primario dividida por $n$; con carga resistiva, tensión y corriente están en fase:

$$
I_2 = \frac{I_1}{n},
\qquad
P = V_2 I_2
$$

*Solución.*

$$
I_2 = \frac{2.5}{0.1} = 25\,\text{A},
\qquad
P = 12.6 \cdot 25 = 315\,\text{W}
$$

*Verificación.*
Del lado primario: $V_1 = V_2/n = 126\,\text{V}$ y $V_1 I_1 = 126 \cdot 2.5 = 315\,\text{W}$, la misma potencia, porque el transformador ideal no tiene pérdidas.
La carga vale $R = 12.6/25 = 0.504\,\Omega$, y $25^2 \cdot 0.504 = 315\,\text{W}$; la netlist de la caja simula el transformador con 126 V y esa carga y da la misma corriente y potencia.
