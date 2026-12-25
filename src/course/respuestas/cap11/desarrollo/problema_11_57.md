*Planteo.*
En la figura 11.76, la fuente $24\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 4 Ω, el nodo $b$, del que baja el resistor de 1 Ω con la tensión $\mathbf{V}_o$ ($+$ arriba).
De $b$, el capacitor de $-j1\,\Omega$ lleva al nodo $c$, del que baja el inductor de $j2\,\Omega$; de $c$, el resistor de 2 Ω llega al nodo $d$, donde la fuente de corriente controlada $2\mathbf{V}_o$ (flecha hacia arriba) inyecta su corriente desde la referencia.
Se piden $P$, $Q$ y $\mathbf{S}$ que entrega la fuente controlada.
El enunciado no dice si el fasor es de pico o eficaz: se toma eficaz, como hace el libro desde la sección 11.4; con el fasor de pico las potencias son la mitad.

*Ecuaciones.*
La LCK en $b$, $c$ y $d$ (con $1/(-j1) = j$ y $1/(j2) = -j0.5$):

$$
\begin{aligned}
(1.25 + j)\,\mathbf{V}_b - j\mathbf{V}_c &= 6 \\
-j\mathbf{V}_b + (0.5 + j0.5)\,\mathbf{V}_c - 0.5\mathbf{V}_d &= 0 \\
-2\mathbf{V}_b - 0.5\mathbf{V}_c + 0.5\mathbf{V}_d &= 0
\end{aligned}
$$

La última dice que la corriente del resistor de 2 Ω, de $d$ a $c$, es la de la fuente, $2\mathbf{V}_o$, con $\mathbf{V}_o = \mathbf{V}_b$.
La fuente entrega $\mathbf{S} = \mathbf{V}_d(2\mathbf{V}_o)^*$, porque su corriente sale hacia $d$.

*Solución.*

$$
\mathbf{V}_b = -1.92701 + j0.70073\,\text{V},
\qquad
\mathbf{V}_c = -1.05109 + j9.10949\,\text{V},
\qquad
\mathbf{V}_d = -8.75912 + j11.9124\,\text{V}
$$

$$
\mathbf{S} = \mathbf{V}_d(2\mathbf{V}_b)^* = 14.7861\angle 126.327^\circ \cdot 4.10092\angle -160.017^\circ = 50.4526 - j33.635\,\text{VA}
$$

$P = 50.4526\,\text{W}$ y $Q = -33.635\,\text{VAR}$: la fuente entrega potencia activa y absorbe reactiva.
Con el fasor de pico: $P = 25.2263\,\text{W}$, $Q = -16.8175\,\text{VAR}$.

*Verificación.*
Conservación de la potencia compleja.
La fuente de 24 V entrega $24 \cdot \mathbf{I}_4^* = 155.562 + j4.20438\,\text{VA}$, con $\mathbf{I}_4 = (24 - \mathbf{V}_b)/4 = 6.48412\angle -1.54816^\circ\,\text{A}$; las dos fuentes juntas entregan $206.015 - j29.4307\,\text{VA}$.
Los resistores absorben $168.175 + 4.20438 + 33.635 = 206.015\,\text{W}$ (4 Ω, 1 Ω y 2 Ω, este último con $|2\mathbf{V}_o| = 4.10092\,\text{A}$).
El capacitor, con $8.45426\,\text{A}$, absorbe $-71.4745\,\text{VAR}$, y el inductor, con $4.58496\,\text{A}$, $42.0438\,\text{VAR}$: suman $-29.4307\,\text{VAR}$.
La netlist de la caja simula el circuito y da la misma potencia compleja.
El apéndice G imprime $25.23 - j16.82\,\text{VA}$, la lectura con el fasor de pico.
