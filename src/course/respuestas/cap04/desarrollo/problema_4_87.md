*Planteo.*
Errata del enunciado: con el resistor de 2 kΩ en paralelo, las dos lecturas (9.975 y 9.876 mA) son tan próximas que su redondeo determina el resultado: con las cifras impresas, $R_s$ resulta negativa; se toma el resistor en serie con el amperímetro.
El transductor es la fuente $I_s$ con $R_s$ en paralelo; entre sus terminales quedan, en serie, el resistor agregado $R$ (0, 2 kΩ o 4 kΩ) y el amperímetro de 20 Ω, por los que circula la lectura $i$.
El divisor de corriente da $i = I_s R_s/(R_s + R_m)$, con $R_m$ la resistencia total en serie: 20 Ω, 2020 Ω o 4020 Ω.

*Ecuaciones.*
Con $i_1 = 9.975\,\text{mA}$ para 20 Ω e $i_2 = 9.876\,\text{mA}$ para 2020 Ω, el cociente de las dos lecturas elimina $I_s$:

$$
i_1\,(R_s + 20) = i_2\,(R_s + 2020),
\qquad
I_s = i_1\,\frac{R_s + 20}{R_s}
$$

*Solución.*
a)

$$
R_s = \frac{2020\,i_2 - 20\,i_1}{i_1 - i_2} = \frac{2020 \cdot 9.876 - 20 \cdot 9.975}{9.975 - 9.876}\,\Omega = \frac{19\,750.02}{0.099}\,\Omega = 199.495\,\text{k}\Omega
$$

$$
I_s = 9.975 \cdot \frac{199\,515.15}{199\,495.15} = 9.976000\,\text{mA}
$$

b) Con 4 kΩ en serie, $R_m = 4020\,\Omega$:

$$
i = 9.976000 \cdot \frac{199\,495.15}{199\,495.15 + 4020} = 9.77895\,\text{mA}
$$

*Verificación.*
Con los valores hallados, la segunda lectura se reproduce: $9.976000 \cdot 199\,495.15/201\,515.15 = 9.876\,\text{mA}$.
La netlist de la caja simula el transductor con 4 kΩ y el amperímetro y da 9.77895 mA.
