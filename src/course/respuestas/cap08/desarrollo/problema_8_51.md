*Planteo.*
En la figura 8.98, la fuente $i_o$ (flecha hacia arriba) y el resistor $R$ están en paralelo a la izquierda, entre el nodo $p$ y la línea inferior; la llave une $p$ con el nodo $q$, del que bajan el inductor $L$ y el capacitor $C$ (tensión $v$, $+$ arriba).
La flecha de la llave se aleja del contacto: la llave se abre en $t = 0$.
Se pide $v(t)$ para $t > 0$, en función de $i_o$, $L$ y $C$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor pone $q$ y $p$ en la referencia: $v = 0$, el resistor queda en cortocircuito y toda la corriente de la fuente baja por el inductor:

$$
v(0^-) = 0,
\qquad
i_L(0^-) = i_o
$$

Para $t > 0$ el resistor queda sólo con la fuente, y el inductor y el capacitor forman un lazo *LC* sin pérdidas:

$$
C\,\frac{dv}{dt} = -i_L,
\qquad
v = L\,\frac{di_L}{dt}
\quad\Rightarrow\quad
\frac{d^2v}{dt^2} + \frac{v}{LC} = 0
$$

*Solución.*
La ecuación característica es $s^2 + 1/(LC) = 0$: $\alpha = 0$ y $\omega_0 = 1/\sqrt{LC}$, una respuesta no amortiguada.
Valores iniciales: $v(0^+) = 0$ y $dv/dt(0^+) = -i_o/C$; entonces $v = B\sin\omega_0 t$ con $B\omega_0 = -i_o/C$:

$$
B = -\frac{i_o}{C\omega_0} = -i_o\sqrt{\frac{L}{C}},
\qquad
v(t) = -i_o\sqrt{\frac{L}{C}}\,\sin\frac{t}{\sqrt{LC}}\,\text{V}, \quad t > 0
$$

*Verificación.*
Balance de energía: el inductor guarda $\tfrac{1}{2}Li_o^2$ al abrir, y cuando la corriente pasa por cero el capacitor tiene $\tfrac{1}{2}CV_m^2$ con $V_m = i_o\sqrt{L/C}$, es decir, $\tfrac{1}{2}Li_o^2$: la energía oscila sin pérdidas.
Unidades: $\sqrt{L/C}$ se mide en ohms, así que $i_o\sqrt{L/C}$ es una tensión.
Con los valores de la prueba de la solución (datos supuestos: $i_o = 1\,\text{A}$, $L = 0.5\,\text{H}$, $C = 0.125\,\text{F}$), $v = -2\sin 4t\,\text{V}$, que la prueba compara con una simulación.
