*Planteo.*
Un transformador ideal de 2400 vueltas en el primario y 48 en el secundario acopla una carga de 3 Ω conectada al secundario (esquema propio).
Se pide la impedancia reflejada al primario.

*Ecuaciones.*
Con $n = N_2/N_1$, la carga vista desde el primario es

$$
\mathbf{Z}_{ref} = \frac{\mathbf{Z}_L}{n^2},
\qquad
n = \frac{48}{2400}
$$

*Solución.*

$$
n = 0.02,
\qquad
\mathbf{Z}_{ref} = \frac{3}{0.02^2} = 7500\,\Omega
$$

*Verificación.*
Con una corriente de prueba de 1 A en el primario, el secundario lleva $1/0.02 = 50\,\text{A}$ y la carga disipa $3 \cdot 50^2 = 7500\,\text{W}$, que es $\mathbf{Z}_{ref} \cdot 1^2$: el transformador ideal no consume potencia.
La netlist de la caja calcula la impedancia con una fuente de prueba y da el mismo valor.
