*Planteo.*
El medidor tiene una resistencia interna $R_m = 100\,\Omega$ y llega al fondo de escala con $I_m = 2\,\text{mA}$.
Para medir 5 A se conecta en paralelo con él un resistor en derivación $R_d$, de modo que, con 5 A entrando al nodo $n$, por el medidor circulen sólo 2 mA y el resto, $I_d$, por la derivación.
Se pide $R_d$ y la potencia que disipa.

*Ecuaciones.*
El medidor y la derivación están en paralelo y tienen la misma tensión; la LCK en $n$ fija la corriente de la derivación:

$$
v = R_m I_m,
\qquad
I_d = 5 - I_m,
\qquad
R_d = \frac{v}{I_d},
\qquad
p_d = v\,I_d
$$

*Solución.*
$v = 100 \cdot 0.002 = 0.2\,\text{V}$ e $I_d = 5 - 0.002 = 4.998\,\text{A}$:

$$
R_d = \frac{0.2}{4.998} = 0.040016\,\Omega,
\qquad
p_d = 0.2 \cdot 4.998 = 0.9996\,\text{W}
$$

*Verificación.*
Por el divisor de corriente con 5 A entrando al paralelo:

$$
I_m = 5 \cdot \frac{R_d}{R_d + R_m} = 5 \cdot \frac{0.040016}{100.040016} = 0.002\,\text{A}
$$

La resistencia del amperímetro completo es $100 \parallel 0.040016 = 0.04\,\Omega$, y con 5 A cae $0.04 \cdot 5 = 0.2\,\text{V}$; también $p_d = I_d^2 R_d = 4.998^2 \cdot 0.040016 = 0.9996\,\text{W}$.
La simulación SPICE de la caja de código, con la fuente de 5 A y los dos resistores, da la misma potencia.
