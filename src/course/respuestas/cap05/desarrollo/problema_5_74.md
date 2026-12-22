*Planteo.*
La figura 5.100 tiene dos inversores enfrentados.
El izquierdo recibe 0.6 V por 10 kΩ, con 100 kΩ de realimentación; el derecho recibe 0.4 V por 1.6 kΩ, con 32 kΩ de realimentación.
Un resistor de 20 kΩ une las dos salidas, $v_{o1}$ y $v_{o2}$, e $i_o$ es su corriente, de la salida izquierda hacia la derecha.
Se pide $i_o$, con amplificadores ideales.

*Ecuaciones.*
Cada salida ideal es una fuente de tensión, así que el resistor de 20 kΩ no cambia las ganancias:

$$
v_{o1} = -\frac{100}{10} \cdot 0.6,
\qquad
v_{o2} = -\frac{32}{1.6} \cdot 0.4,
\qquad
i_o = \frac{v_{o1} - v_{o2}}{20\,\text{k}\Omega}
$$

*Solución.*

$$
v_{o1} = -6\,\text{V},
\qquad
v_{o2} = -8\,\text{V},
\qquad
i_o = \frac{-6 + 8}{20} = 0.1\,\text{mA}
$$

*Verificación.*
Balance de potencia del resistor de 20 kΩ: absorbe $0.1^2 \cdot 20 = 0.2\,\text{mW}$; la salida izquierda le entrega $v_{o1}\,i_o = -0.6\,\text{mW}$ y la derecha, $-v_{o2}\,i_o = 0.8\,\text{mW}$, que suman 0.2 mW.
La netlist de la caja simula el circuito y da la misma corriente.
