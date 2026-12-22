*Planteo.*
La red lineal se representa entre $a$ y $b$ por su equivalente de Thevenin, y el voltímetro es una resistencia $R_m$ conectada a esos terminales, sobre la que lee $v = V_{Th}\,R_m/(R_m + R_{Th})$.
Con una sensibilidad de 20 kΩ/V, la resistencia del voltímetro es la sensibilidad por el fondo de escala: 200 kΩ en la escala de 10 V y 1 MΩ en la de 50 V.
Las resistencias van en kΩ y las corrientes en mA.

*Ecuaciones.*
El divisor se escribe como $V_{Th} - (v/R_m)\,R_{Th} = v$, lineal en $V_{Th}$ y $R_{Th}$; las corrientes del voltímetro son $4/200 = 0.02\,\text{mA}$ y $5/1000 = 0.005\,\text{mA}$:

$$
V_{Th} - 0.02\,R_{Th} = 4,
\qquad
V_{Th} - 0.005\,R_{Th} = 5
$$

*Solución.*
Restando, $0.015\,R_{Th} = 1$:

$$
R_{Th} = 66.6667\,\text{k}\Omega,
\qquad
V_{Th} = 4 + 0.02 \cdot 66.6667 = 5.33333\,\text{V}
$$

*Verificación.*
El equivalente reproduce las dos lecturas: $5.33333 \cdot 200/266.667 = 4\,\text{V}$ y $5.33333 \cdot 1000/1066.667 = 5\,\text{V}$.
Como la red carga al instrumento, la lectura se acerca a $V_{Th}$ cuanto mayor es $R_m$: con la escala de 50 V la diferencia es $0.333\,\text{V}$, y con la de 10 V, $1.333\,\text{V}$.
