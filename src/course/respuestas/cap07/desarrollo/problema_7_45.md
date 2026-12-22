*Planteo.*
Errata del enunciado: un resistor de 40 Ω; probablemente es de 40 kΩ; se resuelve con 40 Ω y la nota da el resultado con 40 kΩ.
En la figura 7.112, la fuente $v_s = 6u(t)$ alimenta por el resistor de 20 kΩ el nodo $a$, del que bajan el resistor de 40 Ω y sale el de 10 kΩ hacia el capacitor de 3 µF, con $v_o$ ($+$ arriba).
Se pide $v_o$ con $v_o(0) = 1\,\text{V}$.

*Ecuaciones.*
Para $t > 0$, $v_s = 6\,\text{V}$, y el capacitor ve el Thevenin de la fuente y los tres resistores:

$$
V_{Th} = 6 \cdot \frac{40}{20\,000 + 40},
\qquad
R_{Th} = 10\,000 + \frac{20\,000 \cdot 40}{20\,000 + 40}
$$

$$
v_o(t) = V_{Th} + [v_o(0) - V_{Th}]\,e^{-t/\tau},
\qquad
\tau = R_{Th}C
$$

*Solución.*

$$
V_{Th} = 0.011976\,\text{V},
\qquad
R_{Th} = 10\,000 + 39.920 = 10\,039.92\,\Omega
$$

$$
\tau = 10\,039.92 \cdot 3 \times 10^{-6} = 30.1198\,\text{ms},
\qquad
\frac{1}{\tau} = 33.2008\,\text{s}^{-1}
$$

$$
v_o(t) = 0.01198 + 0.988e^{-33.2t}\,\text{V}, \quad t > 0
$$

Con el de 40 Ω, el divisor casi pone a tierra el nodo $a$, y el capacitor se descarga desde 1 V hasta 12 mV.
Si el resistor fuera de 40 kΩ, $V_{Th} = 6 \cdot 40/60 = 4\,\text{V}$, $R_{Th} = 10 + 20 \parallel 40 = 23.333\,\text{k}\Omega$, $\tau = 70\,\text{ms}$ y $v_o = 4 - 3e^{-14.29t}\,\text{V}$.

*Verificación.*
$R_{Th}$ por otro método: con los terminales del capacitor en cortocircuito, la LCK en $a$ es $(6 - v_a)/20\,000 = v_a/40 + v_a/10\,000$, de donde $v_a = 0.011928\,\text{V}$ e $i_{sc} = v_a/10\,000 = 1.19284\,\mu\text{A}$.
El cociente $V_{Th}/i_{sc} = 0.011976/1.19284 \times 10^{-6} = 10\,039.9\,\Omega$ coincide.
