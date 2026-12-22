*Planteo.*
Se pide diseñar un CDA de seis bits y usarlo para: a) hallar la palabra $[V_1 \ldots V_6]$ que da $\lvert V_o \rvert = 1.1875\,\text{V}$; b) calcular $\lvert V_o \rvert$ para la palabra 011011; c) hallar el máximo de $\lvert V_o \rvert$.
El esquema muestra el diseño elegido: un sumador inversor con $R_f = 10\,\text{k}\Omega$ y entradas de 10, 20, 40, 80, 160 y 320 kΩ, con bits de 0 o 1 V ($V_1$ es el más significativo).

*Ecuaciones.*
Con la entrada inversora como tierra virtual, cada bit aporta $-R_f/R_k$ veces su tensión:

$$
-V_o = \frac{10}{10}V_1 + \frac{10}{20}V_2 + \cdots + \frac{10}{320}V_6 = V_1 + \frac{V_2}{2} + \frac{V_3}{4} + \frac{V_4}{8} + \frac{V_5}{16} + \frac{V_6}{32}
$$

*Solución.*
a) $1.1875 = 1 + 0.125 + 0.0625 = 1 + 1/8 + 1/16$: se necesitan $V_1$, $V_4$ y $V_5$, la palabra 100110.

b) Con 011011:

$$
-V_o = \frac{1}{2} + \frac{1}{4} + \frac{1}{16} + \frac{1}{32} = 0.84375\,\text{V}
$$

c) El máximo corresponde a 111111:

$$
-V_o = 1 + \frac{1}{2} + \cdots + \frac{1}{32} = 2 - \frac{1}{32} = 1.96875\,\text{V}
$$

Con otra escala (otro $R_f$ o bits de otra tensión) cambian las palabras y los valores.

*Verificación.*
La palabra 100110, leída en binario, es el número 38, y 38/32 = 1.1875; 011011 es el 27, y 27/32 = 0.84375; 111111 es el 63, y 63/32 = 1.96875.
La netlist de la caja simula el sumador con las tres palabras y da los mismos valores.
