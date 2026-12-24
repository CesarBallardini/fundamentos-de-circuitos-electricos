*Planteo.*
En la figura 8.109, la fuente $v_s$ y el resistor de 2 Ω llegan al nodo $x$; el resistor de 1 Ω une $x$ con la entrada no inversora $y$, de la que baja el capacitor de 1 F a la referencia; el capacitor de 0.5 F une $x$ con la salida.
La salida vuelve a la entrada inversora: el amplificador es un seguidor y $v_o = v_y$.
Se pide la ecuación diferencial que relaciona $v_o$ con $v_s$.

*Ecuaciones.*
La entrada no inversora no toma corriente: la del resistor de 1 Ω carga el capacitor de 1 F, cuya tensión es $v_o$:

$$
\frac{v_x - v_o}{1} = 1 \cdot \frac{dv_o}{dt}
\quad\Rightarrow\quad
v_x = v_o + \frac{dv_o}{dt}
$$

La LCK en $x$ reparte la corriente del de 2 Ω entre el de 1 Ω y el capacitor de 0.5 F:

$$
\frac{v_s - v_x}{2} = \frac{v_x - v_o}{1} + 0.5\,\frac{d(v_x - v_o)}{dt}
$$

*Solución.*
Con $v_x - v_o = dv_o/dt$ y $v_x = v_o + dv_o/dt$:

$$
\frac{v_s - v_o - \dfrac{dv_o}{dt}}{2} = \frac{dv_o}{dt} + 0.5\,\frac{d^2v_o}{dt^2}
\quad\Rightarrow\quad
\frac{d^2v_o}{dt^2} + 3\,\frac{dv_o}{dt} + v_o = v_s
$$

La ecuación característica, $s^2 + 3s + 1 = 0$, tiene $\alpha = 1.5\,\text{s}^{-1}$ y $\omega_0 = 1\,\text{rad/s}$, con raíces $-0.381966$ y $-2.618034\,\text{s}^{-1}$: el filtro es sobreamortiguado.

*Verificación.*
En cd los capacitores están abiertos, no circula corriente y $v_o = v_x = v_s$, lo que da la ecuación con las derivadas nulas.
La forma general de este filtro con seguidor es $R_1R_2C_aC_b\,v_o'' + (R_1 + R_2)C_b\,v_o' + v_o = v_s$, con $C_a$ el capacitor que va a la salida y $C_b$ el que va a tierra: $2 \cdot 1 \cdot 0.5 \cdot 1 = 1$ y $(2 + 1) \cdot 1 = 3$.
La prueba de la solución simula la figura con un escalón unitario y compara $v_o$ con la solución de esta ecuación en $t = 0.5$, 2 y 6 s.
