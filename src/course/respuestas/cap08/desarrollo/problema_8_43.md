*Planteo.*
En la figura 8.91, la rama del resistor $R$ en serie con el capacitor $C$ y el inductor de 0.5 H están en paralelo entre el nodo superior izquierdo y la línea inferior; de ese nodo, el resistor de 10 Ω y la llave llevan a la fuente de 40 V.
La llave se abre en $t = 0$, con el circuito en régimen estable.
Se pide elegir $R$ y $C$ para que la respuesta tenga $\alpha = 8\,\text{Np/s}$ y $\omega_d = 30\,\text{rad/s}$.

*Ecuaciones.*
Al abrirse la llave, la fuente y el de 10 Ω quedan aislados, y $R$, $C$ y el inductor forman un lazo *RLC* en serie, con

$$
\alpha = \frac{R}{2L},
\qquad
\omega_0^2 = \frac{1}{LC},
\qquad
\omega_d^2 = \omega_0^2 - \alpha^2
$$

Las condiciones iniciales ($i_L(0) = 40/10 = 4\,\text{A}$ y $v_C(0) = 0$, porque en cd el inductor pone en corto la rama de $C$) fijan las constantes, no $\alpha$ ni $\omega_d$.

*Solución.*

$$
R = 2L\alpha = 2 \cdot 0.5 \cdot 8 = 8\,\Omega
$$

$$
\omega_0^2 = \omega_d^2 + \alpha^2 = 900 + 64 = 964\,\text{s}^{-2},
\qquad
C = \frac{1}{L\,\omega_0^2} = \frac{1}{0.5 \cdot 964} = 2.074689\,\text{mF}
$$

*Verificación.*
Con $R = 8\,\Omega$, $L = 0.5\,\text{H}$ y $C = 2.074689\,\text{mF}$, la ecuación característica del lazo es $s^2 + (R/L)s + 1/(LC) = s^2 + 16s + 964 = 0$, cuyas raíces son $s = -8 \pm j30$: la parte real es $-\alpha$ y la imaginaria, $\omega_d$.
El apéndice G del libro imprime $C = 2.392\,\text{mF}$, que resulta de $\omega_d^2 - \alpha^2 = 836$ en lugar de $\omega_0^2 = \omega_d^2 + \alpha^2 = 964$.
