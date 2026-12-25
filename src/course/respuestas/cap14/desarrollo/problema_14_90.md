*Planteo.*
En la figura 14.40, la fuente $v_i$ llega por $R_1$ a un nodo del que bajan la bobina $L$ y el resistor $R_2$ de la salida $v_o$; se toman $R_1 = R_2 = 100\,\Omega$ y $L = 2\,\text{mH}$.
Se pide la respuesta en frecuencia entre 1 Hz y 100 kHz.

*Ecuaciones.*
Con $R_2 \parallel sL = sLR_2/(R_2 + sL)$, el divisor de tensión da

$$
\mathbf{H}(s) = \frac{R_2 \parallel sL}{R_1 + R_2 \parallel sL} = \frac{R_2}{R_1 + R_2}\,\frac{s}{s + \omega_c},
\qquad
\omega_c = \frac{R_1R_2}{(R_1 + R_2)L}
$$

*Solución.*

$$
\omega_c = \frac{100 \cdot 100}{200 \cdot 0.002} = 2.5 \times 10^4\,\text{rad/s},
\qquad
\mathbf{H}(s) = \frac{0.5s}{s + 2.5 \times 10^4}
$$

Es un pasaaltas con $\mathbf{H}(0) = 0$, $\mathbf{H}(\infty) = 0.5$ y corte en $f_c = 25000/(2\pi) = 3978.87\,\text{Hz}$.
En el intervalo pedido, $|\mathbf{H}|$ vale $1.25664 \times 10^{-4}$ en 1 Hz, 0.121874 en 1 kHz y 0.499605 en 100 kHz.

*Verificación.*
Casos límite: en cd la bobina pone la salida a tierra y $\mathbf{H}(0) = 0$; a frecuencia muy alta es un circuito abierto y queda el divisor $R_2/(R_1 + R_2) = 0.5$.
En 1 kHz, con las impedancias, $\mathbf{Z}_p = 100 \parallel j12.5664\,\Omega$ y $|\mathbf{Z}_p/(100 + \mathbf{Z}_p)| = 0.121874$; en $f_c$, $|\mathbf{H}| = 0.353553 = 0.5/\sqrt{2}$.
La netlist de la caja barre la frecuencia y da el mismo $f_c$.
