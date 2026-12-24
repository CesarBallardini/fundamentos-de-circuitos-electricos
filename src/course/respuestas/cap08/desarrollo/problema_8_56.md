*Planteo.*
En la figura 8.102, un solo lazo recorre la fuente de 20 V, la llave, el resistor de 6 Ω, el paralelo del resistor de 4 Ω con el capacitor de 1/25 F y el inductor de ¼ H, que vuelve a la fuente.
La flecha de la llave gira hacia el contacto: se cierra en $t = 0$, con todo descargado.
La corriente $i$ sube por el cable derecho, del inductor hacia el paralelo *RC*, contra el sentido horario; se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Sea $i_L$ la corriente horaria del inductor ($i = -i_L$) y $v_C$ la tensión del paralelo *RC*:

$$
\frac{1}{4}\,\frac{di_L}{dt} = 20 - 6i_L - v_C,
\qquad
\frac{1}{25}\,\frac{dv_C}{dt} = i_L - \frac{v_C}{4}
$$

Eliminando $v_C$: $s^2 + (24 + 6.25)s + 100 \cdot (1 + 6/4) = s^2 + 30.25s + 250 = 0$,

$$
\alpha = 15.125\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{250} = 15.811388\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i_L(0^+) = 0$ y $v_C(0^+) = 0$, así que $di_L/dt(0^+) = 20/0.25 = 80\,\text{A/s}$; para $i$, $i(0^+) = 0$ y $di/dt(0^+) = -80\,\text{A/s}$.
Valor final: en cd el capacitor está abierto y el inductor es un corto, $i_L(\infty) = 20/(6 + 4) = 2\,\text{A}$, es decir, $i(\infty) = -2\,\text{A}$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{250 - 228.765625} = 4.608077\,\text{rad/s}$:

$$
A = 0 - (-2) = 2,
\qquad
B = \frac{-80 + 15.125 \cdot 2}{4.608077} = -10.796260
$$

$$
i(t) = -2 + e^{-15.12t}\left(2\cos 4.608t - 10.8\sin 4.608t\right)\,\text{A}, \quad t > 0
$$

*Verificación.*
La ecuación de $i$ es $d^2i/dt^2 + 30.25\,di/dt + 250i = -500$; en $t = 0.1\,\text{s}$ la expresión da $i = -2.663148\,\text{A}$, $di/dt = -0.692296\,\text{A/s}$ y $d^2i/dt^2 = 186.7288\,\text{A/s}^2$, y $186.7288 + 30.25 \cdot (-0.692296) + 250 \cdot (-2.663148) = -500.0$.
La simulación de la netlist de la caja da $i(\infty) = -2\,\text{A}$.
