*Planteo.*
Un filtro rechazabanda RLC en serie (esquema propio) tiene el resistor de 2 kΩ en serie y la salida $v_o$ en la rama de la bobina de 0.1 H y el capacitor de 40 pF.
Se piden a) la frecuencia central, b) las frecuencias de media potencia y c) el factor de calidad.

*Ecuaciones.*
La salida en la rama LC da $\mathbf{H}(s) = (s^2 + \omega_0^2)/(s^2 + sB + \omega_0^2)$, con

$$
\omega_0 = \frac{1}{\sqrt{LC}},
\qquad
B = \frac{R}{L},
\qquad
\omega_{1,2} = \mp\frac{B}{2} + \sqrt{\omega_0^2 + \left(\frac{B}{2}\right)^2},
\qquad
Q = \frac{\omega_0}{B}
$$

*Solución.*
a)

$$
\omega_0 = \frac{1}{\sqrt{0.1 \cdot 40 \times 10^{-12}}} = 5 \times 10^5\,\text{rad/s}
$$

b) Con $B = 2000/0.1 = 2 \times 10^4\,\text{rad/s}$,

$$
\omega_1 = -10^4 + \sqrt{(5 \times 10^5)^2 + 10^8} = 490100\,\text{rad/s},
\qquad
\omega_2 = 10^4 + \sqrt{(5 \times 10^5)^2 + 10^8} = 510100\,\text{rad/s}
$$

c)

$$
Q = \frac{5 \times 10^5}{2 \times 10^4} = 25
$$

*Verificación.*
Por otra fórmula, $Q = \dfrac{1}{R}\sqrt{\dfrac{L}{C}} = \dfrac{\sqrt{0.1/(40 \times 10^{-12})}}{2000} = \dfrac{50000}{2000} = 25$.
Las frecuencias halladas cumplen $\omega_2 - \omega_1 = 2 \times 10^4\,\text{rad/s} = B$ y $\sqrt{\omega_1\omega_2} = 5 \times 10^5\,\text{rad/s} = \omega_0$.
En $\omega_0$ la rama LC es un cortocircuito y $\mathbf{H}(j\omega_0) = 0$; en cd y a frecuencia muy alta la rama es un circuito abierto y $\mathbf{H} \to 1$.
La netlist de la caja simula el circuito y da los mismos $\omega_0$, $\omega_1$, $\omega_2$ y $Q$: la corriente del lazo es máxima donde la salida es mínima, en las mismas frecuencias.
