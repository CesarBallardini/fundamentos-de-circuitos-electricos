*Planteo.*
Se pide un circuito con amplificadores operacionales que realice $v_o = 2v_1 + 4v_2 - 5v_3 - v_4$, con todos los resistores entre 5 Ω y 100 Ω.
El esquema muestra el diseño elegido, de dos sumadores inversores: la etapa 1 suma $v_1$ y $v_2$, y la etapa 2 suma la salida $v_a$ de la etapa 1, $v_3$ y $v_4$.
En las dos etapas la entrada no inversora va a tierra y la inversora ($n_1$, $n_2$) es una tierra virtual; los amplificadores son ideales.

*Ecuaciones.*
En un sumador inversor cada entrada aporta $-R_f/R_k$ veces su tensión.
Etapa 1, con $R_f = 40\,\Omega$, $v_1$ por 20 Ω y $v_2$ por 10 Ω:

$$
v_a = -40\left(\frac{v_1}{20} + \frac{v_2}{10}\right) = -(2v_1 + 4v_2)
$$

Etapa 2, con $R_f = 50\,\Omega$, $v_a$ por 50 Ω, $v_3$ por 10 Ω y $v_4$ por 50 Ω:

$$
v_o = -50\left(\frac{v_a}{50} + \frac{v_3}{10} + \frac{v_4}{50}\right) = -(v_a + 5v_3 + v_4)
$$

*Solución.*
Al reemplazar $v_a$:

$$
v_o = 2v_1 + 4v_2 - 5v_3 - v_4
$$

Los términos positivos pasan por dos inversiones y los negativos por una sola; los seis resistores, de 10 Ω a 50 Ω, están dentro del rango pedido.
Es un diseño posible; hay otros con los mismos cocientes.

*Verificación.*
Con $v_1 = 1$, $v_2 = 2$, $v_3 = 3$ y $v_4 = 4\,\text{V}$, la expresión pedida da $2 + 8 - 15 - 4 = -9\,\text{V}$.
En el circuito, $v_a = -(2 + 8) = -10\,\text{V}$; a $n_2$ llegan $-10/50 + 3/10 + 4/50 = 0.18\,\text{A}$, que en 50 Ω dan $v_o = -9\,\text{V}$.
La prueba de la respuesta simula el circuito en ngspice con esas entradas y obtiene −9 V.
