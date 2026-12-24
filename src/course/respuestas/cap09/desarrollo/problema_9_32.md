*Planteo.*
En la figura 9.40, la fuente de $100\angle 0^\circ\,\text{V}$ alimenta la carga de $5 + j4\,\Omega$; $\mathbf{I}_L$ baja por la carga.
Se pide $\mathbf{I}_L$.

*Ecuaciones.*
La carga tiene toda la tensión de la fuente, así que la ley de Ohm fasorial da

$$
\mathbf{I}_L = \frac{100\angle 0^\circ}{5 + j4}
$$

*Solución.*
$5 + j4 = 6.40312\angle 38.6598^\circ\,\Omega$, así que

$$
\mathbf{I}_L = 15.62\angle -38.66^\circ\,\text{A} = 12.1951 - j9.7561\,\text{A}
$$

La carga es inductiva: la corriente se atrasa respecto de la tensión.

*Verificación.*
Racionalizando, $100(5 - j4)/41 = 12.1951 - j9.7561\,\text{A}$.
Balance de potencia media: la carga absorbe $\tfrac{1}{2}|\mathbf{I}_L|^2 \cdot 5 = \tfrac{1}{2} \cdot 243.902 \cdot 5 = 609.756\,\text{W}$, y la fuente entrega $\tfrac{1}{2}\operatorname{Re}\{\mathbf{V}\mathbf{I}_L^*\} = \tfrac{1}{2} \cdot 100 \cdot 12.1951 = 609.756\,\text{W}$.
La netlist de la caja representa la carga, a 1 rad/s, con 5 Ω y un inductor de 4 H, y da la misma corriente.
