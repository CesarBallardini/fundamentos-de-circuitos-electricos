*Planteo.*
En la figura 13.138, un transformador trifásico Y-Δ con 2640 V de línea en el primario alimenta, por un alimentador de $0.05 + j0.1\,\Omega$ por fase, una carga equilibrada de 60 kVA con fp 0.85 en adelanto y 240 V de línea en la carga.
Se piden los módulos de a) la corriente de línea de la carga, b) la tensión de línea en los bornes del secundario y c) la corriente de línea del primario.

*Ecuaciones.*
Se trabaja con el equivalente por fase en estrella del secundario: la carga tiene $240/\sqrt{3}\,\text{V}$ de fase, tomada como referencia, y su corriente adelanta $\arccos 0.85 = 31.7883^\circ$.
La tensión de fase en los bornes del transformador suma la caída del alimentador; el transformador ideal conserva la potencia compleja que entrega:

$$
I_L = \frac{S}{\sqrt{3} \cdot 240},
\qquad
\mathbf{V}_s = \frac{240}{\sqrt{3}} + I_L\angle 31.7883^\circ\,(0.05 + j0.1),
\qquad
I_{Lp} = \frac{|3\,\mathbf{V}_s\mathbf{I}_L^*|}{\sqrt{3} \cdot 2640}
$$

El desfase de 30° de la conexión Y-Δ no cambia los módulos.

*Solución.*
a)

$$
I_L = \frac{60\,000}{\sqrt{3} \cdot 240} = 144.338\,\text{A}
$$

b) La caída es $144.338\angle 31.7883^\circ \cdot (0.05 + j0.1) = -1.46911 + j16.0704\,\text{V}$, y $\mathbf{V}_s = 138.564 - 1.46911 + j16.0704 = 138.034\angle 6.68576^\circ\,\text{V}$:

$$
V_{Ls} = \sqrt{3} \cdot 138.034 = 239.081\,\text{V}
$$

algo menor que los 240 V de la carga, porque la corriente en adelanto hace que la caída en la reactancia del alimentador eleve la tensión hacia la carga.

c) $3\,\mathbf{V}_s\mathbf{I}_L^* = 54\,125 - j25\,357\,\text{VA}$, de módulo $59\,770.3\,\text{VA}$:

$$
I_{Lp} = \frac{59\,770.3}{\sqrt{3} \cdot 2640} = 13.0714\,\text{A}
$$

*Verificación.*
Balance: la carga absorbe $60\,000\angle -31.7883^\circ = 51\,000 - j31\,607\,\text{VA}$ y el alimentador $3 \cdot 144.338^2 \cdot (0.05 + j0.1) = 3125 + j6250\,\text{VA}$; la suma, $54\,125 - j25\,357\,\text{VA}$, es la potencia que entrega el secundario.
Del lado primario, $\sqrt{3} \cdot 2640 \cdot 13.0714 = 59\,770.3\,\text{VA}$, la misma potencia aparente.
