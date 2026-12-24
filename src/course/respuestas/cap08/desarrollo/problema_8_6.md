*Planteo.*
En la figura 8.67, la fuente $V_s u(t)$ y el resistor $R_s$ llegan al nodo superior $a$; de $a$ a la línea inferior bajan el capacitor $C$ y una rama con el resistor $R$ (tensión $v_R$, $+$ a la izquierda) en serie con el inductor $L$ (tensión $v_L$, $+$ arriba).
La respuesta es simbólica: se piden $v_R$ y $v_L$ en $0^+$, sus derivadas en $0^+$ y sus valores finales.

*Ecuaciones.*
Antes de $t = 0$ la fuente vale cero, así que $v_C(0^-) = 0$ e $i_L(0^-) = 0$.
Para $t > 0$, con $v_C$ la tensión de $a$ e $i_L$ la corriente de la rama $RL$:

$$
v_R = R\,i_L,
\qquad
v_L = v_C - R\,i_L = L\,\frac{di_L}{dt},
\qquad
C\,\frac{dv_C}{dt} = \frac{V_s - v_C}{R_s} - i_L
$$

*Solución.*
a) Por continuidad, $v_C(0^+) = 0$ e $i_L(0^+) = 0$:

$$
v_R(0^+) = R \cdot 0 = 0,
\qquad
v_L(0^+) = 0 - 0 = 0
$$

b) La corriente $V_s/R_s$ entra entera al capacitor, y el inductor no tiene tensión:

$$
\frac{dv_C}{dt}(0^+) = \frac{V_s}{R_s C},
\qquad
\frac{di_L}{dt}(0^+) = \frac{v_L(0^+)}{L} = 0
$$

$$
\frac{dv_R}{dt}(0^+) = R\,\frac{di_L}{dt}(0^+) = 0,
\qquad
\frac{dv_L}{dt}(0^+) = \frac{dv_C}{dt}(0^+) - \frac{dv_R}{dt}(0^+) = \frac{V_s}{R_s C}
$$

c) En cd el capacitor es un abierto y el inductor un corto: $v_L(\infty) = 0$, y $R_s$ y $R$ forman un divisor de tensión:

$$
v_R(\infty) = \frac{R\,V_s}{R_s + R},
\qquad
v_L(\infty) = 0
$$

*Verificación.*
Unidades: $R_s C$ es un tiempo, así que $V_s/(R_s C)$ está en V/s, como una derivada de tensión.
Con valores de prueba (datos supuestos: $V_s = 10\,\text{V}$, $R_s = 2\,\Omega$, $R = 3\,\Omega$, $C = 0.1\,\text{F}$, $L = 0.5\,\text{H}$), la integración de las ecuaciones de estado da $dv_L/dt(0^+) = 50\,\text{V/s} = 10/(2 \cdot 0.1)$ y $v_R(\infty) = 6\,\text{V} = 3 \cdot 10/5$.
Caso límite: con $R \to \infty$ la rama $RL$ queda abierta y $v_R(\infty) \to V_s$, toda la tensión de la fuente.
