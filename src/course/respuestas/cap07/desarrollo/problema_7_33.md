*Planteo.*
Un inductor de 10 mH, sin corriente inicial, recibe la tensión $20\delta(t-2)\,\text{mV}$, un impulso de área $20\,\text{mV·s}$ en $t = 2\,\text{s}$.
Se pide su corriente.

*Ecuaciones.*
La corriente de un inductor es la integral de su tensión:

$$
i(t) = \frac{1}{L}\int_{-\infty}^{t} v(\lambda)\,d\lambda
$$

y la integral de un impulso desde $-\infty$ hasta $t$ es un escalón, $\int_{-\infty}^{t}\delta(\lambda - 2)\,d\lambda = u(t-2)$.

*Solución.*

$$
i(t) = \frac{20 \times 10^{-3}}{10 \times 10^{-3}}\,u(t-2) = 2u(t-2)\,\text{A}
$$

La corriente es nula hasta $t = 2\,\text{s}$, salta a 2 A y se mantiene, porque después del impulso la tensión vuelve a ser cero.

*Verificación.*
$L\,di/dt = 10 \times 10^{-3} \cdot 2\delta(t-2) = 20\delta(t-2)\,\text{mV}$, la tensión dada.
Unidades: $\text{mV·s}/\text{mH} = \text{A}$.
