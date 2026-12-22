*Planteo.*
Se pide un restador hecho con dos amplificadores operacionales, $v_o = v_1 - v_2$.
El esquema muestra el diseño elegido: la etapa 1 invierte $v_1$ y la etapa 2 es un sumador inversor de $v_2$ y de la salida $v_a$ de la etapa 1.
En las dos etapas la entrada no inversora va a tierra y la inversora ($n_1$, $n_2$) es una tierra virtual.

*Ecuaciones.*
Etapa 1, un inversor con 10 kΩ de entrada y 10 kΩ de realimentación:

$$
v_a = -\frac{10}{10}\,v_1 = -v_1
$$

Etapa 2, un sumador inversor con las dos entradas por 10 kΩ y $R_f = 10\,\text{k}\Omega$:

$$
v_o = -10\,\text{k}\Omega\left(\frac{v_2}{10\,\text{k}\Omega} + \frac{v_a}{10\,\text{k}\Omega}\right) = -(v_2 + v_a)
$$

*Solución.*
Con $v_a = -v_1$:

$$
v_o = -(v_2 - v_1) = v_1 - v_2
$$

Es un diseño posible; cualquier valor común de los cinco resistores da el mismo resultado.

*Verificación.*
Con $v_1 = 5\,\text{V}$ y $v_2 = 2\,\text{V}$: la etapa 1 da $v_a = -5\,\text{V}$; en $n_2$ llegan $2/10 - 5/10 = -0.3\,\text{mA}$, que en 10 kΩ dan $v_o = 3\,\text{V} = 5 - 2$.
La prueba de la respuesta simula el circuito en ngspice con $v_1 = 1.7\,\text{V}$ y $v_2 = 1\,\text{V}$ y obtiene $v_o = 0.7\,\text{V}$.
