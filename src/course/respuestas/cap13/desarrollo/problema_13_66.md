*Planteo.*
Un autotransformador ideal elevador 1:4 tiene una fuente de 420 V en el primario, la parte común del devanado, y una carga de 120 Ω en el secundario, el devanado completo (esquema propio).
Se pide la corriente del primario.

*Ecuaciones.*
La relación 1:4 se lee como la de tensiones $V_1 : V_2$: el devanado completo tiene cuatro veces las vueltas de la parte común, y la parte serie, tres veces.
Como en todo transformador ideal, la tensión sigue a las vueltas y no hay pérdidas:

$$
V_2 = 4V_1,
\qquad
I_2 = \frac{V_2}{120},
\qquad
V_1 I_1 = V_2 I_2 \;\Rightarrow\; I_1 = 4I_2
$$

*Solución.*

$$
V_2 = 4 \cdot 420 = 1680\,\text{V},
\qquad
I_2 = \frac{1680}{120} = 14\,\text{A},
\qquad
I_1 = 4 \cdot 14 = 56\,\text{A}
$$

*Verificación.*
Balance: $420 \cdot 56 = 1680 \cdot 14 = 14^2 \cdot 120 = 23\,520\,\text{W}$ (con valores eficaces).
Fuerza magnetomotriz: por la toma entran 56 A y salen 14 A hacia la parte serie, así que la parte común lleva $56 - 14 = 42\,\text{A}$; con $N$ vueltas en la parte común y $3N$ en la serie, $42N = 14 \cdot 3N$, como exige el núcleo ideal.
La netlist de la caja modela el autotransformador con un ideal entre la parte común y la parte serie y da las mismas corrientes.
