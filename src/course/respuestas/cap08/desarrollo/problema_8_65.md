*Planteo.*
En la figura 8.110 hay dos integradores inversores en lazo, con las entradas no inversoras a tierra.
El primero recibe $v_o$ por el resistor $R$ de arriba en su entrada inversora, con el capacitor $C$ (tensión $v_1$, $+$ del lado de la entrada) hasta su salida; el segundo recibe esa salida por el otro resistor $R$, con el capacitor $C$ (tensión $v_2$, $+$ del lado de la entrada) hasta su salida, que es $v_o$.
Se pide la ecuación diferencial y, con $R = 100\,\text{k}\Omega$, $C = 1\,\mu\text{F}$, $v_1(0^+) = 2\,\text{V}$ y $v_2(0^+) = 0$, $v_o$ para $t > 0$.

*Ecuaciones.*
Cada entrada inversora está en 0 V, así que la salida del primero es $-v_1$ y la del segundo, $v_o = -v_2$.
La corriente de cada resistor recorre su capacitor:

$$
\frac{v_o}{R} = C\,\frac{dv_1}{dt},
\qquad
\frac{-v_1}{R} = C\,\frac{dv_2}{dt} = -C\,\frac{dv_o}{dt}
$$

De la segunda, $dv_o/dt = v_1/(RC)$; derivándola y usando la primera:

$$
\frac{d^2v_o}{dt^2} - \frac{v_o}{R^2C^2} = 0,
\qquad
RC = 10^5 \cdot 10^{-6} = 0.1\,\text{s}
\quad\Rightarrow\quad
\frac{d^2v_o}{dt^2} - 100v_o = 0
$$

*Solución.*
La ecuación característica $s^2 - 100 = 0$ tiene raíces reales de signo opuesto, $s = \pm 10\,\text{s}^{-1}$: el circuito es inestable.
Valores iniciales: $v_o(0^+) = -v_2(0^+) = 0$ y $dv_o/dt(0^+) = v_1(0^+)/(RC) = 2/0.1 = 20\,\text{V/s}$.
La respuesta forzada es nula (no hay fuente): $v_o = 0$ es un equilibrio, pero la respuesta no tiende a él porque una raíz es positiva, de modo que no hay valor final.

$$
v_o = Ae^{10t} + Be^{-10t},
\qquad
A + B = 0,
\qquad
10A - 10B = 20
\quad\Rightarrow\quad
A = 1,
\quad
B = -1
$$

$$
v_o(t) = e^{10t} - e^{-10t}\,\text{V} = 2\sinh 10t\,\text{V}, \quad t > 0
$$

Las dos inversiones del lazo dan realimentación positiva: $v_o$ crece sin límite, y en un amplificador real hasta saturarse.

*Verificación.*
La derivada segunda de $2\sinh 10t$ es $200\sinh 10t = 100v_o$, y $v_1 = RC\,dv_o/dt = 2\cosh 10t$ vale 2 V en $t = 0$.
La simulación de la netlist de la caja, con fuentes de ganancia $10^6$ como amplificadores, da $v_o(1\,\text{ms})/1\,\text{ms} = 20.0003\,\text{V/s}$ (la expresión da $2\sinh 0.01/10^{-3} = 20.000333$) y $v_o(0.3\,\text{s}) = 20.0356\,\text{V}$, contra $2\sinh 3 = 20.035750\,\text{V}$.
