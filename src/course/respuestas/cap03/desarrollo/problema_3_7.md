*Planteo.*
Todos los elementos están en paralelo entre el nodo superior y la línea inferior, así que todos tienen la tensión $V_x$, la del resistor de 20 Ω.
La fuente de 2 A inyecta corriente en el nodo superior; los resistores de 10 Ω y de 20 Ω y la fuente dependiente $0.2V_x$ la llevan hacia abajo.
La fuente dependiente se trata como una fuente de corriente más, con su valor escrito en función de la incógnita.

*Ecuaciones.*

$$
2 = \frac{V_x}{10} + \frac{V_x}{20} + 0.2V_x
$$

*Solución.*
Los coeficientes suman $0.1 + 0.05 + 0.2 = 0.35\,\text{S}$:

$$
V_x = \frac{2}{0.35} = \frac{40}{7} = 5.714\,\text{V}
$$

*Verificación.*
Las corrientes hacia abajo son $5.714/10 = 0.5714\,\text{A}$, $5.714/20 = 0.2857\,\text{A}$ y $0.2 \cdot 5.714 = 1.143\,\text{A}$, que suman 2 A.
Balance de potencia: la fuente de 2 A entrega $2 \cdot 5.714 = 11.43\,\text{W}$; los resistores absorben $5.714^2/10 + 5.714^2/20 = 3.265 + 1.633\,\text{W}$ y la fuente dependiente, $1.143 \cdot 5.714 = 6.531\,\text{W}$, en total 11.43 W.
