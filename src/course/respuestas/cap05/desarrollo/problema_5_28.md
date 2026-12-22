*Planteo.*
La figura 5.66 es un amplificador no inversor: la fuente de 0.4 V fija la entrada no inversora; la entrada inversora va a tierra por 10 kΩ y a la salida por 50 kΩ.
La carga de 20 kΩ va de la salida a tierra, con $i_o$ hacia abajo.
Se pide $i_o$ con el amplificador ideal.

*Ecuaciones.*
Con $v_n = v_p = 0.4\,\text{V}$:

$$
v_o = \left(1 + \frac{50\,\text{k}\Omega}{10\,\text{k}\Omega}\right) \cdot 0.4\,\text{V},
\qquad
i_o = \frac{v_o}{20\,\text{k}\Omega}
$$

*Solución.*

$$
v_o = 6 \cdot 0.4 = 2.4\,\text{V},
\qquad
i_o = \frac{2.4}{20\,\text{k}\Omega} = 0.12\,\text{mA}
$$

*Verificación.*
Por el resistor de 10 kΩ circulan $0.4/10 = 0.04\,\text{mA}$, que en el de 50 kΩ producen 2 V, y $0.4 + 2 = 2.4\,\text{V}$.
Con ganancia finita $A$, $v_o = A\,(0.4 - v_o/6)$ da $v_o = 0.4A/(1 + A/6)$, que tiende a 2.4 V cuando $A \to \infty$.
