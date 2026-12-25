*Planteo.*
En la figura 13.98, la fuente $165\cos 10^3 t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 10 Ω, la bobina de 30 mH (punto arriba), acoplada con coeficiente $k$ con la de 50 mH (punto arriba), cargada con el resistor de 20 Ω.
Se pide el $k$ que hace que el resistor de 10 Ω disipe 320 W y, con ese $k$, la energía de las bobinas en $t = 1.5\,\text{s}$.

*Ecuaciones.*
A $\omega = 1000\,\text{rad/s}$: $\omega L_1 = 30\,\Omega$, $\omega L_2 = 50\,\Omega$ y $\omega M = k\sqrt{30 \cdot 50} = 38.7298\,k\,\Omega$; la fuente es de pico.
$\tfrac{1}{2}|\mathbf{I}_1|^2 \cdot 10 = 320\,\text{W}$ da $|\mathbf{I}_1| = 8\,\text{A}$, y entonces $|\mathbf{Z}_\text{ent}| = 165/8 = 20.625\,\Omega$, con

$$
\mathbf{Z}_\text{ent} = 10 + j30 + \frac{\omega^2M^2}{20 + j50} = (10 + 20u) + j(30 - 50u),
\qquad
u = \frac{\omega^2M^2}{2900}
$$

*Solución.*
$|\mathbf{Z}_\text{ent}|^2 = 425.391$ lleva a la cuadrática

$$
2900u^2 - 2600u + 574.609 = 0
\quad\Rightarrow\quad
u = 0.501286 \ \text{o} \ 0.395266
$$

es decir, $\omega^2M^2 = 1453.73$ o $1146.27\,\Omega^2$, $\omega M = 38.1278$ o $33.8566\,\Omega$, y

$$
k = 0.984456 \ \text{o} \ 0.874174
$$

Los dos son menores que 1 y cumplen el dato.
Con los dos puntos arriba, $\mathbf{I}_1$ entra por el punto del primario y la corriente que entra por el punto del secundario es $\mathbf{I}_2 = -j\omega M\,\mathbf{I}_1/(20 + j50)$.
Para $k = 0.984456$: $\mathbf{I}_1 = 8\angle -13.8456^\circ\,\text{A}$ e $\mathbf{I}_2 = 5.66412\angle -172.044^\circ\,\text{A}$; en $t = 1.5\,\text{s}$, $\omega t = 1500\,\text{rad}$, que equivale a $263.669^\circ$, y $i_1 = -2.75928\,\text{A}$, $i_2 = -0.160629\,\text{A}$:

$$
w = \tfrac{1}{2}(0.03)\,i_1^2 + \tfrac{1}{2}(0.05)\,i_2^2 + M i_1 i_2 = 0.131749\,\text{J},
\qquad
M = 38.1278\,\text{mH}
$$

Para $k = 0.874174$: $\mathbf{I}_1 = 8\angle -29.7572^\circ\,\text{A}$, $\mathbf{I}_2 = 5.02961\angle 172.044^\circ\,\text{A}$, $i_1 = -4.71221\,\text{A}$, $i_2 = 1.24116\,\text{A}$ y $w = 0.173571\,\text{J}$, con $M = 33.8566\,\text{mH}$.

*Verificación.*
Con cada $k$, $\mathbf{Z}_\text{ent}$ vale $20.0257 + j4.9357\,\Omega$ o $17.9053 + j10.2367\,\Omega$, los dos de módulo 20.625 Ω, y el resistor de 10 Ω disipa $\tfrac{1}{2} \cdot 8^2 \cdot 10 = 320\,\text{W}$.
Balance de potencia: con $k = 0.984456$, la fuente entrega $\tfrac{1}{2}\operatorname{Re}(165\,\mathbf{I}_1^*) = 640.823\,\text{W}$, la suma de 320 W y los $\tfrac{1}{2} \cdot 5.66412^2 \cdot 20 = 320.823\,\text{W}$ del resistor de 20 Ω; con $k = 0.874174$, $572.97 = 320 + 252.97\,\text{W}$.
La respuesta impresa en el apéndice G da $k = 0.984$, que coincide, y 130.5 mJ, que no resulta del circuito en $t = 1.5\,\text{s}$ (con $k$ redondeado a 0.984 se obtienen 131.81 mJ).
