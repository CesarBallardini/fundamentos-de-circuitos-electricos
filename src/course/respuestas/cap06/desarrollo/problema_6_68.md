*Planteo.*
En el esquema, el integrador inversor tiene $R = 50\,\text{k}\Omega$ y $C = 100\,\mu\text{F}$; en $t = 0$ se aplica una entrada de 10 V de cd, con el capacitor descargado.
El amplificador se satura en $\pm 12\,\text{V}$.
Se pide cuánto tarda en saturarse.

*Ecuaciones.*
Mientras no se satura, la entrada inversora $n$ es una tierra virtual y

$$
v_o(t) = -\frac{1}{RC}\int_0^t v_i\,d\tau = -\frac{v_i}{RC}\,t,
\qquad
RC = 50 \times 10^{3} \cdot 100 \times 10^{-6} = 5\,\text{s}
$$

*Solución.*
La salida es una rampa de pendiente $-10/5 = -2\,\text{V/s}$, que llega a la saturación negativa cuando

$$
-2t = -12
\quad\Rightarrow\quad
t = 6\,\text{s}
$$

*Verificación.*
En $t = 6\,\text{s}$ la carga del capacitor es $Cv = 100\,\mu\text{F} \cdot 12\,\text{V} = 1.2\,\text{mC}$, la misma que entrega la corriente constante de entrada, $10/50\,\text{k} = 0.2\,\text{mA}$, en 6 s.
La netlist de la caja simula el integrador y mide el instante en que la salida llega a $-12\,\text{V}$.
