*Planteo.*
Se piden las resistencias de entrada en los pares $a$-$b$ y $c$-$d$, cada una con el otro par abierto.
Se llaman $N_1$ al nodo después del resistor de 50 Ω (que viene de $a$) y $N_2$ al nodo antes del de 60 Ω (que va a $c$).
Las ramas son: 100 Ω de $N_1$ a la línea de $b$, 150 Ω de $N_1$ a $N_2$, 100 Ω de $N_2$ a la línea de $d$ y 150 Ω de la línea de $b$ a la de $d$.

*Ecuaciones.*
Con $c$-$d$ abierto, por el resistor de 60 Ω no circula corriente y $c$ queda colgado de $N_2$; los resistores de 150 Ω, 100 Ω y 150 Ω forman un camino en serie de $N_1$ a $b$, en paralelo con el de 100 Ω:

$$
R_{ab} = 50 + 100 \parallel (150 + 100 + 150)
$$

Con $a$-$b$ abierto, el de 50 Ω no conduce y el mismo lazo, visto desde $N_2$ y $d$, queda con 100 Ω en paralelo con $150 + 100 + 150$:

$$
R_{cd} = 60 + 100 \parallel (150 + 100 + 150)
$$

*Solución.*
$100 \parallel 400 = 40000/500 = 80\,\Omega$:

$$
R_{ab} = 50 + 80 = 130\,\Omega,
\qquad
R_{cd} = 60 + 80 = 140\,\Omega
$$

*Verificación.*
Con 1 A de prueba de $a$ a $b$, la corriente se reparte en $0.8\,\text{A}$ por el de 100 Ω y $0.2\,\text{A}$ por el camino de 400 Ω; las dos ramas tienen $0.8 \cdot 100 = 0.2 \cdot 400 = 80\,\text{V}$, y con los 50 V del de 50 Ω, $v_{ab} = 130\,\text{V}$.
El lazo de cuatro resistores es simétrico entre los dos pares (100 Ω frente a $150 + 100 + 150$ en los dos casos), así que $R_{cd} - R_{ab} = 60 - 50 = 10\,\Omega$, como resulta.
