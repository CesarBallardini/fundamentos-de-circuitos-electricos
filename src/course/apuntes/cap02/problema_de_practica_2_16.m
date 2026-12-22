function problema_de_practica_2_16()
  % Problema de práctica 2.16 (Alexander y Sadiku, 3.ª ed., sección 2.8, p. 60): diez lámparas en paralelo y en serie.
  % Cada lámpara disipa 40 W en su conexión; la toma de 110 V entrega 400 W en los dos casos.
  % Respuesta del libro: 0.364 A (en paralelo), 3.64 A (en serie).
  n = 10; p = 40; v = 110;   % lámparas, W por lámpara, V de la toma
  i_linea = n * p / v;
  printf('i paralelo = %.6g A\n', i_linea / n);
  printf('i serie = %.6g A\n', i_linea);
  printf('R paralelo = %.6g Ω\n', v^2 / p);
  printf('R serie = %.6g Ω\n', p / i_linea^2);
end
