*Planteo.*
En la figura 7.88, el resistor $R$ y el capacitor $C$ están en paralelo; $v$ es la tensión del capacitor, con el $+$ arriba, e $i$ circula por el cable superior desde el capacitor hacia el resistor.
Se dan $v = 10e^{-4t}\,\text{V}$ e $i = 0.2e^{-4t}\,\text{A}$ para $t > 0$; se piden $R$, $C$, la constante de tiempo, la energía inicial del capacitor y el tiempo en que se disipa la mitad de esa energía.

*Ecuaciones.*

$$
R = \frac{v}{i},
\qquad
\tau = RC,
\qquad
w(t) = \tfrac{1}{2}Cv^2 = w(0)\,e^{-2t/\tau}
$$

La energía decae con la mitad de la constante de tiempo de la tensión, porque es proporcional a $v^2$.
La mitad de la energía inicial se disipó cuando $e^{-2t/\tau} = 1/2$, es decir, en $t = \tau\ln 2/2$.

*Solución.*

$$
R = \frac{10}{0.2} = 50\,\Omega,
\qquad
\tau = \frac{1}{4} = 0.25\,\text{s},
\qquad
C = \frac{\tau}{R} = \frac{0.25}{50} = 5\,\text{mF}
$$

$$
w(0) = \tfrac{1}{2} \cdot 5 \times 10^{-3} \cdot 10^2 = 0.25\,\text{J},
\qquad
t_{50\%} = \frac{0.25 \ln 2}{2} = 86.643\,\text{ms}
$$

*Verificación.*
La corriente que baja por el capacitor es $C\,dv/dt = 5 \times 10^{-3} \cdot (-40e^{-4t}) = -0.2e^{-4t}\,\text{A}$: sale por arriba y es la $i$ del resistor.
La energía disipada en el resistor hasta $t_{50\%}$ es $\int_0^{t_{50\%}} v\,i\,dt = \tfrac{2}{8}(1 - e^{-8 \cdot 0.086643}) = 0.25 \cdot 0.5 = 0.125\,\text{J}$, la mitad de 0.25 J.
La netlist de la caja de código simula el paralelo con los valores hallados y mide los mismos $\tau$, $w(0)$ y $t_{50\%}$.
