*Planteo.*
Figura 10.99 a): entre $a$ y $b$ está la fuente de $2\angle 0^\circ\,\text{A}$ (flecha de $b$ hacia $a$), y en paralelo con ella la rama formada por el resistor de 6 Ω en serie con el paralelo de $j4\,\Omega$ y $-j2\,\Omega$.
Figura 10.99 b): la fuente de $120\angle 45^\circ\,\text{V}$ ($+$ arriba) llega por el resistor de 30 Ω a un nodo $M$ del que bajan el resistor de 60 Ω y, en serie, la reactancia de $j10\,\Omega$ y la de $-j5\,\Omega$; el terminal $a$ está entre las dos reactancias y $b$ es la referencia.
Se piden los equivalentes de Thevenin y de Norton en $a$-$b$.

*Impedancia de Thevenin.*
a) Con la fuente abierta queda la rama: $j4 \parallel (-j2) = 8/(j2) = -j4\,\Omega$, y $\mathbf{Z}_{Th} = 6 - j4 = 7.2111\angle -33.6901^\circ\,\Omega$.
b) Con la fuente en corto, los 30 Ω y los 60 Ω quedan en paralelo (20 Ω), en serie con $j10\,\Omega$, y todo en paralelo con $-j5\,\Omega$:

$$
\mathbf{Z}_{Th} = -j5 \parallel (20 + j10) = 1.17647 - j5.29412 = 5.42326\angle -77.4712^\circ\,\Omega
$$

*Tensión de circuito abierto.*
a) Toda la corriente de la fuente circula por la rama: $\mathbf{V}_{Th} = 2\,\mathbf{Z}_{Th} = 12 - j8 = 14.4222\angle -33.6901^\circ\,\text{V}$.
b) La rama de las reactancias vale $j10 - j5 = j5\,\Omega$, en paralelo con 60 Ω da $0.413793 + j4.96552\,\Omega$, y

$$
\mathbf{V}_M = 120\angle 45^\circ\,\frac{0.413793 + j4.96552}{30.4138 + j4.96552} = -9.98268 + j16.6378\,\text{V},
\qquad
\mathbf{V}_{Th} = \mathbf{V}_M\,\frac{-j5}{j5} = -\mathbf{V}_M
$$

$$
\mathbf{V}_{Th} = 9.98268 - j16.6378 = 19.4029\angle -59.0362^\circ\,\text{V}
$$

*Solución.*
a) $\mathbf{Z}_N = 6 - j4\,\Omega$ e $\mathbf{I}_N = \mathbf{V}_{Th}/\mathbf{Z}_{Th} = 2\angle 0^\circ\,\text{A}$: la fuente misma.
b) $\mathbf{Z}_N = 1.17647 - j5.29412\,\Omega$ e

$$
\mathbf{I}_N = \frac{9.98268 - j16.6378}{1.17647 - j5.29412} = 3.39411 + j1.13137 = 3.57771\angle 18.4349^\circ\,\text{A}
$$

*Verificación.*
a) Con $a$-$b$ en corto, la rama queda anulada y toda la corriente de la fuente pasa por el corto: $\mathbf{I}_N = 2\,\text{A}$.
b) Con $a$-$b$ en corto, la reactancia de $-j5\,\Omega$ queda anulada; $M$ ve $60 \parallel j10 = 1.62162 + j9.72973\,\Omega$, $\mathbf{V}_M = 120\angle 45^\circ\,(1.62162 + j9.72973)/(31.6216 + j9.72973) = -11.3137 + j33.9411\,\text{V}$, y la corriente de la reactancia $j10\,\Omega$, $\mathbf{V}_M/(j10) = 3.39411 + j1.13137\,\text{A}$, coincide con $\mathbf{I}_N$.
La netlist de la caja simula los dos circuitos.
