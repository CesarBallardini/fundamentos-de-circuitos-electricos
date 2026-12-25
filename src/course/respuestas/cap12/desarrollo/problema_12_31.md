*Planteo.*
En el esquema, una fuente trifásica de 60 Hz con 240 V eficaces de línea alimenta una delta balanceada; cada rama $\mathbf{Z}_p$ toma 6 kW con factor de potencia 0.8 en atraso.
Se piden a) la impedancia de cada rama, b) la corriente de línea y c) la capacitancia que, en paralelo con cada rama, hace mínima la corriente que entrega la fuente.

*Ecuaciones.*
Cada rama de la delta está sobre la tensión de línea, así que su potencia compleja y su impedancia se relacionan por

$$
\mathbf{S}_p = \frac{P_p}{\text{fp}}\angle \arccos(\text{fp}), \qquad \mathbf{Z}_p = \frac{V_L^2}{\mathbf{S}_p^*}, \qquad I_p = \frac{|\mathbf{S}_p|}{V_L}, \qquad I_L = \sqrt{3}\,I_p
$$

La corriente es mínima cuando el capacitor de cada rama entrega toda la reactiva de esa rama: $\omega C V_L^2 = Q_p$.

*Solución.*
$\mathbf{S}_p = 7500\angle 36.8699^\circ = 6000 + j4500\,\text{VA}$.
a)

$$
\mathbf{Z}_p = \frac{240^2}{7500\angle -36.8699^\circ} = 7.68\angle 36.8699^\circ = 6.144 + j4.608\,\Omega
$$

b) $I_p = 7500/240 = 31.25\,\text{A}$ e $I_L = \sqrt{3} \cdot 31.25 = 54.1266\,\text{A}$.
c) Con $\omega = 2\pi \cdot 60 = 376.991\,\text{rad/s}$:

$$
C = \frac{Q_p}{\omega V_L^2} = \frac{4500}{376.991 \cdot 240^2} = 207.233\,\mu\text{F}
$$

*Verificación.*
Potencia total de dos maneras: $3I_p^2\operatorname{Re}(\mathbf{Z}_p) = 3 \cdot 31.25^2 \cdot 6.144 = 18\,000\,\text{W}$ y $\sqrt{3}\,V_LI_L\,\text{fp} = \sqrt{3} \cdot 240 \cdot 54.1266 \cdot 0.8 = 18\,000\,\text{W}$, tres veces los 6 kW de cada rama.
Con el capacitor, la admitancia de cada rama pasa a $1/\mathbf{Z}_p + j\omega C = (0.104167 - j0.078125) + j0.078125 = 0.104167\,\text{S}$, real: la corriente de rama baja a 25 A y la de línea a 43.30 A, la mínima, porque la fuente sólo entrega la potencia activa.
La respuesta impresa en el apéndice G para b), 18.04 A, divide $I_p$ por $\sqrt{3}$ en lugar de multiplicarla.
