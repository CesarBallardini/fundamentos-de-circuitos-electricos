*Planteo.*
En la figura 10.101, la fuente de $5\angle 45^\circ\,\text{A}$ entrega su corriente al terminal $a$ (flecha hacia arriba) y entre $a$ y $b$ están en paralelo la rama de 8 Ω y $-j6\,\Omega$ en serie y la reactancia de $j10\,\Omega$.
Se pide el equivalente de Thevenin en $a$-$b$.

*Ecuaciones.*
Con la fuente abierta, $\mathbf{Z}_{Th}$ es el paralelo de las dos ramas; a circuito abierto toda la corriente de la fuente pasa por ese paralelo:

$$
\mathbf{Z}_{Th} = (8 - j6) \parallel j10 = \frac{(8 - j6)(j10)}{8 + j4},
\qquad
\mathbf{V}_{Th} = 5\angle 45^\circ\,\mathbf{Z}_{Th}
$$

*Solución.*
$(8 - j6)(j10) = 60 + j80$, y

$$
\mathbf{Z}_{Th} = \frac{60 + j80}{8 + j4} = 10 + j5 = 11.1803\angle 26.5651^\circ\,\Omega
$$

$$
\mathbf{V}_{Th} = 5\angle 45^\circ \cdot 11.1803\angle 26.5651^\circ = 17.6777 + j53.033 = 55.9017\angle 71.5651^\circ\,\text{V}
$$

*Verificación.*
División de corriente: por la rama $8 - j6\,\Omega$ pasa $5\angle 45^\circ \cdot j10/(8 + j4) = -1.76777 + j5.3033\,\text{A}$, y su tensión, $(-1.76777 + j5.3033)(8 - j6) = 17.6777 + j53.033\,\text{V}$, es $\mathbf{V}_{Th}$.
La netlist de la caja simula el circuito.
