*Planteo.*
En la figura 9.41, la fuente $50\cos\omega t\,\text{V}$ alimenta el resistor de 2 Ω en serie con la rama formada por el capacitor de 5 mF y el inductor de 20 mH; $v_o$ es la tensión de esa rama, con el $+$ arriba.
Se pide la pulsación $\omega$ con la que la respuesta forzada $v_o$ se anula.

*Ecuaciones.*
Con fasores, $v_o$ sale de un divisor de tensión:

$$
\mathbf{V}_o = 50\,\frac{\mathbf{Z}_{LC}}{2 + \mathbf{Z}_{LC}},
\qquad
\mathbf{Z}_{LC} = j\omega L + \frac{1}{j\omega C} = j\left(\omega L - \frac{1}{\omega C}\right)
$$

$\mathbf{V}_o = 0$ exige $\mathbf{Z}_{LC} = 0$, es decir, $\omega L = 1/(\omega C)$.

*Solución.*

$$
\omega = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{20 \times 10^{-3} \cdot 5 \times 10^{-3}}} = \frac{1}{\sqrt{10^{-4}}} = 100\,\text{rad/s}
$$

*Verificación.*
A 100 rad/s, $j\omega L = j2\,\Omega$ y $1/(j\omega C) = -j2\,\Omega$: la rama es un cortocircuito, la corriente vale $50/2 = 25\,\text{A}$ y las tensiones del capacitor y del inductor, $-j50$ y $j50\,\text{V}$, se cancelan.
La netlist de la caja barre la frecuencia alrededor de ese valor y ubica el cruce por cero de la parte imaginaria de $v_o$, que cambia de signo con $\omega L - 1/(\omega C)$: da $\omega = 100\,\text{rad/s}$.
