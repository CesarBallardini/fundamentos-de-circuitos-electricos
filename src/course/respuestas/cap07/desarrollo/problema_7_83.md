*Planteo.*
En el esquema, la fuente de 120 V, la llave, el resistor de 34 MΩ y el capacitor de 15 µF están en serie; $v$ es la tensión del capacitor ($+$ arriba), que parte de cero.
La llave se cierra cuando el caballo sale y se abre cuando cruza la meta, después de 4 km; en ese instante el capacitor tiene 85.6 V.
Se pide la velocidad del caballo.

*Ecuaciones.*
Mientras la llave está cerrada, el capacitor se carga hacia 120 V:

$$
\tau = RC = 34 \times 10^6 \cdot 15 \times 10^{-6},
\qquad
v(t) = 120\left(1 - e^{-t/\tau}\right)
$$

Al abrirse la llave el capacitor conserva su tensión, así que $v(t) = 85.6\,\text{V}$ fija la duración $t$ de la carrera:

$$
e^{-t/\tau} = \frac{120 - 85.6}{120}
\quad\Rightarrow\quad
t = \tau\ln\frac{120}{34.4}
$$

*Solución.*

$$
\tau = 510\,\text{s},
\qquad
t = 510 \ln 3.488372 = 637.212\,\text{s}
$$

$$
\text{velocidad} = \frac{4000}{637.212} = 6.2773\,\text{m/s} = 22.598\,\text{km/h}
$$

*Verificación.*
Sustitución: $120(1 - e^{-637.212/510}) = 85.600\,\text{V}$.
La simulación de la netlist de la caja (la llave se cierra en 1 ns) da $v = 85.6\,\text{V}$ en $t = 637.210\,\text{s}$ y una constante de tiempo de $509.99\,\text{s}$.
