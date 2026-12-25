*Planteo.*
En la figura 13.90, la fuente $36\angle 30^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 5 Ω, la bobina de $j6\,\Omega$ (punto arriba); a su lado está la bobina de $j3\,\Omega$ (punto arriba), acoplada con $j1\,\Omega$.
Las dos bobinas se unen abajo y van a la línea inferior por el resistor de 2 Ω; del borne superior de la de $j3\,\Omega$, el capacitor de $-j4\,\Omega$ y el resistor de 4 Ω cierran la malla de la derecha.
Se piden las corrientes de malla $\mathbf{I}_1$ e $\mathbf{I}_2$ (horarias, como en la figura) y la potencia del resistor de 4 Ω.
El enunciado no dice si el fasor de la fuente es de pico o eficaz: se toma eficaz, como hace el libro desde la sección 11.4; las corrientes no dependen de esa lectura.

*Ecuaciones.*
$\mathbf{I}_1$ baja por la bobina de $j6\,\Omega$ y entra por su punto; $\mathbf{I}_2$ sube por la de $j3\,\Omega$ y sale por el suyo: la mutua lleva $-j1\,\Omega$.
El resistor de 2 Ω es común a las dos mallas:

$$
(5 + j6 + 2)\,\mathbf{I}_1 - (2 + j1)\,\mathbf{I}_2 = 36\angle 30^\circ,
\qquad
-(2 + j1)\,\mathbf{I}_1 + (j3 + 2 - j4 + 4)\,\mathbf{I}_2 = 0
$$

*Solución.*
Con $36\angle 30^\circ = 31.1769 + j18$:

$$
\begin{bmatrix} 7 + j6 & -2 - j1 \\ -2 - j1 & 6 - j1 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \end{bmatrix}
=
\begin{bmatrix} 31.1769 + j18 \\ 0 \end{bmatrix}
$$

$$
\mathbf{I}_1 = 4.20692 - j0.629999 = 4.25383\angle -8.51693^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 1.38692 + j0.722308 = 1.56374\angle 27.5104^\circ\,\text{A}
$$

$$
P_{4\,\Omega} = |\mathbf{I}_2|^2 \cdot 4 = 1.56374^2 \cdot 4 = 9.78113\,\text{W}
$$

Con el fasor de pico, $P = \tfrac{1}{2}|\mathbf{I}_2|^2 \cdot 4 = 4.89057\,\text{W}$.

*Verificación.*
Balance de potencia (eficaz): la fuente entrega $36\angle 30^\circ\,\mathbf{I}_1^* = 119.819 + j95.366\,\text{VA}$.
Los resistores disipan $5 \cdot 4.25383^2 + 2 \cdot 3.12748^2 + 9.78113 = 90.4755 + 19.5623 + 9.78113 = 119.819\,\text{W}$, con $|\mathbf{I}_1 - \mathbf{I}_2| = 3.12748\,\text{A}$ en el de 2 Ω; las bobinas y el capacitor absorben los $95.366\,\text{var}$.
La netlist de la caja simula el circuito y da las mismas corrientes y potencia.
El apéndice G imprime 4.89 W, la lectura con el fasor de pico.
