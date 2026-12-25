*Planteo.*
Un turbogenerador de 2000 kW con fp 0.85 trabaja a su carga nominal, y se le agrega una carga de 300 kW con fp 0.8; los dos fp se toman atrasados.
Se piden los kVAR de capacitores que permiten tomar la carga nueva sin sobrecargar el generador.
El límite de sobrecarga es su potencia aparente nominal, $2000/0.85\,\text{kVA}$: con más potencia activa, la reactiva admisible baja.

*Ecuaciones.*

$$
|\mathbf{S}|_{nom} = \frac{P_{nom}}{\text{fp}_{nom}},
\qquad
Q_{adm} = \sqrt{|\mathbf{S}|_{nom}^2 - P^2},
\qquad
Q_C = Q - Q_{adm}
$$

con $P = 2300\,\text{kW}$ y $Q$ la potencia reactiva de las dos cargas sin capacitores.

*Solución.*
$|\mathbf{S}|_{nom} = 2000/0.85 = 2352.94\,\text{kVA}$.
Las cargas: $2000 + j2000 \cdot 0.619744 = 2000 + j1239.49\,\text{kVA}$ y $300 + j300 \cdot 0.75 = 300 + j225\,\text{kVA}$, así que $Q = 1464.49\,\text{kVAR}$.

$$
Q_{adm} = \sqrt{2352.94^2 - 2300^2} = 496.319\,\text{kVAR},
\qquad
Q_C = 1464.49 - 496.319 = 968.17\,\text{kVAR}
$$

*Verificación.*
Sin capacitores, el generador debería entregar $|2300 + j1464.49| = 2726.67\,\text{kVA}$, un 15.9 % más que su capacidad.
Con ellos entrega $2300 + j496.319\,\text{kVA}$, de módulo $2352.94\,\text{kVA}$, exactamente la nominal, con fp $2300/2352.94 = 0.9775$.
