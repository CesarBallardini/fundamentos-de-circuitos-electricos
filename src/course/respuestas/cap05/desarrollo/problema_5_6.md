*Planteo.*
En la figura 5.45 la entrada no inversora del 741 está a tierra y una fuente de 1 mV une la entrada inversora (su borne $+$) con la salida (su borne $-$), así que $v_n = v_o + 1\,\text{mV}$; la salida no tiene carga.
Se usa el modelo del 741 del ejemplo 5.1: $R_i = 2\,\text{M}\Omega$ entre las entradas, la fuente controlada $A v_d$ con $A = 2 \times 10^5$ y $v_d = v_p - v_n = -v_n$, y $R_o = 50\,\Omega$ en serie con la salida.
Se pide $v_o$.

*Ecuaciones.*
La entrada inversora y la salida forman un supernodo, unido por la fuente de 1 mV.
Lo único que sale de él hacia tierra es la corriente de $R_i$, y lo único que entra es la de $R_o$, que viene de la fuente controlada:

$$
\frac{-A v_n - v_o}{R_o} = \frac{v_n}{R_i},
\qquad
v_n = v_o + \delta,\quad \delta = 1\,\text{mV}
$$

*Solución.*
Al reemplazar $v_n$ y multiplicar por $R_o$:

$$
-A\,(v_o + \delta) - v_o = \frac{R_o}{R_i}\,(v_o + \delta)
\quad\Rightarrow\quad
v_o = -\delta\,\frac{A + R_o/R_i}{1 + A + R_o/R_i}
$$

Con $R_o/R_i = 50/(2 \times 10^6) = 2.5 \times 10^{-5}$:

$$
v_o = -1\,\text{mV} \cdot \frac{200\,000.000025}{200\,001.000025} = -0.999995\,\text{mV}
$$

La entrada inversora queda en $v_n = v_o + 1\,\text{mV} = 4.999975\,\text{nV}$, y el resultado se aparta del ideal ($-1\,\text{mV}$) en −5.0 partes por millón.

*Verificación.*
Con el amplificador ideal, $v_n = v_p = 0$ y la fuente fija $v_o = -1\,\text{mV}$, el valor al que tiende la expresión cuando $A \to \infty$.
Con el modelo, la fuente controlada vale $-A v_n = -2 \times 10^5 \cdot 4.999975\,\text{nV} = -0.999995\,\text{mV}$, y la corriente del lazo ($v_n/R_i \approx 2.5 \times 10^{-15}\,\text{A}$) es tan pequeña que $R_o$ casi no tiene caída: la salida coincide con la fuente controlada en las cifras dadas.
La netlist de la caja simula el mismo modelo y da −0.999995 mV.
