*Planteo.*
En el esquema, el integrador inversor tiene $R = 50\,\text{k}\Omega$ desde la entrada hasta la entrada inversora $n$ y $C = 0.04\,\mu\text{F}$ de la salida a $n$; la entrada es $v_i = 10\operatorname{sen}50t\,\text{mV}$.
Se pide $v_o(t)$.
El enunciado no da $v_o(0)$: se toma el capacitor descargado, $v_o(0) = 0$, y se da también el caso $v_o(0) = 100\,\text{mV}$, como la nota.

*Ecuaciones.*
Con el amplificador ideal, $n$ es una tierra virtual; la LCK en $n$ da $v_i/R + C\,dv_o/dt = 0$, es decir

$$
v_o(t) = v_o(0) - \frac{1}{RC}\int_0^t v_i\,d\tau,
\qquad
RC = 50 \times 10^{3} \cdot 0.04 \times 10^{-6} = 2\,\text{ms}
$$

*Solución.*
La integral de la entrada es

$$
\int_0^t 10\operatorname{sen}50\tau\,d\tau = \frac{10}{50}\left(1 - \cos 50t\right) = 0.2\left(1 - \cos 50t\right)\,\text{mV·s}
$$

y con $1/RC = 500\,\text{s}^{-1}$:

$$
v_o(t) = -500 \cdot 0.2\left(1 - \cos 50t\right) = -100\left(1 - \cos 50t\right)\,\text{mV}
$$

Si el capacitor parte con $v_o(0) = 100\,\text{mV}$, el término constante se cancela: $v_o = 100\cos 50t\,\text{mV}$.

*Verificación.*
La LCK en $n$: $v_i/R = 10^{-2}\operatorname{sen}50t/(50 \times 10^{3}) = 2 \times 10^{-7}\operatorname{sen}50t\,\text{A}$, y $C\,dv_o/dt = 0.04 \times 10^{-6} \cdot (-0.1 \cdot 50\operatorname{sen}50t) = -2 \times 10^{-7}\operatorname{sen}50t\,\text{A}$; suman cero.
Unidades: $\tfrac{1}{RC}$ en $\text{s}^{-1}$ por una integral en mV·s da mV.
