*Planteo.*
Errata del enunciado: la tabla da 8 V para R = 2 Ω con 1.5 A; se toman 3 V (V = iR) y se usan las filas de 8 Ω y 14 Ω.
La caja negra se representa por su equivalente de Thevenin; el voltímetro ideal mide la tensión $V$ en sus terminales y el amperímetro ideal la corriente $i$ que entrega al resistor variable $R$, así que $V = V_{Th} - R_{Th}\,i$.

*Ecuaciones.*
Con las filas de 8 Ω (8 V, 1 A) y de 14 Ω (10.5 V, 0.75 A):

$$
8 = V_{Th} - R_{Th} \cdot 1,
\qquad
10.5 = V_{Th} - R_{Th} \cdot 0.75
$$

Luego, $i = V_{Th}/(R_{Th} + R)$ y la potencia máxima, con $R = R_{Th}$, es $V_{Th}^2/(4R_{Th})$.

*Solución.*
Restando, $2.5 = 0.25\,R_{Th}$:

$$
R_{Th} = 10\,\Omega,
\qquad
V_{Th} = 18\,\text{V}
$$

a) $i = 18/(10 + 4) = 1.28571\,\text{A}$.
b) $p_{\text{máx}} = 18^2/(4 \cdot 10) = 8.1\,\text{W}$.

*Verificación.*
La fila de 2 Ω, no usada en el cálculo, da con el equivalente $i = 18/12 = 1.5\,\text{A}$, la corriente de la tabla, con $V = 2 \cdot 1.5 = 3\,\text{V}$.
La netlist de la caja simula el equivalente con 4 Ω y con $R = R_{Th}$ y da 1.28571 A y 8.1 W.
