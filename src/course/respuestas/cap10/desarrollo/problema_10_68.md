*Planteo.*
En la figura 10.111 hay dos partes unidas sólo por la referencia y por las fuentes controladas.
A la izquierda, la fuente de $6\sin 10t\,\text{V}$ ($+$ arriba) y el resistor de 4 Ω, con $i_o$ hacia la derecha, llegan a la fuente controlada $v_o/3$ ($+$ arriba).
A la derecha, la fuente controlada $4i_o$ (flecha hacia arriba), el capacitor de 1/20 F y el inductor de 1 H están en paralelo entre $a$ y $b$, con $v_o = \mathbf{V}_{ab}$.
Se pide el equivalente de Thevenin en $a$-$b$.

*Ecuaciones.*
A 10 rad/s: $1/(j10/20) = -j2\,\Omega$ y $j10\,\Omega$, en paralelo $\mathbf{Z}_p = -j2 \parallel j10 = 20/(j8) = -j2.5\,\Omega$; la fuente es $6\sin 10t \to 6\angle -90^\circ = -j6\,\text{V}$.
La malla izquierda y el nodo $a$ dan

$$
\mathbf{I}_o = \frac{-j6 - \mathbf{V}_o/3}{4},
\qquad
\mathbf{V}_o = \mathbf{Z}_p\,(4\mathbf{I}_o + \mathbf{I}_t)
$$

con $\mathbf{I}_t$ una corriente de prueba que entra por $a$.

*Solución.*
A circuito abierto ($\mathbf{I}_t = 0$): $\mathbf{V}_o = \mathbf{Z}_p(-j6 - \mathbf{V}_o/3)$, de donde

$$
\mathbf{V}_{Th} = \frac{-j6\,\mathbf{Z}_p}{1 + \mathbf{Z}_p/3} = \frac{-15}{1 - j0.833333} = -8.85246 - j7.37705 = 11.5233\angle -140.194^\circ\,\text{V}
$$

Con la fuente de 6 V en corto e $\mathbf{I}_t = 1\,\text{A}$: $\mathbf{I}_o = -\mathbf{V}_o/12$ y $\mathbf{V}_o = \mathbf{Z}_p(1 - \mathbf{V}_o/3)$:

$$
\mathbf{Z}_{Th} = \frac{\mathbf{Z}_p}{1 + \mathbf{Z}_p/3} = \frac{-j2.5}{1 - j0.833333} = 1.22951 - j1.47541 = 1.92055\angle -50.1944^\circ\,\Omega
$$

*Verificación.*
Corriente de cortocircuito: con $a$ unido a $b$, $\mathbf{V}_o = 0$, la fuente $v_o/3$ es nula, $\mathbf{I}_o = -j6/4$ y por el corto pasa $4\mathbf{I}_o = -j6\,\text{A}$.
El cociente $\mathbf{V}_{Th}/\mathbf{Z}_{Th} = -j6\,\text{A}$ coincide.
La netlist de la caja simula el circuito.
