*Planteo.*
La fuente de 2 mA alimenta el resistor de 5 kΩ y, en paralelo con él, la rama del de 1 kΩ en serie con el de 4 kΩ; $V_o$ es la tensión del de 4 kΩ (terminal $+$ arriba).
En b) se conecta sobre el de 4 kΩ un voltímetro de 6 kΩ, que mide $V_o'$; en d), uno de 36 kΩ.
Se piden $V_o$, $V_o'$ y los errores porcentuales $|V_o - V_o'|/V_o \cdot 100$.

*Ecuaciones.*
Con la resistencia $R_4$ de la parte inferior derecha (4 kΩ sola, o 4 kΩ en paralelo con el medidor), el divisor de corriente da la corriente $i$ de la rama de la derecha:

$$
i = 2\,\text{mA} \cdot \frac{5}{5 + 1 + R_4},
\qquad
V_o = i\,R_4
\qquad (R_4 \text{ en k}\Omega)
$$

*Solución.*
a) Sin medidor, $i = 2 \cdot 5/10 = 1\,\text{mA}$ y $V_o = 1 \cdot 4 = 4\,\text{V}$.

b) Con 6 kΩ, $R_4 = 4 \parallel 6 = 2.4\,\text{k}\Omega$, $i = 2 \cdot 5/8.4 = 1.19048\,\text{mA}$ y $V_o' = 1.19048 \cdot 2.4 = 2.8571\,\text{V}$.

c) Error: $(4 - 2.8571)/4 \cdot 100 = 28.57\,\%$.

d) Con 36 kΩ, $R_4 = 4 \parallel 36 = 3.6\,\text{k}\Omega$, $i = 2 \cdot 5/9.6 = 1.04167\,\text{mA}$, la lectura es $1.04167 \cdot 3.6 = 3.75\,\text{V}$ y el error, $(4 - 3.75)/4 \cdot 100 = 6.25\,\%$.

*Verificación.*
Por el equivalente de Thevenin visto desde los terminales del medidor: la fuente de 2 mA con el de 5 kΩ equivale a 10 V en serie con 5 kΩ; con el de 1 kΩ suman 6 kΩ, y con el de 4 kΩ abajo resultan $V_\text{Th} = 10 \cdot 4/10 = 4\,\text{V}$ y $R_\text{Th} = 6 \parallel 4 = 2.4\,\text{k}\Omega$.
Un medidor de resistencia $R_M$ lee $4 R_M/(R_M + 2.4)$: con 6 kΩ, $24/8.4 = 2.8571\,\text{V}$, y con 36 kΩ, $144/38.4 = 3.75\,\text{V}$.
El error vale $R_\text{Th}/(R_M + R_\text{Th})$: $2.4/8.4 = 28.57\,\%$ y $2.4/38.4 = 6.25\,\%$.
