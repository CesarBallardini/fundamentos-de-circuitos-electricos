*Planteo.*
En la figura 5.94 las fuentes de 0.4 V y 0.2 V alimentan dos seguidores de tensión.
La salida del primero llega por 20 kΩ a un inversor con 80 kΩ de realimentación; un sumador inversor con 80 kΩ de realimentación recibe la salida $v_{o1}$ de ese inversor por 40 kΩ y la del segundo seguidor por 20 kΩ.
Se pide $v_o$, con amplificadores ideales.

*Ecuaciones.*
Los seguidores copian 0.4 V y 0.2 V en sus salidas; inversor y sumador, con sus entradas inversoras como tierra virtual:

$$
v_{o1} = -\frac{80}{20} \cdot 0.4 = -1.6\,\text{V},
\qquad
v_o = -80\left(\frac{v_{o1}}{40} + \frac{0.2}{20}\right)
$$

*Solución.*

$$
v_o = -80\,(-0.04 + 0.01) = 2.4\,\text{V}
$$

*Verificación.*
Por superposición: la fuente de 0.4 V pasa por dos inversiones, $(-4)(-2) \cdot 0.4 = 3.2\,\text{V}$, y la de 0.2 V por una, $-4 \cdot 0.2 = -0.8\,\text{V}$; la suma es 2.4 V.
La netlist de la caja simula el circuito y da el mismo valor.
