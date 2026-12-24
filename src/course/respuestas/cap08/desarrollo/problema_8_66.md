*Planteo.*
En la figura 8.111, la fuente $v_s$ y un resistor de 60 kΩ llegan al nodo $x$; el otro resistor de 60 kΩ une $x$ con la entrada no inversora $y$, de la que baja el capacitor de 20 pF a la referencia; el capacitor de 10 pF une $x$ con la salida.
La salida vuelve a la entrada inversora: el amplificador es un seguidor y $v_o = v_y$.
Se pide la ecuación diferencial de $v_o$.

*Ecuaciones.*
Con $R = 60\,\text{k}\Omega$, $C_1 = 10\,\text{pF}$ (a la salida) y $C_2 = 20\,\text{pF}$ (a tierra), la LCK en $y$ y en $x$ da

$$
\frac{v_x - v_o}{R} = C_2\,\frac{dv_o}{dt},
\qquad
\frac{v_s - v_x}{R} = \frac{v_x - v_o}{R} + C_1\,\frac{d(v_x - v_o)}{dt}
$$

*Solución.*
De la primera, $v_x - v_o = RC_2\,dv_o/dt$; en la segunda:

$$
v_s - v_o - RC_2\,\frac{dv_o}{dt} = RC_2\,\frac{dv_o}{dt} + R^2C_1C_2\,\frac{d^2v_o}{dt^2}
\quad\Rightarrow\quad
R^2C_1C_2\,\frac{d^2v_o}{dt^2} + 2RC_2\,\frac{dv_o}{dt} + v_o = v_s
$$

Con $R^2C_1C_2 = 3.6 \times 10^{9} \cdot 2 \times 10^{-22} = 7.2 \times 10^{-13}\,\text{s}^2$ y $2RC_2/(R^2C_1C_2) = 2/(RC_1) = 3.333333 \times 10^6\,\text{s}^{-1}$:

$$
\frac{d^2v_o}{dt^2} + 3.333 \times 10^{6}\,\frac{dv_o}{dt} + 1.389 \times 10^{12}\,v_o = 1.389 \times 10^{12}\,v_s
$$

$$
\alpha = 1.666667 \times 10^6\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{1.388889 \times 10^{12}} = 1.178511 \times 10^6\,\text{rad/s}
$$

Como $\alpha > \omega_0$, la respuesta es sobreamortiguada.

*Verificación.*
Las raíces son $-1.666667 \times 10^6 \pm \sqrt{2.777778 - 1.388889} \times 10^6$, es decir, $-0.488155 \times 10^6$ y $-2.845178 \times 10^6\,\text{s}^{-1}$, cuyo producto es $1.388889 \times 10^{12} = \omega_0^2$.
En cd los capacitores están abiertos y $v_o = v_s$, como da la ecuación con las derivadas nulas.
La prueba de la solución simula la figura con un escalón unitario y compara $v_o$ con la solución de esta ecuación en $t = 0.5$, 2 y 6 µs.
