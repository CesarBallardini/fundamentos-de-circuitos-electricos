*Planteo.*
En la figura 11.35, la fuente de $2\angle 0^\circ\,\text{A}$ del centro, con la flecha hacia arriba, inyecta su corriente en el nodo superior derecho, del que baja el resistor de 5 Ω.
Del mismo nodo sale hacia la izquierda la reactancia de $j1\,\Omega$, que sigue por la de $-j4\,\Omega$ hasta el nodo inferior: las dos reactancias quedan en serie y forman una sola rama en paralelo con el resistor.
Se pide la potencia promedio de cada elemento; los fasores son de pico, así que $P = \tfrac{1}{2}\operatorname{Re}(\mathbf{V}\mathbf{I}^*)$.

*Ecuaciones.*
La rama reactiva vale $j1 - j4 = -j3\,\Omega$, y la fuente ve

$$
\mathbf{Z} = 5 \parallel (-j3) = \frac{5(-j3)}{5 - j3} = 1.32353 - j2.20588\,\Omega
$$

La tensión del nodo superior derecho (respecto del inferior) es $\mathbf{V} = 2\,\mathbf{Z}$, y las corrientes de rama, $\mathbf{I}_R = \mathbf{V}/5$ e $\mathbf{I}_X = \mathbf{V}/(-j3)$.

*Solución.*

$$
\mathbf{V} = 2.64706 - j4.41176 = 5.14496\angle -59.0362^\circ\,\text{V}
$$

$$
\mathbf{I}_R = 1.02899\angle -59.0362^\circ\,\text{A},
\qquad
\mathbf{I}_X = 1.71499\angle 30.9638^\circ\,\text{A}
$$

La fuente entrega $P = \tfrac{1}{2}\operatorname{Re}(\mathbf{V} \cdot 2) = 2.64706\,\text{W}$, y el resistor absorbe

$$
P_{5\,\Omega} = \tfrac{1}{2}\,|\mathbf{I}_R|^2 \cdot 5 = \tfrac{1}{2} \cdot 1.02899^2 \cdot 5 = 2.64706\,\text{W}
$$

El inductor y el capacitor absorben $P = 0$: su tensión y su corriente están en cuadratura.

*Verificación.*
Conservación de la potencia compleja.
La fuente entrega $\tfrac{1}{2}\mathbf{V} \cdot 2^* = 2.64706 - j4.41176\,\text{VA}$.
El resistor absorbe $2.64706\,\text{W}$; la reactancia de $j1\,\Omega$, $\tfrac{1}{2} \cdot 1.71499^2 \cdot 1 = 1.47059\,\text{VAR}$, y la de $-j4\,\Omega$, $-\tfrac{1}{2} \cdot 1.71499^2 \cdot 4 = -5.88235\,\text{VAR}$, que suman $-4.41176\,\text{VAR}$.
La netlist de la caja simula el circuito a $\omega = 1\,\text{rad/s}$ y da las mismas potencias.
