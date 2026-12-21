*Planteo.*
Con la línea inferior como referencia, se llama $L$ al nodo izquierdo, $M$ al central y $R$ al derecho.
El resistor de 1 Ω une $L$ con $R$ por arriba; la fuente de 4 A lleva corriente de $L$ a $M$ y la fuente dependiente $2I_o$, de $M$ a $R$.
A tierra bajan el resistor de 8 Ω desde $L$ (con $I_o$ hacia abajo), el de 2 Ω desde $M$ y el de 4 Ω desde $R$.
La variable de control es $I_o = v_L/8$.

*Ecuaciones.*
LCK en los tres nodos, con las corrientes de los resistores que salen y las de las fuentes según su flecha:

$$
\begin{aligned}
\text{nodo } L\text{:}\quad & \frac{v_L}{8} + \frac{v_L - v_R}{1} + 4 = 0 \\
\text{nodo } M\text{:}\quad & \frac{v_M}{2} = 4 - 2I_o \\
\text{nodo } R\text{:}\quad & \frac{v_R}{4} + \frac{v_R - v_L}{1} = 2I_o = \frac{v_L}{4}
\end{aligned}
$$

*Solución.*
El nodo $R$ da $1.25\,v_R = 1.25\,v_L$, es decir $v_R = v_L$: el resistor de 1 Ω no lleva corriente.
Con eso el nodo $L$ queda $v_L/8 = -4$, así que $v_L = v_R = -32\,\text{V}$ y

$$
I_o = \frac{v_L}{8} = -4\,\text{A}
$$

El nodo $M$ no interviene en $I_o$; para completar, $v_M = 2(4 - 2I_o) = 2 \cdot 12 = 24\,\text{V}$.

*Verificación.*
Balance de potencia.
La fuente de 4 A lleva su corriente de $-32\,\text{V}$ a $24\,\text{V}$ y entrega $4 \cdot 56 = 224\,\text{W}$; la dependiente vale $2I_o = -8\,\text{A}$, es decir, lleva 8 A de $R$ a $M$, también de $-32\,\text{V}$ a $24\,\text{V}$, y entrega $8 \cdot 56 = 448\,\text{W}$.
Los resistores absorben $32^2/8 + 24^2/2 + 32^2/4 = 128 + 288 + 256 = 672\,\text{W}$, igual a $224 + 448$.
