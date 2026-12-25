*Planteo.*
En el esquema, una fuente trifásica de 60 Hz con $\mathbf{V}_{ab} = 240\angle 0^\circ\,\text{V}$ eficaces (secuencia abc) alimenta una estrella balanceada $\mathbf{Z}_Y$; cada fase toma 5 kW con factor de potencia 0.5 en atraso.
Se piden a) la impedancia $\mathbf{Z}_Y$ y b) las corrientes de línea.

*Ecuaciones.*
Cada fase de la estrella está sobre la tensión de fase $\mathbf{V}_{an} = \mathbf{V}_{ab}/(\sqrt{3}\angle 30^\circ)$:

$$
\mathbf{S}_p = \frac{P_p}{\text{fp}}\angle \arccos(\text{fp}), \qquad \mathbf{Z}_Y = \frac{V_p^2}{\mathbf{S}_p^*}, \qquad \mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y}
$$

*Solución.*
$\mathbf{V}_{an} = 138.564\angle -30^\circ\,\text{V}$ y $\mathbf{S}_p = 10\,000\angle 60^\circ\,\text{VA}$.
a)

$$
\mathbf{Z}_Y = \frac{138.564^2}{10\,000\angle -60^\circ} = 1.92\angle 60^\circ = 0.96 + j1.66277\,\Omega
$$

b)

$$
\mathbf{I}_a = \frac{138.564\angle -30^\circ}{1.92\angle 60^\circ} = 72.1688\angle -90^\circ\,\text{A}, \quad \mathbf{I}_b = 72.169\angle 150^\circ\,\text{A}, \quad \mathbf{I}_c = 72.169\angle 30^\circ\,\text{A}
$$

*Verificación.*
Potencia de cada fase: $|\mathbf{I}_a|^2\operatorname{Re}(\mathbf{Z}_Y) = 72.1688^2 \cdot 0.96 = 5000\,\text{W}$, la dada.
Potencia total con las magnitudes de línea: $\sqrt{3} \cdot 240 \cdot 72.1688 \cdot 0.5 = 15\,000\,\text{W}$.
La corriente atrasa $60^\circ$ a su tensión de fase, como corresponde a fp 0.5 en atraso; la frecuencia no interviene, porque no se pide L.
