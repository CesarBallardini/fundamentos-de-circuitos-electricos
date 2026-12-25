*Planteo.*
En la figura 13.89, la fuente de $3\angle 90^\circ\,\text{A}$ (flecha hacia arriba) está en paralelo con el resistor de 4 Ω en el nodo $L$; de $L$, $\mathbf{I}_1$ recorre la bobina de $j10\,\Omega$ (punto a la izquierda) hasta el nodo $m$, del que baja el capacitor de $-j5\,\Omega$ con $\mathbf{I}_3$.
De $m$, $\mathbf{I}_2$ recorre la otra bobina de $j10\,\Omega$ (punto a la izquierda) y el resistor de 8 Ω y baja por la fuente $20\angle 0^\circ\,\text{V}$ ($+$ arriba); el acoplamiento es $k = 0.5$.
Se piden $\mathbf{I}_1$, $\mathbf{I}_2$, $\mathbf{I}_3$ y la energía de las bobinas en $t = 2\,\text{ms}$, con $\omega = 1000\,\text{rad/s}$.
Los fasores de las fuentes no dicen si son de pico o eficaces: se toman eficaces, como hace el libro desde la sección 11.4.

*Ecuaciones.*
$\omega M = 0.5 \cdot 10 = 5\,\Omega$; $\mathbf{I}_1$ e $\mathbf{I}_2$ entran por los puntos, así que la mutua suma en las dos bobinas.

$$
\begin{aligned}
j3 &= \mathbf{V}_L/4 + \mathbf{I}_1 \\
\mathbf{V}_L - \mathbf{V}_m &= j10\,\mathbf{I}_1 + j5\,\mathbf{I}_2 \\
\mathbf{V}_m - 20 &= (8 + j10)\,\mathbf{I}_2 + j5\,\mathbf{I}_1 \\
\mathbf{I}_1 &= \mathbf{V}_m/(-j5) + \mathbf{I}_2
\end{aligned}
$$

*Solución.*
El sistema da $\mathbf{V}_L = -3.01415 + j2.62476\,\text{V}$, $\mathbf{V}_m = 16.0715 - j4.33916\,\text{V}$ y

$$
\mathbf{I}_1 = 0.753538 + j2.34381 = 2.46196\angle 72.1773^\circ\,\text{A},
\qquad
\mathbf{I}_2 = -0.114293 - j0.87049 = 0.877961\angle -97.48^\circ\,\text{A}
$$

$$
\mathbf{I}_3 = \mathbf{I}_1 - \mathbf{I}_2 = 0.867832 + j3.2143 = 3.32939\angle 74.8909^\circ\,\text{A}
$$

Con $L_1 = L_2 = 10/1000 = 10\,\text{mH}$, $M = 5\,\text{mH}$ y los fasores eficaces, $i = \sqrt{2}\,\operatorname{Re}(\mathbf{I}e^{j\omega t})$; en $t = 2\,\text{ms}$, $\omega t = 2\,\text{rad} = 114.592^\circ$:

$$
i_1 = \sqrt{2} \cdot 2.46196\cos(114.592^\circ + 72.1773^\circ) = -3.45747\,\text{A},
\qquad
i_2 = \sqrt{2} \cdot 0.877961\cos(114.592^\circ - 97.48^\circ) = 1.18666\,\text{A}
$$

$$
w = \tfrac{1}{2}L_1 i_1^2 + \tfrac{1}{2}L_2 i_2^2 + M i_1 i_2 = 0.0597704 + 0.00704084 - 0.0205141 = 0.0462972\,\text{J}
$$

*Verificación.*
Balance de potencia (eficaz): la fuente de corriente entrega $\mathbf{V}_L(j3)^* = 7.87428 + j9.04246\,\text{VA}$ y la de tensión, que recibe $\mathbf{I}_2$ por su $+$, $-20\,\mathbf{I}_2^* = 2.28587 - j17.4098\,\text{VA}$: en total, $10.1601 - j8.36733\,\text{VA}$.
Los resistores disipan $3.99681^2/4 + 8 \cdot 0.877961^2 = 10.1601\,\text{W}$, y las bobinas y el capacitor absorben $-8.36733\,\text{var}$.
La energía, por el equivalente T (nodo común $m$; el punto de la segunda bobina queda en $m$, así que la T lleva $-M$): $\tfrac{1}{2}(15\,\text{mH})(i_1^2 + i_2^2) - \tfrac{1}{2}(5\,\text{mH})(i_1 - i_2)^2 = 0.0462972\,\text{J}$, el mismo valor.
Con fasores de pico, las corrientes en el tiempo serían $1/\sqrt{2}$ veces menores y la energía, la mitad.
La netlist de la caja simula el circuito y da los mismos fasores.
