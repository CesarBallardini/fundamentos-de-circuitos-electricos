*Planteo.*
En la figura 13.104, tres mallas se unen sólo por dos transformadores.
La primera: la fuente $16\angle 0^\circ\,\text{V}$ ($+$ arriba), el resistor de 10 Ω y la bobina de $j4\,\Omega$ (punto arriba); la segunda: la bobina de $j6\,\Omega$ (punto abajo), acoplada con la anterior ($j2\,\Omega$), el resistor de 30 Ω y la bobina de $j20\,\Omega$ (punto arriba); la tercera: la bobina de $j15\,\Omega$ (punto arriba), acoplada con la de $j20\,\Omega$ ($j12\,\Omega$), el resistor de 5 Ω y el capacitor de $-j4\,\Omega$.
Se piden las corrientes de malla $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_3$, horarias como en la figura.

*Ecuaciones.*
Primer transformador: $\mathbf{I}_1$ baja por la bobina de $j4\,\Omega$ y entra por su punto; $\mathbf{I}_2$ sube por la de $j6\,\Omega$ y entra por su punto, que está abajo: $+j2\,\Omega$.
Segundo transformador: $\mathbf{I}_2$ baja por la bobina de $j20\,\Omega$ y entra por su punto; $\mathbf{I}_3$ sube por la de $j15\,\Omega$ y sale por el suyo: $-j12\,\Omega$.

$$
\begin{aligned}
(10 + j4)\,\mathbf{I}_1 + j2\,\mathbf{I}_2 &= 16 \\
j2\,\mathbf{I}_1 + (j6 + 30 + j20)\,\mathbf{I}_2 - j12\,\mathbf{I}_3 &= 0 \\
-j12\,\mathbf{I}_2 + (j15 + 5 - j4)\,\mathbf{I}_3 &= 0
\end{aligned}
$$

*Solución.*

$$
\begin{bmatrix} 10 + j4 & j2 & 0 \\ j2 & 30 + j26 & -j12 \\ 0 & -j12 & 5 + j11 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} 16 \\ 0 \\ 0 \end{bmatrix}
$$

$$
\mathbf{I}_1 = 1.4754\angle -21.4072^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 0.0774982\angle -134.855^\circ\,\text{A},
\qquad
\mathbf{I}_3 = 0.0769655\angle -110.411^\circ\,\text{A}
$$

*Verificación.*
Por impedancias reflejadas, de derecha a izquierda: la tercera malla, $5 + j11\,\Omega$, refleja $144/(5 + j11) = 4.93151 - j10.8493\,\Omega$ en la segunda, que queda en $34.9315 + j15.1507\,\Omega$ y refleja $4/(34.9315 + j15.1507) = 0.0963792 - j0.0418021\,\Omega$ en la primera.
La fuente ve $10.0964 + j3.9582\,\Omega$, e $\mathbf{I}_1 = 16/(10.0964 + j3.9582) = 1.37361 - j0.538511\,\text{A}$; después $\mathbf{I}_2 = -j2\,\mathbf{I}_1/(34.9315 + j15.1507)$ e $\mathbf{I}_3 = j12\,\mathbf{I}_2/(5 + j11)$ dan los mismos fasores.
Balance de potencia: $\operatorname{Re}(16\,\mathbf{I}_1^*) = 21.9777$, igual a $10|\mathbf{I}_1|^2 + 30|\mathbf{I}_2|^2 + 5|\mathbf{I}_3|^2 = 21.9777$ (el factor $\tfrac{1}{2}$ de un fasor de pico afecta a los dos lados por igual).
La netlist de la caja simula el circuito y da las mismas corrientes.
