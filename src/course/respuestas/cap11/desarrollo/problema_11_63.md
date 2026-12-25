*Planteo.*
En la figura 11.82, la fuente $220\angle 0^\circ\,\text{V}$ entrega la corriente $\mathbf{I}_o$ a tres cargas en paralelo: 12 kW con fp 0.866 adelantado, 16 kW con fp 0.85 atrasado, y 20 kVAR con fp 0.6 atrasado.
Se pide $\mathbf{I}_o$.
El enunciado no dice si la tensión es de pico o eficaz: se toma eficaz, como hace el libro desde la sección 11.4; con la tensión de pico, las mismas potencias piden el doble de corriente.

*Ecuaciones.*

$$
\mathbf{S} = \mathbf{S}_1 + \mathbf{S}_2 + \mathbf{S}_3,
\qquad
\mathbf{I}_o = \left(\frac{\mathbf{S}}{\mathbf{V}}\right)^*
$$

La tercera carga se da por su potencia reactiva: su potencia activa es $P_3 = Q_3/\tan\theta_3$.

*Solución.*
$\tan(\cos^{-1}0.866) = 0.577418$, $\tan(\cos^{-1}0.85) = 0.619744$ y $\tan(\cos^{-1}0.6) = 4/3$:

$$
\mathbf{S}_1 = 12000 - j6929.02,
\qquad
\mathbf{S}_2 = 16000 + j9915.91,
\qquad
\mathbf{S}_3 = 15000 + j20000\ \ \text{VA}
$$

$$
\mathbf{S} = 43000 + j22986.9 = 48758.6\angle 28.128^\circ\,\text{VA}
$$

$$
\mathbf{I}_o = \frac{48758.6\angle -28.128^\circ}{220} = 221.63\angle -28.128^\circ = 195.455 - j104.486\,\text{A}\ \text{rms}
$$

Con la tensión de pico: $\mathbf{I}_o = 443.26\angle -28.128^\circ\,\text{A}$ de pico.

*Verificación.*
Por ramas, cada carga toma $(\mathbf{S}_k/220)^*$: $62.9855\angle 30.0029^\circ$, $85.5615\angle -31.7883^\circ$ y $113.636\angle -53.1301^\circ\,\text{A}$; la suma, $195.455 - j104.486\,\text{A}$, es $\mathbf{I}_o$.
El fp del conjunto es $43000/48758.6 = 0.881896$ atrasado, y la corriente atrasa $28.128^\circ$, el ángulo de $\mathbf{S}$.
El apéndice G imprime $\mathbf{I}_o = 443.3\angle -28.13^\circ\,\text{A}$, la lectura con la tensión de pico.
