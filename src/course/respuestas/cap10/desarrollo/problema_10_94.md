*Planteo.*
Se pide diseñar un oscilador de Colpitts de 50 kHz con el circuito del problema 10.93 (figura 10.135): un inversor de ganancia $-R_f/R_i$ con la red $C_1$, $L$, $C_2$ entre su salida y el nodo $X$, del que $R_i$ vuelve a la entrada inversora.
El diseño tiene que cumplir tres condiciones: $f_o = 1/(2\pi\sqrt{LC_T}) = 50\,\text{kHz}$, $R_i \gg X_{C_2}$ y $R_f/R_i \ge C_2/C_1$ para que la oscilación arranque.

*Ecuaciones.*
Se eligen los capacitores y se despeja el inductor:

$$
C_1 = C_2 = 20\,\text{nF}
\quad\Rightarrow\quad
C_T = \frac{C_1C_2}{C_1 + C_2} = 10\,\text{nF},
\qquad
L = \frac{1}{(2\pi f_o)^2 C_T}
$$

*Solución.*

$$
L = \frac{1}{(2\pi \cdot 5 \times 10^4)^2 \cdot 10^{-8}} = 1.01321\,\text{mH}
$$

La reactancia de $C_2$ a 50 kHz es $1/(2\pi \cdot 5 \times 10^4 \cdot 2 \times 10^{-8}) = 159.155\,\Omega$; con $R_i = 100\,\text{k}\Omega$ se cumple $R_i \gg X_{C_2}$.
Con $R_f = 120\,\text{k}\Omega$, $R_f/R_i = 1.2 > C_2/C_1 = 1$, y la ganancia de lazo en $f_o$ es 1.2: la oscilación arranca y crece hasta que la no linealidad del amplificador la limita.
Diseño: $C_1 = C_2 = 20\,\text{nF}$, $L = 1.01321\,\text{mH}$, $R_i = 100\,\text{k}\Omega$, $R_f = 120\,\text{k}\Omega$.
Es un diseño posible entre muchos: sirve cualquier terna con $LC_T = 1/(2\pi \cdot 50\,\text{kHz})^2$.

*Verificación.*
Con los valores elegidos, $1/(2\pi\sqrt{1.01321 \times 10^{-3} \cdot 10^{-8}}) = 50\,\text{kHz}$.
La netlist de la caja simula la red de realimentación con una resistencia de salida del amplificador de 1 kΩ (datos supuestos; con salida ideal $C_1$ no influye) y sin $R_i$, por la hipótesis $R_i \gg X_{C_2}$; mide la frecuencia donde $\mathbf{V}_X$ es real, con desfase de $180^\circ$, y da 50 kHz.
Con esa misma resistencia de salida, si se incluye $R_i = 100\,\text{k}\Omega$ hacia la tierra virtual, la frecuencia sube a 50.0063 kHz: la carga desplaza $f_o$ un 0.013 %.
