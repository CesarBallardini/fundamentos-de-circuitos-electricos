*Planteo.*
En la figura 8.81, la fuente de 3 A (flecha hacia arriba) y el resistor de 10 Ω están entre el nodo $p$ y la línea inferior; la llave une $p$ con el nodo $a$, del que baja el capacitor de 4 F (tensión $v$, $+$ arriba); el inductor de 1 H va de $a$ al nodo $b$, del que bajan el resistor de 5 Ω y la fuente $4u(t)$ A, con la flecha hacia $b$.
La llave se abre en $t = 0$ (la flecha se aleja del contacto); se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$ la fuente de 4 A vale cero; en cd el inductor une $a$ con $b$, y los 3 A se reparten entre 10 Ω y 5 Ω, en paralelo:

$$
v(0^-) = 3 \cdot \frac{10 \cdot 5}{10 + 5} = 10\,\text{V},
\qquad
i_L(0^-) = \frac{10}{5} = 2\,\text{A}\ (\text{de } a \text{ a } b)
$$

Para $t > 0$ la llave aísla $p$; la fuente de 4 A con el de 5 Ω equivale a 20 V ($+$ en $b$) en serie con 5 Ω, y queda un *RLC* en serie con esa fuente:

$$
\alpha = \frac{5}{2 \cdot 1} = 2.5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1 \cdot 4}} = 0.5\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 10\,\text{V}$; la corriente del inductor sale del capacitor, $4\,dv/dt = -i_L$, así que $dv/dt(0^+) = -2/4 = -0.5\,\text{V/s}$.
Valor final: en cd los 4 A recorren el de 5 Ω y el capacitor toma esa tensión, $v(\infty) = 20\,\text{V}$.
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-2.5 \pm \sqrt{6.25 - 0.25}$, es decir, $s_1 = -0.050510$ y $s_2 = -4.949490\,\text{s}^{-1}$:

$$
A + B = 10 - 20 = -10,
\qquad
s_1 A + s_2 B = -0.5
\quad\Rightarrow\quad
A = -10.205166,
\quad
B = 0.205166
$$

$$
v(t) = 20 - 10.21e^{-0.05051t} + 0.2052e^{-4.949t}\,\text{V}, \quad t > 0
$$

*Verificación.*
La LTK del lazo serie es $LC\,d^2v/dt^2 + RC\,dv/dt + v = 20$; en $t = 1\,\text{s}$ la expresión da $v = 10.298952$, $dv/dt = 0.482879$ y $d^2v/dt^2 = 0.010866$, y $4 \cdot 0.010866 + 20 \cdot 0.482879 + 10.298952 = 20.000$.
La simulación de la netlist de la caja da $v(0^+) = 10\,\text{V}$ y $v(\infty) = 20\,\text{V}$.
El apéndice G del libro imprime $[20 + 0.001125e^{-4.95t} - 10.001e^{-0.05t}]\,\text{V}$: lo impreso usa $dv/dt(0^+) = +0.5\,\text{V/s}$, pero al abrir, $i_L = 2\,\text{A}$ sale del capacitor y la pendiente es $-0.5\,\text{V/s}$.
