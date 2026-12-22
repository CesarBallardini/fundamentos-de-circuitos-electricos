*Planteo.*
Se pide un circuito que realice $v_o = 12v_s - 10$ con dos amplificadores operacionales, una batería de 6 V y resistores.
El esquema muestra el diseño elegido: la etapa 1 es un inversor de $v_s$, y la etapa 2, un sumador inversor de la salida $v_a$ de la etapa 1 y de la batería, que aporta el término constante.
En las dos etapas la entrada no inversora va a tierra y la inversora ($n_1$, $n_2$) es una tierra virtual; los amplificadores son ideales.

*Ecuaciones.*
Etapa 1, con 10 kΩ de entrada y 120 kΩ de realimentación:

$$
v_a = -\frac{120}{10}\,v_s = -12v_s
$$

Etapa 2, con $R_f = 10\,\text{k}\Omega$, $v_a$ por 10 kΩ y la batería por $R_b$:

$$
v_o = -10\left(\frac{v_a}{10} + \frac{6}{R_b}\right) = -v_a - \frac{60}{R_b}
$$

*Solución.*
El término constante pide $60/R_b = 10$, es decir $R_b = 6\,\text{k}\Omega$, con el + de la batería hacia el resistor:

$$
v_o = 12v_s - 10
$$

Es un diseño posible; hay otros con los mismos cocientes.

*Verificación.*
Con $v_s = 1.5\,\text{V}$ se espera $v_o = 18 - 10 = 8\,\text{V}$.
En el circuito, $v_a = -18\,\text{V}$; a $n_2$ llegan $-18/10 + 6/6 = -0.8\,\text{mA}$, que en 10 kΩ dan $v_o = 8\,\text{V}$.
La prueba de la respuesta simula el circuito en ngspice con $v_s = 1.5\,\text{V}$ y obtiene 8 V.
