*Planteo.*
En la figura 6.58, la fuente de 90 V ($+$ arriba) tiene en paralelo el capacitor de 30 µF; a continuación, el de 60 µF en serie llega al nodo $y$, del que baja el de 14 µF, y el de 20 µF en serie llega al nodo $z$, del que baja el de 80 µF.
Se piden a) la tensión y b) la energía de cada capacitor, como en el problema 6.23, con los capacitores descargados antes de conectar la fuente.

*Ecuaciones.*
Igual que en el problema 6.23: carga común en serie, tensión común en paralelo, $q = Cv$ y $w = \frac{1}{2}Cv^2$.

*Solución.*
El de 30 µF tiene la tensión de la fuente, 90 V.
Desde $y$: el de 20 µF en serie con el de 80 µF vale $20 \cdot 80/100 = 16\,\mu\text{F}$; con el de 14 µF, 30 µF; en serie con el de 60 µF, $60 \cdot 30/90 = 20\,\mu\text{F}$.
La carga de esa rama es $20\,\mu\text{F} \cdot 90\,\text{V} = 1800\,\mu\text{C}$.

a) $v_{60} = 1800/60 = 30\,\text{V}$, $v_{14} = v_y = 90 - 30 = 60\,\text{V}$; la rama de 16 µF lleva $16 \cdot 60 = 960\,\mu\text{C}$: $v_{20} = 960/20 = 48\,\text{V}$ y $v_{80} = 960/80 = 12\,\text{V}$.

b)

$$
w_{30} = \tfrac{1}{2} \cdot 30\,\mu\text{F} \cdot 90^2 = 121.5\,\text{mJ},
\qquad
w_{60} = \tfrac{1}{2} \cdot 60\,\mu\text{F} \cdot 30^2 = 27\,\text{mJ}
$$

$$
w_{14} = \tfrac{1}{2} \cdot 14\,\mu\text{F} \cdot 60^2 = 25.2\,\text{mJ},
\qquad
w_{20} = \tfrac{1}{2} \cdot 20\,\mu\text{F} \cdot 48^2 = 23.04\,\text{mJ},
\qquad
w_{80} = \tfrac{1}{2} \cdot 80\,\mu\text{F} \cdot 12^2 = 5.76\,\text{mJ}
$$

*Verificación.*
La capacitancia que ve la fuente es $30 + 20 = 50\,\mu\text{F}$, con energía $\tfrac{1}{2} \cdot 50\,\mu\text{F} \cdot 90^2 = 202.5\,\text{mJ}$, igual a $121.5 + 27 + 25.2 + 23.04 + 5.76$.
La carga se conserva en $y$: $1800 = 14 \cdot 60 + 960\,\mu\text{C}$.
