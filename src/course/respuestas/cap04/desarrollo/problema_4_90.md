*Planteo.*
El puente de Wheatstone se alimenta con $v_s$ a través de $R_s$ en su vértice superior; los brazos de arriba son 2 kΩ (izquierda) y 4 kΩ (derecha), y los de abajo, la parte $R_p$ del potenciómetro de 100 Ω que queda en el brazo (izquierda) y el sensor $R_x = 42.6\,\Omega$ (derecha).
El galvanómetro G une los dos vértices laterales; el puente está equilibrado cuando no circula corriente por él.
La escala del potenciómetro es lineal, así que la fracción del recorrido es $R_p/100\,\Omega$.

*Ecuaciones.*
En equilibrio, los dos lados son divisores con la misma razón:

$$
\frac{2\,\text{k}\Omega}{R_p} = \frac{4\,\text{k}\Omega}{R_x}
$$

*Solución.*

$$
R_p = R_x\,\frac{2}{4} = 21.3\,\Omega,
\qquad
\frac{R_p}{100\,\Omega} = 0.213
$$

es decir, el 21.3 % del recorrido.

*Verificación.*
Con $R_p = 21.3\,\Omega$, la fracción de la tensión del vértice superior que queda en cada vértice lateral es $21.3/2021.3 = 0.0105378$ a la izquierda y $42.6/4042.6 = 0.0105378$ a la derecha: el galvanómetro queda sin tensión para cualquier $v_s$ y $R_s$.
Los productos cruzados también coinciden: $2000 \cdot 42.6 = 4000 \cdot 21.3 = 85\,200\,\Omega^2$.
