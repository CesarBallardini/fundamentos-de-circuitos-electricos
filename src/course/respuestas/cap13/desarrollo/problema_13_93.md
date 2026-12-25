*Planteo.*
El transformador de la figura 13.146 tiene cuatro devanados sobre el mismo núcleo: dos primarios de 110 V, $a$-$b$ (punto en $a$) y $c$-$d$ (punto en $d$), y dos secundarios, $e$-$f$ de 32 V (punto en $e$) y $g$-$h$ de 18 V (punto en $g$).
Se piden las conexiones que dan a) 14 V de salida con 110 V de entrada y b) 50 V de salida con 220 V de entrada.

*Ecuaciones.*
Todos los devanados abrazan el mismo flujo, así que la tensión de cada uno tiene el $+$ en su punto y es proporcional a sus vueltas: con 110 V en cada primario, los secundarios dan sus 32 y 18 V nominales.
Dos devanados en paralelo deben unir sus bornes con punto entre sí (si no, sus tensiones se oponen y circula una corriente sin límite).
En serie, la conexión aditiva une el borne sin punto de un devanado con el borne con punto del otro, y la tensión total es la suma; la opuesta une los dos bornes sin punto (o los dos con punto), y la total es la diferencia:

$$
V_{aditiva} = V_1 + V_2,
\qquad
V_{opuesta} = V_1 - V_2
$$

*Solución.*
a) Primarios en paralelo, $a$ con $d$ y $b$ con $c$, con la entrada de 110 V entre esos dos pares; secundarios en serie opuesta, $f$ unido con $h$, y la salida entre $e$ y $g$:

$$
V_{eg} = V_{ef} - V_{gh} = 32 - 18 = 14\,\text{V}
$$

b) Primarios en serie aditiva, $b$ unido con $d$, con la entrada de 220 V entre $a$ y $c$; secundarios en serie aditiva, $f$ unido con $g$, y la salida entre $e$ y $h$:

$$
V_{ac} = V_{ab} + V_{dc} = 110 + 110 = 220\,\text{V},
\qquad
V_{eh} = V_{ef} + V_{gh} = 32 + 18 = 50\,\text{V}
$$

*Verificación.*
Suma de tensiones con signos: en a), con $f$ y $h$ al mismo potencial, $V_e - V_g = (V_e - V_f) - (V_g - V_h) = 14\,\text{V}$; en b), los dos primarios reciben 110 V cada uno, la tensión para la que están hechos, y los secundarios dan entonces sus valores nominales.
Unir $e$ con $g$ y tomar la salida entre $f$ y $h$ también da 14 V en a), con la polaridad invertida.
