*Planteo.*
En la figura 8.108, la fuente $v_s$ alimenta por el resistor $R$ la entrada inversora del amplificador operacional; el capacitor $C$ une esa entrada con la salida, y la entrada no inversora va a tierra.
La salida $v_o$ alimenta el inductor $L$, recorrido hacia abajo por la corriente $i$.
Se pide la ecuación diferencial de $i(t)$.

*Ecuaciones.*
El amplificador ideal mantiene la entrada inversora en 0 V y no toma corriente: la corriente $v_s/R$ del resistor recorre el capacitor, de la entrada hacia la salida.
Es un integrador inversor:

$$
\frac{v_s}{R} = C\,\frac{d(0 - v_o)}{dt}
\quad\Rightarrow\quad
\frac{dv_o}{dt} = -\frac{v_s}{RC}
$$

El inductor está entre la salida y la referencia, así que $v_o = L\,di/dt$; la salida ideal da la corriente que el inductor pida sin cambiar su tensión.

*Solución.*
Derivando $v_o = L\,di/dt$ y reemplazando $dv_o/dt$:

$$
L\,\frac{d^2i}{dt^2} = -\frac{v_s}{RC}
\quad\Rightarrow\quad
\frac{d^2i}{dt^2} = -\frac{v_s}{RLC}
$$

Es una ecuación de segundo orden sin términos en $di/dt$ ni en $i$: la corriente es la doble integral de $v_s$, escalada por $-1/(RLC)$.

*Verificación.*
Unidades: $RLC$ se mide en $\Omega \cdot (\Omega\,\text{s}) \cdot (\text{s}/\Omega) = \Omega\,\text{s}^2$, así que $v_s/(RLC)$ se mide en $\text{A/s}^2$, como $d^2i/dt^2$.
Caso de prueba: con $v_s = u(t)$ V, $R = 1\,\text{k}\Omega$, $C = 1\,\text{mF}$, $L = 1\,\text{H}$ (datos supuestos) y todo en reposo, la ecuación da $i = -t^2/2\,\text{A}$; la prueba de la solución simula ese circuito y compara la corriente con esos valores, $-0.125\,\text{A}$ en $t = 0.5\,\text{s}$ y $-0.5\,\text{A}$ en $t = 1\,\text{s}$.
