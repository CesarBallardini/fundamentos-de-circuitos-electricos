*Planteo.*
La batería se representa con su equivalente de Thevenin entre sus bornes $a$ y $b$: la fuente $V_{Th}$ en serie con $R_{Th}$.
En circuito abierto entrega 12 V, que es $V_{Th}$; con un resistor de 4 Ω conectado, la tensión en los bornes baja a $v = 10.8\,\text{V}$, y la diferencia es la caída en $R_{Th}$.

*Ecuaciones.*

$$
i = \frac{v}{4},
\qquad
V_{Th} - v = R_{Th}\,i
$$

*Solución.*
$i = 10.8/4 = 2.7\,\text{A}$ y la caída interna es $12 - 10.8 = 1.2\,\text{V}$:

$$
V_{Th} = 12\,\text{V},
\qquad
R_{Th} = \frac{1.2}{2.7} = 0.444444\,\Omega
$$

*Verificación.*
Con el equivalente hallado y la carga de 4 Ω, el divisor de tensión da $12 \cdot 4/(4 + 0.444444) = 10.8\,\text{V}$, la tensión medida.
La corriente de cortocircuito de la batería sería $12/0.444444 = 27\,\text{A}$.
