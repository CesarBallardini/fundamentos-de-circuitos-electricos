*Planteo.*
En la figura 6.57, la fuente de 120 V ($+$ arriba) alimenta el capacitor de 4 µF en serie con un grupo formado por el de 2 µF en paralelo con la rama del de 6 µF en serie con el de 3 µF.
Se piden a) la tensión y b) la energía de cada capacitor, con los capacitores descargados antes de conectar la fuente.

*Ecuaciones.*
Los capacitores en serie llevan la misma carga y los en paralelo la misma tensión; con $q = Cv$ y

$$
w = \frac{1}{2}Cv^2
$$

*Solución.*
La rama de 6 µF y 3 µF vale $6 \cdot 3/9 = 2\,\mu\text{F}$; con el de 2 µF en paralelo, 4 µF; en serie con el de 4 µF, $C_{eq} = 2\,\mu\text{F}$.
La carga total es $q = 2\,\mu\text{F} \cdot 120\,\text{V} = 240\,\mu\text{C}$.

a) $v_4 = 240/4 = 60\,\text{V}$, y el grupo tiene $120 - 60 = 60\,\text{V}$, que es la tensión del de 2 µF.
La rama serie lleva $2\,\mu\text{F} \cdot 60\,\text{V} = 120\,\mu\text{C}$: $v_6 = 120/6 = 20\,\text{V}$ y $v_3 = 120/3 = 40\,\text{V}$.

b)

$$
w_4 = \tfrac{1}{2} \cdot 4\,\mu\text{F} \cdot 60^2 = 7.2\,\text{mJ},
\qquad
w_2 = \tfrac{1}{2} \cdot 2\,\mu\text{F} \cdot 60^2 = 3.6\,\text{mJ}
$$

$$
w_6 = \tfrac{1}{2} \cdot 6\,\mu\text{F} \cdot 20^2 = 1.2\,\text{mJ},
\qquad
w_3 = \tfrac{1}{2} \cdot 3\,\mu\text{F} \cdot 40^2 = 2.4\,\text{mJ}
$$

*Verificación.*
La suma de las energías, $7.2 + 3.6 + 1.2 + 2.4 = 14.4\,\text{mJ}$, es la del equivalente: $\tfrac{1}{2} \cdot 2\,\mu\text{F} \cdot 120^2 = 14.4\,\text{mJ}$.
La LTK se cumple en la malla de la fuente ($60 + 60 = 120$) y en la del grupo ($20 + 40 = 60$).
