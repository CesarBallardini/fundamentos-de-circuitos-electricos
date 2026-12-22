*Planteo.*
En la figura 7.140, la fuente $v_s$ ($+$ arriba) está en la entrada no inversora del amplificador operacional.
La entrada inversora $n$ va a tierra por el resistor de 20 kΩ y a la salida $v_o$ por el paralelo del resistor de 10 kΩ y el capacitor de 2 µF, cuya tensión $v$ tiene el $+$ del lado de $n$; $i_o$ es la corriente del paralelo hacia la salida.
Se pide $v_o$ e $i_o$ con $v_s = 4u(t)\,\text{V}$ y $v(0) = 1\,\text{V}$.

*Ecuaciones.*
Con el amplificador ideal, $v_n = v_s = 4\,\text{V}$ para $t > 0$, y la LCK en $n$ dice que la corriente del paralelo es la que baja por el de 20 kΩ, con el signo cambiado:

$$
i_o = -\frac{4}{20\,\text{k}\Omega}
$$

En el paralelo, esa corriente se reparte entre el resistor y el capacitor:

$$
\frac{v}{10\,\text{k}\Omega} + C\,\frac{dv}{dt} = i_o
$$

que es un RC paralelo alimentado por una corriente constante:

$$
v(0) = 1\,\text{V},
\qquad
v(\infty) = i_o \cdot 10\,\text{k}\Omega,
\qquad
\tau = 10 \times 10^3 \cdot 2 \times 10^{-6}
$$

La salida es $v_o = v_n - v = 4 - v$.

*Solución.*

$$
i_o = -0.2\,\text{mA}\ (t > 0),
\qquad
v(\infty) = -2\,\text{V},
\qquad
\tau = 0.02\,\text{s}
$$

$$
v(t) = -2 + 3e^{-50t}\,\text{V},
\qquad
v_o(t) = 6 - 3e^{-50t}\,\text{V}, \quad t > 0
$$

con $v_o(0^+) = 3\,\text{V}$ y $v_o(\infty) = 6\,\text{V}$, la salida del no inversor de ganancia $1 + 10/20$.

*Verificación.*
Sustitución en la ecuación del paralelo, en miliamperes: $v/10 = -0.2 + 0.3e^{-50t}$ y $C\,dv/dt = 2 \times 10^{-6} \cdot (-150e^{-50t})\,\text{A} = -0.3e^{-50t}$; la suma es $-0.2\,\text{mA} = i_o$.
En régimen, $v_o = (1 + 10/20) \cdot 4 = 6\,\text{V}$, el resultado del amplificador no inversor con el capacitor abierto.
