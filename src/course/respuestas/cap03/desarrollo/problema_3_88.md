*Planteo.*
Se toma la línea inferior como referencia.
En la entrada, $v_s$ ($+$ arriba) y el resistor de 200 Ω llegan al nodo $A$, del que baja el resistor de 100 Ω; de $A$ sale el resistor de 2 kΩ, por el que circula $I_o$ hacia el terminal $+$ de la fuente dependiente $v_o/1000$, que tiene el $-$ en tierra.
En la salida, la fuente dependiente $40I_o$ saca corriente del nodo de salida hacia tierra, y el resistor de 10 kΩ, sobre el que se mide $v_o$, está en paralelo con ella.
Como el circuito es lineal y $v_s$ es su única fuente independiente, la ganancia $v_o/v_s$ es una constante.

*Ecuaciones.*
La corriente de $40I_o$ sólo puede volver por el resistor de 10 kΩ, desde tierra; en la entrada, LCK en $A$ y la corriente del resistor de 2 kΩ:

$$
v_o = -40\, I_o \cdot 10\,\text{k}\Omega = -4 \times 10^{5}\, I_o,
\qquad
\frac{v_A - v_s}{200} + \frac{v_A}{100} + I_o = 0,
\qquad
I_o = \frac{v_A - v_o/1000}{2000}
$$

*Solución.*
Con $v_o/1000 = -400\, I_o$, la última ecuación da $2000\, I_o = v_A + 400\, I_o$, es decir $I_o = v_A/1600$: la fuente dependiente hace que el resistor de 2 kΩ se comporte como uno de 1.6 kΩ a tierra.
La LCK en $A$, multiplicada por 1600, queda $8(v_A - v_s) + 16 v_A + v_A = 0$, así que $v_A = 0.32\, v_s$ e $I_o = 2 \times 10^{-4}\, v_s$.
Entonces $v_o = -4 \times 10^{5} \cdot 2 \times 10^{-4}\, v_s$ y

$$
\frac{v_o}{v_s} = -80
$$

*Verificación.*
Con $v_s = 1\,\text{V}$: $v_A = 0.32\,\text{V}$, $v_o = -80\,\text{V}$ y la fuente $v_o/1000$ vale $-0.08\,\text{V}$.
Por el resistor de 2 kΩ circulan $(0.32 + 0.08)/2000 = 0.2\,\text{mA}$, que es $I_o$; la LCK en $A$ se cumple: llegan $(1 - 0.32)/200 = 3.4\,\text{mA}$ y salen $0.32/100 + 0.2 = 3.4\,\text{mA}$.
En la salida, la fuente saca $40 \cdot 0.2 = 8\,\text{mA}$ y por el resistor de 10 kΩ suben 8 mA: $v_o = -10\,\text{k}\Omega \cdot 8\,\text{mA} = -80\,\text{V}$.
