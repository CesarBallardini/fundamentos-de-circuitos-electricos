*Planteo.*
En la figura 9.92, la fuente $\mathbf{V}_s = 115\angle 0^\circ\,\text{V}$, con su impedancia interna $\mathbf{Z}_s = 1 + j0.5\,\Omega$, alimenta la carga $\mathbf{Z}_L = 23.2 + j18.9\,\Omega$ por una línea de dos conductores, cada uno de impedancia $\mathbf{Z}_\ell = 0.4 + j0.3\,\Omega$ (el de ida y el de vuelta).
Se pide la corriente de carga $\mathbf{I}_L$.

*Ecuaciones.*
Todo el circuito es un solo lazo, así que las impedancias se suman y la corriente es la misma en todos los elementos:

$$
\mathbf{Z}_T = \mathbf{Z}_s + 2\mathbf{Z}_\ell + \mathbf{Z}_L,
\qquad
\mathbf{I}_L = \frac{\mathbf{V}_s}{\mathbf{Z}_T}
$$

*Solución.*

$$
\mathbf{Z}_T = (1 + j0.5) + (0.8 + j0.6) + (23.2 + j18.9) = 25 + j20 = 32.0156\angle 38.6598^\circ\,\Omega
$$

$$
\mathbf{I}_L = \frac{115\angle 0^\circ}{32.0156\angle 38.6598^\circ} = 3.59200\angle -38.6598^\circ = 2.80488 - j2.24390\,\text{A}
$$

*Verificación.*
Balance de potencia media: la fuente ideal entrega $\tfrac{1}{2} \cdot 115 \cdot 2.80488 = 161.280\,\text{W}$, y las partes resistivas absorben $\tfrac{1}{2} \cdot 3.59200^2 \cdot (1 + 0.8 + 23.2) = \tfrac{1}{2} \cdot 12.9024 \cdot 25 = 161.280\,\text{W}$.
La tensión sobre la carga es $\mathbf{I}_L\mathbf{Z}_L = 107.487\angle 0.508352^\circ\,\text{V}$: la fuente interna y la línea se llevan unos 7.5 V del módulo.
La netlist de la caja simula el lazo a 1 rad/s con una fuente de 0 V a la entrada de la carga y da la misma corriente.
