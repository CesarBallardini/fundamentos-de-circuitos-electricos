*Planteo.*
Tres cargas están en paralelo con la fuente de $120\angle 0^\circ\,\text{V}$ rms (esquema propio): la carga 1 absorbe 60 kVAR con fp 0.85 atrasado, la 2 absorbe 90 kW y 50 kVAR adelantados, y la 3 absorbe 100 kW con fp unitario.
Se piden la impedancia equivalente, el factor de potencia del conjunto y la corriente de la fuente.
Las cargas se dan por su potencia: la potencia compleja se conserva, y de la total salen las tres respuestas.

*Ecuaciones.*

$$
\mathbf{S} = \mathbf{S}_1 + \mathbf{S}_2 + \mathbf{S}_3,
\qquad
\mathbf{Z}_{eq} = \frac{V_{rms}^2}{\mathbf{S}^*},
\qquad
\text{fp} = \frac{P}{|\mathbf{S}|},
\qquad
\mathbf{I} = \left(\frac{\mathbf{S}}{\mathbf{V}}\right)^*
$$

La carga 1 se da por su potencia reactiva: $P_1 = Q_1/\tan(\cos^{-1}0.85) = 60000/0.619744 = 96814.1\,\text{W}$.

*Solución.*
$\mathbf{S}_1 = 96814.1 + j60000$, $\mathbf{S}_2 = 90000 - j50000$ y $\mathbf{S}_3 = 100000\,\text{VA}$:

$$
\mathbf{S} = 286814 + j10000 = 286988\angle 1.99685^\circ\,\text{VA}
$$

a)

$$
\mathbf{Z}_{eq} = \frac{14400}{286988\angle -1.99685^\circ} = 0.0501762\angle 1.99685^\circ = 0.0501458 + j0.00174837\,\Omega
$$

b) $\text{fp} = 286814/286988 = 0.999393$, atrasado.

c)

$$
\mathbf{I} = \frac{286988\angle -1.99685^\circ}{120} = 2391.57\angle -1.99685^\circ = 2390.12 - j83.3333\,\text{A}\ \text{rms}
$$

*Verificación.*
Cada carga, a 120 V, equivale a $\mathbf{Z}_k = V_{rms}^2/\mathbf{S}_k^*$: $0.126428\angle 31.7883^\circ$, $0.139865\angle -29.0546^\circ$ y $0.144\angle 0^\circ\,\Omega$.
Su paralelo da $0.0501458 + j0.00174837\,\Omega$, la misma $\mathbf{Z}_{eq}$.
La parte imaginaria de $\mathbf{I}$ es $-Q/V = -10000/120 = -83.3333\,\text{A}$, como corresponde con la tensión de referencia a $0^\circ$.
