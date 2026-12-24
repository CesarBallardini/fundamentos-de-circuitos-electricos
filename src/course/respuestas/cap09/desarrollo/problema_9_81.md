*Planteo.*
En el puente general de la figura 9.37, la fuente $\mathbf{V}_s$ alimenta dos divisores: $\mathbf{Z}_1$ arriba y $\mathbf{Z}_2$ abajo a la izquierda, $\mathbf{Z}_3$ arriba y $\mathbf{Z}_x$ abajo a la derecha; el medidor une los dos puntos medios.
El puente está equilibrado con $\mathbf{Z}_1 = R_1 = 400\,\Omega$, $\mathbf{Z}_2$ formada por $R_2 = 600\,\Omega$ en serie con $C_2 = 0.3\,\mu\text{F}$, y $\mathbf{Z}_3 = R_3 = 1.2\,\text{k}\Omega$.
Se piden $R_x$ y $C_x$, los componentes en serie de $\mathbf{Z}_x$.

*Ecuaciones.*
En equilibrio no circula corriente por el medidor, así que $\mathbf{V}_1 = \mathbf{V}_2$; con los dos divisores de tensión,

$$
\frac{\mathbf{Z}_2}{\mathbf{Z}_1 + \mathbf{Z}_2} = \frac{\mathbf{Z}_x}{\mathbf{Z}_3 + \mathbf{Z}_x}
\;\Rightarrow\;
\mathbf{Z}_x = \frac{\mathbf{Z}_3}{\mathbf{Z}_1}\,\mathbf{Z}_2 = \frac{R_3}{R_1}\left(R_2 + \frac{1}{j\omega C_2}\right)
$$

*Solución.*
El cociente $R_3/R_1 = 1200/400 = 3$ es real, así que

$$
\mathbf{Z}_x = 3R_2 + \frac{3}{j\omega C_2} = 3R_2 + \frac{1}{j\omega (C_2/3)}
$$

que es un resistor en serie con un capacitor:

$$
R_x = 3 \cdot 600 = 1.8\,\text{k}\Omega,
\qquad
C_x = \frac{C_2}{3} = \frac{0.3\,\mu\text{F}}{3} = 0.1\,\mu\text{F}
$$

El resultado no depende de la frecuencia, porque el factor $R_3/R_1$ no tiene parte imaginaria.

*Verificación.*
A una frecuencia cualquiera, por ejemplo $\omega = 1000\,\text{rad/s}$, con $\mathbf{V}_s = 1\,\text{V}$: $\mathbf{Z}_2 = 600 - j3333.33\,\Omega$ y $\mathbf{Z}_x = 1800 - j10\,000\,\Omega$.
Los dos divisores dan $\mathbf{V}_1 = \dfrac{600 - j3333.33}{1000 - j3333.33} = 0.973219\angle -6.49527^\circ\,\text{V}$ y $\mathbf{V}_2 = \dfrac{1800 - j10\,000}{3000 - j10\,000} = 0.973219\angle -6.49527^\circ\,\text{V}$: son iguales y el medidor marca cero.
No lleva netlist: la respuesta son los componentes que equilibran el puente, no una magnitud que la simulación calcule.
