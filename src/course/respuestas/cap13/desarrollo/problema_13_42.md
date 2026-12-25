*Planteo.*
En la figura 13.107, la fuente $80\angle 0^\circ\,\text{V}$ eficaces ($+$ arriba) alimenta, por el resistor de 50 Ω y el capacitor de $-j1\,\Omega$, el primario de un transformador ideal 1:2 con los dos puntos arriba.
El secundario alimenta la bobina de $j20\,\Omega$ y el resistor de 2 Ω en serie.
Se pide la potencia del resistor de 2 Ω.

*Ecuaciones.*
Con $n = 2$, la carga del secundario se refleja dividida por $n^2 = 4$; con los puntos arriba, $|\mathbf{I}_2| = |\mathbf{I}_1|/n$:

$$
\mathbf{Z}_\text{ent} = 50 - j1 + \frac{2 + j20}{4},
\qquad
\mathbf{I}_1 = \frac{80}{\mathbf{Z}_\text{ent}},
\qquad
P_{2\,\Omega} = |\mathbf{I}_2|^2 \cdot 2
$$

*Solución.*
La reflejada es $0.5 + j5\,\Omega$ y $\mathbf{Z}_\text{ent} = 50.5 + j4\,\Omega$:

$$
\mathbf{I}_1 = \frac{80}{50.5 + j4} = 1.57921\angle -4.52882^\circ\,\text{A},
\qquad
|\mathbf{I}_2| = \frac{1.57921}{2} = 0.789606\,\text{A}
$$

$$
P_{2\,\Omega} = 0.789606^2 \cdot 2 = 1.24696\,\text{W}
$$

*Verificación.*
Balance de potencia: la fuente entrega $80\,\mathbf{I}_1^* = 125.943 + j9.97565\,\text{VA}$; el resistor de 50 Ω disipa $1.57921^2 \cdot 50 = 124.696\,\text{W}$, y el de 2 Ω los $1.24696\,\text{W}$ restantes.
La potencia que la carga recibe es la de la parte real de la reflejada: $|\mathbf{I}_1|^2 \cdot 0.5 = 1.24696\,\text{W}$.
Del lado del secundario, $\mathbf{V}_2 = 2\,\mathbf{V}_1 = 2(0.5 + j5)\,\mathbf{I}_1 = 15.8709\angle 79.7606^\circ\,\text{V}$, igual a $\mathbf{I}_2(2 + j20)$.
La netlist de la caja simula el circuito y da la misma potencia.
