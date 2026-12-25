*Planteo.*
En la figura 13.128, la fuente $12\angle 0^\circ\,\text{V}$ ($+$ arriba), un resistor de 1 Ω y el primario de un transformador ideal 1:2 forman la malla izquierda, de corriente $\mathbf{I}_1$ en sentido horario.
La malla del centro, de corriente $\mathbf{I}_2$, recorre el secundario del primero, un capacitor de $-j6\,\Omega$, un resistor de 7 Ω y el primario de un ideal 1:3; la de la derecha, el secundario de este, un resistor de 9 Ω y una bobina de $j18\,\Omega$.
Los puntos están arriba en los dos devanados del primero y en el primario del segundo; el del secundario del segundo está abajo.
Errata del enunciado: la malla de la derecha se rotula $\mathbf{I}_1$; se toma $\mathbf{I}_3$.
Se piden las corrientes de malla, todas en sentido horario.

*Ecuaciones.*
Primer transformador ($n = 2$): $\mathbf{I}_1$ entra por el punto del primario e $\mathbf{I}_2$ sale por el del secundario, así que $\mathbf{I}_2 = \mathbf{I}_1/2$.
Segundo ($n = 3$): $\mathbf{I}_2$ entra por el punto del primario e $\mathbf{I}_3$, que sube por el secundario, entra por su punto (abajo): $\mathbf{I}_3 = -\mathbf{I}_2/3$.
Las impedancias reflejadas no dependen de los puntos:

$$
\mathbf{Z}_{ent} = 1 + \frac{1}{2^2}\left[7 - j6 + \frac{9 + j18}{3^2}\right],
\qquad
\mathbf{I}_1 = \frac{12}{\mathbf{Z}_{ent}}
$$

*Solución.*
$(9 + j18)/9 = 1 + j2\,\Omega$; con $7 - j6$, $8 - j4\,\Omega$; dividido por 4, $2 - j1\,\Omega$; $\mathbf{Z}_{ent} = 3 - j1\,\Omega$:

$$
\mathbf{I}_1 = \frac{12}{3 - j1} = 3.6 + j1.2 = 3.79473\angle 18.4349^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 1.8 + j0.6 = 1.89737\angle 18.4349^\circ\,\text{A}
$$

$$
\mathbf{I}_3 = -\frac{\mathbf{I}_2}{3} = -0.6 - j0.2 = 0.632456\angle -161.565^\circ\,\text{A}
$$

*Verificación.*
Mallas con las tensiones de los devanados: el primario del primero tiene $(2 - j1)\,\mathbf{I}_1 = 8.4 - j1.2\,\text{V}$ y su secundario el doble, $16.8 - j2.4\,\text{V}$; restando $(7 - j6)\,\mathbf{I}_2 = 16.2 - j6.6\,\text{V}$ queda $0.6 + j4.2\,\text{V}$ en el primario del segundo (con el $+$ en su punto).
El secundario del segundo tiene $3\,(0.6 + j4.2) = 1.8 + j12.6\,\text{V}$ con el $+$ abajo, de modo que su borne superior está a $-1.8 - j12.6\,\text{V}$, que es $(9 + j18)\,\mathbf{I}_3$.
Balance: la fuente entrega $12\,\mathbf{I}_1^* = 43.2 - j14.4\,\text{VA}$; los resistores disipan $1 \cdot 14.4 + 7 \cdot 3.6 + 9 \cdot 0.4 = 43.2\,\text{W}$ y los elementos reactivos absorben $-6 \cdot 3.6 + 18 \cdot 0.4 = -14.4\,\text{var}$.
La netlist de la caja simula el circuito y da las mismas corrientes.
La respuesta impresa en el apéndice G, $\mathbf{I}_3 = 0.6325\angle 161.6^\circ\,\text{A}$, omite el signo menos del ángulo.
