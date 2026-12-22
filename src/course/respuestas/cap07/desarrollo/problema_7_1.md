*Planteo.*
En la figura 7.81, el resistor $R$ y el capacitor $C$ están en paralelo; $v$ es la tensión del capacitor, con el $+$ arriba, e $i$ circula por el cable superior desde el capacitor hacia el resistor, así que entra a $R$ por su terminal positivo.
Se dan $v = 56e^{-200t}\,\text{V}$ e $i = 8e^{-200t}\,\text{mA}$ para $t > 0$, y se piden $R$, $C$, la constante de tiempo y el instante en que $v$ cae a la mitad de su valor en $t = 0$.

*Ecuaciones.*
La ley de Ohm en el resistor y la respuesta natural del circuito *RC* sin fuente son

$$
R = \frac{v}{i},
\qquad
v(t) = V_0\,e^{-t/\tau},
\qquad
\tau = RC
$$

La tensión vale $V_0/2$ cuando $e^{-t/\tau} = 1/2$, es decir, en $t_{1/2} = \tau \ln 2$.

*Solución.*
El cociente de las amplitudes da la resistencia, porque los dos exponenciales son iguales:

$$
R = \frac{56}{8 \times 10^{-3}} = 7000\,\Omega = 7\,\text{k}\Omega
$$

El exponente $-200t$ es $-t/\tau$, así que

$$
\tau = \frac{1}{200} = 5\,\text{ms},
\qquad
C = \frac{\tau}{R} = \frac{0.005}{7000} = 0.714286\,\mu\text{F}
$$

y la tensión llega a 28 V en

$$
t_{1/2} = 5 \ln 2 = 3.4657\,\text{ms}
$$

*Verificación.*
La corriente que baja por el capacitor es $C\,dv/dt = 0.714286 \times 10^{-6} \cdot (-200 \cdot 56)e^{-200t} = -8e^{-200t}\,\text{mA}$: sale por su terminal superior y es la misma $i$ que entra al resistor, como exige la LCK.
Además, $56e^{-200 \cdot 0.0034657} = 28.000\,\text{V}$.
La netlist de la caja de código simula el paralelo con los valores hallados y $v(0) = 56\,\text{V}$, y mide $\tau = 5\,\text{ms}$ y $t_{1/2} = 3.4657\,\text{ms}$.
