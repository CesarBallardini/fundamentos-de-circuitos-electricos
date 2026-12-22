*Planteo.*
La fuente $V_s = 40\,\text{V}$ alimenta en serie $R_s = 10\,\text{k}\Omega$, $R_1 = 20\,\text{k}\Omega$ y $R_2$; $V_o$ es la tensión de $R_2$ (terminal $+$ arriba).
El voltímetro se modela como un medidor ideal en paralelo con 100 kΩ, que al conectarse queda en paralelo con $R_2$.
Se pide $V_o$ con y sin el voltímetro para $R_2 = 1$, 10 y 100 kΩ.

*Ecuaciones.*
$R_s$ y $R_1$ suman 30 kΩ; el divisor de tensión da, sin el medidor y con él,

$$
V_o = 40 \cdot \frac{R_2}{30 + R_2},
\qquad
V_o' = 40 \cdot \frac{R_2'}{30 + R_2'},
\qquad
R_2' = R_2 \parallel 100
\qquad (\text{en k}\Omega)
$$

*Solución.*
a) $R_2 = 1\,\text{k}\Omega$: $V_o = 40/31 = 1.2903\,\text{V}$; $R_2' = 0.990099\,\text{k}\Omega$ y $V_o' = 40 \cdot 0.990099/30.990099 = 1.2780\,\text{V}$.

b) $R_2 = 10\,\text{k}\Omega$: $V_o = 40 \cdot 10/40 = 10\,\text{V}$; $R_2' = 9.0909\,\text{k}\Omega$ y $V_o' = 40 \cdot 9.0909/39.0909 = 9.3023\,\text{V}$.

c) $R_2 = 100\,\text{k}\Omega$: $V_o = 40 \cdot 100/130 = 30.769\,\text{V}$; $R_2' = 50\,\text{k}\Omega$ y $V_o' = 40 \cdot 50/80 = 25\,\text{V}$.

*Verificación.*
Por Thevenin en los terminales de $V_o$: $V_\text{Th} = V_o$ y $R_\text{Th} = 30 \parallel R_2$, y el medidor lee $V_\text{Th} \cdot 100/(100 + R_\text{Th})$.
a) $R_\text{Th} = 0.967742\,\text{k}\Omega$: $1.2903 \cdot 100/100.967742 = 1.2780\,\text{V}$.
b) $R_\text{Th} = 7.5\,\text{k}\Omega$: $10 \cdot 100/107.5 = 9.3023\,\text{V}$.
c) $R_\text{Th} = 23.0769\,\text{k}\Omega$: $30.769 \cdot 100/123.0769 = 25\,\text{V}$.
El error de carga crece con $R_\text{Th}$: 1 % en a), 7 % en b) y 19 % en c), cuando la resistencia medida se acerca a la del medidor.
