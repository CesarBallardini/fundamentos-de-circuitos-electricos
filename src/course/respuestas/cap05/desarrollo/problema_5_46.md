*Planteo.*
Se pide un circuito de sólo dos amplificadores operacionales que realice $-v_o = \dfrac{v_1 - v_2}{3} + \dfrac{v_3}{2}$.
El esquema muestra el diseño elegido: la etapa 1 invierte $v_2$ y la etapa 2 es un sumador inversor de $v_1$, de la salida $v_a$ de la etapa 1 y de $v_3$.
En las dos etapas la entrada no inversora va a tierra, y la inversora ($n_1$, $n_2$) es una tierra virtual.

*Ecuaciones.*
Etapa 1, un inversor con 10 kΩ de entrada y 10 kΩ de realimentación:

$$
v_a = -\frac{10}{10}\,v_2 = -v_2
$$

Etapa 2, un sumador inversor con $R_f = 10\,\text{k}\Omega$, donde $R_1$, $R_a$ y $R_3$ son los resistores por los que llegan $v_1$, $v_a$ y $v_3$:

$$
v_o = -R_f\left(\frac{v_1}{R_{1}} + \frac{v_a}{R_{a}} + \frac{v_3}{R_{3}}\right)
$$

*Solución.*
Los coeficientes pedidos son $1/3$ para $v_1$ y para $v_a = -v_2$, y $1/2$ para $v_3$: con $R_f = 10\,\text{k}\Omega$, $R_1 = R_a = 30\,\text{k}\Omega$ y $R_3 = 20\,\text{k}\Omega$:

$$
v_o = -\left(\frac{v_1}{3} + \frac{-v_2}{3} + \frac{v_3}{2}\right)
\quad\Rightarrow\quad
-v_o = \frac{v_1 - v_2}{3} + \frac{v_3}{2}
$$

Es un diseño posible; hay otros con los mismos cocientes.

*Verificación.*
Con $v_1 = 1$, $v_2 = 2$ y $v_3 = 3\,\text{V}$, la expresión pedida da $-v_o = -1/3 + 1.5 = 1.166667\,\text{V}$.
El análisis nodal del circuito de dos amplificadores da $v_a = -2\,\text{V}$ y $v_o = -1.166667\,\text{V}$, el mismo resultado.
