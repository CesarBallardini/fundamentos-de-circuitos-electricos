*Planteo.*
En la figura 9.83, la entrada $v_i$ alimenta el resistor variable $R$ (de 0 a 100 Ω) y el resistor de 50 Ω en serie con el inductor de 200 mH, sobre el que se toma $v_o$.
Con $\mathbf{V}_i = 120\angle 0^\circ\,\text{V}$ a 60 Hz se piden $\mathbf{V}_o$ con $R$ máxima y con $R$ mínima, y el valor de $R$ que da un desfase de $45^\circ$.

*Ecuaciones.*
A 60 Hz, $\omega = 2\pi \cdot 60 = 376.991\,\text{rad/s}$ y $\omega L = 376.991 \cdot 0.2 = 75.3982\,\Omega$.
Un divisor de tensión da

$$
\mathbf{V}_o = \mathbf{V}_i\,\frac{j\omega L}{R + 50 + j\omega L},
\qquad
\angle\mathbf{V}_o = 90^\circ - \arctan\frac{\omega L}{R + 50}
$$

La salida adelanta a la entrada, más cuanto mayor es la resistencia en serie.

*Solución.*
a) $R = 100\,\Omega$:

$$
\mathbf{V}_o = 120\,\frac{j75.3982}{150 + j75.3982} = \frac{9047.79\angle 90^\circ}{167.884\angle 26.6866^\circ} = 53.8932\angle 63.3134^\circ = 24.2040 + j48.1523\,\text{V}
$$

b) $R = 0$:

$$
\mathbf{V}_o = 120\,\frac{j75.3982}{50 + j75.3982} = \frac{9047.79\angle 90^\circ}{90.4704\angle 56.4498^\circ} = 100.008\angle 33.5502^\circ = 83.3471 + j55.2713\,\text{V}
$$

c) El adelanto es de $45^\circ$ cuando $\arctan[\omega L/(R + 50)] = 45^\circ$, es decir, $R + 50 = \omega L$:

$$
R = 75.3982 - 50 = 25.3982\,\Omega
$$

valor que está dentro del rango del resistor variable.

*Verificación.*
Con $R = 25.3982\,\Omega$, la impedancia de la malla es $75.3982 + j75.3982\,\Omega$ y $\mathbf{V}_o = 120\,j/(1 + j) = 60 + j60 = 84.8528\angle 45^\circ\,\text{V}$.
Los ángulos de a) y b) encierran ese valor ($33.55^\circ < 45^\circ < 63.31^\circ$), como debe ser porque el adelanto crece con $R$.
La netlist de la caja simula los dos casos extremos como copias independientes a 60 Hz y da los mismos fasores.
