*Planteo.*
En el puente de Wien de la figura 9.85, la fuente está entre el vértice de arriba y el de abajo, y el medidor une el vértice izquierdo con el derecho.
Arriba a la izquierda está $R_1$ y arriba a la derecha $R_3$; abajo a la izquierda, $R_2$ en serie con $C_2$; abajo a la derecha, $R_4$ en paralelo con $C_4$.
Se pide mostrar que en equilibrio la frecuencia de la fuente es $f = 1/\left(2\pi\sqrt{R_2R_4C_2C_4}\right)$.

*Ecuaciones.*
En equilibrio los vértices izquierdo y derecho están a la misma tensión, y los productos de los brazos opuestos son iguales: $R_3\,\mathbf{Z}_2 = R_1\,\mathbf{Z}_4$, con $\mathbf{Z}_2 = R_2 + 1/(j\omega C_2)$ y $1/\mathbf{Z}_4 = 1/R_4 + j\omega C_4$.
Pasando $\mathbf{Z}_4$ al otro lado,

$$
\left(R_2 + \frac{1}{j\omega C_2}\right)\left(\frac{1}{R_4} + j\omega C_4\right) = \frac{R_1}{R_3}
$$

*Solución.*
Al desarrollar el producto,

$$
\frac{R_2}{R_4} + \frac{C_4}{C_2} + j\left(\omega R_2C_4 - \frac{1}{\omega C_2R_4}\right) = \frac{R_1}{R_3}
$$

El lado derecho es real, así que se cumplen dos condiciones.
La parte imaginaria se anula con

$$
\omega R_2C_4 = \frac{1}{\omega C_2R_4}
\;\Rightarrow\;
\omega^2 = \frac{1}{R_2R_4C_2C_4}
\;\Rightarrow\;
f = \frac{\omega}{2\pi} = \frac{1}{2\pi\sqrt{R_2R_4C_2C_4}}
$$

que es la expresión pedida; la parte real fija la relación entre los resistores, $R_1/R_3 = R_2/R_4 + C_4/C_2$.
Ejemplo numérico, con datos supuestos que cumplen esa relación: $R_1 = 2\,\text{k}\Omega$, $R_2 = R_3 = R_4 = 1\,\text{k}\Omega$ y $C_2 = C_4 = 1\,\mu\text{F}$ ($2 = 1 + 1$).
Entonces $\omega = 1/\sqrt{10^3 \cdot 10^3 \cdot 10^{-6} \cdot 10^{-6}} = 1000\,\text{rad/s}$ y $f = 1000/(2\pi) = 159.155\,\text{Hz}$.

*Verificación.*
Con los datos supuestos y 1 V de fuente, a 1000 rad/s: el brazo $\mathbf{Z}_2 = 1000 - j1000\,\Omega$ deja el vértice izquierdo a $\mathbf{Z}_2/(R_1 + \mathbf{Z}_2) = 0.4 - j0.2\,\text{V}$, y el brazo $\mathbf{Z}_4 = 500 - j500\,\Omega$ deja el derecho a $\mathbf{Z}_4/(R_3 + \mathbf{Z}_4) = 0.4 - j0.2\,\text{V}$: el medidor marca cero.
Fuera de esa frecuencia el puente se desequilibra: a 900 rad/s la diferencia entre los dos vértices es $0.0300887\angle -93.9046^\circ\,\text{V}$ y a 1100 rad/s, $0.0266815\angle 78.0476^\circ\,\text{V}$; su parte imaginaria cambia de signo en el equilibrio.
La netlist de la caja simula el puente con los datos supuestos, barre la frecuencia entre 150 y 170 Hz y ubica el cruce por cero de la parte imaginaria de la tensión del medidor: da 159.155 Hz.
