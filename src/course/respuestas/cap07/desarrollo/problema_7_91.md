*Planteo.*
En la figura 7.150, la batería de 12 V ($+$ arriba) alimenta, por el resistor de 50 Ω y el interruptor, el nodo superior derecho, del que bajan el inductor de 2 H y la rana, modelada como un resistor $R$.
Con el interruptor cerrado la rana patea apenas; al abrirlo, patea con violencia durante 5 s, y para eso necesita al menos 10 mA.
Se pide $R$.

*Ecuaciones.*
Con el interruptor cerrado, en estado estable, el inductor es un cortocircuito que pone a la rana sin tensión y lleva

$$
i(0) = \frac{12}{50} = 0.24\,\text{A}
$$

Al abrir el interruptor, la corriente del inductor, que no salta, pasa toda por la rana y decae con $\tau = L/R$:

$$
i(t) = 0.24e^{-Rt/2}
$$

La condición es que valga 10 mA en $t = 5\,\text{s}$:

$$
0.24e^{-5R/2} = 0.01
\quad\Rightarrow\quad
R = \frac{2}{5}\ln\frac{0.24}{0.01} = 0.4\ln 24
$$

*Solución.*

$$
R = 0.4 \cdot 3.178054 = 1.2712\,\Omega
$$

*Verificación.*
Con $R = 1.271222\,\Omega$, $\tau = 2/1.271222 = 1.573290\,\text{s}$ y $i(5) = 0.24e^{-5/1.573290} = 0.0100\,\text{A}$.
Una resistencia mayor acorta $\tau$ y la corriente cae por debajo de 10 mA antes de los 5 s.
