*Planteo.*
En la figura 13.76, la fuente $12\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 2 Ω, la bobina de $j6\,\Omega$, con el punto arriba.
Está acoplada ($j1\,\Omega$) con la bobina de $j4\,\Omega$, con el punto abajo, que cierra el secundario con el resistor de 1 Ω, el capacitor de $-j1\,\Omega$ y el resistor de 1 Ω de la derecha, sobre el que está $\mathbf{V}_o$ ($+$ arriba).
Se pide $\mathbf{V}_o$.

*Ecuaciones.*
Con las corrientes de malla $\mathbf{I}_1$ (primario) e $\mathbf{I}_2$ (secundario) en sentido horario, $\mathbf{I}_1$ baja por la bobina de $j6\,\Omega$ y entra por su punto; $\mathbf{I}_2$ sube por la de $j4\,\Omega$ y entra por su punto, que está abajo.
Las dos entran por los puntos: la tensión mutua suma, $+j1\,\Omega$ en cada ecuación.

$$
(2 + j6)\,\mathbf{I}_1 + j1\,\mathbf{I}_2 = 12,
\qquad
j1\,\mathbf{I}_1 + (1 - j1 + 1 + j4)\,\mathbf{I}_2 = 0
$$

La segunda da $\mathbf{I}_2 = -j\mathbf{I}_1/(2 + j3)$, y $\mathbf{V}_o = 1 \cdot \mathbf{I}_2$, porque $\mathbf{I}_2$ baja por el resistor de la derecha.

*Solución.*
Al sustituir, la impedancia vista por la fuente es $2 + j6 + 1/(2 + j3) = 2.15385 + j5.76923\,\Omega$:

$$
\mathbf{I}_1 = \frac{12}{2.15385 + j5.76923} = 0.681542 - j1.82556 = 1.94863\angle -69.5277^\circ\,\text{A}
$$

$$
\mathbf{V}_o = \mathbf{I}_2 = \frac{-j\,\mathbf{I}_1}{2 + j3} = -0.438134 + j0.31643 = 0.540453\angle 144.162^\circ\,\text{V}
$$

*Verificación.*
Balance de potencia (fasores de pico): la fuente entrega $\tfrac{1}{2} \cdot 12\,\mathbf{I}_1^* = 4.08925 + j10.9533\,\text{VA}$.
Los resistores disipan $\tfrac{1}{2} \cdot 2 \cdot 1.94863^2 + \tfrac{1}{2} \cdot 2 \cdot 0.540453^2 = 3.79717 + 0.292089 = 4.08925\,\text{W}$, la misma potencia activa.
La impedancia de entrada coincide con la de la reflejada, $\omega^2M^2/\mathbf{Z}_{22} = 1/(2 + j3)$, que no depende de los puntos; los puntos sólo fijan la fase de $\mathbf{V}_o$.
La netlist de la caja simula el circuito y da el mismo fasor.
