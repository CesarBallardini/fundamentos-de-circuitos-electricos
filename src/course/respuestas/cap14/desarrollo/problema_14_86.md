*Planteo.*
En la figura 14.103, la fuente de $100\angle 0^\circ\,\text{V}$ llega por un resistor de 1 kΩ al nodo $a$, que tiene el capacitor de 0.5 µF a tierra (su tensión es $\mathbf{V}_o$); otro resistor de 1 kΩ lleva al nodo $b$, donde la fuente de corriente controlada $0.1\mathbf{V}_o$ entrega su corriente desde tierra; el tercer resistor de 1 kΩ lleva al nodo $c$ y a la bobina de 1 mH, por la que baja $\mathbf{I}$.
Se pide la respuesta en frecuencia de $\mathbf{I}$, de 1 Hz a 10 kHz.

*Ecuaciones.*
Con $R = 1\,\text{k}\Omega$, $C = 0.5\,\mu\text{F}$, $L = 1\,\text{mH}$ y la ganancia $0.1\,\text{S}$, LCK en $c$, $b$ y $a$:

$$
\mathbf{I} = \frac{\mathbf{V}_b}{sL + R},
\qquad
\frac{\mathbf{V}_a - \mathbf{V}_b}{R} + 0.1\,\mathbf{V}_a = \mathbf{I},
\qquad
\frac{100 - \mathbf{V}_a}{R} = sC\,\mathbf{V}_a + \frac{\mathbf{V}_a - \mathbf{V}_b}{R}
$$

*Solución.*
La segunda da $\mathbf{V}_b = \mathbf{V}_a(0.1R + 1)(sL + R)/(sL + 2R)$, y la tercera, $100 = \mathbf{V}_a(2 + sRC) - \mathbf{V}_b$; así

$$
\mathbf{I}(s) = \frac{100(0.1R + 1)}{(2 + sRC)(sL + 2R) - (0.1R + 1)(sL + R)} = \frac{2.02 \times 10^{10}}{s^2 + 1.802 \times 10^6 s - 1.94 \times 10^{11}}\,\text{A}
$$

Evaluada en $s = j2\pi f$:

| $f$ | $\mathbf{I}$ (A) |
|:--|:--|
| 1 Hz | $0.104124\angle{-179.997^\circ}$ |
| 100 Hz | $0.104122\angle{-179.666^\circ}$ |
| 1 kHz | $0.103926\angle{-176.661^\circ}$ |
| 10 kHz | $0.0885805\angle{-150.231^\circ}$ |

El módulo es casi plano hasta 1 kHz y baja hacia 10 kHz, donde la bobina ($j62.8\,\Omega$) y el capacitor ($-j31.8\,\Omega$) empiezan a pesar frente a los resistores de 1 kΩ.
La fuente controlada realimenta positivamente: el denominador tiene una raíz en $s = +1.019 \times 10^5\,\text{s}^{-1}$, de modo que el régimen senoidal no se alcanzaría en la práctica; la respuesta calculada es la formal, la misma que da un análisis de ca.

*Verificación.*
Caso límite: en cd el capacitor es un circuito abierto y la bobina un cortocircuito; LCK en $b$ da $101\,\mathbf{V}_a = 2\mathbf{V}_b$, LCK en $a$ da $100 = 2\mathbf{V}_a - \mathbf{V}_b = -48.5\,\mathbf{V}_a$, así que $\mathbf{V}_a = -2.06186\,\text{V}$, $\mathbf{V}_b = -104.124\,\text{V}$ e $\mathbf{I} = \mathbf{V}_b/R = -0.104124\,\text{A}$, el valor de 1 Hz.
La netlist de la caja analiza una copia del circuito por frecuencia, con $L$ y $C$ multiplicados por $f/(1\,\text{Hz})$ y todas en 1 Hz, y da los mismos cuatro fasores.
