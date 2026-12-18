function problema_10_74()
  % Problema 10.74 (Alexander y Sadiku, 3.ª ed., sección 10.7): ganancia de un inversor con ramas RC en serie.
  % Las respuestas son expresiones: se escriben como texto.

  printf('Av = %s\n', '$-\dfrac{C_1}{C_2}\cdot\dfrac{1+j\omega R_2C_2}{1+j\omega R_1C_1}$');
  printf('ω = 0 = %s\n', '$-C_1/C_2$');
  printf('ω → ∞ = %s\n', '$-R_2/R_1$');
  printf('ω = 1/R1C1 = %s\n', '$-\dfrac{C_1}{C_2}\cdot\dfrac{1+jR_2C_2/R_1C_1}{1+j}$');
  printf('ω = 1/R2C2 = %s\n', '$-\dfrac{C_1}{C_2}\cdot\dfrac{1+j}{1+jR_1C_1/R_2C_2}$');
end
