*Planteo.*
En la figura 7.82, la fuente de 50 V alimenta por el resistor de 120 Ω un nodo central, del que bajan el resistor de 80 Ω a la línea inferior y sale el de 12 Ω hacia el capacitor de 0.5 mF, conectado entre ese resistor y la línea inferior.
Se pide la constante de tiempo.

*Ecuaciones.*
La constante de tiempo es $\tau = R_{Th}C$, donde $R_{Th}$ es la resistencia que ve el capacitor con la fuente de tensión apagada, es decir, en cortocircuito.
Con la fuente en cortocircuito, los resistores de 120 Ω y 80 Ω quedan en paralelo entre el nodo central y la línea inferior, y el de 12 Ω en serie con ellos:

$$
R_{Th} = 12 + \frac{120 \cdot 80}{120 + 80}
$$

*Solución.*

$$
R_{Th} = 12 + 48 = 60\,\Omega,
\qquad
\tau = 60 \cdot 0.5 \times 10^{-3} = 30\,\text{ms}
$$

*Verificación.*
Por otro método, $R_{Th} = v_{oc}/i_{sc}$ con la fuente encendida.
A circuito abierto no circula corriente por el de 12 Ω, y el divisor da $v_{oc} = 50 \cdot 80/200 = 20\,\text{V}$.
Con los terminales del capacitor en cortocircuito, la LCK en el nodo central, de tensión $v$, es $(50 - v)/120 = v/80 + v/12$, de donde $v = 4\,\text{V}$ e $i_{sc} = 4/12 = 1/3\,\text{A}$.
El cociente $20/(1/3) = 60\,\Omega$ coincide.
