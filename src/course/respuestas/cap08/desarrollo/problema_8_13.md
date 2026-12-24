*Planteo.*
En la figura 8.68, entre los dos bornes van en serie el paralelo del resistor de 60 Ω con el resistor $R$, el capacitor de 0.01 F y el inductor de 4 H.
Se pide $R$ para que la respuesta sea críticamente amortiguada.
La respuesta natural del lazo serie supone los bornes unidos (por ejemplo, una fuente de tensión apagada); con los bornes abiertos no circularía corriente.

*Ecuaciones.*
El lazo es un *RLC* en serie con resistencia $R_{eq} = 60 \parallel R$.
El amortiguamiento crítico pide $\alpha = \omega_0$:

$$
\frac{R_{eq}}{2L} = \frac{1}{\sqrt{LC}}
\quad\Rightarrow\quad
R_{eq} = 2\sqrt{\frac{L}{C}}
$$

*Solución.*

$$
R_{eq} = 2\sqrt{\frac{4}{0.01}} = 2 \cdot 20 = 40\,\Omega
$$

$$
\frac{60R}{60 + R} = 40
\quad\Rightarrow\quad
60R = 2400 + 40R
\quad\Rightarrow\quad
R = 120\,\Omega
$$

*Verificación.*
Con $R = 120\,\Omega$, $60 \parallel 120 = 7200/180 = 40\,\Omega$, y entonces $\alpha = 40/(2 \cdot 4) = 5\,\text{s}^{-1}$ y $\omega_0 = 1/\sqrt{4 \cdot 0.01} = 5\,\text{rad/s}$: son iguales.
Caso límite: $60 \parallel R$ crece con $R$ y tiende a 60 Ω cuando $R \to \infty$, así que los 40 Ω pedidos, menores que 60 Ω, se alcanzan con un único $R$ finito.
