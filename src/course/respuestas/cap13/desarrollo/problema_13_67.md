*Planteo.*
Un autotransformador reductor con toma al 40 % se alimenta con 400 V a 60 Hz sobre el devanado completo y entrega, desde la toma, 5 kVA con factor de potencia 1 a una carga (esquema propio).
Se piden a) la tensión del secundario, b) la corriente del secundario y c) la del primario.

*Ecuaciones.*
La toma abarca el 40 % de las vueltas, la parte común; la tensión sigue a las vueltas y el autotransformador ideal no tiene pérdidas:

$$
V_2 = 0.4\,V_1,
\qquad
I_2 = \frac{S}{V_2},
\qquad
I_1 = \frac{S}{V_1}
$$

*Solución.*
a)

$$
V_2 = 0.4 \cdot 400 = 160\,\text{V}
$$

b)

$$
I_2 = \frac{5000}{160} = 31.25\,\text{A}
$$

c)

$$
I_1 = \frac{5000}{400} = 12.5\,\text{A}
$$

Todos los valores son eficaces; la frecuencia no interviene.

*Verificación.*
Fuerza magnetomotriz: la parte serie (60 % de las vueltas) lleva $I_1 = 12.5\,\text{A}$ y la parte común (40 %) la diferencia $I_2 - I_1 = 18.75\,\text{A}$; $0.6 \cdot 12.5 = 0.4 \cdot 18.75 = 7.5$, de modo que los amperios-vuelta se compensan.
La carga equivale a $R = 160^2/5000 = 5.12\,\Omega$; reflejada al lado de 400 V es $5.12/0.4^2 = 32\,\Omega$, y $400/32 = 12.5\,\text{A}$, la misma $I_1$.
La netlist de la caja simula el autotransformador con esa carga y da las mismas tensión y corrientes.
