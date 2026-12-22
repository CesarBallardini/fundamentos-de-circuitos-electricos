*Planteo.*
El ejemplo 5.11 del libro resuelve con PSpice el inversor del ejemplo 5.1, la figura 5.6 a): $v_s = 2\,\text{V}$ llega por 10 kΩ a la entrada inversora (nodo 1, tensión $v_1$), 20 kΩ unen ese nodo con la salida $O$ y la entrada no inversora va a tierra.
Se repite con un LM324 en lugar del 741; como ngspice no trae el macromodelo del LM324, se usa el modelo lineal de la figura 5.6 b) con $A = 10^5$ (100 V/mV, la ganancia típica de su hoja de datos), $R_i = 2\,\text{M}\Omega$ y $R_o = 50\,\Omega$.
Se piden la ganancia $v_o/v_s$, $v_o$ y la corriente $i$ del resistor de 20 kΩ, del nodo 1 hacia la salida.

*Ecuaciones.*
Con la entrada no inversora a tierra, $v_d = -v_1$ y la fuente controlada vale $-A\,v_1$.
LCK en el nodo 1 y en la salida $O$:

$$
\frac{v_s - v_1}{10\,\text{k}\Omega} = \frac{v_1}{2\,\text{M}\Omega} + \frac{v_1 - v_o}{20\,\text{k}\Omega},
\qquad
\frac{v_1 - v_o}{20\,\text{k}\Omega} = \frac{v_o + A\,v_1}{50\,\Omega}
$$

*Solución.*
El sistema de dos ecuaciones da

$$
v_1 = 40.0988\,\mu\text{V},
\qquad
v_o = -3.999879\,\text{V},
\qquad
\frac{v_o}{v_s} = -1.999940
$$

$$
i = \frac{v_1 - v_o}{20\,\text{k}\Omega} = \frac{3.999919}{20} = 0.199996\,\text{mA}
$$

La ganancia se aparta de la ideal, −2, en −30.17 partes por millón; con el 741 del ejemplo 5.1 ($A = 2 \times 10^5$) resulta −1.999970, a −15.09 ppm.

*Verificación.*
La fórmula aproximada de un inversor con ganancia finita, $-(R_f/R_1)/[1 + (1 + R_f/R_1)/A]$, da $-2/(1 + 3 \times 10^{-5}) = -1.999940$, a −30.00 ppm; la pequeña diferencia viene de $R_i$ y $R_o$.
La netlist de la caja simula el modelo lineal en ngspice y da los mismos tres valores.
