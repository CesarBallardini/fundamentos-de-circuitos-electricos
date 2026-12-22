*Planteo.*
La red lineal de la figura 4.142 se representa entre $a$ y $b$ por su equivalente de Thevenin; con una carga $R$, la tensión medida es la del divisor $V_{ab} = V_{Th}\,R/(R + R_{Th})$.
Las dos mediciones son 6 V con 10 kΩ y 12 V con 30 kΩ; las resistencias van en kΩ y las corrientes en mA.

*Ecuaciones.*
El divisor se escribe como $V_{Th} - (V_{ab}/R)\,R_{Th} = V_{ab}$, lineal en $V_{Th}$ y $R_{Th}$:

$$
V_{Th} - 0.6\,R_{Th} = 6,
\qquad
V_{Th} - 0.4\,R_{Th} = 12
$$

donde 0.6 mA y 0.4 mA son las corrientes de cada medición.

*Solución.*
a) Restando, $0.2\,R_{Th} = 6$:

$$
R_{Th} = 30\,\text{k}\Omega,
\qquad
V_{Th} = 6 + 0.6 \cdot 30 = 24\,\text{V}
$$

b) Con 20 kΩ,

$$
V_{ab} = 24\,\frac{20}{20 + 30} = 9.6\,\text{V}
$$

*Verificación.*
El equivalente reproduce las dos mediciones: $24 \cdot 10/40 = 6\,\text{V}$ y $24 \cdot 30/60 = 12\,\text{V}$.
La netlist de la caja simula las tres cargas sobre el equivalente y da 6 V, 12 V y 9.6 V.
