*Planteo.*
En la figura 13.85, la fuente $80\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 8 Ω y el capacitor de $-j2\,\Omega$, la bobina de $j4\,\Omega$ del primario, con el punto arriba.
Está acoplada ($j1\,\Omega$) con la bobina de $j6\,\Omega$ del secundario, también con el punto arriba, en paralelo con el resistor de 2 Ω entre los bornes $a$ (arriba) y $b$.
Se pide el equivalente de Norton entre $a$ y $b$.

*Corriente de cortocircuito.*
Con $a$ unido a $b$, la bobina del secundario queda en cortocircuito (el resistor de 2 Ω no lleva corriente); $\mathbf{I}_1$ baja por el primario y entra por su punto, e $\mathbf{I}_N$ sale por el punto del secundario hacia $a$.
Las tensiones de las dos bobinas, con el $+$ en los puntos, son

$$
\mathbf{V}_1 = j4\,\mathbf{I}_1 - j1\,\mathbf{I}_N,
\qquad
0 = \mathbf{V}_2 = -j6\,\mathbf{I}_N + j1\,\mathbf{I}_1
$$

La segunda da $\mathbf{I}_N = \mathbf{I}_1/6$, y la malla del primario, $80 = (8 - j2 + j4 - j/6)\,\mathbf{I}_1$:

$$
\mathbf{I}_1 = \frac{80}{8 + j1.83333} = 9.50103 - j2.17732\,\text{A},
\qquad
\mathbf{I}_N = \frac{\mathbf{I}_1}{6} = 1.58351 - j0.362887 = 1.62455\angle -12.9074^\circ\,\text{A}
$$

*Tensión de circuito abierto.*
Con $a$ abierto, el secundario es la malla de la bobina y del resistor de 2 Ω, que refleja $1/(2 + j6) = 0.05 - j0.15\,\Omega$ al primario:

$$
\mathbf{I}_1' = \frac{80}{8 + j2 + 0.05 - j0.15} = 9.43936 - j2.16929\,\text{A},
\qquad
\mathbf{V}_{Th} = \frac{2 \cdot j1\,\mathbf{I}_1'}{2 + j6} = 3.04874 + j0.293148\,\text{V}
$$

*Solución.*

$$
\mathbf{Z}_N = \frac{\mathbf{V}_{Th}}{\mathbf{I}_N} = 1.78893 + j0.59509 = 1.88532\angle 18.3997^\circ\,\Omega
$$

*Verificación.*
$\mathbf{Z}_N$ directa, con la fuente anulada: desde $a$-$b$ se ven el resistor de 2 Ω en paralelo con la bobina de $j6\,\Omega$ más la impedancia que el primario refleja, $1/(8 - j2 + j4) = 0.117647 - j0.0294118\,\Omega$:

$$
\mathbf{Z}_N = 2 \parallel (0.117647 + j5.97059) = 1.78893 + j0.59509\,\Omega
$$

El secundario no tiene conexión eléctrica con el primario; la netlist de la caja une $b$ a la referencia, simula los dos casos y da los mismos $\mathbf{I}_N$ y $\mathbf{Z}_N$.
