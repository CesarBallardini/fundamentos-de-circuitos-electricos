*Planteo.*
En la figura 10.124, la fuente de $24\angle 0^\circ\,\text{V}$ tiene el $+$ en el nodo superior izquierdo $T$ y el $-$ en el nodo $M$, al que la fuente de $4\angle 0^\circ\,\text{A}$ inyecta su corriente desde la referencia.
De $M$ sale el resistor de 10 Ω hasta el nodo central $Q$, del que baja la reactancia de $j4\,\Omega$; de $T$ sale la reactancia de $-j2\,\Omega$ hasta el nodo $R$, unido a $Q$ por el resistor de 30 Ω.
De $R$ salen el resistor de 25 Ω y, en serie, el de 40 Ω a la referencia, con $\mathbf{V}_o$ ($+$ arriba) en este último.
Se pide $\mathbf{V}_o$ con el simulador, con $\omega = 1\,\text{rad/s}$.

*Ecuaciones.*
Para el simulador, a $\omega = 1\,\text{rad/s}$ la reactancia de $j4\,\Omega$ es un inductor de 4 H y la de $-j2\,\Omega$ un capacitor de 0.5 F, y el análisis `.ac` se hace en un solo punto, $f = 1/(2\pi) = 0.159155\,\text{Hz}$.
El mismo circuito por análisis nodal: $M$ y $T$ forman un supernodo con $\mathbf{V}_T = \mathbf{V}_M + 24$, y los 25 Ω y 40 Ω en serie suman 65 Ω.

$$
\begin{bmatrix} 0.1 + j0.5 & -0.1 & -j0.5 \\ -0.1 & 0.133333 - j0.25 & -0.0333333 \\ -j0.5 & -0.0333333 & 0.0487179 + j0.5 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_M \\ \mathbf{V}_Q \\ \mathbf{V}_R \end{bmatrix}
=
\begin{bmatrix} 4 - j12 \\ 0 \\ j12 \end{bmatrix}
$$

La primera fila es la LCK del supernodo (los 24 V a través de $-j2\,\Omega$ aportan $24/(-j2) = j12\,\text{A}$), la segunda la de $Q$ y la tercera la de $R$.

*Solución.*
El sistema da $\mathbf{V}_M = 20.0284 + j10.578\,\text{V}$, $\mathbf{V}_Q = 0.907933 + j13.3244\,\text{V}$ y $\mathbf{V}_R = 43.4792 + j14.7539\,\text{V}$.
Por el divisor de los 25 y 40 Ω:

$$
\mathbf{V}_o = \mathbf{V}_R\,\frac{40}{65} = 26.7564 + j9.07933 = 28.2549\angle 18.7438^\circ\,\text{V}
$$

*Verificación.*
Balance de potencia compleja.
La corriente que sale de $T$ por la reactancia, $(\mathbf{V}_T - \mathbf{V}_R)/(-j2)$ con $\mathbf{V}_T = 44.0284 + j10.578\,\text{V}$, atraviesa la fuente de tensión de $-$ a $+$: esa fuente entrega $25.0554 - j3.29562\,\text{VA}$, y la de corriente, $\tfrac{1}{2}\mathbf{V}_M \cdot 4 = 40.0568 + j21.156\,\text{VA}$.
En total, $65.1123 + j17.8604\,\text{VA}$, lo mismo que disipan los resistores (65.1123 W) y absorben las reactancias (17.8604 var).
La respuesta impresa en el apéndice G, $11.27\angle 128.1^\circ\,\text{V}$, no cumple estas ecuaciones; se obtiene con la fuente de corriente invertida y los signos de $-j2\,\Omega$ y $j4\,\Omega$ intercambiados.
La netlist de la caja da el mismo fasor.
