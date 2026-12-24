*Planteo.*
En la figura 10.112, la fuente $v_s$ ($+$ arriba) llega por el capacitor $C$ a la entrada inversora del amplificador operacional, con el resistor $R$ de realimentación entre esa entrada y la salida; la entrada no inversora está en la referencia y $v_o$ se toma en la salida.
Se pide la ganancia $\mathbf{V}_o/\mathbf{V}_s$ y $v_o(t)$ para $v_s = V_m\sin\omega t$ con $\omega = 1/RC$.

*Ecuaciones.*
Con el amplificador ideal, la entrada inversora es una tierra virtual y no toma corriente: la corriente del capacitor pasa entera por $R$.

$$
\frac{\mathbf{V}_s - 0}{1/(j\omega C)} = \frac{0 - \mathbf{V}_o}{R}
\quad\Rightarrow\quad
\frac{\mathbf{V}_o}{\mathbf{V}_s} = -\frac{R}{1/(j\omega C)} = -j\omega RC
$$

*Solución.*
Con referencia coseno, $V_m\sin\omega t$ tiene el fasor $\mathbf{V}_s = V_m\angle -90^\circ$, y con $\omega RC = 1$ la ganancia es $-j = 1\angle -90^\circ$:

$$
\mathbf{V}_o = 1\angle -90^\circ \cdot V_m\angle -90^\circ = V_m\angle -180^\circ = V_m\angle 180^\circ
$$

$$
v_o(t) = V_m\cos(\omega t + 180^\circ) = -V_m\cos\omega t
$$

*Verificación.*
En el dominio del tiempo el circuito es un derivador: la corriente del capacitor es $C\,dv_s/dt$ y $v_o = -RC\,dv_s/dt$.
Con $v_s = V_m\sin\omega t$, $v_o = -RC\,\omega V_m\cos\omega t = -V_m\cos\omega t$ cuando $\omega RC = 1$, el mismo resultado.
El módulo de la ganancia, $\omega RC$, crece con la frecuencia, como corresponde a un derivador.
