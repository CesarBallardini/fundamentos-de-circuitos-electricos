*Planteo.*
Se dan la tensión $v(t) = 160\cos 50t\,\text{V}$ y la corriente $i(t) = -20\operatorname{sen}(50t - 30^\circ)\,\text{A}$ de un mismo elemento, con la convención pasiva.
Se piden la potencia instantánea $p(t) = v(t)\,i(t)$ y la potencia promedio $P$; las amplitudes son de pico.

*Ecuaciones.*
La corriente se pasa a la forma coseno con $-\operatorname{sen} x = \cos(x + 90^\circ)$:

$$
i(t) = 20\cos(50t - 30^\circ + 90^\circ) = 20\cos(50t + 60^\circ)\,\text{A}
$$

Con $\theta_v = 0^\circ$ y $\theta_i = 60^\circ$, el producto de dos cosenos de la misma pulsación es

$$
p(t) = \tfrac{1}{2}V_m I_m\cos(\theta_v - \theta_i) + \tfrac{1}{2}V_m I_m\cos(2\omega t + \theta_v + \theta_i),
\qquad
P = \tfrac{1}{2}V_m I_m\cos(\theta_v - \theta_i)
$$

*Solución.*
Con $\tfrac{1}{2}V_m I_m = \tfrac{1}{2} \cdot 160 \cdot 20 = 1600\,\text{W}$ y $\cos(-60^\circ) = 0.5$:

$$
P = 1600 \cdot 0.5 = 800\,\text{W}
$$

$$
p(t) = 800 + 1600\cos(100t + 60^\circ)\,\text{W}
$$

*Verificación.*
En $t = 0$, el producto directo de los datos da $160 \cdot (-20)\operatorname{sen}(-30^\circ) = 1600\,\text{W}$, y la fórmula da $800 + 1600\cos 60^\circ = 1600\,\text{W}$.
El promedio numérico de $v(t)\,i(t)$ sobre un período $2\pi/50\,\text{s}$ da $800\,\text{W}$, porque el término de pulsación $100\,\text{rad/s}$ promedia cero.
