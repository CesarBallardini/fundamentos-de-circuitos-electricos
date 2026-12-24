*Planteo.*
La respuesta de escalón de un circuito *RLC* en serie es, para $t > 0$,

$$
v_C = 40 - 10e^{-2000t} - 10e^{-4000t}\,\text{V},
\qquad
i_L = 3e^{-2000t} + 6e^{-4000t}\,\text{mA}
$$

Se piden $C$ y el tipo de amortiguamiento.

*Ecuaciones.*
En serie, la corriente del inductor es la del capacitor: $i_L = C\,dv_C/dt$, término a término.
Los exponentes son las raíces de la ecuación característica.

*Solución.*
a) La derivada es $dv_C/dt = 20\,000e^{-2000t} + 40\,000e^{-4000t}\,\text{V/s}$; cada término da la misma capacitancia:

$$
C = \frac{3 \times 10^{-3}}{20\,000} = \frac{6 \times 10^{-3}}{40\,000} = 1.5 \times 10^{-7}\,\text{F} = 0.15\,\mu\text{F}
$$

b) Las raíces, $-2000$ y $-4000\,\text{s}^{-1}$, son reales y distintas: el circuito es sobreamortiguado.

*Verificación.*
Las raíces dan también $L$ y $R$: $s_1 s_2 = 8 \times 10^6 = 1/(LC)$, así que $L = 0.833333\,\text{H}$, y $-(s_1 + s_2) = 6000 = R/L$, así que $R = 5000\,\Omega$.
Con ellos, $\alpha = R/2L = 3000\,\text{s}^{-1}$ supera a $\omega_0 = \sqrt{8 \times 10^6} = 2828.43\,\text{rad/s}$, como corresponde al caso sobreamortiguado.
LTK en el lazo: en el término $e^{-2000t}$, $-10 + 5000 \cdot 0.003 + 0.833333 \cdot (-2000) \cdot 0.003 = -10 + 15 - 5 = 0$; en el término $e^{-4000t}$, $-10 + 5000 \cdot 0.006 + 0.833333 \cdot (-4000) \cdot 0.006 = -10 + 30 - 20 = 0$: queda la fuente constante de 40 V, el valor final de $v_C$.
