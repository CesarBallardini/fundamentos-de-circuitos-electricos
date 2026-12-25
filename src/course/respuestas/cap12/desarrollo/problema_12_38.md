*Planteo.*
En la figura 12.57, tres fuentes en estrella de $110\angle 0^\circ$, $110\angle 240^\circ$ y $110\angle 120^\circ\,\text{V}$ eficaces alimentan, por líneas de 1 Ω y $j2\,\Omega$ en serie, una estrella con 9 Ω y $j12\,\Omega$ en serie por fase; un cuarto conductor, también de $1 + j2\,\Omega$, une los dos neutros.
Se pide la potencia compleja total que absorbe la carga.

*Ecuaciones.*
$110\angle 240^\circ = 110\angle -120^\circ$, así que la terna es balanceada y de secuencia abc (la nota de la respuesta lo dice).
Con la carga balanceada, la corriente del neutro es nula y su impedancia no interviene; el equivalente por fase da

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + \mathbf{Z}_Y}, \qquad \mathbf{S}_\text{carga} = 3\,I_L^2\,\mathbf{Z}_Y
$$

con $\mathbf{Z}_l + \mathbf{Z}_Y = 10 + j14 = 17.2047\angle 54.4623^\circ\,\Omega$.

*Solución.*

$$
\mathbf{I}_a = \frac{110\angle 0^\circ}{17.2047\angle 54.4623^\circ} = 6.39362\angle -54.4623^\circ\,\text{A}
$$

$$
\mathbf{S}_\text{carga} = 3 \cdot 6.39362^2\,(9 + j12) = 1103.72 + j1471.62 = 1839.53\angle 53.1301^\circ\,\text{VA}
$$

*Verificación.*
Balance de potencia: las fuentes entregan $3 \cdot 110\,\mathbf{I}_a^* = 1226.35 + j1716.89\,\text{VA}$, la suma de la carga y de las tres líneas, $3 \cdot 6.39362^2(1 + j2) = 122.635 + j245.270\,\text{VA}$; el neutro, sin corriente, no absorbe nada.
La netlist de la caja simula el circuito con el neutro.
