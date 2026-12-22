*Planteo.*
En la figura 6.93, el primer integrador (1 MΩ y 1 µF) recibe la salida $s$ del sumador de la derecha por el conductor inferior; su salida $x_1$ alimenta el segundo integrador (1 MΩ y 1 µF), cuya salida es $v_o$, y un inversor (100 kΩ y 100 kΩ), cuya salida es $x_3$.
El sumador (realimentación de 1 MΩ) recibe $v_o$ por 500 kΩ, $x_3$ por 200 kΩ y el borne $-f(t)$.
Se pide la ecuación diferencial que resuelve el circuito.
La figura une el borne $-f(t)$ al nodo de suma sin resistor; como en la nota, se lo toma como una entrada de peso 1 (1 MΩ, igual que la realimentación).

*Ecuaciones.*
Cada integrador tiene $RC = 1\,\text{s}$ y cada etapa cambia el signo:

$$
x_1' = -s,
\qquad
v_o' = -x_1,
\qquad
x_3 = -x_1
$$

El sumador pondera cada entrada con $1\,\text{M}\Omega/R_k$:

$$
s = -\left(\frac{1\,\text{M}}{500\,\text{k}}\,v_o + \frac{1\,\text{M}}{200\,\text{k}}\,x_3 + (-f)\right) = -2v_o - 5x_3 + f
$$

*Solución.*
De las ecuaciones de las etapas, $x_1 = -v_o'$, $x_3 = v_o'$ y $s = -x_1' = v_o''$.
En la del sumador:

$$
v_o'' = -2v_o - 5v_o' + f
\quad\Rightarrow\quad
\frac{d^2v_o}{dt^2} + 5\,\frac{dv_o}{dt} + 2v_o = f(t)
$$

*Verificación.*
Con $f$ constante el equilibrio es $v_o = f/2$: en ese punto $x_1 = x_3 = 0$ y el sumador da $s = -2 \cdot f/2 + f = 0$, así que nada cambia.
La prueba de la solución simula la figura con $f = 1 + 0.5\operatorname{sen}t$ y compara $v_o$ en 1, 3 y 6 s con la integración numérica de esta ecuación.
