*Planteo.*
En la figura 10.76, la fuente $v_1 = 10\cos 4t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 1 Ω y el inductor de 1 H, el nodo superior central, del que baja la rama del capacitor de 1 F y el resistor de 1 Ω; de ese nodo salen el inductor de 1 H y el resistor de 1 Ω hasta la fuente $v_2 = 20\cos(4t - 30^\circ)\,\text{V}$ de la derecha ($+$ arriba).
Se piden las corrientes de lazo $i_1$ e $i_2$, en sentido horario.

*Ecuaciones.*
Con $\omega = 4\,\text{rad/s}$, cada inductor vale $j4\,\Omega$ y el capacitor $1/(j4) = -j0.25\,\Omega$: la rama izquierda es $1 + j4$, la central $1 - j0.25$ y la derecha $1 + j4\,\Omega$.
El lazo 2 entra por el $+$ de $v_2$:

$$
(2 + j3.75)\,\mathbf{I}_1 - (1 - j0.25)\,\mathbf{I}_2 = 10,
\qquad
-(1 - j0.25)\,\mathbf{I}_1 + (2 + j3.75)\,\mathbf{I}_2 = -20\angle -30^\circ = -17.3205 + j10
$$

*Solución.*
El determinante vale $(2 + j3.75)^2 - (1 - j0.25)^2 = -11 + j15.5$, y

$$
\mathbf{I}_1 = 2.06614 - j1.80045 = 2.74054\angle -41.0692^\circ\,\text{A},
\qquad
i_1(t) = 2.741\cos(4t - 41.07^\circ)\,\text{A}
$$

$$
\mathbf{I}_2 = -0.143816 + j4.11116 = 4.11368\angle 92.0035^\circ\,\text{A},
\qquad
i_2(t) = 4.114\cos(4t + 92^\circ)\,\text{A}
$$

*Verificación.*
La tensión del nodo central sale igual por los tres caminos: $10 - (1 + j4)\mathbf{I}_1$, $(1 - j0.25)(\mathbf{I}_1 - \mathbf{I}_2)$ y $20\angle -30^\circ + (1 + j4)\mathbf{I}_2$ dan $0.732051 - j6.4641\,\text{V}$.
Balance de potencia media: las fuentes entregan $\tfrac{1}{2} \cdot 10 \operatorname{Re}\mathbf{I}_1 = 10.3307\,\text{W}$ y $-\tfrac{1}{2}\operatorname{Re}(20\angle -30^\circ\,\mathbf{I}_2^*) = 21.8013\,\text{W}$; los tres resistores de 1 Ω disipan $\tfrac{1}{2}(|\mathbf{I}_1|^2 + |\mathbf{I}_2|^2 + |\mathbf{I}_1 - \mathbf{I}_2|^2) = 32.132\,\text{W}$, la suma.
La netlist de la caja simula el circuito a 4 rad/s y da los mismos fasores.
