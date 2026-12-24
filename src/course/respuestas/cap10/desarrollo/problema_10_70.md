*Planteo.*
En la figura 10.113, la fuente $v_s = 2\cos(4 \times 10^4 t)\,\text{V}$ ($+$ arriba) llega por el resistor de 50 kΩ a la entrada inversora; entre esa entrada y la salida están en paralelo el resistor de 100 kΩ y el capacitor de 10 nF, y la entrada no inversora está en la referencia.
Se pide $v_o(t)$.

*Ecuaciones.*
A $\omega = 4 \times 10^4\,\text{rad/s}$ el capacitor vale $1/(j4 \times 10^4 \cdot 10^{-8}) = -j2500\,\Omega$, y la realimentación

$$
\mathbf{Z}_f = 100\,\text{k} \parallel (-j2500) = 62.461 - j2498.44\,\Omega
$$

Es un inversor: con la entrada inversora como tierra virtual,

$$
\mathbf{V}_o = -\frac{\mathbf{Z}_f}{50\,\text{k}}\,\mathbf{V}_s, \qquad \mathbf{V}_s = 2\angle 0^\circ\,\text{V}
$$

*Solución.*
$\mathbf{Z}_f/50\,\text{k} = 0.00124922 - j0.0499688$, y

$$
\mathbf{V}_o = -2(0.00124922 - j0.0499688) = -0.00249844 + j0.0999375 = 0.0999688\angle 91.4321^\circ\,\text{V}
$$

$$
v_o(t) = 0.09997\cos(4 \times 10^4 t + 91.43^\circ)\,\text{V}
$$

*Verificación.*
La ganancia escrita como $-(R_f/R_1)/(1 + j\omega R_fC) = -2/(1 + j40)$ da el mismo fasor con $\mathbf{V}_s = 2\,\text{V}$.
Caso límite: como $\omega R_fC = 40 \gg 1$, el circuito se comporta casi como un integrador ideal, $\mathbf{V}_o \approx -\mathbf{V}_s/(j\omega R_1C) = -2/(j20) = 0.1\angle 90^\circ\,\text{V}$, muy cerca del resultado; el resistor de realimentación sólo agrega $1.43^\circ$ de adelanto.
La netlist de la caja simula el circuito con el amplificador como fuente controlada.
