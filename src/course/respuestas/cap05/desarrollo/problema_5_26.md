*Planteo.*
La figura 5.64 es un amplificador no inversor: la fuente de 0.4 V fija la entrada no inversora; la entrada inversora va a tierra por 8 kΩ y a la salida por 2 kΩ.
La carga de 5 kΩ va de la salida a tierra, con $i_o$ hacia abajo.
Se pide $i_o$ con el amplificador ideal.

*Ecuaciones.*
Con $v_n = v_p = 0.4\,\text{V}$ y sin corriente hacia la entrada inversora, los resistores de 2 kΩ y 8 kΩ llevan la misma corriente:

$$
v_o = \left(1 + \frac{2\,\text{k}\Omega}{8\,\text{k}\Omega}\right) \cdot 0.4\,\text{V},
\qquad
i_o = \frac{v_o}{5\,\text{k}\Omega}
$$

*Solución.*

$$
v_o = 1.25 \cdot 0.4 = 0.5\,\text{V},
\qquad
i_o = \frac{0.5}{5\,\text{k}\Omega} = 0.1\,\text{mA}
$$

*Verificación.*
Por el resistor de 8 kΩ circulan $0.4/8 = 0.05\,\text{mA}$; los mismos 0.05 mA producen $0.1\,\text{V}$ en el de 2 kΩ, y $0.4 + 0.1 = 0.5\,\text{V}$.
Con ganancia finita $A$, $v_o = A\,(0.4 - 0.8v_o)$ da $v_o = 0.4A/(1 + 0.8A)$, que tiende a 0.5 V cuando $A \to \infty$.
