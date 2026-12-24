*Planteo.*
En la figura 10.134, el amplificador es un no inversor con 100 kΩ de la entrada inversora a la referencia y 1 MΩ hasta la salida: ganancia $1 + 1000/100 = 11$.
El resistor $R_o$ lleva la salida a la entrada no inversora, de la que bajan en paralelo el inductor de 10 µH, el capacitor de 2 nF y el resistor de 10 kΩ.
Se piden el valor de $R_o$ con el que ocurre la oscilación y la frecuencia de oscilación.
Errata del enunciado: pide el valor mínimo de Ro; 100 kΩ es el máximo para que oscile.

*Ecuaciones.*
Con $\mathbf{Z}_t$ el paralelo de $L$, $C$ y 10 kΩ, la red de realimentación es un divisor:

$$
\beta = \frac{\mathbf{Z}_t}{R_o + \mathbf{Z}_t},
\qquad
\frac{1}{\mathbf{Z}_t} = \frac{1}{10\,\text{k}} + j\left(\omega C - \frac{1}{\omega L}\right)
$$

La oscilación requiere $\beta$ real y $11\beta \ge 1$.

*Solución.*
b) $\mathbf{Z}_t$ es real, y vale 10 kΩ, cuando $\omega C = 1/\omega L$:

$$
\omega_0 = \frac{1}{\sqrt{LC}} = \frac{1}{\sqrt{10^{-5} \cdot 2 \times 10^{-9}}} = 7.07107 \times 10^6\,\text{rad/s},
\qquad
f_0 = 1.1254\,\text{MHz}
$$

a) En $\omega_0$:

$$
11\,\frac{10\,\text{k}}{R_o + 10\,\text{k}} \ge 1 \quad\Rightarrow\quad R_o \le 100\,\text{k}\Omega
$$

Igual que en el problema 10.91, el valor pedido como mínimo es el límite superior de $R_o$: con $R_o$ mayor la ganancia de lazo es menor que 1.

*Verificación.*
Fuera de $\omega_0$ el tanque deja de ser resistivo: a 1 MHz y a 1.25 MHz la fase de $\beta$ vale $88.1^\circ$ y $-87.9^\circ$, y la ganancia de lazo cae a 0.033 y 0.037; sólo en $f_0$ se cumplen las dos condiciones.
Con $R_o = 100\,\text{k}\Omega$, $11 \cdot 10/110 = 1$ exactamente.
La netlist de la caja barre la frecuencia de la red y mide $f_0$ donde la fase se anula.
