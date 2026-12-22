*Planteo.*
Un capacitor de 4 mF con $v(0) = 10\,\text{V}$ lleva la corriente escalonada de la figura 6.48: 15 mA entre 0 y 2 s, $-10\,\text{mA}$ entre 2 y 4 s, 0 entre 4 y 6 s y 10 mA entre 6 y 8 s; después, 0.
Se pide la forma de onda de $v(t)$, con la convención pasiva.

*Ecuaciones.*
Con corriente constante en un tramo, la tensión cambia en rampa con pendiente $i/C$, y el valor final de cada tramo es el inicial del siguiente:

$$
v(t) = v(t_0) + \frac{i}{C}\,(t - t_0)
$$

*Solución.*
Las pendientes son $15/4 = 3.75\,\text{V/s}$, $-10/4 = -2.5\,\text{V/s}$, 0 y $10/4 = 2.5\,\text{V/s}$ (mA sobre mF da V/s).
Los valores en los extremos de los tramos:

$$
v(2) = 10 + 3.75 \cdot 2 = 17.5\,\text{V}, \qquad v(4) = 17.5 - 2.5 \cdot 2 = 12.5\,\text{V}
$$

$$
v(6) = 12.5\,\text{V}, \qquad v(8) = 12.5 + 2.5 \cdot 2 = 17.5\,\text{V}
$$

La forma de onda son rectas entre esos puntos, y después de 8 s la tensión queda constante en 17.5 V.

*Verificación.*
La carga total que entra es $15 \cdot 2 - 10 \cdot 2 + 0 + 10 \cdot 2 = 30\,\text{mC}$, y $30\,\text{mC}/4\,\text{mF} = 7.5\,\text{V}$: la tensión final es $10 + 7.5 = 17.5\,\text{V}$, la misma.
