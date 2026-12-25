*Planteo.*
En la figura 11.90, una fuente de 240 V rms a 50 Hz alimenta tres cargas en paralelo: $80 - j50\,\Omega$, $120 + j70\,\Omega$ y $60 + j0\,\Omega$.
Se piden la potencia compleja total y el factor de potencia.

*Ecuaciones.*
Cada carga tiene aplicada la tensión de la fuente, así que

$$
\mathbf{S} = \sum_k \frac{V_{rms}^2}{\mathbf{Z}_k^*},
\qquad
\text{fp} = \frac{P}{|\mathbf{S}|}
$$

*Solución.*
Con $V_{rms}^2 = 57600\,\text{V}^2$:

$$
\frac{57600}{80 + j50} = 517.753 - j323.596,
\qquad
\frac{57600}{120 - j70} = 358.135 + j208.912,
\qquad
\frac{57600}{60} = 960\ \ \text{VA}
$$

a)

$$
\mathbf{S} = 1835.89 - j114.684 = 1839.47\angle -3.57449^\circ\,\text{VA}
$$

b) $\text{fp} = 1835.89/1839.47 = 0.998055$, adelantado ($Q < 0$: domina la carga capacitiva).

*Verificación.*
La impedancia equivalente del paralelo es $\mathbf{Z}_{eq} = 31.2525 - j1.95227 = 31.3134\angle -3.57449^\circ\,\Omega$, y $V_{rms}^2/\mathbf{Z}_{eq}^* = 1835.89 - j114.684\,\text{VA}$, la misma potencia; el fp es $\cos 3.57449^\circ$.
La netlist de la caja simula las tres cargas y da la misma $\mathbf{S}$ y el mismo fp.
El apéndice G imprime además un inciso c), «no es necesaria ninguna corrección», que el enunciado de esta edición no pide.
