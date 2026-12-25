*Planteo.*
En la figura 11.91, la fuente $12\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 4 Ω y el capacitor de $-j3\,\Omega$ en serie, el nodo superior $b$, del que bajan el inductor de $j2\,\Omega$ y el resistor de 8 Ω.
La bobina de corriente del wattímetro va de $b$ (marca $\pm$) al nodo $c$, donde la fuente de corriente $3\angle 30^\circ\,\text{A}$ (flecha hacia arriba) inyecta su corriente; la bobina de tensión mide $b$ respecto de la referencia, con su $\pm$ en $b$.
Se pide la lectura del wattímetro, $P = \operatorname{Re}(\mathbf{V}_b\mathbf{I}_{bc}^*)$; el fasor sin rótulo se toma eficaz.

*Ecuaciones.*
La única salida de $c$, fuera de la bobina, es la fuente de corriente, así que $\mathbf{I}_{bc} = -3\angle 30^\circ\,\text{A}$.
La LCK en $b$, con $1/(4 - j3) = 0.16 + j0.12$, $1/(j2) = -j0.5$ y $1/8 = 0.125$:

$$
\frac{\mathbf{V}_b - 12}{4 - j3} + \frac{\mathbf{V}_b}{j2} + \frac{\mathbf{V}_b}{8} + \mathbf{I}_{bc} = 0
\quad\Rightarrow\quad
\mathbf{V}_b(0.285 - j0.38) = 1.92 + j1.44 + 3\angle 30^\circ
$$

*Solución.*

$$
\mathbf{V}_b = \frac{5.39042\angle 33.0528^\circ}{0.475\angle -53.1301^\circ} = 11.3482\angle 86.1829^\circ\,\text{V}
$$

$$
P = \operatorname{Re}\left[11.3482\angle 86.1829^\circ \cdot (-3\angle -30^\circ)\right] = -34.0447\cos 56.1829^\circ = -18.9474\,\text{W}
$$

La lectura es negativa: la potencia va de $c$ hacia $b$, porque la fuente de corriente entrega potencia a la red.

*Verificación.*
Balance de potencia activa: por la serie de entrada pasan $\mathbf{I}_4 = (12 - \mathbf{V}_b)/(4 - j3) = 3.19156\angle -8.3295^\circ\,\text{A}$, y la fuente de tensión entrega $\operatorname{Re}(12\,\mathbf{I}_4^*) = 37.8947\,\text{W}$.
Los resistores absorben $3.19156^2 \cdot 4 + 11.3482^2/8 = 40.7443 + 16.0978 = 56.8421\,\text{W}$; la diferencia, $18.9474\,\text{W}$, es la que entra por el wattímetro desde la fuente de corriente.
La netlist de la caja simula el circuito con la bobina de corriente como fuente de 0 V y da la misma lectura.
