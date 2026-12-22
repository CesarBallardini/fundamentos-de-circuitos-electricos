*Planteo.*
En la figura 7.100, el resistor $R$ y el inductor $L$ están en paralelo; $v$ es la tensión del inductor, con el $+$ arriba, e $i$ circula por el cable superior desde el inductor hacia el resistor.
Se dan $v = 120e^{-50t}\,\text{V}$ e $i = 30e^{-50t}\,\text{A}$ para $t > 0$; se piden $L$, $R$, la constante de tiempo, la energía inicial del inductor y la fracción de ella que se disipa en 10 ms.

*Ecuaciones.*

$$
R = \frac{v}{i},
\qquad
\tau = \frac{L}{R},
\qquad
w(t) = \tfrac{1}{2}Li^2 = w(0)\,e^{-2t/\tau}
$$

La fracción disipada hasta $t$ es $1 - e^{-2t/\tau}$.

*Solución.*

$$
R = \frac{120}{30} = 4\,\Omega,
\qquad
\tau = \frac{1}{50} = 20\,\text{ms},
\qquad
L = R\tau = 4 \cdot 0.02 = 0.08\,\text{H}
$$

$$
w(0) = \tfrac{1}{2} \cdot 0.08 \cdot 30^2 = 36\,\text{J},
\qquad
1 - e^{-2 \cdot 0.01/0.02} = 1 - e^{-1} = 0.63212
$$

*Verificación.*
La corriente que entra al inductor por su terminal $+$ es $-i$, y $L\,d(-i)/dt = 0.08 \cdot 1500e^{-50t} = 120e^{-50t}\,\text{V}$, que es la $v$ dada.
La energía disipada en el resistor hasta 10 ms es $\int_0^{0.01} v\,i\,dt = 3600 \cdot (1 - e^{-1})/100 = 22.756\,\text{J}$, y $22.756/36 = 0.63212$.
La netlist de la caja de código simula el paralelo con los valores hallados y mide la misma fracción.
