*Planteo.*
En la figura 12.42, tres fuentes en estrella con neutro común $n$, de $440\angle 0^\circ$, $440\angle -120^\circ$ y $440\angle 120^\circ\,\text{V}$ (eficaces, secuencia abc, $-$ en $n$), alimentan por tres conductores sin impedancia una carga en estrella de $6 - j8\,\Omega$ por fase con neutro $N$; no hay conductor entre $n$ y $N$.
Se piden las corrientes de línea $\mathbf{I}_a$, $\mathbf{I}_b$ e $\mathbf{I}_c$, con el sentido de la figura (de la fuente a la carga).

*Ecuaciones.*
El sistema es balanceado, así que $\mathbf{V}_{Nn} = 0$ aunque falte el neutro, y el equivalente por fase da

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_Y}, \qquad \mathbf{Z}_Y = 6 - j8 = 10\angle -53.1301^\circ\,\Omega
$$

*Solución.*

$$
\mathbf{I}_a = \frac{440\angle 0^\circ}{10\angle -53.1301^\circ} = 44\angle 53.1301^\circ = 26.4 + j35.2\,\text{A}
$$

$$
\mathbf{I}_b = 44\angle -66.87^\circ\,\text{A}, \qquad \mathbf{I}_c = 44\angle 173.13^\circ\,\text{A}
$$

La carga es capacitiva: cada corriente adelanta $53.13^\circ$ a su tensión de fase.

*Verificación.*
Las fuentes entregan $3\mathbf{V}_{an}\mathbf{I}_a^* = 3 \cdot 440\,(26.4 - j35.2) = 34\,848 - j46\,464\,\text{VA}$; la carga absorbe $3 \cdot 44^2 \cdot 6 = 34\,848\,\text{W}$ y $-3 \cdot 44^2 \cdot 8 = -46\,464\,\text{var}$.
Con las magnitudes de línea, $\sqrt{3}\,V_LI_L\,\text{fp} = \sqrt{3} \cdot (440\sqrt{3}) \cdot 44 \cdot 0.6 = 34\,848\,\text{W}$.
$\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = 0$, lo que confirma que $N$ y $n$ están al mismo potencial.
La netlist de la caja simula el circuito sin neutro.
