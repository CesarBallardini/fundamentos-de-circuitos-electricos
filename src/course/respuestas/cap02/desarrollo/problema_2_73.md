*Planteo.*
La fuente de corriente $I$ alimenta la rama del amperímetro, modelado como un medidor ideal en serie con 20 Ω, en serie con el resistor desconocido $R_x$.
Primero el amperímetro lee la corriente total $I$; luego se conecta el potenciómetro $R$ en paralelo con esa rama y se ajusta hasta que la lectura cae a la mitad, lo que ocurre con $R = 65\,\Omega$.
Se pide $R_x$.

*Ecuaciones.*
Con $R$ conectado, la corriente $I$ se divide entre las dos ramas en paralelo, y la de la rama del medidor es

$$
I_A = I \cdot \frac{R}{R + 20 + R_x}
$$

La condición $I_A = I/2$ exige que las dos ramas tengan la misma resistencia:

$$
\frac{R}{R + 20 + R_x} = \frac{1}{2}
\quad\Rightarrow\quad
R = 20 + R_x
$$

*Solución.*

$$
R_x = 65 - 20 = 45\,\Omega
$$

*Verificación.*
Con $R_x = 45\,\Omega$, la rama del medidor vale $20 + 45 = 65\,\Omega$, igual que $R$, y el divisor de corriente da $I_A = I \cdot 65/130 = I/2$ para cualquier valor de $I$.
Las dos ramas tienen la misma tensión, $65 \cdot I/2$, como exige el paralelo.
