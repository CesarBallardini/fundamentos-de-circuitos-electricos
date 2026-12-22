*Planteo.*
En el esquema, el reactor de 100 mH y el resistor de 2 kΩ están en paralelo entre los terminales $a$ y $b$; la corriente del reactor es $i_L = 50e^{-400t}\,\text{mA}$, hacia abajo, y $v_L$ y $v_R$ tienen el $+$ en $a$.
Se piden a) $v_L$, b) $v_R$, c) si $v_R + v_L = 0$ y d) la energía del reactor en $t = 0$.

*Ecuaciones.*
Con la convención pasiva, la tensión del reactor es

$$
v_L = L\,\frac{di_L}{dt}
$$

Los dos elementos están entre los mismos nodos y con la misma referencia, así que $v_R = v_L$; la energía es $w = \tfrac{1}{2}Li_L^2$.

*Solución.*
a) Con $di_L/dt = 50 \cdot (-400)\,e^{-400t} = -20\,000\,e^{-400t}\,\text{mA/s} = -20e^{-400t}\,\text{A/s}$,

$$
v_L = 0.1 \cdot (-20)\,e^{-400t} = -2e^{-400t}\,\text{V}
$$

b) $v_R = v_L = -2e^{-400t}\,\text{V}$; el resistor lleva $v_R/2\,\text{k}\Omega = -1e^{-400t}\,\text{mA}$, de $a$ hacia $b$.

c) No: $v_R + v_L = -4e^{-400t}\,\text{V}$.
Lo que se anula es $v_L - v_R$, la suma de tensiones en el lazo que forman los dos elementos (LTK).

d)

$$
w(0) = \tfrac{1}{2} \cdot 0.1 \cdot 0.050^2 = 125 \times 10^{-6}\,\text{J} = 125\,\mu\text{J}
$$

*Verificación.*
La energía vale $w(t) = 125e^{-800t}\,\mu\text{J}$, y su derivada, $-0.1e^{-800t}\,\text{W}$, coincide con la potencia que absorbe el reactor, $v_Li_L = (-2)(0.05)\,e^{-800t} = -0.1e^{-800t}\,\text{W}$.
Las corrientes del par, $50e^{-400t}$ y $-1e^{-400t}\,\text{mA}$, no suman cero: el par no es un lazo aislado y algún otro elemento conectado a $a$ y $b$ entrega la diferencia, $49e^{-400t}\,\text{mA}$; el problema sólo pide tensiones.
