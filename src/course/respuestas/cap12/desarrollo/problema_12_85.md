*Planteo.*
En el esquema, un calefactor trifásico de tres resistencias iguales $R$ en estrella, alimentado con 240 V de línea, debe dar 27 kW.
Se pide un diseño: el valor de $R$ por fase.

*Ecuaciones.*
Con resistencias iguales la carga es balanceada: cada fase disipa un tercio de la potencia con la tensión de fase $V_p = 240/\sqrt{3} = 138.564\,\text{V}$:

$$
\frac{P}{3} = \frac{V_p^2}{R} \quad \Rightarrow \quad R = \frac{3V_p^2}{P} = \frac{V_L^2}{P}
$$

*Solución.*

$$
R = \frac{240^2}{27000} = 2.13333\,\Omega \text{ por fase}, \qquad I_L = \frac{V_p}{R} = \frac{138.564}{2.13333} = 64.9519\,\text{A}
$$

Es un diseño posible: también sirven varios elementos por fase, siempre que cada fase sume la misma resistencia.

*Verificación.*
Con las magnitudes de línea y fp 1, $\sqrt{3} \cdot 240 \cdot 64.9519 = 27000\,\text{W}$; por fase, $138.564^2/2.13333 = 9000\,\text{W}$.
