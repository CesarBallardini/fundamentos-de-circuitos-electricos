*Planteo.*
En la figura 7.131, la fuente $v_s$ ($+$ arriba) llega por el resistor de 20 kΩ a la entrada inversora del amplificador operacional; entre esa entrada y la salida están en paralelo el resistor de 50 kΩ y el capacitor de 0.5 µF, y la entrada no inversora va a tierra.
La salida es $v_o$; $v_s$ pasa de 0 a 1 V en $t = 0$, así que el capacitor parte descargado.
Se pide $v_o$.

*Ecuaciones.*
Con el amplificador ideal, la entrada inversora es una tierra virtual: la tensión del capacitor es $0 - v_o$ y no salta, así que $v_o(0^+) = 0$.
La LCK en la entrada inversora, con la corriente $v_s/20\,\text{k}\Omega$ que llega por la entrada:

$$
\frac{v_s}{20\,\text{k}\Omega} + \frac{v_o}{50\,\text{k}\Omega} + C\,\frac{dv_o}{dt} = 0
$$

En régimen el capacitor es un circuito abierto y queda un inversor de ganancia $-50/20$; la constante de tiempo es la del paralelo de realimentación:

$$
v_o(\infty) = -\frac{50}{20} \cdot 1\,\text{V},
\qquad
\tau = R_fC = 50 \times 10^3 \cdot 0.5 \times 10^{-6}
$$

*Solución.*

$$
v_o(\infty) = -2.5\,\text{V},
\qquad
\tau = 0.025\,\text{s}
$$

$$
v_o(t) = -2.5 + 2.5e^{-40t}\,\text{V}, \quad t > 0
$$

*Verificación.*
Sustitución en la LCK, en amperes: $\tfrac{1}{20\,000} = 5 \times 10^{-5}$; $v_o/50\,000 = -5 \times 10^{-5} + 5 \times 10^{-5}e^{-40t}$; $C\,dv_o/dt = 0.5 \times 10^{-6} \cdot (-100e^{-40t}) = -5 \times 10^{-5}e^{-40t}$.
La suma de los tres términos es nula para todo $t > 0$.
