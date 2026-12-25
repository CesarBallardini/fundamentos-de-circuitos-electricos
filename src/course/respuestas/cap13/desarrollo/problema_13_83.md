*Planteo.*
En la figura 13.144, la fuente $6\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por un resistor de 1 Ω, el primario de un transformador ideal 1:2 con los dos puntos arriba.
Del borne superior del secundario, $\mathbf{I}_x$ recorre un capacitor de $-j10\,\Omega$ hasta el nodo $b$, del que baja un resistor de 8 Ω con $\mathbf{V}_x$ ($+$ arriba); de $b$ siguen un resistor de 6 Ω y una fuente dependiente $2\mathbf{V}_x$ (con el $+$ del lado del resistor) hasta el borne superior $d$ del primario de un ideal 2:1, con los dos puntos abajo.
El secundario de este tiene la carga de $4\,\Omega$ en serie con $j2\,\Omega$, con $\mathbf{V}_o$ ($+$ arriba).
Se piden $\mathbf{I}_x$ y $\mathbf{V}_x$ (también resulta $\mathbf{V}_o$).

*Ecuaciones.*
Segundo transformador ($n = 1/2$): con los dos puntos abajo, los bornes de arriba también se corresponden, y $\mathbf{V}_o = \mathbf{V}_d/2$; la carga se ve desde $d$ como $(4 + j2)/(1/2)^2 = 16 + j8\,\Omega$.
Primer transformador ($n = 2$): visto desde su secundario, la fuente y el resistor de 1 Ω equivalen a $2 \cdot 6 = 12\,\text{V}$ en serie con $1 \cdot 2^2 = 4\,\Omega$, y la corriente del primario es $2\,\mathbf{I}_x$.
Si $\mathbf{I}_r$ es la corriente de $b$ hacia $d$ por el resistor de 6 Ω, la malla de la derecha da $\mathbf{V}_x - 6\,\mathbf{I}_r - 2\mathbf{V}_x = (16 + j8)\,\mathbf{I}_r$, es decir, $\mathbf{I}_r = -\mathbf{V}_x/(22 + j8)$; la ley de nodos en $b$:

$$
\frac{12 - \mathbf{V}_x}{4 - j10} = \frac{\mathbf{V}_x}{8} - \frac{\mathbf{V}_x}{22 + j8},
\qquad
\mathbf{I}_x = \frac{12 - \mathbf{V}_x}{4 - j10}
$$

*Solución.*

$$
\mathbf{V}_x = 6.29686 + j3.34956 = 7.13232\angle 28.0103^\circ\,\text{V},
\qquad
\mathbf{I}_x = 0.485415 + j0.376148 = 0.614097\angle 37.7721^\circ\,\text{A}
$$

Con $\mathbf{I}_r = 0.304677\angle -171.973^\circ\,\text{A}$, $\mathbf{V}_d = (16 + j8)\,\mathbf{I}_r = 5.45024\angle -145.408^\circ\,\text{V}$ y

$$
\mathbf{V}_o = \frac{\mathbf{V}_d}{2} = 2.72512\angle -145.408^\circ\,\text{V}
$$

*Verificación.*
Balance de potencia (en W y var si el fasor es eficaz): la fuente de 6 V entrega $6\,(2\mathbf{I}_x)^* = 5.82498 - j4.51378\,\text{VA}$ y la dependiente, recorrida por $\mathbf{I}_r$ de su $+$ a su $-$, absorbe $2\mathbf{V}_x\mathbf{I}_r^* = -4.08445 - j1.48525\,\text{VA}$, es decir, entrega $4.08445\,\text{W}$.
Los resistores disipan $1 \cdot 1.22819^2 + 8 \cdot 0.891540^2 + 6 \cdot 0.304677^2 + 4 \cdot 0.609355^2 = 9.90943\,\text{W} = 5.82498 + 4.08445$, con la corriente de la carga $2\mathbf{I}_r$ en módulo; la reactiva de los elementos, $-10 \cdot 0.614097^2 + 2 \cdot 0.609355^2 = -3.02853\,\text{var}$, es $-4.51378 + 1.48525$.
La netlist de la caja simula el circuito con los dos subcircuitos ideales y la fuente controlada y da los mismos valores.
La respuesta impresa en el apéndice G, $1.08\angle 33.91^\circ\,\text{A}$ y $15.14\angle -34.21^\circ\,\text{V}$, no resulta del circuito.
