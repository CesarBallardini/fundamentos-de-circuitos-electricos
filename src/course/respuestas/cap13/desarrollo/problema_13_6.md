*Planteo.*
En la figura 13.75, la bobina $L_1 = 40\,\text{mH}$ tiene el punto arriba y $L_2 = 5\,\text{mH}$ lo tiene abajo, con $k = 0.6$.
Las tensiones $v_1$ y $v_2$ tienen el $+$ arriba; $i_1$ entra por el borne superior de $L_1$ y $i_2$, por el borne superior de $L_2$.
Con $v_1 = 10\cos 2000t\,\text{V}$ e $i_2 = 2\operatorname{sen} 2000t\,\text{A}$, se piden $i_1(t)$ y $v_2(t)$.

*Ecuaciones.*
$i_1$ entra por el punto de $L_1$, pero $i_2$ entra por el borne sin punto de $L_2$: las corrientes entran por terminales opuestos y cada tensión mutua lleva signo menos.
A $\omega = 2000\,\text{rad/s}$, con $M = 0.6\sqrt{40 \cdot 5} = 8.48528\,\text{mH}$: $\omega L_1 = 80\,\Omega$, $\omega L_2 = 10\,\Omega$ y $\omega M = 16.9706\,\Omega$.
Los fasores (de pico, referencia coseno) son $\mathbf{V}_1 = 10\angle 0^\circ\,\text{V}$ e $\mathbf{I}_2 = 2\angle -90^\circ = -j2\,\text{A}$:

$$
\mathbf{V}_1 = j\omega L_1\,\mathbf{I}_1 - j\omega M\,\mathbf{I}_2,
\qquad
\mathbf{V}_2 = j\omega L_2\,\mathbf{I}_2 - j\omega M\,\mathbf{I}_1
$$

*Solución.*
De la primera ecuación:

$$
\mathbf{I}_1 = \frac{\mathbf{V}_1 + j\omega M\,\mathbf{I}_2}{j\omega L_1} = \frac{10 + j16.9706 \cdot (-j2)}{j80} = \frac{43.9411}{j80} = -j0.549264\,\text{A}
$$

$$
\mathbf{V}_2 = j10 \cdot (-j2) - j16.9706 \cdot (-j0.549264) = 20 - 9.32132 = 10.6787\angle 0^\circ\,\text{V}
$$

$$
i_1(t) = 0.5493\cos(2000t - 90^\circ)\,\text{A},
\qquad
v_2(t) = 10.68\cos 2000t\,\text{V}
$$

*Verificación.*
Con el equivalente T (bornes inferiores comunes y $M$ con signo menos por los puntos opuestos): ramas de $j\omega(L_1 + M) = j96.9706\,\Omega$, $j\omega(L_2 + M) = j26.9706\,\Omega$ y $-j16.9706\,\Omega$ en la común.
La rama común lleva $\mathbf{I}_1 + \mathbf{I}_2 = -j2.54926\,\text{A}$ y su tensión es $-j16.9706 \cdot (-j2.54926) = -43.2624\,\text{V}$; entonces $j96.9706 \cdot (-j0.549264) - 43.2624 = 10.0000\,\text{V} = \mathbf{V}_1$ y $j26.9706 \cdot (-j2) - 43.2624 = 10.6787\,\text{V} = \mathbf{V}_2$.
Las bobinas no disipan: $\tfrac{1}{2}(\mathbf{V}_1\mathbf{I}_1^* + \mathbf{V}_2\mathbf{I}_2^*) = j13.425\,\text{VA}$, sin parte real.
