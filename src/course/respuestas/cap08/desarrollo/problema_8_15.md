*Planteo.*
En un circuito *RLC* en serie, la tensión del capacitor y la corriente del inductor son

$$
v_C(t) = 30 - 10e^{-20t} + 30e^{-10t}\,\text{V},
\qquad
i_L(t) = 40e^{-20t} - 60e^{-10t}\,\text{mA}
$$

Se piden $R$, $L$ y $C$.

*Ecuaciones.*
En serie, la corriente del inductor es la del capacitor: $i_L = C\,dv_C/dt$, término a término.
Los exponentes son las raíces de $s^2 + (R/L)s + 1/(LC) = 0$, así que

$$
s_1 + s_2 = -\frac{R}{L},
\qquad
s_1 s_2 = \frac{1}{LC}
$$

con $s_1 = -10\,\text{s}^{-1}$ y $s_2 = -20\,\text{s}^{-1}$.

*Solución.*
La derivada es $dv_C/dt = 200e^{-20t} - 300e^{-10t}\,\text{V/s}$; cada término da la misma capacitancia:

$$
C = \frac{40 \times 10^{-3}}{200} = \frac{60 \times 10^{-3}}{300} = 2 \times 10^{-4}\,\text{F} = 200\,\mu\text{F}
$$

$$
L = \frac{1}{s_1 s_2 C} = \frac{1}{200 \cdot 2 \times 10^{-4}} = 25\,\text{H},
\qquad
R = -(s_1 + s_2)L = 30 \cdot 25 = 750\,\Omega
$$

*Verificación.*
LTK en el lazo: la tensión de la fuente es $v_C + Ri_L + L\,di_L/dt$.
En el término $e^{-20t}$: $-10 + 750 \cdot 0.04 + 25 \cdot (-20) \cdot 0.04 = -10 + 30 - 20 = 0$; en el término $e^{-10t}$: $30 + 750 \cdot (-0.06) + 25 \cdot (-10) \cdot (-0.06) = 30 - 45 + 15 = 0$.
Queda una fuente constante de 30 V, que es el valor final de $v_C$, como corresponde a una respuesta de escalón.
Además, $\alpha = 750/50 = 15\,\text{s}^{-1}$ y $\omega_0 = \sqrt{200} = 14.142136\,\text{rad/s}$ dan las raíces $-15 \pm 5$, las dadas.
