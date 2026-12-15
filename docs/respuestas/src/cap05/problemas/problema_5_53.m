function problema_5_53()
  % Problema 5.53 (Alexander y Sadiku, 3.ª ed., sección 5.7): tres amplificadores de diferencia.
  % a) diferencia básica; b) Thevenin de cada mitad de entrada; c) LCK en los puntos medios.
  printf('a) vo/vi = %s\n', '$\dfrac{R_2}{R_1}$');
  printf('b) vo/vi = %s\n', '$\dfrac{R_2}{R_1}\,\dfrac{1}{1+R_1/(2R_G)}$');
  printf('c) vo/vi = %s\n', '$-\dfrac{R_2}{R_1}\left(1+\dfrac{R_2}{2R_G}\right)$');
end
