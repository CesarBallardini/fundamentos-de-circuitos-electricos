*Planteo.*
En la figura 6.84, la tensión $v(t) = 12e^{-3t}\,\text{mV}$ ($t > 0$) se aplica al reactor de 25 mH en serie con el par de 20 mH (corriente $i_1$, hacia abajo) y 60 mH (corriente $i_2$, hacia abajo) en paralelo; $i_1(0) = -10\,\text{mA}$.
Se piden a) $i_2(0)$ y b) $i_1(t)$ e $i_2(t)$.
Los datos no fijan $i_2(0)$: como dice la nota, se supone que la corriente total $i = i_1 + i_2$ no tiene parte constante.

*Ecuaciones.*
El par en paralelo vale $L_p = 20 \cdot 60/80 = 15\,\text{mH}$.
Como $v_p = L_1\,di_1/dt = L_2\,di_2/dt$, se tiene $v_p = L_p\,di/dt$ y $v = (25 + 15)\,di/dt$ sin importar las corrientes iniciales: el divisor inductivo de tensión da $v_p = \tfrac{15}{40}\,v$.
Cada corriente es su valor inicial más la integral de su tensión:

$$
i(t) = i(0) + \frac{1}{40\,\text{mH}}\int_0^t v\,d\tau,
\qquad
i_k(t) = i_k(0) + \frac{1}{L_k}\int_0^t v_p\,d\tau
$$

*Solución.*
La corriente total es $i = i(0) + 25 \cdot 4 \times 10^{-3}\,(1 - e^{-3t}) = i(0) + 100\,(1 - e^{-3t})\,\text{mA}$; sin parte constante, $i(0) = -100\,\text{mA}$ e $i = -100e^{-3t}\,\text{mA}$.

a)

$$
i_2(0) = i(0) - i_1(0) = -100 - (-10) = -90\,\text{mA}
$$

b) Con $v_p = 4.5e^{-3t}\,\text{mV}$ e $\int_0^t v_p\,d\tau = 1.5\,(1 - e^{-3t})\,\text{mV·s}$:

$$
i_1 = -10 + \frac{1.5}{0.020}\left(1 - e^{-3t}\right) = 65 - 75e^{-3t}\,\text{mA}
$$

$$
i_2 = -90 + \frac{1.5}{0.060}\left(1 - e^{-3t}\right) = -65 - 25e^{-3t}\,\text{mA}
$$

*Verificación.*
La suma $i_1 + i_2 = -100e^{-3t}\,\text{mA}$ es la corriente total supuesta.
Tensiones: $20\,\text{mH} \cdot 225e^{-3t}\,\text{mA/s} = 4.5e^{-3t}\,\text{mV}$ y $60\,\text{mH} \cdot 75e^{-3t}\,\text{mA/s} = 4.5e^{-3t}\,\text{mV}$ (iguales, como corresponde al paralelo); el de 25 mH tiene $25 \cdot 0.3e^{-3t} = 7.5e^{-3t}\,\text{mV}$, y $7.5 + 4.5 = 12\,\text{mV}$ es $v(0^+)$.
