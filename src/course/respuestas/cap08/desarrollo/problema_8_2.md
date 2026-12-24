*Planteo.*
En la figura 8.63, la fuente de 80 V alimenta por el resistor de 25 kΩ (corriente $i_R$) el nodo $b$; de $b$ baja el resistor de 60 kΩ en serie con la llave hasta la línea inferior, y el resistor de 20 kΩ lleva al nodo $c$, del que bajan el capacitor de 1 µF ($i_C$ hacia abajo) y el inductor de 2 mH ($i_L$ hacia abajo).
La flecha de la llave gira hacia el contacto: se toma que la llave se cierra en $t = 0$ y conecta el de 60 kΩ.
Se piden las tres corrientes en $0^+$, sus derivadas en $0^+$ y sus valores finales.

*Ecuaciones.*
Para $t < 0$, con la llave abierta y en cd, el inductor pone el nodo $c$ en la referencia y el capacitor no lleva corriente:

$$
v_C(0^-) = 0,
\qquad
i_L(0^-) = i_R(0^-) = \frac{80}{25 + 20}\,\text{mA} = 1.777778\,\text{mA}
$$

Para $t > 0$, la LCK en $b$ con la llave cerrada es

$$
\frac{80 - v_b}{25\,\text{k}} = \frac{v_b}{60\,\text{k}} + \frac{v_b - v_C}{20\,\text{k}}
\quad\Rightarrow\quad
v_b = 30 + 0.46875\,v_C
$$

y en $c$, $i_C = (v_b - v_C)/20\,\text{k} - i_L$, con $L\,di_L/dt = v_C$.
El capacitor y el inductor ven en paralelo la resistencia de Thevenin $20 + 25 \parallel 60 = 37.647059\,\text{k}\Omega$, así que es un *RLC* en paralelo:

$$
\alpha = \frac{1}{2RC} = \frac{1}{2 \cdot 37\,647.06 \cdot 10^{-6}} = 13.28125\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{2 \times 10^{-9}}} = 22\,360.68\,\text{rad/s}
$$

*Solución.*
a) En $0^+$, $v_C = 0$ e $i_L = 1.777778\,\text{mA}$; entonces $v_b = 30\,\text{V}$:

$$
i_R(0^+) = \frac{80 - 30}{25}\,\text{mA} = 2\,\text{mA},
\qquad
i_L(0^+) = 1.777778\,\text{mA},
\qquad
i_C(0^+) = \frac{30}{20} - 1.777778 = -0.277778\,\text{mA}
$$

b) $di_L/dt(0^+) = v_C(0^+)/L = 0$ y $dv_C/dt(0^+) = i_C/C = -277.778\,\text{V/s}$, de modo que $dv_b/dt = 0.46875 \cdot (-277.778) = -130.208\,\text{V/s}$:

$$
\frac{di_R}{dt}(0^+) = -\frac{1}{25\,\text{k}}\,\frac{dv_b}{dt} = 5.208\,\text{mA/s},
\qquad
\frac{di_L}{dt}(0^+) = 0,
\qquad
\frac{di_C}{dt}(0^+) = \frac{(0.46875 - 1)(-277.778)}{20\,\text{k}} = 7.378\,\text{mA/s}
$$

c) En cd vuelve a ser $v_C = 0$, así que $v_b = 30\,\text{V}$ y toda la corriente del de 20 kΩ pasa por el inductor:

$$
i_R(\infty) = 2\,\text{mA},
\qquad
i_L(\infty) = 1.5\,\text{mA},
\qquad
i_C(\infty) = 0
$$

Como $\alpha \ll \omega_0$, la respuesta es subamortiguada, con $\omega_d = \sqrt{\omega_0^2 - \alpha^2} = 22\,360.68\,\text{rad/s}$; por ejemplo,

$$
i_L(t) = 1.5 + e^{-13.28t}\left(0.2778\cos 22\,360.68t + 0.000165\sin 22\,360.68t\right)\,\text{mA}
$$

*Verificación.*
LCK en $b$ en $0^+$: $i_R = v_b/60\,\text{k} + v_b/20\,\text{k} = 0.5 + 1.5 = 2\,\text{mA}$, y en $c$, $i_C + i_L = -0.277778 + 1.777778 = 1.5\,\text{mA}$, la corriente del de 20 kΩ.
La simulación de la netlist de la caja da $i_R(0^+) = 2.000\,\text{mA}$, $i_L(0^+) = 1.77778\,\text{mA}$, $i_C(0^+) = -0.277776\,\text{mA}$ y los valores finales 2, 1.5 y 0 mA.
