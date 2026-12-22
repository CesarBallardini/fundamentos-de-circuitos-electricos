*Planteo.*
La figura 5.43 es el modelo de circuito de un amplificador: entre los terminales de entrada hay un resistor de 1.5 MΩ, sobre el que cae la tensión diferencial $v_d$, y la salida es una fuente de tensión controlada $8 \times 10^4 v_d$ en serie con un resistor de 60 Ω.
La resistencia de entrada $R_i$ es la que se ve entre los terminales de entrada, la de salida $R_o$ es la de Thevenin vista desde la salida, y la ganancia en tensión es el coeficiente $A$ de la fuente controlada.

*Ecuaciones.*
La fuente controlada no toma corriente de la entrada, así que entre los terminales de entrada sólo está el resistor de 1.5 MΩ.
Vista desde la salida, la fuente $A v_d$ con su resistor en serie es un equivalente de Thevenin.
La ganancia en decibeles es

$$
A_{\text{dB}} = 20 \log_{10} A
$$

*Solución.*
a) $R_i = 1.5\,\text{M}\Omega$.

b) $R_o = 60\,\Omega$.

c) Con $A = 8 \times 10^4$ y $\log_{10} 8 = 0.9030900$:

$$
A_{\text{dB}} = 20\,(4 + 0.9030900) = 98.0618\,\text{dB}
$$

*Verificación.*
Para $R_o$ se apagan las fuentes independientes: sin excitación en la entrada no circula corriente por el resistor de 1.5 MΩ, $v_d = 0$ y la fuente controlada vale cero, de modo que desde la salida sólo se ve el resistor de 60 Ω.
La conversión inversa devuelve la ganancia: $10^{98.0618/20} = 8.0000 \times 10^4$.
