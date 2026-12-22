*Planteo.*
Se repite el problema 5.48 (figura 5.80) con un LM324: el puente de 10 kΩ y 30 kΩ (vértice superior, $v_t$) y de 40 kΩ y 60 kΩ (vértice inferior, $v_b$), excitado con 5 mV, alimenta por 20 kΩ cada entrada de un amplificador de diferencia con 80 kΩ de realimentación y 80 kΩ a tierra.
Como ngspice no trae el macromodelo del LM324, se usa su modelo lineal: $A = 10^5$ (100 V/mV, la ganancia típica de su hoja de datos), $R_i = 2\,\text{M}\Omega$ entre las entradas y $R_o = 50\,\Omega$; las cifras casi no dependen de $R_i$ y $R_o$.
Se pide $v_o$; con el amplificador ideal valía −3.343109 mV.

*Ecuaciones.*
Las mismas LCK del problema 5.48 en $v_t$, $v_b$, $n$ y $p$, ahora con la corriente de $R_i$ entre $n$ y $p$, más la LCK en la salida, donde la fuente controlada $A\,(v_p - v_n)$ entrega su corriente por $R_o$ al resistor de 80 kΩ:

$$
\frac{A\,(v_p - v_n) - v_o}{R_o} = \frac{v_o - v_n}{80\,\text{k}\Omega}
$$

*Solución.*
El análisis nodal da (en mV)

$$
v_t = 3.255141,
\quad
v_b = 2.419355,
\quad
v_n = 1.935518,
\quad
v_p = 1.935484,
\quad
v_o = -3.342975\,\text{mV}
$$

La entrada diferencial, $v_p - v_n = -33.5\,\text{nV}$, ya no es nula, y la salida queda a −40.08 partes por millón de la ideal.

*Verificación.*
Con los equivalentes de Thevenin del problema 5.48, el amplificador de diferencia tiene 27.5 kΩ de entrada en la rama inversora, y su ganancia de ruido es $1 + 80/27.5 = 3.909091$; la fórmula aproximada de ganancia finita da $v_o \approx -3.343109/(1 + 3.909091/A) = -3.342978\,\text{mV}$, a −39.09 ppm, casi lo mismo (la diferencia viene de $R_i$ y $R_o$).
La netlist de la caja simula el modelo lineal en ngspice y da el mismo valor.
