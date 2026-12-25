*Planteo.*
En la figura 14.101, la entrada $\mathbf{V}_i$ pasa por el resistor de 4 kΩ y el capacitor de 1 µF en serie, y la salida $\mathbf{V}_o$ es la tensión del resistor de 1 kΩ.
Se pide su respuesta en frecuencia, que la caja calcula con un barrido de ca en ngspice.

*Ecuaciones.*
Divisor de tensión en $s$:

$$
\mathbf{H}(s) = \frac{1000}{4000 + 1000 + 1/(10^{-6}s)} = \frac{1000s}{5000s + 10^6}
$$

*Solución.*

$$
\mathbf{H}(s) = \frac{0.2s}{s + 200}
$$

Es un pasaaltas de primer orden con $\mathbf{H}(0) = 0$, $\mathbf{H}(\infty) = 0.2$ y esquina en $\omega_c = 1/((4000 + 1000) \cdot 10^{-6}) = 200\,\text{rad/s}$, es decir

$$
f_c = \frac{200}{2\pi} = 31.8310\,\text{Hz}
$$

*Verificación.*
Casos límite: en cd el capacitor es un circuito abierto y $\mathbf{V}_o = 0$; a frecuencia muy alta es un cortocircuito y queda el divisor resistivo $1/(4 + 1) = 0.2$.
En la esquina, con las impedancias, $|1000/(5000 - j5000)| = 0.141421 = 0.2/\sqrt{2}$.
La netlist de la caja barre la frecuencia y da el mismo $f_c$.
