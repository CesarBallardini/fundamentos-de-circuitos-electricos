function problema_19_24()
  % Problema 19.24 (Alexander y Sadiku, 3.ª ed., sección 19.3): equivalente π de una red recíproca.
  y = [1/2 -1/4; -1/4 3/8];
  ya = y(1, 1) + y(1, 2); yb = -y(1, 2); yc = y(2, 2) + y(1, 2);   % derivación 1, serie, derivación 2
  printf('R derivación en el puerto 1 = %.6g Ω\n', real(1 / ya));
  printf('R en serie = %.6g Ω\n', real(1 / yb));
  printf('R derivación en el puerto 2 = %.6g Ω\n', real(1 / yc));
end
