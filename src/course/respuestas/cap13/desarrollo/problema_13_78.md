*Planteo.*
En la figura 13.140, la fuente $100\angle -30^\circ\,\text{V}$ ($+$ arriba), un resistor de 20 Ω y la bobina de $j80\,\Omega$ forman la malla izquierda, de corriente $\mathbf{I}_1$ en sentido horario; la bobina de $j60\,\Omega$ y un resistor de 50 Ω forman la derecha, de corriente $\mathbf{I}_2$ también horaria.
Las dos bobinas tienen el punto arriba y sus bornes inferiores se unen en un nodo que llega a la línea inferior por un resistor de 40 Ω, común a las dos mallas; $\omega = 1\,\text{rad/s}$.
Errata del enunciado: la figura no da la inductancia mutua; se toma $k = 0.5$.
Se piden las corrientes de malla.

*Ecuaciones.*
Con $k = 0.5$, $\omega M = 0.5\sqrt{80 \cdot 60} = 34.6410\,\Omega$.
$\mathbf{I}_1$ baja por la bobina de $j80\,\Omega$ y entra por su punto; $\mathbf{I}_2$ sube por la de $j60\,\Omega$ y sale por el suyo: las tensiones mutuas restan.

$$
\begin{aligned}
(20 + j80 + 40)\,\mathbf{I}_1 - (40 + j34.6410)\,\mathbf{I}_2 &= 100\angle -30^\circ \\
-(40 + j34.6410)\,\mathbf{I}_1 + (40 + j60 + 50)\,\mathbf{I}_2 &= 0
\end{aligned}
$$

*Solución.*
El determinante del sistema es $200 + j8028.72$, y

$$
\mathbf{I}_1 = 0.120124 - j1.34146 = 1.34683\angle -84.8830^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 0.140588 - j0.643694 = 0.658867\angle -77.6796^\circ\,\text{A}
$$

*Verificación.*
Balance de potencia: la fuente entrega $100\angle -30^\circ\,\mathbf{I}_1^* = 77.4761 + j110.168\,\text{VA}$ (en W y var si el fasor es eficaz).
Los resistores disipan $20|\mathbf{I}_1|^2 + 40|\mathbf{I}_1 - \mathbf{I}_2|^2 + 50|\mathbf{I}_2|^2 = 77.4761\,\text{W}$, con $|\mathbf{I}_1 - \mathbf{I}_2| = 0.698066\,\text{A}$.
Las bobinas acopladas absorben $80|\mathbf{I}_1|^2 + 60|\mathbf{I}_2|^2 - 2 \cdot 34.6410\,\operatorname{Re}(\mathbf{I}_1\mathbf{I}_2^*) = 110.168\,\text{var}$ (el signo menos porque $\mathbf{I}_2$ sale por el punto).
La netlist de la caja simula el circuito con $L = 80$ y 60 H y $K = 0.5$ a $\omega = 1$ y da las mismas corrientes.
