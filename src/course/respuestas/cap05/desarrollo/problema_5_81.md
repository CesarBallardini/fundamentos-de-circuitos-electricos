*Planteo.*
El ejemplo 5.9 (figura 5.29) tiene dos no inversores en cascada: 20 mV en la entrada no inversora del primero, que tiene 3 kΩ de la entrada inversora a tierra y 12 kΩ a su salida $a$; $a$ va a la entrada no inversora del segundo, con 4 kΩ de su entrada inversora $b$ a tierra y 10 kΩ a la salida.
Se comprueban sus resultados con dos LM324; como ngspice no trae el macromodelo, se usa el modelo lineal: $A = 10^5$, $R_i = 2\,\text{M}\Omega$ y $R_o = 50\,\Omega$.
Se piden $v_o$ e $i_o$, la corriente del resistor de 10 kΩ, de la salida hacia $b$.

*Ecuaciones.*
Con amplificadores ideales, cada etapa es un no inversor:

$$
v_a = \left(1 + \frac{12}{3}\right) \cdot 20 = 100\,\text{mV},
\qquad
v_o = \left(1 + \frac{10}{4}\right) v_a = 350\,\text{mV},
\qquad
i_o = \frac{v_o - v_b}{10\,\text{k}\Omega}
$$

Con el modelo lineal, cada etapa tiene la ganancia finita $G/(1 + G/A)$, donde $G$ es su ganancia ideal (5 y 3.5), más el pequeño efecto de $R_i$ y $R_o$, que el análisis nodal incluye.

*Solución.*
El análisis nodal con el modelo lineal da $v_a = 99.99498\,\text{mV}$, $v_b = 99.99147\,\text{mV}$ y

$$
v_o = 349.9701\,\text{mV},
\qquad
i_o = \frac{349.9701 - 99.9915}{10} = 24.9979\,\mu\text{A}
$$

$v_o$ queda a −85.40 partes por millón del valor ideal, 350 mV.

*Verificación.*
La fórmula de ganancia finita, sin $R_i$ ni $R_o$, da $v_o \approx 20 \cdot \dfrac{5}{1 + 5/A} \cdot \dfrac{3.5}{1 + 3.5/A} = 349.9703\,\text{mV}$, a −84.99 ppm, casi lo mismo.
Con amplificadores ideales, $v_b = v_a = 100\,\text{mV}$ e $i_o = (350 - 100)/10 = 25\,\mu\text{A}$, los resultados del ejemplo 5.9.
La netlist de la caja simula el modelo lineal en ngspice y da los mismos valores.
La respuesta impresa en el apéndice G, 343.4 mV y 24.51 µA, sale del macromodelo del LM324 de PSpice; aquí se dan 350.0 mV y 25.00 µA, con un modelo lineal del LM324 ($A = 10^5$), porque ngspice no incluye el macromodelo.
