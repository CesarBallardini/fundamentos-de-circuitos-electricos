*Planteo.*
En la figura 13.127, la fuente $40\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por una bobina de $j4\,\Omega$ y un resistor de 6 Ω, el primario de un transformador ideal 2:5.
Su secundario, con un resistor de 8 Ω y un capacitor de $-j20\,\Omega$ en serie, alimenta el primario de un ideal 1:3, cuyo secundario tiene la carga de 18 Ω en serie con $j45\,\Omega$.
Se piden a) la potencia compleja que entrega la fuente y b) la potencia promedio del resistor de 18 Ω.

*Ecuaciones.*
Los puntos no cambian las impedancias reflejadas ni las potencias.
Con $n_1 = 5/2$ y $n_2 = 3$, de derecha a izquierda:

$$
\mathbf{Z}_{ent} = 6 + j4 + \frac{1}{(5/2)^2}\left[8 - j20 + \frac{18 + j45}{3^2}\right],
\qquad
\mathbf{S} = \frac{|\mathbf{V}_s|^2}{\mathbf{Z}_{ent}^*}
$$

Los módulos de las corrientes cumplen $|\mathbf{I}_2| = |\mathbf{I}_1|/2.5$ e $|\mathbf{I}_3| = |\mathbf{I}_2|/3$.

*Solución.*
$(18 + j45)/9 = 2 + j5\,\Omega$; con $8 - j20$, $10 - j15\,\Omega$; dividido por 6.25, $1.6 - j2.4\,\Omega$; $\mathbf{Z}_{ent} = 7.6 + j1.6\,\Omega$.

a) Con el fasor eficaz (la figura no lo rotula):

$$
\mathbf{S} = \frac{1600}{7.6 - j1.6} = 201.592 + j42.4403 = 206.010\angle 11.8887^\circ\,\text{VA}
$$

b) $|\mathbf{I}_1|^2 = 1600/|\mathbf{Z}_{ent}|^2 = 1600/60.32 = 26.5252\,\text{A}^2$ e $|\mathbf{I}_3|^2 = 26.5252/(6.25 \cdot 9)$:

$$
P_{18} = 18 \cdot \frac{26.5252}{56.25} = 8.48806\,\text{W}
$$

que es la parte de la resistencia reflejada debida a los 18 Ω, $2/6.25 = 0.32\,\Omega$, por $|\mathbf{I}_1|^2$.

*Verificación.*
Balance elemento por elemento: la activa es $26.5252 \cdot (6 + 8/6.25 + 18/56.25) = 26.5252 \cdot 7.6 = 201.592\,\text{W}$ y la reactiva $26.5252 \cdot (4 - 20/6.25 + 45/56.25) = 26.5252 \cdot 1.6 = 42.4403\,\text{var}$, la $\mathbf{S}$ de la fuente.
La netlist de la caja simula el circuito y da las mismas potencias.
