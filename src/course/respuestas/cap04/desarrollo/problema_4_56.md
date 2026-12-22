*Planteo.*
Se usa la figura 4.122, que cita el enunciado; el pie de la figura 4.83 también nombra este problema.
La fuente de 36 V (con el $+$ arriba) alimenta, por el resistor de 12 kΩ, el nodo $m$, del que baja el resistor de 24 kΩ.
De $m$ sale el resistor de 2 kΩ hacia el nodo $n$, del que baja la fuente de 3 mA; de $n$ sale el resistor de 10 kΩ hacia el nodo $r$, del que baja el resistor de 1 kΩ con $V_o$ ($+$ arriba).
Se reemplaza todo lo que ve el resistor de 1 kΩ por su equivalente de Norton; las corrientes van en mA y las resistencias en kΩ.

*Ecuaciones.*
La fuente de 36 V con los resistores de 12 kΩ y 24 kΩ equivale a $36 \cdot 24/36 = 24\,\text{V}$ en serie con $12 \parallel 24 = 8\,\text{k}\Omega$; sumado el de 2 kΩ, el nodo $n$ ve 24 V detrás de 10 kΩ.
Con $r$ unido a tierra, la LCK en $n$ y la corriente del cortocircuito son

$$
\frac{24 - v_n}{10} = 3 + \frac{v_n}{10},
\qquad
I_N = \frac{v_n}{10}
$$

Con las fuentes apagadas, desde el resistor de 1 kΩ se ven en serie el de 10 kΩ, el de 2 kΩ y el paralelo de 12 kΩ y 24 kΩ:

$$
R_N = 10 + 2 + 12 \parallel 24
$$

*Solución.*
$24 - v_n = 30 + v_n$, así que $v_n = -3\,\text{V}$ y

$$
I_N = -0.3\,\text{mA},
\qquad
R_N = 20\,\text{k}\Omega
$$

La corriente de Norton se reparte entre $R_N$ y el resistor de 1 kΩ:

$$
V_o = I_N \,(R_N \parallel 1) = -0.3 \cdot \frac{20}{21} = -0.285714\,\text{V}
$$

*Verificación.*
Análisis nodal del circuito original en $m$, $n$ y $r$ (mA, kΩ):

$$
\frac{36 - v_m}{12} = \frac{v_m}{24} + \frac{v_m - v_n}{2},
\qquad
\frac{v_m - v_n}{2} = 3 + \frac{v_n - v_r}{10},
\qquad
\frac{v_n - v_r}{10} = \frac{v_r}{1}
$$

da $v_m = 16/7 = 2.285714\,\text{V}$, $v_n = -22/7 = -3.142857\,\text{V}$ y $v_r = -2/7 = -0.285714\,\text{V} = V_o$.
