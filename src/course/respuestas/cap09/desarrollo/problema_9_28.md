*Planteo.*
Un resistor de 8 Ω está conectado a la fuente $v_s = 110\cos 377t\,\text{V}$, así que su tensión es $v_s$; se pide la corriente que lo recorre, con la referencia que entra por el terminal positivo.

*Ecuaciones.*
En un resistor la ley de Ohm vale en cada instante, y en fasores $\mathbf{I} = \mathbf{V}/R$ con $\mathbf{V} = 110\angle 0^\circ\,\text{V}$:

$$
\mathbf{I} = \frac{110\angle 0^\circ}{8}
$$

*Solución.*

$$
\mathbf{I} = 13.75\angle 0^\circ\,\text{A},
\qquad
i(t) = 13.75\cos 377t\,\text{A}
$$

La corriente está en fase con la tensión.

*Verificación.*
La potencia media con los valores pico es $\tfrac{1}{2}V_m I_m = \tfrac{1}{2} \cdot 110 \cdot 13.75 = 756.25\,\text{W}$, igual a $V_m^2/(2R) = 12100/16 = 756.25\,\text{W}$.
La netlist de la caja simula la fuente con el resistor y da el fasor $13.75\angle 0^\circ\,\text{A}$.
