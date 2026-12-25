*Planteo.*
En la figura 11.51, la fuente de $120\angle 0^\circ\,\text{V}$ ($+$ arriba) llega por el resistor de 40 Ω, con $\mathbf{I}_o$ hacia la derecha, al nodo $b$, del que bajan las reactancias de $j20\,\Omega$ y $-j10\,\Omega$.
De $b$, la fuente de tensión controlada $4\mathbf{I}_o$ ($+$ del lado de $b$) lleva al nodo $c$, del que bajan otra reactancia de $-j10\,\Omega$ y la resistencia de carga $R_L$.
Se piden el $R_L$ de máxima potencia y esa potencia; los fasores son de pico.

*Tensión de Thevenin.*
Con $\mathbf{I}_o = (120 - \mathbf{V}_b)/40$, la fuente controlada da $\mathbf{V}_c = \mathbf{V}_b - 4\mathbf{I}_o = 1.1\mathbf{V}_b - 12$.
Sin $R_L$, la corriente que pasa por la fuente controlada es la de la reactancia de $c$, y la LCK en $b$ queda

$$
\frac{120 - \mathbf{V}_b}{40} = \frac{\mathbf{V}_b}{j20} + \frac{\mathbf{V}_b}{-j10} + \frac{1.1\mathbf{V}_b - 12}{-j10}
\quad\Rightarrow\quad
\mathbf{V}_b(0.025 + j0.16) = 3 + j1.2
$$

$$
\mathbf{V}_b = 10.1811 - j17.1592\,\text{V},
\qquad
\mathbf{V}_{Th} = \mathbf{V}_c = -0.800763 - j18.8751 = 18.8921\angle -92.4293^\circ\,\text{V}
$$

*Impedancia de Thevenin.*
Con la fuente de 120 V en cortocircuito, $\mathbf{I}_o = -\mathbf{V}_b/40$ y $\mathbf{V}_c = 1.1\mathbf{V}_b$; con 1 A inyectado en $c$, la misma LCK da $\mathbf{V}_b(0.025 + j0.16) = 1$:

$$
\mathbf{Z}_{Th} = 1.1\,\mathbf{V}_b = \frac{1.1}{0.025 + j0.16} = 1.04862 - j6.71115\,\Omega
$$

*Solución.*
La carga es resistiva, así que $R_L = |\mathbf{Z}_{Th}| = 6.79258\,\Omega$, y

$$
\mathbf{I} = \frac{\mathbf{V}_{Th}}{\mathbf{Z}_{Th} + R_L} = 1.83044\angle -51.8696^\circ\,\text{A},
\qquad
P_{máx} = \tfrac{1}{2} \cdot 1.83044^2 \cdot 6.79258 = 11.3794\,\text{W}
$$

*Verificación.*
Corriente de cortocircuito: con $c$ en la referencia, $\mathbf{V}_b = 12/1.1 = 10.9091\,\text{V}$, $\mathbf{I}_o = 2.72727\,\text{A}$, y por la fuente controlada pasan $\mathbf{I}_o - \mathbf{V}_b/(j20) - \mathbf{V}_b/(-j10) = 2.72727 - j0.545455\,\text{A}$.
El cociente $\mathbf{V}_{Th}/\mathbf{I}_{cc} = 1.04862 - j6.71115\,\Omega$ confirma $\mathbf{Z}_{Th}$.
La netlist de la caja calcula $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$ con dos copias del circuito y da los mismos valores.
