*Planteo.*
En la figura 13.116, la fuente $24\angle 0^\circ\,\text{V}$ ($+$ arriba) envía $\mathbf{I}_1$ por el resistor de 5 Ω y el capacitor de $-j2\,\Omega$ al primario de un transformador ideal 1:2.
Su secundario alimenta, por un resistor de 8 Ω, el primario de un ideal 1:3, cuyo secundario tiene en serie 36 Ω y una bobina de $j18\,\Omega$.
Se piden la impedancia de entrada por impedancia reflejada y la corriente $\mathbf{I}_1$.

*Ecuaciones.*
Cada impedancia del secundario de un ideal $1:n$ se ve desde su primario dividida por $n^2$; los puntos no cambian la impedancia reflejada.
Del extremo derecho hacia la fuente, con $n = 3$ y luego $n = 2$:

$$
\mathbf{Z}_{ent} = 5 - j2 + \frac{1}{2^2}\left[8 + \frac{36 + j18}{3^2}\right],
\qquad
\mathbf{I}_1 = \frac{24}{\mathbf{Z}_{ent}}
$$

*Solución.*
$(36 + j18)/9 = 4 + j2\,\Omega$; con los 8 Ω, $12 + j2\,\Omega$; dividido por 4, $3 + j0.5\,\Omega$:

$$
\mathbf{Z}_{ent} = 5 - j2 + 3 + j0.5 = 8 - j1.5 = 8.13941\angle -10.6197^\circ\,\Omega
$$

$$
\mathbf{I}_1 = \frac{24}{8.13941\angle -10.6197^\circ} = 2.89811 + j0.543396 = 2.94862\angle 10.6197^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia: la fuente entrega $24\,\mathbf{I}_1^* = 69.5547 - j13.0415\,\text{VA}$ (en W y var si el fasor es eficaz).
Las corrientes de las otras dos mallas valen, en módulo, $|\mathbf{I}_1|/2$ y $|\mathbf{I}_1|/6$; con $|\mathbf{I}_1|^2 = 8.69434\,\text{A}^2$, los resistores disipan $5 \cdot 8.69434 + 8 \cdot 8.69434/4 + 36 \cdot 8.69434/36 = 43.4717 + 17.3887 + 8.69434 = 69.5547\,\text{W}$.
La reactiva es $-2 \cdot 8.69434 + 18 \cdot 8.69434/36 = -17.3887 + 4.34717 = -13.0415\,\text{var}$, la misma.
La netlist de la caja simula el circuito y da la misma corriente.
