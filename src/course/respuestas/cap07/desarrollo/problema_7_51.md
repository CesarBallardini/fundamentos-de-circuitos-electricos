*Planteo.*
En la figura 7.48 *a*), la fuente de cd $V_s$, el resistor $R$ y la llave que se cierra en $t = 0$ alimentan el inductor $L$, con la corriente $i$ hacia abajo y la tensión $v(t)$ ($+$ arriba).
El inductor lleva la corriente inicial $i(0) = I_0$.
Se pide obtener la ecuación (7.60) con la LTK, sin separar la respuesta en natural y forzada.

*Ecuaciones.*
LTK en la malla para $t > 0$, con $v = L\,di/dt$:

$$
V_s = Ri + L\,\frac{di}{dt}
$$

Se reordena para separar variables, con $\tau = L/R$:

$$
L\,\frac{di}{dt} = -R\left(i - \frac{V_s}{R}\right)
\quad\Rightarrow\quad
\frac{di}{i - V_s/R} = -\frac{dt}{\tau}
$$

*Solución.*
Se integra $i$ desde $I_0$ hasta $i(t)$ y el tiempo desde 0 hasta $t$:

$$
\ln\frac{i(t) - V_s/R}{I_0 - V_s/R} = -\frac{t}{\tau}
$$

Tomando la exponencial de los dos miembros y despejando:

$$
i(t) = \frac{V_s}{R} + \left(I_0 - \frac{V_s}{R}\right)e^{-t/\tau},
\qquad
\tau = \frac{L}{R}
$$

que es la ecuación (7.60).

*Verificación.*
En $t = 0$ la expresión da $I_0$, y para $t \to \infty$ da $V_s/R$, la corriente con el inductor en cortocircuito.
Sustitución en la LTK: $L\,di/dt = -R(I_0 - V_s/R)e^{-t/\tau}$ y $Ri = V_s + R(I_0 - V_s/R)e^{-t/\tau}$, cuya suma es $V_s$.
Caso numérico con datos supuestos ($V_s = 10\,\text{V}$, $R = 5\,\Omega$, $L = 2\,\text{H}$, $I_0 = 0.5\,\text{A}$): $i = 2 - 1.5e^{-2.5t}\,\text{A}$, y $5i + 2\,di/dt = 10 - 7.5e^{-2.5t} + 7.5e^{-2.5t} = 10\,\text{V}$; en $t = 0.4\,\text{s}$, $i = 2 - 1.5e^{-1} = 1.44818\,\text{A}$.
