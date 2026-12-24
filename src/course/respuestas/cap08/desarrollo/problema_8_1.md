*Planteo.*
En la figura 8.62, la fuente de 12 V llega por la llave al nodo superior $a$, del que bajan dos ramas hasta la línea inferior: el resistor de 6 Ω en serie con el inductor de 2 H, con $i$ hacia abajo, y el resistor de 4 Ω en serie con el capacitor de 0.4 F, con $v$ ($+$ arriba).
La flecha de la llave se aleja del contacto: la llave se abre en $t = 0$.
Se piden $i$ y $v$ en $0^+$, sus derivadas en $0^+$ y sus valores finales.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor es un cortocircuito y el capacitor un circuito abierto: por el de 6 Ω circula $12/6$ y por el de 4 Ω no circula corriente, así que $v$ es la tensión de la fuente.
Al abrir la llave queda un lazo serie sin fuente: $i$ baja por el inductor y sube por el capacitor, de modo que

$$
C\,\frac{dv}{dt} = -i,
\qquad
v_a = 6i + L\,\frac{di}{dt} = v - 4i
\quad\Rightarrow\quad
L\,\frac{di}{dt} = v - 10i
$$

El lazo es un *RLC* en serie con $R = 10\,\Omega$, $L = 2\,\text{H}$ y $C = 0.4\,\text{F}$:

$$
\alpha = \frac{R}{2L} = 2.5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{0.8}} = 1.118034\,\text{rad/s}
$$

*Solución.*
a) La corriente del inductor y la tensión del capacitor no saltan:

$$
i(0^+) = 2\,\text{A},
\qquad
v(0^+) = 12\,\text{V}
$$

b) Con esos valores en las dos ecuaciones del lazo:

$$
\frac{di}{dt}(0^+) = \frac{12 - 10 \cdot 2}{2} = -4\,\text{A/s},
\qquad
\frac{dv}{dt}(0^+) = -\frac{2}{0.4} = -5\,\text{V/s}
$$

c) Sin fuente, la energía se disipa en los resistores: $i(\infty) = 0$ y $v(\infty) = 0$.

Como $\alpha > \omega_0$, la respuesta es sobreamortiguada, con raíces $s_{1,2} = -2.5 \pm \sqrt{6.25 - 1.25}$, es decir, $s_1 = -0.263932\,\text{s}^{-1}$ y $s_2 = -4.736068\,\text{s}^{-1}$.
Las constantes se obtienen de los valores y las derivadas en $0^+$:

$$
i(t) = 1.223607e^{-0.2639t} + 0.776393e^{-4.736t}\,\text{A},
\qquad
v(t) = 11.590170e^{-0.2639t} + 0.409830e^{-4.736t}\,\text{V}
$$

*Verificación.*
Balance de energía: al abrir, el inductor guarda $\tfrac{1}{2} \cdot 2 \cdot 2^2 = 4\,\text{J}$ y el capacitor $\tfrac{1}{2} \cdot 0.4 \cdot 12^2 = 28.8\,\text{J}$.
Los 10 Ω del lazo disipan $\int_0^\infty 10\,i^2\,dt = 10\left(\frac{A^2}{2|s_1|} + \frac{2AB}{|s_1| + |s_2|} + \frac{B^2}{2|s_2|}\right) = 32.8\,\text{J}$, con $A = 1.223607$ y $B = 0.776393$: la suma de las dos energías.
Además, $-C\,dv/dt$ término a término da $0.4 \cdot 11.590170 \cdot 0.263932 = 1.223607$ y $0.4 \cdot 0.409830 \cdot 4.736068 = 0.776393$, los coeficientes de $i$.
