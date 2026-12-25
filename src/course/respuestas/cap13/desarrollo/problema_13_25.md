*Planteo.*
En la figura 13.94, la fuente $12\operatorname{sen} 2t\,\text{V}$ ($+$ arriba) envía $i_o$ por el resistor de 4 Ω hasta el borne $a$; $b$ es la línea inferior.
Entre $a$ y $b$ hay dos ramas en paralelo: el capacitor de 0.5 F en serie con el resistor de 2 Ω, y el resistor de 1 Ω en serie con la bobina de 1 H (punto arriba).
Esa bobina está acoplada, con $k = 0.5$, con otra de 1 H (punto arriba), que se cierra con el resistor de 3 Ω y la bobina de 2 H.
Se piden $\mathbf{Z}_{ab}$ e $\mathbf{I}_o$.

*Ecuaciones.*
A $\omega = 2\,\text{rad/s}$: el capacitor es $-j1\,\Omega$, las bobinas de 1 H, $j2\,\Omega$, la de 2 H, $j4\,\Omega$, y $\omega M = 2 \cdot 0.5\sqrt{1 \cdot 1} = 1\,\Omega$; la fuente es $12\angle -90^\circ = -j12\,\text{V}$ (pico).
El secundario sólo se une por la mutua: $\mathbf{Z}_{22} = 3 + j6\,\Omega$ y refleja $\omega^2M^2/\mathbf{Z}_{22}$, que no depende de los puntos.

$$
\mathbf{Z}_{ab} = (2 - j1) \parallel \left(1 + j2 + \frac{1}{3 + j6}\right),
\qquad
\mathbf{I}_o = \frac{-j12}{4 + \mathbf{Z}_{ab}}
$$

*Solución.*
La reflejada es $1/(3 + j6) = 0.0666667 - j0.133333\,\Omega$, y la rama de la bobina queda en $1.06667 + j1.86667\,\Omega$:

$$
\mathbf{Z}_{ab} = \frac{(2 - j1)(1.06667 + j1.86667)}{3.06667 + j0.866667} = 1.43545 + j0.463895 = 1.50855\angle 17.9093^\circ\,\Omega
$$

$$
\mathbf{I}_o = \frac{-j12}{5.43545 + j0.463895} = -0.187059 - j2.19176 = 2.19973\angle -94.8782^\circ\,\text{A},
\qquad
i_o(t) = 2.2\cos(2t - 94.88^\circ)\,\text{A}
$$

*Verificación.*
Por mallas horarias: $\mathbf{J}_1$ (fuente, 4 Ω, rama del capacitor), $\mathbf{J}_2$ (rama del capacitor, 1 Ω, bobina; baja por ella y entra por su punto) y $\mathbf{J}_3$ (secundario; sube por su bobina y sale por el punto, así que la mutua lleva $-j1$):

$$
\begin{bmatrix} 6 - j1 & -(2 - j1) & 0 \\ -(2 - j1) & 3 + j1 & -j1 \\ 0 & -j1 & 3 + j6 \end{bmatrix}
\begin{bmatrix} \mathbf{J}_1 \\ \mathbf{J}_2 \\ \mathbf{J}_3 \end{bmatrix}
=
\begin{bmatrix} -j12 \\ 0 \\ 0 \end{bmatrix}
$$

da $\mathbf{J}_1 = \mathbf{I}_o = -0.187059 - j2.19176\,\text{A}$, con $\mathbf{J}_2 = -1.13294 - j1.04824\,\text{A}$ y $\mathbf{J}_3 = -0.0811765 - j0.215294\,\text{A}$.
Balance de potencia (pico): la fuente entrega $\tfrac{1}{2}(-j12)\,\mathbf{I}_o^* = 13.1506 + j1.12235\,\text{VA}$, y los cuatro resistores, con esas corrientes, disipan $13.1506\,\text{W}$.
La netlist de la caja simula el circuito y da los mismos $\mathbf{Z}_{ab}$ e $\mathbf{I}_o$.
